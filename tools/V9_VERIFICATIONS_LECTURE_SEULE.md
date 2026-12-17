# Vérifications en lecture seule — **VERSION DÉFINITIVE : révision 5** (17/12/2026, soir)

Aucune commande ci-dessous ne modifie OVH, Wix, un DNS, HotelRunner ou le dépôt. Colle les résultats (sans mot de passe, clé ni jeton).

## État : ce qui est DÉJÀ vérifié et documenté (ne pas refaire)
| Contrôle | Résultat | Source |
|---|---|---|
| SSH `lga-ovh`, `.ovhconfig` (PHP 8.4, `http.firewall=none`, production, stable64), PHP CLI 8.4.28, `www/` + lien `index.html`, `/homez.1566` → `/home` | fait | Othmane |
| Adresse technique en HTTPS | échec `curl 60` (attendu) | Othmane |
| Zone DNS Wix (22 enregistrements) ; NS, A, MX, `_dmarc` NXDOMAIN, CAA, DS | fait | export + dns.google |
| Offre mail : MX Plan 100, MX attendus (mx1/mx2/mx3), SPF, deux CNAME DKIM, redirection `postmaster`, quotas | fait | assistant OVH (API, lecture seule) + captures |
| Zone OVH inactive (18 enregistrements) comparée à la zone Wix (22) | fait | `V9_PLAN_DNS_SEO.md` §1ter |
| Hébergement : 250 Go/0 Mo, Apache 2.4, PHP 8.4/8.5 pris en charge, logs, un seul site `www`, expiration domaine 22/01/2027 | fait (lecture API) | assistant OVH |
| Certificat : import externe exige aussi un pointage préalable | fait | doc OVH `ssl-custom` + assistant |
| **Wix (conseiller, écrit)** : A apex et CNAME `www` modifiables en gardant les NS Wix ; retour possible sans perte ; propagation ≤ 48 h (retour compris) ; sous-domaines multilingues non pris en charge en pointage ; TTL 300 s impossible | fait | message Wix, à archiver |
| Gmail : « Send as » maintenu ; POP web et Gmailify arrêtés en janvier 2027 | fait | page Google du 16/12/2026 |
| Wix : langues, hébreu masqué (1 075/3 146 mots), URL en sous-répertoires, abonnement | fait | captures |
| Search Console : propriété unique `www` (préfixe), 12 exports exploités, 149 URL, 155 liens externes | fait | exports |
| Redirections : 302 lignes testées localement ; suites de tests | fait | `V9_MAPPING_REDIRECTIONS_SEO.csv` |
## Série **restante** (les étapes 1 à 5 ci-dessous sont à lire en ne traitant que ce qui n'est pas dans le tableau)
Priorité haute : (a) **Wix** : [A apex / CNAME `www` : **fait**] ; restent : CNAME de langue modifiables ? la zone accepte-t-elle TXT, CNAME `_domainkey`, `_dmarc`, `ovhcontrol` ? (**le TXT `ovhcontrol` et l'A `recette` sont vérifiés pendant A2 lui-même**) ; (b) **inventaire du routage actuel** des adresses `@legrandalcazar.com` (ancien service *Redirect*) avant tout changement de MX ; (c) Search Console → Paramètres → Validation de la propriété (attendu : balise HTML) ; (d) comportement actuel de `he.` et des autres sous-domaines : `curl -sIL https://he.legrandalcazar.com/ | head` ; (e) ligne « Global PHP version » du manager ; (f) empreinte SSH vs source OVH officielle ; (g) moyen de paiement du renouvellement du domaine (22/01/2027). **Aucune de ces lectures ne bloque A1/A2 ni la préproduction**, qui ne dépend que de A1–A4.

## Étape 1 — Manager OVH (navigateur, rien à valider)
1. Web Cloud → Emails (ou Email Pro / Exchange) : **nom exact de l'offre mail** de `legrandalcazar.com`, nombre de comptes, page « DNS / DKIM » si présente (capture, sans saisir quoi que ce soit).
2. Web Cloud → Noms de domaine → `legrandalcazar.com` : onglets « Serveurs DNS » (ns6/ns7 Wix attendus), « Zone DNS » (existe-t-il une zone OVH inactive ?), DNSSEC (attendu : non), verrou de transfert, date d'expiration, contacts.
3. Web Cloud → Hébergements → `mstmlap…` → Informations générales : **version PHP web**, quota disque réel, IPv4/IPv6 ; onglet « Multisite » (liste actuelle) ; onglet SSL (certificats) ; onglet « Statistiques et logs » (emplacement des journaux).
4. Web Cloud → Hébergements → onglet FTP-SSH : état SSH activé (déjà fonctionnel).

## Étape 2 — Mac, SSH lecture seule
```
ssh lga-ovh 'cat ~/.ovhconfig; echo ---; ls -la ~ ; echo ---; ls -la ~/www; readlink ~/www/index.html'
ssh lga-ovh 'quota -s 2>/dev/null || du -sh ~ 2>/dev/null | tail -1'
ssh lga-ovh 'ls -d ~/logs ~/logs/* 2>&1 | head'
ssh-keyscan -t ed25519 ssh.cluster130.hosting.ovh.net 2>/dev/null | ssh-keygen -lf -
curl -sI https://mstmlap.cluster130.hosting.ovh.net/ | head -15
```
Empreinte SSH : la comparer à celle indiquée dans la documentation officielle OVH ou dans le manager (si aucune source officielle n'affiche l'empreinte, le noter comme non vérifiable). `curl -sI` : indique le certificat/HTTPS de l'adresse technique et quelques modules Apache.

## Étape 3 — Mac, DNS (aucune écriture)
```
for h in legrandalcazar.com www fr en es it de ar zh ko ru he recette; do echo "== $h"; dig +short $( [ $h = legrandalcazar.com ] && echo legrandalcazar.com || echo $h.legrandalcazar.com ) ; done
dig +short NS legrandalcazar.com; dig +short TXT legrandalcazar.com; dig +short CAA legrandalcazar.com; dig +short AAAA legrandalcazar.com
dig TXT _dmarc.legrandalcazar.com +noall +comments | head -3
dig +dnssec DS legrandalcazar.com @8.8.8.8 +noall +answer
dig @ns6.wixdns.net legrandalcazar.com ANY +noall +answer
dig +short SOA legrandalcazar.com
```
DKIM : **ne pas deviner le sélecteur** ; après l'étape 1, interroger uniquement le nom donné par OVH (`dig TXT <sélecteur>._domainkey.legrandalcazar.com`). `recette` doit rester sans réponse (non créé).

## Étape 4 — Wix (tableau de bord, consultation seule)
1. Domaines → `legrandalcazar.com` : méthode de connexion (serveurs de noms attendus), « Gérer les enregistrements DNS » : **voir si l'A apex et le CNAME `www` sont modifiables ou verrouillés** (ne pas cliquer sur Modifier/Supprimer/Enregistrer).
2. Multilingue : liste des langues **dont l'hébreu** (actif, brouillon, absent ?), mode d'URL (sous-domaines), état de publication, SEO par langue.
3. Abonnement/plan Wix : date de renouvellement (ne rien résilier).
4. **Message à envoyer au support Wix** (envoi par toi) :
> Bonjour, notre domaine legrandalcazar.com (enregistré chez OVH, serveurs de noms ns6/ns7.wixdns.net) utilise les sous-domaines multilingues fr, en, es, it, de, ar, zh, ko, ru, he. Nous envisageons de reprendre la gestion DNS chez OVH et de connecter le site Wix par pointage pendant une période de transition. 1) Les sous-domaines multilingues existants continueront-ils à être servis par Wix en mode pointage, avec quels enregistrements ? 2) Tant que les serveurs de noms restent chez Wix, pouvons-nous modifier l'enregistrement A de l'apex et le CNAME www sans affecter les sous-domaines de langue ? 3) Quelle est la procédure officielle et le délai pour revenir aux serveurs de noms Wix ? Merci de répondre par écrit.

## Étape 5 — Search Console (consultation, export)
1. Propriétés disponibles : domaine `legrandalcazar.com` et/ou préfixes `www`, `en.`, `fr.`, … `he.` (vérifier la propriété de chacun).
2. Indexation → Pages : export CSV « URLs indexées » et « Non indexées » ; filtre `he.` à part.
3. Performances → Pages, 16 mois : export CSV des URL avec clics/impressions ; même chose par sous-domaine.
4. Liens : principaux sites référents (liens vers les anciennes URL, dont `he.`).
5. Sitemaps : état des sitemaps Wix (`sitemap.xml`, `pages-sitemap.xml`, sitemaps par langue).
Résultat : je rapproche ces exports de `REDIRECTIONS.md` (168 anciennes adresses) et produis le tableau « URL ancienne → destination → statut » + la décision proposée pour `he.`.

## Étape 6 — Rien à faire côté HotelRunner, Booking.com, Expedia, LGA PILOT.

## Mise à jour révision 7 (17/12/2026, nuit)
Vérifications faites par Claude en lecture/local : balise Search Console dans le fichier généré ; absence de script Google dans le build ; `.htaccess` de production sans authentification ni noindex ; suites de tests (détail dans le rapport rév. 7) ; documentation OVH Load Balancer sur `X-Forwarded-*` consultée. Faites par ChatGPT (relayées) : Search Console, Analytics, Tag Manager, Console OVH, source du site Wix. **À faire** : audit distant, `verify` sur OVH, essais appareils.
