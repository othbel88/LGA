#!/usr/bin/env python3
"""Test local du .htaccess de PRÉPRODUCTION (Apache 2.4 local — pas OVH).
Simule le répartiteur de charge OVH par l'en-tête X-Forwarded-Proto. Crée un hôte virtuel temporaire (port 8091) et un
fichier de mots de passe temporaire (mot de passe de test, sans rapport avec la recette), puis nettoie.
Usage (root, apache2 installé) : python3 test_preprod_htaccess.py <dossier du site construit> <htaccess.preprod.header>"""
import os, sys, shutil, subprocess, http.client, base64

SITE, HEADER = sys.argv[1], sys.argv[2]
FOOTER = HEADER.replace('.header', '.footer')
DOC, PWF, CONF, PORT = '/tmp/pre3', '/tmp/htp3', '/etc/apache2/sites-available/pre3.conf', 8091
USER, PW = 'recette', 'mot-de-passe-de-test-local-uniquement'
HOST = 'recette.legrandalcazar.com'
ok = bad = 0

def check(name, cond, extra=''):
    global ok, bad
    if cond: ok += 1
    else: bad += 1; print('ÉCHEC :', name, extra)

def req(method, path, headers=None, body=None, auth=None):
    h = {'Host': HOST}
    h.update(headers or {})
    if auth: h['Authorization'] = 'Basic ' + base64.b64encode(f'{auth[0]}:{auth[1]}'.encode()).decode()
    c = http.client.HTTPConnection('127.0.0.1', PORT, timeout=20)
    c.request(method, path, body=body, headers=h)
    r = c.getresponse(); data = r.read(); hd = {k.lower(): v for k, v in r.getheaders()}
    c.close(); return r.status, hd, data

def setup():
    shutil.rmtree(DOC, ignore_errors=True); shutil.copytree(SITE, DOC)
    # .htaccess préprod = en-tête + .htaccess du site ; le chemin du fichier de mots de passe est remplacé (test local)
    head = open(HEADER, encoding='utf-8').read().replace('/home/mstmlap/.htpasswd-lga', PWF)
    head = '\n'.join(l for l in head.split('\n') if not l.startswith('SetEnv LGA_CONFIG_FILE'))
    open(os.path.join(DOC, '.htaccess'), 'w', encoding='utf-8').write(head + open(os.path.join(SITE, '.htaccess'), encoding='utf-8').read() + open(FOOTER, encoding='utf-8').read())
    open(os.path.join(DOC, '.deploy-marker'), 'w').close()
    h = subprocess.run(['php', '-r', '$p=rtrim(fgets(STDIN),"\n"); echo "recette:".password_hash($p,PASSWORD_BCRYPT)."\n";'],
                       input=PW, capture_output=True, text=True, check=True).stdout
    open(PWF, 'w').write(h); os.chmod(PWF, 0o644)
    subprocess.run(['chmod', '-R', 'a+rX', DOC])
    open(CONF, 'w').write(f'Listen {PORT}\n<VirtualHost *:{PORT}>\n DocumentRoot {DOC}\n <Directory {DOC}>\n  AllowOverride All\n  Require all granted\n </Directory>\n</VirtualHost>\n')
    subprocess.run(['a2ensite', 'pre3'], capture_output=True)
    subprocess.run(['apachectl', 'restart'], capture_output=True)

def teardown():
    subprocess.run(['a2dissite', 'pre3'], capture_output=True)
    for p in (CONF, PWF):
        if os.path.exists(p): os.remove(p)
    shutil.rmtree(DOC, ignore_errors=True)
    subprocess.run(['apachectl', 'restart'], capture_output=True)

setup()
try:
    import time; time.sleep(1.5)
    HTTPS = {'X-Forwarded-Proto': 'https'}
    A = (USER, PW)
    TARGET = 'https://' + HOST
    # --- requêtes HTTP (aucun X-Forwarded-Proto) : redirection AVANT toute authentification ---
    for path in ('/', '/services', '/en/', '/api/contact.php', '/.htaccess', '/.deploy-marker', '/inexistant', '/a%20b?x=1&y=2'):
        s, h, d = req('GET', path)
        check(f'HTTP GET {path} => 301', s == 301, s)
        check(f'HTTP GET {path} => Location HTTPS recette', h.get('location', '').startswith(TARGET + path.split('?')[0].replace('%20', '%20')), h.get('location'))
        check(f'HTTP GET {path} => pas de WWW-Authenticate', 'www-authenticate' not in h)
        check(f'HTTP GET {path} => noindex', 'noindex' in h.get('x-robots-tag', ''))
        check(f'HTTP GET {path} => aucun contenu du site', b'<html' not in d.lower() or b'moved permanently' in d.lower(), len(d))
    s, h, d = req('GET', '/services?x=1&y=2')
    check('HTTP : la chaîne de requête est conservée', h.get('location', '').endswith('/services?x=1&y=2'), h.get('location'))
    s, h, d = req('GET', '/', auth=A)
    check('HTTP avec identifiants valides : toujours une redirection (jamais de contenu)', s == 301, s)
    s, h, d = req('POST', '/api/contact.php', body='a=b', headers={'Content-Type': 'application/x-www-form-urlencoded'})
    check('HTTP POST => 301 (aucun traitement du formulaire)', s == 301, s)
    s, h, d = req('GET', '/', headers={'Host': 'evil.example'})
    check('HTTP avec Host falsifié : redirection vers l\'adresse FIXE (pas de redirection ouverte)', h.get('location', '').startswith(TARGET + '/'), h.get('location'))
    s, h, d = req('GET', '/', headers={'X-Forwarded-Proto': 'http'})
    check('X-Forwarded-Proto: http => 301', s == 301, s)
    for v in ('HTTPS', 'https, http', 'http,https', ''):
        s, h, d = req('GET', '/', headers={'X-Forwarded-Proto': v}, auth=A)
        check(f'X-Forwarded-Proto « {v} » : jamais de contenu (échec fermé)', s in (301, 401) and b'Le Grand Alcazar' not in d[:0] and not (s == 200), s)
    # --- requêtes HTTPS (via répartiteur) ---
    s, h, d = req('GET', '/', headers=HTTPS)
    check('HTTPS sans identifiants => 401', s == 401, s)
    check('HTTPS sans identifiants => WWW-Authenticate Basic', h.get('www-authenticate', '').startswith('Basic'))
    check('HTTPS 401 => noindex', 'noindex, nofollow, noarchive' in h.get('x-robots-tag', ''))
    s, h, d = req('GET', '/', headers=HTTPS, auth=(USER, 'mauvais'))
    check('HTTPS mauvais mot de passe => 401', s == 401, s)
    s, h, d = req('GET', '/', headers=HTTPS, auth=('autre', PW))
    check('HTTPS mauvais identifiant => 401', s == 401, s)
    s, h, d = req('GET', '/', headers=HTTPS, auth=A)
    check('HTTPS identifiants valides => 200 + contenu', s == 200 and len(d) > 1000, (s, len(d)))
    check('HTTPS 200 => HSTS court (300 s) en préproduction', h.get('strict-transport-security') == 'max-age=300', h.get('strict-transport-security'))
    check('HTTPS 200 => noindex', 'noindex, nofollow, noarchive' in h.get('x-robots-tag', ''))
    for path in ('/en/', '/ar/', '/zh/', '/ru/', '/sitemap.xml', '/robots.txt'):
        s, h, d = req('GET', path, headers=HTTPS, auth=A)
        check(f'HTTPS authentifié {path} => 200', s == 200, s)
        s, h, d = req('GET', path, headers=HTTPS)
        check(f'HTTPS non authentifié {path} => 401', s == 401, s)
    s, h, d = req('GET', '/services', headers=HTTPS, auth=A)
    check('HTTPS : les redirections du site restent dans l\'hôte recette (pas de saut vers www)', 'www.legrandalcazar.com' not in h.get('location', ''), h.get('location'))
    s, h, d = req('GET', '/.htaccess', headers=HTTPS, auth=A)
    check('HTTPS authentifié : .htaccess non lisible', s in (403, 404), s)
    for hidden in ('/.deploy-marker', '/.htpasswd-lga', '/.git/config', '/.env'):
        s, h, d = req('GET', hidden, headers=HTTPS, auth=A)
        check(f'HTTPS authentifié : {hidden} refusé/absent', s in (403, 404), s)
    s, h, d = req('GET', '/.htaccess', headers=HTTPS)
    check('HTTPS non authentifié : .htaccess => 401 ou 403', s in (401, 403), s)
    # en-tête falsifié : « https » forgé sans identifiants ne donne JAMAIS accès
    s, h, d = req('GET', '/', headers=HTTPS)
    check('X-Forwarded-Proto: https forgé, sans identifiants => 401 (aucun contournement)', s == 401, s)
    s, h, d = req('GET', '/api/contact.php', headers={'X-Forwarded-Proto': 'https', 'Origin': 'https://evil.example'})
    check('API non authentifiée => 401', s == 401, s)
    # absence de boucle : suivre la redirection HTTP, puis la requête HTTPS correspondante
    s, h, d = req('GET', '/en/')
    loc = h.get('location', ''); path = loc.replace(TARGET, '')
    s2, h2, d2 = req('GET', path, headers=HTTPS)
    check('Pas de boucle : HTTP -> 301 -> HTTPS -> 401 (puis 200 authentifié)', s == 301 and s2 == 401, (s, s2))
    s3, h3, d3 = req('GET', path, headers=HTTPS, auth=A)
    check('Pas de boucle : HTTPS authentifié après redirection => 200', s3 == 200, s3)
finally:
    teardown()
print(f'{ok}/{ok+bad} contrôles réussis' if not bad else f'{bad} ÉCHEC(S) sur {ok+bad}')
sys.exit(1 if bad else 0)
