# Synthèse de décision — **VERSION DÉFINITIVE : révision 5** (17/12/2026, soir)

## Confirmation Wix (conseiller, écrite, 17/12)
A apex et CNAME `www` modifiables **en conservant les serveurs DNS Wix** ; retour aux anciennes valeurs possible sans perte ; propagation jusqu'à 48 h (retour compris) ; sous-domaines multilingues non pris en charge en pointage ; **TTL 300 s impossible**.
## Décisions retenues
1. **Scénario A retenu** ; **transfert définitif des serveurs DNS vers OVH reporté** après stabilisation du nouveau site ; **messagerie séparée**.
2. **Plus d'attente préparatoire de 48 h** (TTL non abaissable) ; retour arrière **lent** (jusqu'à 48 h) → la préproduction doit être validée avant la bascule.
3. `he.` en **302** vers `/en/`, hébreu non publié ; **410 maintenu** pour `covid-19` ; Wix et son abonnement **conservés en secours** ; préproduction **sans attendre** M ni D.
4. Mise en œuvre pas à pas : **A1 et A2 d'abord** (`V9_OPERATIONS_A1_A2.md`), puis A3 et A4 après validation.
## Ce qui est vérifié
Tests locaux sur le build final : site 20/20 (261 pages), redirections 714/714, accessibilité 74/74, **formulaires 104/104** (dont le mode strict de préproduction). SEO : 302/302 lignes du mapping conformes en local. OVH (lecture API par l'assistant OVH) : MX Plan, zone OVH inactive, hébergement, expiration du domaine 22/01/2027. DNS public (17/12) : `recette` NXDOMAIN, `ovhcontrol` absent, NS Wix. Docs lues : OVH (SSL custom, multisite, MX Plan, DMARC), Google (redirections, déménagement, Gmail 16/12).
## Corrections de cette révision
- **Formulaires de préproduction** : mode strict — aucun envoi sans adresse de test valide, **aucun repli vers `legrandalcazar@gmail.com`** (ni autre adresse du domaine), activé par config, variable `LGA_PREPROD` **et** nom d'hôte `recette.` (trois voies indépendantes) ; production inchangée.
- **SSL** : distinction **attente autorisée** (« En création », ≤ `Tmax = min(1,5 × D ; 2 h)`, aucun retour) / **échec définitif** (erreur Console, `Tmax` dépassé, erreur de certificat persistante sur apex/`www`) ; anciens sous-domaines hors critère (`V9_PREPARATION_OVH.md` §5.4).
- **Planning** recalculé : ≈ 11–15 h actives, **≈ 2 jours ouvrés** (au lieu de ≈ 4).
## Risques bloquants (production)
1. Fenêtre HTTPS à la bascule (inévitable ; délai `D` à mesurer sur `recette.`).
2. Retour arrière lent (≤ 48 h) : validation complète de la préproduction obligatoire.
3. Routage actuel des adresses du site inconnu (ancien service Redirect) : aucun changement de MX avant inventaire.
4. `lga-config.php` de production à créer par Othmane ; `mail()` exige le domaine rattaché à l'hébergement.
## Non bloquants
Anciens sous-domaines `fr.`…`he.` (non servis par Wix après S ; repointés vers OVH si Wix autorise la modification) ; fluctuations SEO normales ; limites HotelRunner ; mois arabe iOS ; renouvellement du domaine (22/01/2027).
## À obtenir / décider
Adresse e-mail de test (pour A4) ; archivage du message Wix ; CNAME de langue modifiables ? ; inventaire du routage mail ; adresse de rapports DMARC.
## Garanties
`main` = `facd3218` ; aucun déploiement ; aucun DNS/Wix/OVH/HotelRunner modifié ; aucun service souscrit ; PILOT/Facturation non touchés.


## Mise à jour du 17/12/2026 (soir, révision 6)
Préproduction réelle en ligne (déclarée par Othmane) ; une anomalie bloquante pour la suite (HTTP en 401) a une correction testée localement (79/79), non appliquée. Voir `V9_RAPPORT_PREPRODUCTION_17-12.md`. Les décisions de la révision 5 (scénario A, Wix conservé, `he.` en 302, 410 covid, SSL Let's Encrypt après pointage) restent inchangées.

## Mise à jour révision 7 (17/12/2026, nuit)
Rapprochement avec les vérifications Google/OVH : rien à refaire sur la balise Search Console, le mapping des URL prioritaires et les 301 `/en-gb`, `/es-es` (prouvés) ; GA4 préparé de façon **configurable et inactive**, GTM jugé inutile ; HSTS de recette réduit (production inchangée) ; l'assainissement de `X-Forwarded-Proto` par OVH n'est **pas prouvé** mais la conception reste sûre. Tout est dans `V9_RAPPORT_PREPRODUCTION_17-12.md` (révision 7, synthèse par catégorie).
