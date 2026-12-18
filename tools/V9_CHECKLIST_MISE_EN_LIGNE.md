# Checklist de mise en ligne (ordre réel) — **VERSION DÉFINITIVE : révision 5** (17/12/2026, soir)
Rien n'est exécuté. Chaque étape sensible attend l'accord explicite d'Othmane. Durées : `V9_PLANNING_DEPLOIEMENT.md`. Retours arrière : `V9_PLAN_RETOUR_ARRIERE.md`. Trois pistes indépendantes : **P** préproduction, **M** messagerie, **S** site ; **D** (NS) reportée.
## Piste P — préproduction (aucune dépendance à M ni D)
| # | Étape | Qui | Contrôle | Validation |
|---|---|---|---|---|
| P0 | Recette iPhone V9 — **FAIT** (`8bbaa1a9`) ; contrôles OVH CLI, zone Wix, zone OVH, exports GSC, offre mail — **FAIT** | Othmane | — | documenté |
| P1 | Sauvegardes, contrôles `dig` préalables | Othmane | `recette` sans réponse | fichiers conservés |
| P2 | **A1+A2** site `recette` + TXT/A/AAAA (Wix) | Othmane autorise | `dig` ; site « actif » | résolution OK |
| P3 | **A3** Let's Encrypt `recette` | Othmane autorise | statut Actif ; **délai noté** | HTTPS valide |
| P4 | **A4** `.htpasswd`, config de test, `deploy-preprod.sh init` puis `sync` | Othmane | 401 + noindex ; 0 écart d'intégrité | protégé |
| P5 | Recette §8 ci-dessous | Claude + Othmane | suites + manuel | 0 anomalie bloquante |
| P6 | « Go technique » écrit | Othmane | — | explicite |
## Recette (P5) — contenu
9 langues, arabe RTL ; desktop, iPhone, Android ; 14 chambres/suites ; liens HotelRunner par langue ; Privilèges Alcazar ; formulaires **vers adresse de test uniquement** (le routage vide enverrait à `legrandalcazar@gmail.com`) ; Brevo selon état réel (vide en préprod → échec attendu) ; 404 ; redirections SEO (suite sur URL préprod) ; sitemap, robots, hreflang, canonical ; JSON-LD ; Open Graph/WhatsApp ; performance/Core Web Vitals ; certificats ; sécurité des formulaires et de la config (`.htpasswd`, `api/`) ; mail (hors préprod : piste M).
## Piste M — messagerie (indépendante)
Inventaire du routage actuel → boîte de test → boîtes/redirections → MX/SPF/CNAME DKIM dans Wix → DKIM → DMARC `p=none` → tests ; **≥ 48 h avant ou après S**. Détail : `V9_PLAN_MESSAGERIE_OVH.md`.
## Piste S — site (scénario A) — après P6
| # | Étape | Prérequis | Contrôle |
|---|---|---|---|
| S0 | **Wix : A apex et CNAME `www` — confirmé par écrit** ; CNAME de langue modifiables ? (non bloquant) ; fenêtre HTTPS acceptée (§5.4) ; domaine renouvelable (22/01/2027) ; **aucune attente de 48 h (TTL non abaissable)** | — | réponse Wix archivée |
| S2 | Noms de production déclarés au multisite (sans pointer) ; sauvegardes finales ; délai `D` du certificat connu | P6, S0 | Console |
| S3 | Nuit (Maroc) : A puis CNAME `www`, puis langues ; `Tptr` ; certificats ; **phases 0–3 de `V9_PREPARATION_OVH.md` §5.4** | S2 | HTTPS, 301, 9 langues, formulaires (domaine rattaché), HotelRunner, mail ; sinon **R1** (lent : jusqu'à 48 h) |
| S4 | Suivi J+2, +7, +14, +30, +60, +90 | S3 | Search Console, journaux |
## Piste D — serveurs DNS (optionnelle, plus tard)
Zone OVH corrigée et recomparée → confirmation écrite Wix → NS ; jamais le même jour que S ni M.
Garde-fous : `V9_PREPARATION_OVH.md` §5 ; LGA Facturation/PILOT hors périmètre ; **Wix et son abonnement conservés comme secours** ; `main` inchangé.


## Mise à jour du 17/12/2026 (soir, révision 6)
- ✅ Fait par Othmane : A1–A4 de la préproduction (recette créée, DNS Wix recette, certificat Let's Encrypt, SSH, sauvegardes, `init`, `sync`, intégrité 0 écart, formulaires stricts, Brevo désactivé, HTTPS 401/200, noindex, 9 accueils, Mac + iPhone).
- ⛔ Bloquant : HTTP → 401 (au lieu de 301) — correction prête, **à autoriser** (`V9_CORRECTION_HTTPS_PREPROD.md`).
- ⏳ Ensuite : renouvellement du mot de passe → audit distant lecture seule (`V9_AUDIT_PREPRODUCTION.md`) → test d'un formulaire (**autorisation requise**) → P5–P6.

## Mise à jour révision 7 (17/12/2026, nuit)
Ajouts : [ ] correction HTTPS appliquée par Othmane (`htaccess`, `verify`, `rollback` si échec) ; [ ] mot de passe renouvelé (`passwd`) ; [ ] audit distant sans échec ; [ ] envoi de test d'un formulaire par catégorie (autorisation) ; [ ] identifiant GA4 réel fourni, build, recette sans mesure, production avec mesure après consentement ; [ ] Search Console : sitemap soumis après bascule, pas de changement d'adresse ; [ ] expiration du domaine (22/01/2027) : renouvellement automatique contrôlé avant la bascule.

## Mise à jour révision 8 (18/12/2026)
[ ] `sync` du commit de la rév. 8 + `verify` + `diag` (autorisation) ; [ ] essai n° 1 du formulaire contrôlé (SPF/DKIM, compteurs OVH) ; [ ] dix essais en deux lots (deux IP) ; [ ] décision sur l'expéditeur (`mail_from`) selon le résultat.

## Mise à jour révision 9 (18/12/2026)
- [x] Piste P : `13cdf84d` déployé sur recette ; `verify` conforme ; `diag` conforme ; audit 68/68 (déclaré/lu).
- [ ] Décision : marqueur de préproduction dans `lga_is_preprod()` (risque d'isolation, rapport §4.3).
- [ ] Vérifier en lecture seule : `ls -l ~/lga-config*.php` (aucun `lga-config.php` avant la phase production).
- [ ] Autorisation de l'essai n° 1 du formulaire (protocole : rapport §7) ; puis lots A et B ; mesure R3 (`REMOTE_ADDR`).
- [ ] Avant la bascule : diagnostic de production en lecture seule (à préparer avec accord) ; relecture de `lga-config.php` (`routing`, pas de `strict_test_routing`).
- [ ] `passwd` (renouvellement du mot de passe de recette).
