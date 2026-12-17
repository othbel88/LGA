# Préparation technique OVHcloud — rapport (17/12/2026)

Statut : **documentation uniquement. Rien n'est déployé, aucun DNS modifié, aucun secret créé.**
Légende : [V] vérifié dans le dépôt/en lecture seule · [T] compatibilité théorique · [A] à vérifier sur place (non vérifié ici).

## 1. Accès SSH depuis mon environnement
Aucune clé ni accès SSH à `ssh.cluster130.hosting.ovh.net` dans mon environnement (le réseau sortant est filtré, `~/.ssh` vide). **Aucune vérification serveur n'a donc été faite.** Je n'ai demandé ni reçu aucune clé. Les contrôles ci-dessous sont à lancer depuis ton Mac (`ssh lga-ovh`), en lecture seule :
```
ssh lga-ovh 'pwd; ls -la; ls -la www | head -30; php -v | head -1; php -m | grep -i -E "mbstring|curl|openssl|json"'
ssh lga-ovh 'ls -la ~ ; test -f lga-config.php && echo "config hors public: OUI" || echo "config hors public: NON"'
ssh lga-ovh 'df -h . | tail -1; ls ~/logs 2>/dev/null | head'
```
Précaution restante : comparer l'empreinte de la clé d'hôte OVH (`ssh-keyscan -t ed25519 ssh.cluster130.hosting.ovh.net | ssh-keygen -lf -`) à la documentation officielle OVH / au manager OVH avant toute première connexion automatisée. [A]

## 2. Faits d'hébergement fournis
Web Pro actif jusqu'au 16/12/2030, cluster 130 (Gravelines), SSH `ssh.cluster130.hosting.ovh.net`, SFTP `ftp.cluster130.hosting.ovh.net`, utilisateur `mstmlap`, port 22, home `/homez.1566/mstmlap`, 250 Go, IPv4 145.239.37.162, IPv6 2001:41d0:301::30, PHP 8.4 (confirmé par toi).

## 3. Audit du site (depuis le dépôt)
| Sujet | Constat | Statut |
|---|---|---|
| Nature | Site statique HTML/CSS/JS, 9 langues (FR racine, 8 sous-dossiers), 225 URL dans le sitemap | [V] |
| Racine à viser | Le dossier public du site = `www/` de l'hébergement (à confirmer : dossier racine du multisite OVH) | [A] |
| PHP | Seulement `/api` : `contact.php`, `subscribe.php`, `guard.php`, `config.php`; formulaires par `mail()` | [V] ; PHP 8.4 [T] |
| Config/secrets | `config.php` lit `lga-config.php` **dans le dossier parent** de la racine publique ; aucun secret dans le dépôt ; `.htaccess` interdit l'accès web à `config/guard/lga-config.php` | [V] |
| Anti-spam | garde `guard.php` (+ limitation `/api/.rl`, dossier à rendre inscriptible) ; Turnstile documenté (`docs/TURNSTILE-SETUP.md`) | [V] |
| E-mails | `mail()` : sur Web Pro OVH, l'expéditeur doit être une adresse du domaine ; SPF/DKIM du domaine à contrôler (voir DNS) | [A] |
| `.htaccess` | Apache : redirections 301 de migration, canonique www, HTTP→HTTPS (via `X-Forwarded-Proto` ou `HTTPS`), pages 404/410 par langue, `Options -Indexes`, filtres fichiers sensibles | [V] ; exécution sur OVH [A] |
| En-têtes | nosniff, Referrer-Policy, X-Frame-Options, Permissions-Policy, HSTS (HTTPS seulement), CSP stricte (`form-action 'self'`) | [V] |
| Cache/compression | HTML/XML/TXT `no-cache`; CSS/JS versionnés `?v=` 1 an ; polices immuables ; images 30 j ; DEFLATE | [V] ; modules `mod_headers`/`mod_deflate` OVH [A] |
| MIME | mp4, woff2, webp déclarés | [V] |
| SEO | canonical `https://www.legrandalcazar.com/…`, hreflang 9 langues + x-default, sitemap.xml, robots.txt (`Disallow: /api/`), JSON-LD Hotel, Open Graph | [V] |
| HotelRunner | liens `le-grand-alcazar-riad.hotelrunner.com/bv3/search?locale=…` dans les 9 langues ; aucune modification HotelRunner | [V] |
| SSL | certificat Let's Encrypt OVH à activer pour `www` et apex **avant** bascule (sinon erreur HTTPS à l'ouverture) | [A] |

Limites connues (déjà documentées) : pas de lien direct par chambre, chinois traditionnel non pris en charge, `child_count:?` brut en arabe côté moteur, plafonds invités par chambre, mélange de langues possible entre onglets.

Risques de régression SEO : voir `V9_PLAN_DNS_SEO.md`.

## 4. Architecture de déploiement depuis GitHub (non activée)
| Option | Avantages | Inconvénients |
|---|---|---|
| A. **SFTP/rsync manuel depuis le Mac** (recommandée au départ) | aucun secret hors de ton poste, contrôle total, simple | geste manuel |
| B. GitHub Actions + clé de déploiement | reproductible | secret stocké chez GitHub, risque de déploiement accidentel |
| C. `git pull` côté OVH | simple | nécessite git/SSH sortant sur l'hébergement, `.git` à protéger |

Recommandation : A pour la mise en ligne initiale ; B éventuellement plus tard, avec clé dédiée (jamais ta clé personnelle), restreinte au dossier cible, déclenchement **manuel** (`workflow_dispatch`) depuis une étiquette validée, jamais sur simple push. Garde-fous : build testé (suites) avant publication, somme de contrôle (`sha256sum` de l'arborescence) comparée avant/après, séparation dev / préprod / prod, `main` inchangé tant que non validé. Rien n'est configuré.

## 5. Préproduction sur l'adresse technique OVH (procédure, non exécutée)
1. Créer un sous-dossier isolé (ex. `www-preprod/`) ou un multisite sur l'adresse technique `mstmlap.cluster130.hosting.ovh.net` [A].
2. Protection : `.htaccess` avec authentification (`AuthType Basic`, `AuthUserFile` vers un `.htpasswd` **hors** dossier public), plus `Header set X-Robots-Tag "noindex, nofollow"` et `<meta name=robots noindex>` (déjà présent dans le build preview). `robots.txt` n'est PAS une protection.
3. Retirer/neutraliser les redirections vers `www.legrandalcazar.com` (variable `LGA_BASE`) pour la préprod, sinon la recette repart sur Wix.
4. HTTPS si le certificat de l'adresse technique le permet [A].
5. Recette : pages, 9 langues, RTL, formulaires (mail réel de test avec ton accord), recherche HotelRunner, 404, en-têtes (`curl -sI`), redirections.
6. Mots de passe `.htpasswd` saisis par toi uniquement.

## 6. Sauvegardes et retour arrière
Avant tout : (1) export de la zone DNS Wix (captures + liste texte) ; (2) copie de la configuration Wix (pages/URL, SEO) ; (3) sauvegarde de l'arborescence OVH actuelle (`tar` via SFTP) et de la config PHP/mail ; (4) étiquette Git de la version publiée (`v9-prod-YYYYMMDD`) ; (5) conservation des anciennes valeurs DNS avec TTL. Retour arrière : restaurer l'archive précédente (site) ; pour revenir à Wix, remettre les enregistrements A/CNAME d'origine (valeurs en §DNS du plan) ; contrôles après restauration : accueil 200, HTTPS valide, formulaires, mail, HotelRunner. Les sauvegardes automatiques OVH ne suffisent pas (durée limitée, pas le DNS Wix).

## 7. Non-régression et points de vigilance
- Mail : MX actuels pointent vers OVH (`mx3/mx4.mail.ovh.net`) : ne pas toucher aux MX.
- `/api/.rl` à créer inscriptible ; `lga-config.php` à créer par toi hors du dossier public, jamais dans Git.
- LGA PILOT : non concerné ; ticket OVH `CS17397053` ; PythonAnywhere intact ; isoler site public et application financière (sous-domaine/hébergement distinct, pas de mutualisation de secrets).
