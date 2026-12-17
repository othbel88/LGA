# Plan DNS et migration SEO (17/12/2026) — lecture seule, aucun changement

## 1. DNS : constat vérifié (résolveur public dns.google, 17/12/2026)
| Nom | Type | Valeur observée | TTL | Fonction |
|---|---|---|---|---|
| legrandalcazar.com | NS | ns6.wixdns.net, ns7.wixdns.net | 21600 | **DNS faisant autorité = Wix** (domaine enregistré chez OVH, délégué à Wix) |
| legrandalcazar.com | A | 185.230.63.186 / .107 / .171 | 3600 | site Wix (apex) |
| www | CNAME | cdn3.wixdns.net | 3600 | site Wix |
| legrandalcazar.com | MX | 1 mx4.mail.ovh.net · 10 mx3.mail.ovh.net · 100 redirect.ovh.net | 3600 | **messagerie OVH — à conserver** |
| legrandalcazar.com | TXT | aucune réponse (requête unique) | — | SPF/DMARC/vérifications non observés |
Non encore inventoriés (à exporter de Wix, je n'y ai pas accès) : AAAA, CAA, DKIM (`*._domainkey`), `_dmarc`, vérifications Google/Search Console, enregistrements HotelRunner/autres services, sous-domaines de langue (`en.legrandalcazar.com`…), DNSSEC. **Demande : export ou captures de la zone dans Wix (Domaines → DNS).**
Alerte : l'absence de TXT/SPF/DMARC observée est à confirmer ; si réelle, le courrier envoyé par le site (`mail()`) risque le spam → à corriger côté zone avant bascule.

## 2. Scénarios
| Critère | A. Garder DNS Wix, modifier A/CNAME | B. Transférer les DNS vers OVH (réplication complète) |
|---|---|---|
| Courrier | inchangé (MX restent) | à recopier à l'identique, risque d'oubli |
| Dépendance Wix | oui (zone) | non |
| Facilité / rollback | simple, retour en 1 modification, TTL 3600 | 2 étapes (NS puis zone), propagation NS 24–48 h, rollback plus lent |
| SSL | certificat OVH émis une fois le DNS pointé | idem |
| Risque | Wix peut limiter l'édition de l'apex/A (à vérifier) | élevé si zone incomplète |
**Recommandation : A pour la bascule** (changement minimal, réversible), B en chantier distinct ensuite, une fois la zone complète exportée.
Procédure A (non exécutée) : sauvegarde zone → abaisser les TTL à 300 s 48 h avant → préprod validée → certificat OVH prêt → remplacer A apex par 145.239.37.162 (et AAAA par 2001:41d0:301::30 si le site OVH répond en IPv6) et CNAME `www` par l'hôte OVH/A → vérifier (`curl -I`, HTTPS, formulaires, mail) → remonter les TTL. Conditions d'annulation : certificat invalide, 5xx, formulaires KO, courrier perturbé → restaurer les anciennes valeurs du tableau ci-dessus.

## 3. Plan SEO
- Inventaire des URL Wix : sitemap actuel + Search Console (export « Pages ») ; `tools/REDIRECTIONS.md` couvre 168 anciennes adresses, testées localement (575/575), chacune en 301 directe, sans chaîne ni boucle ; `.htaccess` : apex→www, HTTP→HTTPS.
- URL non reproductibles (`covid-19`, `compte`, `llms.txt`) : réponse 410 volontaire.
- Canonical sur `https://www.legrandalcazar.com/…`, hreflang 9 langues + x-default, sitemap 225 URL, robots autorisant tout sauf `/api/`.
- Anciens sous-domaines de langue : à inventorier (DNS Wix) ; prévoir 301 vers `/<langue>/` ; l'observation « Accueil → en.legrandalcazar.com » (retour HotelRunner) est à traiter côté HotelRunner séparément, sans modification ici.
- Après bascule : soumettre le sitemap dans Search Console, suivre indexation/404/erreurs 14 jours, vérifier aperçus WhatsApp/Open Graph.
- Liens HotelRunner (9 langues) : `https://le-grand-alcazar-riad.hotelrunner.com/bv3/search?locale=<fr-FR|en-US|es-ES|it-IT|de-DE|ar-SA|zh-CN|ko|ru>` + paramètre `search` (JSON) pour la recherche ; aucun changement HotelRunner à faire ici ; limites : voir rapport de préparation §3.
