<?php
// Chargement de la configuration serveur, TOUJOURS placée hors du dossier public.
// Production : « lga-config.php » dans le dossier parent de la racine du site (voir docs de déploiement).
// Préproduction (hôte « recette. » ou variable LGA_PREPROD) : UNIQUEMENT « lga-config-preprod.php », même emplacement.
// Aucun secret ne doit être écrit dans les sources du site ni dans le dépôt Git.

// Lecture d'une variable posée par le serveur (SetEnv) : selon l'hébergeur elle arrive par getenv(), par $_SERVER ou, après une
// réécriture interne, avec le préfixe REDIRECT_. Les en-têtes envoyés par un client sont toujours préfixés HTTP_ : ils ne peuvent
// pas se faire passer pour ces variables.
function lga_env($name) {
  foreach ([getenv($name), $_SERVER[$name] ?? null, $_SERVER['REDIRECT_' . $name] ?? null, $_ENV[$name] ?? null] as $v) {
    if (is_string($v) && $v !== '') return $v;
  }
  return '';
}

// Vrai si la requête vise la préproduction : nom d'hôte « recette. » OU variable LGA_PREPROD posée par le .htaccess de recette.
// Chaque signal suffit : aucun n'est nécessaire, donc la perte d'une variable d'environnement ne rouvre jamais la production.
function lga_is_preprod() {
  $host = strtolower(preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? ''));
  return strpos($host, 'recette.') === 0 || lga_env('LGA_PREPROD') !== '';
}

// Emplacements candidats, dans l'ordre. Chemin déterministe de repli : le dossier parent de la racine web (…/www-preprod → …/),
// calculé de deux façons indépendantes (DOCUMENT_ROOT, puis position de ce script) pour résister à une racine mal renseignée.
function lga_config_candidates() {
  $pre = lga_is_preprod();
  $name = $pre ? 'lga-config-preprod.php' : 'lga-config.php';
  $out = [];
  $env = lga_env('LGA_CONFIG_FILE');
  // Le fichier indiqué par la variable n'est retenu que s'il porte le nom attendu pour l'environnement : une variable perdue,
  // erronée ou mal copiée ne peut ainsi pas faire charger la configuration de production depuis la préproduction.
  if ($env !== '' && basename($env) === $name) $out[] = $env;
  if (!empty($_SERVER['DOCUMENT_ROOT'])) $out[] = dirname(rtrim($_SERVER['DOCUMENT_ROOT'], '/')) . '/' . $name;
  $out[] = dirname(__DIR__, 2) . '/' . $name;
  return array_values(array_unique($out));
}

function lga_config() {
  foreach (lga_config_candidates() as $f) {
    if (@is_file($f) && @is_readable($f)) {
      $c = @include $f;
      return is_array($c) ? $c : [];
    }
  }
  return [];
}
