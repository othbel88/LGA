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

## Finalisation (10/12/2026) — décisions éditoriales validées
Validés : retrait des affirmations non confirmées ; « Suite Violette » + « Junior Suite » ; Violette photo 2 ; literie standard en JSON-LD ; bouton « Réserver » général conservé sur Lotus/Lilas ; mention « exclusivement sur demande » + « Nous contacter » ; balcon privatif et vue médina de Grenat conservés sans photo ; conditions du combo Grenat + Grenadine (37 m², six personnes, deux salles de bains, balcon accessible si réservées ensemble).

## Corrections appliquées (sources centrales `rooms_data.py`, `rooms_desc.py`, régénération complète)
- **Téléphone retiré des 14 chambres** (données, fiches et descriptions en 9 langues, listes, JSON-LD, tests). Aucune mention de son absence dans les textes. Les numéros du Grand Alcazar (Contact, Réservation, Conciergerie) sont conservés.
- Violette et Grenadine : coffre-fort oui ; bureau, mini-réfrigérateur, minibar non.
- Toutes les chambres : non-fumeurs et serviettes de toilette (incohérence Lotus/Lilas corrigée).
- Un seul libellé « Climatisation et chauffage individuels » (9 langues), sans suggestion de chauffage central.
- Peignoirs : Suite royale Moulay Driss uniquement, « mis gracieusement à disposition pendant le séjour » (9 langues), aucune formulation de cadeau.
- Photos : Lalla Meriem n°5 remplacée par la version verticale correctement orientée ; Rubis n°5 et n°6 (pétales) retirées, l'ancienne n°7 devient n°5 (Rubis : 5 photos) ; Saphir n°4 conservée. Originaux retirés dans `build/rooms/_retired/` (non publiés).
- Textes alternatifs : décrits photo par photo en 9 langues, centralisés dans `build/photo_alts.py` (plus aucun « Nom – n »).
- Relecture linguistique des 126 descriptions (9 langues) : harmonisation des qualificatifs, du coréen (phrases complètes), des répétitions. Relecture assistée par IA, **pas une validation par locuteurs natifs**.

## Performance mobile (Lighthouse, serveur local, 3 passages, médiane)
Cause : la 1re image de galerie (portrait 1350 × 1800 affiché en 371 × 247) était l'élément LCP. Correctif : recadrage 3:2 centré à rendu identique, image de bandeau recadrée sur mobile + préchargements adaptés. Aucune compression supplémentaire, aucune fonctionnalité retirée.
| Page | Score V9 avant | Score après | LCP après |
| --- | --- | --- | --- |
| Accueil | 98 | 99 | 0,9 s |
| Suites | 94 | 94 | 3,1 s |
| Moulay Driss | 82 | 93 | 3,2 s |
| Contact | 98 | 99 | 2,2 s |
| Grenat | 82 | 91 | 3,5 s |
| Lotus | 94 | 96 | 2,8 s |
| Accueil EN | 99 | 99 | 0,9 s |
| Grenat AR | 75 | 82 | 4,5 s |
| Rubis / Lalla Meriem | — | 95 / 94 | 2,9 / 3,0 s |
Objectif LCP ≤ 2,5 s non atteint sur les pages de suites (simulation de réseau lent) ; il reste le visuel de combo Grenat et les polices préchargées, laissés en l'état pour ne pas dégrader le visuel validé. Mesures locales, non comparables à PageSpeed en ligne.

## Tarif Flexible : acompte supprimé (16/12/2026, décision du propriétaire, prévaut sur toute instruction antérieure)
- Tarif Flexible : aucun acompte ; carte bancaire valide exigée uniquement à titre de garantie ; séjour réglé à l'arrivée ; annulation gratuite jusqu'à J-7 à 00h00 (heure de Fès) ; conditions de no-show et de départ anticipé inchangées. La garantie n'est présentée ni comme un débit automatique, ni comme un paiement anticipé, ni comme une préautorisation.
- Corrigé dans la source centrale `build/cgv_data.py` (9 langues) : CGV article 7, synthèse tarifaire (page Offres/CGV), clause d'annulation (suppression de la phrase sur les « avances » remboursées/déduites). Aucune autre occurrence dans les fiches, FAQ, formulaires, JSON-LD ou référentiel commercial.
- Non modifiés (acomptes indépendants) : prestations restaurant/services (visiteurs externes), circuit (50 % à la confirmation).
- Tarif Non remboursable inchangé (paiement intégral à la réservation, encaissement manuel par l'établissement).
- Reste à faire hors site, sur validation : aligner la politique Flexible dans HotelRunner (non touché).

## Validation exhaustive des équipements (16/12/2026, propriétaire — prévaut sur toute donnée antérieure)
Même lot que la suppression de l'acompte Flexible. Sources : `rooms_data.py` (`_amen`, `AMEN`, champ `ceiling`), `rooms_desc.py` (`CEILING`, `SPEC`, `BDAY`).
- **14 chambres** : bouilloire électrique, télévision satellite avec télécommande (un seul intitulé), articles de toilette gratuits, linge de lit, détecteur de fumée, fenêtres ouvrables, ventilation individuelle, en plus des équipements déjà validés.
- **Inexistants partout** : téléphone, canapé-lit, réveil, radio, minibar, espace séparé de stockage des bagages. Les lits individuels supplémentaires des suites sont de vrais lits, aménagés en banquettes de salon en journée (précisé dans les 10 descriptions concernées).
- **Fenêtre de salle de bains** : toutes sauf Lilas. **Espace petit-déjeuner et porte-bagages** : les 11 suites, Violette comprise ; pas Grenadine, Lotus, Lilas.
- **Moustiquaires aux fenêtres** (pas autour des lits) : Saphir, Dahlia, Grenat, Grenadine uniquement.
- **Hauteurs exactes** (le mot « environ » est retiré) : 6 m Ambre, Émeraude, Rubis, Turquoise, Moulay Driss, Lalla Meriem, Diamant ; 4 m Saphir, Dahlia, Grenat, Grenadine ; 2,50 m Violette, Lilas, Lotus.
- **Vue sur le patio** : ajoutée à Violette ; aucune pour Saphir, Dahlia, Grenat, Grenadine. En chinois, « 庭院 » (notre mot pour patio) désignait aussi le riad dans les textes du 3e étage : remplacé par « 里亚德 ». En coréen, « 리야드 » (Riyad, la ville) corrigé en « 리아드 » dans les mêmes phrases.
- **Moulay Driss** : « la plus spacieuse des suites » confirmé par le propriétaire (légèrement plus grande que Turquoise, les deux affichées à 40 m²) ; 40 m² confirmés dans les neuf langues (le site ne contenait plus 45 m² ; seule l'ancienne description anglaise de HotelRunner est à corriger).
- `tests/test_site.py` contrôle chacune de ces règles sur les 126 fiches générées, JSON-LD compris.

## Harmonisation des services généraux (16/12/2026, référentiel §4)
- Équipements des 14 chambres : intégrés par le lot précédent (84b9ebd), non refaits.
- Contact : « peut accueillir les personnes à mobilité réduite » remplacé (9 langues) par « accès sans marches depuis la rue ; espaces communs accessibles en fauteuil roulant » (aucune présentation comme intégralement PMR).
- Chinois : le hammam n'est plus « turc » (土耳其浴) mais « 摩洛哥蒸汽浴 » (Accueil, Bien-être, Privilèges, formulaire).
- Contrôle de contradictions (réception 24h/24, bar/alcool, transats, solarium, cheminée, ascenseur, voiturier, vélos, jet-ski, baby-sitting, extinction automatique, sécurité 24h/24) : aucune autre occurrence dans les pages hors fiches de chambres.
- §5 : nouveau bloc « Services et informations pratiques » sur la page Contact (7 rubriques, 9 langues, source `build/services_data.py`), sans nouvelle page ni changement de navigation ni tarif. JSON-LD Hotel : amenityFeature complété (Wi-Fi gratuit, conciergerie, bagagerie gratuite, patio, bibliothèque) et `petsAllowed: false` ; aucune réception 24h/24, piscine, parking privé ou accessibilité intégrale déclarés.
- §6 : cohérence vérifiée (Flexible sans acompte, Non remboursable non modifiable et paiement intégral, acomptes des prestations conservés). Taxe touristique 45 MAD : non modifiée, entrée en vigueur à confirmer avant publication.
- Référentiel versionné : `tools/REFERENTIEL_EQUIPEMENTS_SERVICES.md` ; `AMENITIES_REPRISE.md` clôturé.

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
Contrôles refaits après finalisation : test_site 18/18 (261 pages), test_forms 93/93, test_a11y 74/74, test_redirects 575/575, test_visual échantillon 440 affichages / 99 pages : 0 problème.
Non exécutés : Safari réel sur iPhone, OVHcloud, réservation HotelRunner.
