# Index des versions — dossier V9 (17/12/2026, soir)

**Versions définitives : révision 6** (commit indiqué dans le rapport de livraison). Toute révision antérieure est **obsolète**.
| Document | Rôle | Statut |
|---|---|---|
| `V9_SYNTHESE_DECISION.md` | décisions, vérifications, risques, estimation | **définitive (rév. 6)** |
| `V9_PLAN_DNS_SEO.md` | scénario A retenu, zones Wix/OVH, SEO, `he.`, Search Console | **définitive (rév. 6)** |
| `V9_PREPARATION_OVH.md` | SSL, procédure préproduction (§5), attente autorisée / échec définitif du certificat (§5.4) | **définitive (rév. 6)** |
| `V9_PLAN_MESSAGERIE_OVH.md` | MX Plan, SPF/DKIM/DMARC, Gmail | **définitive (rév. 6)** |
| `V9_PLAN_RETOUR_ARRIERE.md` | retours arrière par couche | **définitive (rév. 6)** |
| `V9_PLANNING_DEPLOIEMENT.md` | planning en heures recalculé | **définitive (rév. 6)** |
| `V9_CHECKLIST_MISE_EN_LIGNE.md` | checklist par pistes | **définitive (rév. 6)** |
| `V9_VERIFICATIONS_LECTURE_SEULE.md` | vérifications faites / restantes | **définitive (rév. 6)** |
| `V9_MAPPING_REDIRECTIONS_SEO.csv` | 302 lignes de redirections testées | **définitive** (inchangée depuis rév. 4) |
| `V9_OPERATIONS_A1_A2.md` | guide pas à pas A1 et A2 | **définitive (rév. 6)** — nouveau |
| `V9_CORRECTION_HTTPS_PREPROD.md` | anomalie HTTP→401, correction testée, procédure OVH + retour arrière, renouvellement du mot de passe | **définitive (rév. 6)** — nouveau |
| `V9_AUDIT_PREPRODUCTION.md` | audit lecture seule : mode d'emploi, couverture, limites | **définitive (rév. 6)** — nouveau |
| `V9_RAPPORT_PREPRODUCTION_17-12.md` | état réel, anomalies bloquantes/non bloquantes, tests faits / à faire | **définitive (rév. 6)** — nouveau |
| `V9_LOT_HOTELRUNNER.md` | lot HotelRunner (hors périmètre de ces révisions) | inchangé |
Code : `tools/audit/audit_preprod.py`, `tools/build-sources/tests/test_preprod_htaccess.py` (79 contrôles), `tools/deploy/deploy-preprod.sh`, `tools/deploy/htaccess.preprod.header`, `api/contact.php` (mode strict préproduction), `tools/build-sources/tests/test_forms.py` (104 contrôles).
