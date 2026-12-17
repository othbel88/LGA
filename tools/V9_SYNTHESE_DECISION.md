# Synthèse de décision — 17/12/2026 (soir, révision 3)

## Ce qui est réellement vérifié
- **Code** : 4 suites sur le build de production (Apache local, pas OVH) : test_site 20/20 (261 pages), test_redirects 714/714 (233 anciennes adresses), test_a11y 74/74, test_forms 93/93. Recette iPhone V9 validée sur appareil réel (`8bbaa1a9`).
- **SEO** : 149 URL Search Console + 168 URL historiques + sitemap Wix + 10 sous-domaines rapprochés dans `V9_MAPPING_REDIRECTIONS_SEO.csv` (302 lignes) : 302/302 conformes en local.
- **Faits OVH/Wix/mail/DNS** fournis par Othmane (CLI, zone 22 enregistrements, MX Plan 100, Wix en sous-répertoires, hébreu masqué, Search Console `www`).
- **Préproduction** : `.htaccess` préprod testé en local (401, noindex, pas de redirection vers la production). **Script jamais exécuté contre OVH.**
## Corrections faites ce soir (code et documents)
- 12 URL `booking-calendar/*` (404) → 301 ; `/en-gb`, `/es-es` → 301 ; règles de redirection des 10 anciens sous-domaines (`he.` en 302 → `/en/`, réversible) ; balise Search Console conservée dans le build ; script `tools/deploy/deploy-preprod.sh` unique (remplace des commandes `rsync` contradictoires) ; délais d'annulation SSL unifiés (30 min/2 h) ; scénarios réévalués (A/B/C/C-court) en séparant **mail / DNS / site**.
## Risques réellement bloquants (avant mise en production)
1. **HTTPS à la bascule** : certificat OVH non émis avant pointage ; import anticipé = piste non confirmée ni testée.
2. **A apex / CNAME `www` modifiables dans Wix ?** — inconnu ; sinon A impossible sans déconnecter Wix.
3. **Messagerie** : MX incohérents entre zone Wix, manager et documentation ; redirection existante non inspectée → aucun changement MX tant que non levé.
4. `lga-config.php` de production à créer par Othmane ; modules Apache/PHP web OVH non vérifiés.
## Risques non bloquants
Comportement actuel de `he.` et des sous-domaines (liens externes anciens, lien HotelRunner « Accueil → en. ») ; `covid-19` en 410 ; fluctuations SEO normales après migration ; limites HotelRunner connues ; mois arabe iOS ; liens externes non ventilés par page.
## Informations encore à obtenir
Diagnostic MX Plan et cible de la redirection existante ; réponse écrite Wix (utile surtout pour C) ; PHP web/quota/logs/empreinte SSH ; méthode d'ownership confirmée dans Search Console ; DMARC (adresse de rapport).
## Décisions à prendre par Othmane
(1) A pour S, M séparé, D reporté ; (2) `he.` : 302 → `/en/` ; (3) `covid-19` ; (4) noms d'adresses mail et architecture (`V9_PLAN_MESSAGERIE_OVH.md`) ; (5) autorisations listées dans le rapport final.
## Estimation avant mise en ligne
≈ 11–15 h de travail actif, **≥ 2 jours ouvrés calendaires** jusqu'au « go » (attentes : certificat `recette`, réponse Wix) puis TTL 48 h avant S ; détail : `V9_PLANNING_DEPLOIEMENT.md`.
## Garanties
`main` = `facd3218` (non modifié) ; aucun déploiement ; aucun DNS/Wix/OVH/HotelRunner/Booking/Expedia modifié ; aucun service souscrit ; PILOT/Facturation non touchés.
