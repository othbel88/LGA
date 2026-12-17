# Synthèse pour décision — révisée 17/12/2026
**Fait** : V9 corrigée, **recette iPhone validée sur appareil réel** (commit `8bbaa1a9`) ; contrôles SSH OVH exécutés (CLI) ; zone DNS Wix exportée et analysée (22 enregistrements). `main` inchangé ; rien déployé ; aucun DNS touché.
**Preuves clés** : domaine enregistré chez OVH mais **DNS chez Wix** ; MX OVH et `imap/mail/smtp → ssl0.ovh.net` à conserver ; aucun SPF/DKIM/DMARC/AAAA/CAA/SRV/TXT publié ; DNSSEC absent ; `www/` OVH vide avec `index.html` en **lien symbolique** (piège de transfert corrigé dans la procédure) ; PHP CLI 8.4.28.
**Correction SSL** : Let's Encrypt OVH exige que le nom **pointe déjà** vers l'hébergement → impossible de pré-émettre pour la production ; plan révisé (répétition sur `recette.…`, déclaration anticipée, bascule en une fois à TTL 300 s, retour arrière si certificat non actif).
**Recommandation** : scénario **C** (DNS chez OVH d'abord, site Wix conservé via pointage, puis site OVH), **sous réserve de confirmation Wix** ; sinon A. `he.` → 301 vers `/en/` (ou 410 si Search Console ne montre rien).
**Non vérifié** : PHP web, modules Apache, quota, journaux, offre mail OVH exacte, comportement des sous-domaines Wix en pointage, historique de `he.`, éventuelle validation SSL alternative OVH, effet de `lang` sur le mois arabe iOS.
**Risques bloquants** : sous-domaines de langue Wix possiblement interrompus par le changement de NS ; fenêtre HTTPS à la bascule ; courrier (SPF/DMARC absents) ; `lga-config.php` à créer.
**Risques non bloquants** : limites HotelRunner connues ; mois arabe iOS.
**Décisions à prendre** : scénario C/A ; stratégie `he.` ; préprod `recette.…` (modification DNS) ou adresse technique ; contenu de config mail préprod ; politique SPF/DKIM/DMARC après identification de l'offre mail.
**Actions demandées à Othmane** : question au support Wix (pointage + sous-domaines de langue) ; relevé de l'offre mail OVH et PHP web dans le manager ; Search Console pour `he.` ; commandes `dig` du plan §7.
**Étape suivante** : validation de ce plan révisé. Aucune exécution avant ton accord explicite.
