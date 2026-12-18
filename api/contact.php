<?php
// Demandes envoyées par le formulaire de contact et la fenêtre de demande de prestation.
require __DIR__ . '/guard.php';
require __DIR__ . '/config.php';
header('Content-Type: application/json; charset=UTF-8');
guard('contact', 5, 3600); // limite : 5 envois par heure et par adresse IP (les essais refusés comptent aussi)

// Identifiants stables (identiques dans les neuf langues) => libellé dans le message reçu par l'équipe.
$categories = [
  'general' => 'Contact général', 'reservation' => 'Réservation', 'restaurant' => 'Restaurant', 'bien-etre' => 'Bien-être',
  'experiences' => 'Expériences', 'transfert' => 'Transfert', 'offre' => 'Offre de séjour',
  'tarif' => 'Garantie d’alignement tarifaire', 'partenariat' => 'Partenariat', 'autre' => 'Autre demande',
];
// Routage : tout arrive à l'adresse actuelle. Les adresses professionnelles prévues (reservations@, restaurant@,
// conciergerie@, direction@, privacy@legrandalcazar.com) ne seront renseignées dans lga-config.php, clé « routing »,
// qu'après leur création et leur vérification.
$default = 'legrandalcazar@gmail.com';

function field($name, $max) {
  $v = $_POST[$name] ?? '';
  if (!is_string($v)) return '';
  return mb_substr(trim(preg_replace('/[\r\n\t]+/', ' ', strip_tags($v))), 0, $max);
}
$cat = field('categorie', 40); if (!isset($categories[$cat])) $cat = 'autre';
$name = field('prenom', 120);
$email = filter_var($_POST['email'] ?? '', FILTER_VALIDATE_EMAIL);
$phone = field('phone', 40);
$message = isset($_POST['message']) && is_string($_POST['message']) ? mb_substr(trim(strip_tags($_POST['message'])), 0, 5000) : '';
$item = preg_replace('/[^a-z0-9-]/', '', field('prestation', 60));
$date = field('date', 10); if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', $date)) $date = '';
$dateEnd = field('date_fin', 10); if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', $dateEnd)) $dateEnd = '';
$stay = in_array($cat, ['reservation', 'offre', 'tarif'], true); // demandes de séjour : arrivée et départ
if (!$stay) $dateEnd = '';
$time = field('heure', 5); if (!preg_match('/^\d{2}:\d{2}$/', $time)) $time = '';
$people = (int)field('people', 3); if ($people < 1 || $people > 30) $people = 0;
$lang = field('lang', 2); if (!in_array($lang, ['fr','en','es','it','de','ar','zh','ko','ru'], true)) $lang = '';

$errors = [];
if ($name === '') $errors[] = 'prenom';
if (!$email || strlen($email) > 254) $errors[] = 'email';
if ($message === '') $errors[] = 'message';
if ($date !== '' && $dateEnd !== '' && $dateEnd <= $date) $errors[] = 'date_fin';
if ($errors) { http_response_code(422); echo json_encode(['ok' => false, 'fields' => $errors]); exit; }

$config = lga_config();
// Mode strict de préproduction (hôte « recette. », variable LGA_PREPROD ou clé de configuration) : l'absence ou l'échec d'un signal
// ne rouvre jamais le repli vers l'adresse de production.
$strict = !empty($config['strict_test_routing']) || lga_is_preprod();
if ($strict) {
  // Mode PRÉPRODUCTION : un seul destinataire de test, valide, qui n'est ni l'adresse par défaut ni une adresse du domaine.
  // Absente, invalide ou interdite => AUCUN envoi et AUCUN repli vers l'adresse de production.
  $t = $config['test_address'] ?? '';
  $ok = is_string($t) && strlen($t) <= 254 && filter_var($t, FILTER_VALIDATE_EMAIL)
        && strtolower($t) !== strtolower($default) && !preg_match('/@([a-z0-9-]+\.)*legrandalcazar\.com$/i', $t)
        && !preg_match('/[\r\n,;<>]/', $t);
  if (!$ok) { error_log('LGA contact.php: mode préproduction sans adresse de test valide, envoi bloqué'); http_response_code(503); echo json_encode(['ok' => false, 'error' => 'preprod_not_configured']); exit; }
  $to = $t;
} else {
  $to = $config['routing'][$cat] ?? $default;
  if (!filter_var($to, FILTER_VALIDATE_EMAIL)) $to = $default;
}
$label = $categories[$cat];
$subject = '[' . $label . '] Demande du site — ' . $name;
$lines = ['Catégorie : ' . $label . ' (' . $cat . ')'];
if ($item !== '') $lines[] = 'Prestation : ' . $item;
$lines[] = 'Nom : ' . $name;
$lines[] = 'E-mail : ' . $email;
if ($phone !== '') $lines[] = 'Téléphone : ' . $phone;
if ($date !== '') $lines[] = ($stay ? 'Arrivée : ' : 'Date souhaitée : ') . $date . ($time !== '' ? ' à ' . $time : '');
if ($dateEnd !== '') $lines[] = 'Départ : ' . $dateEnd;
if ($people) $lines[] = 'Nombre de personnes : ' . $people;
if ($lang !== '') $lines[] = 'Langue du site : ' . $lang;
$lines[] = '';
$lines[] = $message;
$from = 'no-reply@legrandalcazar.com';
if ($strict && is_string($config['mail_from'] ?? null) && filter_var($config['mail_from'], FILTER_VALIDATE_EMAIL) && !preg_match('/[\r\n,;<>]/', $config['mail_from'])) $from = $config['mail_from'];
$headers = "From: Site Le Grand Alcazar <$from>\r\nReply-To: $email\r\nMIME-Version: 1.0\r\n"
         . "Content-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\nX-LGA-Category: $cat";
// Envoi répété à l'identique (double clic, retour arrière) : confirmé au visiteur, mais non renvoyé pendant 10 minutes.
$seen = __DIR__ . '/.rl/dup_' . hash('sha256', implode("\x1f", [$cat, $item, $name, $email, $phone, $date, $dateEnd, $time, $people, $message]));
if (is_file($seen) && filemtime($seen) > time() - 600) { echo json_encode(['ok' => true, 'duplicate' => true]); exit; }
$ok = mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', implode("\n", $lines), $headers);
if ($ok) @touch($seen);
http_response_code($ok ? 200 : 500);
echo json_encode(['ok' => (bool)$ok]);
