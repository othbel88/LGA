# Préparation technique OVHcloud — **VERSION DÉFINITIVE : révision 5** (17/12/2026, soir)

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
Éléments **lus ensuite par l'assistant OVH sur le compte (API, lecture seule)** [V] : quota 250 Go, 0 Mo utilisé ; Apache 2.4 ; versions PHP prises en charge 8.4 et 8.5 (8.4 = version supportée) ; logs : manager → Hébergement → « Statistics and logs » (conservation 12 mois). Reste à confirmer **par une page lue dans le manager** : la ligne « Global PHP version » et un test PHP web réel (§5.2, étape 9), les modules `mod_headers`/`mod_rewrite` (effet visible au contrôle 401 + en-têtes), et l'empreinte SSH (source officielle).
## 2. Faits d'hébergement fournis
Web Pro actif jusqu'au 16/12/2030, cluster 130 (Gravelines), SSH `ssh.cluster130.hosting.ovh.net`, SFTP `ftp.cluster130.hosting.ovh.net`, utilisateur `mstmlap`, port 22, IPv4 145.239.37.162, IPv6 2001:41d0:301::30.

## 3. Audit du site (dépôt) — inchangé
Site statique 9 langues ; PHP limité à `/api` (`contact.php` via `mail()`, `subscribe.php` via Brevo, `guard.php`, `config.php`) ; secrets hors dépôt dans `lga-config.php` placé dans le dossier **parent** de la racine web (clés : `routing`, `brevo`), chemin surchargeable par la variable `LGA_CONFIG_FILE` ; `.htaccess` (redirections 301, canonique www, HTTP→HTTPS, 404 par langue, en-têtes de sécurité dont CSP/HSTS, cache, DEFLATE) ; canonical/hreflang/sitemap 225 URL/robots/JSON-LD/OG en place. Détail : version précédente de ce document et `V8_SECURITE_FORMULAIRES.md`, `CSP.md`. Limites HotelRunner connues : pas de lien profond par chambre, chinois traditionnel, `child_count:?` en arabe, plafonds invités par chambre, multi-onglets.
**Point d'attention `.htaccess` :** il force `www.legrandalcazar.com` et HTTPS ; sur toute autre adresse (technique ou préprod) il **renverrait vers la production (Wix)** → à neutraliser en préprod (§6).

## 4. SSL — état définitif
**Corrigé** : la documentation officielle [D, lue] impose, pour **l'import d'un certificat personnalisé aussi**, que chaque nom du certificat **pointe déjà vers l'IP de l'hébergement**, soit **déclaré** sur un site de l'hébergement (sinon erreur `error check SAN from certificate`) et n'ait pas déjà de certificat actif ; l'assistant OVH le confirme pour un certificat DNS-01 (générable avant, **installable seulement après pointage**). L'ancienne « piste d'import anticipé » est donc **abandonnée** : elle ne supprime pas la fenêtre HTTPS et ajoute un renouvellement manuel (certificat *Custom* non renouvelé par OVH). Sectigo (payant) reste exclu.
**Conséquence** : un seul chemin pour `recette.` et pour la production : déclarer le nom (multisite) → faire pointer → **Let's Encrypt OVH gratuit** (« Ajouter un certificat », plusieurs heures, statut En création → Actif ; Let's Encrypt activé par défaut pour tout nouveau domaine associé depuis le 06/08/2025 [D]). `www.legrandalcazar.com` est une **ligne distincte** de l'apex. Une **fenêtre d'avertissement HTTPS entre le pointage et l'émission est inévitable** pour `www`/apex ; elle est **mesurée sur `recette.`**, puis réduite par : déclaration préalable de tous les noms, fenêtre de nuit (Maroc) et retour arrière chiffré (§5.4) ; le TTL ne peut pas être abaissé chez Wix. Othmane doit accepter explicitement ce risque avant la bascule.
Autres mesures : HSTS n'est émis qu'en HTTPS ; les anciens sous-domaines de langue ont chacun leur ligne de certificat.

## 5. Préproduction `recette.legrandalcazar.com` — procédure opérationnelle (**non exécutée**)
Statut : la préproduction **ne dépend ni de la messagerie, ni du changement de serveurs DNS, ni de la bascule du site**. Elle n'ajoute qu'un sous-domaine `recette` et, selon l'assistant de la Console, un TXT `ovhcontrol` dans la zone **Wix** ; le site de production Wix, le DNS de l'apex/`www` et les MX ne sont pas touchés.

### 5.0 Autorisations à donner (séparément, dans cet ordre) — **A1 et A2 : guide pas à pas dans `V9_OPERATIONS_A1_A2.md`**
| Code | Action | Où | Réversible |
|---|---|---|---|
| **A1** | Déclarer le site `recette.legrandalcazar.com` (dossier racine `www-preprod`, configuration DNS **manuelle**) | OVH, Hébergement → Mes sites | oui (supprimer le site) |
| **A2** | Ajouter dans la zone **Wix** : TXT `ovhcontrol.legrandalcazar.com` (valeur affichée par la Console, si elle le demande), A `recette` → 145.239.37.162, et AAAA `recette` → 2001:41d0:301::30 (optionnel, si la Console l'indique) | Wix, zone DNS | oui (supprimer 2–3 lignes) |
| **A3** | Activer Let's Encrypt gratuit pour `recette.legrandalcazar.com` | OVH, onglet SSL | oui |
| **A4** | Créer sur le serveur (par **toi**) `~/.htpasswd-lga`, `~/lga-config-preprod.php`, `~/backup-pre-v9`, puis exécuter `deploy-preprod.sh init` et `sync` | SSH `lga-ovh` | oui (`restore`, suppression de `~/www-preprod`) |
**A1 et A2 sont liés** : la Console demande d'ajouter le TXT « rapidement », sinon l'ajout du domaine est annulé [D, page multisite]. Ouvre l'assistant OVH **et** la zone Wix en même temps, puis enchaîne.
Question posée (« TXT `ovhcontrol` nécessaire ? ») : la documentation officielle le décrit pour les domaines **externes** (nom `ovhcontrol.<domaine>` même pour un sous-domaine, dans la zone DNS **active**) et **ne tranche pas** le cas « domaine enregistré chez OVH, DNS chez Wix » [D] ; l'assistant OVH répond qu'il est requis. **Règle : créer exactement ce que la Console affiche à l'étape de validation** (TXT oui/non, A, AAAA). Un TXT inutile est inoffensif et supprimable.

### 5.1 Prérequis
- **Mac** : `git`, `rsync`, `ssh`, `scp`, `curl`, `dig` ; alias SSH `lga-ovh` fonctionnel : `ssh lga-ovh 'echo ok && whoami && pwd'` → `ok`, `mstmlap`, `/home/mstmlap`.
- Zones Wix et OVH exportées et conservées hors serveur (déjà fournies) ; captures du manager (Mes sites, SSL, Emails).
- **Une adresse de test** (la tienne) pour les formulaires : **indispensable**, voir étape 8 (sans routage, le formulaire écrit à `legrandalcazar@gmail.com`).
- Un mot de passe de recette, **saisi par toi seul**, jamais envoyé dans la conversation.
- Rien d'autre : pas de clé Brevo, pas de `lga-config.php` de production, pas de DNS de production.

### 5.2 Étapes
**Étape 1 — Récupérer le code et noter le commit (Mac)**
```
cd ~/Desktop && git clone https://github.com/othbel88/LGA.git lga-deploy && cd lga-deploy
git checkout redesign-grand-alcazar-v2 && git rev-parse HEAD        # doit correspondre au commit indiqué dans le rapport
git ls-remote origin refs/heads/main                                  # doit afficher facd3218… (main inchangé)
bash -n tools/deploy/deploy-preprod.sh && echo syntaxe-ok
```
**Étape 2 — Sauvegarde de l'état initial (lecture + copie, Mac)**
```
ssh lga-ovh 'mkdir -p ~/backup-pre-v9 && cp -a ~/.ovhconfig ~/backup-pre-v9/ && ls -la ~ > ~/backup-pre-v9/home-listing.txt && ls -la ~/www > ~/backup-pre-v9/www-listing.txt && readlink ~/www/index.html > ~/backup-pre-v9/index-symlink-target.txt'
scp -r lga-ovh:backup-pre-v9 ~/Desktop/lga-backup-ovh-$(date +%F)
```
**Étape 3 — Contrôles préalables (lecture seule, Mac)** : `dig +short recette.legrandalcazar.com @8.8.8.8` → **vide** ; `dig +short TXT ovhcontrol.legrandalcazar.com @8.8.8.8` → vide ; `ssh lga-ovh 'ls -la ~/www-preprod 2>&1 | head'` → n'existe pas encore.
**Étape 4 — [A1] Déclarer le site (Console OVH)** : Web Cloud → Hébergements web → `mstmlap.cluster130.hosting.ovh.net` → **Mes sites** → **Ajouter un site** → *Dossier racine* : `www-preprod` → *Association du nom de domaine* : **Nom de domaine OVHcloud existant** → `legrandalcazar.com` + **cocher « Créer un sous-domaine »** → `recette` → options **décochées** → *Configuration DNS* : **Configuration manuelle** (obligatoire : la zone active est chez Wix) → **Valider**. Ne **jamais** ajouter `legrandalcazar.com` seul ni `www` : ce serait lier la production. Délai d'ajout : jusqu'à 1 h.
**Étape 5 — [A2] Zone Wix, immédiatement après l'étape 4** : créer les lignes demandées par la Console (voir §5.0), TTL par défaut proposé par Wix (**Wix ne permet pas de fixer 300 s** : accepter la valeur imposée, typiquement 3600 s). Capture avant/après.
**Étape 6 — Attendre et contrôler la résolution (Mac)**
```
dig +short recette.legrandalcazar.com @8.8.8.8          # 145.239.37.162
dig +short AAAA recette.legrandalcazar.com @8.8.8.8     # 2001:41d0:301::30 (si créé)
dig +short TXT ovhcontrol.legrandalcazar.com @8.8.8.8   # valeur créée (si demandée)
```
Propagation : jusqu'à 48 h [D], souvent quelques minutes. Contrôler aussi : site `recette` au statut « actif » dans « Mes sites ».
**Étape 7 — [A3] Certificat gratuit** : onglet **SSL** → **Ajouter un certificat** → *Let's Encrypt* → cocher `recette.legrandalcazar.com` → **Activer**. Noter l'heure de début et l'heure du statut « Actif » : **ce délai mesuré règle la fenêtre de production** (§5.4). (Let's Encrypt peut être déjà activé par défaut pour un nouveau domaine associé [D] : vérifier l'onglet SSL avant d'ajouter.)
**Étape 8 — [A4] Préparer le serveur, par toi, sur le serveur** (le mot de passe n'apparaît ni à l'écran ni dans l'historique ; il n'est jamais communiqué) :
```
ssh lga-ovh
read -rs -p "Mot de passe de la recette : " PW; echo
printf '%s' "$PW" | php -r '$p=rtrim(fgets(STDIN),"\n"); echo "recette:".password_hash($p,PASSWORD_BCRYPT)."\n";' > ~/.htpasswd-lga
unset PW; chmod 604 ~/.htpasswd-lga; wc -l < ~/.htpasswd-lga          # doit afficher 1
read -r -p "Adresse e-mail de TEST (la tienne, hors legrandalcazar.com et hors Gmail du riad) : " T
printf '%s\n' "<?php" "return ['strict_test_routing' => true, 'test_address' => '$T', 'brevo' => []];" > ~/lga-config-preprod.php
chmod 600 ~/lga-config-preprod.php && php -l ~/lga-config-preprod.php        # No syntax errors
ls -la ~/www-preprod                                                         # dossier créé par OVH ; index.html éventuel = lien symbolique
exit
```
**Formulaires en préproduction (mode strict, testé en local, 104/104)** : `contact.php` n'envoie **que** vers `test_address`. Il bloque (HTTP 503, aucun mail, aucun repli) si l'adresse est absente, invalide, vide, multiple, égale à `legrandalcazar@gmail.com` (même en majuscules) ou située sur `legrandalcazar.com`. Le mode strict s'active **par trois voies indépendantes** : la config, la variable `LGA_PREPROD` posée par le `.htaccess` préprod, et le nom d'hôte `recette.` — si le fichier de config manque, est illisible ou si `SetEnv` n'est pas transmis, l'hôte `recette.` suffit à bloquer. Production : comportement inchangé.
Le hachage bcrypt a été testé sur Apache 2.4 local (401 sans mot de passe, 200 avec, 401 avec un mauvais). Si le serveur OVH le refuse (401 même avec le bon mot de passe), repli : `echo "recette:{SHA}$(printf '%s' "$PW" | openssl dgst -binary -sha1 | openssl base64)"` (même méthode de saisie). **Brevo reste vide** : les inscriptions à la newsletter échoueront volontairement ; **aucun mail ne partira vers de vrais clients**.
**Étape 9 — Installer la protection avant tout contenu (Mac)**
```
cd ~/Desktop/lga-deploy/tools/deploy && ./deploy-preprod.sh init
```
Effet : vérifie `.htpasswd-lga`, supprime le **lien** `index.html` s'il existe (jamais sa cible), installe le `.htaccess` préprod (authentification + `X-Robots-Tag: noindex, nofollow, noarchive` + `LGA_CONFIG_FILE`), pose `.deploy-marker`, puis contrôle automatiquement **401 + noindex**. Si le contrôle échoue (module Apache manquant, `AllowOverride`, 500) : **rien n'est envoyé**, le script s'arrête ; ne pas continuer.
**Étape 10 — Envoyer le site, avec essai à blanc (Mac)**
```
./deploy-preprod.sh sync redesign-grand-alcazar-v2
```
Le script affiche le commit, l'**essai à blanc** (liste des fichiers, nombre de suppressions ≤ 50), demande de taper `OUI`, envoie, réinstalle la protection par une commande distincte, recontrôle 401 + noindex, puis refait un essai à blanc (**0 écart** attendu) et vérifie que `index.html` n'est plus un lien.
**Étape 11 — Contrôles manuels (Mac ; `-u recette` te demande le mot de passe)**
```
curl -s -o /dev/null -w '%{http_code}\n' https://recette.legrandalcazar.com/                  # 401
curl -sI https://recette.legrandalcazar.com/ | grep -i x-robots-tag                           # noindex, nofollow, noarchive
curl -s -o /dev/null -w 'code=%{http_code} ssl=%{ssl_verify_result}\n' -u recette https://recette.legrandalcazar.com/   # code=200 ssl=0
curl -sI -u recette https://recette.legrandalcazar.com/ | grep -iE 'content-security|strict-transport|x-content-type|content-encoding'
curl -s -o /dev/null -w '%{http_code}\n' -u recette https://recette.legrandalcazar.com/.htpasswd-lga    # 404
curl -s -o /dev/null -w '%{http_code}\n' -u recette https://recette.legrandalcazar.com/nope            # 404 (page 404 du site)
curl -sI -u recette https://recette.legrandalcazar.com/services | grep -i location                    # reste sur recette.legrandalcazar.com
```
**Étape 12 — Recette** : suites de tests pointées sur l'URL préprod (Claude, via un accès que tu fournis **sans** divulguer le mot de passe : exécution sur ton Mac ou test manuel), puis plan de `V9_CHECKLIST_MISE_EN_LIGNE.md` §8 (9 langues, RTL, iPhone, Android, 14 chambres/suites, HotelRunner par langue, Privilèges Alcazar, formulaires **vers ton adresse de test uniquement**, 404, redirections SEO, sitemap/robots/hreflang/canonical, JSON-LD, Open Graph, performance, certificats).
Remarque formulaire : `contact.php` envoie `From: no-reply@legrandalcazar.com` avec `mail()` ; OVH rejette un expéditeur dont le domaine n'est **pas rattaché à l'hébergement** [D]. En recette le domaine rattaché est `recette.legrandalcazar.com` : l'échec éventuel est **attendu** et sera tranché au moment de la bascule (domaine rattaché), pas avant.
**Étape 13 — Journaux** : Console → Statistics and logs → Website logs (délai ~5 min) : vérifier absence de 5xx et le passage des tests.
**Étape 14 — Retour arrière de la préproduction** : `./deploy-preprod.sh restore` (protection) ; ou supprimer le site `recette` dans « Mes sites », les lignes Wix `recette` et `ovhcontrol`, le dossier `~/www-preprod`, `~/.htpasswd-lga`, `~/lga-config-preprod.php`. La production Wix n'a jamais été modifiée.

### 5.3 Garde-fous du déploiement (implémentés dans `tools/deploy/deploy-preprod.sh`)
Cible **codée en dur** `www-preprod` (jamais `www/`) ; marqueur `.deploy-marker` obligatoire ; le `.htaccess`, le marqueur, `.htpasswd*`, `api/.rl/` et `lga-config*.php` sont **exclus et protégés** (`--exclude` + `--filter 'P …'`, **jamais** `--delete-excluded`) ; `--max-delete=50` ; essai à blanc obligatoire puis confirmation `OUI` ; refus de déployer le commit de `main` ; `.htaccess` préprod construit séparément (en-tête de protection + `.htaccess` du dépôt) et réinstallé par commande distincte ; sauvegarde `~/backup-preprod/htaccess.last` ; contrôle automatique 401 + noindex après chaque envoi, restauration immédiate sinon ; contrôle d'intégrité (second essai à blanc vide) ; le lien symbolique `index.html` est supprimé (le lien, pas sa cible). Vérifié localement (Apache 2.4) : 401/200/noindex, redirections internes à l'hôte préprod, `Host: recette.legrandalcazar.com` sans règle de production ; **exécuté contre OVH le 17/12/2026 par Othmane** (`init` et `sync` réussis, 0 écart d'intégrité) ; ce 17/12 a révélé deux points : (1) `.htpasswd-lga` doit être en **604** et non 600 (Apache OVH ne le lisait pas, AH01620 → 500) ; (2) **HTTP répondait 401 au lieu de rediriger** — correction `V9_CORRECTION_HTTPS_PREPROD.md` (non appliquée, en attente d'autorisation), modes ajoutés au script : `htaccess`, `verify`, `passwd`. Le contrôle automatique distingue désormais HTTPS (401 + noindex, critique, restauration immédiate) et HTTP (301 vers HTTPS, avertissement tant que la correction n'est pas installée).

### 5.4 Production : attente autorisée et échec définitif du certificat (version unique)
Contexte confirmé par Wix (17/12) : on garde les serveurs de noms Wix et on modifie **l'A apex et le CNAME `www`** ; **le TTL ne peut pas être abaissé** (3600 s) ; la propagation, **aller comme retour**, peut atteindre **48 h**. Il n'y a donc **plus d'attente préparatoire de 48 h**, mais un retour arrière **lent** : la préproduction doit être validée **avant**, et seuls les critères ci-dessous justifient de revenir.
**Noms concernés** : *noms principaux* = apex et `www` ; *noms secondaires* = anciens sous-domaines de langue (leur prise en charge par Wix en « pointage » est exclue par Wix ; ils sont repointés vers OVH pour redirection si Wix l'autorise, sinon laissés — sans effet SEO attendu, aucune URL Search Console).
**Repères de temps** : `T0` = dernier changement A/CNAME dans Wix. `Tptr` = première fois où `dig +short legrandalcazar.com @8.8.8.8` **et** `www` renvoient l'IP OVH (contrôler aussi @1.1.1.1). `Treq` = demande/activation des certificats Let's Encrypt (noms principaux ensemble). `D` = délai d'émission mesuré sur `recette.` (étape 7). `Tmax = min(1,5 × D ; 2 h)`.
| Phase | Définition | Décision |
|---|---|---|
| **0. Propagation** | de `T0` à `Tptr` (≤ 48 h ; visiteurs répartis entre Wix et OVH, les deux sites fonctionnent) | **aucune annulation** à cause de la durée seule ; surveiller toutes les 30 min ; ne pas demander de certificat avant `Tptr` |
| **1. Attente autorisée** | de `Treq` à `Treq + Tmax`, statut « En création » ; une alerte de certificat vue par des visiteurs déjà basculés est **acceptée** (acceptation préalable d'Othmane) | **aucun retour** tant que **tous** les critères immédiats ci-dessous sont verts ; contrôle toutes les 15 min ; ne rien toucher au DNS |
| **2. Succès** | statut « Actif » **et** `curl -sI https://www.legrandalcazar.com/` + `https://legrandalcazar.com/` sans erreur de certificat, nom conforme, chaîne valide | on poursuit les contrôles S3 |
| **3. Échec définitif (retour R1)** | **l'un** des cas : (a) la Console affiche une **erreur**/refus de création pour apex ou `www` (une seule nouvelle demande est permise **dans** la fenêtre si l'erreur dit que le nom ne pointe pas encore) ; (b) `Treq + Tmax` dépassé sans « Actif » ; (c) après « Actif », apex ou `www` renvoie une erreur de certificat (nom non couvert, expiré, chaîne invalide) non corrigée en 30 min | retour R1, **sachant qu'il peut lui-même propager jusqu'à 48 h** |
**Critères immédiats (en phase 0, 1 ou 2), indépendants du certificat** : 5xx sur l'accueil ou une page clé ; formulaire de contact en échec après correction de configuration ; **mail entrant ou sortant perturbé** ; boucle de redirections ; lien HotelRunner d'une langue en erreur → retour R1 sans attendre.
**Noms secondaires** : une erreur de certificat sur un ancien sous-domaine **n'entraîne pas** de retour R1 ; on laisse ce nom sans service ou on le repointe, sans toucher aux noms principaux.
Une baisse temporaire de classement ou des fluctuations Search Console **ne sont pas** des critères d'annulation.

## Mise à jour révision 7 (17/12/2026, nuit)
Le script `deploy-preprod.sh` gère maintenant `init`, `sync`, `htaccess`, `verify`, `rollback`, `passwd`, `restore`. Le `.htaccess` de recette = en-tête (HTTP→HTTPS puis authentification HTTPS) + `.htaccess` du dépôt + pied (`HSTS max-age=300`). Mot de passe : 604, ≥ 20 caractères. Voir `V9_CORRECTION_HTTPS_PREPROD.md` §6 et §8.
