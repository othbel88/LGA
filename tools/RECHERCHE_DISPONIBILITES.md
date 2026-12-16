# Recherche de disponibilités — intégration au moteur HotelRunner BV3 (16/12/2026)

Le site ne gère ni disponibilités, ni tarifs, ni promotions, ni réservations : le formulaire transmet les critères au moteur public
`https://le-grand-alcazar-riad.hotelrunner.com/bv3/search`, qui s'ouvre dans un nouvel onglet. Aucune configuration HotelRunner n'a été modifiée,
aucune réservation n'a été saisie ni finalisée pendant les tests.

## Où
- Accueil : bandeau sous le héros (photos non masquées). Page Suites et chambres : au-dessus de la grille. Fiches des chambres réservables : sous la galerie.
- Absent des fiches Lotus et Lilas (« sur demande », bouton « Nous contacter » inchangé), des 4 offres de séjour (sur devis), expériences, restaurant, bien-être, Privilèges.
- Boutons « Réserver » existants conservés : leur lien reçoit désormais `?locale=<code moteur>` (langue conservée).

## Paramètres vérifiés (navigateur intégré)
| Paramètre | Valeur | Résultat |
|---|---|---|
| `search` | JSON encodé : `checkin_date`, `checkout_date` (AAAA-MM-JJ), `day_count`, `room_count`, `total_adult`, `total_child`, `rooms[]` (`adult_count`, `guest_count` = adultes + enfants, `child_count`, `child_ages[]`), `guest_rooms{"0":…}` | Dates, chambres, adultes, enfants repris dans l'en-tête du moteur, disponibilités chargées |
| `locale` | fr-FR, en-US, es-ES, it-IT, de-DE, ar-SA, zh-CN, ko, ru | Langue du moteur correcte pour les 9 langues ; combinable avec `search` |
Les codes du moteur diffèrent des nôtres pour ar, zh, ko, ru (table `ENGINE_LOCALE` dans `build/avail_data.py`). Les paramètres `lang`, `language`, `hl` n'ont aucun effet.

## Comportement du formulaire
Dates : arrivée ≥ aujourd'hui, départ > arrivée, séjour d'1 nuit possible, aucune durée minimale. Chambres 1 à 5 ; par chambre adultes 1–10, enfants 0–6, âge de chaque enfant obligatoire (0–11 ; 12 ans et plus à compter comme adulte, mention affichée). Âge 0 accepté par le moteur.
Sécurité : la politique CSP du site impose `form-action 'self'` ; l'ouverture se fait donc par lien (JavaScript, `rel=noopener`), sans iframe ni bibliothèque. Aucune donnée personnelle ou bancaire. Repli sans JavaScript ou en cas d'erreur : lien « Accéder directement au moteur de réservation » (avec langue).
Suivi préparé, sans outil installé : événement `availability_search` poussé dans `dataLayer` (page, langue, nuits, chambres, adultes, enfants), en plus de `hotelrunner_click` existant. Le suivi des réservations réelles reste un chantier distinct.

## Tests exécutés (aucune réservation)
| Cas | Résultat |
|---|---|
| 1 adulte, 1 nuit (accueil) | URL correcte, moteur : 12 chambres |
| 2 adultes, 2 nuits | OK |
| 2 adultes + 2 enfants (4 et 10 ans), 3 nuits (page Suites) | OK ; le moteur filtre selon la capacité (3 chambres proposées) |
| 3 chambres avec répartition (2 ad ; 1 ad ; 2 ad + 1 enf.) | OK, « 3 chambres, 5 adultes, 1 enfant » |
| Haute saison 8–11 oct. 2027 | Grenadine « non disponible », le moteur propose d'autres dates |
| Très long terme (juin 2029) | aucune chambre réservable, géré par le moteur |
| Dates passées, départ ≤ arrivée, âge manquant | messages d'erreur dans les 9 langues, pas de redirection |
| 9 langues × 1280 et 375 px | locale correcte, pas de débordement, arabe en RTL |
| Moteur en arabe | `locale=ar-SA` : rendu RTL correct |
| Suites : test_site 20/20, a11y 74/74, formulaires 93/93, redirections 575/575, visuel 440 affichages 0 problème |

## Limites HotelRunner (à connaître)
- Pas de lien profond vers une chambre précise : aucun paramètre vérifié ; les fiches renvoient donc vers la recherche générale (critères conservés), toutes les chambres disponibles restant visibles. Rien n'a été inventé.
- `zh-CN` s'affiche en caractères traditionnels dans le moteur.
- En arabe, le libellé du nombre d'enfants apparaît brut (« child_count:? ») dans l'en-tête du moteur.
- Le moteur plafonne à 10 adultes et 6 enfants par chambre et ne passe pas la langue via `lang` ; le sélecteur interne de langue recharge sans critères.
- Non testés : réservation complète (volontairement), navigation clavier dans le moteur lui-même.
- Aperçu GitHub (raw.githack) : fichiers JS parfois servis depuis un cache ancien après un push ; vérifier après quelques minutes.
