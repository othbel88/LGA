#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit de PRÉPRODUCTION en LECTURE SEULE (GET/HEAD uniquement) — à lancer depuis le Mac d'Othmane.

  python3 -I audit_preprod.py --site-dir <build local> --csv V9_MAPPING_REDIRECTIONS_SEO.csv --report rapport.md

Sécurité : le mot de passe est saisi au clavier (getpass, non affiché), gardé en mémoire seulement, envoyé uniquement à l'hôte
audité (en-tête Authorization, jamais dans une URL ni un argument), jamais écrit dans le rapport, les journaux ou le dépôt.
Aucun POST : aucun formulaire n'est envoyé, aucun e-mail, aucune réservation, aucun appel HotelRunner (analyse statique des liens).
Essai local uniquement : --base http://127.0.0.1:8088 --emulate-lb [--host-header www.legrandalcazar.com] --no-auth
"""
import argparse, base64, gzip, concurrent.futures as cf, csv, getpass, http.client, json, os, re, socket, ssl, sys, time, urllib.parse
from html.parser import HTMLParser

ap = argparse.ArgumentParser()
ap.add_argument('--base', default='https://recette.legrandalcazar.com')
ap.add_argument('--site-dir', help='dossier du site construit (liste des pages)')
ap.add_argument('--pages-file', help='liste des pages attendues (une URL par ligne) — évite de reconstruire le site')
ap.add_argument('--csv', required=True)
ap.add_argument('--report', default='AUDIT_PREPROD.md')
ap.add_argument('--user', default='recette')
ap.add_argument('--no-auth', action='store_true')
ap.add_argument('--emulate-lb', action='store_true', help="ajoute X-Forwarded-Proto: https ; autorisé SEULEMENT pour 127.0.0.1")
ap.add_argument('--host-header', default=None, help="essai local : Host à simuler")
ap.add_argument('--workers', type=int, default=6)
ap.add_argument('--limit', type=int, default=0, help='essai : limite le nombre de pages')
a = ap.parse_args()

B = urllib.parse.urlsplit(a.base)
if a.emulate_lb and B.hostname != '127.0.0.1':
    sys.exit('--emulate-lb est réservé à 127.0.0.1')
if B.scheme == 'http' and B.hostname != '127.0.0.1':
    sys.exit('HTTP refusé hors 127.0.0.1 : les identifiants ne doivent jamais circuler en clair')
PROD = 'https://www.legrandalcazar.com'
AUTH = None
if not a.no_auth:
    pw = getpass.getpass(f'Mot de passe de la recette pour « {a.user} » (non affiché) : ')
    AUTH = 'Basic ' + base64.b64encode(f'{a.user}:{pw}'.encode()).decode()
    del pw

CTX = ssl.create_default_context()
results = []          # (section, nom, ok, détail)
anomalies = []        # (gravité, texte)


def rec(section, name, ok, detail='', na=None, skip=None):
    """statut : OK / ÉCHEC / NON APPLICABLE (na=raison) / IGNORÉ (skip=raison). Un contrôle non applicable n'est JAMAIS compté comme réussi."""
    if na: st = 'NON APPLICABLE'; detail = na
    elif skip: st = 'IGNORÉ'; detail = skip
    else: st = 'OK' if ok else 'ÉCHEC'
    results.append((section, name, st, str(detail)[:300]))
    if st == 'ÉCHEC':
        anomalies.append((section, f'{name} — {detail}'))


def fetch(path, method='GET', auth=True, extra=None, timeout=25):
    assert path.startswith('/') and not path.startswith('//'), 'chemin refusé'
    # les identifiants ne partent QUE vers l'hôte audité, en HTTPS (ou 127.0.0.1 en essai) ; aucune redirection n'est suivie
    h = {'User-Agent': 'LGA-audit-lecture-seule/1', 'Accept-Encoding': 'gzip', 'Host': a.host_header or B.netloc}
    if a.emulate_lb: h['X-Forwarded-Proto'] = 'https'
    if auth and AUTH: h['Authorization'] = AUTH
    h.update(extra or {})
    cls = http.client.HTTPSConnection if B.scheme == 'https' else http.client.HTTPConnection
    kw = {'context': CTX} if B.scheme == 'https' else {}
    t0 = time.time()
    c = cls(B.hostname, B.port, timeout=timeout, **kw)
    try:
        c.request(method, path, headers=h)
        r = c.getresponse(); body = r.read() if method == 'GET' else b''
        if body and r.getheader('Content-Encoding') == 'gzip': body = gzip.decompress(body)
        return r.status, {k.lower(): v for k, v in r.getheaders()}, body, time.time() - t0
    except Exception as e:  # noqa
        return 0, {}, str(e).encode(), time.time() - t0
    finally:
        c.close()


class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.canon = None; s.hrefl = []; s.title = ''; s.desc = None; s.h1 = 0; s.links = []; s.assets = []
        s.robots = None; s.og = {}; s.jsonld = []; s._ldbuf = None; s._t = False; s._ld = False; s.imgs_noalt = 0; s.lang = None; s.dir = None
    def handle_starttag(s, t, at):
        d = dict(at)
        if t == 'html': s.lang, s.dir = d.get('lang'), d.get('dir')
        if t == 'title': s._t = True
        if t == 'h1': s.h1 += 1
        if t == 'link' and d.get('rel') == 'canonical': s.canon = d.get('href')
        if t == 'link' and d.get('rel') == 'alternate' and d.get('hreflang'): s.hrefl.append((d['hreflang'], d.get('href')))
        if t == 'link' and d.get('rel') in ('stylesheet', 'preload', 'icon', 'manifest') and d.get('href'): s.assets.append(d['href'])
        if t == 'meta':
            n = (d.get('name') or '').lower(); p = d.get('property') or ''
            if n == 'description': s.desc = d.get('content')
            if n == 'robots': s.robots = d.get('content')
            if p.startswith('og:'): s.og[p] = d.get('content')
        if t == 'script':
            if d.get('type') == 'application/ld+json': s._ldbuf = []
            if d.get('src'): s.assets.append(d['src'])
        if t == 'a' and d.get('href'): s.links.append(d['href'])
        if t in ('img', 'source', 'video') and d.get('src'): s.assets.append(d['src'])
        if t == 'img' and d.get('alt') is None: s.imgs_noalt += 1
    def handle_endtag(s, t):
        if t == 'title': s._t = False
        if t == 'script' and s._ldbuf is not None: s.jsonld.append(''.join(s._ldbuf)); s._ldbuf = None
    def handle_data(s, x):
        if s._t: s.title += x
        if s._ldbuf is not None: s._ldbuf.append(x)


# ---- 0. pages attendues (liste du build) ----
pages = []
if a.pages_file:
    pages = [l.strip() for l in open(a.pages_file, encoding='utf-8') if l.strip() and not l.startswith('#')]
elif not a.site_dir:
    sys.exit('--site-dir ou --pages-file requis')
for root, _d, files in (os.walk(a.site_dir) if a.site_dir and not a.pages_file else []):
    if 'index.html' in files:
        rel = os.path.relpath(root, a.site_dir)
        pages.append('/' if rel == '.' else '/' + rel.replace(os.sep, '/') + '/')
pages.sort()
if a.limit: pages = pages[:a.limit]
print(f'{len(pages)} pages attendues ; audit de {B.netloc}', flush=True)

# ---- 1. TLS / protection / en-têtes ----
S = 'HTTPS, authentification, en-têtes'
if B.scheme == 'https':
    try:
        with socket.create_connection((B.hostname, 443), timeout=15) as so, CTX.wrap_socket(so, server_hostname=B.hostname) as ss:
            cert = ss.getpeercert()
            iss = dict(x[0] for x in cert['issuer']).get('organizationName', '?')
            san = [v for k, v in cert.get('subjectAltName', ()) if k == 'DNS']
            exp = ssl.cert_time_to_seconds(cert['notAfter'])
            rec(S, 'Certificat valide (chaîne vérifiée), hôte dans les SAN', B.hostname in san, f'émetteur={iss} SAN={san} expire={cert["notAfter"]}')
            rec(S, 'Certificat : plus de 14 jours restants', exp - time.time() > 14 * 86400, cert['notAfter'])
            rec(S, 'TLS ≥ 1.2', ss.version() in ('TLSv1.2', 'TLSv1.3'), ss.version())
    except Exception as e:
        rec(S, 'Certificat valide', False, e)
    try:
        c = http.client.HTTPConnection(B.hostname, 80, timeout=15); c.request('GET', '/', headers={'Host': B.netloc})
        r = c.getresponse(); loc = r.getheader('Location'); wa = r.getheader('WWW-Authenticate'); c.close()
        rec(S, 'HTTP sans identifiants → 301 vers HTTPS (avant authentification)', r.status == 301 and loc == a.base + '/' and not wa, f'{r.status} {loc} WWW-Auth={wa}')
    except Exception as e:
        rec(S, 'HTTP → HTTPS', False, e)
    st, h, _b, _t = fetch('/', auth=False)
    rec(S, 'HTTPS sans identifiants → 401 + noindex', st == 401 and 'noindex' in h.get('x-robots-tag', ''), f'{st} {h.get("x-robots-tag")}')
    if AUTH:
        st, h, _b, _t = fetch('/', extra={'Authorization': 'Basic ' + base64.b64encode(b'recette:mauvais-mot-de-passe-test').decode()})
        rec(S, 'HTTPS avec un mauvais mot de passe → 401', st == 401, st)
else:
    rec(S, 'Certificat, HTTP→HTTPS, 401 sans identifiants', True, na='essai local en HTTP sur 127.0.0.1 : ces contrôles ne s\'appliquent qu\'à l\'hôte HTTPS réel')
st, h, body, t = fetch('/')
rec(S, 'Accueil avec identifiants → 200', st == 200, st)
IS_RECETTE = B.hostname.startswith('recette.')
for k, want in (('x-content-type-options', 'nosniff'), ('x-robots-tag', 'noindex'), ('content-security-policy', ''), ('strict-transport-security', ''), ('referrer-policy', ''), ('permissions-policy', '')):
    if k == 'x-robots-tag' and not IS_RECETTE:
        rec(S, 'En-tête x-robots-tag (noindex)', True, na='essai local hors recette : l\'en-tête n\'existe que sur l\'hôte de recette'); continue
    rec(S, f'En-tête {k}', k in h and want in h[k], h.get(k, 'absent')[:120])
if IS_RECETTE and 'strict-transport-security' in h:
    rec(S, 'HSTS recette court (max-age=300)', 'max-age=300' in h['strict-transport-security'], h['strict-transport-security'])
if a.emulate_lb:
    rec(S, 'Compression gzip active', True, na='essai local (Apache de test, hors OVH)')
else:
    rec(S, 'Compression gzip active', 'gzip' in h.get('content-encoding', ''), h.get('content-encoding', 'aucune'))

# ---- 2. chemins sensibles ----
S = 'Sécurité : chemins sensibles'
for p in ('/.htaccess', '/.htpasswd-lga', '/.deploy-marker', '/.git/config', '/.git/HEAD', '/tools/', '/tools/deploy/deploy-preprod.sh', '/api/', '/api/.rl/', '/api/lga-config.php',
          '/lga-config-preprod.php', '/lga-config.php', '/.env', '/backup-preprod/', '/wp-login.php'):
    st, h, body, _t = fetch(p)
    ok = st in (403, 404, 410) or (p == '/.deploy-marker' and st == 200 and len(body) == 0)
    rec(S, f'GET {p} (attendu 403/404/410 ; seul .deploy-marker peut répondre 200 avec un corps vide)', ok and b'<?php' not in body and b'password' not in body.lower()[:2000], st)
# points d'accès PHP légitimes : un GET est refusé par la garde (400, corps vide) ; ce n'est PAS un fichier de configuration
for p in ('/api/contact.php', '/api/subscribe.php'):
    st, h, body, _t = fetch(p)
    rec(S, f'GET {p} : point d\'accès PHP légitime, la garde refuse tout sauf POST (attendu 400, corps vide, aucun code source)', st == 400 and len(body) == 0, st)
st, h, body, _t = fetch('/assets/')
rec(S, 'Pas de listing de répertoire (/assets/)', not (st == 200 and b'Index of' in body), st)

# ---- 3. pages ----
S = 'Pages (200, métadonnées, canonical, hreflang)'
info = {}
def audit_page(path):
    st, h, body, t = fetch(path)
    return path, st, h, body, t
with cf.ThreadPoolExecutor(a.workers) as ex:
    fetched = list(ex.map(audit_page, pages))
stubs = []
bad_status, bad_canon, bad_hreflang, bad_meta, noindex_meta, bad_h1, nolang, slow = [], [], [], [], [], [], [], []
all_links, all_assets, ttfb = set(), set(), []
for path, st, h, body, t in fetched:
    ttfb.append(t)
    if st != 200: bad_status.append(f'{path}→{st}'); continue
    txt_ = body.decode('utf-8', 'replace')
    if 'http-equiv="refresh"' in txt_:   # page-relais (ancienne adresse de chambre) : ni canonical propre ni hreflang attendus
        stubs.append(path); continue
    p = P(); p.feed(txt_); info[path] = p
    exp = PROD + path
    if p.canon != exp: bad_canon.append(f'{path}: {p.canon}')
    codes = [c for c, _u in p.hrefl]
    if len(codes) < 10 or 'x-default' not in codes: bad_hreflang.append(f'{path}: {len(codes)}')
    if not p.title.strip() or not p.desc: bad_meta.append(path)
    if p.robots and 'noindex' in p.robots.lower() and not re.search(r'mentions-legales|conditions-generales|politique-de-|/404', path): noindex_meta.append(path)
    if p.h1 != 1: bad_h1.append(f'{path}: {p.h1}')
    if not p.lang: nolang.append(path)
    if t > 3: slow.append(f'{path}: {t:.1f}s')
    for l in p.links: all_links.add((path, l))
    for s_ in p.assets: all_assets.add((path, s_))
rec(S, f'{len(pages)} fichiers du build → 200', not bad_status, f'{len(bad_status)} écarts : {bad_status[:5]}')
rec(S, f'{len(info)} pages de contenu analysées + {len(stubs)} pages-relais (meta refresh)', len(info) + len(stubs) == len(pages) - len(bad_status), f'attendu 261 pages de contenu : {len(info)}')
rec(S, 'canonical = URL de production (www) de la page', not bad_canon, f'{len(bad_canon)} écarts : {bad_canon[:3]}')
rec(S, 'hreflang : 9 langues + x-default (≥ 10 liens) sur chaque page', not bad_hreflang, f'{len(bad_hreflang)} écarts : {bad_hreflang[:3]}')
rec(S, 'title et meta description présents', not bad_meta, f'{len(bad_meta)} : {bad_meta[:3]}')
rec(S, "pas de meta robots noindex (hors pages juridiques/404)", not noindex_meta, noindex_meta[:3])
rec(S, 'un seul h1 par page', not bad_h1, f'{len(bad_h1)} : {bad_h1[:3]}')
rec(S, 'attribut lang sur <html>', not nolang, nolang[:3])
ar = [p for p in info if p.startswith('/ar/')]
rec(S, 'pages arabes en dir="rtl"', all(info[p].dir == 'rtl' for p in ar), f'{len(ar)} pages')
srt = sorted(ttfb); med = srt[len(srt) // 2] if srt else 0
rec(S, 'Temps de réponse : médiane < 1,5 s ; aucune page > 3 s (mesure depuis la connexion de l\'auditeur)', med < 1.5 and not slow, f'médiane {med:.2f}s, p95 {srt[int(len(srt)*.95)-1]:.2f}s ; lentes : {slow[:3]}' if srt else '')

# ---- 4. liens internes et ressources ----
S = 'Liens internes, images, vidéos, CSS, JS'
def norm(page, ref):
    ref = ref.split('#')[0]
    if not ref or ref.startswith(('mailto:', 'tel:', 'javascript:', 'data:')): return None
    u = urllib.parse.urlsplit(urllib.parse.urljoin(PROD + page, ref))
    if u.netloc not in ('www.legrandalcazar.com', B.netloc): return None
    return u.path + ('?' + u.query if u.query else '')
targets = {}
for page, l in list(all_links) + list(all_assets):
    n = norm(page, l)
    if n: targets.setdefault(n, page)
def head(t):
    st, h, _b, _t = fetch(t, method='HEAD')
    if st in (405, 501): st, h, _b, _t = fetch(t)
    return t, st, h
with cf.ThreadPoolExecutor(a.workers) as ex:
    tr = list(ex.map(head, sorted(targets)))
broken = [(t, s, targets[t]) for t, s, _h in tr if s >= 400 or s == 0]
redir = [(t, s) for t, s, _h in tr if 300 <= s < 400]
rec(S, f'{len(targets)} cibles internes distinctes (liens, images, vidéos, CSS, JS) sans erreur', not broken, f'{len(broken)} cassées : {broken[:5]}')
rec(S, 'Aucun lien interne ne passe par une redirection', not redir, f'{len(redir)} : {redir[:5]}')
noalt = sum(p.imgs_noalt for p in info.values())
rec(S, 'Images sans attribut alt', noalt == 0, noalt)


# ---- 4 bis. SEO : hreflang réciproques, Open Graph, données structurées ----
S = 'SEO : hreflang réciproques, Open Graph, données structurées'
recip_bad = []
for path, p_ in info.items():
    for code, href in p_.hrefl:
        if code == 'x-default' or not href: continue
        tp = urllib.parse.urlsplit(href).path
        q_ = info.get(tp)
        if q_ is None: recip_bad.append(f'{path}→{tp} (absent)'); continue
        back = [h2 for c2, h2 in q_.hrefl if h2 and urllib.parse.urlsplit(h2).path == path]
        if not back: recip_bad.append(f'{tp} ne renvoie pas vers {path}')
rec(S, 'hreflang réciproques (chaque alternative renvoie vers la page d\'origine)', not recip_bad, f'{len(recip_bad)} : {recip_bad[:3]}')
og_bad = [p_ for p_, x in info.items() if not all(k in x.og and x.og[k] for k in ('og:title', 'og:description', 'og:image', 'og:url', 'og:type'))]
rec(S, 'Open Graph complet (title, description, image, url, type)', not og_bad, f'{len(og_bad)} : {og_bad[:3]}')
imgs = sorted({x.og['og:image'] for x in info.values() if x.og.get('og:image')})
og_img_bad = []
for u_ in imgs:
    up = urllib.parse.urlsplit(u_)
    if up.netloc not in ('www.legrandalcazar.com', B.netloc): og_img_bad.append(u_); continue
    st_, h_, _b, _t = fetch(up.path, method='HEAD')
    if st_ != 200 or not h_.get('content-type', '').startswith('image/'): og_img_bad.append(f'{up.path}:{st_}')
rec(S, f'{len(imgs)} images d\'aperçu (og:image) accessibles, type image/*', not og_img_bad, og_img_bad[:3])
ld_bad, types = [], {}
for path, p_ in info.items():
    for blob in p_.jsonld:
        try:
            j = json.loads(blob)
        except Exception:
            ld_bad.append(path); continue
        for node in (j if isinstance(j, list) else j.get('@graph', [j])):
            t = node.get('@type')
            for t1 in (t if isinstance(t, list) else [t]):
                types.setdefault(t1, set()).add(path)
            if 'aggregateRating' in node or 'review' in node or 'Review' in str(t):
                anomalies.append(('à valider', f'{path} : données structurées avec avis/notes ({t}) — vérifier qu\'elles correspondent à des avis réellement affichés'))
rec(S, 'JSON-LD : tous les blocs sont du JSON valide', not ld_bad, ld_bad[:3])
rec(S, 'JSON-LD : Hotel sur l\'accueil FR, BreadcrumbList sur les pages internes', '/' in types.get('Hotel', set()) | types.get('LodgingBusiness', set()) and len(types.get('BreadcrumbList', ())) > 20, {k: len(v) for k, v in types.items()})
rooms_ld = {p_ for p_ in types.get('HotelRoom', set()) | types.get('Room', set())}
rec(S, 'JSON-LD : HotelRoom/Room présent sur les fiches chambres', len(rooms_ld) >= 14, f'{len(rooms_ld)} pages')
# pages 404 multilingues
S = 'Pages 404 multilingues'
for lg in ('', 'en', 'es', 'it', 'de', 'ar', 'zh', 'ko', 'ru'):
    pth = f'/{lg + "/" if lg else ""}page-inexistante-audit-404/'
    st_, h_, body_, _t = fetch(pth)
    lang_ok = (f'lang="{lg}"' in body_.decode('utf-8', 'replace')[:300]) if lg else True
    rec(S, f'404 {lg or "fr"} : statut 404 et page localisée', st_ == 404 and lang_ok, f'{st_} lang_ok={lang_ok}')

# ---- 5. sitemap / robots ----
S = 'Sitemap et robots'
st, h, body, _t = fetch('/sitemap.xml')
urls = re.findall(r'<loc>([^<]+)</loc>', body.decode('utf-8', 'replace')) if st == 200 else []
rec(S, 'sitemap.xml accessible', st == 200 and bool(urls), f'{st}, {len(urls)} URL')
rec(S, 'sitemap : toutes les URL en production (www), sans doublon', all(u.startswith(PROD + '/') for u in urls) and len(set(urls)) == len(urls), f'{len(urls)} URL')
missing = [u for u in urls if urllib.parse.urlsplit(u).path not in pages and urllib.parse.urlsplit(u).path.rstrip('/') + '/' not in pages]
rec(S, 'sitemap : chaque URL correspond à une page du build', not missing, missing[:3])
st, h, body, _t = fetch('/robots.txt')
rec(S, 'robots.txt accessible', st == 200, st)
txt = body.decode('utf-8', 'replace')
rec(S, 'robots.txt déclare le sitemap de production', 'Sitemap: ' + PROD in txt, txt[:120].replace('\n', ' | '))

# ---- 6. redirections (CSV V9) ----
S = 'Redirections SEO (fichier V9)'
rows = list(csv.DictReader(open(a.csv, encoding='utf-8-sig'), delimiter=';'))
cases = []
for r in rows:
    if not r['ancienne_url'].startswith('http'):
        continue   # ancien sous-domaine sans schéma : règle conditionnée à l'hôte, non testable sur recette
    old = urllib.parse.urlsplit(r['ancienne_url']); code = r['code_http_prevu'].strip(); dest = r['nouvelle_destination'].strip()
    if code in ('301', '410'): cases.append((old.path + ('?' + old.query if old.query else ''), code, dest))
def redirect_case(c):
    path, code, dest = c
    st, h, _b, _t = fetch(urllib.parse.quote(path, safe='/?=&%'))
    loc = h.get('location', '')
    lp = urllib.parse.urlsplit(loc).path if loc else ''
    dp = urllib.parse.urlsplit(dest).path if dest.startswith(('/', 'http')) else dest
    ok = st == int(code) and (code == '410' or lp == dp)
    return ok, path, code, st, loc, dest
with cf.ThreadPoolExecutor(a.workers) as ex:
    rr = list(ex.map(redirect_case, cases))
bad = [x for x in rr if not x[0]]
rec(S, f'{len(cases)} cas 301/410 du fichier de mapping (code + chemin de destination)', not bad, f'{len(bad)} écarts : {[x[1:] for x in bad[:3]]}')
for r in rows:
    if r['code_http_prevu'].strip() == '302':
        p = urllib.parse.urlsplit(r['ancienne_url'])
        if p.hostname == 'he.legrandalcazar.com':
            anomalies.append(('information', 'Règle he.* (302 → /en/) : conditionnée à l\'hôte he.legrandalcazar.com, NON testable sur recette'))
            break
anomalies.append(('information', 'Règles des anciens sous-domaines de langue (conditionnées à l\'hôte) : non testables sur recette ; à vérifier après bascule DNS'))

# ---- 7. HotelRunner : analyse statique seulement ----
S = 'HotelRunner (statique, aucune requête vers HotelRunner)'
hr = {}
for path, p in info.items():
    for l in p.links:
        u = urllib.parse.urlsplit(l)
        if u.hostname and 'hotelrunner' in u.hostname: hr.setdefault(u.hostname, set()).add(path)
rec(S, 'Liens de réservation : uniquement vers le domaine HotelRunner attendu', all(h_.endswith('hotelrunner.com') for h_ in hr), {k: len(v) for k, v in hr.items()})

# ---- rapport ----
cnt = {k: sum(1 for r in results if r[2] == k) for k in ('OK', 'ÉCHEC', 'IGNORÉ', 'NON APPLICABLE')}
ok_n = cnt['OK']
out = [f'# Audit de préproduction (lecture seule) — {time.strftime("%d/%m/%Y %H:%M")}', '',
       f'Cible : `{a.base}` — {len(pages)} pages, {len(targets)} cibles internes, {len(cases)} cas de redirection. **Réussis : {cnt["OK"]} · Échoués : {cnt["ÉCHEC"]} · Ignorés : {cnt["IGNORÉ"]} · Non applicables : {cnt["NON APPLICABLE"]}** (les non applicables ne comptent pas comme réussis).',
       'Aucun identifiant n\'est enregistré dans ce rapport. Méthode : GET/HEAD uniquement ; aucun formulaire, e-mail, réservation ni appel HotelRunner.', '']
ICON = {'OK': '✅', 'ÉCHEC': '❌', 'IGNORÉ': '⏭', 'NON APPLICABLE': '➖'}
cur = None
for s_, n, ok, d in results:
    if s_ != cur: out += ['', f'## {s_}', '', '| Contrôle | Résultat | Détail |', '|---|---|---|']; cur = s_
    out.append(f'| {n} | {ICON[ok]} | {d.replace("|", "/")} |')
out += ['', '## Anomalies et observations', '']
out += [f'- **{g}** — {t}' for g, t in anomalies] or ['- aucune']
open(a.report, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(f"OK {cnt['OK']} · ÉCHEC {cnt['ÉCHEC']} · IGNORÉ {cnt['IGNORÉ']} · NON APPLICABLE {cnt['NON APPLICABLE']} ; rapport : {a.report}")
sys.exit(1 if cnt['ÉCHEC'] else 0)
