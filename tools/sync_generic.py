import os, shutil, sys

"""Synchronise un build généré (SRC) dans une copie de travail du dépôt Git (DST) : ajoute/
met à jour les fichiers produits par le build, et supprime dans DST tout fichier de page
générée qui n'existe plus dans SRC (page supprimée). Usage :

    python3 sync_generic.py <build_genere> <copie_locale_du_depot>

Ne JAMAIS passer le dépôt lui-même comme SRC, et ne jamais lancer ce script avant d'avoir
vérifié que SRC est un build complet (le script ne sait pas distinguer un build partiel d'une
suppression volontaire de pages).

Correctif du 01/12/2026 (lot commercial v8, tag v8-commercial-validated) : la version
précédente ne protégeait des répertoires que par une liste plate de FICHIERS/dossiers
(KEEP), vérifiée uniquement sur les noms présents À LA RACINE de DST. Un dossier racine non
listé dans KEEP — notamment `tools/`, qui contient les sauvegardes de sources
(`tools/build-sources/`), le cahier des charges (`COMMERCIAL_SPECIFICATIONS.md`) et le suivi
(`COMMERCIAL_UPDATE_PROGRESS.md`) — était normalement exclu de la DESCENTE (`dirs[:] = [d for
d in dirs if d not in KEEP]`, qui ne s'applique qu'à la racine), mais seulement s'il figurait
dans KEEP. `tools` n'y figurait pas : le script descendait dedans, constatait qu'aucun
équivalent n'existait dans SRC (un build ne produit jamais de dossier `tools/`), et supprimait
tout son contenu — à chaque synchronisation, sans exception, et deux fois constaté dans ce
projet avant correction. Corrigé en ajoutant `tools` à KEEP (la protection à la racine couvre
alors tout le sous-arbre, sans modification de logique) ; `KEEP` ne doit JAMAIS redevenir une
liste de fichiers isolés sans inclure les dossiers racine à préserver intégralement. Test de
non-régression documenté dans tools/README.md — à relancer après toute modification de ce
script, avant de l'utiliser sur le dépôt réel.
"""

SRC = sys.argv[1]
DST = sys.argv[2]

# Noms (fichiers ou dossiers) présents à la racine de DST à préserver intégralement : jamais
# descendus, jamais supprimés, quel que soit leur contenu dans SRC.
KEEP = {".git", "README.md", ".nojekyll", "tools"}

for root, dirs, files in os.walk(DST, topdown=True):
    rel = os.path.relpath(root, DST)
    if rel == ".":
        dirs[:] = [d for d in dirs if d not in KEEP]
    for f in files:
        relpath = os.path.normpath(os.path.join(rel, f))
        if relpath in KEEP:
            continue
        srcpath = os.path.join(SRC, relpath)
        if not os.path.exists(srcpath):
            os.remove(os.path.join(root, f))

for root, dirs, files in os.walk(DST, topdown=False):
    if root == DST:
        continue
    if ".git" in root.split(os.sep):
        continue
    if "tools" in os.path.relpath(root, DST).split(os.sep):
        continue
    if not os.listdir(root):
        os.rmdir(root)

for root, dirs, files in os.walk(SRC):
    rel = os.path.relpath(root, SRC)
    dstroot = os.path.join(DST, rel) if rel != "." else DST
    os.makedirs(dstroot, exist_ok=True)
    for f in files:
        shutil.copy2(os.path.join(root, f), os.path.join(dstroot, f))

print("sync done")
