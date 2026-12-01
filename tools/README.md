# tools/

Sources, contrôles et documentation de travail du site. Rien dans ce dossier n'est publié :
le site à mettre en ligne est le résultat du build.

| Document | Contenu |
| --- | --- |
| `PROJECT_MASTER.md` | Repères du projet |
| `V8_CORRECTIONS_SPECIFICATIONS.md` / `V8_CORRECTIONS_PROGRESS.md` | Lot correctif et suivi des 60 constats |
| `V8_AUDIT_REPORT.md` | Rapport d'audit avant corrections |
| `V8_CONTRE_AUDIT.md` | Contrôles finaux et évaluation des 14 domaines |
| `SOURCES_UNIQUES.md` | Où modifier prix, horaires, coordonnées et textes |
| `V8_SEO_MIGRATION.md`, `REDIRECTIONS.md` | Référencement et bascule |
| `V8_PERFORMANCE.md` | Images et performance |
| `V8_SECURITE_FORMULAIRES.md`, `CSP.md` | Formulaires, mesure, sécurité |
| `GLOSSAIRE.md` | Termes des neuf langues |

## sync_generic.py

Synchronise un build généré dans une copie de travail de ce dépôt (ajoute/met à jour les pages
produites, supprime celles qui n'existent plus dans le build). Usage :

    python3 sync_generic.py <build_genere> <copie_locale_du_depot>

**Correctif définitif du 01/12/2026 (clôture du lot commercial v8, tag `v8-commercial-validated`)** :
une version antérieure de ce script (non versionnée, recréée de mémoire dans `/tmp` à chaque
session) ne protégeait `tools/` que par une liste plate de fichiers à la racine, sans jamais y
inclure le dossier `tools/` lui-même — résultat : chaque synchronisation supprimait
intégralement `tools/build-sources/` (sources de reconstruction), `COMMERCIAL_SPECIFICATIONS.md`
et `COMMERCIAL_UPDATE_PROGRESS.md`, nécessitant un `git checkout -- tools/` manuel après coup
(et, à deux reprises, la perte de modifications de `COMMERCIAL_UPDATE_PROGRESS.md` faites avant
ce checkout). **Corrigé définitivement** en ajoutant `"tools"` à l'ensemble `KEEP` du script :
le dossier `tools/` entier n'est plus jamais descendu ni supprimé, quel que soit son contenu.
Test de non-régression effectué (dossier `tools/` simulé avec sous-dossiers, confirmé intact
après synchronisation, y compris avec suppression réelle d'une page obsolète en parallèle).
Toujours utiliser CETTE copie (`tools/sync_generic.py`), jamais une copie de `/tmp` recréée de
mémoire dans une session future, pour éviter de réintroduire ce bug. Le `git checkout --
tools/` après chaque sync n'est plus nécessaire avec ce script, mais une vérification rapide
(`git status --short | grep '^ D'` après la synchronisation) reste une bonne pratique de
précaution avant tout commit.

## prev.py

Réécrit les chemins absolus (`href="/css/..."`, `src="/assets/..."`, etc.) d'un build normal
pour qu'il fonctionne sous un sous-chemin (GitHub Pages `/LGA/`, ou aperçu raw.githack
`othbel88/LGA/<branche>/`). Usage :

    python3 prev.py <build_normal> <build_prefixe> othbel88/LGA/<branche>

**Correctif du 25/11/2026 (dernières corrections v8)** : la version précédente de ce script
supprimait par erreur le `/` initial lors de la réécriture (`href="/css/x"` devenait
`href="othbel88/LGA/v8/css/x"` au lieu de `href="/othbel88/LGA/v8/css/x"`), transformant un
chemin voulu absolu en chemin relatif à la page courante. Résultat : CSS/JS/images cassés sur
toutes les pages situées à plus d'un niveau de profondeur (donc la quasi-totalité du site) —
confirmé à la fois en local et sur l'aperçu public raw.githack déjà poussé. Toujours utiliser
CETTE copie (`tools/prev.py`), jamais une copie de `/home/claude/prev.py` recréée de mémoire
dans une session future, pour éviter de réintroduire ce bug.

## Reconstruire le site

Python 3.13, `beautifulsoup4` et `Pillow` (versions dans `build-sources/requirements.txt`).
Aucune copie vers un autre dossier n'est nécessaire : le build se lance depuis le dépôt.

    cd tools/build-sources
    pip install -r requirements.txt
    python3 build/build.py src /chemin/vers/sortie-prod
    LGA_PREVIEW=1 python3 build/build.py src /chemin/vers/sortie-previsualisation

**Attention** : le dossier de sortie est effacé avant chaque build. Ne jamais donner la racine du
dépôt comme destination.
Lancer les deux builds l’un après l’autre, jamais en même temps : ils préparent les images au même endroit.

```
build-sources/
├── build/
│   ├── build.py          générateur ; *_data.py : contenus des neuf langues
│   ├── commercial.py     prix, horaires, coordonnées (source unique)
│   ├── style.css, main.js, cookie_consent.js.tmpl
│   ├── fonts/, img/, rooms/
│   └── redirects.py      anciennes adresses
├── src/                  médias, API PHP, JavaScript complémentaire, .htaccess,
│                         pages sources encore lues (accueil, histoire, restaurant,
│                         chambres, avis, contact)
└── tests/                contrôles de non-régression (voir tests/README.md)
```

- La première reconstruction prend environ trois minutes (images dérivées), les suivantes moins
  d'une minute grâce au cache local `build/_bandcache/` (non versionné).
- Deux reconstructions des mêmes sources donnent des fichiers identiques à l'octet près, avec ou
  sans cache (vérifié le 01/12/2026 avec Python 3.13).
- Production : 225 pages indexables, 36 pages juridiques en `noindex`, 9 pages 404 et 9 renvois,
  soit 279 fichiers HTML (détail dans `V8_SEO_MIGRATION.md`). La prévisualisation ajoute la page
  du circuit désert dans les neuf langues et n'a pas de sitemap.
- La mise en ligne OVH utilise le résultat du build de production, servi à la racine du domaine ;
  `prev.py` ne sert qu'aux aperçus sous un sous-chemin. Jamais de publication sur `main` sans
  décision de la direction.
