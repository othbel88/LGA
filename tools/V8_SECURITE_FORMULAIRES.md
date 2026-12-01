# Formulaires, newsletter, mesure et confidentialité du dépôt — V8

## Demandes (contact et prestations) — `api/contact.php`

| Identifiant | Libellé reçu par l'équipe | Événement après envoi réussi |
| --- | --- | --- |
| `general` | Contact général | `contact_request` |
| `reservation` | Réservation | `booking_request` |
| `restaurant` | Restaurant | `restaurant_request` |
| `bien-etre` | Bien-être | `wellbeing_request` |
| `experiences` | Expériences | `experience_request` |
| `transfert` | Transfert | `transfer_request` |
| `offre` | Offre de séjour | `quote_request` |
| `tarif` | Garantie d'alignement tarifaire | `contact_request` |
| `partenariat` | Partenariat | `contact_request` |
| `autre` | Autre demande | `contact_request` |

- L'identifiant figure dans l'objet (libellé), le corps et l'en-tête `X-LGA-Category`, quelle que soit la langue.
- Dates : « date souhaitée » ; « arrivée / départ » pour `reservation`, `offre`, `tarif` (départ postérieur exigé).
- Obligatoires : sujet, nom, e-mail, message. Contrôle côté navigateur et côté serveur.
- Protections : POST uniquement, champ piège, même origine, 5 envois par heure et par adresse IP,
  envoi identique non renvoyé pendant 10 minutes. Empreintes temporaires dans `api/.rl/` (accès refusé).
- En cas d'échec, la saisie reste dans le formulaire et un e-mail prérempli est proposé.
- Tout arrive à l'adresse actuelle. Les adresses prévues (réservations, restaurant, conciergerie,
  direction, confidentialité) ne sont à renseigner qu'après leur création.

## Configuration serveur (hors du dossier public)

Fichier `lga-config.php` placé dans le dossier **parent** de la racine du site (ou chemin donné par la
variable d'environnement `LGA_CONFIG_FILE`). Il n'est jamais ajouté au dépôt.

```php
<?php return [
  'routing' => [ /* 'restaurant' => 'adresse créée et vérifiée', */ ],
  'brevo'   => [ /* 'api_key' => '', 'list_id' => 0, 'template_id' => 0,
                    'redirect_url' => 'https://www.legrandalcazar.com/?newsletter=confirmed', */ ],
];
```

## Newsletter — `api/subscribe.php`

- Aujourd'hui : réponse « bientôt disponible » ; **aucune adresse n'est enregistrée** et aucune confirmation n'est affichée.
- Activation : renseigner les quatre valeurs `brevo`, créer dans Brevo la liste et le modèle de double
  confirmation, mettre `?newsletter=confirmed` dans l'adresse de redirection, tester avec une adresse de l'équipe.
- Ensuite : mettre à jour les politiques de confidentialité et de cookies (Brevo passe de « prévu » à « utilisé »).
- Turnstile : non intégré. À son activation, ajouter la vérification côté serveur, la CSP (`CSP.md`) et
  mettre à jour les deux politiques.

## Événements préparés (`window.dataLayer`, aucun outil actif)

`room_view`, `hotelrunner_click`, `whatsapp_click`, `phone_click`, `email_click`, les événements du tableau
ci-dessus et `newsletter_confirmed` (retour du lien de confirmation ; le paramètre est retiré de l'adresse).

- Identifiés par la destination du lien ou par l'identifiant stable, jamais par un texte traduit.
- Aucune donnée personnelle (ni nom, ni e-mail, ni numéro, ni message).
- Un clic vers le moteur de réservation n'est pas une réservation ; un clic WhatsApp est un événement distinct.
- Les événements de demande ne sont émis qu'après une réponse positive du serveur ; un doublon n'est pas recompté.
- `newsletter_confirmed` repose sur l'adresse de retour : elle peut être ouverte à la main, ne pas l'utiliser
  comme chiffre de référence (le compte Brevo fait foi).
- Toute transmission à un outil devra respecter le consentement.

## Dépôt GitHub public

- Le dépôt reste public à ce stade (consigne de la direction). Il ne contient ni liste d'abonnés, ni fichier
  de configuration, ni clé d'accès.
- N'y ajouter aucun secret, contrat d'agence, donnée client ou document interne sensible.
- `noindex` et les aperçus via un service tiers ne protègent pas la confidentialité.
- Quand la préproduction OVHcloud protégée existera : proposer à la direction de passer le dépôt en privé
  et de publier les aperçus depuis OVHcloud. L'historique Git n'est pas réécrit sans demande explicite.
- Séparation : seul le résultat du build est mis en ligne ; `tools/` (sources et notes) n'est pas à copier
  dans le dossier public.
