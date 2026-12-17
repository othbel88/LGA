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
- Observation (recette indépendante) : lorsque plusieurs onglets du moteur sont ouverts dans des langues différentes, les traductions peuvent se mélanger ponctuellement (le moteur partage la langue choisie entre onglets via le stockage du navigateur). Comportement propre à HotelRunner, non corrigé ; la langue est bien transmise à chaque ouverture (`?locale=`).
- Observation (recette indépendante) : le bouton « Accueil » du moteur en français renvoie vers `en.legrandalcazar.com`. Réglage HotelRunner non modifié. **À faire lors de la migration vers OVH** : vérifier et faire corriger par le riad dans HotelRunner les liens de retour (Accueil, logo) pour chaque langue.
- Aperçu GitHub (raw.githack) : fichiers JS parfois servis depuis un cache ancien après un push ; vérifier après quelques minutes.

## Lot 2 (16/12/2026) — fenêtre de réservation et harmonisation des boutons
**Principe** : tous les liens d'hébergement vers `…hotelrunner.com/bv3/search` (2 043 occurrences, 9 langues × 15 pages) restent dans le HTML comme solution de secours sans JavaScript. `main.js` intercepte leur clic (sauf clic avec Ctrl/Cmd/Maj ou lien de secours `.av-direct`) et ouvre la fenêtre `#av-modal`, qui contient **le même formulaire** (`avail_data.form_html`, contexte `modal`) — un seul système. Aucun autre point d'entrée vers le moteur n'existe (vérifié par recensement du HTML généré : seuls des liens `/bv3/search`).

**Inventaire des boutons concernés** (classes générées) : Réserver du menu (`a.book`), Réserver du menu mobile (`#mnav .btn.hot`), bouton fixe mobile (`.stick .btn.hot`), « Réserver votre séjour » du héros, bloc Suites de l'accueil, page Suites et chambres, fiches individuelles (y compris fiches « bientôt »), section Privilèges / offres (`pv-cta`), section restaurant (réservation d'hébergement), pied de page, bandeau de réservation avec téléphone, liens issus des pages sources reprises. Exceptions préservées : Lotus et Lilas (« Nous contacter »), offres sur devis, restaurant/hammam/massages/excursions/expériences (formulaires de demande, non modifiés).

**Fenêtre** : croix et Échap ferment ; clic sur le fond ferme ; focus placé sur « Arrivée » puis rendu au bouton d'origine ; Tab piégé dans la fenêtre ; défilement de la page bloqué ; z-index 150, **sous** la bannière de consentement (210/220) qui reste utilisable ; critères conservés pendant la navigation (`sessionStorage`, dates et voyageurs uniquement, aucune donnée personnelle) et synchronisés entre formulaires intégrés et fenêtre. Bouton « Vérifier les disponibilités » placé après la répartition des voyageurs. Une recherche valide ferme la fenêtre.

**Suivi** : `availability_search` (1 seul événement par recherche valide, pas à l'ouverture), `hotelrunner_click` conservé sur les boutons Réserver. Aucun outil activé.

## Lot 3 (17/12/2026) — bannière de cookies et mobile
La fenêtre s'arrête désormais au-dessus de la bannière de consentement tant qu'elle est affichée (`--ckh`, hauteur mesurée toutes les 250 ms, remise à 0 après le choix) : la bannière reste entière, ses boutons ne sont jamais recouverts, la fenêtre défile au-dessus. Contrôle automatisé : 5 langues (fr, ar, en, zh, ru) × 6 tailles (320×568, 360×640, 375×667, 390×844, 412×915, 768×1024) = 266 contrôles, 0 échec : menu mobile → fenêtre, fenêtre au-dessus de la bannière, boutons de bannière non recouverts, 3 chambres avec enfants sans débordement, bouton « Vérifier » atteignable en défilant, page derrière verrouillée, Échap, bouton fixe après défilement, fenêtre pleine hauteur après le choix de consentement. Non testé : clavier virtuel réel d'un téléphone (émulation seulement ; les sélecteurs sont des champs natifs).

## Lot 4 — Recette iPhone : corrections (17/12/2026)

Constats sur iPhone Safari (6 captures) : calendrier natif ouvert automatiquement à l'ouverture de la fenêtre ; liste d'âge d'enfant sans libellé ; titre de la fenêtre masqué sous le bandeau de prévisualisation ; mois affiché en français dans le formulaire arabe.

| Constat | Cause | Correction |
|---|---|---|
| Calendrier natif auto-ouvert | focus programmatique du champ « arrivée » (iOS ouvre le sélecteur au focus) | focus initial sur le titre de la fenêtre (`#av-mt`, tabindex −1) ; piège de focus, Échap et retour du focus conservés ; le calendrier natif s'ouvre au toucher volontaire |
| Âge sans libellé | simple `select` | libellé visible « Âge de l'enfant N » (9 langues, RTL), âges 0–11 conservés |
| Message « Indiquez l'âge de chaque enfant » persistant | message jamais réévalué | `validate()` + `live()` : le message disparaît dès que tous les âges sont renseignés |
| Titre sous le bandeau preview | en-tête non fixe | en-tête (titre + croix) fixe en haut de la fenêtre, décalé de 28 px en prévisualisation, marges de zone sûre |
| Bannière cookies trop haute sur mobile | mise en page desktop | bannière compactée (≤ 55 % de la hauteur), mêmes 3 choix, mode paysage en une ligne |
| Menu mobile : liens sous le logo | liste unique défilante | 3 zones : haut fixe (logo + croix), liens défilants, bas fixe (Réserver + langues sur une ligne défilante) ; la zone s'adapte à la hauteur de la bannière (`--ckh`) |
| Mois en français dans le formulaire arabe | le champ natif `type=date` est affiché selon la langue du système/Safari, pas selon le code du site | NON corrigeable sans remplacer les contrôles natifs. Atténuation tentée : attribut `lang` sur les champs (effet non vérifiable sans appareil). Limite documentée. |

### Tests (distingués)
- Automatisés (build) : test_site 20/20 · accessibilité 74/74 · formulaires 93/93 · redirections 575/575 · visuel 440 affichages / 99 pages, 0 problème.
- Émulation mobile (Chrome, 9 langues × 320×568, 375×667, 390×844, 667×375) : 531 contrôles, 0 échec — menu avant consentement, Réserver atteignable, bannière non recouverte, focus sur le titre (aucun champ date), 3 chambres avec plusieurs enfants, libellés d'âge distincts, effacement automatique de l'erreur, en-tête fixe, pas de débordement horizontal, critères conservés après fermeture/réouverture.
- Scénarios haute/basse saison, aucune disponibilité, 12 chambres tarifées identiques : validés par la recette indépendante (commit 67e029b9), non rejoués.
- Appareil réel (iPhone, Safari) : recette fonctionnelle validée par le propriétaire le 17/12/2026 sur la prévisualisation du commit `8bbaa1a9`, les 9 points ci-dessous testés et validés (bannière compacte ; Réserver accessible avant choix cookies ; menu sans superposition texte/logo ; calendrier fermé à l'ouverture ; calendrier ouvert uniquement au toucher d'un champ date ; titre et croix accessibles au défilement ; âges identifiés ; erreur effacée après correction ; trois chambres correctement transmises à HotelRunner).

### Checklist finale iPhone — RÉSULTAT : validée sur appareil réel (17/12/2026, commit 8bbaa1a9)
1. Ouvrir Réserver (menu et page) : le calendrier ne s'ouvre pas tout seul ; le toucher d'un champ date l'ouvre.
2. 3 chambres, enfants dans plusieurs chambres : un libellé « Âge de l'enfant N » par enfant ; erreur effacée à la saisie.
3. Défiler la fenêtre : titre et croix restent visibles, y compris sous le bandeau de prévisualisation.
4. Menu avant tout choix cookies : Réserver et langues accessibles.
5. Portrait/paysage ; fermer/rouvrir : critères conservés.
6. Formulaire arabe : mois possiblement en français (limite système).
