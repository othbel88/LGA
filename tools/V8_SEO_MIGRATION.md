# V8 — Référencement et préparation de la bascule

Rien n'est actif sur le site Wix ni sur les DNS. Contrôles faits sur le build local et un Apache local.

## Convention d'adresses

- Domaine officiel : `https://www.legrandalcazar.com/`, adresses avec barre finale (dossiers `index.html`).
- Français à la racine ; `/en/ /es/ /it/ /de/ /ar/ /zh/ /ko/ /ru/` pour les autres langues.
- Canonical, Open Graph, hreflang (avec `x-default`), JSON-LD et sitemap suivent la même forme
  (`tests/test_site.py`).
- HTTPS et www sont forcés pour le seul domaine officiel ; localhost, la prévisualisation et une
  adresse temporaire OVH restent accessibles (`tests/test_redirects.py`).

## Pourquoi 279 fichiers HTML pour 225 adresses dans le sitemap

| Groupe (build de production) | Fichiers | Dans le sitemap |
| --- | --- | --- |
| Pages principales : 11 × 9 langues (accueil, histoire, suites et chambres, restaurant, bien-être, expériences, offres, galerie, avis, carnet, contact) | 99 | oui |
| Fiches chambres : 14 × 9 langues | 126 | oui |
| Pages juridiques en `noindex` (CGV, mentions légales, confidentialité, cookies) | 36 | non, volontairement |
| Pages d'erreur 404 | 9 | non |
| Renvois internes `…/suites-chambres-1/chambre/` | 9 | non |
| **Total** | **279** | **225** |

Aucun fragment HTML technique n'est publié. La prévisualisation compte 9 pages de plus (circuit
désert) et n'a pas de sitemap. Les anciens compteurs « 153 » ou « 162 pages » de la documentation
V8 ne comprenaient pas les 126 fiches chambres : ils ne désignent pas la taille du site.

Reproductibilité : deux builds des mêmes sources, avec ou sans cache, et un build depuis une copie
neuve du dépôt donnent des fichiers identiques à l'octet près.

Le build audité comptait 279 pages de contenu pour 234 adresses : 36 pages juridiques en
`noindex` et 9 pages `/book-online` exclues du sitemap (page transactionnelle, supprimée
depuis). L'ancien sitemap listait aussi `/services`, retirée.

## Inventaire des anciennes adresses

174 entrées dans l'audit, dont un doublon (`/it/suites-chambres`), soit 173 adresses :
107 redirigées en un saut, 12 en « 410 » (contenus retirés), 54 conservées. Détail et résultat
de chaque test : `REDIRECTIONS.md`.

## Données structurées

- `Hotel` sur l'accueil de chaque langue : dénomination, adresse, 14 chambres, arrivée 15 h,
  départ 12 h, équipements, lien vers les fiches et le restaurant.
- `HotelRoom` par fiche, `Restaurant` (Saveurs de Fès), fil d'Ariane à trois niveaux sur les fiches.
- Volontairement absents : prix des chambres, disponibilités, étoiles, avis et notes agrégées.

## Liens externes

- Booking.com : `https://www.booking.com/hotel/ma/le-grand-alcazar.html` (adresse sans identifiant
  d'affiliation, retrouvée par recherche ; **à ouvrir une fois pour confirmer la destination**).
- Article « Trajectoires jumelles » (Le Temps, 20 novembre 2020) : adresse authentique non retrouvée ;
  article et résumé conservés sans lien.

## Avant et pendant la bascule

- [ ] Exporter depuis Search Console les adresses les plus visitées et les ajouter à `build/redirects.py`.
- [ ] Rejouer `tests/test_redirects.py` sur la préproduction OVH.
- [ ] Le jour même : vérifier redirections, `robots.txt`, absence de `noindex` en production, sitemap.
- [ ] Soumettre le sitemap dans Search Console.
- [ ] Mettre à jour la présentation HotelRunner (14 chambres et suites).
