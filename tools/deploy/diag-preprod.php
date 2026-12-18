<?php
// DIAGNOSTIC TEMPORAIRE de la préproduction — copié puis supprimé par « deploy-preprod.sh diag ». Jamais dans le dépôt du site.
// Ne révèle AUCUN secret : jamais de contenu du fichier de configuration, d'adresse e-mail, de clé ou de mot de passe — seulement
// des booléens, des noms de variables et des permissions. Protégé par l'authentification de la recette ET refusé hors hôte recette.
header('Content-Type: application/json; charset=UTF-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
$host = strtolower(preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? ''));
if (strpos($host, 'recette.') !== 0) { http_response_code(404); exit; }
require __DIR__ . '/config.php';

$out = ['php' => PHP_VERSION, 'sapi' => PHP_SAPI, 'open_basedir' => ini_get('open_basedir') ?: '(aucune)',
        'document_root' => $_SERVER['DOCUMENT_ROOT'] ?? null, 'script_dir' => __DIR__,
        'euid' => function_exists('posix_geteuid') ? posix_geteuid() : null,
        'https_var' => $_SERVER['HTTPS'] ?? null, 'x_forwarded_proto' => $_SERVER['HTTP_X_FORWARDED_PROTO'] ?? null];

// Visibilité des variables posées par le .htaccess (SetEnv), source par source
$vars = [];
foreach (['LGA_PREPROD', 'LGA_CONFIG_FILE'] as $n) {
  $vars[$n] = [
    'getenv' => getenv($n) !== false && getenv($n) !== '',
    '_SERVER' => isset($_SERVER[$n]), '_SERVER_REDIRECT' => isset($_SERVER['REDIRECT_' . $n]),
    '_ENV' => isset($_ENV[$n]),
  ];
}
$vars['LGA_CONFIG_FILE']['valeur_nom_de_fichier'] = lga_env('LGA_CONFIG_FILE') !== '' ? basename(lga_env('LGA_CONFIG_FILE')) : null;
$out['variables'] = $vars;
$out['lga_is_preprod'] = lga_is_preprod();

// Candidats : existence, lisibilité, droits, propriétaire (sans lire le contenu)
$cands = [];
foreach (lga_config_candidates() as $f) {
  $d = dirname($f);
  $cands[] = ['fichier' => basename($f), 'dossier_parent' => $d, 'dossier_traversable' => @is_executable($d),
              'existe' => @file_exists($f), 'est_fichier' => @is_file($f), 'lisible' => @is_readable($f),
              'droits' => @file_exists($f) ? substr(sprintf('%o', fileperms($f)), -4) : null,
              'proprietaire' => @file_exists($f) ? fileowner($f) : null];
}
$out['candidats'] = $cands;

// Configuration effectivement chargée : booléens uniquement
$c = lga_config();
$t = $c['test_address'] ?? '';
$out['config'] = ['chargee' => $c !== [], 'strict_test_routing' => !empty($c['strict_test_routing']),
                  'adresse_de_test_valide' => is_string($t) && (bool)filter_var($t, FILTER_VALIDATE_EMAIL)
                     && strtolower($t) !== 'legrandalcazar@gmail.com' && !preg_match('/@([a-z0-9-]+\.)*legrandalcazar\.com$/i', $t),
                  'mail_from_defini' => !empty($c['mail_from']), 'brevo_present' => !empty($c['brevo'])];

// Envoi d'e-mails : réglages PHP (aucun envoi n'est effectué par ce script)
$out['mail'] = ['mail_disponible' => function_exists('mail') && !in_array('mail', array_map('trim', explode(',', (string)ini_get('disable_functions'))), true),
                'sendmail_path_defini' => (bool)ini_get('sendmail_path'), 'sendmail_from_defini' => (bool)ini_get('sendmail_from'),
                'force_extra_parameters_defini' => (bool)ini_get('mail.force_extra_parameters')];
// Dossier d'état anti-abus : doit être inscriptible par PHP
$rl = __DIR__ . '/.rl';
$out['rl'] = ['existe' => is_dir($rl), 'inscriptible' => is_dir($rl) && is_writable($rl)];
echo json_encode($out, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES), "\n";
