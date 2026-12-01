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
| §1 | Bibliothèque photographique (chambres V2 + parties communes V2) | **En cours** — chambres/suites faites (80 photos), parties communes à faire |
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

## Points à ne pas redemander à Othmane (déjà fournis dans le cahier ou les archives)
- Toutes les données légales (§4), le texte CGV intégral (§5), les tableaux d'avis/distinctions
  (§3), le texte fondateurs/presse (§2) sont déjà rédigés dans le cahier — ne pas redemander ces
  informations, seulement les intégrer fidèlement.
- Le calendrier interne 2027 des saisons (usage interne uniquement, non publié) est dans le
  cahier §6.1.
