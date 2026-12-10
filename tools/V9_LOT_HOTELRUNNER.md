# Lot consolidé après audit HotelRunner (10/12/2026)

Cahier : « LOT CONSOLIDÉ DE CORRECTIONS APRÈS AUDIT HOTELRUNNER » (+ §25 peignoirs de Moulay Driss).
Branche de développement : `redesign-grand-alcazar-v2` — prévisualisation : `preview-recette-v9` (la V8 reste disponible en `preview-recette-v8`).

## Ce qui a changé (sources)
| Fichier | Rôle |
| --- | --- |
| `build/rooms_data.py` | Référentiel central des 14 chambres : surfaces, capacités, étages, literie (dimensions confirmées uniquement), équipements confirmés, qualificatif commercial (`TAG`, 9 langues, §11.1), mention « sur demande » et CTA « Nous contacter » (`UI['onreq']`, `UI['contact']`), configuration communicante 37 m² (configurations A–D). Plus de « minibar » : « mini-réfrigérateur ». |
| `build/rooms_desc.py` (nouveau) | Les 126 descriptions (14 chambres × 9 langues), composées à partir de fragments factuels validés : introduction éditoriale historique ou nouvelle + situation/vue, décor, couchage, salle de bains, équipements. Aucun fait hors cahier. |
| `build/build.py` | Cartes (liste, accueil, « découvrez aussi ») : qualificatif sous le nom ; Lotus/Lilas : mention + CTA « Nous contacter » (parcours de contact existant, `?msg=` pré-rempli) à la place du CTA de réservation ; JSON-LD `HotelRoom` : ajout de `bed` (literie standard uniquement), jamais d'`Offer`. |
| `build/style.css` | Style du qualificatif sur les cartes de l'accueil, cartes « sur demande », retour à la ligne propre des longs qualificatifs (Grenat). |
| `tests/test_site.py` | Référentiel validé (`REF`) contrôlé sur le HTML généré : surfaces, capacités, bidet, baignoire/douche, peignoirs exclusivement Moulay Driss, coffre-fort Lotus/Lilas, qualificatifs, CTA Lotus/Lilas, combo 37 m², absence de « minibar », totaux 388 m² / 45 personnes. |

Le nom de la suite Violette devient « Suite Violette » (qualificatif « Junior Suite » dessous) pour éviter la répétition ; l'URL `/suites-chambres-1/suite-junior-violette/` est inchangée.

## Totaux de contrôle (données internes, non publiés)
14 chambres physiques · 388 m² · 45 personnes · 12 chambres réservables en ligne (42 personnes) · Lotus + Lilas sur demande (3 personnes). Grenat + Grenadine n'est pas une 15e chambre.

## Décisions prises sans validation préalable
1. Descriptions : les affirmations non confirmées de l'ancien texte ont été retirées (cèdre, « TV satellite », accès PMR, « seule suite à fenêtres sur l'extérieur », pavement d'Al-Qarawiyyin pour Saphir, mobilier « sculpté à la main »…).
2. Violette : « Junior Suite » seule (nom « Suite Violette ») ; équipements historiques (coffre-fort, téléphone) conservés car non contredits.
3. Grenadine : équipements historiques conservés sauf « minibar » (non confirmé) — voir `AMENITIES_REPRISE.md`.
4. ZIP : photo n°2 de Violette prise dans la source 2000 × 1500 (même cliché que le site, 1800 × 1350).

## Résultats des contrôles (exécutés le 10/12/2026 sur le build final)
| Contrôle | Résultat |
| --- | --- |
| `test_site.py` production / prévisualisation | 18/18 (261 pages / 270 pages testées) |
| Fichiers HTML générés | 279 production, 288 prévisualisation, 225 URL au sitemap — identiques à la référence V8 (aucune page ajoutée ni supprimée) |
| `test_forms.py` | 93/93 |
| `test_a11y.py` | 74/74 |
| `test_redirects.py` | 575/575 (168 anciennes adresses) |
| `test_visual.py` (1 200 affichages, 270 pages, 320 → 1440 px) | 0 problème — un premier passage avait révélé un débordement des listes d'équipements en allemand à 320 px (« Flachbildfernseher »…), corrigé dans `style.css` |
| axe-core (12 pages × mobile/ordinateur, dont Lotus, Lilas, Grenat, versions AR/DE/KO/RU/ZH) | 0 violation |
| Titres/descriptions (225 URL) | 0 doublon, 0 titre ou description hors gabarit |
| Pré-remplissage du formulaire (`?msg=Chambre Lotus`) | vérifié |
Non exécutés : Safari réel sur iPhone, OVHcloud, réservation HotelRunner, Lighthouse (aucune modification de poids ni d'images).
