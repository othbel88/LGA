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

## En cours / à faire (dans cet ordre)
- [ ] **§6 — Transferts privés** : contenu déjà intégré dans l'univers 5 d'Expériences
  (aéroport 200 MAD, gare 100 MAD, rappel du privilège aller uniquement, CTA WhatsApp). Vérifier
  s'il faut aussi une page dédiée séparée ou si l'intégration dans Expériences suffit (cahier
  ambigu sur ce point — à confirmer si besoin, sinon considérer §6 comme satisfait par §4).
- [ ] **§10-§13 — Vérification ciblée + livraison** : 9 langues, RTL, hreflang/x-default, SEO/OG/
  structured data, sitemap (nouvelle page désert exclue du sitemap car noindex en préview — fait
  automatiquement), build + sync (attention à la suppression de `tools/` par `sync_generic.py` —
  `git checkout -- tools/` après chaque sync, puis **réappliquer toute modification de ce
  fichier de suivi après ce checkout, jamais avant** — piège rencontré deux fois dans ce lot :
  une modification de ce fichier faite avant le `checkout -- tools/` a été perdue à chaque fois,
  car ce checkout restaure tools/ depuis le dernier commit, écrasant toute modification non
  encore committée de ce fichier), copie des sources mises à jour dans
  `tools/build-sources/build/`, commit + push sur `redesign-grand-alcazar-v2`, sync unique vers
  `preview-recette-v8`, confirmation `main` inchangée, résumé final + SHAs + captures ciblées +
  liste photos manquantes + points bloquants.

## Points bloquants identifiés
- Calendrier précis basse/moyenne/haute saison : non communiqué (formulation qualitative
  utilisée en attendant, validée par Othmane pour le §1 ; s'applique aussi à présent au §4/§6
  — transferts — par cohérence, même texte source).
- Photographies complémentaires (hammam, bassin de fraîcheur, brushing, circuit désert) : en
  cours de sélection par Othmane — ne pas bloquer, utiliser emplacements provisoires + lister les
  manques en livraison finale.
- Aspects juridiques du circuit désert (identité du prestataire contractuel) : explicitement
  renvoyés à un prochain lot — mention obligatoire déjà intégrée sur la page (§5), ne pas rédiger
  de garantie/agrément non confirmé.
- §6 (Transferts privés) : ambiguïté sur « page dédiée » vs « contenu intégré dans Expériences »
  — actuellement traité comme intégré (univers 5) ; à confirmer si Othmane veut une page séparée.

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
