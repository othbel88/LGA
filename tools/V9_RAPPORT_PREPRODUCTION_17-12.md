# V9 — Rapport de préproduction réelle (17/12/2026, 22 h) — révision 6

## 1. État déclaré par Othmane [V = déclaré et vu sur sa capture / non revérifié par Claude]
Commit déployé `95fde451` (révision 5). `recette.legrandalcazar.com` (dossier `www-preprod`) créé ; DNS Wix pour la recette ; certificat Let's Encrypt actif ; SSH `lga-ovh` ; sauvegardes de la configuration OVH initiale (serveur + Mac) ; `deploy-preprod.sh init` et `sync` réussis ; contrôle d'intégrité : 0 différence ; formulaires en mode strict vers une adresse de test personnelle, Brevo désactivé ; HTTPS sans identifiants 401, avec identifiants 200 ; `X-Robots-Tag: noindex, nofollow, noarchive` ; 9 accueils en 200 ; affichage OK Mac + iPhone 4G.
Rien de cela n'a été reconstaté par Claude (réseau du bac à sable sans accès à la recette).

## 2. Anomalies
| N° | Gravité | Anomalie | Statut |
|---|---|---|---|
| 1 | **bloquante** (avant audit authentifié / diffusion de l'adresse) | HTTP sans identifiants → 401 au lieu de 301 vers HTTPS | cause identifiée, correction testée en local (79/79), **non appliquée** → `V9_CORRECTION_HTTPS_PREPROD.md` |
| 2 | corrigée par Othmane | 500 après authentification (AH01620 : `.htpasswd-lga` en 600 illisible par Apache) → 604 | documents mis à jour (604) ; fichier hors docroot |
| 3 | à traiter après 1 | mot de passe de recette saisi/affiché en terminal et capture partagée : à renouveler | `deploy-preprod.sh passwd` prêt |
| 4 | non bloquante | HSTS `max-age=31536000` envoyé sur la recette (hôte de test) | à raccourcir si possible ; sans effet sur la production |
| 5 | non bloquante, à vérifier | PHP OVH lit-il `lga-config-preprod.php` (600) ? sinon formulaires → 503 (sans e-mail) | test avec autorisation |
| 6 | information | les règles dépendant de l'hôte (anciens sous-domaines, `he.`) ne se testent pas sur recette | à vérifier après bascule |

## 3. Tests réellement exécutés / à faire
| Test | Où | Résultat |
|---|---|---|
| test_site (261 pages), test_redirects (714), test_a11y (74), test_forms (104) | local, build prod34 | 20/20, 714/714, 74/74, 104/104 (dernier passage) |
| test_preprod_htaccess (correction HTTPS) | local, hôte virtuel temporaire | **79/79** |
| Audit distant lecture seule (script `audit_preprod.py`) | OVH réel | **à faire** (Othmane, après correction) ; essai local 44/45 |
| Formulaires réels vers l'adresse de test | OVH réel | **à faire, sur autorisation** |
| Lighthouse / responsive distant complet | OVH réel | **à faire** |

## 4. Différences local / OVH
Voir le tableau du §5 de `V9_CORRECTION_HTTPS_PREPROD.md` (répartiteur de charge, uid et permissions du fichier de mots de passe, `<If>`/mod_headers, `mail()`, règles par hôte, canonical vers la production).

## 5. Suite
Autorisation d'Othmane → (1) correction `.htaccess` (script, retour automatique) → (2) `verify` → (3) renouvellement du mot de passe → (4) audit distant → (5) test d'un formulaire (avec autorisation). Ensuite seulement les étapes P5–P6 du planning. Aucune opération sur Wix, DNS, production, `main`, HotelRunner, messagerie, LGA Facturation, LGA Pilot.
