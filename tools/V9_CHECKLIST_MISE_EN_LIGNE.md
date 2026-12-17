# Checklist de mise en ligne (ordre réel) — révisée 17/12/2026
Rien n'est exécuté. Chaque étape sensible attend l'accord explicite d'Othmane.
| # | Étape | Responsable | Prérequis | Contrôles | Condition de validation |
|---|---|---|---|---|---|
| 1 | Recette iPhone V9 — **FAIT** | Othmane | prévisualisation | 9 points | validée sur appareil réel, commit `8bbaa1a9` |
| 2a | Contrôles OVH SSH — **FAIT (CLI)** | Othmane | accès `lga-ovh` | PHP CLI 8.4.28, `www` vide + lien `index.html` | résultats dans `V9_PREPARATION_OVH.md` §1 |
| 2b | Export zone DNS Wix — **FAIT** | Othmane | — | 22 enregistrements, CSV = BIND | `V9_PLAN_DNS_SEO.md` §1 |
| 3 | Contrôles restants : PHP web, Apache, quota, logs, empreinte SSH, offre mail OVH, `dig` TXT/_dmarc/DKIM/CAA | Othmane (Claude guide) | manager OVH | voir rapports | tout renseigné |
| 4 | Confirmation écrite Wix (continuité des sous-domaines multilingues hors NS Wix ; modification de l'A apex/CNAME `www` possible) ; scénario C sinon A ; analyse Search Console (anciennes URL, `he.`) ; stratégie `he.` **reportée** | Othmane | support Wix | réponse écrite | décisions §9 du plan DNS |
| 5 | Sauvegarde initiale OVH + Wix | Othmane | — | `backup-pre-v9`, captures | fichiers conservés hors serveur |
| 6 | Accord **distinct** pour créer `recette.legrandalcazar.com` (DNS) ; test d'import SSL anticipé puis préprod protégée + répétition SSL | Othmane autorise, Claude prépare | 4–5 | HTTPS valide, auth, noindex | accès protégé, certificat actif |
| 7 | Recette technique OVH (9 langues, formulaires, HotelRunner, redirections, en-têtes, perf) | Claude + Othmane | 6 | suites + `curl` | 0 anomalie bloquante |
| 8 | Validation finale écrite | Othmane | 7 | — | « go » explicite |
| 9 | Scénario C étape 1 : zone OVH comparée, TTL 300, NS → OVH, site Wix conservé | Othmane | 4, 8 | dig, site, mail, 9 sous-domaines | stabilité 48 h |
| 10 | Étape 2 : déclarations multisite, A/CNAME → OVH, Let's Encrypt (SAN), redirections `fr.`…`he.` | Othmane | 9 | HTTPS actif, 301, formulaires, mail | sinon retour arrière |
| 11 | Contrôles post-lancement + suivi Search Console 14 j, réservations, mails | Claude + Othmane | 10 | | stable |

Critères d'annulation stricts et garde-fous : `V9_PREPARATION_OVH.md` §4bis et §5bis. Série de vérifications lecture seule à venir : `V9_VERIFICATIONS_LECTURE_SEULE.md`. LGA Facturation/PILOT : hors périmètre (§5quater).
