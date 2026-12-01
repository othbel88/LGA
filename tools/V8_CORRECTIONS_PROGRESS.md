# V8 — Suivi des corrections (60 anomalies)

Statuts autorisés : À traiter · En cours · Corrigé et vérifié · Préparé pour OVH · À traiter dans HotelRunner ·
Reporté · Non retenu · À confirmer par la direction. Un point différé n’est jamais compté comme corrigé.
Spécification : `V8_CORRECTIONS_SPECIFICATIONS.md`.

| Identifiant | Décision | Statut | Fichier | Correction | Test | Résultat | Commit | Dépendance externe |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0-01 | Corriger | Corrigé et vérifié | build/fonts/, style.css | Polices OFL servies par le site, préchargement ; plus de Google Fonts | tests/test_visual.py (270 pages, 320 à 1440 px) | Polices chargées, aucune violation CSP | e7dbb4de | — |
| P0-02 | Corriger | Corrigé et vérifié | style.css, build.py (finalize) | En-tête à texte foncé sur les bandeaux clairs | tests/test_visual.py (270 pages, 320 à 1440 px) | 0 problème | e7dbb4de | — |
| P0-03 | Corriger | Corrigé et vérifié | style.css | Césure chinoise/coréenne, colonnes flexibles, sans masquer le débordement | tests/test_visual.py (270 pages, 320 à 1440 px) | 0 débordement | e7dbb4de | — |
| P0-04 | Corriger | Corrigé et vérifié | build/commercial.py, restaurant_data.py | Table d’hôtes 495 MAD, source unique | tests/test_site.py | Prix attendu présent partout | e7dbb4de | — |
| P0-05 | Corriger | Préparé pour OVH | build/redirects.py, src/.htaccess, tools/REDIRECTIONS.md | 174 adresses de l’audit : 162 en 200 après un saut au plus, 12 en 410 | tests/test_redirects.py (Apache local) | 518/518 | e7dbb4de | Compléter avec Search Console avant la bascule |
| P1-01 | Corriger | Corrigé et vérifié | build.py, native.py, redirects.py | Page /book-online retirée ; cartes d’accueil natives ; redirections 9 langues | tests/test_site.py ; tests/test_redirects.py (Apache local) | Réussi | e7dbb4de | — |
| P1-02 | Corriger | Corrigé et vérifié | build.py (home_room_card) | Carrousel construit depuis les données des 14 chambres, couvertures validées | tests/test_site.py (liens) | Réussi | e7dbb4de | — |
| P1-03 | Corriger | Corrigé et vérifié | build/ui_data.py, native.py, gabarit du pied de page | Libellés formulaires et newsletter revus dans les 9 langues ; chinois simplifié | tests/test_site.py (17/17 production et prévisualisation) ; relevé des libellés générés | Aucun caractère traditionnel repéré, aucun libellé français résiduel | 3587c21c | Relecture par des locuteurs natifs non effectuée |
| P1-04 | Corriger | Corrigé et vérifié | build/offers_data.py | Boutons des offres formulés autour du séjour (plus d’idée de fuite) | tests/test_site.py (17/17 production et prévisualisation) | Réussi | 3587c21c | Relecture par des locuteurs natifs non effectuée |
| P1-05 | Corriger | Corrigé et vérifié | build/native.py, données, src/ | Catégories et prestations traduites ; mêmes cartes dans les 9 langues | tests/test_site.py (17/17 production et prévisualisation) ; comptage des cartes par langue | Identique | 3587c21c | Relecture par des locuteurs natifs non effectuée |
| P1-06 | Corriger | Corrigé et vérifié | build/seo_data.py, build.py | Titres, descriptions et Open Graph localisés, sans HTML | tests/test_site.py (17/17 production et prévisualisation) ; contrôle des métadonnées | Aucune description française, aucune balise | 3587c21c | Relecture par des locuteurs natifs non effectuée |
| P1-07 | Corriger | Corrigé et vérifié | native.py, ui_data.py | Présentation générale conforme aux capacités et équipements réels | Relecture du texte généré et des données | Conforme | e7dbb4de | — |
| P1-08 | Corriger | À traiter | — | — | — | — | — | — |
| P1-09 | Corriger | Corrigé et vérifié | style.css | Expériences, privilèges, titres, chronologie arabe, pied de page | tests/test_visual.py (270 pages, 320 à 1440 px) | 0 problème sur 1 200 affichages | e7dbb4de | — |
| P1-10 | Corriger | Corrigé et vérifié | style.css | Grille du pied de page réorganisée ; champ e-mail d’au moins 220 px | tests/test_visual.py (270 pages, 320 à 1440 px) | 0 problème | e7dbb4de | — |
| P1-11 | Corriger | À traiter | — | — | — | — | — | — |
| P1-12 | Corriger | À traiter | — | — | — | — | — | — |
| P1-13 | Corriger | À traiter | — | — | — | — | — | — |
| P1-14 | Corriger | À traiter | — | — | — | — | — | — |
| P1-15 | Corriger | À traiter | — | — | — | — | — | — |
| P1-16 | Corriger | À traiter | — | — | — | — | — | — |
| P1-17 | Corriger | À traiter | — | — | — | — | — | — |
| P1-18 | Corriger | À traiter | — | — | — | — | — | — |
| P1-19 | Hors site : à faire dans HotelRunner | À traiter | — | — | — | — | — | — |
| P1-20 | Hors site : paramétrage HotelRunner à vérifier | À traiter | — | — | — | — | — | — |
| P1-21 | Corriger | À traiter | — | — | — | — | — | — |
| P2-01 | À faire dans HotelRunner | À traiter | — | — | — | — | — | — |
| P2-02 | Étudier les paramètres officiels | À traiter | — | — | — | — | — | — |
| P2-03 | Table de correspondance (noms du site conservés) | À traiter | — | — | — | — | — | — |
| P2-04 | Calendrier non publié ; confirmation par l’équipe | À traiter | — | — | — | — | — | — |
| P2-05 | Corriger | Corrigé et vérifié | tools/GLOSSAIRE.md, données | Glossaire ; marque et transcriptions de Fès unifiées ; « La Table » et registres revus | tests/test_site.py (17/17 production et prévisualisation) ; tests/test_visual.py (1 200 affichages) | Réussi | 3587c21c | Relecture par des locuteurs natifs non effectuée |
| P2-06 | Corriger | À traiter | — | — | — | — | — | — |
| P2-07 | Corriger | À traiter | — | — | — | — | — | — |
| P2-08 | Corriger | Corrigé et vérifié | src/robots.txt | Ligne Sitemap en production ; prévisualisation bloquée | tests/test_site.py | Réussi | e7dbb4de | — |
| P2-09 | Corriger | Corrigé et vérifié | build.py, redirects.py | Page Services retirée, redirigée vers Expériences | tests/test_site.py ; tests/test_redirects.py (Apache local) | Réussi | e7dbb4de | — |
| P2-10 | Corriger | Corrigé et vérifié | carnet_data.py, cgv_data.py | Merzouga conservé en éditorial ; aucune proposition commerciale en production | tests/test_site.py | Réussi | e7dbb4de | — |
| P2-11 | Corriger | À traiter | — | — | — | — | — | — |
| P2-12 | Corriger | À traiter | — | — | — | — | — | — |
| P2-13 | Corriger | À traiter | — | — | — | — | — | — |
| P2-14 | Corriger | À traiter | — | — | — | — | — | — |
| P2-15 | Corriger | À traiter | — | — | — | — | — | — |
| P2-16 | Corriger | À traiter | — | — | — | — | — | — |
| P2-17 | Corriger | À traiter | — | — | — | — | — | — |
| P2-18 | Corriger | À traiter | — | — | — | — | — | — |
| P2-19 | Corriger | À traiter | — | — | — | — | — | — |
| P2-20 | Corriger | À traiter | — | — | — | — | — | — |
| P2-21 | Créer la page 404 | Corrigé et vérifié | native.py, redirects.py | Page 404 dans les 9 langues avec statut 404 réel | tests/test_redirects.py (Apache local) ; tests/test_visual.py (270 pages, 320 à 1440 px) | Réussi | e7dbb4de | .htaccess à servir par l’hébergement |
| P2-22 | Dépôt privé différé après préproduction | À traiter | — | — | — | — | — | — |
| P2-23 | Centralisation ciblée | Corrigé et vérifié | commercial.py, native.py, ui_data.py, seo_data.py, tools/SOURCES_UNIQUES.md | Sources uniques et gabarits natifs | tests/test_site.py (17/17 production et prévisualisation) | 17/17 | 3587c21c | notre-histoire reste alimentée par les pages sources de src/ |
| P2-24 | Ambre : 35 m² | Corrigé et vérifié | rooms_data.py | Ambre 35 m² (fiche, cartes, données structurées, 9 langues) | tests/test_site.py | Réussi | e7dbb4de | — |
| P3-01 | Exclure du build | À traiter | — | — | — | — | — | — |
| P3-02 | Nettoyage prudent | À traiter | — | — | — | — | — | — |
| P3-03 | Corriger les défauts réels | À traiter | — | — | — | — | — | — |
| P3-04 | Conserver le sélecteur, améliorer la lisibilité | À traiter | — | — | — | — | — | — |
| P3-05 | Localiser | Corrigé et vérifié | build/legal_data.py, build.py (place_names), cgv_data.py | Dates, notes d’avis et noms de villes au format de chaque langue | tests/test_site.py (17/17 production et prévisualisation) | Réussi | 3587c21c | — |
| P3-06 | Reproductibilité et décompte | À traiter | — | — | — | — | — | — |
| P3-07 | Vérifier dans HotelRunner | À traiter | — | — | — | — | — | — |
| P3-08 | Agrandir les zones tactiles | À traiter | — | — | — | — | — | — |
| P3-09 | Coordonnées uniques | À traiter | — | — | — | — | — | — |
| P3-10 | Lien presse seulement si authentique | À traiter | — | — | — | — | — | — |

## Journal des lots

- 01/12/2026 — Lot 1 : sauvegarde du contexte (documents de référence).
- 01/12/2026 — Lots P0 et architecture (commit e7dbb4de) : test_site 15/16 (reste : traductions), test_redirects 518/518, test_visual 0 problème.
- 01/12/2026 — Lot multilingue (commit 3587c21c) : test_site 17/17 (production et prévisualisation), test_redirects 518/518, test_visual 1 200 affichages sans problème. Traductions non relues par des locuteurs natifs.
