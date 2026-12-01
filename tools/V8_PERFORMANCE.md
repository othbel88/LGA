# V8 — Photos et performance (lot correctif, 01/12/2026)

Mesures prises sur le même serveur Apache local, avant (commit `ba5ee766`) et après le lot photos.
Lighthouse en mode simulé (mobile : réseau 4G lente). **À confirmer sur OVHcloud** : HTTP/2, compression
et distance réelle changent les résultats.

## Lighthouse — score performance / affichage principal (LCP)

| Page | Mobile avant | Mobile après | Ordinateur avant | Ordinateur après |
| --- | --- | --- | --- | --- |
| Accueil | 100 / 0,9 s | 100 / 0,9 s | 100 / 0,3 s | 100 / 0,3 s |
| Suites & Chambres | 79 / 5,9 s | 94 / 3,1 s | 98 / 1,2 s | 100 / 0,7 s |
| Suite Moulay Driss | 75 / 30,8 s | 82 / 4,9 s | 80 / 3,9 s | 97 / 1,3 s |
| Restaurant | 83 / 4,7 s | 97 / 2,6 s | 98 / 1,1 s | 100 / 0,6 s |
| Expériences | 76 / 7,1 s | 91 / 3,5 s | 98 / 1,1 s | 100 / 0,7 s |
| La Maison (Histoire) | 77 / 6,5 s | 81 / 5,4 s | 84 / 2,9 s | 94 / 1,7 s |
| Contact | 92 / 3,3 s | 100 / 0,9 s | 100 / 0,2 s | 100 / 0,3 s |

Accessibilité, bonnes pratiques et référencement : 100 sur les 14 mesures. Décalage visuel (CLS) ≤ 0,004.

Objectifs : atteints partout sur ordinateur ; sur mobile, score ≥ 90 pour 5 pages sur 7. LCP ≤ 2,5 s
non atteint en simulation pour Suites, Restaurant (2,6 s), Expériences, Moulay Driss et La Maison. Les deux
dernières affichent plusieurs grandes photos d'architecture dès le premier écran : aller plus loin
supposerait de dégrader les images ou de changer la mise en page, ce qui n'a pas été fait.

## Poids des images (page entière, après défilement), en Mo

| Page | Mobile avant | Mobile après | Ordinateur avant | Ordinateur après |
| --- | --- | --- | --- | --- |
| Accueil | 10,4 | 3,4 | 10,1 | 2,8 |
| Suites & Chambres | 1,1 | 0,55 | 1,0 | 0,6 |
| Suite Moulay Driss | 6,6 | 0,7 | 6,6 | 1,1 |
| Restaurant | 6,1 | 1,0 | 6,0 | 0,65 |
| Expériences | 5,2 | 0,7 | 5,1 | 0,7 |
| La Maison | 15,5 | 1,9 | 16,1 | 2,4 |
| Galerie | 14,6 | 1,7 | 14,3 | 1,7 |
| Contact | 0,3 | 0,06 | 0,3 | 0,06 |

## Ce qui a été fait

- Variantes WebP (480, 720, 960, 1600 px ; qualité 80) dérivées directement des originaux, jamais agrandies ;
  l'original reste servi quand le WebP n'apporte rien. Originaux conservés intacts.
- `srcset`/`sizes` et dimensions réelles sur toutes les photos (calculées à la construction).
- Bandeaux : un seul chargement (préchargement identique à l'image affichée).
- Diaporama d'accueil : diapositives chargées une à une ; drapeaux et galeries différés.
- Visionneuse : version plein écran allégée, le lien garde l'original ; certificats servis tels quels.
- Logo : copie d'affichage sans perte (640 px, profil colorimétrique conservé) ; fichier d'origine inchangé.
- Photo n° 3 identique à la n° 1 retirée de l'affichage (Grenadine, Diamant, Émeraude, Moulay Driss).
- 38 fichiers inutilisés écartés de la version publique (liste : `build-sources/build/media_hors_public.txt`).
- Contrôle visuel avant/après : mise en page identique hors retrait des doublons ; écart de luminosité
  maximal mesuré entre variantes et originaux : 1,4 niveau sur 255.

## Cache et compression (à vérifier chez OVH)

- Pages : toujours revalidées. CSS/JS versionnés et polices : 1 an. Images dérivées `_resp/` (nom lié au
  contenu) : 1 an, `immutable`. Autres images et vidéo : 30 jours. Compression des fichiers texte.
- Sur l'hébergement : vérifier les en-têtes `Cache-Control` et `Content-Encoding`, l'activation de HTTP/2,
  puis relancer Lighthouse.
