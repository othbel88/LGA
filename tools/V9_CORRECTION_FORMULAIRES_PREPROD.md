# V9 — Formulaires de la préproduction : diagnostic et correction (révision 8, 18/12/2026)

> **Mise à jour révision 9 (18/12/2026)** — mesuré sur OVH par `diag` : `LGA_PREPROD` et `LGA_CONFIG_FILE` posées par `SetEnv` **n'atteignent pas PHP** (absentes de `getenv`, `$_SERVER`, `REDIRECT_*`, `$_ENV`). La correction fonctionne par le **repli déterministe** (dossier parent de la racine web) et la détection par **nom d'hôte** `recette.`. Les passages ci-dessous qui évoquent `SetEnv` comme voie possible sont donc caractérisés : cette voie est **inopérante** sur cet hébergement. Voir `V9_RAPPORT_DEPLOIEMENT_13CDF84D.md` (analyse, risque d'isolation §4.3, protocole du premier essai §7 — qui remplace le §7 ci-dessous pour l'essai n° 1).


**Statut : correction prête et testée en local. NON déployée sur OVH — en attente de l'autorisation d'Othmane.** Aucun e-mail n'a été envoyé par Claude.

## 1. Constat [déclaré par Othmane, non reconstaté par Claude]
Depuis le navigateur, le formulaire échoue ; un POST authentifié vers `/api/contact.php` renvoie **503 `preprod_not_configured`** ; PHP 8.4 fonctionne ; le service d'e-mails PHP d'OVH est activé (0 envoi, 0 échec, 0 usurpation) ; `/home/mstmlap/lga-config-preprod.php` existe (600), syntaxe valide, lisible en PHP CLI, mode strict actif, adresse de test correcte ; le `.htaccess` contient `SetEnv LGA_CONFIG_FILE …` et `SetEnv LGA_PREPROD 1`.

## 2. Cause (établie par lecture du code et reproduction locale ; la mesure sur OVH reste à faire avec `diag`)
Dans la version révision 7, `lga_config()` ne cherchait le fichier que par `getenv('LGA_CONFIG_FILE')`, puis par le chemin par défaut `<dossier parent de la racine>/lga-config.php`. Sur la recette, ce second fichier **n'existe pas** (seul `lga-config-preprod.php` existe). Si OVH ne transmet pas `SetEnv` à PHP par `getenv()`, la configuration est donc vide ; or l'hôte `recette.` active le mode strict **sans** adresse de test → 503. Ce comportement est **correct et voulu** (aucun repli vers le Gmail professionnel) : c'est la configuration qui n'était pas retrouvée. Reproduction locale : fichier de préproduction seul dans le dossier parent, sans variable → ancien code = 503, nouveau code = envoi vers l'adresse de test. Le contrôle PHP en ligne de commande ne prouvait pas le chargement par Apache (un CLI n'a pas les `SetEnv` du `.htaccess`).
Hypothèses secondaires que le diagnostic tranchera : `open_basedir` ou droits de traversée du dossier `/home/mstmlap` pour le processus web ; fichier en 600 appartenant à un autre uid que celui de PHP web (comme pour `.htpasswd-lga`, qui avait dû passer en 604).

## 3. Diagnostic web temporaire (sans secret)
`tools/deploy/diag-preprod.php`, installé par `deploy-preprod.sh diag` sous un nom aléatoire dans `api/`, appelé avec authentification, **supprimé aussitôt** (même en cas d'erreur). Il refuse tout hôte autre que `recette.` (404). Il affiche **uniquement** : version/SAPI PHP, `open_basedir`, `DOCUMENT_ROOT`, uid du processus, visibilité de `LGA_PREPROD` et `LGA_CONFIG_FILE` source par source (`getenv`, `$_SERVER`, `REDIRECT_`, `$_ENV`) et le nom de fichier de la variable, pour chaque emplacement candidat : existence, lisibilité, traversée du dossier, droits, propriétaire ; des booléens sur la configuration chargée (chargée, strict, adresse de test valide, expéditeur défini, Brevo présent) ; réglages d'envoi PHP (fonction `mail` disponible, `sendmail_path`) ; dossier anti-abus inscriptible. **Jamais** d'adresse, de clé, de mot de passe ni de contenu du fichier (vérifié en local : l'adresse de test n'apparaît pas dans la sortie).

## 4. Correction durable (`api/config.php`, `api/contact.php`, `api/subscribe.php`)
- **Chemin déterministe** : sur l'hôte `recette.` (ou si `LGA_PREPROD` est visible), la configuration est cherchée **uniquement** dans `lga-config-preprod.php`, d'abord via la variable si elle est visible et si son nom de fichier est bien `lga-config-preprod.php`, puis dans le dossier parent de `DOCUMENT_ROOT`, puis dans le dossier parent de la racine calculé depuis l'emplacement du script (deux calculs indépendants).
- **Variables** : lecture de `getenv`, `$_SERVER`, `REDIRECT_…` et `$_ENV`.
- **Isolation stricte** : la recette ne charge **jamais** `lga-config.php` (production : routage, Brevo) ; la production ignore `lga-config-preprod.php`. Testé dans les deux sens.
- **Mode strict inchangé** : adresse de test absente/invalide/interdite → 503 sans envoi ; aucune adresse professionnelle ; la **lettre d'information est désormais bloquée en recette quoi que contienne la configuration** (503 `not_configured`, aucun contact Brevo).
- **Expéditeur** : clé facultative `mail_from` du fichier de préproduction (adresse valide, sans caractère d'injection d'en-tête) ; sinon `no-reply@legrandalcazar.com`. Ignorée en production.
- Limite de 5 envois/heure/IP **inchangée** (aucun assouplissement).
Tests locaux : `test_forms` **112/112** (8 nouveaux : repli sans variable, expéditeur, production inchangée, injection refusée, configuration de production jamais lue depuis la recette, newsletter bloquée, GET → 400).

## 5. Lien « Envoyer par e-mail » (secours)
`main.js` : sur un hôte `recette.`, le lien est **retiré du DOM** au chargement (il ne contenait pas seulement un `mailto:` caché : l'adresse professionnelle était dans le HTML). Production inchangée (lien affiché après échec). Testé en navigateur (`test_analytics` G) : recette → lien absent ; production → lien affiché après un échec serveur simulé. Les liens e-mail statiques (pied de page, page contact) restent des liens volontaires que le visiteur doit cliquer : ils n'envoient rien par eux-mêmes ; un clic de test sur la recette ouvrirait le client de messagerie, **ne pas cliquer** pendant les essais.

## 6. Expéditeur `no-reply@legrandalcazar.com` et OVH
- La documentation OVH indique que `mail()` n'effectue **aucun contrôle** de l'identité de l'expéditeur (champ `From:`) et conseille un SMTP authentifié pour la fiabilité ; un usage abusif peut bloquer automatiquement les envois de l'hébergement.
- La protection anti-usurpation inter-domaines (550 5.7.1, depuis le 20/07/2026) vise les envois **authentifiés** par MX Plan, Zimbra ou le service e-mail inclus dans l'hébergement, quand le domaine du `From:` diffère de celui de l'authentification ; elle ne décrit pas le cas `mail()`. Les compteurs « 0 usurpation » seront à relire après le premier essai.
- **Non vérifiable sans envoi** : l'acceptation par OVH, puis par la boîte de test (SPF/DKIM de `legrandalcazar.com`, dont la zone DNS est chez Wix). Verdict seulement après l'essai n° 1 : lire dans la boîte de test les en-têtes d'authentification (SPF, DKIM, DMARC) et le dossier spam ; relire les compteurs OVH (envoyés / non envoyés / usurpations). Si le message est refusé ou classé indésirable : renseigner `mail_from` avec une adresse du domaine de test (sans toucher aux DNS ni à la messagerie du riad). Une meilleure fiabilité à terme = SMTP authentifié (chantier messagerie séparé).

## 7. Protocole des dix essais (limite : 5 requêtes / heure / adresse IP, comptées **même refusées**)
Les essais ratés d'hier ont déjà pu consommer la limite (fenêtre glissante d'une heure). Une anti-double (même contenu en 10 minutes) renvoie « envoyé » **sans** envoi : chaque message doit être différent.
0. Après déploiement : `deploy-preprod.sh diag` ; tout doit être cohérent (config chargée, strict, adresse valide, `mail` disponible, `.rl` inscriptible).
1. **Lot A (Mac, Wi-Fi) — 5 essais** : `general`, `reservation`, `restaurant`, `bien-etre`, `experiences`. Faire **d'abord un seul** essai (`general`) et le contrôler avant de poursuivre : réception **uniquement** dans la boîte de test, objet `[Contact général] Demande du site — …`, corps complet, en-têtes SPF/DKIM, expéditeur, compteurs OVH ; rien dans la boîte professionnelle ni le Gmail du riad.
2. **Lot B (iPhone en 4G, autre IP) — 5 essais** : `transfert`, `offre`, `tarif`, `partenariat`, `autre`. À défaut de 4G : attendre 60 minutes après le lot A.
3. Chaque essai : valeurs fictives clairement marquées « TEST V9 <catégorie> », un message distinct, noter l'heure ; l'écran doit afficher le message de succès ; aucun lien « Envoyer par e-mail ».
4. Contrôles négatifs facultatifs (ne consomment que la limite, sans envoi) : champ obligatoire vide → message d'erreur de champ ; sixième essai du même lot → refus (429).
5. Newsletter : doit répondre « inscriptions pas encore ouvertes » (aucun contact Brevo).
Si un essai échoue : s'arrêter, relancer `diag`, ne pas multiplier les envois.

## 8. Commandes (par Othmane, après autorisation — Claude n'exécute rien à distance)
Depuis votre clone du dépôt :
```
git checkout redesign-grand-alcazar-v2 && git pull --ff-only
tools/deploy/deploy-preprod.sh sync redesign-grand-alcazar-v2   # essai à blanc, puis taper OUI
tools/deploy/deploy-preprod.sh verify
tools/deploy/deploy-preprod.sh diag
```
**Attention** : `sync` réinstalle aussi le `.htaccess` de recette (correction HTTP→HTTPS et HSTS 300 s) : une seule autorisation couvre ces deux changements ; si `verify` échoue, `tools/deploy/deploy-preprod.sh rollback` revient au `.htaccess` précédent. Le code PHP déjà en place n'est pas sauvegardé par `rollback` : en cas de souci formulaire, `sync` du commit précédent (`75352ebe`). Les fichiers `lga-config-preprod.php`, `.htpasswd-lga` et `.rl` ne sont jamais écrasés. Si `diag` montre `lisible: false` ou un autre uid : `chmod 604 ~/lga-config-preprod.php` (hors dossier web ; sans secret exposé car le dossier parent n'est pas servi) puis relancer `diag`.
