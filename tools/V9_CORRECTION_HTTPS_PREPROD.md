# V9 — Correction HTTP → HTTPS de la préproduction (révisions 6 et 7, 17/12/2026)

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
`tools/build-sources/tests/test_preprod_htaccess.py` : **80/80** (79 en révision 6, + HSTS court) — HTTP → 301 avant authentification (adresses, requêtes avec chaîne de requête, POST, fichiers cachés), pas de `WWW-Authenticate` en HTTP, identifiants valides en HTTP → toujours 301, `Host` falsifié → adresse fixe, `X-Forwarded-Proto` falsifié/étrange → aucun accès, HTTPS : 401 / 401 / 401 / 200, noindex partout, pas de boucle, fichiers cachés refusés.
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

## 8. Révision 7 — confiance accordée à `X-Forwarded-Proto`, HSTS, retours arrière

### 8.1 Que garantit (ou non) le répartiteur OVH ?
- **Documentation OVH consultée** : le guide du service *OVHcloud Load Balancer* (produit distinct des hébergements mutualisés) avertit que les champs `X-Forwarded-*` « peuvent être manipulés par un client malveillant » et ne doivent être pris en compte que s'ils viennent d'une source de confiance. Les guides de l'hébergement mutualisé (réécriture d'URL, passage en HTTPS) **ne documentent pas** la manière dont l'en-tête est posé ni s'il remplace un en-tête fourni par le client ; un fil de la communauté OVH (2017) signale même que cet en-tête avait été « non fiable » pour des raisons d'infrastructure. **Conclusion : l'assainissement de l'en-tête par le répartiteur n'est pas prouvé par la documentation, et un 200 authentifié ne le prouve pas non plus.**
- **La conception ne dépend donc pas de cette garantie** : un `X-Forwarded-Proto: https` forgé sur une requête HTTP n'ouvre **jamais** l'accès (il mène à la branche qui exige le mot de passe : 401) ; un `http` forgé ne produit qu'une redirection ; l'absence d'en-tête sur du vrai HTTPS ferme l'accès (redirection) ; la redirection a une cible écrite en dur. Le seul effet d'un en-tête forgé est un 401 en HTTP : l'utilisateur ne doit **jamais** y saisir d'identifiants (aucun navigateur ne le fait spontanément ; l'adresse publiée est en HTTPS). Test local : 80/80, dont toutes ces combinaisons.
- **Mesure réelle sur OVH (à autoriser)** : `deploy-preprod.sh verify` exécute désormais, **avec des identifiants fictifs uniquement**, trois essais avant la saisie du vrai mot de passe : HTTP + identifiants fictifs → 301 attendu ; HTTP + en-tête forgé sans identifiants → **301 = le répartiteur remplace l'en-tête** (idéal) ou **401 = en-tête transmis mais requête protégée** (acceptable, consigné) ; tout autre code → échec ; HTTP + en-tête forgé + identifiants fictifs → 301 ou 401, jamais 200.
- Piste complémentaire non appliquée : détecter le HTTPS avec `%{HTTPS}` seul si OVH le renseigne (le fil de 2017 montre `HTTPS=on` dans PHP) ; à examiner après mesure, jamais sans test (risque de boucle).

### 8.2 HSTS en préproduction
Nouveau fichier `tools/deploy/htaccess.preprod.footer` (ajouté **après** le `.htaccess` du dépôt) : `Header always set Strict-Transport-Security "max-age=300"`. Test local : l'hôte de recette renvoie `max-age=300`. **La production n'est pas touchée** (le `.htaccess` du dépôt garde `max-age=31536000`). Conséquences : HSTS ne vaut que pour l'hôte `recette.legrandalcazar.com` (aucun `includeSubDomains`, aucun `preload`, donc ni `www` ni la messagerie) ; Safari/Chrome qui ont déjà mémorisé 1 an pour la recette **remplacent** cette valeur par 300 s à leur prochaine visite HTTPS ; avant cela, ils forcent HTTPS (ce qui est sans inconvénient : la recette n'a pas de HTTP utile). Si un problème de certificat survenait, 300 s limite le blocage.

### 8.3 Retour arrière complet
`htaccess` sauvegarde `htaccess.before-<horodatage>` puis ne garde la nouvelle version que si les contrôles HTTP/HTTPS passent. Si `htaccess` réussit mais que `verify` échoue ensuite : **`deploy-preprod.sh rollback`** remet la dernière sauvegarde `htaccess.before-*` (testé avec un serveur simulé) et contrôle la protection ; `restore` reste disponible (`htaccess.last`). `verify` quitte en erreur et affiche cette commande dès qu'un contrôle critique échoue (HTTP ≠ 301, HTTPS authentifié ≠ 200, fichier sensible lisible, HSTS ≠ 300). `passwd` restaure seul l'ancien mot de passe si le 200 échoue.

### 8.4 Identifiants : où peuvent-ils fuir ?
Mot de passe saisi par `read -rs` (non affiché), transmis à `curl` par `-K <(…)` (descripteur de fichier : absent de `ps`), transmis à SSH par l'entrée standard (jamais en argument) — vérifié sur la liste des processus lors du test local de `passwd`. Il n'est écrit dans aucun rapport ni journal, et les redirections du script n'incluent jamais les identifiants (la redirection serveur est en dur et sans identifiants).
