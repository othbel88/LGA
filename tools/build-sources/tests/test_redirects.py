#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Teste les redirections, les erreurs et les en-têtes sur un serveur Apache LOCAL servant le build.

    python3 test_redirects.py http://127.0.0.1:8088 [--report ../../REDIRECTIONS.md]

Chaque ancienne adresse doit répondre en un seul saut (301 vers une page en 200, dans la même langue) ou en 410.
Le domaine officiel est simulé par l'en-tête Host : aucune requête ne sort de la machine.
"""
import http.client
import os
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'build'))
import redirects as RDR  # noqa: E402
import commercial as C  # noqa: E402

BASE = urllib.parse.urlsplit(sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8088')
REPORT = sys.argv[sys.argv.index('--report') + 1] if '--report' in sys.argv else None
PROD = {'Host': 'www.legrandalcazar.com', 'X-Forwarded-Proto': 'https'}
failures, count = [], 0


def get(path, headers=PROD, encoded=False):
    c = http.client.HTTPConnection(BASE.hostname, BASE.port, timeout=10)
    c.request('GET', path if encoded else urllib.parse.quote(path, safe='/?=&%'), headers=headers)
    r = c.getresponse()
    body = r.read()
    return r.status, r.getheader('Location'), dict((k.lower(), v) for k, v in r.getheaders()), body


def expect(label, cond, detail=''):
    global count
    count += 1
    if not cond:
        failures.append(f'{label} {detail}')


# 1. anciennes adresses : un seul saut, destination en 200, même langue
rows = []
for old, new, lang, kind, note in RDR.mapping():
    results = []
    for variant in {old, old + '/'}:
        s, loc, _h, body = get(variant)
        if new is None:
            ok = s == 410
            expect(variant, ok, f'→ {s} (410 attendu)')
        else:
            ok = s == 301 and loc == C.SITE + new
            if ok:
                s2 = get(new)[0]
                ok = s2 == 200
            expect(variant, ok, f'→ {s} {loc} (301 {C.SITE + new} attendu)')
        results.append(ok)
    rows.append((old, new, lang, kind, note, all(results)))
    if old.startswith('/en/') or old.count('/') == 1:
        # les paramètres de campagne sont conservés
        if new:
            loc = get(old + '?utm_source=test')[1] or ''
            expect(old, loc.endswith('?utm_source=test'), f'paramètres perdus : {loc}')

# 1 bis. inventaire de l'audit : chaque adresse aboutit (directement ou en un seul saut) ou répond 410
inventory = RDR.inventory()
mapped = {r[0] for r in rows}
kept, gone = [], sum(1 for r in rows if r[0] in inventory and r[1] is None)
moved = sum(1 for r in rows if r[0] in inventory and r[1] is not None)
expect('inventaire : 173 adresses distinctes', len(inventory) == 173, str(len(inventory)))
for old in inventory:
    if old in mapped:
        continue
    s_, loc, _h, _b = get(old)
    ok = s_ == 200
    if s_ == 301 and loc == C.SITE + old + '/':
        ok = get(old + '/')[0] == 200
    expect(f'inventaire {old}', ok, f'→ {s_} {loc}')
    kept.append((old, old if old.endswith('/') else old + '/', s_, ok))

# 2. pages conservées : réponse directe, ou un seul saut pour la barre finale
for l in C.LANGS:
    p = RDR.prefix(l)
    for slug in ('', 'notre-histoire', 'suites-chambres-1', 'restaurant', 'commentaires-et-distinctions', 'contact'):
        new = f'{p}/{slug}/' if slug else f'{p}/'
        expect(new, get(new)[0] == 200)
        if slug or p:
            s, loc, _h, _b = get(new[:-1])
            expect(new[:-1], s == 301 and loc == C.SITE + new, f'→ {s} {loc}')

# 3. domaine officiel : un seul saut vers https://www, y compris pour les anciennes adresses
for headers in ({'Host': 'legrandalcazar.com'}, {'Host': 'www.legrandalcazar.com'}, {'Host': 'legrandalcazar.com', 'X-Forwarded-Proto': 'https'}):
    for path, new in (('/en/restaurant/', '/en/restaurant/'), ('/de/fès-gourmet', '/de/restaurant/'), ('/zh/contact', '/zh/contact/')):
        s, loc, _h, _b = get(path, headers)
        expect(f'{headers} {path}', s == 301 and loc == C.SITE + new, f'→ {s} {loc}')

# 4. adresse temporaire ou locale : aucune redirection forcée vers HTTPS ou vers le domaine officiel
for host in ('temporaire.cluster.example', f'{BASE.hostname}:{BASE.port}'):
    s, loc, _h, _b = get('/en/restaurant/', {'Host': host})
    expect(f'hôte {host}', s == 200, f'→ {s} {loc}')
    s, loc, _h, _b = get('/en/suites-chambres', {'Host': host})
    expect(f'hôte {host} (ancienne adresse)', s == 301 and urllib.parse.urlsplit(loc).netloc.split(':')[0] == host.split(':')[0]
           and loc.startswith('http://') and loc.endswith('/en/suites-chambres-1/'), f'→ {s} {loc}')

# 5. pages introuvables : vrai statut 404, dans la langue du chemin
for l in C.LANGS:
    p = RDR.prefix(l)
    for path in (f'{p}/page-inexistante', f'{p}/dossier/page-inexistante.html'):
        s, loc, _h, body = get(path)
        expect(path, s == 404 and f'<html lang="{l}"'.encode() in body and b'e404' in body, f'→ {s} {loc}')
for path in ('/service-page/inconnue', '/zh-cn/inconnue', '/fr/inconnue'):
    expect(path, get(path)[0] == 404, f'→ {get(path)[:2]}')

# 6. fichiers protégés et en-têtes
for path in ('/api/config.php', '/api/guard.php', '/.htaccess', '/api/subscribers.csv', '/lga-config.php'):
    s = get(path)[0]
    expect(path, s in (403, 404), f'→ {s}')
_s, _l, h, _b = get('/')
csp = h.get('content-security-policy', '')
expect('CSP', "default-src 'self'" in csp and "script-src 'self'" in csp and "script-src 'self' 'unsafe-inline'" not in csp, csp[:120])
expect('CSP sans domaine inutile', not any(x in csp for x in ('googleapis', 'gstatic', 'tripadvisor', 'jscache', 'tacdn', 'infcdn')))
expect('HSTS en HTTPS', 'strict-transport-security' in h)
expect('HSTS absent en HTTP local', 'strict-transport-security' not in get('/', {'Host': 'localhost'})[2])
for k in ('x-content-type-options', 'referrer-policy', 'x-frame-options', 'permissions-policy'):
    expect(k, k in h)
expect('cache HTML', h.get('cache-control') == 'no-cache', h.get('cache-control'))
page = get('/')[3].decode()
import re  # noqa: E402
css = re.search(r'href="(/css/style\.css\?v=[^"]+)"', page).group(1)
_s, _l, h, _b = get(css, {**PROD, 'Accept-Encoding': 'gzip'})
expect('cache et compression CSS', 'max-age=31536000' in h.get('cache-control', '') and h.get('content-encoding') == 'gzip', str(h))
resp = re.search(r'(/assets/media/_resp/[^" ,]+\.webp)', page).group(1)
_s, _l, h, _b = get(resp)
expect('cache d’un an des images dérivées', _s == 200 and 'immutable' in h.get('cache-control', ''), h.get('cache-control'))
_s, _l, h, _b = get('/assets/img/favicon-512.png')
expect('cache de 30 jours des autres images', h.get('cache-control') == 'public, max-age=2592000', h.get('cache-control'))
expect('robots.txt', b'Sitemap: https://www.legrandalcazar.com/sitemap.xml' in get('/robots.txt')[3])

if REPORT:
    out = ['# Redirections de migration (anciennes adresses Wix)', '',
           'Fichier généré par `build-sources/tests/test_redirects.py --report` à partir de `build/redirects.py`.',
           'Testé sur un Apache local ; **rien n’est actif sur le site Wix**. À compléter avec Search Console avant la bascule.', '',
           '| Ancienne adresse | Nouvelle adresse | Langue | Type | Test local | Commentaire |', '| --- | --- | --- | --- | --- | --- |']
    for old, new, lang, kind, note, ok in rows:
        out.append(f'| `{old}` | {"`" + new + "`" if new else "410 (supprimée)"} | {lang} | {kind} | {"réussi" if ok else "ÉCHEC"} | {note} |')
    out += ['', '## Inventaire de l’audit (174 entrées, 173 adresses distinctes)', '',
            f'{moved} redirigées et {gone} supprimées (410), détaillées ci-dessus ; {len(kept)} conservées, ci-dessous. '
            'Le tableau précédent couvre aussi des variantes ajoutées par précaution.', '',
            '| Adresse conservée | Réponse | Test local |', '| --- | --- | --- |']
    for old, new, st, ok in kept:
        out.append(f'| `{old}` | {"directe" if st == 200 else "301 vers `" + new + "`"} | {"réussi" if ok else "ÉCHEC"} |')
    open(REPORT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')

print(f'{count - len(failures)}/{count} vérifications réussies — {len(rows)} anciennes adresses')
for f in failures[:25]:
    print('  ÉCHEC', f)
sys.exit(1 if failures else 0)
