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

## En cours / à faire (dans cet ordre)
- [ ] **§2 — Restaurant « Saveurs de Fès »** : nouveau module de données (menus, horaires,
  éditorial, CTA WhatsApp/contact catégorie Restaurant), remplacement du rendu
  `_restructure_restaurant()` par le contenu réel (2 menus 325/495 MAD, suppression du 480 MAD),
  structured data à jour.
- [ ] **§3 — Bien-être** : hammam (nouveau, 300 MAD/45min), brushing (nouveau, 150 MAD), rename
  « piscine » → « Bassin de fraîcheur » (9 langues), fix wrap MAD sur cartes massage.
- [ ] **§4 — Expériences & Découvertes** : 5 univers, contenu éditorial + tarifs exacts (médina,
  remparts, cuisine, zellige, excursions Volubilis/Moyen Atlas/Chefchaouen).
- [ ] **§5 — Nouvelle page Circuit désert** : itinéraires A/B jour par jour, hébergements
  (DWO Golden Camp Merzouga, Auberge Ayouze), grille tarifaire, calculateur JS (valeurs de test :
  2→11980, 3→14970, 4→17960, 5→22450, 6→26940 MAD), CTA WhatsApp/contact, mention juridique
  obligatoire, page non indexée/non mise en vente.
- [ ] **§6 — Transferts privés** : aéroport 200 MAD, gare 100 MAD, rappel du privilège (aller
  uniquement), CTA avec champs vol/train/passagers/sens.
- [ ] **§7 — Offres & Séjours** : suppression « Parenthèse de Sérénité », 4 nouvelles offres dans
  l'ordre imposé, sur devis uniquement (aucun prix fixe/forfaitaire/enfant inventé), formulaire de
  devis dédié.
- [ ] **§8 — Corrections graphiques** : newsletter footer (icônes sociales sous le formulaire si
  pertinent), montant+MAD massages sur une ligne, vérifier non-régression contraste header foncé.
- [ ] **§9 — Photographies** : recenser les manques, emplacements provisoires propres, ne pas
  bloquer la livraison, ne rien récupérer chez des tiers.
- [ ] **§10-§13 — Vérification ciblée + livraison** : 9 langues, RTL, hreflang/x-default, SEO/OG/
  structured data, sitemap (nouvelle page désert incluse), build + sync (attention à la
  suppression de `tools/` par `sync_generic.py` — `git checkout -- tools/` après chaque sync),
  copie des sources mises à jour dans `tools/build-sources/build/`, commit + push sur
  `redesign-grand-alcazar-v2`, sync unique vers `preview-recette-v8`, confirmation `main`
  inchangée, résumé final + SHAs + captures ciblées + liste photos manquantes + points bloquants.

## Points bloquants identifiés
- Calendrier précis basse/moyenne/haute saison : non communiqué (formulation qualitative
  utilisée en attendant, validée par Othmane pour le §1 ; à vérifier si elle doit aussi couvrir
  §6/§7).
- Photographies complémentaires (hammam, bassin de fraîcheur, brushing, circuit désert) : en
  cours de sélection par Othmane — ne pas bloquer, utiliser emplacements provisoires + lister les
  manques en livraison finale.
- Aspects juridiques du circuit désert (identité du prestataire contractuel) : explicitement
  renvoyés à un prochain lot — ne pas rédiger de garantie/agrément non confirmé.
