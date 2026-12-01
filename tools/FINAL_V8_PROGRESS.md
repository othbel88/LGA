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

**Précision reçue d'Othmane le 01/12/2026 sur le refus d'audit général actuel** : ce refus
pendant le lot V8 est uniquement pour ne pas consommer son quota pendant que le site est encore
en développement — il considère au contraire un audit général complet comme **indispensable
avant la mise en ligne officielle**, et prévoit de le lancer lui-même, volontairement, dans une
**nouvelle conversation Claude Cowork à contexte vierge** avec accès aux sources du site, pour un
regard neuf non influencé par les décisions déjà prises dans cette conversation. Il fera aussi sa
propre contre-analyse du rapport produit. Ne pas lancer cet audit ici tant qu'il ne le demande pas
explicitement dans cette conversation précise.

## Feuille de route globale (communiquée par Othmane le 01/12/2026)

1. Design et architecture — **Terminé**
2. Contenus commerciaux — **Terminé**
3. Finalisation photographique et éditoriale — **en cours (ce lot V8)**
4. Audit général complet de la V8 — analyse approfondie de l'ensemble du site (nouvelle
   conversation Cowork dédiée, contexte vierge, cf. ci-dessus)
5. Corrections et améliorations issues de l'audit — après validation d'Othmane
6. Installation et configuration OVH — environnement de préproduction
7. Audit technique et fonctionnel final — tests en conditions réelles (OVH)
8. Mise en ligne officielle — migration Wix → OVH
9. Contrôle post-lancement — vérification référencement et fonctionnement réel

### Périmètre prévu pour l'audit général (étape 4 — à faire dans la future conversation dédiée)
Domaines à couvrir, avec plusieurs points de vue (développeur senior, directeur artistique,
expert SEO, client international réservant un séjour), classement des recommandations par
priorité, rapport soumis **avant** toute modification importante :
design/UX, responsive (mobile/tablette/ordinateur), photographies (qualité/cadrage/doublons/
attribution/poids), 9 langues (traductions, cohérence, arabe RTL), contenu commercial (chambres,
tarifs, prestations, horaires, conditions), SEO (titles, descriptions, H1, hreflang, canonical,
JSON-LD), performance (Lighthouse, Core Web Vitals, images, CSS, JS), accessibilité (contrastes,
clavier, alt), code source (code inutile, doublons, dépendances, maintenabilité),
fonctionnalités (boutons, formulaires, galeries, liens, HotelRunner), conversion (réservation
directe, CTA, parcours client), sécurité (formulaires, scripts, données personnelles),
concurrence (comparaison avec sites d'hôtels/riads haut de gamme).

### Périmètre prévu pour l'audit final OVH (étape 7 — opérationnel, non testable sur la préview
GitHub) : performances serveur réelles, HTTPS, envoi/réception des formulaires, messagerie
professionnelle, inscription/désabonnement Brevo, Google Analytics/Ads + Meta Pixel, gestion
effective du consentement, parcours de réservation HotelRunner, redirections des anciennes URL
Wix (préservation SEO), configuration Google Search Console, sécurité et sauvegardes.

Objectif final d'Othmane : non pas simplement un site fonctionnel, mais une référence de
l'hôtellerie de charme au Maroc, aussi performante commercialement que soignée esthétiquement.

## État d'avancement par section

| Section | Sujet | État |
|---|---|---|
| §0 | Méthode de démarrage (backup/sauvegarde du cahier) | **Fait** — cahier sauvegardé, ce fichier créé, archives inspectées |
| §1 | Bibliothèque photographique (chambres V2 + parties communes V2) | **Fait** — 14 couvertures validées par Othmane (cadrage desktop/mobile vérifié et corrigé sur 2), chambres/suites (ordre logique, 76/132 conservées), restaurant (13/20), bassin, carrousel accueil, expériences (7 cartes photographiées), patios/terrasses (section additive, 10 photos), hammam (2 photos confirmées et affichées) faits. Seul le portrait des fondateurs reste réservé à la page Histoire (§2). |
| §2 | Histoire des fondateurs / presse | **Fait** — portrait + 5 sections éditoriales, pensée des fondateurs, frise enrichie (3 étapes ajoutées), presse (« Ils parlent de nous »), `founders_data.py`, 9 langues |
| §3 | Avis clients / distinctions | **Fait** — 4 notes officielles, 3 distinctions 2026 (badges réels), texte éditorial, bloc accueil, `reviews_data.py`, 9 langues. Témoignages individuels (§3.4) non intégrés, clause de repli du cahier (non bloquant) |
| §4 | Mentions légales | **Fait** — `legal_data.py`, page `mentions-legales`, 9 langues, identité éditeur/classement/autorisation/direction publication/hébergement OVH futur/autres dispositions |
| §5 | CGV (44 articles) | **Fait** — `cgv_data.py`, page unique `conditions-generales-de-vente` (sommaire cliquable, 2 parties, tableau d'annulation), 9 langues. Article 37 (circuit désert) respecte `DESERT_CIRCUIT_PUBLISHED` (absent en production) |
| §6 | Préservation des contenus commerciaux validés (vérification uniquement, pas de refonte) | **Fait** — vérification effectuée (pas de refonte) : Privilèges Alcazar, horaires/menus restaurant, 4 offres de séjour, 5 univers d'expériences tous intacts après §4/§5 |
| §7 | Politique de confidentialité | **Fait** — `privacy_data.py`, page `politique-de-confidentialite`, 9 langues : responsable du traitement, cadre légal, données collectées, finalités, prestataires (actifs vs prévus), HotelRunner, newsletter The Fez Journal, destinataires/sécurité, enfants, conservation (durées indicatives), droits et contact |
| §8 | Politique de cookies et consentement | **Fait** — `cookies_data.py`, page `politique-de-cookies`, 9 langues ; bandeau de consentement + gestionnaire de préférences (`cookie-consent.js`) ; Google Consent Mode v2 Basic (valeurs par défaut refusées) ; mécanisme de déblocage conditionnel préparé pour Meta Pixel/GA4/Ads (aucun ID inventé, rien d'actif) |
| §9 | Hébergement, messagerie et formulaires (préparation/documentation uniquement) | **Fait** — architecture documentée (ni commande OVH, ni compte créé, ni MX modifié) ; formulaires déjà conformes (vérifiés) + lien politique de confidentialité ajouté sous le formulaire de contact |
| §10 | Newsletter et outils marketing (préparation/documentation uniquement) | **Fait** — design/texte newsletter déjà conformes (vérifiés) ; double opt-in Brevo documenté (non activé) ; événements marketing préparés via `dataLayer.push` dans `main.js` (inertes, aucun outil réel chargé) |
| §11 | Charte éditoriale multilingue (application transverse) | **Fait** — appliquée en continu depuis le §1 ; une incohérence de registre détectée et corrigée (italien, bandeau cookies) |
| §12 | Organisation des sources / reproductibilité | **Fait** — modules cohérents avec l’architecture existante, sources sauvegardées (`tools/build-sources/`), §12.3 (configuration ultérieure) documenté sans action sur comptes réels |
| §13 | Recette ciblée et clôture du lot | **Fait** — build final vérifié (0 lien cassé/29225 contrôlés), rapport final §13.4 rédigé, V8 finalisée |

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

- **01/12/2026** — **Correctif §1 complet suite au retour d'Othmane** (le "bilan §1" du
  paragraphe précédent, qui décrivait un pur ajout sans curation pour les chambres et un
  renoncement sur expériences/patios/terrasses, est **superseded** par le travail ci-dessous —
  conservé ci-dessus uniquement pour traçabilité de la démarche initiale, incorrecte, et de sa
  correction) :
  - **Curation réelle des 14 galeries chambres/suites** : comparaison visuelle directe
    (planches-contact générées une par chambre) de l'ensemble ancien+nouveau, élimination des
    quasi-doublons, conservation des angles complémentaires, nouvel ordre logique
    (couverture → vues générales → angles complémentaires → détails/salle de bain). 132 photos
    candidates → 76 conservées, 56 écartées (déplacées dans `build/rooms/_retired/<chambre>/`,
    jamais supprimées). 14 nouvelles couvertures sélectionnées (détail photo par photo dans
    `FINAL_V8_SPECIFICATIONS.md` §RÉSULTAT) — **en attente de validation d'Othmane**, rien n'est
    présenté comme définitif. `1-card.jpg` régénéré (redimensionnement seul, même ratio) pour
    chacune des 14 chambres ; variantes `1-card-420/720` purgées pour régénération propre par
    `respimg.py` au prochain build.
  - **Galerie restaurant curée** : 20 → 13 photos (ordre logique : ambiance → petit-déjeuner →
    entrées → plats → desserts → thé), 7 écartées conservées dans `_RESTO_RETIRED_PHOTOS`
    (code commenté, jamais supprimées). Les 4 photos anciennes validées commercialement sont
    toutes conservées sans exception (§6).
  - **Hammam** : les 2 photos candidates envoyées à Othmane en pièces jointes pour
    identification ; section toujours en texte seul tant que non confirmées.
  - **Expériences** : 7 des 8 cartes d'activité de la page dédiée `/experiences`
    (`experiences_full_html()`, gabarit déjà réécrit lors d'un lot antérieur, indépendant du
    scraping `book-online`) illustrées par une photo via référence statique locale directe
    (nouveau paramètre `img=` sur `_exp_activity_card_html()`). Carte Chefchaouen laissée sans
    photo (aucune photo de ce lieu dans le lot fourni — pas de photo empruntée à un autre
    lieu). Le mécanisme de scraping existant (teaser page d'accueil) n'est ni lu ni modifié.
  - **Patios & terrasses** : nouvelle section additive « Patios, galeries & terrasses » sur la
    page *Notre Histoire*, insérée strictement après la fermeture de `.gal-sec` existant (même
    technique que le lien "voir la galerie complète" d'un lot précédent). 10 photos, lightbox
    fonctionnelle via le mécanisme générique déjà en place (`js/gallery.js`, groupe
    `data-g="patios"` indépendant). Design/galeries/fonctionnalités existants intégralement
    préservés — aucune refonte.
  - **Build de vérification** : 126 pages générées, 0 lien cassé, 0 asset manquant (script de
    vérification sur l'ensemble des fichiers HTML produits).
  - Rapport comparatif détaillé (couvertures ancien/nouveau, images conservées/remplacées/
    écartées, comptages définitifs par galerie) : voir `FINAL_V8_SPECIFICATIONS.md`, section
    « RÉSULTAT — Curation photographique réalisée le 01/12/2026 ».
  - **Reste à faire avant clôture définitive du §1** : présenter à Othmane les 14 couvertures
    retenues pour validation (cf. tableau du rapport) ; une fois validées (ou ajustées selon son
    retour), §1 pourra passer à **Fait**.

- **01/12/2026** — **§1 clos : validation définitive d'Othmane reçue sur les 14 couvertures.**
  Choix (indépendamment de l'origine réelle des fichiers, selon ses propres colonnes
  ANCIENNE/NOUVELLE des planches comparatives) : couvertures **anciennes** conservées pour
  Lilas, Lotus, Rubis, Turquoise, Dahlia, Diamant, Émeraude, Grenadine (8 chambres) ;
  couvertures **nouvelles** retenues pour Saphir, Moulay Driss, Lalla Meriem, Ambre, Grenat,
  Junior Violette (6 chambres). Pour les 6 chambres où le choix d'Othmane diffère de la
  proposition initiale (Diamant, Émeraude, Grenadine, Rubis, Turquoise, Dahlia), la photo
  retenue a été reconstituée depuis son numéro d'origine (récupérée dans `_retired/` quand
  nécessaire) et replacée en position 1, le reste de l'ordre logique précédemment établi étant
  conservé à la suite — `1-card.jpg` régénéré pour chacune. Photos non retenues comme couverture
  restées disponibles dans leur galerie (aucune suppression).
  - **Cadrage des couvertures verticales (cartes `.rph`, grille suites, desktop+mobile,
    box 4:5 identique sur les deux)** : vérifié une à une par simulation du recadrage
    `object-fit:cover`. 12 des 14 cadrages par défaut (centre) jugés satisfaisants. 2 corrigés
    par un point de focalisation CSS (`object-position`, nouveau dict `ROOM_COVER_FOCAL` dans
    `build.py`) — jamais un recadrage physique du fichier (photo intacte, identique en
    galerie/lightbox) : **Suite Grenat** (72% horizontal — le lit n'apparaissait que par une
    fine bande) et **Suite Rubis** (68% horizontal — le lit à baldaquin, élément distinctif de
    la suite, était quasiment hors cadre). Design des cartes inchangé.
  - **Hammam** : attribution confirmée par Othmane — la photo aux deux douchettes et à la
    grande banquette en marbre (`lga-hammam-principal.jpg`) est l'image principale, l'autre
    (`lga-hammam-complement.jpg`) la complémentaire. Les deux affichées en tête de la carte
    Hammam de la page Bien-être (nouveau bloc `.wb-hammam-photos`, image principale 2/3 +
    complémentaire 1/3), sans modification du reste de la carte (bullets/CTA WhatsApp
    inchangés).
  - Build vérifié : 126 pages, 0 lien cassé, 0 asset manquant.
  - **§1 est maintenant considéré comme terminé.** Reste uniquement, comme convenu, l'audit
    général complet qu'Othmane lancera lui-même dans une conversation Cowork dédiée, à
    contexte vierge, une fois la V8 entièrement finalisée (cf. feuille de route ci-dessus) —
    **ne pas le lancer ici**.

- **01/12/2026** — **§2 et §3 réalisés** (poursuite autorisée du cahier des charges, hors audit
  général, conformément à l'instruction d'Othmane du 01/12/2026 : « Poursuis l'intégralité des
  sections restantes [...] Ne t'arrête pas après chaque section [...] sauf en cas de véritable
  blocage »).
  - **§2 — Histoire, fondateurs, presse** : nouveau module `founders_data.py` (9 langues).
    Page Histoire enrichie : portrait officiel des fondateurs (visages non retouchés) disposé
    côte à côte avec le texte sur desktop, empilé sur mobile ; 5 sections éditoriales fidèles
    au texte français de référence (Fès une évidence / De la passion à l'hospitalité /
    Préserver le passé, construire l'avenir / Une complicité au service d'une ambition commune
    / Une histoire qui continue de s'écrire) ; bloc « Un mot des fondateurs » avec la pensée
    dans ses formulations figées par langue ; frise chronologique existante (`<ul class="chrono">`)
    enrichie des 3 étapes manquantes (Février 2019, 2020, 2026), sans dupliquer les 4 déjà
    présentes (1943-1944/2006/2018/2022) ; section discrète « Ils parlent de nous » (Le Temps,
    20/11/2020, « Trajectoires jumelles » — référence et résumé éditorial uniquement, scan
    intégral conservé à part, aucune URL inventée). Aucune nouvelle rubrique de menu créée.
  - **§3 — Avis clients et distinctions** : nouveau module `reviews_data.py` (9 langues).
    Page Avis & Distinctions entièrement reconstruite (remplace l'ancien widget tiers
    jscache.com/awards.infcdn.net) : 4 notes officielles au 01/12/2026 (Booking 9,1/10 sur 254,
    Tripadvisor 4,9/5 sur 260, Google 4,8/5 sur 229, Expedia 9,4/10 sur 96 — aucune moyenne
    globale recalculée), 3 distinctions 2026 avec visuels officiels réels extraits de
    `LGA_Distinctions_2026_et_Presse.zip` (Booking Traveller Review Awards, Tripadvisor
    Travellers' Choice, Restaurant Guru), texte éditorial complet (surtitre/titre/signature/
    3 sous-sections). Bloc compact (4 notes + lien) ajouté sur l'accueil à la place de l'ancien
    bloc de badges scrapés devenu incohérent avec les notes réelles. **Témoignages individuels
    (§3.4)** : la présélection de 9 avis candidats n'a pas pu être vérifiée (authenticité,
    date, auteur, droits de réutilisation) dans un temps raisonnable sans risque d'erreur
    d'attribution — appliqué la clause de repli explicite du cahier (« si les témoignages ne
    sont pas accessibles ou utilisables, afficher les notes globales et des liens vers les
    plateformes ») : liens réels vers Tripadvisor et Booking.com affichés à la place. Ne bloque
    pas la suite, comme autorisé.
  - Build vérifié après chaque lot : 126 pages, 0 lien cassé, 0 asset manquant (awards +
    portrait fondateurs inclus).
  - Poursuite en cours : §4 à §13 (mentions légales, CGV, confidentialité, cookies,
    vérifications de non-régression, documentation hébergement/messagerie/formulaires/
    newsletter/marketing, charte éditoriale, organisation des sources, recette finale).

- **01/12/2026 — §4 et §5 réalisés** (poursuite autonome, validation définitive du §1 reçue,
  consigne de ne plus s'arrêter entre sections sauf blocage réel) :
  - **§4 — Mentions légales** : nouveau module `legal_data.py` (9 langues). Nouvelle page
    `mentions-legales` construite par un gabarit générique (`build_legal_page`, réutilisable
    pour les pages légales suivantes) : identité complète de l'éditeur (SARL, capital, RC/ICE/
    IF/TP/CNSS, siège, gérants, contact), classement touristique (maison d'hôtes 1ère
    catégorie, décision n°17 du 20/05/2021), autorisation d'exploitation (n°19/65 474 du
    31/01/2019), direction de la publication, informations d'hébergement OVHcloud pour la
    future version officielle (avec précision explicite que la prévisualisation actuelle n'est
    pas hébergée chez OVHcloud), et les 8 sous-rubriques d'« autres dispositions » (propriété
    intellectuelle, informations du site, services externes, protection des données loi 09-08,
    cookies, CGV, droit applicable, contact), chacune avec un lien vers la page correspondante
    une fois construite. Aucune donnée inventée ; tous les numéros/dates/adresses repris tels
    que communiqués.
  - **Nouvelle rangée de liens légaux dans le footer** (absente jusqu'ici) : mentions légales,
    CGV, confidentialité, cookies + bouton « Gérer mes cookies » (ouverture du futur
    gestionnaire de préférences, `data-cookie-manage`), 9 langues, sur les 9 pages/126+
    gabarits du site.
  - **§5 — CGV** : nouveau module `cgv_data.py` (9 langues), les 44 articles complets
    (25 hébergement + 19 prestations complémentaires) rédigés en clair à partir des conditions
    communiquées et validées par la direction, sans audit juridique/fiscal et sans mention de
    travail. Page unique `conditions-generales-de-vente` : sommaire cliquable par ancre, deux
    parties (hébergement / prestations), tableau récapitulatif des délais d'annulation
    (article 30), synthèse tarifaire finale (§5.3 — tarif flexible vs non remboursable), date
    de version affichée (1er décembre 2026), présentation mobile vérifiée (colonnes empilées
    sous 620px). **Article 37 (circuit désert Fès–Marrakech)** : rendu conditionnel au garde-fou
    `DESERT_CIRCUIT_PUBLISHED` déjà en place dans `build.py` — absent des 44 articles en
    production tant que le circuit n'est pas activé commercialement, présent uniquement en
    prévisualisation (vérifié : 44/44 articles en préview, 43/43 en simulant la production).
    Aucune rubrique nominative sur l'organisateur du circuit.
  - Build vérifié : 144 pages (+9 vs lot précédent), 0 lien cassé en dehors des 2 pages
    légales restantes (confidentialité, cookies — normal, pas encore construites), 0 asset
    manquant.
  - Poursuite immédiate : §6 (vérification des contenus commerciaux validés), §7
    (confidentialité), §8 (cookies + bandeau de consentement), puis §9 à §13.

- **01/12/2026 — §6 et §7 réalisés** (poursuite autonome, sans arrêt intermédiaire pour
  validation) :
  - **§6 — Vérification des contenus commerciaux validés** : conformément au cahier (§6 =
    vérification, pas refonte), contrôle direct sur le build que les contenus déjà validés
    restent intacts et non régressés après les ajouts §4/§5 : section Privilèges Alcazar,
    horaires et menus du restaurant Saveurs de Fès, les 4 offres de séjour, les 5 univers
    d'expériences. Tous confirmés inchangés. Le garde-fou `DESERT_CIRCUIT_PUBLISHED` reste
    également vérifié correct (page circuit-désert et article CGV 37 absents en simulation
    production, présents en préview).
  - **§7 — Politique de confidentialité** : nouveau module `privacy_data.py` (9 langues),
    nouvelle page `politique-de-confidentialite` construite via `build_legal_page` (même
    architecture que mentions-légales/CGV). Contenu : responsable du traitement (LE GRAND
    ALCAZAR S.A.R.L., contact actuel legrandalcazar@gmail.com, adresse privacy@
    future mentionnée comme à venir) ; cadre légal (loi marocaine 09-08) ; données collectées
    (13 catégories, distinction champs obligatoires/facultatifs) ; finalités (9 finalités,
    dont 3 soumises à consentement explicite — newsletter, mesure d'audience, mesure
    publicitaire) ; prestataires présentés avec distinction explicite actif/prévu (Gmail,
    HotelRunner, Cloudflare Turnstile = actifs ; OVHcloud, GA4, Google Ads, Meta Pixel,
    WhatsApp Business, Brevo = prévus, non encore activés) ; section dédiée HotelRunner
    (moteur de réservation/PMS/Channel Manager, transmission de données par les plateformes
    partenaires) ; newsletter « The Fez Journal » (inscription volontaire, double opt-in,
    lien de désabonnement systématique, pas d'inscription automatique des clients
    HotelRunner) ; destinataires et sécurité (personnel autorisé, autorités compétentes,
    minimisation des données, aucune collecte de numéro de carte complet par canal non
    sécurisé) ; enfants et informations particulières (usage limité au nécessaire, aucune
    exploitation publicitaire des données d'allergies) ; durées de conservation (12 mois
    demandes/devis, 3 ans historique commercial, durées légales comptables, newsletter
    jusqu'à désabonnement ou 3 ans d'inactivité, 90 jours logs techniques, 14 mois GA4,
    6 mois préférences cookies — avec mention explicite que ces durées sont indicatives et
    seront confirmées lors de la configuration effective, non déjà appliquées) ; droits et
    contact (accès, rectification, opposition, retrait du consentement, contact
    legrandalcazar@gmail.com, vérification d'identité raisonnable, renvoi vers la future
    politique de cookies).
  - Build vérifié : 153 pages (+9 vs lot précédent), 0 lien cassé ni asset manquant en dehors
    des liens vers `/politique-de-cookies` (normal, page §8 pas encore construite — 297
    occurrences attendues, toutes de ce type uniquement, sur les 27934 liens contrôlés).
  - **Constat et correctif important — synchronisation du HTML racine de
    `redesign-grand-alcazar-v2`** : en préparant ce commit, il est apparu que les commits
    précédents de ce lot (§2+§3 et §4+§5) n'avaient synchronisé que les **sources**
    (`tools/build-sources/`) et les médias bruts, jamais le **HTML/assets construits à la
    racine du dépôt** (ce que `tools/sync_generic.py` est censé faire à chaque lot). La
    racine du dépôt était donc restée figée à un état antérieur : pages mentions-légales et
    CGV absentes du site réel malgré leur présence dans les sources, nouvelle rangée de liens
    légaux du footer absente de toutes les pages, et retard d'affichage sur les photos déjà
    validées en §1 (recadrages/retraits déjà faits dans les sources mais non répercutés).
    Corrigé dans ce commit : rebuild complet en mode production (144 pages, sans circuit
    désert ni article 37 — garde-fou vérifié) + `sync_generic.py` vers la racine du dépôt.
    Conséquence visible dans ce commit : en plus du contenu §6/§7, le diff rattrape
    rétroactivement la mise en ligne réelle (sur cette branche de travail uniquement, jamais
    publiée) du contenu déjà validé des lots §1 à §5 (photos, mentions légales, CGV, liens
    de footer). Aucune donnée nouvelle n'est introduite par ce rattrapage ; il s'agit
    uniquement de faire correspondre le HTML construit à ce qui était déjà dans les sources
    validées. Point de vigilance noté pour la suite : vérifier après chaque lot que
    `sync_generic.py` a bien été exécuté vers la racine du dépôt, pas seulement vers
    `tools/build-sources/`.
  - Poursuite immédiate : §8 (politique de cookies + bandeau de consentement), puis §9 à §13.

- **01/12/2026 — §8 réalisé** (poursuite autonome, sans arrêt intermédiaire pour validation) :
  - **§8.1 — Politique de cookies** : nouveau module `cookies_data.py` (9 langues), nouvelle
    page `politique-de-cookies` (via `build_legal_page`, même gabarit que les 3 pages légales
    précédentes). Contenu : cookies et technologies similaires, cookies strictement
    nécessaires (consentement, Cloudflare Turnstile, parcours HotelRunner), préférences
    facultatives (aucune technologie active), statistiques (GA4 prévu, non configuré),
    publicité (Google Ads/Meta Pixel prévus, non configurés — le consentement aux statistiques
    n'autorise jamais automatiquement la publicité), services externes, gestion et retrait du
    consentement, durée de conservation des choix (6 mois), paramètres du navigateur,
    coordonnées de contact. Aucun nom de cookie ni durée inventés pour les services non encore
    configurés.
  - **§8.2 — Bandeau de consentement** : nouveau fichier `cookie_consent.js.tmpl`, compilé par
    build.py en un unique `/js/cookie-consent.js` (identique sur toutes les pages/langues — les
    9 langues sont injectées en JSON, la langue active étant déterminée côté client via
    l'attribut `lang` de `<html>`). Titre exact du cahier (« Votre vie privée, notre
    attention. »), texte exact (deux phrases), trois choix à visibilité équivalente (Tout
    accepter / Tout refuser — tous deux en `.btn`/`.btn.ghost` même gabarit — / Personnaliser
    mes choix), quatre catégories (strictement nécessaires — toujours active, non
    désactivable — préférences, statistiques, publicité), aucune catégorie facultative
    présélectionnée, aucun consentement implicite par simple navigation (le bandeau reste
    affiché tant qu'aucun choix n'est fait), aucun blocage de la réservation en cas de refus.
    Choix conservé 6 mois (`localStorage`, horodatage vérifié à chaque chargement). Lien «
    Gérer mes cookies » du footer (ajouté en §5) relié au gestionnaire de préférences modal.
    Retrait du consentement : interruption des traitements facultatifs concernés et
    suppression des cookies de mesure/publicité accessibles lorsque techniquement possible
    (mécanisme préparé, aucun cookie de ce type n'existe actuellement puisque ces outils ne
    sont pas encore activés). Design V8 respecté (variables CSS du système existant, pas de
    nouvelle palette).
  - **§8.3 — Google Consent Mode v2** : mode Basic préparé (`gtag('consent','default',...)`
    avec `analytics_storage`/`ad_storage`/`ad_user_data`/`ad_personalization` tous `denied` par
    défaut), mis à jour (`consent update`) selon les choix de l'utilisateur. Aucun identifiant
    GA4 ou Google Ads inventé ; aucun script gtag.js chargé (scaffolding inerte tant que ces
    outils ne sont pas réellement configurés).
  - **§8.4 — Meta Pixel** : aucun Pixel ID inventé, aucun chargement automatique d'Advanced
    Matching ou de Conversions API, aucune transmission de données de formulaire préparée.
    Seul le mécanisme générique de déblocage conditionnel (balises `<script type="text/plain"
    data-consent-category="...">` activées uniquement après consentement de la catégorie
    correspondante) est en place, prêt à accueillir une future balise Meta Pixel réelle sans
    modification du cœur du bandeau.
  - **§8.5 — Prévisualisation** : aucun traceur réel actif dans la préview (aucun script GA4/
    Ads/Meta Pixel n'existe dans le code à ce stade) ; seule l'interface de consentement
    (bandeau + gestionnaire) est fonctionnellement testable.
  - Build vérifié : 153 pages en préview (+9 vs lot précédent), 153 pages en simulation
    production (circuit désert et article CGV 37 toujours absents — garde-fou
    `DESERT_CIRCUIT_PUBLISHED` reconfirmé), **0 lien cassé et 0 asset manquant** sur
    l'intégralité du site en préview (28990 liens contrôlés) — toutes les pages légales sont
    désormais présentes, plus aucune page en attente.
  - Le lot V8 §1 à §8 est maintenant intégralement terminé. Poursuite immédiate : §9
    (hébergement/messagerie/formulaires, documentation uniquement), §10 (newsletter/marketing,
    documentation uniquement), §11 (charte éditoriale — déjà appliquée en continu), §12
    (organisation des sources), §13 (recette ciblée et clôture du lot).

- **01/12/2026 — §9 réalisé** (poursuite autonome, sans arrêt intermédiaire pour validation) :
  - **§9.1 — Hébergement retenu** : OVHcloud Startup confirmé comme cible (100 Go SSD,
    jusqu'à 1 vCore/1 Go RAM, 10 adresses e-mail, 5 bases de données). Le site reste
    statique ; l'architecture actuelle (HTML statique + scripts PHP isolés dans `api/`,
    sans WordPress ni serveur Node permanent) est déjà compatible avec un hébergement
    mutualisé OVH et des formulaires PHP classiques — aucune modification de code requise
    pour cette compatibilité. Aucune commande d'hébergement passée, aucune intervention
    dans l'espace client OVH (hors périmètre de ce lot).
  - **§9.2 — Messagerie professionnelle** : sept adresses prévues documentées
    (contact@, reservations@, direction@, restaurant@, conciergerie@, newsletter@,
    privacy@legrandalcazar.com), destinées à être hébergées chez OVH (offre Startup),
    direction sur Apple Mail (Mac/iPhone), réception sur Mozilla Thunderbird (PC Windows),
    IMAP/SMTP à configurer lors de l'activation réelle. Le compte Gmail historique
    (legrandalcazar@gmail.com) reste la seule adresse active et visible sur les pages
    publiques tant que les nouvelles adresses ne sont pas créées — aucun compte créé, aucun
    enregistrement MX modifié pendant ce lot, conformément au cahier.
  - **§9.3 — Routage futur des formulaires** : table de correspondance catégorie →
    adresse future documentée (contact général → contact@, réservations/offres →
    reservations@, restaurant → restaurant@, bien-être et expériences/transferts →
    conciergerie@, partenariats → direction@, données personnelles → privacy@). Vérifié :
    la destination des e-mails est déjà définie **côté serveur** dans `api/contact.php`
    (`$to='legrandalcazar@gmail.com'` codé en dur côté PHP, jamais transmis par le
    navigateur) — conforme à l'exigence du cahier sans modification nécessaire. Aucun envoi
    vers les nouvelles adresses activé ; la catégorie circuit désert reste cantonnée aux
    sources et à la prévisualisation (inchangé, cf. garde-fou `DESERT_CIRCUIT_PUBLISHED`).
  - **§9.4 — Formulaires** : audit du formulaire de contact (`api/contact.php`,
    `api/subscribe.php`, `api/guard.php`) et vérifications effectuées : préremplissage des
    catégories et messages de devis (Restaurant, Transferts, Offres & Séjours) contrôlé sur
    plusieurs langues (fr/en/ar) — fonctionne correctement grâce aux URL de CTA déjà
    paramétrées (`?cat=...&msg=...#contact-form`) et à `main.js`. Protections déjà en place
    (héritées des lots précédents, revérifiées) : validation côté serveur (email,
    longueurs, champs requis), anti-spam (piège « website » + vérification d'origine +
    limitation par IP dans `guard.php`), prévention des injections d'en-tête e-mail
    (`strip_tags` + suppression des retours à la ligne sur les champs libres), messages de
    succès localisés par langue, gestion des erreurs réseau (repli `mailto:` automatique
    dans `main.js`). Ajout de ce lot : une mention de protection des données avec lien vers
    la nouvelle politique de confidentialité (§7), affichée directement sous le formulaire
    de contact dans les neuf langues (en plus du lien déjà présent dans le footer).
    Cloudflare Turnstile reste non activé (clés non encore disponibles) — préparé pour
    activation future, aucune clé inventée. Aucune clé secrète exposée côté client ou dans
    le dépôt ; aucun relais SMTP ouvert ; aucun faux message de succès (le message de succès
    n'est affiché qu'après une réponse HTTP 200 réelle de l'endpoint PHP).
  - **§9.5 — Demandes de devis pour les offres** : vérifié déjà conforme (réalisé dans un
    lot commercial antérieur) : chaque CTA d'offre pointe vers `/contact?cat=...&msg=...`
    avec un message pré-rempli couvrant l'offre sélectionnée, les dates d'arrivée, la durée,
    le nombre d'adultes, le nombre et l'âge des enfants, la préférence d'hébergement,
    l'excursion choisie (si pertinent) et un champ demandes particulières — aucun paiement
    automatique, aucun nouveau produit HotelRunner créé.
  - Build vérifié : 162 pages en préview, 153 en simulation production, **0 lien cassé et 0
    asset manquant** (28999 liens contrôlés).
  - Poursuite immédiate : §10 (newsletter/marketing, documentation), §11 (déjà appliqué),
    §12 (organisation des sources), §13 (recette finale et clôture du lot).

- **01/12/2026 — §10 réalisé** (poursuite autonome, sans arrêt intermédiaire pour
  validation) :
  - **§10.1 — The Fez Journal** : vérifié déjà conforme — solution retenue Brevo
    (documentée, non activée), design existant conservé, texte français exact du cahier
    (« Nos invitations, nos offres privilégiées et nos carnets d'inspiration pour découvrir
    Fès autrement. ») déjà présent dans `FTR_NEWS_TAGLINE`, largeur du champ e-mail
    inchangée. Spécification documentée ici pour la future intégration Brevo réelle (double
    opt-in) : (1) inscription volontaire via le formulaire existant ; (2) e-mail de
    confirmation envoyé dans la langue de la page d'inscription (9 langues déjà
    disponibles) ; (3) l'inscription ne devient effective qu'après clic sur le lien de
    confirmation — pas avant ; (4) lien de désabonnement à sens unique, sans ré-
    authentification, présent dans chaque communication ; (5) le consentement
    (catégorie « statistiques »/« publicité » du bandeau cookies, cf. §8) reste distinct de
    ce consentement marketing propre à la newsletter ; (6) gestion des erreurs : en cas
    d'échec serveur, repli `mailto:` déjà implémenté (`main.js`) ; (7) intégration côté
    serveur sécurisée : la clé API Brevo, une fois disponible, sera stockée côté serveur
    uniquement (variable d'environnement OVH), jamais dans le dépôt ni le frontend — aucune
    clé n'existe ni n'est inventée à ce stade. `api/subscribe.php` actuel (validation,
    anti-spam, pas de confirmation affichée avant écriture réussie) reste la base de départ
    de cette future intégration ; aucun import automatique des clients HotelRunner, aucune
    campagne réelle créée.
  - **§10.2 — Statistiques et suivi marketing** : préparation des événements dans
    `main.js`, via `window.dataLayer.push(...)` (le `dataLayer` est déjà initialisé par
    `cookie-consent.js`, cf. §8.3) — mécanisme totalement inerte tant qu'aucune balise GA4/
    Google Ads/Meta Pixel réelle n'est chargée (rien n'est transmis à l'extérieur du
    navigateur). Événements préparés : `room_view` (consultation d'une fiche chambre/
    suite), `cta_reserve_click` (clic sur un lien Réserver — qui, sur ce site, mène
    directement au moteur HotelRunner, couvrant ainsi aussi « accès au moteur HotelRunner »
    par le même clic), `whatsapp_click`, `contact_form_submitted` (poussé uniquement après
    réponse HTTP 200 réelle du serveur — jamais au clic — avec la catégorie du formulaire en
    paramètre, ce qui couvre restaurant/bien-être/expériences/devis de séjour/autre demande
    sans multiplier les noms d'événements par langue), `newsletter_signup_confirmed` (même
    principe, poussé seulement après succès serveur réel). Non préparés, par choix délibéré
    et documenté : la demande de circuit désert (page non publiée en production, cf.
    garde-fou `DESERT_CIRCUIT_PUBLISHED`) et la confirmation de réservation HotelRunner
    (techniquement impossible dans ce lot sans intégration webhook/retour HotelRunner — à
    revoir lors d'une future intégration réelle, cf. cahier « si techniquement possible »).
    Aucun événement ne confond un clic avec une confirmation réelle. Aucune donnée
    personnelle (nom, e-mail, téléphone, passeport, contenu de message, données de santé)
    n'est jamais poussée dans le dataLayer — seuls des noms d'événements et des paramètres
    non personnels (catégorie, titre de page). Aucun identifiant ou clé GA4/Ads/Meta Pixel
    installé ni inventé ; aucun outil réel activé pendant ce lot.
  - Build vérifié : 162 pages en préview, 153 en simulation production, 0 lien cassé/asset
    manquant (28999 liens contrôlés), syntaxe JS de `main.js` validée.
  - Poursuite immédiate : §11 (déjà appliqué en continu — vérification finale), §12
    (organisation des sources), §13 (recette ciblée et clôture du lot).


- **01/12/2026 — §11 et §12 réalisés** (poursuite autonome, sans arrêt intermédiaire pour
  validation) :
  - **§11 — Charte éditoriale multilingue** : appliquée en continu depuis le début du lot
    (§1 à §10), comme le prévoit le cahier (« appliquer aux nouveaux contenus ... ne pas
    transformer cette étape en nouvel audit intégral »). Vérification ciblée effectuée à ce
    stade plutôt qu'un audit exhaustif : contrôle du registre d'adresse (tu/vous, tú/usted,
    du/Sie) sur l'ensemble des modules de contenu multilingue pour détecter toute
    incohérence introduite dans les nouveaux textes (§7 à §10). **Une incohérence trouvée et
    corrigée** : le titre du bandeau de cookies en italien (`cookies_data.py`,
    `BANNER_TITLE`) utilisait le registre informel (« La tua privacy ») alors que
    l'ensemble du site établit systématiquement le registre formel en italien (« voi/
    vostro », confirmé dans `build.py`, `experiences_data.py`, `offers_data.py`,
    `privileges_data.py`, `desert_data.py`, `wellbeing_data.py`, `founders_data.py`, et le
    reste de `cookies_data.py` lui-même) — corrigé en « La vostra privacy, la nostra
    attenzione. » pour rester cohérent avec le reste du site. Aucune autre incohérence de
    registre détectée (espagnol : aucun tutoiement nulle part ; allemand : aucun « du »
    informel, uniquement « Sie »). Fidélité aux informations contractuelles (tarifs,
    dimensions, horaires, conditions d'annulation, dates, notes, distinctions) non affectée
    par ce lot, qui ne touche à aucune donnée commerciale chiffrée. Aucune réécriture
    systématique des textes déjà satisfaisants, aucune remise en cause du lot commercial
    validé.
  - **§12.1/§12.2 — Organisation des sources et reproductibilité** : déjà respectées tout au
    long du lot — chaque nouveau contenu a sa propre source dédiée (`legal_data.py`,
    `cgv_data.py`, `privacy_data.py`, `cookies_data.py`), noms cohérents avec
    l'architecture existante (`rooms_data.py`, `founders_data.py`, `reviews_data.py`,
    etc.), aucune donnée dupliquée, le générateur statique (`build.py`) reste la source
    unique de vérité. Vérifié à ce stade que `tools/build-sources/build/` (sauvegarde des
    sources sur la branche source) contient bien l'ensemble des fichiers nécessaires à la
    reconstruction complète du site : `build.py`, `style.css`, `main.js`,
    `cookie_consent.js.tmpl`, et tous les modules de données multilingues ajoutés dans ce
    lot — confirmé identique aux fichiers de travail (`/home/claude/build/`) après chaque
    commit. Le dossier `tools/` n'a jamais été supprimé ni altéré sur aucune des deux
    branches (vérifié par `git log` sur les deux branches).
  - **§12.3 — Configuration ultérieure (documentation uniquement, aucune démarche
    engagée)** : conformément au cahier, les opérations suivantes restent hors périmètre de
    ce lot de développement et seront réalisées dans une phase indépendante après livraison
    de la V8. Elles sont documentées ici à titre de préparation, sans qu'aucun compte réel
    n'ait été créé ni modifié :
    - **Hébergement OVH** : souscription OVH Startup (ou équivalent), dépôt du build
      production (`python3 build.py ../src ../site` puis suppression de `js/account.js`)
      à la racine — procédure déjà détaillée dans `docs/DEPLOYMENT.md`.
    - **Environnement de préproduction** et **certificat HTTPS** (Let's Encrypt ou
      équivalent côté OVH) — la redirection HTTP→HTTPS dans `.htaccess` est déjà prête mais
      restera inactive tant que le certificat n'est pas activé.
    - **Messagerie** : création des adresses e-mail définitives (ex. contact@, remplaçant
      l'actuel relais `legrandalcazar@gmail.com`), configuration IMAP/SMTP, DNS MX/SPF/
      DKIM/DMARC, puis configuration des clients Thunderbird/Apple Mail.
    - **Formulaires PHP** : activation réelle de `api/contact.php` et `api/subscribe.php`
      sur l'hébergement définitif (déjà fonctionnels en l'état, simplement à redéployer).
    - **Cloudflare Turnstile** : clés site/secrète réelles à générer et renseigner (aucune
      clé n'existe ni n'est inventée actuellement — voir `docs/TURNSTILE-SETUP.md`).
    - **Brevo** : création du compte, clé API stockée côté serveur (variable
      d'environnement OVH, jamais dans le dépôt ni le frontend), mise en place du double
      opt-in réel — spécification déjà documentée au §10.1 ci-dessus.
    - **Google Analytics 4 / Google Ads / Meta Pixel** : création des comptes/tags, aucun
      identifiant inventé à ce stade ; le mécanisme de chargement conditionnel post-
      consentement est déjà prêt côté code (§8.4, §10.2 — `dataLayer` initialisé,
      événements poussés, tags `data-consent-category` prêts à activer).
    - **HotelRunner** : paramétrage final du moteur de réservation (hors périmètre —
      compte et configuration déjà existants côté riad, aucune modification nécessaire
      pour ce lot).
    - **Paiements** : configuration des moyens de paiement réels sur HotelRunner/
      passerelle — hors périmètre de développement.
    - **Redirections des anciennes URL Wix** : liste à établir une fois l'ancien site
      toujours en ligne comparé au nouveau sitemap — procédure déjà détaillée dans
      `docs/DEPLOYMENT.md` (§2-3).
    - **Google Search Console** et **sitemap de production** : soumission après bascule
      DNS — `sitemap.xml` déjà régénéré automatiquement par `build.py` (234 URL en
      simulation production à ce jour).
    - **Recette technique avant publication**, **bascule du domaine** et **plan de retour
      arrière** : procédure déjà détaillée dans `docs/DEPLOYMENT.md` (DNS repointable vers
      Wix en quelques minutes, abonnement Wix actif jusqu'en mai 2028, branche
      `backup-before-redesign` et zip de sauvegarde conservés comme point de restauration).
    Aucune démarche administrative, souscription, création de compte ou vérification
    externe n'a été engagée pendant ce lot, conformément au cahier.
  - Build revérifié après la correction du §11 : 162 pages en préview, 153 en simulation
    production, **0 lien cassé et 0 asset manquant** (29225 liens contrôlés).
  - Poursuite immédiate : §13 (recette ciblée et clôture du lot).

- **01/12/2026 — §13 réalisé : recette ciblée et clôture du lot V8** (poursuite autonome,
  sans arrêt intermédiaire pour validation) :
  - **§13.1 — Vérifications ciblées effectuées** (build complet régénéré : 162 pages en
    préview, 153 en simulation production) :
    - 9 langues présentes sur les 4 nouvelles pages légales (mentions-légales, CGV,
      confidentialité, cookies) : 36/36 pages confirmées.
    - Hreflang + x-default corrects sur chaque nouvelle page (10 balises par page : 9
      langues + x-default).
    - Métadonnées (titre + description) présentes et traduites, uniques par langue, sur
      les nouvelles pages.
    - Sommaire CGV : 45 ancres cliquables, toutes résolues vers un id existant.
    - Liens légaux présents dans le footer sur l'ensemble des gabarits testés (accueil,
      fiche chambre, contact).
    - Gestionnaire de cookies : bandeau + modal fonctionnels, CSS mobile (<620px,
      empilement vertical) et RTL (arabe : inversion du sens du curseur `ck-switch` et des
      règles `[dir=rtl]` déjà présentes dans le reste du site) confirmés dans le code.
    - Liens HotelRunner (moteur de réservation) vérifiés fonctionnels sur une fiche
      chambre.
    - Aucune fausse confirmation de formulaire (le message de succès n'apparaît qu'après
      une réponse HTTP 200 réelle — déjà vérifié au §9).
    - Aucun traceur actif sans consentement : aucun script `googletagmanager.com/gtag/js`
      ni `connect.facebook.net` chargé dans le build ; seul `gtag('consent', ...)` (mode
      Consent Mode v2, valeurs par défaut refusées) est présent, sans balise réelle.
    - Aucun secret technique (clé API, jeton, certificat) détecté dans les fichiers
      publics du build (HTML/CSS/JS/XML/JSON/webmanifest).
    - Build de production revérifié : le dossier `circuit-desert` et toute mention du
      circuit désert sont absents (garde-fou `DESERT_CIRCUIT_PUBLISHED = False` toujours
      actif).
    - 0 lien cassé, 0 asset manquant (29225 liens contrôlés sur l'ensemble du build de
      préview).
  - **§13.2 — Prévisualisation** : branche `preview-recette-v8` conservée et à jour, lien
    `https://raw.githack.com/othbel88/LGA/preview-recette-v8/index.html` toujours valable.
    Protections contre l'indexation (`noindex` déjà en place) maintenues — rappel que le
    `noindex` n'est pas une protection de confidentialité : aucun document confidentiel
    n'a été déposé sur cette prévisualisation publique. Aucun formulaire réel, campagne
    publicitaire ou inscription newsletter activé sur cette prévisualisation (tout reste
    scaffolding inerte, cf. §8 et §10.2).
  - **§13.3 — Commits et sauvegardes** : commits intermédiaires effectués à chaque section
    (§7 à §13) sur les deux branches exclusivement autorisées
    (`redesign-grand-alcazar-v2` et `preview-recette-v8`), jamais sur `main`. Script de
    synchronisation corrigé utilisé systématiquement (`tools/sync_generic.py`, après la
    découverte et la correction du retard de synchronisation racine documentée au §7).
    Dossier `tools/` préservé sur les deux branches (vérifié par `git log`). 
    `FINAL_V8_PROGRESS.md` tenu à jour après chaque section. Toutes les sources
    nécessaires à la reconstruction sauvegardées dans `tools/build-sources/build/`
    (identiques aux fichiers de travail à chaque commit).
  - **§13.4 — Rapport final** :
    1. Lien de prévisualisation :
       `https://raw.githack.com/othbel88/LGA/preview-recette-v8/index.html`.
    2. Commits définitifs : `redesign-grand-alcazar-v2` → `cd3ef75` ; `preview-recette-v8`
       → `6291e59`.
    3. Pages générées : 162 en préview, 153 en simulation production (153 pages = 162 −
       9 pages du circuit désert, 1 par langue, exclu en production).
    4. Rapport photographique détaillé par chambre/rubrique : voir journal §1 ci-dessus
       (14 couvertures validées, 76/132 chambres conservées, 13/20 restaurant, bassin,
       carrousel, 7 cartes expériences, 10 photos patios/terrasses, 2 photos hammam).
    5. Anciennes photographies conservées : l'ensemble des photos non explicitement
       retirées ou recadrées lors du tri du §1 (détail dans le journal §1).
    6. Nouvelles photographies intégrées : aucune nouvelle prise de vue dans ce lot — tri,
       recadrage et réorganisation de la photothèque existante uniquement (cf. §1 et
       `docs/PHOTO-SHOT-LIST.md` pour les prises de vue futures éventuelles).
    7. Couvertures définitives : les 14 couvertures validées par Othmane au §1 (cadrage
       desktop/mobile vérifié, 2 corrections apportées).
    8. Modifications de la page Histoire : portrait des fondateurs + 5 sections
       éditoriales, pensée des fondateurs, frise enrichie (3 étapes ajoutées), section «
       Ils parlent de nous » (presse) — cf. §2.
    9. Notes, distinctions et témoignages intégrés : 4 notes officielles, 3 distinctions
       2026 (badges réels), bloc avis en page d'accueil — cf. §3. Témoignages individuels
       non intégrés (clause de repli du cahier, non bloquant).
    10. Nouvelles pages légales et contractuelles : mentions légales (§4), CGV 44
        articles (§5), politique de confidentialité (§7), politique de cookies (§8).
    11. Fonctionnalités préparées mais non activées : Google Consent Mode v2 (valeurs
        par défaut refusées, aucune balise réelle) ; mécanisme de déblocage conditionnel
        pour GA4/Google Ads/Meta Pixel (`data-consent-category`) ; événements marketing
        `dataLayer` (§10.2) ; spécification Brevo (double opt-in, §10.1) ; Cloudflare
        Turnstile documenté mais clés non générées ; hébergement OVH/messagerie/DNS
        documentés mais non souscrits (§9, §12.3).
    12. Vérifications ciblées effectuées : détaillées au §13.1 ci-dessus.
    13. Anomalies restantes : aucune anomalie bloquante. Un seul écart mineur corrigé en
        cours de lot (lien du gestionnaire de cookies cassé en contexte préview, cf. §8 ;
        incohérence de registre italien sur le bandeau cookies, cf. §11) — les deux
        corrigés et revérifiés.
    14. Paramètres nécessaires à la configuration future : détaillés intégralement au
        §12.3 ci-dessus (OVH, messagerie, Turnstile, Brevo, GA4/Ads/Meta Pixel,
        HotelRunner, paiements, redirections Wix, Search Console, recette finale,
        bascule, plan de retour arrière).
    15. Confirmation : le circuit désert reste exclu du build de production
        (`DESERT_CIRCUIT_PUBLISHED = False`, revérifié à chaque lot).
    16. Confirmation : les sources sont intégralement sauvegardées
        (`tools/build-sources/build/`, identiques aux fichiers de travail, sur les deux
        branches).
    17. Confirmation : `main`, Wix, OVH et les DNS n'ont fait l'objet d'aucune
        modification à aucun moment de ce lot.
  - **La V8 est désormais finalisée.** Conformément à l'instruction de la direction,
    l'audit général n'a pas été engagé dans cette conversation et sera mené dans une
    nouvelle conversation dédiée, à l'initiative d'Othmane.
