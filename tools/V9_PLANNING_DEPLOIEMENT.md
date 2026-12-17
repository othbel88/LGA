# Planning de déploiement — en heures — **VERSION DÉFINITIVE : révision 5** (17/12/2026, soir)

Estimations de **durée de travail (T)** et d'**attente (W)** ; ce ne sont pas des engagements. Chaque jalon sensible attend l'autorisation explicite d'Othmane. **Confirmé par Wix (17/12) : TTL non abaissable → l'attente préparatoire de 48 h est supprimée ; propagation jusqu'à 48 h (retour compris).** **Trois pistes indépendantes** : la préproduction (P) n'attend ni la messagerie (M) ni la migration des serveurs DNS (D).

## Piste P — préproduction `recette.legrandalcazar.com` (peut démarrer dès les autorisations A1–A4)
| # | Tâche | Qui | T | W | Dépend de |
|---|---|---|---|---|---|
| P1 | Sauvegardes + contrôles préalables (§5.2 étapes 1–3) | Othmane | 0,5 h | — | — |
| P2 | **A1 + A2** : site `recette` (OVH) puis TXT/A/AAAA dans Wix, enchaînés | Othmane | 0,5 h | ajout ≤ 1 h ; DNS minutes–48 h (TTL Wix par défaut) | P1 |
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

## Piste S — bascule du site (scénario A, après P6 ; M non requis ; plus d'attente de 48 h)
| Quand | Action | Actif | Attente |
|---|---|---|---|
| Avant (∥ P5–P6) | S0 : confirmation écrite Wix archivée, CNAME de langue vérifiés (non bloquant), fenêtre HTTPS acceptée ; S2 : noms de production déclarés au multisite sans pointer, sauvegardes finales | 1,5 h | — |
| **Nuit (Maroc), après « go technique »** | changer A apex puis CNAME `www`, puis CNAME de langue (un à un, `dig` entre chaque) | 0,5 h | — |
| `T0` → `Tptr` | propagation constatée sur 8.8.8.8 et 1.1.1.1 | 0,25 h de contrôles | **typiquement 0,5–2 h ; plafond annoncé 48 h** |
| `Treq` → Actif | demande Let's Encrypt (apex + `www`, puis langues) ; **attente autorisée** `Tmax = min(1,5 × D ; 2 h)` | 0,25 h + contrôles /15 min | **≈ D (2–6 h estimées, à mesurer sur `recette.`) ; ≤ Tmax** |
| Après « Actif » | 9 langues, 301, formulaires (domaine rattaché), HotelRunner, mail | 1–2 h | — |
| J+2, +7, +14, +30, +60, +90 | suivi Search Console, journaux, réservations | 0,5–1 h chacun | — |
**Actif ≈ 4–5 h ; durée typique d'une nuit ≈ 4–8 h ; pire cas : propagation 48 h + `Tmax`.**

## Piste D — serveurs DNS vers OVH (**reportée après stabilisation du nouveau site**)
Compléter et corriger la zone OVH inactive (A, MX/SPF/DKIM/DMARC, langues, recette), la recomparer avec `dig @ns113.ovh.net` (3 h) ; confirmation écrite Wix ; NS (0,25 h T + **24–48 h W**) ; surveillance 48 h. Pas avant ≥ 1 semaine de stabilité de S.

## Chemin critique résumé (recalculé)
| Séquence | Heures actives | Calendrier typique | Ancien calcul (rév. 4) |
|---|---|---|---|
| A1 → A3 (recette, certificat) | 1,5 h | ≈ 3–7 h (certificat) | idem |
| P4–P6 (serveur, déploiement, recettes, « go technique ») | 5–8 h | ≈ 0,5–1 jour | idem |
| S (bascule, certificats, contrôles) | 4–5 h | **une nuit** (typiquement 4–8 h) | J−2 TTL + 48 h d'attente + une nuit |
| **Total A1 → site en ligne** | **≈ 11–15 h** | **≈ 2 jours ouvrés** (le « go » technique le jour 2, bascule la nuit suivante) | ≈ 4 jours ouvrés |
Tolérance : propagation DNS jusqu'à 48 h **après** la bascule (les deux sites sont alors servis en parallèle, sauf retour). Hors chemin critique : M (≈ 2–3 jours + 14 jours d'observation, ≥ 48 h avant ou après S pour ne pas mélanger deux propagations), D (reporté après stabilisation du nouveau site), Search Console TXT. Date sensible hors migration : **expiration du domaine 22/01/2027** (renouvellement automatique à contrôler).


## Mise à jour du 17/12/2026 (soir, révision 6)
Préproduction réelle déployée (commit `95fde451`). Reste, en heures de travail effectif : correction HTTPS ~0,5 h (script + contrôles) ; renouvellement du mot de passe ~0,25 h ; audit distant ~0,5–1 h (dont saisie du mot de passe) ; test formulaire ~0,25 h (autorisation) ; ensuite P5–P6 inchangés. Aucun délai d'attente DNS ajouté.

## Mise à jour révision 7 (17/12/2026, nuit)
Estimation restante avant « préproduction prête » : ≈ 5,5 h de travail effectif (détail dans le rapport rév. 7). Aucune attente DNS ajoutée. Le domaine expire le 22/01/2027 : la bascule doit avoir lieu avec un renouvellement vérifié.
