# Planning de déploiement — en heures (17/12/2026)

Estimations de **durée de travail** et d'**attente** ; elles ne sont pas des engagements. Chaque jalon sensible attend l'autorisation explicite d'Othmane. Légende : T = travail actif · W = attente incompressible · ∥ = parallélisable.

## 1. Chemin critique pour une préproduction fonctionnelle (A pour S)
| # | Tâche | Qui | T | W | Dépend de | ∥ |
|---|---|---|---|---|---|---|
| 1 | Contrôles lecture seule restants (manager OVH : diagnostic mail, redirection, quota, logs, PHP ; Search Console : méthode d'ownership ; Wix : modifiabilité A/CNAME, rôle des sous-domaines) | Othmane | 1,5–2 h | — | — | ∥ 2 |
| 2 | Message au support Wix (confirmation écrite) | Othmane | 0,25 h | **24–72 h** (réponse non garantie) | — | ∥ tout |
| 3 | Revue de ce dossier et décisions §9 de `V9_PLAN_DNS_SEO.md` | Othmane | 1 h | — | — | |
| 4 | **Autorisation** : A `recette` (Wix) + multisite OVH `recette` | Othmane | 0,5 h | propagation ≤ 1 h (TTL 3600) | 3 | |
| 5 | Certificat Let's Encrypt OVH pour `recette` (mesure du délai) | Othmane | 0,25 h | **« plusieurs heures » [D] ≈ 2–6 h** (à mesurer) | 4 | ∥ 6 |
| 6 | Préparation serveur : `.htpasswd`, `lga-config-preprod.php`, sauvegarde `backup-pre-v9` | Othmane | 0,75 h | — | 3 | ∥ 5 |
| 7 | `deploy-preprod.sh init` puis `sync` (essai à blanc, relecture) | Othmane (Claude guide) | 1 h | — | 5, 6 | |
| 8 | Recette automatique distante (9 langues, redirections, en-têtes, 404, sitemap, JSON-LD, perf) | Claude | 2–3 h | — | 7 | ∥ 9 |
| 9 | Recette manuelle : iPhone + Android, 14 chambres/suites, liens HotelRunner par langue, Privilèges Alcazar, formulaires (adresse de test) | Othmane | 1,5–2 h | — | 7 | ∥ 8 |
| 10 | Corrections éventuelles + redéploiement + revalidation | Claude/Othmane | 1–3 h | — | 8, 9 | |
| 11 | Décision « go » écrite | Othmane | 0,25 h | — | 10 | |
**Total actif ≈ 11–15 h ; durée calendaire minimale ≈ 2 jours ouvrés (≈ 16–24 h écoulées)** si Wix répond dans le délai et si l'émission du certificat est de quelques heures. Sans réponse Wix, A reste possible (la réponse n'est exigée que pour C).

## 2. Messagerie (M) — parallèle, jamais le même jour que S
Lecture du diagnostic (0,5 h) ; plan sans perte validé (1 h) ; création des comptes/redirections (1–1,5 h) ; SPF/DKIM/DMARC (1 h + propagation ≤ 1 h) ; tests (1 h) ; **observation 14 jours** de la redirection historique. À placer **avant** ou **≥ 48 h après** S.

## 3. Bascule du site (S, scénario A)
| Quand | Action | Durée |
|---|---|---|
| **J−2 (48 h avant)** | abaisser le TTL de `@`, `www`, sous-domaines à 300 s | 0,25 h T + **48 h W** |
| J−1 | contrôle final préproduction, certificat prêt (import ou LE), multisite complet | 1 h |
| **J (fenêtre nuit, Maroc)** | changer A puis CNAME `www`, puis CNAME de langue ; contrôles entre chaque | 0,75 h T |
| J + 0–2 h | certificat (délai §9.2), 9 langues, formulaires, HotelRunner, mail | 1–2 h |
| J + 24–48 h | surveillance, sitemap soumis, première lecture Search Console | 1 h |
| **Suivi** | J+7, +14, +30, +60, +90 | 0,5–1 h chacun |
Contrainte : S et D ne sont pas combinés ; **aucun plan n'assure la propagation immédiate** (TTL 300 s ≠ instantané).

## 4. Scénario C / D (plus tard, optionnel)
Préparation zone OVH + comparaison `dig` (3 h), NS (0,25 h T, **24–48 h W**), surveillance 48 h ; seulement après confirmation écrite Wix et ≥ 1 semaine de stabilité de S.

## 5. Ce qui peut avancer sans autorisation (Claude)
Corrections de code/documentation, tests locaux, scripts, mapping SEO, rapports — **fait** pour ce dossier.
