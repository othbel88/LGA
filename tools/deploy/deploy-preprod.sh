#!/usr/bin/env bash
# Déploiement MANUEL de la PRÉPRODUCTION (recette.legrandalcazar.com) depuis GitHub, via le Mac d'Othmane.
# NON EXÉCUTÉ à ce jour. À lancer uniquement après autorisation explicite.
# Aucun secret ici : l'accès SSH utilise l'alias « lga-ovh » ; le mot de passe de la préprod n'est jamais écrit.
#
# Usage : deploy-preprod.sh init            # 1re installation : dossier, marqueur, protection (AVANT tout contenu)
#         deploy-preprod.sh sync <ref-git>  # essai à blanc obligatoire puis envoi (branche, étiquette ou commit)
#         deploy-preprod.sh restore         # remet la protection sauvegardée
set -euo pipefail

SSH_ALIAS="lga-ovh"
REMOTE_DIR="www-preprod"                       # CODÉ EN DUR : jamais « www »
SITE_URL="https://recette.legrandalcazar.com"
REPO_URL="https://github.com/othbel88/LGA.git"
HTPASSWD_REMOTE="/home/mstmlap/.htpasswd-lga"  # hors dossier public, créé par Othmane
BACKUP_DIR="backup-preprod"                    # côté serveur, hors dossier public
MARKER=".deploy-marker"
MAX_DELETE=50
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="$(mktemp -d)"; trap 'rm -rf "$WORK"' EXIT
mode="${1:-}"; ref="${2:-}"

die(){ echo "ERREUR : $*" >&2; exit 1; }
remote(){ ssh -o BatchMode=yes "$SSH_ALIAS" "$@"; }
[ "$REMOTE_DIR" = "www-preprod" ] || die "cible inattendue"

build_htaccess(){   # protection AVANT le .htaccess du dépôt (jamais synchronisé par rsync)
  cat "$HERE/htaccess.preprod.header" "$1" > "$WORK/htaccess.preprod"
}
check_protection(){   # 401 sans identifiants + noindex ; sinon on restaure la protection et on échoue
  local code hdr
  code=$(curl -s -o /dev/null -w '%{http_code}' "$SITE_URL/" || true)
  hdr=$(curl -sI "$SITE_URL/" | tr -d '\r' | grep -i '^x-robots-tag' || true)
  [ "$code" = "401" ] && echo "$hdr" | grep -qi noindex
}
guard_or_restore(){
  if ! check_protection; then
    echo "PROTECTION ABSENTE ($SITE_URL) : restauration immédiate du .htaccess sauvegardé" >&2
    remote "cp -p ~/$BACKUP_DIR/htaccess.last ~/$REMOTE_DIR/.htaccess" || true
    check_protection || die "protection toujours absente : fermer l'accès (support OVH / manager) et ne rien publier"
    die "protection restaurée ; envoi à reprendre après analyse"
  fi
}

case "$mode" in
init)
  remote "test ! -e ~/$REMOTE_DIR/$MARKER" || die "déjà initialisé"
  remote "test -f $HTPASSWD_REMOTE" || die "créer d'abord $HTPASSWD_REMOTE (htpasswd, saisi par vous, jamais dans la conversation)"
  remote "mkdir -p ~/$REMOTE_DIR ~/$BACKUP_DIR && [ ! -L ~/$REMOTE_DIR/index.html ] || rm ~/$REMOTE_DIR/index.html"   # supprime le LIEN, jamais sa cible
  git clone --quiet --depth 1 --branch redesign-grand-alcazar-v2 "$REPO_URL" "$WORK/src"
  build_htaccess "$WORK/src/.htaccess"
  scp -q "$WORK/htaccess.preprod" "$SSH_ALIAS:$REMOTE_DIR/.htaccess"
  remote "cp -p ~/$REMOTE_DIR/.htaccess ~/$BACKUP_DIR/htaccess.last && : > ~/$REMOTE_DIR/$MARKER"
  guard_or_restore
  echo "OK : préproduction vide et protégée (401 + noindex)." ;;
sync)
  [ -n "$ref" ] || die "indiquer la référence Git à déployer"
  remote "test -f ~/$REMOTE_DIR/$MARKER" || die "marqueur absent : cible non reconnue, abandon"
  remote "test -f $HTPASSWD_REMOTE" || die ".htpasswd absent"
  guard_or_restore
  git clone --quiet "$REPO_URL" "$WORK/src" && git -C "$WORK/src" checkout --quiet "$ref"
  echo "Commit déployé : $(git -C "$WORK/src" rev-parse HEAD)"
  [ "$(git -C "$WORK/src" rev-parse HEAD)" != "$(git -C "$WORK/src" rev-parse origin/main)" ] || die "le commit de main n'est pas déployé en préproduction par ce script"
  build_htaccess "$WORK/src/.htaccess"
  remote "[ ! -L ~/$REMOTE_DIR/index.html ] || rm ~/$REMOTE_DIR/index.html"
  remote "cp -p ~/$REMOTE_DIR/.htaccess ~/$BACKUP_DIR/htaccess.last"
  # Le .htaccess, le marqueur et tout .htpasswd* sont EXCLUS et PROTÉGÉS (jamais supprimés, jamais écrasés par la synchro)
  RSYNC_OPTS=(-rlt --checksum --delete --max-delete=$MAX_DELETE
    --exclude='/.git' --exclude='/tools/' --exclude='/README.md' --exclude='/.nojekyll'
    --exclude='/.htaccess' --exclude='/.deploy-marker' --exclude='.htpasswd*' --exclude='/api/.rl/' --exclude='lga-config*.php'
    --filter='P /.htaccess' --filter='P /.deploy-marker' --filter='P /.htpasswd*' --filter='P /api/.rl/')
  # (aucune option --delete-excluded : les fichiers exclus ne sont jamais supprimés)
  echo "=== ESSAI À BLANC (rien n'est modifié) ==="
  rsync "${RSYNC_OPTS[@]}" -n -i "$WORK/src/" "$SSH_ALIAS:$REMOTE_DIR/" | tee "$WORK/dry.txt" | tail -40
  echo "Suppressions prévues : $(grep -c '^\*deleting' "$WORK/dry.txt" || true) (maximum autorisé $MAX_DELETE)"
  read -r -p "Relu ? Taper OUI pour envoyer : " ok; [ "$ok" = "OUI" ] || die "annulé"
  rsync "${RSYNC_OPTS[@]}" "$WORK/src/" "$SSH_ALIAS:$REMOTE_DIR/"
  remote "mkdir -p ~/$REMOTE_DIR/api/.rl && chmod 700 ~/$REMOTE_DIR/api/.rl"
  # Réinstallation explicite de la protection (commande distincte), puis contrôles
  scp -q "$WORK/htaccess.preprod" "$SSH_ALIAS:$REMOTE_DIR/.htaccess"
  guard_or_restore
  echo "=== CONTRÔLE D'INTÉGRITÉ : un second essai à blanc doit être vide ==="
  rsync "${RSYNC_OPTS[@]}" -n -i "$WORK/src/" "$SSH_ALIAS:$REMOTE_DIR/" | grep -v '/$' || echo "identique (0 écart)"
  remote "readlink ~/$REMOTE_DIR/index.html && echo 'ATTENTION : index.html est encore un lien' || echo 'index.html : fichier régulier'"
  echo "OK. Recette authentifiée à faire dans le navigateur (identifiants saisis par vous)." ;;
restore)
  remote "test -f ~/$BACKUP_DIR/htaccess.last" || die "aucune sauvegarde de protection"
  remote "cp -p ~/$BACKUP_DIR/htaccess.last ~/$REMOTE_DIR/.htaccess"; check_protection && echo "protection restaurée" || die "protection toujours absente" ;;
*) die "usage : init | sync <ref> | restore" ;;
esac
