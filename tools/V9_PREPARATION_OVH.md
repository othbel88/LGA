# Préparation technique OVHcloud — rapport révisé (17/12/2026)

Statut : **plan soumis à validation. Rien n'est déployé, aucun DNS modifié, aucun secret créé, aucun service payant.**
Légende : [V] vérifié (par Othmane depuis son Mac, ou dépôt) · [D] documentation officielle lue · [H] hypothèse · [A] à vérifier.

## 1. Preuves OVH (contrôles SSH en lecture seule, exécutés par Othmane)
| Constat | Statut |
|---|---|
| `ssh lga-ovh` fonctionne ; répertoire de travail `/home/mstmlap` (`/homez.1566/mstmlap` = lien symbolique vers lui) | [V] |
| `www/` présent (755), **sans site** ; seul fichier : `index.html` = **lien symbolique** vers `/home/ovh/shared/__ovh/fr/welcome.html` | [V] |
| `.ovhconfig` à la racine | [V] |
| PHP **CLI** 8.4.28 ; extensions curl, json, mbstring, openssl | [V] CLI seulement — **ne valide pas PHP en environnement web** [A] |
| `lga-config.php` absent (normal) | [V] |
| Disque : chiffres du stockage **partagé** (13 To), pas ton quota de 250 Go | [V] ; quota réel [A] |
| Journaux : `~/logs` introuvable ; emplacement à déterminer (manager OVH → Statistiques et logs) | [A] |
Aucune modification n'a été faite sur OVH.
Reste à vérifier : PHP **web** (version dans le manager + `.ovhconfig`, `phpinfo` temporaire protégé), `mail()` réel, modules Apache `mod_headers`/`mod_deflate`/`mod_rewrite` (effet visible via `curl -I`), quota réel, empreinte de clé d'hôte SSH comparée à une source OVH officielle (précaution restante).

## 2. Faits d'hébergement fournis
Web Pro actif jusqu'au 16/12/2030, cluster 130 (Gravelines), SSH `ssh.cluster130.hosting.ovh.net`, SFTP `ftp.cluster130.hosting.ovh.net`, utilisateur `mstmlap`, port 22, IPv4 145.239.37.162, IPv6 2001:41d0:301::30.

## 3. Audit du site (dépôt) — inchangé
Site statique 9 langues ; PHP limité à `/api` (`contact.php` via `mail()`, `subscribe.php` via Brevo, `guard.php`, `config.php`) ; secrets hors dépôt dans `lga-config.php` placé dans le dossier **parent** de la racine web (clés : `routing`, `brevo`), chemin surchargeable par la variable `LGA_CONFIG_FILE` ; `.htaccess` (redirections 301, canonique www, HTTP→HTTPS, 404 par langue, en-têtes de sécurité dont CSP/HSTS, cache, DEFLATE) ; canonical/hreflang/sitemap 225 URL/robots/JSON-LD/OG en place. Détail : version précédente de ce document et `V8_SECURITE_FORMULAIRES.md`, `CSP.md`. Limites HotelRunner connues : pas de lien profond par chambre, chinois traditionnel, `child_count:?` en arabe, plafonds invités par chambre, multi-onglets.
**Point d'attention `.htaccess` :** il force `www.legrandalcazar.com` et HTTPS ; sur toute autre adresse (technique ou préprod) il **renverrait vers la production (Wix)** → à neutraliser en préprod (§6).

## 4. SSL — correction du plan
**Contrainte officielle [D]** : un certificat Let's Encrypt gratuit se demande depuis Web Cloud → Hébergements → SSL ; chaque (sous-)domaine doit **pointer vers l'IP de l'hébergement**, être **déclaré** sur un site de l'hébergement, et ne pas avoir déjà de certificat ; délai « plusieurs heures » (statut « En création » puis « Actif ») ; activé par défaut pour les nouveaux domaines depuis le 06/08/2025. Le plan initial (« certificat actif avant bascule ») est donc **irréaliste pour les noms de production** : le certificat ne peut être émis qu'une fois le DNS pointé.
**Ce que je n'ai pas pu établir** : si OVH propose une validation alternative (DNS-01) ou une émission anticipée pour un domaine encore pointé ailleurs — **non documenté dans la page lue** ; à demander au support OVH (demande gratuite, hors ticket `CS17397053` réservé à LGA PILOT). Aucun achat de certificat n'est prévu ni nécessaire.
**Procédure réaliste, réduisant la coupure HTTPS :**
1. **Répétition générale** sur un sous-domaine neuf `recette.legrandalcazar.com` (§5) : prouve la chaîne déclaration → pointage → Let's Encrypt → HTTPS, et mesure le délai réel. (Nécessite d'ajouter un enregistrement DNS : **autorisation explicite requise**.)
2. Déclarer **à l'avance** dans le multisite tous les noms de production (apex, `www`, `fr`…`ru`, `he`) vers le même dossier racine, **sans appliquer** la reconfiguration DNS automatique (choisir la configuration manuelle) ; vérifier dans le manager que la déclaration est acceptée avant pointage [A].
3. Zone DNS déjà chez OVH (scénario C) et TTL à 300 s depuis 48 h → à la bascule, un seul geste (A/CNAME) fait pointer **tous** les noms.
4. Immédiatement après, activer Let's Encrypt pour tous les noms (SAN) en une demande ; fenêtre à faible trafic (nuit, Maroc) ; surveiller « En création → Actif ».
5. Tant que le certificat n'est pas actif : le site doit rester joignable ; en cas d'attente > 2 h ou d'erreur → **retour arrière** (remettre A/CNAME de l'étape 1) plutôt que d'exposer des visiteurs à une alerte de sécurité.
6. HSTS n'est émis par `.htaccess` que lorsque la requête est en HTTPS : pas de verrouillage prématuré. Les anciens sous-domaines sont dans le même certificat (SAN) et redirigent en 301 (`V9_PLAN_DNS_SEO.md` §5).
Risque résiduel assumé : une fenêtre d'avertissement HTTPS possible entre le pointage et l'émission du certificat. Elle ne peut pas être supprimée, seulement réduite et rendue réversible.

## 4bis. SSL — recherche de validation alternative / installation anticipée (17/12/2026)
**Résultat de la recherche** [D] : OVH propose 4 solutions : Let's Encrypt (gratuit), Sectigo DV et EV (payants : DV ≈ 54,99 € HT/an affiché par OVH — **non souscrit, non nécessaire**), et **installation d'un certificat personnalisé**. Les guides de gestion et d'activation indiquent, pour les solutions OVH, que le nom doit **pointer vers l'IP de l'hébergement**. Une émission anticipée par OVH pour un nom encore servi ailleurs n'est **pas documentée** [silence].
**Piste d'installation anticipée sans achat** [H, à valider] : obtenir un certificat Let's Encrypt **hors OVH**, sur ton Mac, par validation **DNS-01** (enregistrement TXT `_acme-challenge` temporaire), puis l'**importer** dans OVH (« certificat SSL personnalisé »), avant la bascule. Avantages : HTTPS valide dès le pointage, y compris pour les sous-domaines de langue (un seul certificat multi-noms). Contraintes : (1) l'ajout du TXT est une **modification DNS** (zone Wix aujourd'hui) → **autorisation explicite requise** ; (2) la clé privée est générée et conservée **sur ton Mac**, jamais transmise à Claude ni commitée ; (3) renouvellement manuel tous les 90 jours tant qu'OVH n'a pas pris le relais (passer ensuite au Let's Encrypt OVH, la doc OVH précisant que la désactivation d'un certificat ne doit pas rendre les sites inaccessibles) ; (4) **non confirmé** : OVH accepte-t-il l'import et son association à des noms qui ne pointent pas encore vers lui ? À tester d'abord sur `recette.legrandalcazar.com`, puis à demander au support OVH. Aucun essai n'a été fait.
**Ordre de préférence** : (1) import anticipé si le test sur `recette.` réussit ; (2) Let's Encrypt OVH après pointage avec critères d'annulation stricts ; (3) jamais Sectigo (payant).
**Critères stricts d'annulation à la bascule** (retour immédiat aux enregistrements précédents, TTL 300 s, si l'un est vrai) : (a) certificat non « Actif » 30 min après le pointage (si import anticipé : le certificat n'est pas présenté sur `www` ou l'apex) ; (b) un seul nom (`www`, apex, ou sous-domaine de langue) en erreur de certificat ; (c) un code 5xx sur l'accueil ou une page de langue ; (d) formulaires de contact en échec ; (e) mail entrant ou sortant perturbé ; (f) boucle ou chaîne de redirections sur les tests de référence ; (g) HotelRunner : lien de réservation d'une des 9 langues en erreur. Fenêtre de bascule choisie à faible trafic, avec toutes les sauvegardes faites et quelqu'un disponible pour revenir en arrière ; pas de bascule un vendredi soir ou veille de week-end.

## 5. Préproduction — procédure détaillée (non exécutée)
**Adresse HTTPS valide : décision d'Othmane (17/12/2026) = `recette.legrandalcazar.com`**, pointé vers 145.239.37.162, certificat Let's Encrypt OVH (répétition du §4) — ajoute un enregistrement DNS (A, TTL 300) dans la zone Wix actuelle : **autorisation distincte à demander le moment venu**, non accordée à ce jour. Option écartée : adresse technique `mstmlap.cluster130.hosting.ovh.net` : si son HTTPS est valide (`curl -sI https://mstmlap.cluster130.hosting.ovh.net/` sans erreur de certificat) [A], aucun DNS n'est touché ; sinon retenir (a).
1. **Sauvegarde de l'état initial** (lecture seule) :
```
ssh lga-ovh 'mkdir -p ~/backup-pre-v9 && cp -a ~/.ovhconfig ~/backup-pre-v9/ && ls -la ~/www > ~/backup-pre-v9/www-listing.txt && readlink ~/www/index.html > ~/backup-pre-v9/index-symlink-target.txt'
scp -r lga-ovh:backup-pre-v9 ~/Desktop/lga-backup-ovh-$(date +%F)
```
   Compléter par une capture du manager (multisite, SSL, mails, PHP) et l'export Wix déjà fourni.
2. **Dossier isolé** : créer `~/www-preprod` (hors `www/`) ; le déclarer dans le multisite (sous-domaine de recette) avec ce dossier racine. Le dossier `www/` de production reste intact.
3. **Piège du lien symbolique `index.html`** : dans `www/` **et** dans tout dossier créé par OVH, `index.html` est un lien vers un fichier partagé OVH. Un envoi SFTP qui « écrit à travers » le lien tente de modifier un fichier hors de ton espace (refus ou comportement imprévisible). Avant tout transfert : `ssh lga-ovh 'cd ~/www-preprod && [ -L index.html ] && rm index.html'` (supprime le **lien**, jamais sa cible ; ne pas ajouter de `/` final) ; consigner la cible (étape 1). Côté Mac, utiliser `rsync` sans `-L` : un fichier régulier remplace le lien.
4. **Protection** (`.htaccess` du dossier préprod, avant tout contenu) : authentification Basic avec `.htpasswd` placé **hors** dossier public, créé **par toi** sur le serveur (`htpasswd -c ~/.htpasswd-lga recette`, mot de passe saisi par toi, jamais communiqué) ; `Header set X-Robots-Tag "noindex, nofollow, noarchive"` ; la balise `noindex` du build de prévisualisation s'ajoute. `robots.txt` n'est **pas** une protection. Exception d'authentification sur `/api/` **non** nécessaire (même origine).
5. **Neutraliser les redirections de production** : build de préproduction dont `LGA_BASE` n'est pas défini (les règles `%{ENV:LGA_BASE}` ne s'activent que pour `legrandalcazar.com`), et suppression des deux blocs « apex→www » / « HTTP→HTTPS vers www » dans le `.htaccess` préprod ; HTTPS conservé via `X-Forwarded-Proto`.
6. **PHP en environnement web** : déposer temporairement `~/www-preprod/_info.php` (`<?php phpversion(); extension_loaded('mbstring')…`) protégé par l'authentification, lire, **supprimer** ; confirmer aussi dans le manager (version PHP, `.ovhconfig`).
7. **Formulaires et e-mails sans exposer de secrets** : fichier `~/lga-config-preprod.php` créé **par toi** (modèle : `<?php return ['routing'=>[], 'brevo'=>[]];` — vide au départ ; aucune clé Brevo en préprod), pointé par `SetEnv LGA_CONFIG_FILE /home/mstmlap/lga-config-preprod.php` dans le `.htaccess` préprod ; envoi de test vers **ton** adresse uniquement ; ne jamais commiter ce fichier. Vérifier réception, en-têtes (`From` du domaine), classement spam ; `subscribe.php` reste « bientôt disponible ».
8. **Recette technique** : 9 langues + arabe RTL ; recherche HotelRunner (liens, 3 chambres, locale) ; redirections SEO (suite `test_redirects.py` pointée sur l'URL préprod) ; 404 par langue ; en-têtes `curl -sI` (CSP, HSTS, nosniff, cache) ; compression ; mesures de performance (Lighthouse/PageSpeed sur URL protégée ou via Mac) ; absence de contenu mixte ; sitemap/robots/canonical (attendus : domaine de production, ne pas les « corriger » en préprod).
9. **Déploiement manuel reproductible** depuis GitHub, via ton Mac :
```
git clone --branch <étiquette-validée> https://github.com/othbel88/LGA.git /tmp/lga-deploy && cd /tmp/lga-deploy && git rev-parse HEAD   # noter le commit
rsync -rltvn --checksum --delete --exclude='.git' --exclude='.rl' --exclude='lga-config*.php' ./ lga-ovh:www-preprod/   # -n = essai à blanc
# relire la liste, puis relancer sans -n seulement après accord
ssh lga-ovh 'cd ~/www-preprod && find . -type f | sort | xargs sha256sum' > /tmp/remote.sha  # comparer à l'arborescence locale
ssh lga-ovh 'mkdir -p ~/www-preprod/api/.rl && chmod 700 ~/www-preprod/api/.rl'
```
   Garde-fous : jamais `--delete` sans essai à blanc ; cible préprod ≠ `www/` (variable explicite) ; étiquette Git `v9-prod-AAAAMMJJ` ; clé de déploiement dédiée **non créée** à ce stade ; GitHub Actions non activé.

### 5bis. Garde-fous : `rsync --delete` ne doit jamais détruire les protections de préproduction
Risque : le dépôt contient son propre `.htaccess` (redirections de production) ; un `rsync --delete` ou un simple envoi le remplacerait, supprimant l'authentification et le `noindex`. Règles :
1. **Les protections ne vivent pas dans le jeu de fichiers synchronisé** : `.htpasswd` hors dossier public (`~/.htpasswd-lga`), `.htaccess` préprod construit à part (`htaccess.preprod` généré localement : version préprod sans redirections de production + `AuthType Basic` + `X-Robots-Tag`) et installé par une commande **distincte et explicite**.
2. `rsync` exclut et **protège** ces fichiers (les exclusions empêchent la suppression, sans `--delete-excluded`) : `--exclude='/.htaccess' --filter='P /.htaccess' --filter='P /.deploy-marker' --exclude='/.htpasswd*'` ; **jamais** `--delete-excluded`.
3. **Marqueur de cible** : fichier `~/www-preprod/.deploy-marker` créé à la main ; le script de déploiement vérifie `ssh lga-ovh 'test -f ~/www-preprod/.deploy-marker'` et refuse sinon ; la cible est codée en dur `lga-ovh:www-preprod/` (aucun paramètre libre, jamais `www/`).
4. `--max-delete=50` et **essai à blanc obligatoire** (`-n`) dont la liste est relue avant l'exécution réelle.
5. **Contrôle automatique après chaque envoi** : `curl -s -o /dev/null -w '%{http_code}' https://recette.legrandalcazar.com/` doit renvoyer **401** ; `curl -sI` doit montrer `X-Robots-Tag: noindex` ; sinon le script restaure aussitôt `htaccess.preprod` et signale l'échec.
6. Sauvegarde du `.htaccess` préprod hors du dossier (`~/backup-preprod/`) avant chaque déploiement.
7. Le lien symbolique `index.html` est traité avant le premier envoi (§5, point 3).

### 5ter. Mail : DKIM et DMARC (exhaustivité DNS)
Constat public [V] : aucun SPF, aucun `_dmarc` (NXDOMAIN), aucun TXT à l'apex, aucun CAA. **Aucune valeur n'est déduite** : ni SPF, ni sélecteur DKIM, ni politique DMARC ne seront proposés avant identification de l'offre mail OVH exacte (manager OVH → Web Cloud → Emails ; page DNS/DKIM du service). Quand elle est connue : lire dans la documentation OVH de cette offre les enregistrements officiels, les comparer à la zone, et ne les ajouter qu'avec ton autorisation. Tant que l'état n'est pas confirmé, `mail()` du site peut être classé en spam : à tester en préprod avec une adresse de test.

### 5quater. LGA Facturation / PILOT — indépendance totale
Cette migration ne touche **ni** le logiciel LGA Facturation/PILOT, **ni** son hébergement (PythonAnywhere), **ni** ses données, domaines, secrets ou accès. Aucun enregistrement DNS lié à PILOT n'apparaît dans la zone exportée [V]. Interdits : réutiliser `recette.` ou le dossier `www-preprod` pour PILOT, partager `lga-config*.php`, ou lier le site public à l'application financière. Le ticket OVH `CS17397053` reste dédié à PILOT.

## 6. Sauvegarde et retour arrière (production)
Avant bascule : archive complète de `www/` (si contenu), export zone Wix ✔, capture manager OVH, tag Git, copie `.htaccess`, liste des MX/CNAME mail. Retour : restaurer l'archive ; revenir à Wix = remettre les enregistrements web de l'étape précédente (`V9_PLAN_DNS_SEO.md` §4) ; contrôles : accueil 200, HTTPS valide, formulaires, mail entrant/sortant, HotelRunner.

## 7. LGA PILOT
Non concerné, non modifié. Ticket `CS17397053` conservé pour LGA PILOT ; PythonAnywhere intact ; isoler site public et application financière (hébergements/secrets distincts).

## 8. Décisions et étapes restantes
Décisions : préproduction = `recette.legrandalcazar.com` (validé) ; **autorisation de créer l'enregistrement DNS correspondant (à donner séparément)** ; contenu `lga-config-preprod.php` ; destinataire des mails de test. Étapes : contrôles PHP web/Apache/quota/logs → sauvegarde initiale → préprod → recette → validation → SSL/DNS (plan DNS).
