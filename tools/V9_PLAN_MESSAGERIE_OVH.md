# Plan messagerie OVH — MX Plan 100 (17/12/2026)

Statut : **proposition d'architecture et de vérification. Aucune adresse créée, aucun MX/SPF/DKIM/DMARC modifié, aucune redirection touchée, aucun mail de test envoyé.**
Légende : [V] fourni par Othmane (manager OVH) · [D] documentation officielle OVH lue · [H] hypothèse · [A] à vérifier dans le manager · [?] inconnu.

## 1. État constaté
- **Service** [V] : MX Plan 100 activé aujourd'hui pour `legrandalcazar.com` (100 comptes, 100 listes de diffusion, coût 0 DH, 48 mois jusqu'au 16/12/2030), statut Actif, webmail **Roundcube**, comptes 0/100, réponses automatiques 0/1000, **redirections 1/2000** (existante, non inspectée), diagnostic **DKIM rouge**.
- **Zone Wix actuelle** [V] : MX `1 mx4.mail.ovh.net.` · `10 mx3.mail.ovh.net.` · `100 redirect.ovh.net.` ; CNAME `imap`/`mail`/`smtp` → `ssl0.ovh.net.` ; **ni SPF, ni DKIM, ni DMARC** (DMARC : NXDOMAIN).
- **MX affichés par le nouveau service** [V] : `1 mx1.mail.ovh.net.` · `5 mx2.mail.ovh.net.` · `100 mx3.mail.ovh.net.`.
- **Documentation OVH (dns-zone-mx)** [D] : liste officielle MX Plan `mx0 (1)`, `mx1 (5)`, `mx2 (50)`, `mx3 (100)`, `mx4 (200)`, TTL 3600.
- **Trois sources, trois listes différentes** : zone Wix (historique, `redirect.ovh.net` = ancien service de redirection), manager (mx1/mx2/mx3), documentation (mx0–mx4). **Je ne tranche pas** : la zone actuelle fonctionne telle quelle (courrier actuellement reçu via la redirection existante [H]) ; la valeur à retenir est celle de la page « Zone DNS / Diagnostic » du service, à lire par Othmane.
**Règle : ne pas modifier les MX tant que (1) le diagnostic du service n'est pas lu, (2) la redirection existante n'est pas inspectée (destinataires), (3) un plan sans perte n'est pas validé.**

## 2. Architecture proposée (à valider)
Objectifs d'Othmane : l'adresse `legrandalcazar@gmail.com` reste centrale ; des adresses professionnelles `@legrandalcazar.com` reçoivent dans Gmail ; certaines sont transférées vers Omar et Othmane (boîtes personnelles) ; certaines restent confidentielles (direction) ; réponse depuis l'adresse pro quand possible.
| Option [D] | Principe | Pour | Contre |
|---|---|---|---|
| Redirection simple | le courrier va directement à la cible, le destinataire d'origine ne le reçoit pas | zéro boîte à gérer | pas d'envoi depuis l'adresse ; pas de copie locale |
| Redirection avec copie locale | une copie reste dans la boîte OVH | sauvegarde chez OVH | nécessite un compte OVH |
| Alias | adresse secondaire d'un compte existant | une seule boîte, plusieurs adresses | sur MX Plan **Roundcube** l'alias se crée « comme une redirection » (indication communautaire, non officielle [H]) |
| **Compte réel** (Roundcube, IMAP/SMTP) | boîte complète | envoi authentifié, SPF/DKIM alignés, confidentialité (aucun transfert) | une boîte de plus à relever |
**Proposition** : 
- Adresses **de réception** (contact, reservations, info…) → **comptes réels** `@legrandalcazar.com` avec **redirection avec copie locale** vers `legrandalcazar@gmail.com` (Gmail reçoit, OVH garde une copie) ; transferts supplémentaires vers Omar/Othmane par la même redirection (jusqu'à 2000 redirections disponibles).
- Adresses **confidentielles direction** : **comptes réels sans redirection** (lecture en Roundcube ou client IMAP) ; aucune copie vers Gmail partagé.
- **Envoi depuis l'adresse pro** dans Gmail : « Envoyer en tant que » via SMTP OVH authentifié (`smtp.mail.ovh.net`, port 465 SSL/TLS recommandé ou 587 STARTTLS [D]) — un compte réel est nécessaire pour s'authentifier ; une simple redirection ne permet pas d'envoyer [H, logique du protocole].
- Réponses automatiques (0/1000 utilisées) possibles par compte.
Les **noms d'adresses** restent à décider par Othmane ; **aucune adresse n'est créée** par ce plan.

## 3. Limites à connaître [D]
- MX Plan : **100 comptes** ; quotas d'envoi ≈ **200 mails/heure/compte** et **300/heure/IP source** ; offre **non prévue pour les newsletters** (la newsletter reste chez Brevo).
- Formulaires du site : `mail()` de l'hébergement OVH est légitime, mais l'adresse **From doit appartenir à un domaine rattaché à l'hébergement** sinon rejet ; avec SMTP authentifié l'expéditeur **doit correspondre** au compte authentifié ; limiter les abus (captcha, limitation de débit — déjà en place côté code). Aujourd'hui `contact.php` utilise `mail()` : **à re-tester en recette** dès que le domaine est rattaché ; passer à SMTP authentifié = modification de code **non faite**.
- Gmail (« envoyer en tant que ») avec MX Plan : paramètres SMTP/IMAP/POP du guide OVH (`ssl0.ovh.net` d'après le guide Gmail/MX Plan, `smtp.mail.ovh.net` d'après le guide SMTP ; **deux noms documentés** — confirmer dans le manager lequel est recommandé pour cette offre) ; Gmail impose une vérification par mail de confirmation.
- Redirections : la redirection **externe** vers Gmail depuis un domaine avec SPF strict peut être filtrée comme spam si l'expéditeur d'origine a un DMARC `reject` (réécriture non assurée par OVH [H]) — raison pour laquelle on préfère la copie locale + Gmail en POP/IMAP **ou** en redirection testée avec des mails réels d'agences.

## 4. SPF, DKIM, DMARC pour cette offre exacte
| Mécanisme | Source | Valeur | Statut |
|---|---|---|---|
| **SPF** | [D] OVH MX Plan | `v=spf1 include:mx.ovh.com ~all` (TXT apex) | **proposé, non appliqué** ; si d'autres expéditeurs légitimes existent (Brevo pour la newsletter, HotelRunner pour ses mails de confirmation, hébergement web `mail()`), il faut les inclure **avant** de durcir ; aucun TXT n'existe aujourd'hui |
| **DKIM** | [D] 5 étapes, activation via API (`PUT /email/domain/{domain}/dkim/enable`) ou manager ; **deux CNAME** `<sélecteur>._domainkey` → `…dkim.mail.ovh.net.` | **sélecteurs fournis par le manager/API** (forme observée dans la doc : `ovhmo<numéro>-selector1/2`) | **je ne devine pas** les noms ; à créer dans la zone qui fait autorité (Wix tant que NS = Wix) ; l'ordre « DKIM avant bascule MX » n'est pas couvert par la doc → à tester |
| **DMARC** | [D] guide OVH « dns-zone-dmarc » : outil du manager si la zone est chez OVH ; sinon TXT `_dmarc` à saisir à la main | proposition prudente de départ : `v=DMARC1; p=none; rua=mailto:<adresse à désigner>` | **à valider** ; passage à `quarantine` seulement après 2–4 semaines de rapports propres |
Ordre : (1) lire le diagnostic ; (2) ajouter SPF ; (3) activer DKIM puis publier les CNAME ; (4) DMARC `p=none` ; (5) tests de délivrabilité ; **jamais** simultanément avec le changement de site.

## 5. Plan de test (aucun mail réel de client)
1. Avant tout changement : envoyer **un mail de test depuis Gmail vers l'adresse actuelle** (si Othmane en possède une) et noter l'en-tête `Received`/`Authentication-Results` ; capturer la redirection existante.
2. Après création de comptes (autorisation séparée) : réception externe → compte pro → copie Gmail ; réponse « envoyer en tant que » ; envoi vers Gmail, Outlook, boîte tierce ; lecture des en-têtes `SPF=pass`, `DKIM=pass`, `DMARC=pass`.
3. Formulaire de contact en recette (adresse de test d'Othmane uniquement) ; confirmation que le From n'est pas rejeté.
4. Test de non-régression le jour de S (site) : mail entrant/sortant dans l'heure (critère d'annulation, `V9_PREPARATION_OVH.md` §9.2).
5. Vérifier `mail.legrandalcazar.com`, `imap.`, `smtp.` (CNAME → `ssl0.ovh.net.`) toujours résolus.

## 6. Retour arrière messagerie
Avant tout changement MX/TXT : export de la zone, capture de la redirection existante et des 4 écrans du manager. Retour : remettre MX/TXT précédents (TTL 3600 → délai jusqu'à 1 h) ; ne **jamais** supprimer la redirection historique avant d'avoir 14 jours de réception confirmée sur le nouveau circuit ; si D (NS) est fait un jour, recopier **toute** la zone mail dans la nouvelle zone **avant** le changement.

## 7. À obtenir
Diagnostic du service (valeurs MX/SPF/DKIM exactes), cible de la redirection existante, noms des adresses souhaitées et destinataires, adresse de réception des rapports DMARC, confirmation des expéditeurs légitimes (Brevo, HotelRunner, `mail()`).
