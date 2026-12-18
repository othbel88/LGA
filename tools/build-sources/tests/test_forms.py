#!/usr/bin/env python3
"""Formulaires et protections serveur, sur un serveur local avec interception des e-mails (aucun envoi réel).

Usage : python3 tests/test_forms.py http://127.0.0.1:8088 <racine servie> <journal des e-mails>
Le PHP local doit avoir `sendmail_path` redirigé vers un script qui ajoute chaque message au journal,
précédé d'une ligne commençant par « =====MAIL ». Ne jamais lancer ce contrôle contre un site en ligne.
"""
import base64, email.header, json, os, shutil, sys, urllib.error, urllib.parse, urllib.request

BASE, ROOT, LOG = sys.argv[1].rstrip('/'), sys.argv[2], sys.argv[3]
if urllib.parse.urlparse(BASE).hostname not in ('127.0.0.1', 'localhost', '::1'):
    sys.exit('Serveur local uniquement.')
CONFIG = os.path.join(os.path.dirname(os.path.abspath(ROOT)), 'lga-config.php')
if os.path.exists(CONFIG):
    sys.exit(f'{CONFIG} existe déjà : contrôle abandonné pour ne rien écraser.')
DEFAULT = 'legrandalcazar@gmail.com'
CATS = {'general': 'Contact général', 'reservation': 'Réservation', 'restaurant': 'Restaurant', 'bien-etre': 'Bien-être',
        'experiences': 'Expériences', 'transfert': 'Transfert', 'offre': 'Offre de séjour',
        'tarif': 'Garantie d’alignement tarifaire', 'partenariat': 'Partenariat', 'autre': 'Autre demande'}
failures, count = [], 0


def check(label, ok, detail=''):
    global count
    count += 1
    if not ok:
        failures.append(f'{label} {detail}'.strip())


def reset_limits():
    d = os.path.join(ROOT, 'api', '.rl')
    if os.path.isdir(d):
        for f in os.listdir(d):
            if f != '.htaccess':
                os.remove(os.path.join(d, f))


def request(path, data=None, origin=BASE, method=None):
    body = urllib.parse.urlencode(data).encode() if data is not None else None
    req = urllib.request.Request(BASE + path, data=body, method=method)
    if origin:
        req.add_header('Origin', origin)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(req, timeout=20) as r:
            code, raw = r.status, r.read()
    except urllib.error.HTTPError as e:
        code, raw = e.code, e.read()
    try:
        return code, json.loads(raw)
    except ValueError:
        return code, {}


def mails():
    if not os.path.exists(LOG):
        return []
    return open(LOG, encoding='utf-8', errors='replace').read().split('=====MAIL')[1:]


def parse(block):
    raw = block.split('\n', 1)[1].replace('\r\n', '\n')
    head, _, body = raw.partition('\n\n')
    msg = email.message_from_string(head + '\n\n')
    subject = ''.join(p.decode(c or 'utf-8') if isinstance(p, bytes) else p
                      for p, c in email.header.decode_header(msg.get('Subject', '')))
    return msg, subject, body


def form(**kw):
    d = {'categorie': 'general', 'prenom': 'Essai Local', 'email': 'essai@example.test', 'phone': '+212 600 000 000',
         'message': 'Message de contrôle local.', 'lang': 'fr', 'website': ''}
    d.update(kw)
    return d


def send(**kw):
    before = len(mails())
    code, j = request('/api/contact.php', form(**kw))
    after = mails()
    return code, j, after[before:]


def tree():
    out = set()
    for base, dirs, files in os.walk(ROOT):
        if os.path.relpath(base, ROOT).startswith(os.path.join('api', '.rl')):
            continue
        out.update(os.path.relpath(os.path.join(base, f), ROOT) for f in files)
    return out


files_before = tree()
reset_limits()

# 1. chaque catégorie : objet, corps et en-tête de routage portent le même identifiant
for cat, label in CATS.items():
    reset_limits()
    code, j, new = send(categorie=cat, message=f'Contrôle {cat}')
    check(f'catégorie {cat} : acceptée', code == 200 and j.get('ok') is True and len(new) == 1, f'({code} {j} {len(new)})')
    if new:
        msg, subject, body = parse(new[0])
        check(f'catégorie {cat} : objet', subject.startswith(f'[{label}] '), subject)
        check(f'catégorie {cat} : corps', f'Catégorie : {label} ({cat})' in body)
        check(f'catégorie {cat} : en-tête', msg.get('X-LGA-Category') == cat)
        check(f'catégorie {cat} : destinataire', msg.get('To') == DEFAULT, str(msg.get('To')))
        check(f'catégorie {cat} : réponse au visiteur', msg.get('Reply-To') == 'essai@example.test')

reset_limits()
code, j, new = send(categorie='Reservas', message='libellé traduit')
check('catégorie inconnue classée « autre »', code == 200 and new and parse(new[0])[0].get('X-LGA-Category') == 'autre')

# 2. dates et nombre de personnes
reset_limits()
code, j, new = send(categorie='reservation', date='2027-03-10', date_fin='2027-03-13', people='2', message='séjour')
body = parse(new[0])[2] if new else ''
check('séjour : arrivée, départ, personnes', all(t in body for t in ('Arrivée : 2027-03-10', 'Départ : 2027-03-13', 'Nombre de personnes : 2')), body)
code, j, new = send(categorie='restaurant', date='2027-03-10', date_fin='2027-03-13', heure='20:00', message='dîner')
body = parse(new[0])[2] if new else ''
check('restaurant : date et heure, sans départ', 'Date souhaitée : 2027-03-10 à 20:00' in body and 'Départ' not in body, body)
for end in ('2027-03-10', '2027-03-01'):
    code, j, new = send(categorie='reservation', date='2027-03-10', date_fin=end)
    check(f'départ {end} refusé', code == 422 and j.get('fields') == ['date_fin'] and not new, f'({code} {j})')

# 3. champs obligatoires
for label, kw, field in (('nom vide', {'prenom': ''}, 'prenom'), ('nom en espaces', {'prenom': '   '}, 'prenom'),
                         ('nom en balises', {'prenom': '<b></b>'}, 'prenom'), ('e-mail invalide', {'email': 'x@'}, 'email'),
                         ('message vide', {'message': '  '}, 'message')):
    reset_limits()
    code, j, new = send(**kw)
    check(f'{label} : refusé', code == 422 and field in j.get('fields', []) and not new, f'({code} {j})')

# 4. injection d'en-têtes
reset_limits()
code, j, new = send(prenom='A\r\nBcc: intrus@example.test', phone='1\nCc: intrus@example.test', message='injection')
if new:
    msg = parse(new[0])[0]
    check('aucun en-tête injecté', msg.get('Bcc') is None and msg.get('Cc') is None)
reset_limits()
code, j, new = send(email='a@example.test\r\nBcc: intrus@example.test')
check('adresse avec saut de ligne refusée', code == 422 and not new, str(code))

# 5. envois répétés
reset_limits()
c1, j1, n1 = send(message='doublon')
c2, j2, n2 = send(message='doublon')
check('envoi répété : un seul message', c1 == 200 and c2 == 200 and len(n1) == 1 and not n2 and j2.get('duplicate') is True, f'({c1} {c2} {j2})')
c3, j3, n3 = send(message='doublon, complété')
check('message modifié : envoyé', c3 == 200 and len(n3) == 1)

# 6. protections
reset_limits()
before = len(mails())
check('piège anti-robot', request('/api/contact.php', form(website='http://x'))[0] == 400)
check('autre origine', request('/api/contact.php', form(), origin='https://exemple.test')[0] == 403)
check('origine absente', request('/api/contact.php', form(), origin=None)[0] == 403)
check('méthode GET', request('/api/contact.php')[0] == 400)
check('aucun message pour les requêtes refusées', len(mails()) == before)
reset_limits()
codes = [send(message=f'limite {i}')[0] for i in range(6)]
check('limite : 5 par heure', codes == [200] * 5 + [429], str(codes))

# 7. routage futur, configuré hors du dossier public (fichier temporaire)
reset_limits()
try:
    with open(CONFIG, 'w') as f:
        f.write("<?php return ['routing' => ['restaurant' => 'restaurant@example.test', 'transfert' => 'adresse invalide']];\n")
    os.chmod(CONFIG, 0o644)
    for cat, to in (('restaurant', 'restaurant@example.test'), ('transfert', DEFAULT), ('general', DEFAULT)):
        code, j, new = send(categorie=cat, message=f'routage {cat}')
        got = parse(new[0])[0].get('To') if new else None
        check(f'routage {cat}', got == to, str(got))
finally:
    if os.path.exists(CONFIG):
        os.remove(CONFIG)

# 7bis. mode préproduction : un seul destinataire de test valide, sinon AUCUN envoi et AUCUN repli vers l'adresse de production
def strict(test_address):
    with open(CONFIG, 'w') as f:
        f.write("<?php return ['strict_test_routing' => true, 'test_address' => %s, 'routing' => ['general' => '%s']];\n"
                % ("null" if test_address is None else "'" + test_address + "'", DEFAULT))
    os.chmod(CONFIG, 0o644)
try:
    strict('moi@example.test'); reset_limits()
    code, j, new = send(message='préprod valide')
    got = parse(new[0])[0].get('To') if new else None
    check('préprod : envoi vers l\'adresse de test seulement', code == 200 and got == 'moi@example.test', f'({code} {got})')
    for label, val in (('absente', None), ('invalide', 'pas une adresse'), ('adresse de production', DEFAULT),
                       ('adresse de production en majuscules', DEFAULT.upper()), ('domaine du riad', 'x@legrandalcazar.com'),
                       ('sous-domaine du riad', 'x@mail.legrandalcazar.com'), ('liste', 'a@example.test,b@example.test'), ('vide', '')):
        strict(val); reset_limits()
        before = len(mails())
        code, j, new = send(message='préprod ' + label)
        check(f'préprod : adresse {label} => bloqué', code == 503 and j.get('ok') is False and len(mails()) == before, f'({code} {j} {len(new)})')
    # nom d'hôte « recette. » : bloqué même SANS aucun fichier de configuration (aucun repli possible)
    if os.path.exists(CONFIG):
        os.remove(CONFIG)
    reset_limits()
    before = len(mails())
    req = urllib.request.Request(BASE + '/api/contact.php', data=urllib.parse.urlencode(form(message='hôte recette')).encode())
    req.add_header('Host', 'recette.legrandalcazar.com'); req.add_header('Origin', 'https://recette.legrandalcazar.com')
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=20) as r:
            rc = r.status
    except urllib.error.HTTPError as e:
        rc = e.code
    check('préprod : hôte recette sans configuration => bloqué', rc == 503 and len(mails()) == before, str(rc))
    strict('moi@example.test'); reset_limits()
    check('préprod : champ invalide toujours 422', send(email='non')[0] == 422)
finally:
    if os.path.exists(CONFIG):
        os.remove(CONFIG)

# 7ter. chargement de la configuration de préproduction SANS variable d'environnement (cas constaté chez OVH : SetEnv non transmis à PHP)
PRE = os.path.join(os.path.dirname(os.path.abspath(ROOT)), 'lga-config-preprod.php')
if os.path.exists(PRE):
    sys.exit(f'{PRE} existe déjà : contrôle abandonné pour ne rien écraser.')
def send_as(host, path='/api/contact.php', **kw):
    data = form(**kw)
    req = urllib.request.Request(BASE + path, data=urllib.parse.urlencode(data).encode())
    req.add_header('Host', host); req.add_header('Origin', 'https://' + host); req.add_header('X-Forwarded-Proto', 'https')
    before = len(mails())
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=20) as r:
            rc, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        rc, body = e.code, e.read()
    return rc, body.decode('utf-8', 'replace'), mails()[before:]
def write(path, php):
    with open(path, 'w') as f: f.write(php)
    os.chmod(path, 0o644)
try:
    write(PRE, "<?php return ['strict_test_routing' => true, 'test_address' => 'moi@example.test', 'mail_from' => 'test-site@example.test'];\n")
    reset_limits()
    rc, body, new = send_as('recette.legrandalcazar.com', message='repli déterministe')
    got = parse(new[0])[0] if new else {}
    check('préprod : fichier lga-config-preprod.php trouvé sans variable (repli déterministe)', rc == 200 and got.get('To') == 'moi@example.test', f'({rc} {got.get("To")})')
    check('préprod : expéditeur configurable', 'test-site@example.test' in str(got.get('From')), str(got.get('From')))
    # aucune fuite vers l'adresse de production, même en cas d'erreur
    check('préprod : un seul message, destinataire de test', len(new) == 1 and DEFAULT not in new[0])
    # production : le fichier de préproduction est ignoré (routage par défaut inchangé)
    reset_limits()
    rc, body, new = send_as('www.legrandalcazar.com', message='production inchangée')
    got = parse(new[0])[0].get('To') if new else None
    check('production : le fichier de préproduction est ignoré', rc == 200 and got == DEFAULT, f'({rc} {got})')
    # expéditeur invalide => repli sur l'expéditeur du site, jamais d'injection d'en-tête
    write(PRE, "<?php return ['strict_test_routing' => true, 'test_address' => 'moi@example.test', 'mail_from' => \"x@example.test\\r\\nBcc: autre@example.test\"];\n")
    reset_limits()
    rc, body, new = send_as('recette.legrandalcazar.com', message='expéditeur invalide')
    check('préprod : expéditeur invalide ignoré, pas d\'injection', rc == 200 and new and 'Bcc' not in new[0] and 'no-reply@legrandalcazar.com' in new[0], f'({rc})')
    # fichier de préproduction absent mais fichier de PRODUCTION présent : jamais chargé depuis la recette => 503
    os.remove(PRE)
    write(CONFIG, "<?php return ['routing' => ['general' => 'prod-routage@example.test'], 'brevo' => ['api_key' => 'x', 'list_id' => 1, 'template_id' => 1, 'redirect_url' => 'https://example.test/']];\n")
    reset_limits()
    rc, body, new = send_as('recette.legrandalcazar.com', message='prod présent, préprod absent')
    check('préprod : configuration de production jamais utilisée depuis la recette', rc == 503 and not new, f'({rc} {len(new)})')
    # newsletter en recette : refusée même si Brevo est configuré (fichier de préproduction avec clés Brevo)
    write(PRE, "<?php return ['strict_test_routing' => true, 'test_address' => 'moi@example.test', 'brevo' => ['api_key' => 'x', 'list_id' => 1, 'template_id' => 1, 'redirect_url' => 'https://example.test/']];\n")
    reset_limits()
    req = urllib.request.Request(BASE + '/api/subscribe.php', data=urllib.parse.urlencode({'email': 'essai@example.test'}).encode())
    req.add_header('Host', 'recette.legrandalcazar.com'); req.add_header('Origin', 'https://recette.legrandalcazar.com')
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=20) as r: rc = r.status
    except urllib.error.HTTPError as e: rc = e.code
    check('préprod : newsletter toujours désactivée même avec Brevo configuré', rc == 503, str(rc))
    # GET sur le point d'accès : 400 (méthode refusée), aucun contenu
    reset_limits()
    rc, _b = request('/api/contact.php', origin=None)[:2]
    check('GET /api/contact.php => 400', rc == 400, str(rc))
finally:
    for f in (PRE, CONFIG):
        if os.path.exists(f): os.remove(f)

# 8. newsletter : sans Brevo, rien n'est enregistré ni confirmé
reset_limits()
before = len(mails())
code, j = request('/api/subscribe.php', {'email': 'essai@example.test'})
check('newsletter non configurée', code == 503 and j == {'status': 'not_configured'}, f'({code} {j})')
code, j = request('/api/subscribe.php', {'email': 'non'})
check('newsletter : adresse invalide', code == 422, str(code))
check('newsletter : autre origine', request('/api/subscribe.php', {'email': 'a@example.test'}, origin='https://exemple.test')[0] == 403)
check('newsletter : aucun e-mail', len(mails()) == before)

# 9. rien de nouveau dans le dossier public, aucune donnée lisible
added = tree() - files_before
check('aucun fichier créé dans le dossier public', not added, str(sorted(added)[:5]))
rl = os.path.join(ROOT, 'api', '.rl')
content = ''.join(open(os.path.join(rl, f), errors='replace').read() for f in os.listdir(rl) if f != '.htaccess')
check('aucune donnée personnelle sur le serveur', 'example.test' not in content and 'Essai' not in content)
for path in ('/api/.rl/', '/api/.rl/.htaccess', '/private/', '/lga-config.php'):
    code = request(path, origin=None)[0]
    check(f'{path} inaccessible', code in (403, 404, 410), str(code))
reset_limits()

print(f'{count - len(failures)}/{count} contrôles réussis')
for f in failures:
    print('  ÉCHEC', f)
sys.exit(1 if failures else 0)
