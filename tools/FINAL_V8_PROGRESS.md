# LOT FINAL V8 — Suivi de progression

Cahier de référence : `tools/FINAL_V8_SPECIFICATIONS.md` (copie verbatim de l'upload
`57d84dcd-attachment.txt`, 2509 lignes). Ce cahier **remplace** toute version antérieure de ce
dernier lot et doit être relu en priorité en cas de compression de contexte, avant de redemander
quoi que ce soit à Othmane.

Les fichiers `COMMERCIAL_SPECIFICATIONS.md` et `COMMERCIAL_UPDATE_PROGRESS.md` (lot commercial
précédent, clos et validé le 01/12/2026, tag local `v8-commercial-validated`) sont **conservés
tels quels**, non écrasés, pour mémoire et traçabilité.

Rappel des contraintes absolues (§0.3 du cahier) : ne jamais inventer de fait ; travailler
uniquement sur `redesign-grand-alcazar-v2` (source) et `preview-recette-v8` (préview) ; ne jamais
toucher `main`, Wix, OVH ou les DNS ; pas de V9 ni de refonte générale ; pas de nouvel audit
Lighthouse ; pas de tentative de contournement de la restriction GitHub sur le push de tag ;
`DESERT_CIRCUIT_PUBLISHED` reste `False` sauf instruction explicite ; ne rien publier
officiellement.

## État d'avancement par section

| Section | Sujet | État |
|---|---|---|
| §0 | Méthode de démarrage (backup/sauvegarde du cahier) | **Fait** — cahier sauvegardé, ce fichier créé, archives inspectées |
| §1 | Bibliothèque photographique (chambres V2 + parties communes V2) | **En cours** — chambres/suites + restaurant + bassin + carrousel accueil faits (101 photos) ; expériences/patios(galerie)/portrait fondateurs restants |
| §2 | Histoire des fondateurs / presse | À faire |
| §3 | Avis clients / distinctions | À faire |
| §4 | Mentions légales | À faire |
| §5 | CGV (44 articles) | À faire |
| §6 | Préservation des contenus commerciaux validés (vérification uniquement, pas de refonte) | À faire |
| §7 | Politique de confidentialité | À faire |
| §8 | Politique de cookies et consentement | À faire |
| §9 | Hébergement, messagerie et formulaires (préparation/documentation uniquement) | À faire |
| §10 | Newsletter et outils marketing (préparation/documentation uniquement) | À faire |
| §11 | Charte éditoriale multilingue (application transverse) | À faire |
| §12 | Organisation des sources / reproductibilité | À faire |
| §13 | Recette ciblée et clôture du lot | À faire |

## Journal

- **01/12/2026** — Réception du nouveau cahier (remplace toute version antérieure de ce lot) + 4
  fichiers uploadés (`LGA_selection_chambres_web_V2.zip`, `LGA_selection_parties_communes_web_V2.zip`,
  `LGA_Distinctions_2026_et_Presse.zip`, cahier texte). Lecture intégrale du cahier (2509 lignes).
  Vérification de l'état git (`redesign-grand-alcazar-v2` propre, synchronisé avec origin, aucune
  modification en attente). Relecture de `COMMERCIAL_SPECIFICATIONS.md` /
  `COMMERCIAL_UPDATE_PROGRESS.md` pour continuité. Sauvegarde verbatim du cahier dans
  `tools/FINAL_V8_SPECIFICATIONS.md`. Création de ce fichier de suivi.
- **01/12/2026** — Inspection des 3 archives ZIP (manifestes JSON + LIRE-MOI.txt). §1 (volet
  chambres/suites) réalisé : 80 des 81 photos `LGA_selection_chambres_web_V2.zip` intégrées en
  pur ajout dans les 14 galeries (aucune suppression, aucune couverture remplacée — les
  candidates "couverture" sont ajoutées en fin de galerie pour arbitrage ultérieur d'Othmane).
  1 photo écartée (doublon pixel-identique confirmé par comparaison visuelle directe : Ambre,
  `IMG_5271.JPG` vs `LeGrandAlcazar-9.jpg`, conservé `LeGrandAlcazar-9.jpg`). Les 4 TIFF
  professionnels intégrés comme attendu (3 Moulay Driss, 1 Lalla Meriem). Nouvelle photo dédiée
  aux chambres communicantes Grenat/Grenadine ajoutée dans l'encart `rcombo-box` des deux fiches
  (jamais dans leurs galeries individuelles), via `build/rooms/_shared/` (nouveau mécanisme de
  copie ajouté à `build_rooms()`). Build complet vérifié (126 pages préview, 0 lien cassé sur
  605 liens internes). Commits : `redesign-grand-alcazar-v2@3b3ffbf`,
  `preview-recette-v8@d30dec4` — tous deux poussés sur origin avec succès.
  Reste pour §1 : volet parties communes (`LGA_selection_parties_communes_web_V2.zip`, 62
  photos — portrait fondateurs, terrasses, restaurant, expériences, bien-être, patios).
- **01/12/2026** — §1 volet parties communes (partiel) : 16 des 16 photos "Restaurant et
  gastronomie" intégrées dans la galerie déjà prévue sur la fiche Restaurant (slot
  `_RESTO_REAL_PHOTOS`, passée de 4 à 20 photos), légendes volontairement génériques sur les
  plats marqués "confirmer avant légendage" (pastilla, dessert feuilleté, tajines) — aucune
  recette ni garniture non confirmée n'est nommée. La photo du bassin (page Bien-être) a été
  remplacée par une photo professionnelle dédiée du nouveau lot (sans réserve de confirmation
  dans le manifeste), répondant à l'incertitude documentée dans le lot commercial précédent.
  Le hammam reste volontairement en texte seul : sa photo candidate est marquée "confirmer
  installation actuelle" par Othmane — pas affichée tant que non confirmée. 5 photos parties
  communes (patio, terrasse, portes sculptées, salon traditionnel, fontaine) ajoutées en fin
  du carrousel d'accueil (`js/slides.json`), sans toucher à la première image (LCP). Build
  vérifié à chaque étape (126 pages, 0 lien cassé). Commits :
  `redesign-grand-alcazar-v2@b362bf3` puis `@885e6e6`, `preview-recette-v8@d3e53ed` puis
  `@7fbf412` — tous poussés sur origin.

  **Bilan §1 à ce stade — photos non encore utilisées (conservées, aucune supprimée) :**
  - Portrait officiel des fondateurs (`fondateurs/portrait-officiel.webp`) : réservé à la page
    Histoire enrichie (§2), pas encore traité.
  - 18 photos "Expériences et artisanat" (médina, tanneries, Volubilis, artisans…) : la page
    Expériences actuelle est généré par extraction (scraping) d'une page HTML historique
    (`book-online`) à raison d'une seule image par prestation réservable — architecture non
    adaptée à une galerie libre sans risque de régression. Non intégrées dans ce lot ; à
    traiter via une évolution dédiée si Othmane le souhaite (hors périmètre "ne pas transformer
    cette étape en nouvel audit intégral").
  - 2 photos bien-être restantes (`bassin-frontal`, `bassin-detail`) : déjà copiées dans
    `assets/media/` (`lga-bassin-frontal.jpg`, `lga-bassin-detail.jpg`) mais pas encore
    affichées (la section bassin n'a qu'un seul emplacement photo) — disponibles pour un futur
    usage (page Galerie générale, par exemple).
  - 18 photos "Patios et parties communes" restantes (hors les 1 retenue pour le carrousel
    d'accueil) : copiées nulle part pour l'instant, disponibles si Othmane souhaite enrichir la
    page Galerie générale (`.gal-sec`) — mécanisme plus complexe (scraping + fusion avec la page
    Histoire), non modifié dans ce lot pour éviter tout risque de régression sur une page déjà
    validée.
  - 4 photos "Terrasses et vues panoramiques" restantes (hors les 1 retenue pour le carrousel) :
    idem, disponibles mais non affectées à un emplacement dans ce lot.
  Aucune de ces photos non utilisées n'est perdue : toutes restent disponibles dans l'archive
  d'origine (`/mnt/user-data/uploads/LGA_selection_parties_communes_web_V2.zip`) pour un usage
  ultérieur.

## Points à ne pas redemander à Othmane (déjà fournis dans le cahier ou les archives)
- Toutes les données légales (§4), le texte CGV intégral (§5), les tableaux d'avis/distinctions
  (§3), le texte fondateurs/presse (§2) sont déjà rédigés dans le cahier — ne pas redemander ces
  informations, seulement les intégrer fidèlement.
- Le calendrier interne 2027 des saisons (usage interne uniquement, non publié) est dans le
  cahier §6.1.
