# LE GRAND ALCAZAR — LOT CONSOLIDÉ DE FINALISATION COMMERCIALE
Cahier des charges complet, tel que communiqué par Othmane (30/11/2026). Conservé intégralement
ici (hors fichiers publics générés) pour éviter toute perte d'information lors d'une
compression de contexte. Référence unique à relire en cas de doute — ne jamais inventer un
fait qui ne figure pas ici ou dans les données déjà confirmées du projet.

Validation reçue : « Le §1 est validé. Ne recommence pas le travail déjà effectué. » Dates de
saison : formuler pour le moment de façon qualitative (« pour une arrivée en basse ou moyenne
saison ») — calendrier précis à venir ultérieurement, ne pas inventer de dates.

---

## IMPORTANT — PRÉSERVATION DU CAHIER DES CHARGES (consignes d'Othmane)

1. Sauvegarder immédiatement l'intégralité du message dans ce fichier `COMMERCIAL_SPECIFICATIONS.md`.
2. Le conserver dans le dépôt source, hors des fichiers publics générés.
3. Créer `COMMERCIAL_UPDATE_PROGRESS.md` indiquant sections terminées / en cours / restantes.
4. Relire ces spécifications chaque fois que nécessaire, notamment après une compression du contexte.
5. Sauvegarder régulièrement les véritables fichiers sources et les modifications effectuées.
6. Ne jamais supprimer ces fichiers lors des synchronisations ou générations (attention au bug
   récurrent de `sync_generic.py` qui supprime `tools/` — toujours `git checkout -- tools/`
   après chaque sync, avant tout commit).
7. Ne pas recommencer les tâches déjà terminées.

---

# §2 — RESTAURANT SAVEURS DE FÈS

## Identité
- Surtitre : L'art de la table fassie.
- Titre : Saveurs de Fès.
- Signature : Une cuisine de mémoire et de partage.

Introduction :
> Au Grand Alcazar, la table est une invitation à découvrir l'âme de Fès à travers ses saveurs,
> ses traditions et son art de recevoir.
>
> Notre cuisine rend hommage au patrimoine gastronomique fassi, à la richesse de ses recettes et
> aux gestes transmis de génération en génération.
>
> Des premiers instants du petit-déjeuner aux plaisirs d'un dîner traditionnel, chaque repas est
> pensé comme un moment de découverte, de convivialité et de partage.

## Horaires
- Petit-déjeuner : tous les jours de 7h00 à 12h00.
- Déjeuner et dîner : service continu de 12h00 à minuit.
- Restaurant accessible aux résidents et visiteurs extérieurs.
- Réservation préalable obligatoire pour le déjeuner et le dîner.
- Les deux menus sont disponibles au déjeuner et au dîner.

## Deux menus, une même passion
Signature : À chacun son voyage gourmand.

### MENU DÉCOUVERTE — 325 MAD PAR PERSONNE
- Entrée : une salade au choix parmi notre sélection de salades marocaines.
- Plat principal — un plat au choix : Tajine d'agneau aux pruneaux / Tajine de poulet au citron /
  Boulettes de viande à la sauce tomate / Tajine végétarien / Pastilla au poulet / Pastilla aux
  fruits de mer / Pastilla au saumon et aux épinards.
- Dessert — un dessert au choix : Jawhara (pastilla au lait) / Fruits de saison / Gâteaux marocains.
- Boissons incluses : eau minérale, eau gazeuse, thé.
- Le café et les sodas ne sont PAS inclus dans ce menu.

### MENU TABLE D'HÔTES — 495 MAD PAR PERSONNE (remplace l'ancien tarif 480 MAD, à supprimer partout)
- Entrées : assortiment de sept salades marocaines, accompagné d'une pastilla au choix parmi :
  Pastilla au poulet / Pastilla aux fruits de mer / Pastilla au saumon et aux épinards.
- Plat principal — un plat au choix : Tajine d'agneau aux pruneaux / Tajine de poulet au citron /
  Boulettes de viande à la sauce tomate / Tajine végétarien.
- Dessert — un dessert au choix : Jawhara (pastilla au lait) / Fruits de saison / Gâteaux marocains.
- Boissons incluses : eau minérale, eau gazeuse, sodas, café, thé.

## Présentation
- Deux menus en HTML, côte à côte sur ordinateur, empilés sur mobile.
- Sections éditoriales (6) : Saveurs de Fès / Le réveil des sens — petit-déjeuner / À la table du
  Grand Alcazar — déjeuner et dîner / Deux menus, une même passion / Une table ouverte à tous —
  visiteurs extérieurs / Réservation.
- CTA : Réserver ma table. WhatsApp + formulaire de contact, catégorie Restaurant. Champs : date,
  heure, nombre de convives, menu souhaité, demandes particulières.
- Ne PAS utiliser HotelRunner pour le restaurant.
- Actualiser métadonnées et données structurées Restaurant.

---

# §3 — BIEN-ÊTRE & SÉRÉNITÉ

- Surtitre : L'art de prendre soin de soi.
- Titre : Bien-être & Sérénité.
- Signature : Le temps de se retrouver.

Introduction :
> Après l'effervescence des ruelles de la médina, retrouvez la douceur et la sérénité du Grand
> Alcazar.
>
> Notre espace bien-être vous invite à ralentir, à renouer avec vos sens et à découvrir les
> traditions marocaines de soin du corps.
>
> Entre les rituels ancestraux du hammam, les instants de détente d'un massage et la fraîcheur de
> notre bassin, offrez-vous une parenthèse de tranquillité au cœur de Fès.
>
> Un univers intimiste, exclusivement réservé aux résidents de notre maison.

## Hammam traditionnel marocain (NOUVEAU)
- Surtitre : Un rituel ancestral. Signature : La chaleur des traditions marocaines.
- 300 MAD/personne, 45 minutes. Tarif direct de 270 MAD.
- Inclus : savon noir, gommage traditionnel, ghassoul. Hammam privatisé pour chaque réservation.
- Sur rendez-vous, résidents uniquement.
- CTA : Réserver mon hammam.

## Massages
Signature : Retrouver l'équilibre, retrouver la sérénité.
- Tarifs standards : 30 min = 350 MAD / 60 min = 500 MAD.
- Tarifs Privilèges Alcazar (-10 %, clients directs) : 30 min = 315 MAD / 60 min = 450 MAD.
- Cumulable avec les autres privilèges, PAS avec une autre promotion massage.
- La remise couvre les massages, le hammam et le Rituel Alcazar. Le brushing est exclu.
- Sur rendez-vous, résidents uniquement. CTA : Réserver mon massage (vérifier qu'il ne pointe pas
  vers HotelRunner).
- Montant + devise MAD : toujours sur une même ligne (ne jamais wrapper).

## Le Rituel Alcazar
- Hammam privatif de 45 min avec savon noir, gommage et ghassoul, massage relaxant de 60 min puis thé à la menthe.
- Prévoir 2 h pour 1 h 45 de soins. Sur rendez-vous, résidents uniquement.
- 700 MAD par personne ou 630 MAD pour un hébergement réservé en direct. La réduction de 10 % est déjà incluse dans les 630 MAD.

## Bassin de fraîcheur (renomme « piscine » partout où l'équipement est décrit)
IMPORTANT : ce n'est PAS une piscine de natation — petit bassin pour se rafraîchir/se détendre.
Ne communiquer aucune dimension.
- FR : Bassin de fraîcheur
- EN : Plunge pool
- ES : Pequeña piscina de relax
- IT : Piccola piscina relax
- DE : Kleiner Erfrischungspool
- AR : حوض صغير للاسترخاء والانتعاش
- ZH : 小型休闲泡池
- KO : 소형 휴식용 풀
- RU : Небольшой бассейн для отдыха

Surtitre : Une parenthèse de fraîcheur. Signature : Une invitation à ralentir.
Texte :
> Au cœur du Grand Alcazar, notre petit bassin de fraîcheur vous invite à profiter d'un moment de
> détente, loin de l'agitation de la médina.
>
> Idéal pour se rafraîchir après une journée de découverte de Fès, il offre une agréable
> parenthèse de tranquillité dans le cadre intimiste de notre maison.
>
> Bassin non chauffé, accessible gratuitement et exclusivement aux résidents du Grand Alcazar.

## Beauté & Coiffure (NOUVEAU)
Signature : Le confort d'un service personnalisé.
- Brushing dans la chambre/suite. 150 MAD. Sur rendez-vous, résidents uniquement.
- CTA : Prendre rendez-vous.
- N'inventer AUCUN autre soin/prestation de coiffure.

Tous les CTA bien-être → WhatsApp ou formulaire de contact, jamais HotelRunner.

---

# §4 — EXPÉRIENCES & DÉCOUVERTES

- Surtitre : Au-delà du séjour. Titre : Fès et ses horizons.
- Signature : Des découvertes qui deviennent des souvenirs.

Introduction :
> Séjourner au Grand Alcazar, c'est aussi s'ouvrir à un territoire d'une richesse exceptionnelle.
>
> Des ruelles millénaires de la médina aux ateliers de ses artisans, des traditions culinaires
> fassies aux paysages du Moyen Atlas, chaque découverte offre une nouvelle manière de vivre le
> Maroc.
>
> Notre équipe vous accompagne dans le choix et l'organisation de vos expériences, au gré de vos
> envies, de votre rythme et de votre curiosité.

## Les cinq univers (ordre impératif)
1. Découvrir Fès
2. Vivre les traditions
3. Explorer les horizons
4. Des dunes aux cités impériales
5. Voyager en toute sérénité

Accessibles résidents + visiteurs extérieurs, sur réservation (sauf bien-être, résidents
uniquement).

### Univers 1 — Découvrir Fès
**Les secrets de la médina — Demi-journée** — Signature : Une rencontre avec l'âme de Fès.
Visite guidée piétonne d'une partie de l'ancienne médina. Durée 2-3h. 500 MAD/groupe (1-9 pers).

**Les secrets de la médina — Journée complète** — Visite guidée piétonne plus approfondie.
Durée 4-6h. 800 MAD/groupe (1-9 pers). Pause déjeuner prévue, déjeuner NON inclus.

**Au-delà des remparts** — Signature : La cité impériale dans toute sa splendeur. Circuit privé
minivan autour des remparts. Durée 2-3h. 400 MAD/véhicule, max 6 passagers. Étapes : Palais
Royal, Bab Boujloud (Porte Bleue), Jnan Sbil, Borj Nord, Tombeaux des Mérinides, Borj Sud,
Quartier des potiers.

### Univers 2 — Vivre les traditions
**Du souk à l'assiette** — Surtitre : Les secrets de la cuisine fassie. Signature : Une
expérience à savourer et à partager. Atelier cuisine marocaine. Durée 3-4h. 600 MAD/personne,
ingrédients inclus. 4 étapes : 01 Choisir (le plat) → 02 Explorer (souk, achats) → 03 Cuisiner
(retour au Grand Alcazar) → 04 Déguster. Met en valeur transmission des savoir-faire, immersion
culturelle, traditions culinaires.

**L'art du zellige** — Signature : Quand la tradition prend forme. Initiation à l'art
traditionnel du zellige. Durée 2h. 300 MAD/personne. Se déroule par défaut dans un atelier
artisanal EXTÉRIEUR au riad ; pour groupes de 10+ personnes, peut aussi être organisé au Grand
Alcazar. Ne pas promettre systématiquement un atelier au riad.

### Univers 3 — Explorer les horizons
**Sur les traces de l'histoire** — Volubilis, Meknès, Moulay Idriss Zerhoun. 1 490 MAD/minivan.
**Au cœur du Moyen Atlas** — Ifrane, Azrou, Cèdre Gouraud, forêt des singes. 1 490 MAD/minivan.
**Chefchaouen, la perle du Rif** — médina bleue, montagnes du Rif. 2 590 MAD/minivan.
Conditions communes : excursion à la journée, minivan privé, max 6 passagers, transport
aller-retour + chauffeur inclus, déjeuner NON inclus, billets d'entrée NON inclus, guides locaux
NON inclus. Tarifs par véhicule, PAS par personne.

### Univers 4 — Des dunes aux cités impériales
Carte éditoriale du circuit privé 3 jours Fès↔Marrakech via Merzouga. À partir de 4 490
MAD/personne (4-6 voyageurs). CTA vers la page dédiée (§5).

### Univers 5 — Voyager en toute sérénité
Présente les transferts privés détaillés au §6.

---

# §5 — CIRCUIT PRIVÉ FÈS–MARRAKECH VIA LE DÉSERT (nouvelle page individuelle, liée depuis Expériences)

## Identité
- Surtitre : Un voyage au cœur du Maroc. Titre : Des dunes aux cités impériales.
- Signature : Trois jours, deux nuits, des souvenirs pour toujours.
- Intitulé SEO : Circuit privé Fès–Marrakech via le désert — 3 jours et 2 nuits.

Introduction :
> Entre Fès et Marrakech, le Maroc dévoile toute la richesse de ses paysages et de ses traditions.
>
> Le Grand Alcazar vous invite à transformer votre trajet entre ces deux cités impériales en un
> véritable voyage de découverte, à travers les montagnes de l'Atlas, les vallées verdoyantes,
> les anciennes kasbahs et les dunes majestueuses du Sahara.
>
> À bord d'un minivan privé avec chauffeur, traversez des paysages fascinants, découvrez des
> villages chargés d'histoire et vivez une expérience singulière au rythme du Maroc.
>
> Passez une nuit dans un bivouac de luxe à Merzouga et une nuit à Aït Ben Haddou ou dans la
> région de Ouarzazate.
>
> Proposé dans les deux sens, ce circuit privé de trois jours est à vivre en couple, en famille ou
> entre amis.

## Caractéristiques
3 jours, 2 nuits, 2-6 voyageurs, minivan privé + chauffeur, hébergements inclus, demi-pension,
disponible dans les deux sens, sur réservation préalable.

## Itinéraire A — Fès → Marrakech
- **Jour 1** — De Fès aux dunes de Merzouga. Fès → Ifrane → Azrou → Midelt → vallée du Ziz →
  Errachidia → Erfoud → Merzouga. Conduite indicative 7-8h (hors arrêts). Nuit bivouac de luxe à
  Merzouga. Dîner + petit-déjeuner inclus.
- **Jour 2** — Du Sahara aux anciennes kasbahs. Merzouga → gorges du Todgha → gorges du Dadès →
  vallée des Roses → Ouarzazate → Aït Ben Haddou. Conduite indicative 6-7h. Nuit à Aït Ben Haddou
  ou région de Ouarzazate. Dîner + petit-déjeuner inclus.
- **Jour 3** — À travers le Haut Atlas vers Marrakech. Aït Ben Haddou → Tamdaght → vallée de
  l'Ounila → kasbah de Télouet → col du Tizi n'Tichka → Al Haouz → Marrakech. Conduite indicative
  4-5h. Arrivée à Marrakech.

## Itinéraire B — Marrakech → Fès
- **Jour 1** — De Marrakech à Aït Ben Haddou. Marrakech → Al Haouz → col du Tizi n'Tichka →
  kasbah de Télouet → vallée de l'Ounila → Tamdaght → Aït Ben Haddou. Conduite indicative 4-5h.
  Nuit à Aït Ben Haddou/Ouarzazate. Dîner + petit-déjeuner inclus.
- **Jour 2** — Des kasbahs aux dunes du Sahara. Aït Ben Haddou → Ouarzazate → gorges du Dadès →
  gorges du Todgha → Merzouga. Conduite indicative 6-7h. Nuit bivouac de luxe à Merzouga. Dîner +
  petit-déjeuner inclus.
- **Jour 3** — Du Sahara à la cité impériale de Fès. Merzouga → Erfoud → Errachidia → vallée du
  Ziz → Midelt → Azrou → Ifrane → Fès. Conduite indicative 7-8h. Arrivée à Fès.

## Votre voyage, à votre rythme (texte obligatoire)
> Les temps de conduite sont donnés à titre indicatif, hors pauses, visites et arrêts
> touristiques. Notre circuit étant entièrement privé, chaque journée s'adapte à votre rythme et
> à vos envies, dans le respect de l'itinéraire prévu.

Ne jamais mentionner « arrêts compris ». Ne promettre aucun horaire fixe.

## Hébergements
- Merzouga : DWO Golden Camp Merzouga ou bivouac de luxe équivalent.
- Aït Ben Haddou : Auberge Ayouze ou établissement équivalent.
- Les deux nuits comprennent dîner + petit-déjeuner.
- Hébergements définitifs confirmés au moment de la réservation. N'inventer aucune classification
  hôtelière (pas d'étoiles).

## Tarifs (identiques dans les deux sens)
- 2 voyageurs : 5 990 MAD/personne
- 3 voyageurs : 4 990 MAD/personne
- 4 à 6 voyageurs : 4 490 MAD/personne

Affichage commercial : « À partir de 4 490 MAD par personne » — préciser « pour 4 à 6 voyageurs ».

## Inclus
Minivan privé + chauffeur (3 jours), carburant et frais de transport, une nuit bivouac de luxe à
Merzouga, une nuit à Aït Ben Haddou/région de Ouarzazate, 2 petits-déjeuners, 2 dîners, accès au
bivouac + expérience dans les dunes (dromadaire ou 4×4, selon modalités de l'hébergement).

## Non inclus
Déjeuners, billets d'entrée aux monuments, guides locaux.

## Fonctionnalités de la page
Bannière photographique, introduction, sélecteur Fès→Marrakech / Marrakech→Fès, programme
détaillé jour par jour, hébergements, grille tarifaire, calculateur interactif, inclus/non
inclus, CTA « Organiser mon voyage ».

### Calculateur
Choix du sens + nombre de voyageurs (2 à 6). Afficher tarif par personne ET total.
Résultats attendus (valeurs de test à vérifier) :
- 2 voyageurs → 11 980 MAD
- 3 voyageurs → 14 970 MAD
- 4 voyageurs → 17 960 MAD
- 5 voyageurs → 22 450 MAD
- 6 voyageurs → 26 940 MAD

Aucun tarif pour 1 personne ou 7+ voyageurs (ne pas inventer).
CTA → WhatsApp + formulaire de contact avec sens choisi, date souhaitée, nombre de voyageurs,
montant calculé. Pas de paiement automatique, pas de réservation automatique, pas de HotelRunner.

**Mention juridique obligatoire** : les aspects juridiques liés à la commercialisation du circuit
et à l'identité du prestataire contractuel seront précisés dans un prochain lot. Ne pas créer de
déclaration d'agrément ou de garantie juridique non confirmée. La page reste en prévisualisation,
sans mise en vente publique.

---

# §6 — TRANSFERTS PRIVÉS

Titre : Voyager en toute sérénité.

- **Aéroport** : depuis/vers l'aéroport de Fès-Saïss. 200 MAD/trajet/véhicule.
- **Gare ferroviaire** : depuis/vers la gare de Fès. 100 MAD/trajet/véhicule.

## Privilège
Transfert aéroport offert à l'arrivée pour toute réservation directe d'au moins 3 nuits dont la
date d'arrivée correspond à la basse ou moyenne saison. Un seul transfert offert par réservation.
Trajet retour NON inclus. Les nuits suivantes peuvent se situer en haute saison.

Surtitre : Les Privilèges Alcazar. Titre : Votre arrivée, offerte.
CTA : Organiser mon transfert. Formulaire/WhatsApp avec date, heure, numéro de vol ou de train,
passagers, sens du transfert.

---

# §7 — OFFRES & SÉJOURS

Supprimer l'ancien forfait « Parenthèse de Sérénité ». Conserver les prestations bien-être sur
leur page dédiée.

## Identité de la page
- Surtitre : Des séjours qui vous ressemblent. Titre : Votre séjour, autrement.
- Signature : Plus qu'une destination, une expérience à vivre.

Introduction :
> Chaque voyage a sa propre histoire. Au Grand Alcazar, nous avons imaginé des séjours associant
> l'intimité de notre maison, les richesses de Fès, les plaisirs de la gastronomie marocaine et
> les traditions de notre région.
>
> Que vous rêviez d'une escapade romantique, d'un moment privilégié en famille ou d'une immersion
> au cœur de la culture fassie, nos quatre offres vous invitent à vivre le Maroc à votre manière.
>
> Chacune de nos offres peut être personnalisée selon vos envies, vos dates de séjour, la
> composition de votre famille et la catégorie de chambre souhaitée.
>
> Notre équipe prépare pour vous une proposition sur mesure.

## Ordre impératif des 4 offres

### 1 — L'Escapade à deux
Surtitre : Romance & Intimité. Signature : Le bonheur de se retrouver. 2 nuits, 2 personnes.
Description : Offrez-vous une parenthèse romantique au cœur de Fès. Entre l'intimité d'une
demeure fassie, les plaisirs d'un dîner traditionnel et la douceur d'un massage, savourez chaque
instant à deux.
Inclus : 2 nuits chambre/suite au choix ; petits-déjeuners ; visite guidée privée médina
demi-journée ; un dîner Menu Table d'hôtes pour deux ; un massage 60 min/personne ; décoration
romantique chambre/suite ; Privilèges Alcazar selon leurs conditions.
CTA : Composer mon escapade.

### 2 — L'Escapade en famille
Surtitre : Découverte & Partage. Signature : De petits voyages, de grands souvenirs. 2 nuits,
2 adultes + enfants.
Description : Le temps d'une escapade, découvrez les trésors de Fès en famille. Explorez les
ruelles de la médina, partagez les saveurs de la cuisine marocaine et retrouvez le confort
chaleureux de notre maison après une journée de découvertes.
Inclus : 2 nuits hébergement familial adapté ; petits-déjeuners ; visite guidée privée médina
demi-journée ; un dîner Menu Table d'hôtes en famille ; Privilèges Alcazar selon leurs conditions.
CTA : Préparer mon escapade en famille.

### 3 — L'Âme de Fès
Surtitre : Culture & Patrimoine. Signature : Au plus près des traditions fassies. 3 nuits.
Description : Plongez au cœur d'une cité millénaire, explorez son patrimoine, initiez-vous à ses
savoir-faire ancestraux et découvrez les secrets de sa gastronomie.
Inclus : 3 nuits chambre/suite au choix ; petits-déjeuners ; visite guidée privée médina journée
complète (remplace la demi-journée des autres offres) ; tour des remparts en minivan privé ;
atelier de zellige 2h ; atelier de cuisine marocaine 3-4h (ingrédients inclus) ; un dîner Menu
Table d'hôtes ; Privilèges Alcazar selon leurs conditions.
CTA : Vivre l'âme de Fès.

### 4 — Fès en Famille
Surtitre : Famille & Aventure. Signature : Les plus beaux souvenirs se partagent. 4 nuits.
Description : Vivez une véritable aventure en famille, entre découvertes culturelles, expériences
artisanales, plaisirs gourmands et escapades au grand air. Un séjour pensé pour éveiller la
curiosité des petits comme des grands.
Inclus : 4 nuits suite familiale/chambres communicantes (selon disponibilité et composition
famille) ; petits-déjeuners ; visite guidée privée médina demi-journée ; tour des remparts en
minivan privé ; atelier de cuisine marocaine en famille ; atelier de zellige 2h ; un repas Menu
Découverte en famille ; une excursion privée à la journée au choix (A — Moyen Atlas : Ifrane,
Azrou, Cèdre Gouraud, forêt des singes — OU B — Meknès, Volubilis, Moulay Idriss Zerhoun ; une
seule des deux incluse) ; Privilèges Alcazar selon leurs conditions.
CTA : Organiser mon séjour en famille.

## Politique tarifaire (strictement sur devis)
Exclusivement réservation directe + devis personnalisé. Aucun prix global fixe. Aucun tarif « à
partir de ». Aucun tarif enfant inventé. Aucune remise forfaitaire systématique.
Le devis tient compte de : dates, catégorie de chambre, nombre de voyageurs, âge des enfants,
prestations sélectionnées. Séjours personnalisables selon disponibilités. Conditions de paiement/
modification/annulation communiquées dans le devis.
Éligibilité transfert aéroport offert : les 2 offres de 2 nuits NE l'incluent PAS automatiquement
(éligibles seulement si le séjour est prolongé à 3 nuits+ et que la condition de saison à
l'arrivée est remplie) ; les offres de 3 et 4 nuits sont éligibles si la date d'arrivée correspond
à la basse/moyenne saison.

## Présentation
Grille 2×2 desktop, empilement mobile. Par offre : une photo, une signature, une durée, une
description, les inclusions, un CTA.

## Demande de devis
Réutilise le formulaire de contact, préremplissage automatique de l'offre sélectionnée.
Champs : offre, date d'arrivée, durée, adultes, enfants, âge des enfants, préférence
d'hébergement, choix de l'excursion (Fès en Famille uniquement), coordonnées, demandes
particulières.
Proposer les chambres communicantes Grenat et Grenadine lorsque pertinent (selon disponibilité).
Respecter les capacités des chambres et des véhicules. Pas de HotelRunner pour les offres sur
devis.

---

# §8 — CORRECTIONS GRAPHIQUES

- **Newsletter du footer** : élargir légèrement le bloc newsletter sur ordinateur en rééquilibrant
  les colonnes du footer ; si pertinent, déplacer les icônes sociales sous le formulaire ;
  conserver le placeholder « Votre adresse e-mail », champs/boutons alignés, hauteur cohérente,
  comportement responsive.
- **Massages** : montant + devise MAD toujours sur une seule ligne (réduire légèrement la taille
  de la devise si nécessaire).
- **Header** : préserver le correctif de contraste du bouton de réservation sur le header foncé.

---

# §9 — PHOTOGRAPHIES
Utiliser uniquement les véritables photographies disponibles et autorisées. Othmane travaille sur
la sélection des photos complémentaires. Ne pas interrompre le chantier pour les images
manquantes — prévoir un emplacement provisoire propre si nécessaire et indiquer précisément les
photos attendues. Ne récupérer aucune photo de concurrents/hébergements partenaires sans
autorisation. Préserver les optimisations WebP et responsive.

---

# §10 À §13 — RÈGLES D'INTÉGRATION ET LIVRAISON (rappel du cahier initial)

9 langues intégrales ; RTL arabe ; hreflang + x-default ; SEO/OG/canonical/structured data ;
nouvelle page Circuit désert dans la navigation pertinente + sitemap généré ; centralisation des
données commerciales ; sauvegarde durable des vraies sources ; design system v8 inchangé
(#2E45AE, #131B3B, #FAF6EC, #F1E7D4, #B49A69 ; Cormorant Garamond + DM Sans ; logo et police du
menu mobile inchangés) ; aucun audit global/Lighthouse/refonte v9 ; tests ciblés uniquement ;
préservation des 14 chambres et de tous les correctifs antérieurs ; prévisualisation noindex ; ne
pas modifier HotelRunner ; ne pas toucher à main/Wix/OVH/DNS ; aucune publication officielle.

Dépôt : othbel88/LGA. Branche source : redesign-grand-alcazar-v2. Branche preview :
preview-recette-v8. Sauvegarder les sources dans tools/build-sources/, préserver tools/prev.py.

Vérifier notamment : 9 traductions, calculateur, itinéraires, tarifs, formulaires, CTA, affichages
mobiles, absence de redirection erronée vers HotelRunner.

Livraison attendue : lien de prévisualisation ; SHA exact des commits ; confirmation main
inchangée ; résumé des modifications ; tests ciblés et résultats ; liste des photos manquantes ;
éventuels points bloquants.

Mentions légales, CGV, politique de confidentialité, cookies, avis clients et distinctions :
prochain lot (hors périmètre ici).
