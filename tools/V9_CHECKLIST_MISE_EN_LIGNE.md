# Checklist de mise en ligne (ordre réel)
| # | Étape | Responsable | Prérequis | Contrôles | Condition de validation |
|---|---|---|---|---|---|
| 1 | Dernière recette iPhone V9 — **FAIT** | Othmane | prévisualisation à jour | checklist iPhone (9 points) | **validée le 17/12/2026 sur appareil réel, commit 8bbaa1a9** |
| 2 | Vérifications techniques OVH + inventaire zone DNS Wix — **EN COURS** ; valider le plan technique | Othmane + Claude | rapports OVH/DNS | relecture | décisions §E prises |
| 3 | Sauvegardes | Othmane (Claude guide) | accès Wix/OVH | export zone DNS, archive OVH, tag Git | fichiers conservés hors site |
| 4 | Préproduction OVH | Claude prépare, Othmane exécute | accès SFTP | protection + noindex | accès protégé OK |
| 5 | Recette technique OVH | Claude + Othmane | préprod en ligne | pages, 9 langues, formulaires, HotelRunner, en-têtes, redirections | 0 anomalie bloquante |
| 6 | Validation finale | Othmane | recette 5 | — | accord explicite « go » |
| 7 | Préparation DNS | Othmane | zone exportée, TTL 300 s depuis 48 h, certificat OVH prêt | — | tout prêt |
| 8 | Bascule | Othmane | 1–7 validés | modification A/CNAME | site OVH servi en HTTPS |
| 9 | Contrôles post-lancement | Claude + Othmane | bascule faite | accueil, 9 langues, formulaires, mail, HotelRunner, redirections, 404 | tout vert ; sinon retour arrière |
| 10 | Suivi | Othmane | — | Search Console, réservations, mails, 14 jours | stable |
