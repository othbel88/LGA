<?php
// Inscription à la lettre d'information — prévue avec Brevo en double confirmation (double opt-in).
// Aucune adresse n'est enregistrée sur le serveur web. Tant que Brevo n'est pas configuré, le script répond
// « not_configured » : aucune inscription, aucune fausse confirmation.
require __DIR__ . '/guard.php';
require __DIR__ . '/config.php';
header('Content-Type: application/json; charset=UTF-8');
guard('subscribe', 5, 3600);

function answer($code, $status) { http_response_code($code); echo json_encode(['status' => $status]); exit; }

$email = filter_var($_POST['email'] ?? '', FILTER_VALIDATE_EMAIL);
if (!$email || strlen($email) > 254) answer(422, 'invalid_email');

// Préproduction : la lettre d'information reste désactivée quoi que contienne la configuration (aucun contact réel ne doit être créé chez Brevo).
if (lga_is_preprod()) answer(503, 'not_configured');
$b = lga_config()['brevo'] ?? [];
if (empty($b['api_key']) || empty($b['list_id']) || empty($b['template_id']) || empty($b['redirect_url']) || !function_exists('curl_init')) {
  answer(503, 'not_configured');
}
$ch = curl_init('https://api.brevo.com/v3/contacts/doubleOptinConfirmation');
curl_setopt_array($ch, [
  CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 10,
  CURLOPT_HTTPHEADER => ['api-key: ' . $b['api_key'], 'Content-Type: application/json', 'Accept: application/json'],
  CURLOPT_POSTFIELDS => json_encode([
    'email' => $email, 'includeListIds' => [(int)$b['list_id']], 'templateId' => (int)$b['template_id'],
    'redirectionUrl' => $b['redirect_url'],
  ]),
]);
curl_exec($ch);
$code = (int)curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
curl_close($ch);
if ($code !== 201 && $code !== 204) { error_log('LGA subscribe.php: réponse Brevo ' . $code); answer(502, 'error'); }
answer(200, 'pending_confirmation');
