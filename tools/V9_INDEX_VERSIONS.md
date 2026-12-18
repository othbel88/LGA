# Index des versions — dossier V9 (17/12/2026, soir)

**Versions définitives : révision 9** (18/12/2026, documentation seulement ; code inchangé depuis rév. 8, commit `13cdf84d` déployé sur recette) — révision 7 pour les documents non listés ci-dessous (commit 11337759). Toute révision antérieure est **obsolète**.
| Document | Rôle | Statut |
|---|---|---|
| `V9_SYNTHESE_DECISION.md` | décisions, vérifications, risques, estimation | **définitive (rév. 7)** |
| `V9_PLAN_DNS_SEO.md` | scénario A retenu, zones Wix/OVH, SEO, `he.`, Search Console | **définitive (rév. 7)** |
| `V9_PREPARATION_OVH.md` | SSL, procédure préproduction (§5), attente autorisée / échec définitif du certificat (§5.4) | **définitive (rév. 7)** |
| `V9_PLAN_MESSAGERIE_OVH.md` | MX Plan, SPF/DKIM/DMARC, Gmail | **définitive (rév. 7)** |
| `V9_PLAN_RETOUR_ARRIERE.md` | retours arrière par couche | **définitive (rév. 7)** |
| `V9_PLANNING_DEPLOIEMENT.md` | planning en heures recalculé | **définitive (rév. 7)** |
| `V9_CHECKLIST_MISE_EN_LIGNE.md` | checklist par pistes | **définitive (rév. 7)** |
| `V9_VERIFICATIONS_LECTURE_SEULE.md` | vérifications faites / restantes | **définitive (rév. 7)** |
| `V9_MAPPING_REDIRECTIONS_SEO.csv` | 302 lignes de redirections testées | **définitive** (inchangée depuis rév. 4) |
| `V9_OPERATIONS_A1_A2.md` | guide pas à pas A1 et A2 | **définitive (rév. 7)** — nouveau |
| `V9_CORRECTION_HTTPS_PREPROD.md` | anomalie HTTP→401, correction testée, procédure OVH + retour arrière, renouvellement du mot de passe | **définitive (rév. 7)** — nouveau |
| `V9_AUDIT_PREPRODUCTION.md` | audit lecture seule : mode d'emploi, couverture, limites | **définitive (rév. 7)** — nouveau |
| `V9_RAPPORT_PREPRODUCTION_17-12.md` | état réel, anomalies bloquantes/non bloquantes, tests faits / à faire | **définitive (rév. 7)** — nouveau |
| `V9_GSC_ANALYTICS_CONVERSIONS.md` | Search Console, indexation, URL prioritaires, GA4, événements, GTM, consentement | **définitive (rév. 7)** — nouveau |
| `V9_CORRECTION_FORMULAIRES_PREPROD.md` | formulaires recette : cause du 503, diagnostic `diag`, correction, expéditeur OVH, protocole des 10 essais | **définitive (rév. 8)** — nouveau |
| `V9_RAPPORT_DEPLOIEMENT_13CDF84D.md` | déploiement réel de `13cdf84d` sur recette : analyse `verify`/`diag`/audit, `SetEnv` inopérant sur OVH, isolation production/préproduction, risques résiduels, protocole du premier essai réel | **définitive (rév. 9)** — nouveau |
| `V9_LOT_HOTELRUNNER.md` | lot HotelRunner (hors périmètre de ces révisions) | inchangé |
Code : `tools/audit/audit_preprod.py` (+ `pages_expected.txt`), `tools/build-sources/tests/test_analytics.py` (13), `tools/deploy/htaccess.preprod.footer`, `tools/build-sources/tests/test_preprod_htaccess.py` (80 contrôles), `tools/deploy/deploy-preprod.sh`, `tools/deploy/htaccess.preprod.header`, `api/contact.php` (mode strict préproduction), `tools/build-sources/tests/test_forms.py` (104 contrôles).
