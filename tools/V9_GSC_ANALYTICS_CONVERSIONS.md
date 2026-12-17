# V9 — Search Console, Analytics (GA4) et mesure des conversions (révision 7, 17/12/2026, nuit)

Document unifié. **Rien n'est activé** : aucun identifiant Analytics n'existe dans le code livré (`var GA4_ID = ''`), aucune propriété ni conteneur Google n'a été créé ou modifié, aucune opération distante n'a été faite. Légende : **[V-GPT]** = constaté par ChatGPT en lecture seule dans les consoles Google/OVH le 17/12/2026 et relayé par Othmane (non revérifié par Claude) ; **[V-code]** = prouvé par le code ou les tests de cette révision.

## 1. Google Search Console
| Constat | Source |
|---|---|
| Propriété unique `https://www.legrandalcazar.com/` (ajoutée le 07/01/2025), propriétaire confirmé, validation par **balise HTML**, aucune sanction manuelle, aucun problème de sécurité, robots.txt valide, sitemap `/sitemap.xml` (18 pages découvertes), 16 pages HTTPS / 0 non HTTPS, 675 demandes d'exploration (90 j), aucune donnée Core Web Vitals, aucun service Analytics associé | [V-GPT] |
| Balise `<meta name="google-site-verification" content="nbRdItTZgnjWTwBGKNGD9m5YFGeI7tsych3Xix6BufE">` : définie dans `tools/build-sources/build/build.py` (`GSC_VERIFICATION`, insérée dans l'accueil **français** uniquement) et **présente exactement** dans le fichier généré `index.html` (1 occurrence, aucune sur les pages `/en/` etc.). Jeton identique à celui relevé sur le site Wix | [V-code] |
| Conserver la propriété existante (historique) ; **ne pas utiliser l'outil « Changement d'adresse »** (même domaine, simple changement d'hébergeur) ; validation complémentaire par DNS (TXT) à prévoir **plus tard**, après stabilisation, sans rien modifier maintenant | décision |
| Après bascule : soumettre `/sitemap.xml` (225 URL multilingues contre 18 pages découvertes sur Wix : c'est attendu, 9 langues et 14 chambres) ; surveiller « Pages » et « Couverture » | à faire par Othmane après la mise en ligne |

### Indexation (rapport du 14/12/2026) [V-GPT] : 105 indexées, 42 non indexées
Exclusions **légitimes** : 15 « noindex » (pages juridiques/relais/réservation), 6 « autre page avec canonique correcte », 4 « page avec redirection ». À surveiller sans créer de pages : 11 « explorée, non indexée », 3 « autre canonique choisie par Google », 1 « détectée, non indexée ». Les deux 404 (`/en-gb`, `/es-es`) : **redirections 301 vers `/en/` et `/es/` présentes dans le build du jour et testées** (mapping + `test_redirects` 714/714, 17/12/2026 à 22 h 53). Aucune page n'est recréée pour « réduire » les 42. Décisions maintenues : `he.` en 302 vers `/en/`, hébreu non publié, `covid-19` en 410.

### Référence avant migration (site Wix), 16/09 → 15/12/2026 [V-GPT]
241 clics · ≈ 4 640 impressions · CTR 5,2 % · position moyenne 7,0. À comparer après bascule (même période de 90 jours, à partir de J+28).

### URL prioritaires et mapping (fichier `V9_MAPPING_REDIRECTIONS_SEO.csv`)
| Ancienne URL | Clics / impr. (16/09–15/12) | Nouvelle URL (destination finale) | Code | Sauts | Test local | Test distant |
|---|---:|---|---:|---:|---|---|
| `/` | 162 / 2873 | https://www.legrandalcazar.com/ (servie telle quelle) | 200 | 0 | ✅ 200 direct | à faire (audit distant) |
| `/en` | 22 / 536 | https://www.legrandalcazar.com/en/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |
| `/restaurant` | 16 / 1480 | https://www.legrandalcazar.com/restaurant/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |
| `/service-page/visite-guidée-médina-demi-journée` | 10 / 365 | https://www.legrandalcazar.com/experiences/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |
| `/en/suites-chambres-1` | 6 / 1319 | https://www.legrandalcazar.com/en/suites-chambres-1/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |
| `/en/restaurant` | 5 / 297 | https://www.legrandalcazar.com/en/restaurant/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |
| `/contact` | 4 / 788 | https://www.legrandalcazar.com/contact/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |
| `/en/notre-histoire` | 4 / 520 | https://www.legrandalcazar.com/en/notre-histoire/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |
| `/es` | 4 / 67 | https://www.legrandalcazar.com/es/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |
| `/notre-histoire` | 2 / 1037 | https://www.legrandalcazar.com/notre-histoire/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |
| `/en-gb` | 0 / 0 | https://www.legrandalcazar.com/en/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |
| `/es-es` | 0 / 0 | https://www.legrandalcazar.com/es/ | 301 | 1 | ✅ 1 saut(s) [301] puis 200 — conforme | à faire (audit distant) |

Tous : une seule redirection (aucune chaîne, aucune boucle), jamais vers l'accueil générique. Test local : build du jour (`test_redirects`). **Observation non bloquante** : les trois anciennes fiches « visite guidée de la médina » aboutissent à `/experiences/`, page pertinente (elle contient « Les secrets de la médina — demi-journée / journée complète ») mais sans ancre ; une ancre dédiée pourrait être ajoutée plus tard (10 clics / 365 impressions seulement).

## 2. État réel du suivi dans la V9 (preuves)
| Question | Réponse | Preuve |
|---|---|---|
| Intégration GA4 déjà présente ? | **Préparée, inactive** : consentement Google Consent Mode v2 (tout « refusé » par défaut), `dataLayer`, mécanisme de déblocage conditionnel ; **aucun script Google chargé** | `cookie_consent.js.tmpl`, `grep googletagmanager` dans le HTML du build = 0 |
| Identifiants configurés ? | **Aucun** (`var GA4_ID = ''`) | `js/cookie-consent.js` du build |
| La bannière contrôle-t-elle vraiment le déclenchement ? | **Oui** (nouveau test) : aucune requête Google avant choix, après « Tout refuser », ni après personnalisation sans « statistiques » ; script chargé **uniquement** après « Tout accepter » ; **jamais** sur l'hôte `recette.` même si le visiteur accepte | `tests/test_analytics.py` 13/13 (requêtes Google interceptées, jamais transmises) |
| Événements et conversions ? | Existaient : `room_view`, `hotelrunner_click`, `whatsapp_click`, `phone_click`, `email_click`, `*_request` (après réponse serveur réussie), `newsletter_confirmed` (double confirmation), `availability_search` (départ vers le moteur avec critères). **Ajouté** : `content_view` (offres/Privilèges, restaurant, bien-être, expériences, contact). Relais automatique vers `gtag('event')` seulement si GA4 est configuré et autorisé | `main.js`, `test_a11y` 74/74, `test_analytics` |
| GA4 direct ou GTM ? | **GA4 direct suffit** (voir §5) | analyse |
| Réutiliser ou créer la propriété ? | Voir §4 | |

## 3. Mise en service de GA4 (préparée, à faire par Othmane — rien n'est créé ici)
Le code lit un identifiant **réel** au build : `LGA_GA4_ID=G-XXXXXXXXXX python3 build/build.py …` (format validé ; invalide → le build s'arrête). Sans identifiant : aucun changement (CSP, scripts, requêtes). Avec identifiant : (1) `gtag.js` est chargé **après** consentement « statistiques » seulement et seulement sur `www.legrandalcazar.com` / `legrandalcazar.com` ; (2) `allow_google_signals` et la personnalisation publicitaire sont désactivés ; (3) la **CSP** est élargie aux seules origines nécessaires (`www.googletagmanager.com` en `script-src` ; `*.google-analytics.com`, `*.analytics.google.com`, `*.googletagmanager.com` en `connect-src`/`img-src`), sans `unsafe-inline` ni joker global ; (4) retrait du consentement : collecte coupée (`ga-disable-ID`) et cookies de mesure supprimés.
Procédure (Othmane) : se connecter à Google Analytics avec le compte du riad ; **vérifier d'abord** s'il existe plusieurs propriétés (la fenêtre de préférences avait bloqué l'inspection : une autre propriété n'est pas exclue) ; si la propriété `258005984` est vide et appartient bien au riad, **la réutiliser** en créant un flux Web `https://www.legrandalcazar.com` ; sinon en créer une ; relever l'identifiant de mesure `G-…` ; le transmettre → build → recette (mesure désactivée sur recette) → production. Réglages recommandés : conservation des données 14 mois, signaux Google désactivés, exclusion du trafic interne. Marquer comme **événements clés** : `booking_request`, `availability_search` (départ vers le moteur), `restaurant_request`, `wellbeing_request`, `experience_request`, `transfer_request`, `quote_request`, `contact_request`, `newsletter_confirmed`. Enregistrer les dimensions personnalisées : `category`, `item`, `room_id`, `content_type`, `page_type`, `language_site`, `nights`, `rooms`, `adults`, `children`.
**Politique de confidentialité** : texte inchangé et exact tant que rien n'est activé (« prévu, non actif ») ; à passer en « actif » **le jour de la mise en service** (rubrique GA4 de `privacy_data.py`/`cookies_data.py`, conservation 14 mois déjà rédigée).

## 4. Nomenclature des événements
| Niveau | Événement | Déclencheur | Paramètres (aucune donnée personnelle) |
|---|---|---|---|
| Interaction | `room_view` | ouverture d'une fiche chambre | `room_id` |
| Interaction | `content_view` | pages offres/Privilèges, restaurant, bien-être, expériences, contact | `content_type` |
| Interaction | `whatsapp_click`, `phone_click`, `email_click` | clic sur le lien | — |
| Interaction | `hotelrunner_click` | clic direct sur un lien du moteur (hors fenêtre de recherche) | — |
| Intention | `availability_search` | validation de la recherche du site : **départ vers HotelRunner** avec dates et voyageurs | `page_type`, `language`, `nights`, `rooms`, `adults`, `children` |
| Prospect qualifié | `booking_request`, `restaurant_request`, `wellbeing_request`, `experience_request`, `transfer_request`, `quote_request`, `contact_request` | **uniquement après réponse réussie du serveur** | `category`, `item` |
| Prospect | `newsletter_confirmed` | retour du lien de double confirmation | — |
| **Réservation confirmée** | *(aucun)* | **n'existe pas côté site** : un clic ou une recherche n'est **jamais** une réservation | voir §6 |
Langue (`language_site`), provenance, appareil : rapports standard GA4.

## 5. Google Tag Manager : avantage réel ?
Non dans notre cas. Le site est statique, les événements sont peu nombreux et déjà codés, et la CSP est stricte : GTM ajouterait un second script tiers pouvant en charger d'autres, élargirait la CSP (ou imposerait `unsafe-inline`/`unsafe-eval` selon les balises), alourdirait le chargement mobile et déplacerait la maîtrise du consentement vers l'interface GTM. **GA4 directement intégré est suffisant.** Intérêt de GTM seulement si l'on ajoute de nombreuses balises publicitaires gérées par une agence. L'interface `dataLayer` reste compatible. Aucun compte ni conteneur à créer (aucun n'est visible avec `legrandalcazar@gmail.com` [V-GPT]).

## 6. Suivi site → HotelRunner (faisabilité, **non promise**)
Le site mesure l'intention (`availability_search`) jusqu'au départ. La réservation confirmée a lieu sur le domaine `le-grand-alcazar-riad.hotelrunner.com` : un suivi de bout en bout suppose soit le suivi inter-domaines GA4 (liaison `_gl`) soit une balise de confirmation côté HotelRunner — **à vérifier avec HotelRunner**, sans rien modifier chez eux. Ne pas annoncer de taux de conversion réservation tant que ce point n'est pas validé ; en attendant, le rapprochement se fait par comparaison mensuelle des départs mesurés et des réservations directes du PMS. Le moteur HotelRunner étant sur un autre domaine, il peut aussi exiger sa propre information de consentement.

## 7. Consentement et CSP
Boutons « Tout accepter / Tout refuser / Personnaliser », modification ultérieure via le gestionnaire, conservation 6 mois (`localStorage`, clé `lga_consent_v1`), textes dans les 9 langues (clés de langue vérifiées dans le build), pas de consentement implicite : couverts par `test_a11y` (74/74) et `test_analytics` (FR en navigateur ; les neuf jeux de textes sont vérifiés dans le fichier généré, pas affichés un par un — **à parcourir à l'œil en arabe, chinois, coréen et russe** lors des essais appareils).
