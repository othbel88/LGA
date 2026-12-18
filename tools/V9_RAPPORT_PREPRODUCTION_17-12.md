# V9 — Rapport de préproduction réelle (17/12/2026, 22 h) — révisions 6 et 7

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


---
# Révision 7 (17/12/2026, 23 h) — rapprochement avec les vérifications Google / OVH de ChatGPT

Principe suivi : ne pas refaire l'existant ; prouver, corriger le manquant, signaler ce qui dépend d'Othmane. Détail Google : `V9_GSC_ANALYTICS_CONVERSIONS.md`. Détail HTTPS : `V9_CORRECTION_HTTPS_PREPROD.md` (§8). Mode d'emploi audit : `V9_AUDIT_PREPRODUCTION.md`.

## Tests réellement exécutés — 17/12/2026 vers 22 h 55, sur le build de développement construit depuis la base `74719d80` + modifications de cette révision (build `prod35`, servi par l'Apache local ; commit **11337759**)
| Suite | Résultat |
|---|---|
| `test_site` | 20/20 — 261 pages |
| `test_redirects` | 714/714 — 233 anciennes adresses |
| `test_a11y` | 74/74 |
| `test_forms` | 104/104 |
| `test_preprod_htaccess` (nouvel `.htaccess`, footer HSTS) | 80/80 |
| `test_analytics` (**nouveau** : GA4/consentement/événements ; Google intercepté, jamais contacté) | 13/13 |
| `test_visual --quick` | 440 affichages, 99 pages, 0 problème |
| `audit_preprod.py` en local | OK 58 · ÉCHEC 0 · IGNORÉ 0 · NON APPLICABLE 3 ; essai négatif (page inexistante injectée) → 1 ÉCHEC détecté |
Non exécutés : tout test distant (sandbox sans accès à `recette.`), Lighthouse, Android, tests sur appareils.

## Synthèse par catégorie
| Catégorie | Élément | Fichier | Preuve / test | Résultat | Action restante |
|---|---|---|---|---|---|
| Déjà réalisé et vérifié | Balise Search Console dans l'accueil FR | `build.py` (`GSC_VERIFICATION`), `index.html` | grep sur le fichier généré : 1 occurrence, jeton identique à Wix | ✅ | aucune |
| Déjà réalisé et vérifié | `/en-gb`, `/es-es` → 301 vers `/en/`, `/es/` ; 10 URL prioritaires mappées (1 saut, pas de chaîne) | `redirects.py`, CSV | `test_redirects` 714/714 + table du doc GSC | ✅ | test distant |
| Déjà réalisé et vérifié | Mode strict des formulaires (aucun repli vers Gmail, 503 si config absente, Brevo vide) | `api/contact.php` | `test_forms` 104/104 | ✅ | essai réel (autorisation) |
| Déjà réalisé et vérifié | Consentement GA4 (bloqué avant choix / refus / recette) | `cookie_consent.js.tmpl` | `test_analytics` 13/13 | ✅ | aucune |
| Déjà réalisé et vérifié | Production sans `noindex`, sans Basic, sans variable de recette | `.htaccess` du build | grep = 0 ; l'en-tête de recette est un fichier séparé du déploiement | ✅ | aucune |
| Déjà réalisé mais à vérifier sur OVH | Accueils 9 langues, noindex, 401/200, intégrité | déclaré par Othmane | non revérifié | [V] | `verify` + audit |
| Corrigé pendant cette intervention | Intégration GA4 **configurable et inactive sans identifiant**, chargement conditionné au consentement et à l'hôte officiel, CSP élargie seulement si identifiant | `cookie_consent.js.tmpl`, `build.py` | `test_analytics`, build avec identifiant factice `G-TEST123456` | ✅ | fournir l'identifiant réel |
| Corrigé pendant cette intervention | Événement `content_view`, relais `gtag` | `main.js` | `test_analytics`, `test_a11y` | ✅ | aucune |
| Corrigé pendant cette intervention | HSTS 300 s en préproduction (production inchangée) | `htaccess.preprod.footer`, script | `test_preprod_htaccess` | ✅ | installer avec la correction |
| Corrigé pendant cette intervention | `verify` : essais en-têtes forgés avec identifiants fictifs, HSTS, fichiers ; `rollback` | `deploy-preprod.sh` | test simulé de `rollback`, `bash -n` | ✅ local | exécution OVH (autorisation) |
| Corrigé pendant cette intervention | Audit : statuts OK/ÉCHEC/IGNORÉ/NON APPLICABLE, liste de pages fournie, hreflang réciproques, OG, JSON-LD, 404 multilingues | `audit_preprod.py`, `pages_expected.txt` | essais local positif et négatif | ✅ | exécution sur Mac |
| À configurer par moi (Othmane) | Identifiant de mesure GA4 réel (réutiliser `258005984` si vide et lui appartenant, après vérification des propriétés) | — | — | — | création du flux Web, fourniture du `G-…` |
| À configurer par moi | Validation DNS Search Console | — | — | — | plus tard, après stabilisation |
| À tester après autorisation | Correction HTTPS sur OVH + `verify` + `passwd` | script | — | — | **feu vert** |
| À tester après autorisation | Envoi d'un formulaire par catégorie vers l'adresse de test | protocole du doc audit | — | — | **autorisation explicite** |
| Non bloquant | Anciens sous-domaines et `he.` non testables sur recette ; destinations « médina » sans ancre ; en-tête X-Forwarded-Proto non prouvé assaini (conception sûre) ; 9 jeux de textes cookies à relire à l'œil | divers | — | — | après bascule / essais appareils |
| Bloquant avant production | HTTP→HTTPS de la recette non corrigé sur OVH ; mot de passe à renouveler ; audit distant à passer ; test formulaire réel ; accessibilité/Lighthouse sur appareils | — | — | — | voir ordre ci-dessous |

## Contradictions détectées dans les anciens documents (corrigées ou signalées)
1. `V9_PREPARATION_OVH.md` donnait `chmod 600` pour `.htpasswd-lga` ; **604** requis sur OVH (corrigé en rév. 6).
2. Le rapport rév. 6 annonçait « 44/45 » pour l'audit local ; ce « réussi » comptait comme succès un contrôle non applicable (noindex hors recette) : remplacé par le décompte à 4 statuts.
3. Rév. 6 : « HSTS à raccourcir si possible » ; désormais **corrigé** (300 s, footer) mais non encore installé sur OVH.
4. Rév. 6 indiquait « dernier passage » des suites sur le build `prod34` ; remplacé par les résultats du jour ci-dessus.
5. Les textes cookies/confidentialité disent « Google Analytics 4 prévu, pas encore actif » : **exact** et conservé (aucun identifiant n'est configuré) ; à modifier le jour de l'activation.

## Faits Google / OVH relayés (non revérifiés par Claude)
Search Console, Analytics (propriété `258005984`, aucun flux), absence de Tag Manager : `V9_GSC_ANALYTICS_CONVERSIONS.md`. OVH : domaine actif, renouvellement automatique, expiration **22/01/2027**, carte valide jusqu'à 09/2031, verrouillage de transfert actif, DNS `ns6/ns7.wixdns.net` (zone OVH non autoritaire), `MXPLAN 100` sans boîte, 1 redirection `postmaster@` → compte personnel, DKIM désactivé, diagnostic MX : les MX actifs ne pointent pas vers OVH (attendus `mx1/mx2/mx3.mail.ovh.net`, priorités 1/5/100 ; CNAME DKIM `ovhmo-selector-1/2`). **La délivrabilité n'est pas vérifiée**, rien n'est modifié ; la messagerie reste un chantier indépendant. **Point de vigilance daté : le domaine expire le 22/01/2027, soit dans cinq semaines** : le renouvellement automatique est actif et la carte valide, mais à surveiller (facture, échec de prélèvement) avant la bascule.

## Ordre des prochaines opérations
1. (Othmane) autoriser la correction HTTPS → `deploy-preprod.sh htaccess` → `verify` → `rollback` si échec.
2. `passwd` (renouvellement).
3. Audit distant `audit_preprod.py` (commande dans `V9_AUDIT_PREPRODUCTION.md`).
4. Autorisation formulaires → un envoi par catégorie vers l'adresse de test.
5. Essais appareils + Lighthouse ; tests HotelRunner manuels (sans réservation).
6. Identifiant GA4 réel → build → recette → validation.
7. Seulement ensuite : P5–P6 du planning (bascule), Search Console après bascule.
Temps de travail restant estimé (effectif, hors attentes) : correction + vérifications ≈ 0,75 h ; audit distant et lecture ≈ 1 h ; formulaires ≈ 0,5 h ; appareils/Lighthouse/HotelRunner ≈ 2 h ; mise en service GA4 ≈ 0,75 h ; documents de clôture ≈ 0,5 h → **≈ 5,5 h** avant que la préproduction soit déclarée prête.

---
# Révision 8 (18/12/2026) — formulaires de la recette
Anomalie **bloquante** : POST authentifié → 503 `preprod_not_configured`. Cause : configuration de préproduction non retrouvée par PHP (chemin par défaut inexistant, `SetEnv` éventuellement non transmis). Corrigé dans le code (chemin déterministe, isolation production/recette, newsletter bloquée en recette, lien de secours retiré en recette) ; non déployé. Détail, diagnostic, protocole des 10 essais : `V9_CORRECTION_FORMULAIRES_PREPROD.md`. Étiquette de l'audit « 400 attendu sur GET de `contact.php` » corrigée : c'est la garde d'accès (méthode ≠ POST), pas un fichier de configuration.

---
# Révision 9 (18/12/2026) — déploiement réel de `13cdf84d` sur recette
État **déclaré par Othmane** (sauvegarde, `sync`, `verify`, `diag`) et **lu par Claude** (audit) : voir `V9_RAPPORT_DEPLOIEMENT_13CDF84D.md`.
- Commit déployé sur recette : `13cdf84d` ; `main` = `facd3218` (inchangé) ; production et Wix non touchés.
- `verify` conforme ; HTTP → 301 avant authentification ; HSTS 300 s ; noindex actif.
- `diag` : configuration de préproduction chargée, mode strict, adresse de test valide ; `SetEnv` non transmis à PHP (hôte `recette.` seul signal actif). Anomalie « formulaire 503 » : **corrigée** (cause établie).
- Audit : 270 pages, 68 réussis, 0 échec ; 286 cas de redirection testés (+ 9 règles de sous-domaines non testables sur recette).
- **Non prouvé** : acheminement réel d'un e-mail (aucun envoi fait, en attente d'autorisation) ; réputation de l'expéditeur ; `REMOTE_ADDR` derrière le répartiteur (limite de débit).
- Risque d'isolation (préproduction détectée par l'hôte seul) : correction **proposée, non appliquée**, en attente de décision.
