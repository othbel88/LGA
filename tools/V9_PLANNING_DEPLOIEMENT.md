# Planning de déploiement — en heures (révision 4, 17/12/2026)

Estimations de **durée de travail (T)** et d'**attente (W)** ; ce ne sont pas des engagements. Chaque jalon sensible attend l'autorisation explicite d'Othmane. **Trois pistes indépendantes** : la préproduction (P) n'attend ni la messagerie (M) ni la migration des serveurs DNS (D).

## Piste P — préproduction `recette.legrandalcazar.com` (peut démarrer dès les autorisations A1–A4)
| # | Tâche | Qui | T | W | Dépend de |
|---|---|---|---|---|---|
| P1 | Sauvegardes + contrôles préalables (§5.2 étapes 1–3) | Othmane | 0,5 h | — | — |
| P2 | **A1 + A2** : site `recette` (OVH) puis TXT/A/AAAA dans Wix, enchaînés | Othmane | 0,5 h | ajout ≤ 1 h ; DNS minutes–48 h (TTL 300) | P1 |
| P3 | **A3** : Let's Encrypt `recette` ; **mesure du délai** | Othmane | 0,25 h | « plusieurs heures » [D] ≈ 2–6 h | P2 |
| P4 | Serveur : `.htpasswd`, config de test (étape 8) | Othmane | 0,25 h | — | ∥ P3 |
| P5 | `init` puis `sync` (essai à blanc relu) | Othmane (Claude guide) | 0,75 h | — | P3, P4 |
| P6 | Recette automatique (9 langues, redirections, en-têtes, 404, sitemap, JSON-LD, perf) | Claude | 2–3 h | — | P5 |
| P7 | Recette manuelle : iPhone + Android, 14 chambres/suites, HotelRunner par langue, Privilèges Alcazar, formulaires (adresse de test) | Othmane | 1,5–2 h | — | P5 (∥ P6) |
| P8 | Corrections + redéploiement + revalidation | Claude/Othmane | 1–3 h | — | P6, P7 |
| P9 | « Go technique » écrit | Othmane | 0,25 h | — | P8 |
**Actif ≈ 7–10 h ; calendrier ≈ 1 jour ouvré** (dominé par l'attente du certificat). Aucune dépendance à Wix support, MX Plan ou NS.

## Piste M — messagerie (indépendante ; jamais le même jour que S ni D)
Inventaire du routage actuel (0,5 h) → boîte de test + webmail/IMAP/SMTP (1 h) → boîtes et redirections avec copie locale (1–1,5 h) → première action DNS dans Wix : MX/SPF/CNAME DKIM (0,5 h + propagation ≤ 24 h) → activation DKIM (30 min–24 h) → DMARC `p=none` → tests (1 h) → observation 14 jours. Actif ≈ 5–6 h, **calendrier ≈ 2–3 jours + 14 jours d'observation**.

## Piste S — bascule du site (scénario A, après P9 ; M non requis)
| Quand | Action | Durée |
|---|---|---|
| Avant | vérifier faisabilité Wix (A apex, CNAME `www`, CNAME de langue modifiables) ; décision sur la fenêtre HTTPS | 0,5 h |
| **J−2** | abaisser le TTL de `@`, `www`, sous-domaines à 300 s | 0,25 h + **48 h W** |
| J−1 | déclarer tous les noms de production au multisite (sans pointer) ; sauvegardes finales | 1 h |
| **J (nuit, Maroc)** | changer A puis CNAME `www`, puis CNAME de langue, un à un avec contrôles ; certificats Let's Encrypt (plafond §5.4 de `V9_PREPARATION_OVH.md`) | 1 h T + ≤ 2 h W |
| J + 0–2 h | 9 langues, formulaires (domaine rattaché), HotelRunner, mail | 1–2 h |
| J+2, +7, +14, +30, +60, +90 | suivi Search Console, journaux, réservations | 0,5–1 h chacun |

## Piste D — serveurs DNS vers OVH (reportée, optionnelle)
Compléter et corriger la zone OVH inactive (A, MX/SPF/DKIM/DMARC, langues, recette), la recomparer avec `dig @ns113.ovh.net` (3 h) ; confirmation écrite Wix ; NS (0,25 h T + **24–48 h W**) ; surveillance 48 h. Pas avant ≥ 1 semaine de stabilité de S.

## Chemin critique résumé
P (≈ 1 jour) → [P9 « go technique »] → S (J−2 TTL, J nuit) ≈ **3 jours ouvrés après P9**, soit **≈ 4 jours ouvrés depuis l'autorisation A1**. Hors critique : M, D, réponse Wix, Search Console TXT. Date sensible hors migration : **expiration du domaine 22/01/2027** (renouvellement automatique à contrôler).
