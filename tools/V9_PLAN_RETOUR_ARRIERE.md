# Plan de retour arrière — **VERSION DÉFINITIVE : révision 5** (17/12/2026, soir)

Rien n'est exécuté. Quatre couches, **quatre procédures distinctes** : on n'annule que la couche en cause. Principe : une seule couche modifiée à la fois, avec contrôle avant de passer à la suivante.

## Avant toute modification (sauvegardes — Othmane)
Export zone Wix (CSV + BIND, déjà fourni) · captures du manager OVH (multisite, SSL, mails, redirection, PHP) · `backup-pre-v9` (`.ovhconfig`, listing `www/`, cible du lien `index.html`) · tag Git du commit déployé · copie du `.htaccess` en place · abonnement Wix maintenu (Business Plus jusqu'au 02/05/2028).

## R1. Site (couche S : A apex / CNAME `www` / CNAME de langue)
| | |
|---|---|
| Déclencheur | critères d'annulation de `V9_PREPARATION_OVH.md` §5.4 (certificat, 5xx, formulaire, boucle de redirections, lien HotelRunner, **mail perturbé**) |
| Action | dans la zone Wix : remettre `@` A = 185.230.63.171, 185.230.63.186, 185.230.63.107 ; `www` CNAME = `cdn3.wixdns.net.` ; CNAME de langue = `cdn3.wixdns.net.` ; supprimer `recette` si créé |
| Délai | **TTL 3600 s, non abaissable chez Wix** ; Wix annonce **jusqu'à 48 h** de propagation, **retour arrière compris** (en pratique souvent ≈ 1 h) ; pendant ce temps les visiteurs sont répartis entre l'ancien et le nouveau site, tous deux fonctionnels sauf cause du retour |
| Contrôle | `dig +short @8.8.8.8 legrandalcazar.com` = 3 IP Wix ; accueil Wix en HTTPS sans alerte ; réservation HotelRunner ; 9 langues |
| Prérequis | l'abonnement Wix est actif et le site Wix non modifié (donc **aucune** déconnexion ni suppression de Wix pendant la migration) |

## R2. DNS (couche D : NS — seulement si C/B un jour)
Action : remettre `ns6.wixdns.net` / `ns7.wixdns.net` chez OVH (domaine). **Délai : 24–48 h possibles** (NS à 86 400 s côté parent) — c'est pourquoi D n'est jamais fait le même jour que S ni que M, et pas avant confirmation écrite Wix. Pendant le retour, la zone OVH doit rester complète (les résolveurs qui l'ont en cache continuent d'y puiser). Contrôle : `dig NS legrandalcazar.com` sur plusieurs résolveurs.

## R3. SSL
- Certificat : **attente autorisée** tant que le statut est « En création » et dans `Tmax` ; **échec définitif** = erreur Console, `Tmax` dépassé, ou erreur de certificat persistante (> 30 min) sur apex/`www` (définitions exactes : `V9_PREPARATION_OVH.md` §5.4) → R1. Les anciens sous-domaines sont hors critère.
- Let's Encrypt OVH : supprimer la ligne de certificat en erreur dans l'onglet SSL après retour au pointage précédent ; relancer plus tard seulement si le nom pointe à nouveau vers l'hébergement.
- Aucun import de certificat externe n'est prévu (il exigerait aussi un pointage préalable et un renouvellement manuel). Aucun certificat payant n'est acheté.
- HSTS : émis seulement en HTTPS ; avant 3 jours stables, ne pas allonger la durée.

## R4. Messagerie (couche M)
Remettre dans la zone Wix : MX 1 `mx4.mail.ovh.net.` / 10 `mx3.mail.ovh.net.` / 100 `redirect.ovh.net.` ; supprimer SPF, les deux CNAME `ovhmo-selector-1/2._domainkey` et `_dmarc` ; (si DKIM activé : le désactiver dans la Console) ; CNAME imap/mail/smtp → `ssl0.ovh.net.` inchangés. Délai : TTL 3600 ; Wix annonce jusqu'à 48 h de propagation. Ne **jamais** supprimer la redirection `postmaster` ni l'ancien circuit avant 14 jours de réception confirmée. Contrôle : un mail d'un tiers arrive ; un mail sortant n'est pas rejeté.

## R5. Préproduction
`deploy-preprod.sh restore` (remet la protection) ; en cas de mauvais contenu : redéployer l'étiquette Git précédente (`sync <ref>`) ; retrait complet : supprimer le site `recette` dans « Mes sites », les lignes Wix `recette`/`ovhcontrol`, `~/www-preprod`, `~/.htpasswd-lga`, `~/lga-config-preprod.php`. La production `www/` n'est jamais touchée par ce script.

## R6. Search Console / SEO
Pas de retour « technique » : en cas d'incident, appliquer R1 ; les redirections 301 mises en place restent (sans effet si l'ancien site est de retour). Ne pas désactiver la balise de validation.

## Matrice déclencheur → procédure
| Symptôme | Procédure |
|---|---|
| Alerte HTTPS sur `www`, apex ou un sous-domaine | R3 puis R1 |
| 5xx / site vide | R1 |
| Mail non reçu/non envoyé | R4 (et R1 si coïncide avec S) |
| Formulaire en échec | corriger la config (`lga-config.php`) ; sinon R1 |
| Boucle de redirections | R1 puis correction du `.htaccess` |
| Lien HotelRunner en erreur | R1 ; **aucun changement HotelRunner** |
| Résolution incohérente après NS | R2 |


## Retour arrière R6 — correction HTTP→HTTPS de la préproduction (révision 6)
Portée : `.htaccess` de `www-preprod` uniquement. Sauvegarde automatique `~/backup-preprod/htaccess.before-<horodatage>` ; le script restaure seul si un contrôle échoue. Manuel : `ssh lga-ovh 'cp -p ~/backup-preprod/htaccess.before-<horodatage> ~/www-preprod/.htaccess'`. Mot de passe : `~/backup-preprod/htpasswd.prev` (le script `passwd` restaure seul si le 200 échoue). Aucun effet sur la production, Wix, DNS. Détail : `V9_CORRECTION_HTTPS_PREPROD.md`.

## Mise à jour révision 7 (17/12/2026, nuit)
R6 complété : si `htaccess` réussit mais que `verify` échoue → `deploy-preprod.sh rollback` (dernière sauvegarde `htaccess.before-*`). Le HSTS de la recette (300 s) n'existe que dans le `.htaccess` de préproduction : revenir en arrière ne le propage jamais à la production. GA4 : l'activation se retire en reconstruisant sans `LGA_GA4_ID` (la CSP revient alors à l'état strict).

## Mise à jour révision 9 (18/12/2026)
État déployé sur recette : code `13cdf84d`. Sauvegardes disponibles (créées par Othmane avant le `sync`) : archive de `www-preprod`, copies de `lga-config-preprod.php` et de `.htpasswd-lga`, plus `htaccess.last` / `htaccess.before-*` du script. Retours arrière : `.htaccess` seul → `deploy-preprod.sh rollback` ; code → `deploy-preprod.sh sync 75352ebe` (le code antérieur ne sait pas charger la configuration sans `SetEnv` : les formulaires y répondraient de nouveau 503, **ce qui reste sans danger** — fermé par défaut) ; restauration complète → archive. Aucune action de retour arrière n'est recommandée à ce stade.
