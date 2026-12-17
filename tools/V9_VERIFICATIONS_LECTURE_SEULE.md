# Prochaine série de vérifications — lecture seule, dans l'ordre (reprise du 18/12/2026)

Aucune commande ci-dessous ne modifie OVH, Wix, un DNS, HotelRunner ou le dépôt. Colle les résultats (sans mot de passe, clé ni jeton).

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
