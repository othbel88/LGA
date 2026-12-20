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
if (!$email || strlen($email) > 254 || preg_match('/[\r\n,;<>]/', $email)) $errors[] = 'email';
if ($message === '') $errors[] = 'message';
if ($date !== '' && $dateEnd !== '' && $dateEnd <= $date) $errors[] = 'date_fin';
if ($errors) { http_response_code(422); echo json_encode(['ok' => false, 'fields' => $errors]); exit; }

$config = lga_config();
// Mode strict de préproduction (hôte « recette. », variable LGA_PREPROD ou clé de configuration) : l'absence ou l'échec d'un signal
// ne rouvre jamais le repli vers l'adresse de production.
$strict = !empty($config['strict_test_routing']) || lga_is_preprod()
          || basename(dirname(__DIR__)) === 'www-preprod' || is_file(dirname(__DIR__) . '/.deploy-marker');
if ($strict) {
  // Mode PRÉPRODUCTION : un seul destinataire de test, valide, qui n'est ni l'adresse par défaut ni une adresse du domaine.
  // Absente, invalide ou interdite => AUCUN envoi et AUCUN repli vers l'adresse de production.
  $t = $config['test_address'] ?? '';
  $ok = is_string($t) && strlen($t) <= 254 && filter_var($t, FILTER_VALIDATE_EMAIL)
        && strtolower($t) !== 'legrandalcazar@gmail.com' && !preg_match('/@([a-z0-9-]+\.)*legrandalcazar\.com$/i', $t)
        && !preg_match('/[\r\n,;<>]/', $t);
  if (!$ok) { error_log('LGA contact.php: mode préproduction sans adresse de test valide, envoi bloqué'); http_response_code(503); echo json_encode(['ok' => false, 'error' => 'preprod_not_configured']); exit; }
  $to = $t;
} else {
  $to = 'contact@legrandalcazar.com';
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
// Envoi répété à l'identique (double clic, retour arrière) : confirmé au visiteur, mais non renvoyé pendant 10 minutes.
$seen = __DIR__ . '/.rl/dup_' . hash('sha256', implode("\x1f", [$to, $cat, $item, $name, $email, $phone, $date, $dateEnd, $time, $people, $message]));
if (is_file($seen) && filemtime($seen) > time() - 600) { echo json_encode(['ok' => true, 'duplicate' => true]); exit; }
$password = $strict
  ? @file_get_contents(dirname(__DIR__, 2) . '/.lga-smtp-preprod')
  : ($config['smtp_password'] ?? getenv('LGA_SMTP_PASSWORD'));
$ok = lga_send_ovh($to, $email, $cat, $subject, implode("\n", $lines), $password);
unset($password);
if ($ok) @touch($seen);
http_response_code($ok ? 200 : 500);
echo json_encode(['ok' => (bool)$ok]);

// Un seul transport pour toutes les catégories. Aucun repli sur mail().
function lga_send_ovh($to, $reply, $category, $subject, $body, $password) {
  if (!is_string($password) || $password === '' || !function_exists('curl_init')
      || !in_array('smtps', curl_version()['protocols'], true)) {
    error_log('LGA contact: SMTP indisponible ou non configuré');
    return false;
  }
  $from = 'website@legrandalcazar.com';
  $stream = fopen('php://memory', 'w+b');
  if (!$stream) return false;
  try {
    // Limiter chaque mot MIME à 72 caractères, sans couper un caractère UTF-8.
    $words = [];
    while ($subject !== '') {
      $part = mb_strcut($subject, 0, 45, 'UTF-8');
      if ($part === false || $part === '') return false;
      $words[] = '=?UTF-8?B?' . base64_encode($part) . '?=';
      $subject = substr($subject, strlen($part));
    }
    $data = implode("\r\n", [
      'Date: ' . date(DATE_RFC2822),
      'Message-ID: <' . bin2hex(random_bytes(16)) . '@legrandalcazar.com>',
      "From: Le Grand Alcazar Website <$from>",
      "To: <$to>",
      "Reply-To: <$reply>",
      'Subject: ' . implode("\r\n ", $words),
      'MIME-Version: 1.0',
      'Content-Type: text/plain; charset=UTF-8',
      'Content-Transfer-Encoding: base64',
      "X-LGA-Category: $category", '',
      chunk_split(base64_encode(preg_replace('/\r\n?|\n/', "\r\n", $body)), 76, "\r\n")
    ]);
    if (fwrite($stream, $data) !== strlen($data) || !rewind($stream)) return false;
    $smtp = curl_init('smtps://smtp.mail.ovh.net:465');
    if (!$smtp || !curl_setopt_array($smtp, [
      CURLOPT_USERNAME => $from, CURLOPT_PASSWORD => $password,
      CURLOPT_SSL_VERIFYPEER => true, CURLOPT_SSL_VERIFYHOST => 2,
      CURLOPT_SSLVERSION => CURL_SSLVERSION_TLSv1_2,
      CURLOPT_CONNECTTIMEOUT => 8, CURLOPT_TIMEOUT => 25,
      CURLOPT_MAIL_FROM => "<$from>", CURLOPT_MAIL_RCPT => ["<$to>"],
      CURLOPT_UPLOAD => true, CURLOPT_INFILE => $stream,
      CURLOPT_INFILESIZE => strlen($data), CURLOPT_RETURNTRANSFER => true,
    ])) return false;
    $result = curl_exec($smtp);
    $code = curl_getinfo($smtp, CURLINFO_RESPONSE_CODE);
    if ($result !== false && $code === 250) return true;
    error_log('LGA contact: échec SMTP, curl=' . curl_errno($smtp) . ', code=' . (int)$code);
    return false;
  } catch (Throwable $e) {
    error_log('LGA contact: erreur interne de transport SMTP');
    return false;
  } finally {
    unset($smtp);
    fclose($stream);
  }
}
