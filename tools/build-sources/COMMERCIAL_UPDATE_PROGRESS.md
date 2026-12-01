# Suivi d'avancement — Lot consolidé de finalisation commerciale

Référence complète du cahier : `COMMERCIAL_SPECIFICATIONS.md` (même dossier). Ne jamais inventer
un fait absent de ce fichier ou des données déjà confirmées du projet.

## Terminé
- **§1 — Privilèges Alcazar (8→9)** : validé par Othmane, ne pas recommencer.
  - 9e avantage « Transfert aéroport offert » ajouté (`privileges_data.py` : BENEFITS, icône
    `pv_transfer`, BANNER_ITEMS, TERMS_BULLETS, GUARANTEE_NOTE).
  - Grille `.pv-grid` passée en 3×3 (`style.css`).
  - Condition saisonnière formulée qualitativement (« basse ou moyenne saison ») — calendrier
    précis à intégrer plus tard, sur confirmation d'Othmane.
  - Build + QA Playwright faits, capture validée.
- **§2 — Restaurant « Saveurs de Fès »** : module `restaurant_data.py` créé (9 langues), rendu
  `_restructure_restaurant()` remplacé par `restaurant_full_html()` (6 sections, 2 menus réels
  325/495 MAD, suppression du 480 MAD, boissons incluses/non incluses correctes, vraies photos
  réutilisées avec légendes cohérentes, structured data `resto_ld` enrichie), CTA WhatsApp +
  formulaire contact catégorie Restaurant avec préremplissage générique (`main.js`, `?cat=&msg=`,
  réutilisé pour §4/§5/§6). Build + QA Playwright faits (desktop 2 colonnes / mobile empilé),
  capture validée.
- **§3 — Bien-être & Sérénité** : module `wellbeing_data.py` créé (9 langues) — hammam (nouveau,
  300 MAD/45min), massages (éditorial + tarifs inchangés, fix wrap MAD une ligne sur les cartes
  privilège), bassin de fraîcheur (rename complet « piscine » → terminologie exacte 9 langues,
  aucune dimension inventée), brushing (nouveau, 150 MAD). Fix spécificité CSS appliqué aux
  nouveaux `.eyebrow`/`.sig`. Build + QA Playwright faits (desktop + mobile, scroll-reveal
  déclenché), capture validée.
- **§4 — Expériences & Découvertes** : module `experiences_data.py` créé (9 langues), page
  entièrement réécrite (`experiences_full_html()`, remplace l'ancien système générique
  `prestation_groups`/`render_prestation_cards`, incompatible avec les tarifs par groupe/
  véhicule imposés) — 5 univers dans l'ordre impératif, tarifs/durées/étapes exacts (médina
  500/800 MAD/groupe, remparts 400 MAD/véhicule avec les 7 étapes nommées, cuisine 600 MAD/
  personne avec les 4 étapes Choisir/Explorer/Cuisiner/Déguster, zellige 300 MAD/personne avec
  la condition atelier extérieur/10+ personnes, 3 excursions Volubilis/Moyen Atlas/Chefchaouen
  1490/1490/2590 MAD/minivan + conditions communes, teaser circuit désert → §5, transferts
  privés complets → §6 intégré directement dans l'univers 5). Fix CSS (`.exp-grid` ne doit pas
  cumuler la classe `.pgrid` existante en `display:flex`, sinon la grille 3 colonnes casse ;
  plusieurs nouveaux `<p>` à 2 classes pour le même piège de spécificité `.page p`). Build + QA
  Playwright faits (desktop 3 colonnes, mobile empilé, FR + AR RTL), capture validée.
- **§5 — Circuit privé Fès–Marrakech via le désert** (nouvelle page `/circuit-desert`, liée
  depuis l'univers 4 d'Expériences) : module `desert_data.py` créé (9 langues), fonction dédiée
  `build_desert_page()` (gabarit book-online, comme offres-et-sejours/galerie). Contenu exact du
  cahier : intro 5 paragraphes, caractéristiques, sélecteur de sens A/B (CSS radio, sans JS),
  itinéraires jour par jour (3 jours chacun, conduite indicative hors arrêts, jamais « arrêts
  compris », aucun horaire fixe promis), hébergements (DWO Golden Camp Merzouga, Auberge Ayouze,
  aucune classification hôtelière inventée), grille tarifaire (2/3/4-6 voyageurs), calculateur
  JS interactif (devise localisée par langue, pas de « MAD » figé en anglais sur les pages non
  francophones), inclus/non inclus, mention juridique obligatoire, CTA WhatsApp/contact. Page
  noindex automatiquement (LGA_PREVIEW=1 → noindex global, cf. `head()`), donc hors sitemap —
  conforme à « page en prévisualisation, sans mise en vente publique » sans traitement spécial
  supplémentaire. Calculateur vérifié par automatisation (Playwright) sur les 5 valeurs de test
  exactes du cahier : 2→11 980, 3→14 970, 4→17 960, 5→22 450, 6→26 940 MAD. Sélecteur de sens A/B
  vérifié (bascule correcte des 3 jours). Build + QA Playwright faits (desktop, mobile, AR RTL),
  capture validée.
- **§7 — Offres & Séjours** : module `offers_data.py` créé (9 langues) — ancien forfait
  « Parenthèse de Sérénité » entièrement supprimé (ancien dict `OFFERS` de `build.py` retiré,
  remplacé par `offers_data.OFFERS`/`NAV_LABEL`), `build_offers_page()` réécrite : 4 offres fixes
  dans l'ordre impératif du cahier (Escapade à deux 2 nuits/2 pers., Escapade en famille 2 nuits,
  L'Âme de Fès 3 nuits, Fès en Famille 4 nuits), grille 2×2 desktop / empilée mobile
  (`.offer-grid`/`.offer-card`), une photo réelle déjà utilisée ailleurs sur le site par carte
  (aucune photo inventée : suite-moulay-driss, suite-grenat, bo-tour, bo-cuisine), inclusions
  exactes par offre, CTA double (WhatsApp message pré-rempli par offre + lien `/contact?cat=&msg=`
  réutilisant la catégorie existante « Réservation (chambre/suite) » du formulaire — aucune
  nouvelle catégorie créée). Politique tarifaire reprise verbatim (strictement sur devis, aucun
  prix fixe/« à partir de »/tarif enfant inventé, éligibilité transfert aéroport selon durée et
  saison). Chambres communicantes Grenat/Grenadine mentionnées sur les 2 offres familiales
  (`CONNECTING_ROOMS_NOTE`, cahier §7). Bloc Privilèges Alcazar existant (`priv_offers_block_html`)
  conservé inchangé en bas de page. Fix spécificité CSS appliqué (`.offer-card h2`/`.sig`/
  `.offer-eyebrow`/`.offer-duration`/`.offer-desc`/`.offer-note` à 2 sélecteurs ;
  `.wb-page .offer-intro`/`.offer-tariff` scopés ; `.offer-tariff p` élément+classe, déclaré après
  `.page p` donc gagne par ordre). Build + QA Playwright faits (desktop grille 2×2, mobile empilé,
  AR RTL — grille et alignement corrects), capture validée. URLs WhatsApp/contact vérifiées
  distinctes par offre (encodage correct, apostrophes/accents ok).

- **§8 — Corrections graphiques (re-vérification)** : newsletter footer — re-contrôlé par capture
  Playwright (page Contact) : icônes sociales correctement alignées sous le formulaire
  d'inscription, aucun chevauchement, espacement propre — RAS. Montant+MAD massages sur une
  ligne — re-contrôlé, toujours correct (« À partir de 350 MAD » sur une seule ligne). Contraste
  header foncé — re-contrôlé par capture (page d'accueil, bandeau photo) : nav en texte foncé sur
  fond clair solide, lisible, aucune régression. Aucun nouveau correctif nécessaire.
- **§9 — Photographies (recensement)** : voir liste « Photos manquantes / à fournir » ci-dessous.
  Aucune photo récupérée chez des tiers ; emplacements provisoires propres (réutilisation de
  photos réelles déjà existantes sur le site, jamais d'image générique/stock).
- **§6 — Transferts privés** : **validé par Othmane le 01/12/2026** — intégration dans l'univers
  5 d'Expériences (aéroport 200 MAD, gare 100 MAD, rappel du privilège aller uniquement, CTA
  WhatsApp) confirmée comme suffisante. Aucune page dédiée séparée à créer. Point définitivement
  clos, ne pas revenir dessus.
- **§10-§13 — Vérification ciblée + clôture** : build + sync faits (cf. ci-dessous), 9 langues/
  RTL/hreflang/x-default/noindex vérifiés sur les 5 pages du lot, liens internes vérifiés sans
  anomalie après correctif, `main` confirmé inchangé, tag `v8-commercial-validated` posé sur le
  commit final de `redesign-grand-alcazar-v2`.
- **Correctif définitif du bug de synchronisation `tools/`** : nouveau script versionné
  `tools/sync_generic.py` (remplace l'ancienne copie non versionnée de `/tmp`, recréée de
  mémoire à chaque session et donc systématiquement fautive) — `tools/` ajouté à l'ensemble
  `KEEP` protégé à la racine, donc plus jamais descendu ni supprimé par la synchronisation, quel
  que soit son contenu. Testé (dossier `tools/` simulé avec sous-dossiers, confirmé intact après
  synchronisation, suppression réelle d'une page obsolète testée en parallèle et toujours
  fonctionnelle). Le `git checkout -- tools/` manuel après chaque sync n'est plus nécessaire.
  Détails dans `tools/README.md`.
- **Circuit désert — garde-fou commercialisation** : `build.py` comporte désormais un
  commutateur explicite `DESERT_CIRCUIT_PUBLISHED` (= `False` par défaut, en tête de fichier).
  Tant qu'il reste à `False` : la page `/circuit-desert` n'est PAS générée dans un build de
  production (`LGA_PREVIEW` absent) et son CTA commercial dans l'univers 4 d'Expériences
  (teaser + prix + bouton vers la page) ne s'affiche pas non plus — testé (build sans
  `LGA_PREVIEW` : 117 pages contre 126 en préview, aucune occurrence de « circuit-desert » sur la
  page Expériences en production, capture visuelle confirmant l'enchaînement propre des sections
  sans trou ni lien mort). En préview (`LGA_PREVIEW=1`), page et CTA restent visibles à
  l'identique pour validation éditoriale — design et contenu de la page non modifiés. **Pour
  publier commercialement cette page sur OVH** : passer `DESERT_CIRCUIT_PUBLISHED = True` dans
  `build.py` (et dans la copie `tools/build-sources/build/build.py`) sur instruction explicite
  d'Othmane, puis relancer un build de production normal.

## Lot clos (01/12/2026, tag `v8-commercial-validated`)
Tous les points du cahier `COMMERCIAL_SPECIFICATIONS.md` (§1 à §9, §6 inclus) sont traités et
validés. Aucun point en cours ne reste ouvert dans ce lot. Les prochains lots (contenus
juridiques, confidentialité, avis clients, distinctions, derniers contenus éditoriaux) sont
préparés séparément par Othmane — ne pas les anticiper ici.

## Points de vigilance avant déploiement OVH
- **Circuit désert non commercialisé** : `DESERT_CIRCUIT_PUBLISHED = False` — la page et son CTA
  resteront absents de tout build de production tant que ce commutateur n'est pas levé (voir
  ci-dessus). Ne pas déployer sur OVH en s'attendant à y trouver cette page tant qu'elle n'a pas
  été explicitement validée commercialement.
- Calendrier précis basse/moyenne/haute saison : non communiqué (formulation qualitative
  utilisée en attendant, validée par Othmane pour le §1 ; s'applique aussi au §4/§6 — transferts
  — par cohérence, même texte source).
- Photographies complémentaires (hammam, bassin de fraîcheur, brushing, circuit désert) : en
  cours de sélection par Othmane — voir liste exacte ci-dessous, ne bloque pas le déploiement.
- Aspects juridiques du circuit désert (identité du prestataire contractuel) : explicitement
  renvoyés à un prochain lot — mention obligatoire déjà intégrée sur la page (§5), ne pas rédiger
  de garantie/agrément non confirmé. Sans objet tant que la page n'est pas commercialisée.
- Dépendances encore spécifiques à l'environnement de travail actuel (non refondues, documentées
  uniquement) : voir section dédiée ci-dessous.

## Photos manquantes / à fournir (§9 — recensement final)
Aucune de ces prestations n'a aujourd'hui de photo dédiée et authentique ; en attendant, les
emplacements provisoires ci-dessous réutilisent uniquement des photos réelles déjà présentes
ailleurs sur le site (jamais de photo inventée, générique ou récupérée chez un tiers) :
- **Hammam** (Bien-être) : carte texte uniquement (`.wb-card`), aucune image. Une photo réelle du
  hammam du riad permettrait d'illustrer la prestation.
- **Brushing** (Bien-être) : carte texte uniquement (`.wb-card`), aucune image. Idem — une photo
  réelle du service/espace beauté manque.
- **Bassin de fraîcheur** (Bien-être) : dispose déjà d'une photo réelle scrapée du site Wix
  (`/assets/media/a0420c_2914afb2862b46a68e9c98afb97b416e_mv2.jpg`) — à confirmer avec Othmane que
  cette photo représente bien le bassin actuel (renommage « piscine » → « bassin de fraîcheur »
  fait au §3, photo non changée).
- **Circuit désert** (page `/circuit-desert`, §5) : bannière réutilise `/assets/media/bo-tour.jpg`
  (photo médina déjà utilisée sur plusieurs autres pages) à défaut d'une photo dédiée au désert/
  Merzouga/dunes. Une photo réelle du circuit (dunes, bivouac, 4x4) manque.
- **Offres & Séjours** (page `/offres-et-sejours`, §7) : les 4 cartes réutilisent des photos
  réelles déjà existantes sur le site (suites Moulay Driss/Grenat, `bo-tour.jpg`, `bo-cuisine.jpg`)
  — aucune photo manquante bloquante ici, mais une photo par offre spécifiquement prise pour
  illustrer chaque séjour (ex. ambiance romantique pour l'Escapade à deux) serait plus fidèle à
  terme.
Ne bloque pas la livraison — à traiter dès que les photos seront fournies par Othmane.

## Dépendances spécifiques à l'environnement de travail actuel (documentation seule, aucune refonte)
Ce qui suit fonctionne dans l'environnement de travail utilisé pour produire ce lot, mais n'est
ni commité dans ce dépôt ni nécessaire à la reconstruction du site décrite dans `tools/README.md`
(build + déploiement). À recréer manuellement (ou à ignorer) dans un environnement différent :
- **Playwright** (QA visuelle uniquement — captures d'écran desktop/mobile/RTL, vérification du
  calculateur JS du circuit désert) : non listé dans `requirements.txt` car non nécessaire au
  build lui-même, seulement aux vérifications manuelles faites pendant ce lot. Absent, les
  pages se construisent et fonctionnent normalement ; seules les captures automatisées de QA ne
  sont pas reproductibles telles quelles.
- **Serveur HTTP local** (`python3 -m http.server`) : utilisé pour servir un build généré en
  local le temps des vérifications visuelles (Playwright ne peut pas lire `file://`). Aucune
  dépendance au-delà de la bibliothèque standard Python.
- **`git worktree`** : utilisé pour synchroniser la branche `preview-recette-v8` sans quitter le
  checkout principal (`redesign-grand-alcazar-v2`) de ce dépôt — évite d'avoir un second clone
  physique permanent. Méthode, pas un script : `git worktree add <chemin> preview-recette-v8`,
  synchronisation, commit, push, puis `git worktree remove <chemin> --force`. Reproductible dans
  n'importe quel clone de ce dépôt, aucune dépendance externe.
- **Accès réseau sortant** (proxy d'agent, résolution GitHub) : spécifique au bac à sable de
  l'environnement de travail actuel ; sans incidence sur le site lui-même, qui ne fait aucun
  appel réseau à la construction (build 100 % local, fichiers statiques).
Aucun de ces points ne nécessite de modification du pipeline de build : ils concernent
uniquement la manière dont ce lot a été vérifié et synchronisé dans cette session de travail.
