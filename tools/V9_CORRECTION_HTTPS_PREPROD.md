# V9 — Correction HTTP → HTTPS de la préproduction (révision 6, 17/12/2026, soir)

**Statut : correction PRÊTE et testée en local. NON appliquée sur OVH — en attente de l'autorisation d'Othmane.**

## 1. Anomalie constatée (déclarée par Othmane, capture Terminal)
`curl -sI http://recette.legrandalcazar.com/` répond **401 + `WWW-Authenticate: Basic`** au lieu de rediriger vers HTTPS. Les identifiants pourraient donc être envoyés en clair par un client qui commence en HTTP. Classement : **bloquante avant tout audit authentifié et avant de communiquer l'adresse** (pas bloquante pour la production : l'authentification n'existe que sur recette).

## 2. Cause (vérifiée par reproduction locale)
1. Apache traite l'**authentification** (contrôle d'accès) **avant** les `RewriteRule` des fichiers `.htaccess` (phase « fixup »). Une authentification globale répond donc 401 avant que toute redirection puisse s'exécuter.
2. Le `.htaccess` du site ne redirige vers HTTPS que pour `www.legrandalcazar.com` ; **aucune règle n'existait pour `recette.`**.

## 3. Correction (`tools/deploy/htaccess.preprod.header`)
- Redirection **301 inconditionnelle** des requêtes non HTTPS vers l'adresse **écrite en dur** `https://recette.legrandalcazar.com/…` (pas d'en-tête `Host` repris : aucune redirection ouverte).
- Authentification **uniquement dans une section `<If>` réservée aux requêtes HTTPS** (`%{HTTPS}` ou `X-Forwarded-Proto: https`, ce dernier posé par le répartiteur de charge OVH) ; sinon `Require all granted` : en HTTP **seule la redirection est servie, jamais un contenu**.
- Refus explicite des fichiers cachés (`/.…`) même authentifié (un `<If>` contenant `Require` remplace la protection par défaut des `.ht*` ; le test local l'a révélé et ce bloc le corrige).
- Inchangés : `X-Robots-Tag: noindex, nofollow, noarchive`, `SetEnv LGA_CONFIG_FILE`, `SetEnv LGA_PREPROD 1`.

Raisonnement sécurité : un `X-Forwarded-Proto: https` **forgé** n'ouvre jamais l'accès (il mène à la branche qui exige le mot de passe) ; un `http` forgé ne produit qu'une redirection ; si le répartiteur n'envoyait **aucun** en-tête sur du HTTPS, le comportement est **fermé** (redirection répétée, jamais de contenu).

## 4. Tests locaux (Apache 2.4 local, hôte virtuel temporaire, répartiteur simulé par `X-Forwarded-Proto`)
`tools/build-sources/tests/test_preprod_htaccess.py` : **79/79** — HTTP → 301 avant authentification (adresses, requêtes avec chaîne de requête, POST, fichiers cachés), pas de `WWW-Authenticate` en HTTP, identifiants valides en HTTP → toujours 301, `Host` falsifié → adresse fixe, `X-Forwarded-Proto` falsifié/étrange → aucun accès, HTTPS : 401 / 401 / 401 / 200, noindex partout, pas de boucle, fichiers cachés refusés.
Non-régression sur le build prod34 (site inchangé) : test_site 20/20, test_redirects 714/714, test_a11y 74/74, test_forms 104/104 (derniers résultats, site non modifié depuis).

## 5. Différences local / OVH réel (limites des tests)
| Point | Local | OVH réel | Conséquence |
|---|---|---|---|
| Répartiteur de charge | absent, simulé par `X-Forwarded-Proto` | présent (`x-iplb-*`) | **à vérifier sur OVH** : que le HTTPS arrive bien avec `X-Forwarded-Proto: https` (vu dans `Vary` de la capture ; le script `verify` le confirme par le 200 authentifié) |
| Authentification | fichier lisible par `www-data` | uid Apache OVH : **604 requis** (600 → AH01620) | documents corrigés : `chmod 604` |
| mod_headers, AllowOverride, `<If>` | actifs | `<If>` supporté si Apache ≥ 2.4 (déjà utilisé avec succès par le `.htaccess` OVH existant ? **non vérifié**) | le script `htaccess` contrôle et revient seul en arrière |
| PHP / `mail()` | simulé | restriction du domaine expéditeur | test d'envoi **non fait** (autorisation requise) |
| Règles des sous-domaines | testées avec `Host` | inactives sur recette | à vérifier après bascule |

## 6. Procédure exacte OVH (à exécuter par Othmane seulement après son feu vert)
Pré-requis : `lga-ovh` fonctionne, dépôt à jour (`git pull` sur le Mac, branche dev, commit indiqué au rapport).
1. `tools/deploy/deploy-preprod.sh htaccess` — le script : vérifie le marqueur, **sauvegarde** l'ancien `.htaccess` (`~/backup-preprod/htaccess.before-<horodatage>` + `htaccess.last`), n'installe **que** `.htaccess`, puis contrôle (a) HTTPS sans identifiants = 401 + noindex, (b) HTTP = 301 vers `https://recette.legrandalcazar.com/` sans 401. **Au moindre échec il remet l'ancien fichier** et le dit.
2. `tools/deploy/deploy-preprod.sh verify` (mot de passe saisi masqué) : HTTP/HTTPS, 9 accueils en 200, fichiers sensibles en 403/404.
3. À la main, depuis le Mac : `curl -sI http://recette.legrandalcazar.com/` → `301`, `Location: https://recette.legrandalcazar.com/`.
**Retour arrière manuel** : `ssh lga-ovh 'cp -p ~/backup-preprod/htaccess.before-<horodatage> ~/www-preprod/.htaccess'` (revient à l'état actuel : HTTPS protégé, HTTP en 401). Aucun autre fichier n'est touché ; rien dans Wix, DNS, production, messagerie.

## 7. Renouvellement du mot de passe (après la correction)
Le mot de passe actuel a été saisi dans un terminal et la capture a circulé : **le renouveler**.
`tools/deploy/deploy-preprod.sh passwd` : saisie masquée ×2, **≥ 20 caractères** (l'empreinte bcrypt est lisible par Apache, donc le mot de passe doit être long et aléatoire ; un gestionnaire de mots de passe le génère), transmis par l'entrée standard SSH (jamais en argument), écrit dans `.htpasswd-lga.new` puis `mv` atomique, `chmod 604`, ancien fichier gardé dans `~/backup-preprod/htpasswd.prev` ; contrôle 200 avec le nouveau mot de passe, **retour automatique à l'ancien en cas d'échec**. Supprimer ensuite `htpasswd.prev`. Testé en local (fichier, empreinte vérifiée par `password_verify`, rejet des mots de passe courts ou discordants, mot de passe absent de la liste des processus).
