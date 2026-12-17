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
ap.add_argument('--site-dir', required=True, help='dossier du site construit (liste des 261 pages)')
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


def rec(section, name, ok, detail=''):
    results.append((section, name, bool(ok), str(detail)[:300]))
    if not ok:
        anomalies.append((section, f'{name} — {detail}'))


def fetch(path, method='GET', auth=True, extra=None, timeout=25):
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
        s.robots = None; s.og = set(); s.jsonld = 0; s._t = False; s._ld = False; s.imgs_noalt = 0; s.lang = None; s.dir = None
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
            if p.startswith('og:'): s.og.add(p)
        if t == 'script':
            if d.get('type') == 'application/ld+json': s.jsonld += 1
            if d.get('src'): s.assets.append(d['src'])
        if t == 'a' and d.get('href'): s.links.append(d['href'])
        if t in ('img', 'source', 'video') and d.get('src'): s.assets.append(d['src'])
        if t == 'img' and d.get('alt') is None: s.imgs_noalt += 1
    def handle_endtag(s, t):
        if t == 'title': s._t = False
    def handle_data(s, x):
        if s._t: s.title += x


# ---- 0. pages attendues (liste du build) ----
pages = []
for root, _d, files in os.walk(a.site_dir):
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
st, h, body, t = fetch('/')
rec(S, 'Accueil avec identifiants → 200', st == 200, st)
for k, want in (('x-content-type-options', 'nosniff'), ('x-robots-tag', 'noindex'), ('content-security-policy', ''), ('strict-transport-security', ''), ('referrer-policy', ''), ('permissions-policy', '')):
    rec(S, f'En-tête {k}', k in h and want in h[k], h.get(k, 'absent')[:120])
if 'strict-transport-security' in h:
    m = re.search(r'max-age=(\d+)', h['strict-transport-security'])
    if m and int(m.group(1)) > 86400:
        anomalies.append(('non bloquante', f'HSTS max-age={m.group(1)} envoyé sur la recette (hôte de test) : envisager une valeur courte en préproduction'))
rec(S, 'Compression gzip active', 'gzip' in h.get('content-encoding', '') or a.emulate_lb, h.get('content-encoding', 'aucune'))

# ---- 2. chemins sensibles ----
S = 'Sécurité : chemins sensibles'
for p in ('/.htaccess', '/.htpasswd-lga', '/.deploy-marker', '/.git/config', '/.git/HEAD', '/tools/', '/tools/deploy/deploy-preprod.sh', '/api/', '/api/.rl/', '/api/lga-config.php',
          '/lga-config-preprod.php', '/lga-config.php', '/.env', '/backup-preprod/', '/wp-login.php', '/api/contact.php'):
    st, h, body, _t = fetch(p)
    ok = st in (403, 404, 405, 410) or (p == '/api/contact.php' and st in (405, 400, 403)) or (p == '/.deploy-marker' and st in (200, 403, 404) and len(body) == 0)
    rec(S, f'GET {p} (attendu 403/404/405 ; marqueur vide toléré)', ok and b'<?php' not in body and b'password' not in body.lower()[:2000], st)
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
ok_n = sum(1 for r in results if r[2])
out = [f'# Audit de préproduction (lecture seule) — {time.strftime("%d/%m/%Y %H:%M")}', '',
       f'Cible : `{a.base}` — {len(pages)} pages, {len(targets)} cibles internes, {len(cases)} cas de redirection. **{ok_n}/{len(results)} contrôles réussis.**',
       'Aucun identifiant n\'est enregistré dans ce rapport. Méthode : GET/HEAD uniquement ; aucun formulaire, e-mail, réservation ni appel HotelRunner.', '']
cur = None
for s_, n, ok, d in results:
    if s_ != cur: out += ['', f'## {s_}', '', '| Contrôle | Résultat | Détail |', '|---|---|---|']; cur = s_
    out.append(f'| {n} | {"✅" if ok else "❌"} | {d.replace("|", "/")} |')
out += ['', '## Anomalies et observations', '']
out += [f'- **{g}** — {t}' for g, t in anomalies] or ['- aucune']
open(a.report, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(f'{ok_n}/{len(results)} contrôles réussis ; rapport : {a.report}')
sys.exit(0 if ok_n == len(results) else 1)
