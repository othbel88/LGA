# Recherche de disponibilités — intégration au moteur HotelRunner BV3 (16/12/2026)

Le site ne gère ni disponibilités, ni tarifs, ni promotions, ni réservations : le formulaire transmet les critères au moteur public
`https://le-grand-alcazar-riad.hotelrunner.com/bv3/search`, qui s'ouvre dans un nouvel onglet. Aucune configuration HotelRunner n'a été modifiée,
aucune réservation n'a été saisie ni finalisée pendant les tests.

## Où
- Accueil : bandeau sous le héros (photos non masquées). Page Suites et chambres : au-dessus de la grille. Fiches des chambres réservables : sous la galerie.
- Absent des fiches Lotus et Lilas (« sur demande », bouton « Nous contacter » inchangé), des 4 offres de séjour (sur devis), expériences, restaurant, bien-être, Privilèges.
- Boutons « Réserver » existants : leur lien reçoit `?locale=<code moteur>` (langue conservée) ; voir § Fenêtre de réservation.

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

## Lot 2 (16/12/2026) — fenêtre de réservation et harmonisation des boutons
**Principe** : tous les liens d'hébergement vers `…hotelrunner.com/bv3/search` (2 043 occurrences, 9 langues × 15 pages) restent dans le HTML comme solution de secours sans JavaScript. `main.js` intercepte leur clic (sauf clic avec Ctrl/Cmd/Maj ou lien de secours `.av-direct`) et ouvre la fenêtre `#av-modal`, qui contient **le même formulaire** (`avail_data.form_html`, contexte `modal`) — un seul système. Aucun autre point d'entrée vers le moteur n'existe (vérifié par recensement du HTML généré : seuls des liens `/bv3/search`).

**Inventaire des boutons concernés** (classes générées) : Réserver du menu (`a.book`), Réserver du menu mobile (`#mnav .btn.hot`), bouton fixe mobile (`.stick .btn.hot`), « Réserver votre séjour » du héros, bloc Suites de l'accueil, page Suites et chambres, fiches individuelles (y compris fiches « bientôt »), section Privilèges / offres (`pv-cta`), section restaurant (réservation d'hébergement), pied de page, bandeau de réservation avec téléphone, liens issus des pages sources reprises. Exceptions préservées : Lotus et Lilas (« Nous contacter »), offres sur devis, restaurant/hammam/massages/excursions/expériences (formulaires de demande, non modifiés).

**Fenêtre** : croix et Échap ferment ; clic sur le fond ferme ; focus placé sur « Arrivée » puis rendu au bouton d'origine ; Tab piégé dans la fenêtre ; défilement de la page bloqué ; z-index 150, **sous** la bannière de consentement (210/220) qui reste utilisable ; critères conservés pendant la navigation (`sessionStorage`, dates et voyageurs uniquement, aucune donnée personnelle) et synchronisés entre formulaires intégrés et fenêtre. Bouton « Vérifier les disponibilités » placé après la répartition des voyageurs. Une recherche valide ferme la fenêtre.

**Suivi** : `availability_search` (1 seul événement par recherche valide, pas à l'ouverture), `hotelrunner_click` conservé sur les boutons Réserver. Aucun outil activé.
