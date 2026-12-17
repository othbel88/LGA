# Synthèse de décision — 17/12/2026 (soir, révision 4)

## Décisions d'Othmane retenues (17/12) — aucune exécution autorisée
1. **Scénario A** pour la bascule du site, sous réserve de faisabilité dans Wix ; migration des serveurs DNS vers OVH **plus tard** ; **messagerie séparée**.
2. **`he.`** : redirection **302 temporaire** vers `/en/`, **hébreu non publié**, réversible (aucune page ni hreflang hébreu, aucun 410).
3. **`covid-19`** : **410 maintenu**.
4. **Wix et son abonnement conservés** comme solution de secours.
5. **Préproduction `recette.legrandalcazar.com` sans attendre** la messagerie ni la migration DNS.

## Ce qui est réellement vérifié
- **Code (Apache local, pas OVH)** : test_site 20/20, test_redirects 714/714, test_a11y 74/74, test_forms 93/93 ; recette iPhone V9 validée sur appareil réel (`8bbaa1a9`). Mapping SEO : 302/302 lignes conformes en local (`V9_MAPPING_REDIRECTIONS_SEO.csv`).
- **Lu sur le compte OVH par l'assistant (API, lecture seule)** : MX Plan 100 (MX attendus, SPF, deux CNAME DKIM, redirection `postmaster`), zone OVH inactive (18 enregistrements), hébergement (250 Go, un site, Apache 2.4, PHP 8.4/8.5), domaine OVH expirant le **22/01/2027** (renouvellement auto).
- **Documentations lues** : OVH (`ssl-custom`, multisite, MX Plan, DMARC, redirections), Google (Search Console, redirections, déménagement ; **Gmail 16/12/2026**).
- **Préproduction** : `.htaccess` préprod et hachage bcrypt testés sur Apache local ; script jamais exécuté contre OVH.

## Corrections de cette révision
- **SSL** : l'import d'un certificat externe **exige aussi** un pointage préalable (doc officielle) → piste abandonnée ; un seul chemin : Let's Encrypt OVH après pointage, délai **mesuré sur `recette.`**, plafond 1,5× (max 2 h), fenêtre HTTPS à accepter explicitement.
- **Messagerie** : MX exacts 1 `mx1` / 5 `mx2` / 100 `mx3` ; SPF et CNAME DKIM exacts ; la « discrépance » MX est levée (liste `mx0–mx4` de la doc = liste générique) ; **Gmail** : « Send as » maintenu, POP et Gmailify arrêtés en janvier 2027 → réception par redirection, pas par POP.
- **Zones** : écarts Wix/OVH tabulés ; la zone OVH a **A = 184.72.58.6** (pas l'hébergement), pas de sous-domaines de langue, ni DKIM/DMARC.
- **TXT `ovhcontrol`** : la doc décrit ce TXT pour les domaines **externes** et ne tranche pas notre cas ; l'assistant OVH le juge requis → on crée **ce que la Console affiche**.
- **Formulaires** : `routing` vide enverrait les tests à `legrandalcazar@gmail.com` ; la config de préproduction route toutes les catégories vers **une adresse de test**.
- Script : refus de déployer le commit de `main` (comparaison de SHA) ; délais d'annulation unifiés ; planning en trois pistes.

## Risques bloquants (avant production, pas avant la préproduction)
1. **Fenêtre HTTPS** à la bascule (inévitable) — mesurée sur `recette.`.
2. **Faisabilité Wix** de A (A apex/CNAME `www` modifiables) — non vérifiée.
3. **Messagerie** : routage actuel des adresses du site inconnu (ancien service *Redirect*) — pas de changement de MX avant inventaire.
4. `lga-config.php` de production à créer par Othmane ; `mail()` exige le domaine rattaché à l'hébergement.
## Non bloquants
`he.`/sous-domaines (liens anciens, lien HotelRunner « Accueil → en. »), fluctuations SEO normales, limites HotelRunner connues, mois arabe iOS, **renouvellement du domaine 22/01/2027** à contrôler.
## Informations encore à obtenir
Faisabilité Wix ; inventaire du routage mail ; adresse de rapports DMARC ; noms de boîtes ; méthode d'ownership Search Console ; empreinte SSH.
## Estimation
Préproduction : ≈ 7–10 h actives, ≈ 1 jour ouvré. Production : ≈ 4 jours ouvrés après A1 (TTL 48 h). Détail : `V9_PLANNING_DEPLOIEMENT.md`.
## Garanties
`main` = `facd3218` ; aucun déploiement ; aucun DNS/Wix/OVH/HotelRunner/Booking/Expedia modifié ; aucun service souscrit ; PILOT/Facturation non touchés.
