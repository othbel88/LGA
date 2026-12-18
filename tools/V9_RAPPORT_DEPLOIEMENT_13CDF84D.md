# V9 — Rapport de déploiement du commit `13cdf84d` sur la préproduction OVH (révision 9, 18/12/2026)

**Statut des informations.** Les opérations (sauvegarde, `sync`, `verify`, `diag`) ont été exécutées par Othmane ; leurs résultats sont **déclarés** par lui. Claude n'a pas d'accès distant. Seul le rapport d'audit `AUDIT_PREPROD_13cdf84d.md` (18/12/2026 01:28) a été **lu directement** par Claude. Les simulations de la section 4 ont été exécutées par Claude en local (PHP en ligne de commande, arborescence imitant OVH).
Aucun code, serveur, DNS, Wix, HotelRunner ou messagerie n'a été modifié par cette révision : **documentation seulement**.

## 1. Verdict

**La correction est validée pour la préproduction.** Le chargement de la configuration ne dépend plus des variables d'environnement : le diagnostic web montre que `SetEnv` n'atteint **pas** PHP sur cet hébergement, et le formulaire dispose pourtant de sa configuration (`config.chargee = true`, mode strict, adresse de test valide). La correction fonctionne donc par le chemin de repli déterministe (dossier parent de la racine web) — c'est précisément ce pour quoi elle a été conçue.
Deux réserves, détaillées plus bas : (a) le routage réel d'un e-mail n'est pas encore prouvé (aucun envoi fait) ; (b) un angle mort d'isolation production/préproduction existe en théorie (section 4.3) ; il est **fermable** par un changement de code que Claude propose mais n'applique pas sans accord.

## 2. Ce qui a été fait (déclaré)

| Étape | Résultat déclaré |
|---|---|
| Sauvegarde préalable | archive de la préproduction (≈ 200 Mo) créée et vérifiée ; configuration PHP et fichier de protection copiés et comparés ; droits restrictifs conservés |
| `sync` du commit `13cdf84d` | 0 suppression prévue ; contrôle d'intégrité après synchronisation : 0 écart ; `index.html` fichier régulier ; `.htaccess` de recette réinstallé (redirection HTTP→HTTPS, HSTS 300 s) |
| `verify` | « tout est conforme » : HTTP → 301 ; en-tête `X-Forwarded-Proto` falsifié → 301 ; HTTPS sans authentification → 401 ; HTTPS authentifié → 200 sur les 9 langues ; HSTS `max-age=300` ; fichiers sensibles refusés ; noindex actif |
| `diag` | exécuté ; script temporaire supprimé ; contrôle SSH final = 0 fichier `diag-lga*` |
| Audit complet | **lu par Claude** : 270 pages, 68 contrôles réussis, 0 échec, 0 ignoré, 0 non applicable |

Aucun formulaire, e-mail, réservation ni appel HotelRunner n'a été déclenché (l'audit n'utilise que GET/HEAD).

## 3. Analyse des résultats

### 3.1 Audit (mesuré, lu)
- **HTTPS/auth** : certificat Let's Encrypt valide (expire le 17/03/2027), TLS 1.2, HTTP → 301 sans `WWW-Authenticate` (la redirection passe bien **avant** l'authentification), 401 + `noindex` sans identifiants, mauvais mot de passe 401, accueil 200.
- **En-têtes** : `nosniff`, `X-Robots-Tag: noindex, nofollow, noarchive`, CSP, `Referrer-Policy`, `Permissions-Policy`, HSTS 300 s, gzip.
- **Chemins sensibles** : 15 chemins refusés (403/404) ; `GET /api/contact.php` et `/api/subscribe.php` → 400 corps vide, sans code source ; pas de listing de répertoire.
- **Pages** : 270 fichiers → 200 ; 261 pages de contenu + 9 pages-relais ; canonical, hreflang (9 langues + x-default), title/description, un seul `h1`, `lang`, 29 pages arabes en `rtl` : 0 écart. Médiane 0,46 s, p95 0,51 s (mesure depuis la connexion de l'auditeur).
- **Liens/ressources** : 563 cibles internes, 0 cassée, aucune redirection interne, 0 image sans `alt`.
- **SEO** : hreflang réciproques, Open Graph complet (23 images accessibles), JSON-LD valide (Hotel, 252 BreadcrumbList, 126 HotelRoom…), 404 localisée dans les 9 langues, sitemap de 225 URL en production, robots.txt.
- **Redirections** : 286 cas 301/410 conformes. *Explication du chiffre* : le fichier de mapping contient 295 cas 301/410 ; les **9** autres sont les anciens sous-domaines de langue (écrits sans schéma dans le CSV), dont la règle dépend de l'hôte et **n'est pas testable sur recette** (286 + 9 = 295). C'est l'unique observation de l'audit (« information ») ; elle sera vérifiée après la bascule DNS.
- **HotelRunner** : 261 liens, tous vers `le-grand-alcazar-riad.hotelrunner.com` (analyse statique).
- **Limites de l'audit** : lecture seule ; il ne prouve ni l'envoi d'e-mail, ni le rendu sur appareil, ni le comportement de HotelRunner.

### 3.2 Diagnostic PHP web (déclaré — à conserver tel quel dans le dossier)
| Constat | Lecture |
|---|---|
| PHP 8.4.28, FPM-FCGI, `open_basedir` sans restriction | aucune restriction de chemin ne gêne la lecture de la configuration |
| `LGA_PREPROD` et `LGA_CONFIG_FILE` **absentes** de `getenv`, `$_SERVER`, `REDIRECT_*`, `$_ENV` | **`SetEnv` du `.htaccess` n'atteint pas PHP-FPM sur cet hébergement.** Cause probable de l'échec du 17/12 (hypothèse de la rév. 8 confirmée) |
| `lga_is_preprod = true` | détecté par le **nom d'hôte** `recette.` seul |
| Fichier `lga-config-preprod.php` existant, lisible, droits 0600 | PHP-FPM lit bien un fichier 0600 du même utilisateur : **aucun besoin de modifier les droits** |
| `config.chargee`, `strict_test_routing`, `adresse_de_test_valide` = true ; `brevo_present` = false | mode strict actif, adresse de test acceptée, newsletter fermée |
| `mail_from_defini` = false | l'expéditeur sera le défaut `no-reply@legrandalcazar.com` |
| `mail_disponible`, `sendmail_path_defini`, `sendmail_from_defini` = true ; `force_extra_parameters_defini` = false | `mail()` est disponible ; la valeur de `sendmail_from` n'est volontairement pas affichée |
| Dossier anti-abus existant et inscriptible | la limite de débit fonctionnera |
| Script temporaire supprimé (0) | aucun résidu |

**Ce qui n'est pas prouvé** : que `mail()` achemine réellement un message, que l'expéditeur soit accepté par OVH, et que le destinataire ne le classe pas en indésirable. Seul l'essai réel le dira (section 7).

### 3.3 Conséquence sur les documents
- Les lignes `SetEnv LGA_CONFIG_FILE` / `SetEnv LGA_PREPROD` du `.htaccess` de recette sont **sans effet** sur OVH (inoffensives, laissées en place). Les textes qui laissaient croire qu'elles protègent ou pilotent PHP sont corrigés par cette révision (note en tête de `V9_CORRECTION_FORMULAIRES_PREPROD.md`).
- Le seul signal de préproduction réellement actif sur OVH est le **nom d'hôte** (`recette.`). Cela commande la section 4.

## 4. Production : fonctionnera-t-elle dans les mêmes conditions ?

### 4.1 Ce que fera la production (sans `SetEnv`)
La production n'a **aucun** `SetEnv` (vérifié : le `.htaccess` racine ne contient ni `LGA_PREPROD`, ni `AuthType`, ni `X-Robots-Tag`). Elle cherche uniquement `lga-config.php` : (1) `LGA_CONFIG_FILE` si présent et si son nom de fichier est `lga-config.php` ; (2) le dossier parent de `DOCUMENT_ROOT` ; (3) `dirname(__DIR__, 2)`. Sur OVH, les candidats (2) et (3) désignent le même dossier : le répertoire personnel, où se trouvera `lga-config.php` — à côté de `lga-config-preprod.php`, **sous un nom différent**.

### 4.2 Simulation locale (exécutée par Claude, aucune variable d'environnement, `DOCUMENT_ROOT` réel)
| Code chargé depuis | Hôte reçu | Préprod détectée | Configuration lue |
|---|---|---|---|
| `www` (production) | `www.legrandalcazar.com`, `legrandalcazar.com` | non | **production** |
| `www` | `recette.legrandalcazar.com` (casse variable, avec `:443`) | oui | **préproduction** (jamais celle de production) |
| `www` | `evil.com` ou vide | non | production |
| `www-preprod` | `recette.legrandalcazar.com` | oui | **préproduction** |
| `www-preprod` | `www.legrandalcazar.com`, alias technique OVH, hôte vide | **non** | **production** (ou aucune → repli `legrandalcazar@gmail.com`) |
| `DOCUMENT_ROOT` absent | selon l'hôte | idem | idem (le calcul par position du script donne le même dossier) |

Conclusion : **la production se configurera correctement sans `SetEnv`**, et ne peut pas charger la configuration de préproduction. En sens inverse, la préproduction ne charge jamais celle de production **tant que l'hôte est `recette.`** (test existant `test_forms` 7ter : « configuration de production jamais lue depuis recette »).

### 4.3 Risque résiduel découvert (ligne 5 du tableau) — à décider
Le code de la préproduction ne reconnaît la préproduction que par le nom d'hôte. Si le dossier `www-preprod` était joint sous un autre nom d'hôte (alias technique de l'hébergement, ancien nom, mauvaise ligne multisite), il fonctionnerait **en mode production** : envoi vers la boîte professionnelle (ou vers `legrandalcazar@gmail.com` par défaut si `lga-config.php` n'existe pas encore).
Atténuants réels : l'authentification de base du `.htaccess` s'applique quel que soit l'hôte (seul Othmane passe), la résolution d'hôte d'OVH oriente en principe chaque nom vers sa racine (**non vérifié**), aucun envoi réel n'est autorisé pour l'instant. Le risque est donc **faible mais non nul**, et il grandirait le jour où `lga-config.php` sera créé.
**Correction proposée (NON appliquée, demande ton accord)** : ajouter à `lga_is_preprod()` un signal indépendant de l'hôte et des variables — l'existence du fichier `.deploy-marker`, qui n'existe que dans la racine de préproduction (créé par `init`, jamais synchronisé, absent de la production). Patch testé en local sur arborescence imitant OVH :
```
@@ function lga_is_preprod() {
   $host = strtolower(preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? ''));
+  // Signal de dossier, indépendant de l'hôte et des variables : le marqueur de déploiement n'existe que dans la racine de préproduction.
+  if (@is_file(dirname(__DIR__) . '/.deploy-marker')) return true;
   return strpos($host, 'recette.') === 0 || lga_env('LGA_PREPROD') !== '';
```
Résultat local : préproduction détectée sur **tous** les hôtes (recette, `www`, alias, hôte vide) ; production inchangée (aucun marqueur). Syntaxe PHP valide. Ce changement toucherait `api/config.php` (+ sa source de build), supposerait un nouveau commit, un nouveau `sync` et la relance de `verify`/`diag`/audit. **Rien n'est fait sans ta décision.**
En attendant (sans changer de code) : **ne pas créer `lga-config.php` dans le répertoire personnel avant la phase production**. Vérification en lecture seule : `ssh lga-ovh 'ls -l ~/lga-config*.php'` (doit montrer uniquement `lga-config-preprod.php`).

### 4.4 Autres points production
- **Contrôle de la production** : `diag-preprod.php` refuse volontairement tout hôte hors `recette.`. Pour la production, un diagnostic équivalent (booléens seulement, supprimé aussitôt) devra être préparé **avant** la bascule, avec ton accord ; sinon le premier essai réel servira de preuve.
- **Mode non strict de la production** : sans clé `routing`, tout part vers `legrandalcazar@gmail.com` (comportement voulu). La configuration de production devra donc être relue avant la bascule (`routing`, absence de `strict_test_routing`).
- **`mail_from`** n'est lu qu'en mode strict : la production gardera `no-reply@legrandalcazar.com`. Si l'essai de préproduction montre un rejet ou un classement en indésirable de cet expéditeur, la même question se posera en production et demandera une décision distincte.
- **HSTS** : 300 s en recette uniquement ; la production reste à 31 536 000 s (non modifié).

## 5. Risques résiduels

| # | Risque | Gravité | État / action |
|---|---|---|---|
| R1 | Isolation basée sur l'hôte seul (section 4.3) | moyenne si `lga-config.php` existe, faible aujourd'hui | proposition de marqueur ; en attendant ne pas créer `lga-config.php` |
| R2 | Acheminement et réputation de `no-reply@legrandalcazar.com` via `mail()` OVH ; SPF/DKIM du domaine (zone DNS chez Wix, non modifiée) | à lever par l'essai n° 1 | **hypothèse non vérifiée** : l'adresse du serveur OVH n'est peut-être pas dans le SPF du domaine ; verdict seulement après lecture des en-têtes |
| R3 | `REMOTE_ADDR` derrière le répartiteur de charge OVH (`x-iplb-*`) : si c'est l'adresse du répartiteur et non celle du visiteur, la limite « 5 envois par heure » s'appliquerait à **tous** les visiteurs (blocage du formulaire en production) | **à mesurer** (impact production élevé) | l'essai du lot B (autre réseau) le révélera (section 7, point 8) |
| R4 | `X-Forwarded-Proto` : sanitisation par OVH non documentée | faible | la conception reste sûre (en-tête falsifié → 301 mesuré) |
| R5 | Mot de passe de recette : `passwd` non encore exécuté | faible | à planifier |
| R6 | Règles des anciens sous-domaines de langue (9 cas) et `he.` → 302 : non testables avant le DNS | faible | à vérifier après bascule |
| R7 | `SetEnv` inopérant : toute future logique reposant sur une variable d'environnement serait silencieusement inactive | faible | règle ajoutée : ne jamais fonder un contrôle de sécurité sur une variable posée par `.htaccess` sur OVH |
| R8 | Délivrabilité, appareils, Lighthouse, HotelRunner : non testés | — | listes de tests déjà dans le dossier |
| R9 | Limite de débit : une seule fenêtre glissante par IP et par site, comptée même pour les requêtes refusées | faible | le protocole ci-dessous en tient compte |

## 6. Mises à jour de suivi
Révision 9 consignée dans `V9_INDEX_VERSIONS.md`, `V9_RAPPORT_PREPRODUCTION_17-12.md`, `V9_CORRECTION_FORMULAIRES_PREPROD.md`, `V9_CHECKLIST_MISE_EN_LIGNE.md` et `V9_PLAN_RETOUR_ARRIERE.md` (état déployé : `13cdf84d` sur recette ; production inchangée ; `main` = `facd3218`).

## 7. Protocole du premier essai réel de formulaire (**ne pas exécuter sans autorisation explicite**)

**Objectif** : prouver, avec **un seul** message, le trajet complet (formulaire → `contact.php` → `mail()` OVH → boîte de test), sans toucher la boîte professionnelle.

**Pré-conditions (toutes à vérifier avant l'autorisation)**
1. Commit déployé `13cdf84d`, `verify` et `diag` conformes (fait). Rien d'autre déployé depuis.
2. Adresse de test = **ta boîte personnelle de test**, hors domaine `legrandalcazar.com` et différente de `legrandalcazar@gmail.com` (garanti par le code ; contrôle visuel de ta part).
3. Aucune configuration de production dans le répertoire personnel (`ls -l ~/lga-config*.php`).
4. Mac sur ton réseau habituel ; aucun autre essai sur cette IP depuis plus d'une heure.
5. Boîte professionnelle ouverte à côté pour constater qu'**il n'y arrive rien**.

**Déroulé (essai n° 1, catégorie « Contact général »)**
1. Ouvrir `https://recette.legrandalcazar.com/contact/` (FR), s'authentifier. Ouvrir les outils de développement → onglet Réseau.
2. Remplir avec des valeurs **fictives marquées** : nom « TEST V9 », e-mail = une adresse **à toi**, catégorie « Contact général », message `TEST V9 général — 18/12/2026 HH:MM` (heure notée).
3. Envoyer **une seule fois**. Noter : l'écran de succès, la réponse de `POST /api/contact.php` (attendu 200 `{"ok":true}`), l'heure.
4. Contrôles, dans l'ordre :
   - boîte de test : réception sous 5 minutes ; objet `[Contact général] Demande du site — …`, corps complet, aucun lien « Envoyer par e-mail » sur la page ;
   - **en-têtes complets du message** : `From`, `Return-Path`, `Received` (passage par OVH), `Authentication-Results` (SPF, DKIM, DMARC), dossier d'arrivée (boîte principale / indésirables) ;
   - boîte professionnelle : **rien** ;
   - espace OVH, service e-mail : compteurs envoyés / non envoyés / usurpations avant et après.
5. Ne **pas** renvoyer le même message : un doublon en moins de 10 minutes renvoie « succès » sans envoi ; chaque essai suivant doit avoir un texte différent.

**Résultats possibles et décision**
| Constat | Lecture | Suite |
|---|---|---|
| Reçu en boîte principale, SPF/DKIM lisibles | trajet validé | passer aux essais suivants (point 6) |
| Reçu mais classé en indésirable ou SPF « fail/softfail » | trajet fonctionnel, réputation d'expéditeur à traiter | arrêter ; décider avec toi d'un `mail_from` en préproduction (sans toucher DNS/messagerie) ou d'un envoi authentifié ultérieur |
| `ok:true` mais rien reçu après 15 minutes | rejet silencieux possible | vérifier indésirables et compteurs OVH ; envoyer `diag` ; **ne pas** multiplier les envois |
| 503 `preprod_not_configured` | configuration non lue | arrêter ; relancer `diag` ; diagnostic avant toute action |
| 429 | limite atteinte (essais antérieurs) | attendre une heure ; ne rien assouplir |
| Message apparu dans la boîte professionnelle | **incident d'isolation** | arrêt immédiat de tout essai ; m'envoyer l'heure et les en-têtes ; ne rien modifier |

6. **Essais suivants (après validation de l'essai n° 1 seulement)** : 4 autres catégories depuis le Mac (`reservation`, `restaurant`, `bien-etre`, `experiences`) — soit 5 POST au total, la limite est alors atteinte.
7. **Lot B** : 5 catégories (`transfert`, `offre`, `tarif`, `partenariat`, `autre`) depuis l'iPhone en 4G (autre IP) — ou attendre 60 minutes.
8. **Mesure R3** : si, depuis l'iPhone, le **premier** envoi du lot B reçoit un 429 alors que le Mac a déjà fait 5 envois, la limite est partagée par tous les visiteurs → `REMOTE_ADDR` est l'adresse du répartiteur. À signaler **avant toute production** (correction à décider ensemble).
9. Newsletter : le formulaire doit répondre « inscriptions pas encore ouvertes » (aucun appel Brevo).

**Hors protocole** : aucun essai de réservation HotelRunner ; aucune modification Wix, DNS, messagerie ni Search Console/Analytics.

## 8. Décisions attendues d'Othmane
1. Appliquer ou non le **marqueur de préproduction** (section 4.3) — nouveau commit, nouveau `sync`, relance `verify`/`diag`/audit.
2. Autoriser l'**essai n° 1** (section 7), avec l'adresse de test confirmée.
3. Planifier `passwd` (renouvellement du mot de passe de recette).
4. Autoriser (plus tard) la préparation d'un diagnostic de production lecture seule.
