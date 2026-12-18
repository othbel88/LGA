#!/usr/bin/env bash
# Déploiement MANUEL de la PRÉPRODUCTION (recette.legrandalcazar.com) depuis GitHub, via le Mac d'Othmane.
# NON EXÉCUTÉ à ce jour. À lancer uniquement après autorisation explicite.
# Aucun secret ici : l'accès SSH utilise l'alias « lga-ovh » ; le mot de passe de la préprod n'est jamais écrit.
#
# Usage : deploy-preprod.sh init            # 1re installation : dossier, marqueur, protection (AVANT tout contenu)
#         deploy-preprod.sh sync <ref-git>  # essai à blanc obligatoire puis envoi (branche, étiquette ou commit)
#         deploy-preprod.sh htaccess        # réinstalle SEULEMENT le .htaccess préprod (sauvegarde, contrôles, retour auto)
#         deploy-preprod.sh verify          # contrôles distants avec saisie sécurisée du mot de passe (lecture seule)
#         deploy-preprod.sh diag            # diagnostic PHP temporaire, sans secret, supprimé aussitôt
#         deploy-preprod.sh rollback        # annule la dernière commande `htaccess` (même si `verify` échoue ensuite)
#         deploy-preprod.sh passwd          # renouvelle le mot de passe de la recette (saisie sécurisée, atomique)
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
  cat "$HERE/htaccess.preprod.header" "$1" "$HERE/htaccess.preprod.footer" > "$WORK/htaccess.preprod"
}
check_protection(){   # HTTPS sans identifiants : 401 + noindex (critique)
  local code hdr
  code=$(curl -s -o /dev/null -w '%{http_code}' "$SITE_URL/" || true)
  hdr=$(curl -sI "$SITE_URL/" | tr -d '\r' | grep -i '^x-robots-tag' || true)
  [ "$code" = "401" ] && echo "$hdr" | grep -qi noindex
}
check_http_redirect(){   # HTTP : 301 vers HTTPS AVANT toute authentification, sans 401 ni contenu
  local out code loc auth
  out=$(curl -sI --max-time 20 "http://recette.legrandalcazar.com/" | tr -d '\r' || true)
  code=$(printf '%s\n' "$out" | head -1 | awk '{print $2}')
  loc=$(printf '%s\n' "$out" | grep -i '^location:' | awk '{print $2}')
  auth=$(printf '%s\n' "$out" | grep -ic '^www-authenticate:' || true)
  [ "$code" = "301" ] && [ "$loc" = "$SITE_URL/" ] && [ "$auth" = "0" ]
}
guard_or_restore(){
  if ! check_protection; then
    echo "PROTECTION ABSENTE ($SITE_URL) : restauration immédiate du .htaccess sauvegardé" >&2
    remote "cp -p ~/$BACKUP_DIR/htaccess.last ~/$REMOTE_DIR/.htaccess" || true
    check_protection || die "protection toujours absente : fermer l'accès (support OVH / manager) et ne rien publier"
    die "protection restaurée ; envoi à reprendre après analyse"
  fi
  if ! check_http_redirect; then
    echo "AVERTISSEMENT : HTTP ne redirige pas (301 vers $SITE_URL/ sans 401) — voir V9_CORRECTION_HTTPS_PREPROD.md" >&2
    HTTP_REDIRECT_OK=0
  else
    HTTP_REDIRECT_OK=1
  fi
}
secret_curl(){   # curl authentifié sans jamais afficher ni enregistrer le mot de passe (descripteur de fichier, pas d'argument visible)
  curl -sS -K <(printf 'user = "recette:%s"\n' "$PW") "$@"
}
HTTP_REDIRECT_OK=0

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
  echo "OK : préproduction vide et protégée (HTTPS : 401 + noindex)$([ "$HTTP_REDIRECT_OK" = 1 ] && echo " ; HTTP : 301 vers HTTPS")." ;;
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
htaccess)
  # Installe UNIQUEMENT le .htaccess préprod (aucun autre fichier). Sauvegarde, contrôle, retour automatique.
  remote "test -f ~/$REMOTE_DIR/$MARKER" || die "marqueur absent : cible non reconnue, abandon"
  git clone --quiet --depth 1 --branch "${ref:-redesign-grand-alcazar-v2}" "$REPO_URL" "$WORK/src"
  echo "Commit utilisé : $(git -C "$WORK/src" rev-parse HEAD)"
  build_htaccess "$WORK/src/.htaccess"
  stamp=$(date +%Y%m%d-%H%M%S)
  remote "cp -p ~/$REMOTE_DIR/.htaccess ~/$BACKUP_DIR/htaccess.before-$stamp && cp -p ~/$REMOTE_DIR/.htaccess ~/$BACKUP_DIR/htaccess.last"
  scp -q "$WORK/htaccess.preprod" "$SSH_ALIAS:$REMOTE_DIR/.htaccess"
  if ! check_protection || ! check_http_redirect; then
    echo "CONTRÔLE ÉCHOUÉ : retour au .htaccess précédent" >&2
    remote "cp -p ~/$BACKUP_DIR/htaccess.before-$stamp ~/$REMOTE_DIR/.htaccess"
    check_protection && echo "ancienne protection rétablie (HTTPS : 401 + noindex)" || die "protection absente après retour : fermer l'accès (support OVH / manager)"
    die ".htaccess non remplacé"
  fi
  echo "OK : HTTP -> 301 HTTPS sans authentification ; HTTPS sans identifiants -> 401 + noindex. Sauvegarde : ~/$BACKUP_DIR/htaccess.before-$stamp" ;;
verify)
  FAIL=0
  echo "--- Essais SANS le vrai mot de passe (identifiants fictifs uniquement) ---"
  A=$(curl -sI --max-time 20 -u fictif:fictif "http://recette.legrandalcazar.com/" | tr -d '\r' | head -1 | awk '{print $2}')
  echo "HTTP + identifiants fictifs : $A (attendu 301 ; jamais 200)"; [ "$A" = "301" ] || FAIL=1
  F=$(curl -sI --max-time 20 -H 'X-Forwarded-Proto: https' "http://recette.legrandalcazar.com/" | tr -d '\r' | head -1 | awk '{print $2}')
  echo "HTTP + X-Forwarded-Proto: https forgé, sans identifiants : $F"
  case "$F" in 301) echo "  -> le répartiteur remplace/ignore l'en-tête fourni par le client (cas idéal)";;
    401) echo "  -> l'en-tête client est transmis : la requête est traitée comme HTTPS mais reste PROTÉGÉE (401). Pas de contournement ; ne jamais saisir d'identifiants en HTTP.";;
    *) echo "  -> RÉPONSE INATTENDUE ($F) : ÉCHEC"; FAIL=1;; esac
  G=$(curl -sI --max-time 20 -u fictif:fictif -H 'X-Forwarded-Proto: https' "http://recette.legrandalcazar.com/" | tr -d '\r' | head -1 | awk '{print $2}')
  echo "HTTP + en-tête forgé + identifiants fictifs : $G (attendu 301 ou 401 ; jamais 200)"; { [ "$G" = "301" ] || [ "$G" = "401" ]; } || FAIL=1
  read -rs -p "Mot de passe de la recette (non affiché, non enregistré) : " PW; echo
  trap 'unset PW; rm -rf "$WORK"' EXIT
  echo "HTTP sans identifiants :"; curl -sI --max-time 20 "http://recette.legrandalcazar.com/" | tr -d '\r' | grep -iE '^(HTTP|location|www-authenticate)'
  echo "HTTPS sans identifiants :"; curl -sI --max-time 20 "$SITE_URL/" | tr -d '\r' | grep -iE '^(HTTP|www-authenticate|x-robots-tag)'
  echo "HTTPS avec identifiants :"; secret_curl -o /dev/null -w 'code=%{http_code} tls=%{ssl_verify_result} version=%{http_version}\n' "$SITE_URL/"
  for l in en es it de ar zh ko ru; do secret_curl -o /dev/null -w "%{http_code} $SITE_URL/$l/\n" "$SITE_URL/$l/"; done
  HS=$(secret_curl -sI "$SITE_URL/" | tr -d '\r' | grep -i '^strict-transport-security' || true); echo "HSTS recette : ${HS:-absent} (attendu max-age=300)"
  case "$HS" in *max-age=300*) ;; *) FAIL=1;; esac
  C=$(secret_curl -o /dev/null -w '%{http_code}' "$SITE_URL/"); [ "$C" = "200" ] || FAIL=1
  for f in .htaccess .deploy-marker .htpasswd-lga lga-config-preprod.php api/.rl/ tools/ .git/config; do c=$(secret_curl -o /dev/null -w '%{http_code}' "$SITE_URL/$f"); echo "$c $SITE_URL/$f (attendu 403/404)"; case "$c" in 403|404) ;; *) FAIL=1;; esac; done
  if [ "$FAIL" = 0 ]; then echo "VERIFY : tout est conforme."; else echo "VERIFY : ÉCHEC — pour revenir à l'ancien .htaccess : deploy-preprod.sh rollback" >&2; exit 1; fi ;;
diag)
  # Diagnostic TEMPORAIRE (aucun secret affiché) : copie un script, l'appelle avec authentification, puis le supprime — même en cas d'erreur.
  remote "test -f ~/$REMOTE_DIR/$MARKER" || die "marqueur absent : cible non reconnue, abandon"
  DIAG=diag-lga-$(date +%s)-$RANDOM.php
  read -rs -p "Mot de passe de la recette (non affiché, non enregistré) : " PW; echo
  cleanup_diag(){ ssh -o BatchMode=yes "$SSH_ALIAS" "rm -f ~/$REMOTE_DIR/api/$DIAG" >/dev/null 2>&1 || true; unset PW; rm -rf "$WORK"; }
  trap cleanup_diag EXIT
  scp -q "$HERE/diag-preprod.php" "$SSH_ALIAS:$REMOTE_DIR/api/$DIAG"
  remote "chmod 644 ~/$REMOTE_DIR/api/$DIAG"
  secret_curl -H 'Accept: application/json' "$SITE_URL/api/$DIAG"
  echo "(script de diagnostic supprimé du serveur à la fin de la commande)" ;;
rollback)
  # Retour au .htaccess précédent la DERNIÈRE correction `htaccess` (même si `verify` échoue ensuite)
  last=$(ssh -o BatchMode=yes "$SSH_ALIAS" 'ls -1t ~/'"$BACKUP_DIR"'/htaccess.before-* 2>/dev/null | head -1') || true
  [ -n "$last" ] || die "aucune sauvegarde htaccess.before-* trouvée"
  echo "Restauration depuis : $last"
  remote "cp -p $last ~/$REMOTE_DIR/.htaccess"
  check_protection && echo "OK : ancien .htaccess rétabli (HTTPS : 401 + noindex)" || die "protection absente après retour : fermer l'accès (support OVH / manager)" ;;
passwd)
  # Renouvelle le mot de passe : saisie masquée ×2, ≥ 20 caractères, envoi par stdin SSH (jamais en argument), écriture atomique.
  read -rs -p "Nouveau mot de passe (≥ 20 caractères, non affiché) : " PW; echo
  read -rs -p "Confirmer : " PW2; echo
  [ "$PW" = "$PW2" ] || { unset PW PW2; die "les deux saisies diffèrent"; }
  [ "${#PW}" -ge 20 ] || { unset PW PW2; die "mot de passe trop court (20 caractères minimum)"; }
  remote "test -f $HTPASSWD_REMOTE" || { unset PW PW2; die ".htpasswd absent"; }
  remote "cp -p $HTPASSWD_REMOTE ~/$BACKUP_DIR/htpasswd.prev"
  printf '%s' "$PW" | ssh -o BatchMode=yes "$SSH_ALIAS" "php -r '\$p=rtrim(fgets(STDIN),\"\\n\"); echo \"recette:\".password_hash(\$p,PASSWORD_BCRYPT).\"\\n\";' > $HTPASSWD_REMOTE.new && chmod 604 $HTPASSWD_REMOTE.new && mv $HTPASSWD_REMOTE.new $HTPASSWD_REMOTE"
  code=$(secret_curl -o /dev/null -w '%{http_code}' "$SITE_URL/" || true)
  if [ "$code" = "200" ]; then echo "OK : nouveau mot de passe actif (200). Ancien fichier : ~/$BACKUP_DIR/htpasswd.prev (à supprimer après contrôle)."
  else echo "ÉCHEC ($code) : retour à l'ancien mot de passe" >&2; remote "cp -p ~/$BACKUP_DIR/htpasswd.prev $HTPASSWD_REMOTE && chmod 604 $HTPASSWD_REMOTE"; unset PW PW2; die "ancien mot de passe rétabli"; fi
  unset PW PW2 ;;
restore)
  remote "test -f ~/$BACKUP_DIR/htaccess.last" || die "aucune sauvegarde de protection"
  remote "cp -p ~/$BACKUP_DIR/htaccess.last ~/$REMOTE_DIR/.htaccess"; check_protection && echo "protection restaurée" || die "protection toujours absente" ;;
*) die "usage : init | sync <ref> | htaccess [ref] | verify | diag | rollback | passwd | restore" ;;
esac
