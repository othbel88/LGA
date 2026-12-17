# Rapport de synthèse pour la reprise — 17/12/2026 (nuit)

## Décisions validées par Othmane (aucune exécution autorisée)
1. Scénario **C** privilégié à terme, **seulement** sous confirmation écrite Wix sur la continuité des sous-domaines multilingues ; sinon **A**, après vérification de ses conditions de maintien.
2. Préproduction : **`recette.legrandalcazar.com`** (l'ajout de son enregistrement DNS reste à autoriser séparément).
3. **`he.legrandalcazar.com`** : décision reportée jusqu'à l'analyse Search Console + configuration multilingue Wix.

## Nouveaux faits (sources)
- **Wix** : pas de sous-domaines multilingues en pointage ; ils exigent les serveurs de noms Wix ; leurs CNAME ne doivent pas être modifiés ; la page est **muette** sur le sort des sous-domaines existants si on quitte les NS Wix → on ne peut pas garantir qu'ils continuent. Impact : C sans confirmation = risque de coupure des 10 sous-domaines ; variante C-court (étapes 1 et 2 enchaînées) ou A en repli.
- **DNS public** (17/12) : `_dmarc` inexistant (NXDOMAIN), CAA aucun, TXT apex aucun, DNSSEC absent. DKIM non interrogeable avant identification de l'offre mail. Aucune valeur de messagerie déduite.
- **SSL** : les solutions OVH (Let's Encrypt, Sectigo) exigent un nom qui pointe vers l'hébergement ; émission anticipée par OVH **non documentée**. Piste gratuite : certificat Let's Encrypt obtenu **sur ton Mac** (DNS-01) puis **importé** chez OVH (certificat personnalisé) avant bascule — à tester sur `recette.`, non confirmé ; TXT temporaire = modification DNS à autoriser. Sectigo (payant) exclu.
- **Garde-fous rsync** : protections de préproduction hors du jeu synchronisé, exclusions + règles `P` (protect), jamais `--delete-excluded`, marqueur de cible, `--max-delete`, essai à blanc, contrôle automatique 401 + `X-Robots-Tag` après envoi.
- **Critères d'annulation stricts** à la bascule : certificat non actif à +30 min, un nom en erreur de certificat, 5xx, formulaires KO, mail perturbé, boucle de redirections, lien HotelRunner en erreur.
- **LGA Facturation/PILOT** : totalement indépendant ; aucun enregistrement DNS lié dans la zone.

## État
Fait : V9 corrigée et recette iPhone validée ; OVH (CLI) contrôlé ; zone Wix inventoriée ; plan DNS/SSL/préprod/SEO révisé. `main` inchangé ; rien déployé ; aucun DNS/Wix/OVH/HotelRunner modifié ; aucun service souscrit.
Non vérifié : offre mail OVH, PHP web, modules Apache, quota, journaux, empreinte SSH, comportement réel des sous-domaines après sortie des NS Wix, modifiabilité de l'A apex/CNAME www dans Wix, accueil de l'import SSL par OVH, historique et indexation de `he.`, URL anciennes réellement indexées.
Risques bloquants : sous-domaines multilingues (Wix), fenêtre HTTPS à la bascule, mail sans SPF/DMARC, `lga-config.php` à créer.
Non bloquants : limites HotelRunner connues, mois arabe iOS.

## Pour demain
Exécuter `V9_VERIFICATIONS_LECTURE_SEULE.md` dans l'ordre (manager OVH → SSH → dig → Wix → Search Console) ; m'envoyer les résultats ; je produis alors : offre mail + DKIM/SPF/DMARC documentés, tableau d'URL SEO, proposition `he.`, décision C/A finale à valider. Aucune exécution avant ton accord explicite.
