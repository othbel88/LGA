# Politique de sécurité du contenu (CSP) — V8

Source : `build-sources/src/.htaccess`. Au build, `harden_csp()` remplace `'unsafe-inline'` de `script-src`
par les empreintes sha256 des scripts intégrés aux pages.

## Politique actuelle

| Directive | Valeur | Raison |
| --- | --- | --- |
| `default-src` | `'self'` | tout vient du site |
| `script-src` | `'self'` + empreintes | aucun script tiers |
| `style-src` | `'self' 'unsafe-inline'` | attributs `style` utilisés par les pages (délais d'apparition, cadrages) |
| `font-src` | `'self'` | polices hébergées par le site |
| `img-src` | `'self' data:` | `data:` : petits motifs SVG de la feuille de style |
| `media-src` | `'self'` | vidéo de visite hébergée par le site |
| `frame-src` | `maps.google.com`, `www.google.com` | carte, chargée **uniquement après un clic** sur la page Contact |
| `connect-src` | `'self'` | formulaires `/api/` et liste des photos du diaporama |
| `form-action`, `base-uri`, `frame-ancestors` | `'self'` | |
| `object-src` | `'none'` | |

Le moteur HotelRunner s'ouvre par un lien : aucune autorisation CSP nécessaire.
L'adresse et le lien d'itinéraire restent visibles sans charger la carte.

## Ajouts à faire seulement à l'activation d'un outil

N'ajouter que les lignes de l'outil réellement activé, chargé **après consentement** quand il est
facultatif. Le code d'initialisation va dans un fichier de `/js/` (pas de script en ligne).
Domaines relevés dans les documentations des éditeurs le 1er décembre 2026 : les revérifier le jour de
l'activation, puis contrôler la console du navigateur (violations CSP).

| Outil | `script-src` | `img-src` | `connect-src` | `frame-src` |
| --- | --- | --- | --- | --- |
| Google Analytics 4 (sans fonctions publicitaires) | `https://www.googletagmanager.com` | `https://www.googletagmanager.com https://*.google-analytics.com` | `https://www.googletagmanager.com https://*.google-analytics.com https://*.google.com` | — |
| Google Ads (conversions, reciblage) | `https://www.googletagmanager.com https://www.googleadservices.com https://www.google.com https://googleads.g.doubleclick.net https://pagead2.googlesyndication.com` | `https://*.google.com https://*.g.doubleclick.net` + domaines Google nationaux indiqués par le guide | `https://*.google.com https://*.g.doubleclick.net` | `https://www.googletagmanager.com` |
| Meta Pixel | `https://connect.facebook.net` | `https://www.facebook.com` | `https://www.facebook.com` (à confirmer à l'activation) | — |
| Cloudflare Turnstile | `https://challenges.cloudflare.com` | — | — | `https://challenges.cloudflare.com` |
| Brevo (double confirmation) | aucun | aucun | aucun | aucun |

Brevo est appelé par le serveur (`api/subscribe.php`) : le navigateur ne contacte pas Brevo.

Références : <https://developers.google.com/tag-platform/security/guides/csp> ·
<https://developers.cloudflare.com/turnstile/reference/content-security-policy/> ·
<https://developers.facebook.com/docs/meta-pixel/advanced>

## Autres en-têtes

`X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`, `Permissions-Policy` (caméra, micro,
position et paiement désactivés), HSTS en HTTPS. À contrôler sur la préproduction OVHcloud
(modules Apache `headers` actifs).
