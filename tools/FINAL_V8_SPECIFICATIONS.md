# LE GRAND ALCAZAR — V8
# LOT FINAL DE DÉVELOPPEMENT ET DE FINALISATION

## 0. CONTEXTE, OBJECTIF ET MÉTHODE DE TRAVAIL

Nous reprenons le développement du nouveau site internet du Grand Alcazar après la clôture du lot commercial de la V8.

Le présent cahier des charges remplace toute version antérieure de ce dernier lot.

### 0.1. Références techniques

- Dépôt GitHub : `othbel88/LGA`
- Branche de développement : `redesign-grand-alcazar-v2`
- Dernier commit de développement annoncé : `2da7639`
- Branche de prévisualisation : `preview-recette-v8`
- Dernier commit de prévisualisation annoncé : `c635a5e`
- Branche `main` : ne pas modifier.
- Prévisualisation actuelle : https://raw.githack.com/othbel88/LGA/preview-recette-v8/index.html

Le précédent lot commercial est validé.

Nous ne souhaitons pas créer une V9, revoir le design général ou recommencer les travaux déjà réalisés.

L'objectif est de finaliser la V8 sur les plans photographique, éditorial et fonctionnel, avant de passer à la configuration réelle de l'hébergement OVHcloud.

### 0.2. Sauvegarde obligatoire

Avant toute intervention :

1. Vérifier l'état des branches et du working tree.
2. Relire les fichiers de suivi et les spécifications précédentes.
3. Sauvegarder intégralement le présent cahier des charges dans `tools/FINAL_V8_SPECIFICATIONS.md`.
4. Créer `tools/FINAL_V8_PROGRESS.md`.
5. Préserver les anciens cahiers des charges et les sauvegardes.
6. Utiliser le script de synchronisation corrigé `tools/sync_generic.py`.
7. Sauvegarder les sources et effectuer des commits à chaque étape importante.
8. En cas de compression du contexte, relire les spécifications et le fichier de progression.

Les sources, fichiers de suivi, spécifications et sauvegardes ne doivent pas être intégrés aux fichiers du site public ni à la branche de prévisualisation.

Ne jamais déposer de secrets techniques, de données personnelles de clients ou de documents confidentiels dans un dépôt public.

### 0.3. Contraintes absolues

- Ne pas modifier `main`.
- Ne pas intervenir sur Wix.
- Ne pas modifier les DNS.
- Ne pas effectuer de déploiement OVH.
- Ne pas intervenir dans les comptes externes.
- Ne pas lancer de mise en production.
- Ne pas modifier le logo.
- Ne pas modifier la charte graphique.
- Ne pas modifier la typographie du menu mobile.
- Ne pas introduire de nouvelle couleur dominante.
- Ne pas modifier les contenus commerciaux précédemment validés, sauf demande explicite dans ce cahier.
- Ne pas inventer de prestations, tarifs, équipements, avis ou références administratives.
- Ne pas effectuer de nouvel audit général Lighthouse.
- Ne pas lancer d'audit juridique, fiscal, administratif ou de droits de diffusion.
- Ne pas remettre en question les conditions commerciales fournies par la direction.
- Ne pas chercher à contourner les restrictions GitHub ayant empêché la publication du tag `v8-commercial-validated`.

Les démarches administratives indépendantes du développement du site sont hors périmètre de ce lot.

Si une incertitude non bloquante apparaît, la documenter brièvement et poursuivre les travaux.

### 0.4. Identité visuelle

Préserver strictement :

- Bleu signature : `#2E45AE`
- Bleu nuit : `#131B3B`
- Ivoire : `#FAF6EC`
- Sable : `#F1E7D4`
- Or antique : `#B49A69`
- Typographies : Cormorant Garamond et DM Sans.
- Logo actuel.
- Design system V8.

Signature française :

« L'âme de Fès. L'art de recevoir. »

Signature anglaise :

“The soul of Fez. The art of hospitality.”

### 0.5. Langues

Les neuf langues existantes sont :

FR, EN, ES, IT, DE, AR, ZH, KO et RU.

Tous les nouveaux contenus doivent être intégrés dans les neuf langues.

Préserver le SEO multilingue, les dix balises hreflang incluant x-default, les données structurées pertinentes et le fonctionnement RTL de la version arabe.

---

# 1. PHOTOTHÈQUE — INTÉGRATION DÉFINITIVE

## 1.1. Archives fournies

Trois archives sont jointes au présent cahier des charges :

- `LGA_selection_chambres_web_V2.zip`
- `LGA_selection_parties_communes_web_V2.zip`
- `LGA_Distinctions_2026_et_Presse.zip`

Les deux premières archives constituent une présélection de 143 photographies :

- 81 photographies des chambres et suites.
- 62 photographies des parties communes, prestations, expériences et fondateurs.

Lire les manifestes `selection.json` et les fichiers d'instructions présents dans les archives.

Utiliser les sélections V2 et non les premières versions.

Le nombre d'images fournies ne correspond pas au nombre obligatoire d'images à intégrer.

## 1.2. Principe fondamental

Les nouvelles archives constituent un enrichissement de la photothèque existante, et non son remplacement automatique.

La direction n'a pas retrouvé tous les fichiers originaux des photographies actuellement utilisées sur le site.

Certaines photographies existantes peuvent donc être meilleures ou présenter des angles absents des nouvelles archives.

Il est impératif de comparer individuellement les anciennes et les nouvelles images.

Si une photographie existante est meilleure, la conserver.

Si elle présente un angle complémentaire intéressant, la conserver.

Si une nouvelle photographie améliore sensiblement une vue existante, privilégier la nouvelle.

Sauvegarder la photothèque actuelle avant toute modification.

Ne pas supprimer irréversiblement les anciennes photographies.

## 1.3. Critères de sélection

Comparer visuellement :

- Netteté et qualité réelle.
- Résolution.
- Luminosité.
- Composition et cadrage.
- Équilibre colorimétrique.
- Authenticité.
- Mise en valeur de l'architecture.
- Attractivité commerciale.
- Complémentarité des angles.
- Adaptation aux écrans desktop et mobile.

Ne pas sélectionner une photographie uniquement parce que sa résolution est supérieure.

Éviter les doublons et les séries de photographies présentant presque exactement le même cadrage.

Ne pas agrandir artificiellement les espaces.

Ne pas modifier les visages, le mobilier ou les éléments architecturaux.

Ne pas appliquer de retouche générative aux photographies authentiques.

## 1.4. Couvertures candidates des chambres

Les fichiers originaux suivants ont été présélectionnés :

| Chambre | Couverture candidate |
|---|---|
| Ambre | IMG_5910.jpeg |
| Émeraude | IMG_6523.JPG |
| Violette | IMG_3631.jpeg |
| Lilas | IMG_6074.heic |
| Rubis | DSC03371.jpg |
| Turquoise | IMG_5959.jpeg |
| Saphir | IMG_1545.jpeg |
| Dahlia | IMG_2784.jpeg |
| Grenat | IMG_2846.jpeg |
| Grenadine | IMG_2773.jpeg |
| Moulay Driss | IMG_7150.jpeg |
| Lalla Meriem | IMG_6398.jpeg |
| Lotus | IMG_6516.HEIC |
| Diamant | IMG_6365.jpeg |

Retrouver les versions WebP correspondantes dans les manifestes.

Ces recommandations ne constituent pas une obligation de remplacement.

Comparer chaque couverture avec celle actuellement utilisée.

Vérifier particulièrement les couvertures verticales d'Ambre, Lilas, Saphir, Grenadine et Lotus dans les cadres horizontaux existants.

Ne pas couper maladroitement les lits, les plafonds ou les éléments architecturaux essentiels.

Accorder une attention particulière aux photographies professionnelles issues des fichiers TIFF, notamment celles de Moulay Driss et Lalla Meriem.

Les galeries définitives doivent comprendre, lorsque disponibles :

- Des vues générales.
- Des angles complémentaires.
- Des détails architecturaux.
- Des vues des salles de bains.
- Des éléments distinctifs propres à chaque chambre.

## 1.5. Corrections définitives d'attribution

### Ambre

Les deux photographies suivantes appartiennent exclusivement à Ambre :

- `LeGrandAlcazar-9.jpg`
- `IMG_5271.JPG`

Ne jamais utiliser `IMG_5271.JPG` pour Rubis.

Ces deux images présentent une scène similaire. Choisir la meilleure si elles sont redondantes.

### Grenat et Grenadine

`IMG_2839.jpeg` représente la combinaison Grenat + Grenadine.

Utiliser cette image exclusivement pour illustrer cette combinaison, et non comme couverture individuelle de Grenat ou Grenadine.

Préserver les informations validées :

- Superficie totale : 47 m².
- Capacité : six personnes.
- Deux salles de bains.
- Balcon privatif côté Grenat.
- Configuration standard : un lit king size, un lit queen size et deux lits individuels.
- Configuration alternative : jusqu'à six lits individuels.
- Disponibilité simultanée des deux chambres nécessaire.

Ne pas créer de nouveau produit HotelRunner.

Vérifier également que Grenadine est bien indiquée à 12 m² et que Lotus dispose d'une douche.

Préserver les autres données de chambres déjà validées.

## 1.6. Page d'accueil

Photographies candidates pour le hero :

- Desktop : `IMG_6905.jpeg`
- Mobile : `IMG_7400 2.HEIC`

Comparer ces deux photographies avec la couverture actuelle.

Privilégier l'image qui valorise le mieux l'architecture et l'identité exceptionnelle du riad.

Tester les titres, les CTA, les superpositions et la lisibilité du header.

Une photographie spécifique au mobile est autorisée si elle améliore sensiblement le cadrage.

Autres photographies intéressantes :

- `LeGrandAlcazar-17.JPG` : patio historique.
- Série professionnelle `DSC_1010` : patrimoine architectural.
- Série `_DSC0906-HDR-1` : salon traditionnel.

Se référer aux manifestes pour les noms exacts des fichiers optimisés.

## 1.7. Patios et parties communes

Valoriser les deux demeures, les patios, les salons, les zelliges, les portes sculptées, les boiseries, les plafonds, les galeries et les fontaines.

Éviter les répétitions de cadrages similaires du patio bleu.

Les photographies professionnelles issues des TIFF doivent être examinées avec attention.

La galerie doit donner l'impression d'une visite progressive du Grand Alcazar.

## 1.8. Terrasses

Photographies candidates principales :

- `DSC04008-2.jpg`
- `IMG_5270.JPG`
- `DSC03464.jpg`
- `IMG_2724.jpeg`

Privilégier `DSC04008-2.jpg` pour l'atmosphère de la terrasse au crépuscule, si sa comparaison avec l'existant est favorable.

Cette photographie peut également illustrer L'Escapade à deux.

## 1.9. Restaurant Saveurs de Fès

Utiliser les photographies gastronomiques fournies.

Candidates particulièrement intéressantes :

- `IMG_0463.jpeg`
- `IMG_0473.jpeg`
- `the_spacefox_legrandalcazar_073.JPG`
- `the_spacefox_legrandalcazar_125.JPG`
- `DSC03749.jpg`
- `DSC03748.jpg`
- `DSC03513.jpg`
- `IMG_0528.jpeg`
- `the_spacefox_legrandalcazar_025.JPG`
- `the_spacefox_legrandalcazar_132.JPG`
- `DSC03365.jpg`

Ne pas transformer la page en catalogue de plats.

Privilégier les tables dressées, les compositions gastronomiques, la vaisselle traditionnelle et l'ambiance du restaurant.

Conserver les deux menus HTML validés, leurs prix, inclusions, boissons et horaires.

Ne pas attribuer un nom précis à un plat si son identification n'est pas certaine.

## 1.10. Bien-être

### Hammam

Photographies disponibles :

- `IMG_6412.jpeg`
- `IMG_6413.jpeg`

Comparer avec les images actuelles et intégrer les meilleures.

### Bassin de fraîcheur

Photographies candidates :

- Série `DSC_0994-HDR-1`
- Série `DSC_0937-HDR-1`
- Série `DSC_0970-HDR-1`

Éliminer les doublons provenant des deux archives.

Conserver la terminologie validée :

- FR : Bassin de fraîcheur.
- EN : Plunge pool.
- ES : Pequeña piscina de relax.
- IT : Piccola piscina relax.
- DE : Kleiner Erfrischungspool.
- AR : حوض صغير للاسترخاء والانتعاش
- ZH : 小型休闲泡池
- KO : 소형 휴식용 풀
- RU : Небольшой бассейн для отдыха.

Ne pas présenter ce bassin comme une grande piscine de natation.

Ne pas publier ses dimensions.

### Massage et brushing

Aucune nouvelle photographie spécifique n'a été fournie dans ce lot.

Conserver les images existantes appropriées ou utiliser une carte éditoriale sans image.

Ne pas inventer de photographie.

Ne pas présenter une image illustrative générée artificiellement comme une photographie authentique du Grand Alcazar.

## 1.11. Expériences

Utiliser les photographies fournies de Fès, de la médina, des souks, de Volubilis et des savoir-faire artisanaux.

Conserver le traitement noir et blanc original des photographies documentaires.

Ne pas les coloriser.

Ne pas inventer l'identité d'un artisan, d'un monument ou d'une technique artisanale.

Ne pas présenter une photographie générique d'artisanat comme celle d'un atelier organisé au Grand Alcazar.

Les photographies spécifiques manquantes de Chefchaouen, des ateliers de cuisine, de zellige et du circuit désert ne constituent pas un blocage.

Utiliser les photographies existantes pertinentes ou conserver une présentation éditoriale sans image.

## 1.12. Optimisation technique

Préserver le système responsive existant :

- WebP.
- Dimensions adaptées à chaque usage.
- `srcset` et `sizes` lorsque pertinent.
- Dimensions HTML explicites.
- Chargement différé des images hors écran.
- Priorité adaptée à l'image principale LCP.
- Galeries accessibles et fonctionnelles sur mobile.
- Textes alternatifs naturels dans les neuf langues.

Ne pas recomprimer inutilement les fichiers déjà optimisés.

Ne pas réintroduire les doublons précédemment supprimés.

## 1.13. Rapport photographique

Fournir un tableau récapitulatif par chambre et par rubrique indiquant :

- Ancienne couverture.
- Couverture retenue.
- Anciennes photographies conservées.
- Photographies remplacées.
- Nouvelles photographies ajoutées.
- Doublons écartés.
- Nombre final d'images.
- Justification succincte des choix importants.

Ce rapport est essentiel pour que la direction puisse vérifier les choix photographiques.

Il n'est pas demandé de réaliser un audit des droits de diffusion des photographies fournies.

---

# 2. HISTOIRE, PORTRAIT DES FONDATEURS ET PRESSE

## 2.1. Intégration

Enrichir la page Histoire existante.

Ne pas créer une nouvelle rubrique principale dans le menu si cela alourdit inutilement la navigation.

Créer une présentation éditoriale élégante et chaleureuse.

Utiliser le portrait fourni dans l'archive des parties communes.

Privilégier une disposition photographie et texte côte à côte sur desktop, puis empilée naturellement sur mobile.

Ne pas retoucher les visages.

Légende :

Omar & Othmane Belkhayat — Frères jumeaux et fondateurs du Grand Alcazar.

## 2.2. Texte français de référence

Surtitre : LES FONDATEURS

Titre : Deux frères. Des racines. Une vision.

Signature : Partir pour découvrir le monde. Revenir pour retrouver l'essentiel.

### Fès, une évidence

Nés et ayant grandi à Fès, Omar et Othmane Belkhayat partagent bien plus qu'un lien fraternel. Frères jumeaux, ils partagent les mêmes racines, une passion pour le voyage et un attachement profond à leur ville natale.

Leurs études les conduisent à l'Université Paris-Dauphine, puis à l'Université de Montréal et à HEC Montréal. De la France à l'Espagne, puis au Canada, ils passent douze années à l'étranger, construisant leur parcours professionnel dans la finance et le management, notamment au sein de grandes institutions bancaires canadiennes.

Mais derrière cette ouverture sur le monde, une conviction ne les a jamais quittés : celle de revenir un jour au Maroc.

En 2018, guidés par l'envie de retrouver leurs racines et de se rapprocher de leur famille, ils choisissent de rentrer. Quant à la destination, elle s'impose naturellement : Fès, la ville de leur enfance.

### De la passion à l'hospitalité

Amoureux de la médina de Fès, passionnés par son architecture, son artisanat et ses traditions, les deux frères souhaitent donner vie à un projet qui rassemble tout ce qui les anime.

Le goût du voyage, le plaisir de recevoir et l'envie de devenir les ambassadeurs de leur ville donnent naissance au Grand Alcazar, qui ouvre ses portes en février 2019.

Leur ambition dépasse celle de proposer un lieu de séjour. Ils souhaitent créer une véritable vitrine du savoir-faire fassi, où chaque détail raconte une histoire, où chaque élément architectural témoigne d'un héritage et où les voyageurs peuvent découvrir toute la richesse de l'art de vivre marocain.

Zellige, plâtre sculpté, bois peint à la main, ferronnerie et mobilier traditionnel : autant d'expressions d'un artisanat séculaire que Le Grand Alcazar s'attache à préserver et à transmettre.

### Préserver le passé, construire l'avenir

L'histoire architecturale du Grand Alcazar s'inscrit dans trois grandes étapes de restauration.

En 2006, une première restauration redonne vie à la demeure historique. En 2018, une nouvelle rénovation vient affiner le confort des lieux, sans altérer leur décor ni leur identité architecturale.

Dès sa première année d'activité, entre février 2019 et mars 2020, Le Grand Alcazar rencontre un accueil enthousiaste auprès de ses voyageurs.

La fermeture des frontières marocaines et la crise sanitaire mondiale viennent interrompre cet élan, sans pour autant remettre en question les ambitions des deux frères.

Convaincus du potentiel de leur projet, ils choisissent de voir plus grand. Lorsque l'opportunité d'acquérir une seconde demeure se présente, ils la saisissent.

En 2022, cette deuxième maison fait l'objet d'une restauration complète, donnant une nouvelle dimension au Grand Alcazar tout en préservant son âme.

Aujourd'hui, les deux demeures réunies offrent quatorze chambres et suites, des espaces de détente, une table dédiée à la gastronomie fassie et des expériences pensées pour faire découvrir Fès autrement.

### Une complicité au service d'une ambition commune

Complémentaires dans leurs compétences et fusionnels dans leur manière d'entreprendre, Omar et Othmane se partagent les différentes responsabilités du Grand Alcazar.

Chacun apporte son regard, son expérience et sa sensibilité. Toutes les décisions importantes sont prises ensemble, dans un esprit de confiance, d'écoute et d'exigence partagée.

Cette complicité fraternelle constitue l'un des fondements de leur aventure entrepreneuriale.

Au fil des années, leur engagement et celui de leur équipe ont permis au Grand Alcazar de devenir une adresse reconnue pour son authenticité, son confort et la qualité de son accueil.

Leur plus grande fierté réside dans la réputation construite au fil des séjours, dans la confiance de leurs voyageurs et dans les souvenirs que chacun emporte avec lui.

### Une histoire qui continue de s'écrire

Pour les deux fondateurs, rien n'est jamais définitivement acquis.

Leur ambition reste la même qu'au premier jour : continuer à grandir, à apprendre et à s'améliorer, tout en préservant ce qui fait l'identité du Grand Alcazar.

Car au-delà de la beauté des lieux et de la qualité du service, leur véritable ambition est de faire naître des émotions et de créer des souvenirs inoubliables.

### Un mot des fondateurs

« Les mots s'effacent, les gestes s'oublient, mais les émotions que l'on fait naître restent à jamais. »

Cette pensée résume notre vision de l'hospitalité.

Nous avons créé Le Grand Alcazar par amour pour notre ville, pour son patrimoine et pour le plaisir de recevoir.

À travers ces deux demeures, nous souhaitons partager avec vous un peu de notre histoire, la richesse de notre culture et toute la générosité de l'hospitalité marocaine.

Notre plus belle récompense est de savoir que, longtemps après votre départ, il restera en vous une émotion, un souvenir ou simplement l'envie de revenir.

Au plaisir de vous accueillir chez nous, à Fès.

Omar & Othmane Belkhayat

Fondateurs du Grand Alcazar

L'âme de Fès. L'art de recevoir.

## 2.3. Pensée des fondateurs — adaptations validées

Utiliser exactement les formulations suivantes :

FR :

« Les mots s'effacent, les gestes s'oublient, mais les émotions que l'on fait naître restent à jamais. »

EN :

“Words may fade, gestures may be forgotten, but the feelings we inspire live on forever.”

ES :

« Las palabras se desvanecen, los gestos se olvidan, pero las emociones que despertamos perduran para siempre. »

IT :

« Le parole svaniscono, i gesti si dimenticano, ma le emozioni che suscitiamo restano per sempre. »

DE :

„Worte verblassen, Gesten geraten in Vergessenheit, doch die Gefühle, die wir wecken, bleiben für immer.“

AR :

« تتلاشى الكلمات، وتُنسى الأفعال، لكن المشاعر التي نوقظها في القلوب تبقى إلى الأبد. »

ZH :

“言语终会淡去，举动或被遗忘，唯有我们唤起的美好情感，长留心间。”

KO :

“말은 희미해지고 행동은 잊혀져도, 우리가 마음에 피워 낸 감동은 영원히 남습니다.”

RU :

« Слова стираются из памяти, поступки забываются, но чувства, которые мы пробуждаем, остаются навсегда. »

Présenter cette pensée comme une expression de leur vision de l'hospitalité, sans leur attribuer la création originale de cette citation.

## 2.4. Frise chronologique

Enrichir la frise existante avec les étapes suivantes :

- 1943–1944 : construction des deux demeures traditionnelles.
- 2006 : première restauration de la demeure historique.
- 2018 : retour des fondateurs au Maroc et rénovation du riad.
- Février 2019 : ouverture du Grand Alcazar.
- 2020 : crise sanitaire et fermeture des frontières marocaines.
- 2022 : restauration de la seconde demeure et agrandissement.
- 2026 : quatorze chambres et suites, plus de 800 avis cumulés et trois distinctions récentes.

Ne pas attribuer personnellement la restauration de 2006 aux fondateurs.

Éviter les répétitions entre la frise et le texte principal.

## 2.5. Presse

Créer une section discrète :

« Ils parlent de nous »

Article fourni dans `LGA_Distinctions_2026_et_Presse.zip` :

- Publication : Le Temps.
- Date : 20 novembre 2020.
- Titre : « Trajectoires jumelles ».

Texte de présentation :

Un portrait consacré aux deux frères fondateurs, à leur parcours international et à leur retour à Fès pour entreprendre dans l'hospitalité.

Utiliser l'article comme source documentaire.

Afficher sa référence et son résumé éditorial.

Conserver le scan intégral à part pour le moment.

Ne pas inventer d'URL vers l'article.

Il n'est pas demandé de mener une recherche administrative sur les droits de republication.

---

# 3. AVIS CLIENTS ET DISTINCTIONS

## 3.1. Notes officielles

Les chiffres suivants ont été communiqués et validés par la direction à partir des captures d'écran des plateformes.

Date du relevé : 1er décembre 2026.

| Plateforme | Note | Nombre d'avis |
|---|---|---|
| Booking.com | 9,1/10 | 254 |
| Tripadvisor | 4,9/5 | 260 |
| Google | 4,8/5 | 229 |
| Expedia | 9,4/10 | 96 |

Total cumulé : 839 avis.

Ce total correspond à la somme des avis des quatre plateformes, sans déduplication éventuelle des voyageurs.

Formulation marketing :

« Plus de 800 avis de voyageurs »

Afficher la date d'actualisation des chiffres.

Ne pas présenter les données comme actualisées en temps réel.

Ne pas calculer une note globale artificielle mélangeant les quatre plateformes.

La note Booking.com de 9,5/10 concerne l'emplacement et non la note générale.

Ne pas afficher le classement Tripadvisor actuel, susceptible d'évoluer.

## 3.2. Distinctions retenues

Afficher exclusivement les trois distinctions 2026.

Les fichiers officiels se trouvent dans `LGA_Distinctions_2026_et_Presse.zip`.

### Booking.com

Traveller Review Awards 2026.

Note figurant sur le certificat : 9,2/10.

Fichier : `Digital-Award_TRA-2026.png`.

Ne pas confondre la note du certificat avec la note actuelle de 9,1/10.

### Tripadvisor

Travellers' Choice 2026.

Lauréat parmi les 10 % des établissements les mieux évalués au monde, conformément au certificat fourni.

Fichiers :

- `TripAdvisor travellers choice 2026 LGA.pdf`
- `TC Logos - US English for Digital.zip`

Utiliser le logo numérique officiel adapté au site.

### Restaurant Guru

Recommended on Restaurant Guru 2026.

Fichier : `RestaurantGuru_Certificate1.png`.

Ne pas transformer cette recommandation en distinction de meilleur restaurant ou en prix gastronomique non obtenu.

### Présentation graphique

- Respecter les logos et leurs proportions.
- Ne pas recréer les certificats.
- Présenter les trois distinctions de manière harmonieuse.
- Permettre leur agrandissement lorsque pertinent.
- Optimiser leur poids tout en préservant leur lisibilité.

Ne pas afficher les anciennes récompenses Travel & Hospitality Awards et International Travel Awards.

## 3.3. Texte éditorial

Surtitre : AVIS & DISTINCTIONS

Titre : Les mots de nos voyageurs

Signature : Votre confiance est notre plus belle récompense.

Chaque séjour au Grand Alcazar est une rencontre, chaque voyageur une nouvelle histoire.

Au fil des années, les témoignages de nos hôtes venus du monde entier ont donné tout leur sens à notre engagement : préserver l'âme des demeures fassies et faire vivre un art de recevoir sincère, attentionné et généreux.

Leurs mots racontent mieux que nous ce que signifie séjourner au Grand Alcazar.

### Une hospitalité reconnue

En 2026, Le Grand Alcazar est à nouveau distingué pour la qualité de son hospitalité.

Récompensé par Booking.com, recommandé par Restaurant Guru et classé parmi les 10 % des établissements les mieux évalués au monde dans le cadre des Tripadvisor Travellers' Choice Awards, Le Grand Alcazar poursuit son engagement envers un art de recevoir sincère, attentionné et généreux.

Ces distinctions sont avant tout celles de notre équipe et des voyageurs qui nous accordent leur confiance.

### Ils ont vécu l'expérience Alcazar

Découvrez les témoignages de celles et ceux qui ont partagé un instant de leur voyage avec nous, au cœur de la médina de Fès.

### À votre tour d'écrire votre histoire

L'âme de Fès. L'art de recevoir.

## 3.4. Témoignages individuels

Une présélection de neuf témoignages candidats a été effectuée :

| Auteur affiché | Plateforme | Date candidate | Thématique |
|---|---|---|---|
| Elizaveta | Expedia | Juillet 2026 | Accueil, architecture, transferts et gastronomie |
| Alan B | Tripadvisor | Mai 2026 | Service et séjour en famille |
| TravelGnomes | Tripadvisor | Avril 2026 | Patios, tranquillité et dîner |
| Heather | Expedia | Avril 2026 | Emplacement, zellige et accueil |
| Meghan | Expedia | Décembre 2025 | Beauté du riad et personnel |
| Sonya M | Tripadvisor | Novembre 2025 | Tradition, confort et petit-déjeuner |
| A R | Tripadvisor | Septembre 2025 | Générosité de l'équipe |
| ktjmitchell | Tripadvisor | Juin 2025 | Accueil, architecture et terrasse |
| Mike — Canada | Booking.com | À confirmer | Emplacement, personnel et tranquillité |

Cette liste constitue une présélection à confirmer et non des citations prêtes à publier.

Retrouver les témoignages originaux lorsque cela est possible.

Vérifier simplement leur authenticité, leur date, leur auteur affiché et leur source.

Utiliser uniquement des extraits dont la réutilisation est autorisée.

Identifier les traductions comme telles.

Ne jamais inventer de citation ou présenter une reformulation générée comme une citation authentique.

Ne pas consacrer un temps disproportionné à cette recherche.

Si les témoignages ne sont pas accessibles ou utilisables, afficher les notes globales et des liens vers les plateformes. Ne pas bloquer le reste du développement.

## 3.5. Répartition

Page d'accueil :

- Bloc compact des quatre notes.
- Jusqu'à trois témoignages utilisables.
- Lien vers la page Avis & Distinctions.

Page Avis & Distinctions :

- Quatre notes.
- Trois distinctions.
- Jusqu'à neuf témoignages utilisables.
- Liens vers les plateformes.
- CTA de réservation directe.

Restaurant :

- Témoignage gastronomique pertinent, si disponible.

Offres & Séjours :

- Témoignages de voyageurs en couple ou en famille, si disponibles.

Chambres :

- Rappel discret de la réputation générale du riad lorsque pertinent.

Ne pas attribuer un avis à une chambre particulière sans confirmation que le voyageur a effectivement séjourné dans cette chambre.

## 3.6. Gestion technique

Créer un module centralisé `reviews_data.py`, ou son équivalent dans l'architecture existante.

Centraliser les notes, nombres d'avis, dates, distinctions, sources et témoignages.

Prévoir une mise à jour manuelle simple.

Privilégier une intégration HTML native, légère et élégante.

Ne pas installer de widget externe lourd ou d'abonnement supplémentaire.

Ne pas utiliser de scraping non autorisé.

Ne pas introduire de données structurées trompeuses pour générer artificiellement des étoiles dans les résultats Google.

---

# 4. MENTIONS LÉGALES

Créer ou remplacer la page Mentions légales dans les neuf langues.

Utiliser les informations communiquées par la direction.

## 4.1. Identification de l'éditeur

LE GRAND ALCAZAR S.A.R.L.

Société à responsabilité limitée de droit marocain.

Capital social : 100 000 MAD.

Registre du commerce de Fès : 56123.

ICE : 002090055000011.

Identifiant fiscal : 25299230.

Taxe professionnelle : 13900082.

CNSS : 5957800.

Siège social et adresse de l'établissement :

15 Derb El Guebbas, Batha, Fès, 30110, Maroc.

Gérants :

Omar Belkhayat et Othmane Belkhayat.

Téléphone : +212 662 460 760.

E-mail actuel : legrandalcazar@gmail.com.

Site : https://www.legrandalcazar.com/

## 4.2. Classement touristique

Maison d'hôtes — 1ère catégorie.

Décision de classement n° 17.

Date : 20 mai 2021.

Autorité : Délégation Régionale du Tourisme à Fès.

## 4.3. Autorisation d'exploitation

Autorisation n° 19/65 474.

Date : 31 janvier 2019.

Autorité communiquée : Fès – Médina.

Conserver les informations fournies, sans inventer de dénomination administrative supplémentaire.

## 4.4. Direction de la publication

La direction de la publication du site est assurée par la gérance de LE GRAND ALCAZAR S.A.R.L., représentée par Omar Belkhayat et Othmane Belkhayat.

## 4.5. Hébergement

Informations à intégrer pour la future version officielle :

OVH HOSTING SARL.

Nom commercial : OVHcloud.

Société à responsabilité limitée.

Capital social : 55 000 MAD.

Registre du commerce : 210221.

Adresse : Espace Porte d'Anfa, 3 rue Bab El Mansour, Casablanca, Maroc.

Site : https://www.ovhcloud.com/fr-ma/

Contact : https://www.ovhcloud.com/fr-ma/contact/

Hébergement retenu : OVHcloud Startup.

Ne pas prétendre que la prévisualisation GitHub est déjà hébergée chez OVHcloud.

La concordance finale avec le contrat d'hébergement sera traitée lors de la souscription.

## 4.6. Autres dispositions

Rédiger les dispositions suivantes dans un langage clair et professionnel :

### Propriété intellectuelle

Les textes, photographies, vidéos, illustrations, logos et éléments graphiques appartiennent à LE GRAND ALCAZAR S.A.R.L. ou à leurs titulaires respectifs et sont protégés par la législation applicable.

Leur reproduction ou exploitation est soumise aux autorisations nécessaires, sous réserve des exceptions légales.

Les marques et distinctions de tiers restent la propriété de leurs titulaires.

### Informations du site

Le Grand Alcazar s'efforce de présenter des informations exactes et actualisées.

Les tarifs, disponibilités et conditions applicables sont ceux communiqués et acceptés lors de la réservation.

Certaines prestations peuvent faire intervenir des partenaires.

Leurs modalités sont précisées lors de la réservation.

### Services externes

Le site peut comporter des liens vers HotelRunner, les plateformes d'avis, les réseaux sociaux et les services de messagerie.

Ces services disposent de leurs propres conditions et politiques de confidentialité.

### Protection des données

Référence générale à la législation marocaine relative à la protection des données personnelles, notamment la loi n° 09-08.

Lien vers la politique de confidentialité.

### Cookies

Lien vers la politique de cookies et le gestionnaire de préférences.

### Conditions générales de vente

Lien vers les CGV.

### Droit applicable

Droit marocain, sans préjudice des dispositions impératives applicables.

### Contact

Reprendre les coordonnées officielles de la société.

---

# 5. CONDITIONS GÉNÉRALES DE VENTE

Créer une page CGV unique regroupant l'hébergement et les prestations complémentaires.

Prévoir :

- Sommaire cliquable.
- Navigation claire.
- Date de version.
- Présentation agréable sur mobile.
- Liens depuis le footer.
- Traduction fidèle dans les neuf langues.

Les conditions suivantes sont celles communiquées et validées commercialement par la direction.

Il n'est pas demandé de mener un audit juridique ou fiscal de ces conditions.

Ne pas afficher de commentaires internes, de mentions provisoires ou de notes de travail dans les CGV destinées aux voyageurs.

## 5.1. Hébergement — Articles 1 à 25

### Article 1 — Identification

Reprendre l'identité juridique du Grand Alcazar, son classement et son autorisation d'exploitation.

### Article 2 — Champ d'application

Les CGV concernent principalement les réservations directes.

Les réservations effectuées auprès d'agences et de plateformes sont soumises aux conditions particulières acceptées auprès de ces intermédiaires.

Les conditions particulières acceptées prévalent en cas de divergence, sous réserve des dispositions légales impératives.

Ne pas intégrer les conditions confidentielles des contrats agences.

### Article 3 — Réservation et confirmation

Réservation selon disponibilité.

Confirmation après réception du paiement ou de la garantie exigée.

Le client communique des informations exactes concernant son identité, les dates, le nombre de voyageurs et l'âge des enfants.

Les caractéristiques, prix et conditions sont communiqués avant engagement.

### Article 4 — Tarifs et inclusions

Tarifs exprimés en MAD.

Tarifs variables selon les dates, disponibilités et conditions sélectionnées.

Petit-déjeuner systématiquement inclus, servi de 7h à 12h.

Accès au bassin de fraîcheur inclus pour les résidents.

Autres prestations facturées séparément sauf inclusion expresse.

HotelRunner gère exclusivement les tarifs et disponibilités des hébergements.

Ne pas créer de système tarifaire parallèle.

### Article 5 — Taxes touristiques

45 MAD par personne âgée de 12 ans ou plus et par nuitée.

Enfants de moins de 12 ans : exonérés selon la politique communiquée.

Les taxes sont communiquées avant confirmation.

Ne pas modifier les montants ou conditions communiqués par la direction.

### Article 6 — Moyens de paiement

Espèces, Visa, Mastercard et virement bancaire.

Les frais de conversion ou frais propres à la banque du client restent à sa charge.

### Article 7 — Garantie et paiement

Tarif flexible :

- Avance de 50 % ou carte bancaire valide à titre de garantie.
- Solde payable à l'arrivée.

Tarif non remboursable :

- Paiement intégral immédiat.

Les paiements et éventuels débits sont effectués conformément aux conditions acceptées et aux autorisations bancaires.

Ne jamais demander de numéro de carte complet ou de cryptogramme par e-mail, WhatsApp ou formulaire non sécurisé.

### Article 8 — Tarif flexible

Annulation gratuite jusqu'à 00h00, heure locale de Fès, le jour situé sept jours calendaires avant la date d'arrivée.

Exemple : arrivée le 20 mai, annulation gratuite jusqu'au 13 mai à 00h00, soit à minuit entre le 12 et le 13 mai.

Passé ce délai : 100 % du montant de l'hébergement réservé, hors taxes touristiques non exigibles.

Remboursement des avances en cas d'annulation dans le délai gratuit.

Déduction des sommes déjà versées des montants restant dus.

Annulation par écrit ou auprès du canal de réservation initial.

Modification selon disponibilité, tarif et conditions d'annulation.

### Article 9 — Tarif non remboursable

Paiement intégral immédiat.

Non modifiable et non remboursable.

Aucun remboursement en cas d'annulation, de modification demandée, de non-présentation ou de départ anticipé à l'initiative du client, sous réserve des dispositions légales impératives.

### Article 10 — Droit de rétractation

Présenter l'exception applicable aux prestations d'hébergement à dates déterminées.

Ne pas développer d'analyse juridique supplémentaire.

### Article 11 — Non-présentation

Indemnité de 100 % du montant de l'hébergement, hors taxes touristiques non exigibles.

Déduire les sommes déjà versées.

Inviter les clients à signaler les arrivées tardives.

Possibilité de remettre l'hébergement à disposition après constatation de la non-présentation.

### Article 12 — Départ anticipé

Aucun remboursement des nuitées non utilisées lorsque le départ est à l'initiative du client.

Les prestations consommées restent dues.

Réserver les dispositions légales impératives.

### Article 13 — Arrivée et départ

Check-in à partir de 15h.

Check-out au plus tard à 12h.

Arrivée anticipée et départ tardif sur demande et selon disponibilité.

Ces avantages sont gratuits pour les réservations directes lorsqu'ils sont confirmés, conformément aux Privilèges Alcazar.

Un dépassement non autorisé peut entraîner des frais préalablement communiqués.

### Article 14 — Enfants et personnes supplémentaires

- Enfant de moins de 2 ans partageant le lit parental : gratuit.
- Lit bébé : 150 MAD par nuitée, sur demande et selon disponibilité.
- Enfant supplémentaire de 1 à 11 ans : 250 MAD par nuitée.
- Personne supplémentaire de 12 ans ou plus : 350 MAD par nuitée.

La gratuité applicable à l'enfant de moins de 2 ans partageant le lit parental prévaut sur le supplément de 250 MAD.

Les suppléments concernent uniquement les personnes qui ne sont pas déjà incluses dans le tarif réservé.

Respecter les capacités maximales des chambres.

### Article 15 — Identification des voyageurs

Présentation des documents d'identité nécessaires et accomplissement des formalités réglementaires.

Traitement des données conformément à la politique de confidentialité.

### Article 16 — Animaux

Animaux de compagnie non autorisés, sous réserve des obligations légales applicables.

### Article 17 — Politique non-fumeur

Interdiction de fumer et de vapoter dans les chambres, suites et espaces intérieurs.

Autorisation sur les terrasses, dans le respect des autres voyageurs.

En cas de non-respect : frais réels et justifiés de nettoyage, désodorisation et remise en état, dans la limite de 2 500 MAD.

Les dommages matériels distincts peuvent donner lieu à une indemnisation complémentaire justifiée.

Aucune double facturation du même dommage.

Ne pas utiliser le terme « amende ».

### Article 18 — Dégradations et patrimoine

Respect du mobilier, des boiseries, du zellige, des objets artisanaux et du patrimoine architectural.

Indemnisation du préjudice réel et justifié imputable au client.

Peuvent notamment être pris en compte :

- Réparation.
- Restauration.
- Remplacement nécessaire.
- Nettoyage exceptionnel.
- Pertes d'exploitation directement liées à une immobilisation nécessaire.

Informer le client de la nature des dommages et des justificatifs.

L'usure normale ne donne lieu à aucune facturation.

### Article 19 — Comportement

Respect des voyageurs, du personnel et des lieux.

Possibilité de mesures adaptées en cas de comportement violent, dangereux, gravement perturbateur ou illicite.

### Article 20 — Bassin de fraîcheur

Petit bassin non chauffé, réservé gratuitement aux résidents.

Respect des consignes de sécurité.

Surveillance effective des enfants par un adulte responsable.

### Article 21 — Privilèges Alcazar

Conserver les neuf avantages validés.

Les avantages soumis à disponibilité ne sont pas garantis.

Aucune durée minimale supplémentaire ne doit être imposée sur le site pour une réservation directe.

Un client peut réserver une seule nuit si elle est disponible dans HotelRunner.

Le minimum de trois nuits concerne exclusivement le transfert aéroport offert.

Conditions du transfert :

- Réservation directe d'au moins trois nuits.
- Date d'arrivée en basse ou moyenne saison.
- Les nuits suivantes peuvent être en haute saison.
- Un seul transfert par réservation, indépendamment du nombre de chambres.
- Trajet depuis l'aéroport de Fès-Saïss jusqu'au riad.
- Retour non inclus.
- Éligibilité confirmée par notre équipe.

### Article 22 — Force majeure

Recherche d'une solution adaptée conformément à la législation applicable et aux circonstances.

### Article 23 — Réclamations

Inviter les voyageurs à signaler les difficultés durant leur séjour.

Reprendre les coordonnées de la direction.

### Article 24 — Droit applicable

Droit marocain, sous réserve des dispositions impératives applicables.

Privilégier une résolution amiable avant recours aux juridictions compétentes.

### Article 25 — Acceptation

Conditions disponibles avant engagement.

La version applicable est celle acceptée lors de la réservation.

Aucune modification rétroactive.

---

## 5.2. Prestations complémentaires — Articles 26 à 44

### Article 26 — Champ d'application

Restauration, bien-être, coiffure, visites, ateliers, excursions, transferts, circuits et offres personnalisées.

### Article 27 — Réservation

Prestations sur réservation préalable et selon disponibilité.

Une demande par formulaire, téléphone, e-mail ou WhatsApp n'est pas une réservation ferme.

Confirmation par l'équipe et réception de la garantie ou du paiement lorsque demandé.

### Article 28 — Tarifs

Prix en MAD par personne, groupe, véhicule ou trajet selon la prestation.

Inclusions et exclusions communiquées avant engagement.

Aucun supplément non accepté.

### Article 29 — Paiement

Résidents : paiement le jour de la prestation.

Visiteurs extérieurs : avance ou carte bancaire de garantie lors de la confirmation.

Montant et conditions précisés avant engagement.

Moyens de paiement : espèces, Visa, Mastercard et virement bancaire.

### Article 30 — Conditions générales d'annulation

Délais calculés selon la date et l'heure de début de la prestation, heure locale du Maroc.

Demande d'annulation écrite.

Remboursement en cas d'annulation dans le délai gratuit.

Annulation tardive ou non-présentation : 100 % du prix de la prestation réservée, sous réserve des conditions particulières et dispositions légales impératives.

Les avances versées sont déduites du montant dû.

| Prestation | Annulation gratuite |
|---|---|
| Restaurant | Au moins 24 heures avant |
| Hammam | Au moins 24 heures avant |
| Massage | Au moins 24 heures avant |
| Brushing | Au moins 24 heures avant |
| Visite guidée | Au moins 24 heures avant |
| Tour des remparts | Au moins 24 heures avant |
| Atelier de cuisine | Au moins 48 heures avant |
| Atelier de zellige | Au moins 48 heures avant |
| Excursions à la journée | Au moins 48 heures avant |
| Transferts payants | Au moins 24 heures avant |

Les offres de séjour et le circuit désert ont leurs propres conditions.

### Article 31 — Restaurant Saveurs de Fès

Accessible aux résidents et aux visiteurs extérieurs.

Petit-déjeuner : 7h–12h.

Déjeuner et dîner : service continu de 12h à minuit.

Réservation préalable obligatoire pour déjeuner et dîner.

Menu Découverte : 325 MAD par personne.

Menu Table d'hôtes : 495 MAD par personne.

Renvoi vers les menus détaillés.

Consommations supplémentaires facturées séparément.

Inviter les clients à signaler les allergies, intolérances et restrictions alimentaires.

Confirmer les possibilités d'adaptation avant réservation.

Annulation gratuite au moins 24 heures avant, ensuite 100 %.

### Article 32 — Bien-être et coiffure

Exclusivement réservés aux résidents.

Hammam privatif : 300 MAD par personne, 45 minutes, savon noir, gommage et ghassoul.

Massage 30 minutes : 350 MAD.

Massage 60 minutes : 500 MAD.

Réservations directes : réduction de 10 % sur les massages, soit respectivement 315 MAD et 450 MAD.

Pas de réduction sur le hammam ou le brushing.

Pas de cumul avec une autre promotion massage.

Brushing en chambre ou suite : 150 MAD.

Prestations sur rendez-vous.

Inviter les clients à signaler au professionnel les précautions nécessaires.

Annulation gratuite au moins 24 heures avant, ensuite 100 %.

### Article 33 — Visites et remparts

Visite guidée de la médina à pied :

- Demi-journée : 2 à 3 heures, 500 MAD par groupe de 1 à 9 personnes.
- Journée complète : 4 à 6 heures, 800 MAD par groupe de 1 à 9 personnes, déjeuner non inclus.

Tour des remparts :

- 2 à 3 heures.
- 400 MAD par minivan.
- Six passagers maximum.

Adaptation raisonnable des itinéraires selon les circonstances.

Annulation gratuite au moins 24 heures avant, ensuite 100 %.

### Article 34 — Ateliers

Cuisine marocaine :

- 3 à 4 heures.
- 600 MAD par personne.
- Ingrédients inclus.
- Choix du plat, achat des ingrédients au souk, préparation au riad et dégustation.

Zellige :

- 2 heures.
- 300 MAD par personne.
- Atelier chez un artisan.
- Organisation au riad possible pour les groupes d'au moins dix personnes, sur confirmation.

Annulation gratuite au moins 48 heures avant, ensuite 100 %.

### Article 35 — Excursions à la journée

Minivan privé, six passagers maximum.

- Volubilis, Meknès et Moulay Idriss Zerhoun : 1 490 MAD par véhicule.
- Moyen Atlas, Ifrane et Azrou : 1 490 MAD par véhicule.
- Chefchaouen : 2 590 MAD par véhicule.

Transport aller-retour et chauffeur inclus.

Déjeuner, billets d'entrée et guides locaux non inclus.

Adaptations raisonnables selon les conditions de circulation, de météo et d'accès.

Annulation gratuite au moins 48 heures avant, ensuite 100 %.

### Article 36 — Transferts

Aéroport de Fès-Saïss : 200 MAD par trajet et véhicule.

Gare de Fès : 100 MAD par trajet et véhicule.

Le client fournit les références et horaires de vol ou de train, le nombre de passagers et les informations nécessaires concernant les bagages.

Annulation gratuite des transferts payants au moins 24 heures avant, ensuite 100 %.

Rappeler les conditions du transfert offert.

Ne pas facturer automatiquement 200 MAD lorsqu'un transfert offert est annulé.

### Article 37 — Circuit désert Fès–Marrakech

Cet article reste uniquement disponible dans les sources et la prévisualisation tant que le circuit n'est pas activé en production.

Durée : trois jours et deux nuits.

Deux à six voyageurs.

Circuit privé dans les deux sens.

Tarifs par personne :

- Deux voyageurs : 5 990 MAD.
- Trois voyageurs : 4 990 MAD.
- Quatre à six voyageurs : 4 490 MAD.

Inclus :

Minivan privé avec chauffeur, carburant et transport, deux nuits, deux petits-déjeuners, deux dîners, accès au bivouac et expérience dans les dunes à dos de dromadaire ou en 4×4 selon les modalités convenues.

Non inclus :

Déjeuners, billets d'entrée et guides locaux.

Hébergements de référence :

DWO Golden Camp Merzouga ou bivouac de luxe équivalent.

Auberge Ayouze ou établissement équivalent à Aït Ben Haddou ou dans la région de Ouarzazate.

Hébergements définitifs confirmés à la réservation.

Temps de conduite indicatifs, hors pauses et visites.

Paiement :

- 50 % à la confirmation.
- Solde avant le départ.

Annulation :

- 30 jours ou plus : sans frais.
- De 15 jours inclus à moins de 30 jours : 50 %.
- Moins de 15 jours : 100 %.
- Non-présentation : 100 %.

Ne pas créer de rubrique nominative concernant l'organisateur du circuit dans les CGV générales.

Les modalités particulières nécessaires seront définies avant l'activation commerciale du circuit.

### Article 38 — Offres de séjour

Conserver les quatre offres validées :

- L'Escapade à deux — deux nuits.
- L'Escapade en famille — deux nuits.
- L'Âme de Fès — trois nuits.
- Fès en Famille — quatre nuits.

Exclusivement sur réservation directe et devis personnalisé.

Aucun prix fixe ou tarif enfant inventé.

Conditions de paiement, modification et annulation précisées dans chaque devis.

Les conditions du tarif flexible ne s'appliquent pas automatiquement à l'ensemble d'une offre.

Privilèges Alcazar selon les conditions propres à chaque avantage.

Les offres de deux nuits peuvent bénéficier du transfert offert si le séjour est prolongé à trois nuits ou plus et que la date d'arrivée est éligible.

### Article 39 — Retards

Le client signale les retards prévisibles.

Adapter la prestation lorsque possible.

Les conséquences d'un retard sont appréciées selon les circonstances et contraintes réelles.

### Article 40 — Modification ou annulation d'une prestation

En cas de météo défavorable, de difficulté d'accès ou de circonstances indépendantes de la volonté des parties, prévoir selon le cas :

- Report.
- Modification acceptée.
- Prestation équivalente.
- Remboursement des services non fournis lorsque applicable.

### Article 41 — Droit de rétractation

Présenter l'exception applicable aux prestations de transport, restauration et loisirs à dates déterminées.

Ne pas développer d'analyse juridique supplémentaire.

### Article 42 — Responsabilité et sécurité

Respect des consignes de sécurité.

Surveillance des enfants par un adulte lorsque nécessaire.

Préserver les obligations des professionnels et les droits impératifs des voyageurs.

### Article 43 — Réclamations

Reprendre les coordonnées de la direction.

Inviter les voyageurs à signaler les difficultés afin de rechercher une solution.

### Article 44 — Droit applicable et acceptation

Droit marocain, sous réserve des dispositions impératives.

Conditions communiquées avant engagement.

Version applicable : celle acceptée lors de la confirmation.

Privilégier une solution amiable avant recours aux juridictions compétentes.

## 5.3. Présentation synthétique des conditions tarifaires

Tarif flexible :

Petit-déjeuner inclus, annulation gratuite jusqu'à J-7 à 00h00, avance de 50 % ou carte bancaire de garantie, solde à l'arrivée.

Tarif non remboursable :

Petit-déjeuner inclus, paiement intégral immédiat, non modifiable et non remboursable.

Préserver le fonctionnement existant du moteur HotelRunner.

Ne pas modifier sa configuration ou ses conditions tarifaires pendant ce lot.

Le paramétrage définitif du moteur sera traité séparément lors de la préparation du lancement.

---

# 6. PRÉSERVATION DES CONTENUS COMMERCIAUX VALIDÉS

Le lot commercial précédent ne doit pas être refait.

Vérifier uniquement que les nouvelles intégrations ne dégradent pas ou ne modifient pas les éléments existants.

## 6.1. Les Privilèges Alcazar

Titre :

Les Privilèges Alcazar.

Signature :

« Réservez en direct. Vivez davantage. »

EN :

The Alcazar Privileges.

“Book direct. Experience more.”

Neuf avantages :

1. Garantie d'alignement tarifaire.
2. Thé de bienvenue.
3. Surclassement offert selon disponibilité.
4. Arrivée anticipée offerte selon disponibilité.
5. Départ tardif offert selon disponibilité.
6. Réduction de 10 % sur les massages.
7. Offres exclusives.
8. Conciergerie personnalisée.
9. Transfert aéroport offert sous conditions.

Préserver la grille 3 × 3 et les intégrations précédemment validées.

### Garantie d'alignement tarifaire

Tarif concurrent public, disponible, vérifiable et comparable avant réservation.

Comparaison à chambre, dates, nombre de voyageurs, prestations, conditions de paiement, conditions d'annulation, taxes et frais équivalents.

Exclusion des tarifs privés, programmes de fidélité, codes personnels et offres groupées non comparables.

Les offres publiques de dernière minute restent éligibles si elles répondent aux autres critères.

La direction conserve la possibilité d'accorder volontairement un alignement dans d'autres situations.

Pas de remboursement automatique après réservation.

### Réduction massages

10 % exclusivement sur les massages :

- 350 MAD → 315 MAD.
- 500 MAD → 450 MAD.

Cumul possible avec les autres Privilèges Alcazar, mais pas avec une autre promotion massage.

### Conciergerie

Assistance personnalisée offerte.

Les prestations réservées par l'intermédiaire de la conciergerie restent payantes, sauf inclusion expresse.

### Transfert offert

Texte français :

**Votre transfert aéroport offert**

Commencez votre séjour en toute sérénité. Pour toute réservation directe de trois nuits ou plus, avec une arrivée en basse ou moyenne saison, Le Grand Alcazar vous offre votre transfert depuis l'aéroport de Fès-Saïss jusqu'au riad.

L'éligibilité à cet avantage est confirmée par notre équipe.

Un seul transfert aller par réservation, indépendamment du nombre de chambres.

Cumul possible avec les autres Privilèges Alcazar.

Les trois nuits minimum concernent uniquement cet avantage.

Aucune nouvelle restriction de durée de séjour ne doit être ajoutée au site.

HotelRunner reste la seule source des disponibilités, tarifs et restrictions de réservation.

### Saisons tarifaires 2027

Information exclusivement interne :

Basse saison :

- Du 1er juillet au 31 août 2027.

Moyenne saison :

- Du 11 janvier au 14 mars 2027.
- Du 1er au 30 juin 2027.
- Du 1er au 14 septembre 2027.
- Du 16 novembre au 17 décembre 2027.

Haute saison :

- Du 18 décembre 2026 au 10 janvier 2027.
- Du 15 mars au 31 mai 2027.
- Du 15 septembre au 15 novembre 2027.
- Du 18 décembre 2027 au 8 janvier 2028.

Ne pas afficher le calendrier sur le site.

Ne pas créer de calculateur d'éligibilité.

Ne pas publier de tarifs contractuels agences.

Ne pas extrapoler automatiquement ces dates aux années suivantes.

## 6.2. Restaurant

Conserver :

Surtitre : « L'art de la table fassie ».

Signature : « Une cuisine de mémoire et de partage. »

Horaires :

- Petit-déjeuner : 7h–12h.
- Déjeuner et dîner : 12h–minuit, service continu.

Résidents et visiteurs extérieurs.

Réservation préalable obligatoire pour déjeuner et dîner.

Menu Découverte : 325 MAD par personne.

- Une salade marocaine.
- Un plat parmi les sept choix validés.
- Un dessert parmi les trois choix validés.
- Eau, eau pétillante et thé.

Menu Table d'hôtes : 495 MAD par personne.

- Assortiment de sept salades marocaines.
- Une pastilla parmi les trois choix validés.
- Un plat principal parmi les quatre choix validés.
- Un dessert parmi les trois choix validés.
- Eau, eau pétillante, sodas, café et thé.

Préserver les listes détaillées des plats déjà intégrées.

Ne pas modifier les menus HTML.

## 6.3. Expériences

Conserver :

Titre : « Fès et ses horizons ».

Signature : « Des découvertes qui deviennent des souvenirs. »

Univers :

- Découvrir Fès.
- Vivre les traditions.
- Explorer les horizons.
- Des dunes aux cités impériales.
- Voyager en toute sérénité.

Le quatrième univers reste visible uniquement dans la prévisualisation tant que le circuit désert n'est pas activé.

Les transferts doivent rester intégrés au cinquième univers.

Ne pas créer de page dédiée supplémentaire pour les transferts.

Préserver les prestations, itinéraires, tarifs, conditions, capacités et inclusions validés lors du précédent lot.

## 6.4. Offres & Séjours

Conserver les quatre offres suivantes :

### L'Escapade à deux

Deux nuits avec petit-déjeuner.

Visite guidée de la médina en demi-journée.

Un dîner Menu Table d'hôtes.

Deux massages de 60 minutes, soit un massage par personne.

Décoration romantique.

### L'Escapade en famille

Deux nuits avec petit-déjeuner.

Visite guidée de la médina en demi-journée.

Un dîner Menu Table d'hôtes en famille.

### L'Âme de Fès

Trois nuits avec petit-déjeuner.

Visite guidée de la médina en journée complète.

Tour des remparts.

Atelier de zellige.

Atelier de cuisine.

Un dîner Menu Table d'hôtes.

### Fès en Famille

Quatre nuits avec petit-déjeuner.

Visite guidée de la médina en demi-journée.

Tour des remparts.

Atelier de cuisine.

Un repas Menu Découverte.

Atelier de zellige.

Une excursion au choix :

- Moyen Atlas.
- Volubilis, Meknès et Moulay Idriss Zerhoun.

Aucun prix fixe.

Devis personnalisé uniquement.

Ne pas réintroduire l'offre « Parenthèse de Sérénité ».

Ne pas créer de produits correspondants dans HotelRunner.

## 6.5. Circuit désert — garde-fou obligatoire

Conserver impérativement :

`DESERT_CIRCUIT_PUBLISHED = False`

En production, exclure :

- La page dédiée.
- Le teaser commercial.
- Les CTA de réservation.
- Les références de navigation.
- Les liens sitemap.
- La catégorie de formulaire correspondante.
- L'article spécifique des CGV et les références commerciales associées.

Préserver l'intégralité du circuit dans les sources et la prévisualisation, notamment :

- Les itinéraires dans les deux sens.
- Les temps de trajet.
- Les hébergements.
- Les tarifs.
- Les inclusions et exclusions.
- Le calculateur selon le nombre de voyageurs.

Ne pas supprimer les travaux déjà réalisés.

Ne pas activer le circuit sans demande explicite de la direction.

---

# 7. POLITIQUE DE CONFIDENTIALITÉ

Créer une page complète, claire et accessible dans les neuf langues.

Le texte doit correspondre au fonctionnement réel ou prévu du site.

Ne pas transformer cette page en rapport administratif.

Ne pas afficher de référence à des formalités administratives non réalisées.

## 7.1. Responsable du traitement

LE GRAND ALCAZAR S.A.R.L.

Reprendre les coordonnées officielles.

Contact actuel : legrandalcazar@gmail.com.

La future adresse privacy@legrandalcazar.com ne sera utilisée qu'après activation et vérification de la messagerie professionnelle.

## 7.2. Cadre général

Présenter les principes de protection des données personnelles en référence à la loi marocaine n° 09-08.

Employer des formulations générales, claires et professionnelles.

Ne pas inventer de certification, de numéro d'enregistrement ou de déclaration administrative.

## 7.3. Données collectées

Décrire les catégories de données utiles :

- Identité et coordonnées.
- Langue de communication.
- Dates du séjour.
- Catégorie d'hébergement.
- Nombre de voyageurs et âge des enfants.
- Préférences et prestations réservées.
- Historique des séjours.
- Informations administratives lorsque nécessaires.
- Informations de facturation, paiement et garantie.
- Références de vol ou de train pour les transferts.
- Échanges par formulaire, e-mail, téléphone et WhatsApp.
- Données techniques de navigation.
- Identifiants de cookies et interactions publicitaires lorsque autorisés.

Distinguer les champs nécessaires des champs facultatifs.

Le refus des communications commerciales ne doit jamais empêcher une réservation.

## 7.4. Finalités

Expliquer que les données peuvent être utilisées pour :

- Répondre aux demandes de renseignements et devis.
- Gérer les réservations.
- Organiser les séjours et prestations.
- Assurer la facturation et les obligations administratives.
- Maintenir la sécurité du site.
- Gérer les éventuelles réclamations.
- Envoyer la newsletter avec consentement.
- Mesurer l'audience avec consentement.
- Mesurer les campagnes publicitaires avec consentement.

## 7.5. Prestataires

Présenter les prestataires utilisés ou prévus, selon leur rôle :

- OVHcloud : hébergement et messagerie.
- Gmail : messagerie historique.
- HotelRunner : moteur de réservation, PMS et Channel Manager.
- Google Analytics 4 : statistiques.
- Google Ads : mesure publicitaire.
- Meta Pixel : mesure des campagnes Facebook et Instagram.
- WhatsApp Business : échanges avec les voyageurs.
- Cloudflare Turnstile : protection des formulaires.
- Brevo : newsletter.

Distinguer les services effectivement utilisés des intégrations prévues.

Ne pas présenter les outils encore inactifs comme déjà opérationnels.

## 7.6. HotelRunner

Expliquer l'utilisation du moteur de réservation, du PMS et du Channel Manager pour gérer les séjours.

Les plateformes de réservation partenaires peuvent transmettre les informations nécessaires à l'exécution des réservations.

Ne pas inventer de fonctionnement bancaire ou technique propre à HotelRunner.

## 7.7. Newsletter

Nom : The Fez Journal.

Inscription volontaire.

Confirmation par double opt-in.

Possibilité de se désabonner dans chaque communication.

Aucune inscription automatique des anciens clients HotelRunner.

Consentement distinct de la réservation.

## 7.8. Destinataires et sécurité

Les données peuvent être accessibles au personnel habilité et aux prestataires nécessaires à la fourniture des services, selon leur rôle.

Elles peuvent également être communiquées aux autorités ou professionnels compétents lorsque nécessaire.

Prévoir une information générale sur l'utilisation éventuelle de prestataires internationaux.

Ne pas inventer de pays d'hébergement ou de garanties techniques.

Limiter la collecte et les accès aux informations nécessaires.

Ne pas collecter de données bancaires complètes ou de cryptogrammes par e-mail, WhatsApp ou formulaire non sécurisé.

## 7.9. Enfants et informations particulières

Les données concernant les enfants sont utilisées uniquement lorsqu'elles sont nécessaires à la réservation ou au séjour.

Les informations relatives aux allergies ou précautions particulières sont limitées aux besoins de la prestation concernée.

Aucune utilisation publicitaire de ces informations.

## 7.10. Conservation

Prévoir les durées de conservation de référence suivantes dans la documentation technique :

- Demandes sans réservation : 12 mois.
- Devis non acceptés : 12 mois.
- Historique commercial : 3 ans, sous réserve des autres obligations applicables.
- Comptabilité et documents administratifs : durées légales applicables.
- Newsletter : jusqu'au désabonnement ou trois ans d'inactivité.
- Journaux techniques : 90 jours.
- Données individuelles et événementielles GA4 : 14 mois.
- Préférences de cookies : six mois.

Ces paramètres seront ajustés et confirmés lors de la configuration des outils.

Ne pas afficher des durées précises comme déjà appliquées si elles ne le sont pas réellement.

## 7.11. Droits et contact

Présenter les droits des utilisateurs en matière de données personnelles, notamment l'accès, la rectification, l'opposition et le retrait du consentement, ainsi que les autres droits applicables.

Contact actuel :

legrandalcazar@gmail.com.

Prévoir une vérification raisonnable de l'identité lorsque nécessaire.

Lien vers la politique de cookies.

Lien vers la gestion des préférences.

Date de mise à jour.

---

# 8. POLITIQUE DE COOKIES ET CONSENTEMENT

## 8.1. Politique de cookies

Créer une page expliquant simplement :

- Les cookies et technologies similaires.
- Les cookies strictement nécessaires.
- Les préférences facultatives.
- Les statistiques.
- La publicité.
- Les services externes.
- La gestion et le retrait du consentement.
- La durée de conservation des choix.
- Les paramètres du navigateur.
- Les coordonnées de contact.

Ne pas inventer de noms de cookies ou de durées propres à des services non encore configurés.

L'inventaire définitif sera complété lors de l'activation réelle des outils.

## 8.2. Bandeau de consentement

Titre français :

« Votre vie privée, notre attention. »

Texte :

Nous utilisons des cookies nécessaires au fonctionnement de notre site. Avec votre accord, nous utilisons également des cookies pour mesurer notre audience et améliorer nos communications publicitaires.

Vous restez libre de choisir vos préférences à tout moment.

Trois choix :

- Tout accepter.
- Tout refuser.
- Personnaliser mes choix.

Donner une visibilité équivalente aux boutons accepter et refuser.

Aucune catégorie facultative présélectionnée.

Aucun consentement implicite par poursuite de navigation.

Aucun blocage de la réservation en cas de refus.

Catégories :

1. Strictement nécessaires.
2. Préférences.
3. Statistiques.
4. Publicité.

Ne pas présenter une catégorie vide comme contenant des technologies actives.

Conserver le choix pendant six mois.

Ajouter un lien « Gérer mes cookies » dans le footer des neuf langues.

Permettre la modification ou le retrait du consentement.

En cas de retrait, interrompre les traitements concernés et supprimer les cookies accessibles lorsque possible.

Respecter le design V8.

## 8.3. Google Consent Mode v2

Préparer le mode Basic.

Bloquer les scripts facultatifs avant consentement.

Valeurs initiales :

- `analytics_storage` : denied.
- `ad_storage` : denied.
- `ad_user_data` : denied.
- `ad_personalization` : denied.

Le consentement aux statistiques n'autorise pas automatiquement la publicité.

Ne pas charger les scripts facultatifs avant consentement correspondant.

Ne pas inventer d'identifiants GA4 ou Google Ads.

## 8.4. Meta Pixel

Chargement uniquement après consentement publicitaire.

Ne pas activer automatiquement Advanced Matching ou Conversions API.

Ne pas transmettre les données personnelles des formulaires.

Ne pas inventer de Pixel ID.

## 8.5. Prévisualisation

Les véritables traceurs doivent rester désactivés dans la prévisualisation.

Tester le fonctionnement de l'interface de consentement et préparer les mécanismes d'activation future.

Ne pas lancer de campagne ou enregistrer de fausses conversions.

---

# 9. HÉBERGEMENT, MESSAGERIE ET FORMULAIRES

## 9.1. Hébergement retenu

OVHcloud Startup.

Offre communiquée par la direction :

- 100 Go de stockage SSD.
- Jusqu'à 1 vCore.
- Jusqu'à 1 Go de RAM.
- Dix adresses e-mail incluses.
- Cinq bases de données de 1 Go.

Le site demeure statique.

Préparer une architecture compatible avec un hébergement mutualisé OVH et des formulaires PHP.

Ne pas introduire WordPress ou un serveur Node permanent.

Ne pas commander l'hébergement ni intervenir dans l'espace client.

## 9.2. Messagerie professionnelle

Sept adresses prévues :

- contact@legrandalcazar.com
- reservations@legrandalcazar.com
- direction@legrandalcazar.com
- restaurant@legrandalcazar.com
- conciergerie@legrandalcazar.com
- newsletter@legrandalcazar.com
- privacy@legrandalcazar.com

Les boîtes seront hébergées chez OVH dans le cadre de l'offre Startup.

Direction :

Apple Mail sur Mac et iPhone.

Réception :

Mozilla Thunderbird sur PC Windows.

Configuration future IMAP/SMTP.

Conserver le compte Gmail historique :

legrandalcazar@gmail.com

Ne pas migrer ou supprimer son historique.

Ne pas prévoir d'abonnement Google Workspace, Microsoft 365 ou Nindomail.

La direction souhaite une organisation simple avec les dossiers classiques de messagerie.

Ne pas introduire de dossiers de traitement personnalisés, de workflow d'attribution ou de logiciel de gestion collaborative supplémentaire.

Lors de la configuration réelle, les boîtes partagées utiliseront les mêmes dossiers IMAP pour permettre la synchronisation des messages lus, non lus, envoyés et supprimés.

Préserver les signatures et identités d'envoi correspondantes.

Ne pas créer les comptes ou modifier les MX pendant ce lot.

Conserver l'adresse Gmail actuelle sur les pages publiques tant que les nouvelles adresses ne sont pas activées.

## 9.3. Routage futur des formulaires

Préparer une configuration centralisée :

| Catégorie | Adresse de destination future |
|---|---|
| Contact général | contact@legrandalcazar.com |
| Réservations et offres | reservations@legrandalcazar.com |
| Restaurant | restaurant@legrandalcazar.com |
| Bien-être | conciergerie@legrandalcazar.com |
| Expériences et transferts | conciergerie@legrandalcazar.com |
| Partenariats | direction@legrandalcazar.com |
| Données personnelles | privacy@legrandalcazar.com |

Ne pas activer les envois vers les nouvelles adresses tant que leur fonctionnement n'est pas confirmé.

Prévoir la catégorie circuit désert uniquement dans les sources et la prévisualisation.

Les destinations doivent être définies côté serveur, et non librement par le navigateur.

## 9.4. Formulaires

Préserver les formulaires et CTA existants.

Vérifier le préremplissage des catégories et des messages dans les neuf langues.

Préparer :

- Validation des champs côté serveur.
- Protection anti-spam.
- Limitation des soumissions abusives.
- Protection contre les injections.
- Prévention des injections d'en-têtes e-mail.
- Messages de succès et d'erreur localisés.
- Gestion des erreurs réseau.
- Information relative à la protection des données.
- Lien vers la politique de confidentialité.

Utiliser Cloudflare Turnstile lorsque les clés seront disponibles.

Ne pas exposer de clés secrètes dans le frontend ou le dépôt.

Ne pas transformer le formulaire en relais SMTP ouvert.

Ne pas afficher de faux message de succès si aucun envoi réel n'a eu lieu.

Sur la prévisualisation, les formulaires restent démonstratifs ou désactivés pour l'envoi réel.

## 9.5. Demandes de devis pour les offres

Prévoir :

- Offre sélectionnée.
- Dates souhaitées.
- Nombre d'adultes.
- Nombre et âge des enfants.
- Chambre ou suite souhaitée.
- Choix de l'excursion lorsque pertinent.
- Coordonnées.
- Demande particulière.

Préremplir l'offre sélectionnée depuis son CTA.

Ne pas créer de paiement automatique des offres.

Ne pas créer de nouveau produit dans HotelRunner.

---

# 10. NEWSLETTER ET OUTILS MARKETING

## 10.1. The Fez Journal

Solution retenue : Brevo.

Conserver le design existant.

Texte français :

« Nos invitations, nos offres privilégiées et nos carnets d'inspiration pour découvrir Fès autrement. »

Préserver la largeur améliorée du champ e-mail.

Préparer :

- Inscription volontaire.
- Double opt-in.
- Langue de communication.
- Confirmation d'inscription.
- Désabonnement.
- Gestion du consentement.
- Gestion des erreurs.
- Intégration côté serveur sécurisée.

Ne pas importer automatiquement les clients HotelRunner.

Ne pas créer de campagne réelle.

Ne pas exposer de clé API.

Ne pas afficher de confirmation d'inscription avant sa réussite effective.

## 10.2. Statistiques et suivi marketing

Outils prévus :

- Google Analytics 4.
- Google Ads.
- Meta Pixel.

Préparer les événements correspondant à :

- Consultation d'une chambre ou suite.
- Clic sur Réserver.
- Accès au moteur HotelRunner.
- Clic WhatsApp.
- Demande restaurant réellement envoyée.
- Demande bien-être réellement envoyée.
- Demande expérience réellement envoyée.
- Demande de circuit, uniquement après activation commerciale.
- Demande de devis de séjour réellement envoyée.
- Inscription newsletter réellement confirmée.
- Réservation HotelRunner réellement confirmée, si techniquement possible.

Ne jamais enregistrer un simple clic comme une réservation confirmée.

Ne jamais transmettre de nom, adresse e-mail, téléphone, passeport, données de santé ou contenu des formulaires aux outils marketing.

Respecter les choix de consentement.

Ne pas installer de clés ou d'identifiants fictifs.

Ne pas activer les outils réels pendant ce lot.

---

# 11. CHARTE ÉDITORIALE MULTILINGUE

## 11.1. Positionnement

Le Grand Alcazar est une maison d'hôtes haut de gamme, authentique et profondément ancrée dans le patrimoine fassi.

Le ton doit être raffiné, naturel, chaleureux et évocateur.

Chaque version linguistique doit donner l'impression d'avoir été rédigée directement dans sa propre langue.

Éviter :

- Les traductions littérales maladroites.
- Les formulations génériques.
- Les superlatifs excessifs.
- Les répétitions.
- Les promesses commerciales non justifiées.
- Les tournures artificielles.

## 11.2. Adaptation des langues

FR : raffinement et fluidité littéraire.

EN : élégance naturelle, chaleur et concision.

ES : générosité, émotion et fluidité.

IT : sensibilité esthétique et art de vivre.

DE : précision, distinction et naturel.

AR : arabe classique contemporain, raffiné et chaleureux.

ZH : expression naturelle, délicate et évocatrice.

KO : subtilité, chaleur et élégance.

RU : richesse expressive, distinction et authenticité.

Ne pas utiliser de stéréotypes culturels.

## 11.3. Fidélité aux informations

Ne jamais modifier lors d'une adaptation :

- Tarifs.
- Dimensions.
- Capacités.
- Horaires.
- Équipements.
- Durées.
- Inclusions et exclusions.
- Conditions d'annulation.
- Dates historiques.
- Notes et nombres d'avis.
- Distinctions.
- Références administratives.

Les textes contractuels privilégient la fidélité exacte du sens.

## 11.4. Périmètre

Appliquer cette charte aux nouveaux contenus et aux formulations existantes qui nécessitent une amélioration.

Accueil, histoire, fondateurs, chambres, restaurant, bien-être, expériences, offres, privilèges, avis, newsletter, boutons, formulaires, navigation et métadonnées SEO.

Ne pas réécrire systématiquement les textes satisfaisants.

Ne pas remettre en question le lot commercial validé.

Ne pas transformer cette étape en nouvel audit intégral.

---

# 12. ORGANISATION DES SOURCES ET PRÉPARATION DU DÉPLOIEMENT

## 12.1. Centralisation

Organiser les nouveaux contenus dans des modules cohérents avec l'architecture existante.

Exemples :

- `founders_data.py`
- `reviews_data.py`
- `legal_data.py`
- `privacy_data.py`
- `cookies_data.py`

Ces noms sont indicatifs.

Respecter l'organisation réelle du projet si une autre solution est préférable.

Éviter les données dupliquées et les dépendances lourdes.

Préserver le générateur statique.

Sauvegarder toutes les sources nécessaires à la reconstruction du site.

## 12.2. Reproductibilité

S'assurer que les nouveaux contenus, styles et modules sont présents dans les sauvegardes de sources.

Préserver notamment :

- Le générateur.
- Les modules multilingues.
- Les fichiers de styles.
- Les scripts.
- Les dépendances.
- Les configurations nécessaires au build.
- Les instructions de reconstruction.

Ne pas réintroduire les problèmes précédents de suppression du dossier `tools/`.

## 12.3. Configuration ultérieure

Les opérations suivantes seront réalisées dans une phase indépendante, après livraison de la V8 :

- Souscription et configuration OVH Startup.
- Environnement de préproduction.
- Certificat HTTPS.
- Création des adresses e-mail.
- Configuration IMAP et SMTP.
- Paramétrage MX, SPF, DKIM et DMARC.
- Configuration Thunderbird et Apple Mail.
- Activation des formulaires PHP.
- Cloudflare Turnstile.
- Brevo.
- Google Analytics 4.
- Google Ads.
- Meta Pixel.
- Paramétrage final HotelRunner.
- Configuration des paiements.
- Redirections des anciennes URL Wix.
- Google Search Console.
- Sitemap de production.
- Recette technique avant publication.
- Basculement du domaine.
- Plan de retour arrière.

Documenter simplement les paramètres qui seront nécessaires.

Ne pas intervenir sur les comptes réels pendant ce lot.

Les démarches administratives et vérifications externes ne font pas partie de la mission de développement demandée ici.

---

# 13. RECETTE CIBLÉE ET CLÔTURE DU LOT

## 13.1. Vérifications attendues

Effectuer un build complet.

Vérifier les nouvelles pages et les pages modifiées :

- Affichage desktop.
- Affichage mobile.
- Version arabe RTL.
- Présence des neuf langues.
- Liens internes.
- Hreflang et x-default.
- Métadonnées des nouvelles pages.
- Couvertures et galeries.
- Attribution correcte des photographies.
- Sommaire des CGV.
- Liens légaux dans le footer.
- Fonctionnement du gestionnaire de cookies.
- Formulaires et préremplissage des catégories.
- Liens HotelRunner.
- Absence de fausses confirmations de formulaire.
- Absence de traceurs actifs sans consentement.
- Absence de secrets techniques dans les fichiers publics.

Vérifier que le build de production exclut toujours le circuit désert, son contenu contractuel spécifique et ses CTA.

Ne pas imposer de nombre arbitraire de pages.

Ne pas lancer de nouvel audit général de performances.

## 13.2. Prévisualisation

Conserver :

`preview-recette-v8`

Lien :

https://raw.githack.com/othbel88/LGA/preview-recette-v8/index.html

Maintenir les protections contre l'indexation.

Ne pas considérer le noindex comme une protection de confidentialité.

Ne pas publier de documents confidentiels sur cette prévisualisation publique.

Ne pas activer les véritables formulaires, campagnes publicitaires ou inscriptions newsletter sur cette prévisualisation.

## 13.3. Commits et sauvegardes

Effectuer des commits intermédiaires cohérents.

Pousser uniquement sur les branches autorisées.

Utiliser le script de synchronisation corrigé.

Vérifier que le dossier `tools/` est préservé.

Maintenir `FINAL_V8_PROGRESS.md` à jour.

Sauvegarder toutes les sources nécessaires à la reconstruction.

## 13.4. Rapport final

À la clôture du lot, fournir un rapport synthétique comprenant :

1. Le lien de prévisualisation.
2. Les commits définitifs des deux branches.
3. Le nombre de pages générées en prévisualisation et en production.
4. Le rapport photographique détaillé par chambre et rubrique.
5. Les anciennes photographies conservées.
6. Les nouvelles photographies intégrées.
7. Les couvertures définitives.
8. Les modifications apportées à la page Histoire.
9. Les notes, distinctions et témoignages intégrés.
10. Les nouvelles pages légales et contractuelles.
11. Les fonctionnalités préparées mais non activées.
12. Les vérifications ciblées effectuées.
13. Les éventuelles anomalies restantes.
14. Les paramètres nécessaires à la configuration future.
15. La confirmation que le circuit désert reste exclu de la production.
16. La confirmation que les sources sont intégralement sauvegardées.
17. La confirmation que `main`, Wix, OVH et les DNS n'ont pas été modifiés.

## 13.5. Gestion du quota et autonomie

Travailler par lots logiques.

Sauvegarder et effectuer des commits à chaque étape importante.

Ne pas répéter les audits déjà réalisés.

Ne pas multiplier les captures d'écran ou rapports sans intérêt.

Ne pas interrompre le travail pour une incertitude mineure.

Lorsque plusieurs options raisonnables existent, privilégier celle qui préserve le mieux le travail déjà validé.

En cas de compression du contexte, relire les fichiers `FINAL_V8_SPECIFICATIONS.md` et `FINAL_V8_PROGRESS.md`.

Ne pas demander à la direction de renvoyer les informations déjà présentes dans ces fichiers.

Ne prendre aucune initiative impliquant un paiement, une mise en ligne, une modification des DNS ou une intervention sur un compte externe.

La mission demandée est une mission d'exécution et de finalisation du site.

Il ne s'agit pas de recommencer la conception, de mener un audit du Grand Alcazar ou de remettre en question les choix déjà validés.

Le lot se termine à la livraison d'une prévisualisation V8 finalisée, avec les sources sauvegardées et les fonctionnalités futures correctement préparées.

Ne pas commencer le déploiement OVH sans instruction explicite de la direction.

FIN DU CAHIER DES CHARGES.

---

# ADDENDUM — Correctif §1 (Photothèque) du 01/12/2026

Complément reçu d'Othmane après un premier passage sur le §1 (intégré en pur ajout, sans
curation). Remplace et précise les attentes du §1 ci-dessus. Verbatim :

> Je n'ai pas demandé une intégration systématique en pur ajout. Les nouvelles photographies
> doivent être comparées individuellement avec les anciennes afin de sélectionner les
> meilleures. L'objectif est d'obtenir des galeries qualitatives, cohérentes et sans
> redondance. Conserver les anciennes photographies lorsqu'elles sont meilleures ou présentent
> un angle complémentaire intéressant, mais remplacer celles qui sont moins bonnes ou
> redondantes. Bien entendu, sauvegarder les anciennes photographies et ne pas les supprimer
> irréversiblement.
>
> Couvertures des chambres : les couvertures candidates proposées dans le cahier des charges
> doivent être réellement comparées avec les couvertures existantes. Je ne souhaite pas
> qu'elles soient simplement ajoutées en fin de galerie. Sélectionner la meilleure couverture
> pour chacune des 14 chambres, en tenant compte de la qualité, de la composition, de
> l'attractivité commerciale et du cadrage desktop/mobile. Conserver une ancienne couverture
> si elle est effectivement meilleure. Faire cette sélection soi-même et présenter les choix
> pour validation.
>
> Ordre des photographies : organiser chaque galerie dans un ordre logique — meilleures vues
> générales en premier, angles complémentaires ensuite, détails architecturaux et salles de
> bains lorsque disponibles. Éviter les répétitions. Appliquer également cette logique à la
> galerie du restaurant : disposer de 20 photographies ne signifie pas qu'il faut toutes les
> afficher.
>
> Expériences, patios et terrasses : ne pas laisser de côté les 18 photos expériences, 18
> photos patios et 4 photos terrasses en raison du mécanisme de scraping existant. Examiner la
> possibilité d'utiliser des références locales directes vers les photographies optimisées, ou
> des manifestes statiques, afin de les intégrer proprement sans dépendre du mécanisme
> d'extraction existant. Préserver intégralement le design, les galeries et les fonctionnalités
> actuelles — il ne s'agit pas d'une refonte graphique, mais d'une amélioration ciblée de la
> gestion des photographies. Sélectionner les meilleures parmi les anciennes et les nouvelles,
> sans obligation d'utiliser les 40 photographies.
>
> Hammam : préciser quelle photographie nécessite une confirmation et la présenter pour
> identification.
>
> Rapport photographique : le rapport final doit permettre de comparer clairement les anciennes
> et les nouvelles couvertures, les images conservées, remplacées ou écartées, ainsi que les
> nombres définitifs de photographies par galerie.
>
> Poursuivre les autres sections du cahier des charges est permis, mais le §1 n'est pas
> définitivement terminé avant ces ajustements. Ne pas recommencer les travaux déjà
> correctement réalisés. Ne pas lancer de nouvel audit général. Préserver la V8 et les
> contraintes précédemment communiquées.

Conséquence opérationnelle : les photos « écartées » lors de la curation ne sont jamais
supprimées — déplacées dans un sous-dossier `_retired/` (hors du glob utilisé par le site),
jamais effacées du disque ni de l'historique git.
## RÉSULTAT — Curation photographique réalisée le 01/12/2026

### 1. Chambres & suites — couvertures (ancienne → nouvelle) et comptage final

| Chambre/Suite | Ancienne couverture | Nouvelle couverture | Gardées | Écartées | Total avant |
|---|---|---|---|---|---|
| Suite Lalla Meriem | `1.jpg` (ancien) | `4.jpg` (ancien, angle plus large, mieux cadré) | 7 | 2 | 9 |
| Suite Diamant | `1.jpg` (ancien) | `4.jpg` (ancien, cadrage plus net) | 5 | 2 | 7 |
| Suite Ambre | `1.jpg` (ancien) | `6.jpg` (ancien, meilleure lumière) | 4 | 7 | 11 |
| Suite Émeraude | `1.jpg` (ancien) | `3.jpg` (ancien, vue d'ensemble supérieure) | 6 | 8 | 14 |
| Suite Grenat | `1.jpg` (ancien) | `4.jpg` (ancien, plafond peint mieux visible) | 6 | 5 | 11 |
| Suite Junior Violette | `1.jpg` (ancien) | `10.jpg` (**nouveau** — cadrage lit+banquette combiné, supérieur à l'existant) | 4 | 7 | 11 |
| Chambre Grenadine | `1.jpg` (ancien) | `7.jpg` (**nouveau** — vue complète chandelier+lit+bureau) | 5 | 5 | 10 |
| Chambre Lilas | `1.jpg` (ancien) | `1.jpg` (**conservée** — lumière chaude déjà optimale, aucune nouvelle photo ne fait mieux) | 4 | 5 | 9 |
| Chambre Lotus | `1.jpg` (ancien) | `1.jpg` (**conservée** — quasi-identique à la candidate `4.jpg`, aucun gain réel) | 3 | 3 | 6 |
| Suite Rubis | `1.jpg` (ancien) | `4.jpg` (ancien, pétales de rose sur la table de chevet — détail romantique distinctif conservé) | 7 | 5 | 12 |
| Suite Saphir | `1.jpg` (ancien) | `3.jpg` (ancien, plafond sculpté + salon + lit dans un seul cadre) | 6 | 5 | 11 |
| Suite Turquoise | `1.jpg` (ancien) | `7.jpg` (ancien, vue combinée lit + salon + tapisserie — la pièce la plus spacieuse) | 7 | 11 | 18 |
| Suite Moulay Driss | `1.jpg` (ancien) | `8.jpg` (**nouveau** — vue d'ensemble lit+salon, meilleure que toutes les vues ancien/nouveau prises séparément) | 8 | 5 | 13 |
| Suite Dahlia | `1.jpg` (ancien) | `3.jpg` (ancien, salon+chevet+TV dans un cadrage équilibré) | 4 | 5 | 9 |

**Bilan couvertures** : 11 des 14 couvertures restent une photo *déjà existante* (ancien
fonds), mieux choisie parmi les 3 à 12 angles disponibles sur chaque chambre plutôt que la
première photo du dossier par défaut ; 3 couvertures (Suite Junior Violette, Chambre
Grenadine, Suite Moulay Driss) passent à une photo du nouveau lot, dans chaque cas parce
qu'elle combine plusieurs éléments (lit + salon + élément distinctif) dans un seul cadrage que
n'offrait aucune photo de l'ancien fonds. **Ces 14 choix sont soumis à la validation d'Othmane
— aucune mise en avant commerciale n'est définitive tant qu'il ne les a pas confirmés.**

### 2. Chambres & suites — principe de curation appliqué

Pour chacune des 14 galeries : comparaison visuelle directe (planches-contact) de l'ensemble
ancien+nouveau, élimination des quasi-doublons (même angle répété 2 à 4 fois dans le nouveau
lot), conservation des angles réellement complémentaires (vue d'ensemble, détail du lit, salle
de bain), et nouvel ordre logique : couverture → vues générales → angles complémentaires →
détails/salle de bain. Total toutes chambres confondues : **132 photos candidates (ancien+
nouveau) → 76 conservées, 56 écartées** (jamais supprimées, déplacées dans
`build/rooms/_retired/<chambre>/`).

### 3. Galerie restaurant

20 photos candidates (4 anciennes, validées commercialement et toutes conservées sans
exception conformément au §6 ; 16 nouvelles) → **13 conservées, 7 écartées** pour redondance
(même plat/cadrage déjà représenté). Nouvel ordre logique : ambiance de la salle (2 photos) →
petit-déjeuner en terrasse (1) → entrées (2) → plats (3, dont les 2 anciennes tajines/kefta
validées) → desserts (2, dont la Jawhara validée) → service du thé (2, clôture sur une note
conviviale). Les 7 écartées (vues de dessus/assortiments quasi identiques à une photo déjà
retenue, tajine et dessert génériques redondants avec les versions nommées) restent dans le
code source, dans une liste `_RESTO_RETIRED_PHOTOS` clairement commentée, pour traçabilité et
réintégration éventuelle.

### 4. Hammam — photo nécessitant confirmation

Deux photos candidates existent dans le lot "Bien-être" (`hammam-principal.webp`,
`hammam-complement.webp`). **Aucune des deux n'a été affichée** : la section Hammam de la page
Bien-être reste volontairement en texte seul, comme choisi dans le lot précédent, tant
qu'Othmane n'a pas confirmé que ces photos représentent bien l'installation hammam actuelle du
riad (texte du manifeste : « confirmer installation actuelle »). Les deux photos ont été
envoyées à Othmane en pièces jointes le 01/12/2026 pour identification.

### 5. Expériences — photos ajoutées sans toucher au mécanisme existant

La page dédiée **Expériences & Découvertes** (`/experiences`, générée par
`experiences_full_html()`) est un gabarit entièrement réécrit lors d'un lot antérieur à partir
du cahier (§4), indépendant de l'ancien mécanisme de scraping `book-online`/`prestation_groups` —
celui-ci reste strictement intact et inchangé (il n'alimente que le teaser de la page d'accueil,
non modifié). Une photo a été ajoutée à 7 des 8 cartes d'activité via une référence statique
locale directe (nouveau paramètre `img=` de `_exp_activity_card_html()`) :

| Carte | Photo ajoutée |
|---|---|
| Médina — demi-journée | `lga-exp-medina-ruelle.jpg` |
| Médina — journée complète | `lga-exp-souk-cuivre.jpg` |
| Remparts | `lga-exp-fes-panorama.jpg` |
| Cours de cuisine | `lga-exp-cuisine-pate.jpg` |
| Atelier zellige | `lga-exp-artisan-geste.jpg` |
| Volubilis | `lga-exp-volubilis-arc.jpg` (site réellement photographié) |
| Moyen Atlas | `lga-exp-paysage-hiver.jpg` (paysage régional, illustratif) |
| Chefchaouen | **Aucune photo** — le lot fourni ne contient aucune photo de Chefchaouen ; par
principe de ne jamais présenter une photo d'un lieu non confirmé comme en étant la
représentation, cette carte reste sans image plutôt que d'emprunter une photo d'un autre lieu. |

Les 11 photos "Expériences" restantes (artisan-bois, artisan-cuir, cour-traditionnelle,
métier à tisser, passage médina, porte décorée, toits verts, ville-colline, Volubilis paysage,
Volubilis ruines) ne sont pas utilisées sur cette page — conservées disponibles, aucune
obligation d'utiliser les 18.

### 6. Patios & terrasses — nouvelle section additive (sans toucher à l'existant)

Nouvelle section **« Patios, galeries & terrasses »**, ajoutée sur la page *Notre Histoire*,
strictement **après** la fermeture de la galerie existante (`.gal-sec`) — technique déjà
utilisée pour le lien "voir la galerie complète" d'un lot précédent, donc éprouvée et sans
risque : aucune ligne du mécanisme de scraping existant (`soup()`, fusion avec la page
Galerie) n'est lue ni modifiée. 10 photos choisies parmi les 18 patios + 4 terrasses (hors les
5 déjà utilisées dans le carrousel d'accueil lors du lot précédent) :
`lga-pt-patio-bleu.jpg`, `lga-pt-patio-historique.jpg`, `lga-pt-galerie-etage.jpg`,
`lga-pt-luminaire.jpg`, `lga-pt-platre-sculpte.jpg`, `lga-pt-salon-rose.jpg`,
`lga-pt-passage-bois.jpg`, `lga-pt-verriere.jpg`, `lga-pt-terrasse-panorama.jpg`,
`lga-pt-terrasse-detail.jpg`. La case lightbox (clic pour agrandir) fonctionne immédiatement,
réutilisant le mécanisme générique déjà en place (`js/gallery.js`, classe `a.gi` + `data-g`),
avec son propre groupe `data-g="patios"` totalement indépendant des galeries chambres/collage
existantes — design, grille et fonctionnalités actuelles intégralement préservés, aucune
refonte. Les 12 photos patios/terrasses restantes ne sont pas utilisées — disponibles sans
obligation d'utiliser les 22.

### 7. Build de vérification

Build complet relancé après curation : **126 pages générées, 0 lien cassé, 0 asset manquant**
(vérifié par script sur l'ensemble des fichiers HTML produits).

## VALIDATION OTHMANE — 01/12/2026

Retour reçu sur le comparatif de couvertures envoyé (`comparatif_couvertures_1.jpg` /
`_2.jpg`) :

> Oui, absolument [...] ANCIENNES COUVERTURES À CONSERVER : Lilas, Lotus, Rubis, Turquoise,
> Dahlia, Diamant, Émeraude, Grenadine. NOUVELLES COUVERTURES PROPOSÉES À RETENIR : Saphir,
> Moulay Driss, Lalla Meriem, Ambre, Grenat, Junior Violette. Ces choix correspondent aux
> colonnes ANCIENNE et NOUVELLE de tes deux planches comparatives, indépendamment de l'origine
> réelle des fichiers. Les photographies non retenues comme couvertures peuvent rester dans les
> galeries lorsqu'elles apportent une vue complémentaire intéressante. Vérifie particulièrement
> le cadrage des couvertures verticales dans les cartes des chambres sur desktop et mobile.
> Ajuste leur point de focalisation si nécessaire, sans déformer les photographies ni modifier
> le design des cartes. Concernant les deux photographies du hammam [...] la photographie avec
> les deux douchettes et la grande banquette en marbre est privilégiée comme image principale,
> l'autre comme complémentaire. Je valide le principe des autres modifications du §1 :
> sélection des galeries, restaurant, expériences, patios et terrasses.

**Mise en œuvre** : les 6 couvertures où son choix diffère de la proposition initiale
(Diamant, Émeraude, Grenadine, Rubis, Turquoise, Dahlia) ont été replacées en position 1 de
leur galerie respective (photo reconstituée depuis `_retired/` le cas échéant), `1-card.jpg`
régénéré. Cadrage des 14 couvertures vérifié par simulation du recadrage réel de la carte
`.rph` (box 4:5, identique desktop/mobile) : 2 corrigées par point de focalisation CSS
(`object-position`, jamais un recadrage physique du fichier) — Suite Grenat (72%) et Suite
Rubis (68%, pour révéler le lit à baldaquin resté quasiment hors cadre au centrage par défaut).
Hammam : attribution confirmée, les 2 photos affichées (principale + complémentaire) en tête
de la carte Hammam de la page Bien-être. **§1 est maintenant clos.**
