# Plan messagerie OVH — MX Plan 100 — **VERSION DÉFINITIVE : révision 5** (17/12/2026, soir)

Statut : **plan. Aucune adresse créée, aucun enregistrement DNS modifié, aucune redirection touchée, aucun mail envoyé.** La messagerie est **indépendante** de la préproduction et du changement de serveurs DNS : elle ne bloque ni l'un ni l'autre.
Légende : [V] lu par l'assistant OVH sur le service (API, lecture seule) ou fourni par Othmane · [D] documentation officielle lue · [A] à vérifier · [?] inconnu.

## 1. État constaté [V]
- Service **MX Plan 100 hosting**, statut ok, créé le 17/12/2026 ; diagnostics : `isMXValid = invalid`, `isSPFValid = none` ; quotas : 100 boîtes (jusqu'à 5 Go), 1000 alias, 1000 redirections, 1000 répondeurs, 100 listes. **Aucune boîte.** DKIM : `disabled`, deux sélecteurs « à définir ».
- **Redirection existante : une seule**, `postmaster@legrandalcazar.com` → boîte Hotmail d'Omar, **simple** (sans copie locale). À conserver.
- **MX publiés (zone Wix)** : 1 `mx4.mail.ovh.net` · 10 `mx3.mail.ovh.net` · 100 `redirect.ovh.net` ; aucun SPF ; `_dmarc` NXDOMAIN.
- **MX attendus par le service (lus sur `/dnsMXRecords`)** : **1 `mx1.mail.ovh.net` · 5 `mx2.mail.ovh.net` · 100 `mx3.mail.ovh.net`**. C'est la **valeur de référence** ; la liste générique `mx0…mx4` de la documentation est une liste de serveurs possibles, non celle de ce service. **Discrépance levée**.
- `redirect.ovh.net` = ancien service gratuit *Redirect* : tant qu'il reste en MX, une partie du courrier va ailleurs que dans les boîtes MX Plan.
- **Zone OVH inactive** (`dns113.ovh.net`) : déjà alignée sur ces trois MX, avec SPF `v=spf1 include:mx.ovh.com ~all` ; sans DKIM ni DMARC (voir `V9_PLAN_DNS_SEO.md` §1ter).
- Adresses `@legrandalcazar.com` **citées dans le site** : `contact@`, `reservations@`, `restaurant@`, `conciergerie@`, `direction@`, `privacy@`, `newsletter@`, `no-reply@` ; adresse de réception réelle du formulaire aujourd'hui : `legrandalcazar@gmail.com`. **[?] Comment ces adresses sont acheminées aujourd'hui n'est pas établi** : l'ancien service *Redirect* peut contenir des redirections qui ne sont pas dans l'MX Plan. **Les remplacer sans inventaire ferait rebondir ces mails.**

## 2. Enregistrements cibles (zone **Wix**, tant que Wix est la zone active)
| Nom | Type | Valeur | Source | Remplace |
|---|---|---|---|---|
| `@` | MX | **1 `mx1.mail.ovh.net.`**, **5 `mx2.mail.ovh.net.`**, **100 `mx3.mail.ovh.net.`** | `/dnsMXRecords` [V] | supprimer 1 `mx4`, 10 `mx3` (la priorité de `mx3` passe de 10 à 100), 100 `redirect.ovh.net.` |
| `@` | TXT | `v=spf1 include:mx.ovh.com ~all` | `/recommendedDNSRecords` [V], [D] | rien (aucun SPF actuel) ; **un seul** SPF |
| `ovhmo-selector-1._domainkey` | CNAME | `ovhmo-selector-1._domainkey.5272257.qm.dkim.mail.ovh.net.` | `/dkim` [V] | — |
| `ovhmo-selector-2._domainkey` | CNAME | `ovhmo-selector-2._domainkey.5272258.qm.dkim.mail.ovh.net.` | `/dkim` [V] | — |
| `_dmarc` | TXT | `v=DMARC1;p=none;rua=mailto:<adresse de rapports à désigner par Othmane>` | guide OVH DMARC [D] | — |
| `imap`, `mail`, `smtp` | CNAME | `ssl0.ovh.net.` (inchangés) | zone actuelle | — |
Les noms des deux CNAME DKIM proviennent du service : **ne pas les modifier ni les déduire d'ailleurs**. Le SPF ne contient que OVH : si d'autres services envoient **en tant que** `@legrandalcazar.com` (Brevo pour la newsletter, HotelRunner, autre), leur `include:` doit être ajouté **avant** `~all` ; **leurs valeurs ne sont pas connues** et ne sont pas devinées [?]. DMARC reste en `p=none` plusieurs semaines avant d'envisager `quarantine` [D].
**[A] Faisabilité Wix** : la zone Wix accepte-t-elle des CNAME `…_domainkey`, des TXT SPF/DMARC et la suppression de `redirect.ovh.net` ? (à regarder dans l'interface, sans enregistrer).
**Séquence DKIM** : publier les deux CNAME → attendre la propagation → Console OVH : MX Plan → `legrandalcazar.com` → Vue d'ensemble → pastille **DKIM** → **Activer DKIM** (30 min à 24 h) [D, assistant OVH]. DKIM **ne s'active pas** avant publication des CNAME.

## 3. Architecture proposée (à valider)
Objectifs d'Othmane : `legrandalcazar@gmail.com` reste l'adresse principale ; les adresses professionnelles reçoivent dans Gmail ; certaines sont transférées à Omar et à Othmane ; certaines restent **confidentielles** (direction) ; réponse depuis l'adresse professionnelle quand c'est possible.
**Contrainte Google (mise à jour officielle du 16/12/2026)** [D] : « Envoyer en tant que » pour des adresses tierces, y compris un domaine personnalisé via un serveur SMTP externe, est **maintenu** ; en revanche **Gmailify et l'import POP sur le web s'arrêtent en janvier 2027** (les applications mobiles Gmail et l'accès IMAP continuent). Conséquences : **ne pas bâtir la réception sur POP** (l'ancienne méthode « import POP » du guide OVH est obsolète — OVH le signale lui-même) ; recevoir dans Gmail par **redirection** (transfert), envoyer par « Envoyer en tant que » via SMTP OVH authentifié.
| Besoin | Mise en œuvre | Réserves |
|---|---|---|
| Recevoir dans Gmail | boîte réelle (`Compte email` → Ajouter) + **redirection avec copie locale** vers Gmail (une redirection **par destinataire** : 3 Gmail = 3 redirections) | la copie locale vit dans la boîte d'origine, qui doit exister ; une redirection transfère aussi le **spam** → filtre `[SPAM]` conseillé par OVH ; les redirections comptent dans le quota (1000), pas les boîtes |
| Transférer à Omar / Othmane | redirections supplémentaires depuis la même boîte | idem |
| Adresses confidentielles (direction) | boîte réelle **sans redirection**, lue en webmail Roundcube ou IMAP | pas de copie vers Gmail partagé |
| Envoyer depuis `@legrandalcazar.com` | webmail ou client IMAP/SMTP ; ou Gmail « Envoyer en tant que » avec `smtp.mail.ovh.net` (465 SSL/TLS) ou `ssl0.ovh.net` (587 STARTTLS), identifiant = adresse **complète** | OVH ne garantit plus le chemin Gmail, Google le maintient ; **à tester** ; limites ≈ 200 mails/h/adresse, 300/h/IP |
| `postmaster@` | redirection simple actuelle conservée | — |
Les **noms de boîtes** sont à décider par Othmane (les adresses citées par le site sont le point de départ). **Aucune n'est créée.**
Formulaire du site : `contact.php` écrit à `legrandalcazar@gmail.com` par défaut (`routing` vide) et envoie `From: no-reply@legrandalcazar.com` avec `mail()` ; rattacher le domaine à l'hébergement est un prérequis de l'envoi [D] ; les adresses professionnelles ne seront ajoutées au routage qu'**après** création et test. Passage à SMTP authentifié : non fait.

## 4. Séquence recommandée (ordre OVH confirmé par l'assistant)
0. **Inventaire en lecture seule** : Console OVH → Emails → ancien service *Redirect* / redirections du domaine (si visible) ; liste des adresses réellement utilisées ; export de la redirection `postmaster`. Sans cet inventaire, **ne pas changer les MX**.
1. Créer une première boîte de test (autorisation séparée) ; tester webmail, IMAP (`imap.mail.ovh.net`/`ssl0.ovh.net` 993) et SMTP (465/587) **sans toucher au DNS**.
2. Créer boîtes et redirections retenues (avec copie locale ; filtre `[SPAM]`).
3. **Première action DNS** (zone Wix) : MX (3 lignes), SPF, 2 CNAME DKIM ; **A/AAAA du site inchangés**. Propagation ≤ 24 h ; `isMXValid`/`isSPFValid` doivent passer au vert.
4. Activer DKIM (Console) ; attendre ; puis `_dmarc` `p=none`.
5. Tests : réception depuis une boîte extérieure vers chaque adresse ; redirection vers Gmail ; envoi vers Gmail/Outlook/boîte tierce ; en-têtes `spf=pass`, `dkim=pass`, `dmarc=pass`.
6. Conserver l'ancien circuit visible 14 jours (voir §6).
**Jamais le même jour** que la bascule du site ni du changement de serveurs de noms. Une zone OVH **doit contenir tous ces enregistrements** avant tout changement de NS (un changement de serveurs ne réplique pas l'ancienne zone [D, assistant OVH]).

## 5. Plan de test (aucun mail réel de client)
Boîte de test uniquement ; adresses d'expédition de test d'Othmane ; vérifier l'absence de rebond sur `contact@`, `reservations@`… (selon routage décidé) ; formulaire de recette vers l'adresse de test ; critère de non-régression le jour du site : mail entrant/sortant dans l'heure.

## 6. Retour arrière messagerie
Avant : export de la zone Wix, capture de la redirection `postmaster` et de l'écran MX/SPF/DKIM du service. Retour : remettre MX 1 `mx4` / 10 `mx3` / 100 `redirect.ovh.net.`, supprimer SPF, CNAME DKIM et `_dmarc` (TTL 3600 non abaissable chez Wix ; propagation annoncée jusqu'à 48 h). Ne supprimer aucune redirection historique avant 14 jours de réception confirmée sur le nouveau circuit.

## 7. À obtenir
Inventaire du routage actuel des adresses ; noms de boîtes et destinataires ; adresse de rapports DMARC ; expéditeurs tiers légitimes (Brevo, HotelRunner…) ; faisabilité Wix des enregistrements §2.

## Mise à jour révision 7 (17/12/2026, nuit) — constats OVH relayés
Relevés en lecture seule par ChatGPT (non revérifiés par Claude) : domaine actif, renouvellement automatique, **expiration le 22/01/2027**, carte valide jusqu'à 09/2031, verrouillage de transfert actif ; DNS `ns6.wixdns.net` / `ns7.wixdns.net` (zone OVH présente mais non autoritaire) ; offre `MXPLAN 100` avec 0 boîte, 1 redirection (`postmaster@` → compte personnel), 0 liste, 0 répondeur ; DKIM désactivé ; diagnostic MX : les MX actifs ne pointent pas vers l'offre OVH. Attendus selon la Console : MX `mx1.mail.ovh.net` (1), `mx2.mail.ovh.net` (5), `mx3.mail.ovh.net` (100) ; CNAME `ovhmo-selector-1._domainkey` → `…5272257.qm.dkim.mail.ovh.net`, `ovhmo-selector-2._domainkey` → `…5272258.qm.dkim.mail.ovh.net`. **La délivrabilité n'est pas considérée comme vérifiée.** Aucune modification des MX, SPF, DKIM, DMARC : la migration de messagerie reste un chantier indépendant, après la stabilisation du site.
