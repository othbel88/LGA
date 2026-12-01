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
| P1-11 | Corriger | Corrigé et vérifié | contact.php, native.py | Sujet à identifiant stable repris dans l’objet, le corps et le routage ; adresses futures non activées | tests/test_forms.py (93/93, Apache local, e-mails interceptés) | Les 10 sujets arrivent avec le bon identifiant ; aucun envoi réel | b6de97c3 | Réception réelle à tester chez OVH ; adresses professionnelles à créer |
| P1-12 | Corriger | Corrigé et vérifié | native.py, main.js | Libellés associés, champs obligatoires, erreurs écrites et annoncées, focus | tests/test_a11y.py (62/62) | Réussi | f1d68018 | Envoi réel à tester chez OVH |
| P1-13 | Corriger | Corrigé et vérifié | build/cookie_consent.js.tmpl, style.css | Noms des cases, focus, tabulation, Échap, retour du focus, rien de focalisable fermé ; fermer ≠ accepter | tests/test_a11y.py (62/62) | Réussi | f1d68018 | Aucun traceur activé |
| P1-14 | Corriger | Corrigé et vérifié | main.js | Événements distincts à identifiants stables, succès seulement après réponse du serveur, sans donnée personnelle, aucun outil actif | tests/test_a11y.py (74/74, API simulée) | Réussi | b6de97c3 | Branchement des outils après décision et consentement |
| P1-15 | Corriger | Corrigé et vérifié | src/.htaccess, tools/CSP.md | CSP contrôlée : aucun domaine tiers hormis la carte après clic ; ajouts futurs documentés | tests/test_a11y.py (74/74, API simulée) ; test_visual (1 200 affichages) | Aucune violation, aucun appel à Google avant le clic | b6de97c3 | En-têtes à vérifier chez OVH |
| P1-16 | Corriger | À traiter | — | — | — | — | — | — |
| P1-17 | Corriger | À traiter | — | — | — | — | — | — |
| P1-18 | Corriger | Corrigé et vérifié | respimg.py, build.py, main.js | Cause traitée : photos originales en pleine taille et double chargement du bandeau ; variantes adaptées, priorités revues | Lighthouse avant/après (tools/V8_PERFORMANCE.md) | Moulay Driss mobile : LCP 30,8 s → 4,9 s ; La Maison ordinateur 16 → 2,4 Mo. Objectif 2,5 s non atteint sur mobile pour 5 pages | 9afc4895 | À mesurer de nouveau chez OVH |
| P1-19 | Hors site : à faire dans HotelRunner | À traiter | — | — | — | — | — | — |
| P1-20 | Hors site : paramétrage HotelRunner à vérifier | À traiter | — | — | — | — | — | — |
| P1-21 | Corriger | Corrigé et vérifié | privacy_data.py, cookies_data.py | Turnstile et inscription Brevo présentés comme prévus, non actifs, dans les neuf langues ; protections serveur décrites | tests/test_site.py (18/18) ; relecture des textes | Réussi | b6de97c3 | Relecture par des locuteurs natifs non réalisée ; mise à jour à l’activation |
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
| P2-11 | Corriger | Corrigé et vérifié | build.py, reviews_data.py, style.css | Certificats entiers et agrandissables, légendes détachées, titre et boutons non répétés, section sans témoignage retirée | tests/test_a11y.py (62/62) ; captures d’écran | Réussi | f1d68018 | Témoignages : à fournir par la direction si souhaité |
| P2-12 | Corriger | À traiter | — | — | — | — | — | — |
| P2-13 | Corriger | Corrigé et vérifié | build.py | Photo 3 identique à la photo 1 retirée de l’affichage (Grenadine, Diamant, Émeraude, Moulay Driss), fichiers conservés | tests/test_site.py (18/18) ; comparaison visuelle | Réussi | 9afc4895 | — |
| P2-14 | Corriger | Corrigé et vérifié | build.py | Dimensions calculées sur les fichiers réels, srcset et sizes cohérents | tests/test_site.py (18/18) | 8 919 images : aucune dimension absente ou fausse, aucun lien cassé | 9afc4895 | — |
| P2-15 | Corriger | Préparé pour OVH | src/.htaccess | Cache : pages revalidées, versions et dérivés un an, autres images 30 jours, compression du texte | tests/test_redirects.py (520/520, Apache local) | Réussi en local | 9afc4895 | En-têtes et HTTP/2 à vérifier chez OVH |
| P2-16 | Corriger | Corrigé et vérifié | contact.php, main.js, booking.js | Nom vide refusé, envois répétés neutralisés, bouton bloqué pendant l’envoi, saisie conservée en cas d’échec, dates et personnes selon le sujet | tests/test_forms.py (93/93, Apache local, e-mails interceptés) ; tests/test_a11y.py (74/74, API simulée) | Réussi | b6de97c3 | — |
| P2-17 | Corriger | Préparé pour OVH | subscribe.php, V8_SECURITE_FORMULAIRES.md | Double confirmation Brevo préparée ; sans configuration, rien n’est enregistré ni confirmé ; aucune liste dans le dossier public | tests/test_forms.py (93/93, Apache local, e-mails interceptés) | Réponse « non configuré », aucun fichier créé | b6de97c3 | Compte, liste, modèle et clé Brevo (hors dépôt) |
| P2-18 | Corriger | Corrigé et vérifié | src/js/booking.js | Focus géré, date et horaire manquants expliqués en toutes lettres | tests/test_a11y.py (62/62) | Réussi | f1d68018 | — |
| P2-19 | Corriger | Corrigé et vérifié | style.css, build.py | Contrastes ciblés (or foncé légèrement assombri, voile sous le menu), noms des liens photo, tableaux au clavier, sélecteur de langue, titres | axe-core : 20 pages, mobile et ordinateur | Aucune anomalie détectée (contrôle automatique) | f1d68018 | — |
| P2-20 | Corriger | Corrigé et vérifié | src/js/gallery.js, main.js | Visionneuse au clavier, retour du focus, bouton pause, mouvement réduit | tests/test_a11y.py (62/62) | Réussi | f1d68018 | — |
| P2-21 | Créer la page 404 | Corrigé et vérifié | native.py, redirects.py | Page 404 dans les 9 langues avec statut 404 réel | tests/test_redirects.py (Apache local) ; tests/test_visual.py (270 pages, 320 à 1440 px) | Réussi | e7dbb4de | .htaccess à servir par l’hébergement |
| P2-22 | Dépôt privé différé après préproduction | Préparé pour OVH | tools/V8_SECURITE_FORMULAIRES.md | Séparation site / sources vérifiée, aucun secret ni liste dans le dépôt ; passage en privé préparé | Contrôle des fichiers suivis par Git | Aucun fichier sensible détecté par nom | b6de97c3 | Dépôt à passer en privé après la préproduction OVH, sur décision |
| P2-23 | Centralisation ciblée | Corrigé et vérifié | commercial.py, native.py, ui_data.py, seo_data.py, tools/SOURCES_UNIQUES.md | Sources uniques et gabarits natifs | tests/test_site.py (17/17 production et prévisualisation) | 17/17 | 3587c21c | notre-histoire reste alimentée par les pages sources de src/ |
| P2-24 | Ambre : 35 m² | Corrigé et vérifié | rooms_data.py | Ambre 35 m² (fiche, cartes, données structurées, 9 langues) | tests/test_site.py | Réussi | e7dbb4de | — |
| P3-01 | Exclure du build | Corrigé et vérifié | build/media_hors_public.txt | 38 fichiers inutilisés (icônes Wix, menu 2022, Covid, anciennes récompenses, photos non retenues) non publiés, conservés dans les sources | tests/test_site.py (18/18) ; contrôle visuel | Réussi (production et prévisualisation) | 9afc4895 | — |
| P3-02 | Nettoyage prudent | À traiter | — | — | — | — | — | — |
| P3-03 | Corriger les défauts réels | Corrigé et vérifié | build.py, style.css, src/notre-histoire | Galerie et restaurant rééquilibrés, arche réduite, cartes « Découvrez aussi » alignées, répétition retirée sur La Maison, bandeau tannerie remplacé sur Offres et pages légales | tests/test_visual.py (1 200 affichages) ; captures d’écran | Réussi | f1d68018 | Chefchaouen sans image (pas de photo authentique) ; noms d’offres et portrait inchangés |
| P3-04 | Conserver le sélecteur, améliorer la lisibilité | Corrigé et vérifié | build.py, ui_data.py | Organisation conservée ; libellé accessible reprenant le code affiché et le nom de la langue | axe-core : 20 pages, mobile et ordinateur | Réussi | f1d68018 | Option visuelle possible : drapeaux masqués au profit des noms |
| P3-05 | Localiser | Corrigé et vérifié | build/legal_data.py, build.py (place_names), cgv_data.py | Dates, notes d’avis et noms de villes au format de chaque langue | tests/test_site.py (17/17 production et prévisualisation) | Réussi | 3587c21c | — |
| P3-06 | Reproductibilité et décompte | À traiter | — | — | — | — | — | — |
| P3-07 | Vérifier dans HotelRunner | À traiter | — | — | — | — | — | — |
| P3-08 | Agrandir les zones tactiles | Corrigé et vérifié | style.css | Liens légaux, bouton de fermeture et interrupteurs agrandis | tests/test_a11y.py (62/62) ; axe-core : 20 pages, mobile et ordinateur | Réussi | f1d68018 | — |
| P3-09 | Coordonnées uniques | À traiter | — | — | — | — | — | — |
| P3-10 | Lien presse seulement si authentique | À traiter | — | — | — | — | — | — |

## Journal des lots

- 01/12/2026 — Lot 1 : sauvegarde du contexte (documents de référence).
- 01/12/2026 — Lots P0 et architecture (commit e7dbb4de) : test_site 15/16 (reste : traductions), test_redirects 518/518, test_visual 0 problème.
- 01/12/2026 — Lot multilingue (commit 3587c21c) : test_site 17/17 (production et prévisualisation), test_redirects 518/518, test_visual 1 200 affichages sans problème. Traductions non relues par des locuteurs natifs.
- 01/12/2026 — Lot affichage et accessibilité : test_a11y 62/62, axe-core sans anomalie, test_visual 1 200 affichages sans problème.
- 01/12/2026 — Lot photos et performance : mesures dans tools/V8_PERFORMANCE.md ; test_site 18/18 (prod et prévisualisation), redirections 520/520, affichages 1 200 sans problème, accessibilité 62/62 ; construction identique après suppression du cache.
- 01/12/2026 — Lot formulaires, mesure et sécurité : test_forms 93/93, accessibilité et envois 74/74, test_site 18/18 (prod et prévisualisation), redirections 520/520, 1 200 affichages sans problème, axe sans violation. Aucun envoi réel.
