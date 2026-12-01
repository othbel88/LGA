<?php
// Chargement de la configuration serveur, TOUJOURS placée hors du dossier public.
// Emplacement : le fichier « lga-config.php » dans le dossier parent de la racine du site (voir docs de déploiement).
// Aucun secret ne doit être écrit dans les sources du site ni dans le dépôt Git.
function lga_config() {
  $f = getenv('LGA_CONFIG_FILE') ?: dirname($_SERVER['DOCUMENT_ROOT'] ?? __DIR__) . '/lga-config.php';
  $c = is_file($f) ? require $f : [];
  return is_array($c) ? $c : [];
}
