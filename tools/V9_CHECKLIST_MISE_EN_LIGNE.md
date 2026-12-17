# Checklist de mise en ligne (ordre réel) — révision 3, 17/12/2026 (soir)
Rien n'est exécuté. Chaque étape sensible attend l'accord explicite d'Othmane. Durées : `V9_PLANNING_DEPLOIEMENT.md`. Retours arrière : `V9_PLAN_RETOUR_ARRIERE.md`.
| # | Étape | Responsable | Prérequis | Contrôles | Condition de validation |
|---|---|---|---|---|---|
| 1 | Recette iPhone V9 — **FAIT** | Othmane | prévisualisation | 9 points | validée, commit `8bbaa1a9` |
| 2 | Contrôles OVH CLI, zone Wix, exports Search Console, offre mail — **FAIT** | Othmane/Claude | — | voir `V9_VERIFICATIONS_LECTURE_SEULE.md` (tableau « déjà vérifié ») | documenté |
| 3 | Lectures restantes (diagnostic MX Plan + redirection existante ; PHP web/Apache/quota/logs ; Wix : A/CNAME modifiables ; méthode d'ownership GSC ; `he.`/sous-domaines en HTTP ; empreinte SSH) | Othmane | manager/Wix/GSC | résultats collés | tout renseigné |
| 4 | Décisions : A pour S / M séparé / D reporté ; `he.` 302 ; `covid-19` ; message Wix envoyé | Othmane | 2–3 | — | validation écrite |
| 5 | Sauvegardes (OVH, Wix, Git tag) | Othmane | — | fichiers conservés hors serveur | OK |
| 6 | **Autorisation distincte** : A `recette` + multisite + Let's Encrypt `recette` ; **mesure du délai** | Othmane autorise | 4–5 | HTTPS valide | délai mesuré |
| 7 | Préproduction : `deploy-preprod.sh init` puis `sync` (essai à blanc, 401 + noindex) | Othmane (Claude guide) | 6 | contrôles automatiques | 0 écart d'intégrité |
| 8 | Recette : 9 langues, RTL, desktop/iPhone/Android, 14 chambres/suites, liens HotelRunner par langue, Privilèges Alcazar, formulaires (adresse de test), Brevo selon état réel, 404, redirections SEO (suite sur URL préprod), sitemap/robots/hreflang/canonical, JSON-LD, Open Graph/WhatsApp, performance/Core Web Vitals, certificats, sécurité des formulaires/config, **mail** | Claude + Othmane | 7 | suites + `curl` | 0 anomalie bloquante |
| 9 | Messagerie M (si décidé) : comptes, redirections, SPF/DKIM/DMARC `p=none`, tests | Othmane | `V9_PLAN_MESSAGERIE_OVH.md` | en-têtes pass | ≥ 48 h avant S |
| 10 | Validation finale écrite « go » | Othmane | 8 | — | explicite |
| 11 | S (A) : TTL 300 s 48 h avant ; certificat prêt ; fenêtre de nuit ; A puis CNAME ; contrôles | Othmane | 10 | `dig`, HTTPS, 9 langues, 301, formulaires, mail, HotelRunner | sinon R1 |
| 12 | Suivi : J+2, +7, +14, +30, +60, +90 (Search Console, journaux, réservations, mails) | Claude + Othmane | 11 | | stable |
| 13 | D/C (optionnel, ≥ 1 semaine après S) | Othmane | confirmation écrite Wix | | — |
Garde-fous : `V9_PREPARATION_OVH.md` §9 ; LGA Facturation/PILOT hors périmètre ; Wix **non résilié** ; `main` inchangé.
