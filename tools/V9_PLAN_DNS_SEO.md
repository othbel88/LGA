# Plan DNS et migration SEO — version révisée (17/12/2026)

Statut : **plan soumis à validation. Aucun DNS, aucun site Wix, aucun HotelRunner, aucun OVH modifié.**
Légende : [V] vérifié (export Wix fourni par Othmane, ou résolveur public dns.google) · [D] documentation officielle lue · [H] hypothèse / à vérifier · [?] inconnu.

## 1. Preuves : inventaire complet de la zone Wix (export CSV + BIND, 22 enregistrements, concordants)
| # | Nom | Type | Valeur | TTL | Fonction | Statut |
|---|---|---|---|---|---|---|
| 1-3 | `@` | A | 185.230.63.171 / .186 / .107 | 3600 | site Wix (apex) | [V] |
| 4 | `@` | MX 1 | mx4.mail.ovh.net. | 3600 | messagerie OVH — **à conserver** | [V] |
| 5 | `@` | MX 10 | mx3.mail.ovh.net. | 3600 | messagerie OVH — **à conserver** | [V] |
| 6 | `@` | MX 100 | redirect.ovh.net. | 3600 | messagerie OVH — **à conserver** | [V] |
| 7-8 | `@` | NS | ns6 / ns7.wixdns.net | 86400 | délégation vers Wix | [V] |
| 9 | www | CNAME | cdn3.wixdns.net. | 3600 | site Wix | [V] |
| 10-18 | fr, en, es, it, de, ar, zh, ko, ru | CNAME | cdn3.wixdns.net. | 3600 | sous-domaines de langue Wix | [V] |
| 19 | **he** | CNAME | cdn3.wixdns.net. | 3600 | sous-domaine hébreu — **langue absente de la V9** | [V] |
| 20-22 | imap, mail, smtp | CNAME | ssl0.ovh.net. | 3600 | accès messagerie OVH — **à conserver** | [V] |

Absents de l'export **et** de la zone publique : SPF, DKIM, DMARC, AAAA, CAA, SRV, TXT de vérification. Requêtes publiques [V, 17/12/2026] : `TXT` à l'apex → aucune réponse ; `_dmarc.legrandalcazar.com` → NXDOMAIN ; `CAA` → aucune réponse. DKIM : le sélecteur dépend de l'offre mail, non interrogé. DNSSEC : aucun DNSKEY, aucun DS chez `.com` → domaine **non signé** [V]. Le fichier BIND n'a pas de SOA ni de TXT : il **ne doit pas être importé tel quel**.
Limites de l'export [H] : Wix peut ne pas exporter des enregistrements gérés par Wix lui-même (validations de certificat, éventuels TXT de service). Une absence de TXT dans la zone **publique** confirme toutefois que rien de tel n'est publié aujourd'hui, au moins à l'apex ; les noms `_dmarc`, `*._domainkey`, `_acme-challenge` n'ont pas été interrogés individuellement (à faire : voir §7).
**Messagerie : ne rien déduire.** L'offre mail OVH exacte (MX Plan, Email Pro, Exchange…) n'est pas connue ; les valeurs SPF/DKIM/DMARC à publier dépendent d'elle et ne sont **pas proposées ici**. À lire dans le manager OVH (Web Cloud → Emails → Zone DNS / « Diagnostic »).

## 2. Constat structurant
Le domaine est **enregistré chez OVH mais délégué à Wix** (NS = Wix). Conséquences : (1) la zone DNS réelle est chez Wix ; (2) OVH peut reprendre la délégation sans transfert de domaine (simple changement de serveurs DNS dans le manager) ; (3) Wix documente deux modes de connexion — noms de serveurs (actuel) et « pointage » (A + CNAME, DNS hébergés ailleurs) [D]. Wix indique pour le pointage : A `@` = 185.230.63.107 et CNAME `www` = `pointing.wixdns.net`, et d'**ajouter les deux** sinon le site apparaît « non sécurisé » [D]. Les valeurs actuelles de la zone (3 A, `cdn3.wixdns.net`) diffèrent de celles du mode pointage : **à ne pas substituer sans confirmation Wix** [H].
[?] Les sous-domaines de langue (`fr.` … `he.`) sont créés par la fonction multilingue de Wix ; **rien dans la documentation lue n'indique s'ils continuent de fonctionner en mode pointage**. À confirmer auprès du support Wix (gratuit) avant d'envisager B ou C.

## 2bis. Mise à jour du 17/12/2026 (soir) — sous-domaines multilingues Wix
Documentation Wix [D] : Wix **ne peut pas créer** de sous-domaines multilingues si le domaine est connecté en **pointage** ; ils exigent la connexion par **serveurs de noms Wix**, apparaissent comme des CNAME dans la zone DNS, et Wix demande de **ne pas modifier ces enregistrements**. La même page **ne dit pas** ce qui arrive aux sous-domaines existants lors d'un passage au pointage ou d'un changement de NS [D, silence]. Chaque sous-domaine a son propre sitemap/robots côté Wix.
Vérifié [V] : ton export montre bien 10 CNAME de langue (`fr`, `en`, `es`, `it`, `de`, `ar`, `zh`, `ko`, `ru`, `he`) vers `cdn3.wixdns.net`, créés par ce mécanisme.
Conséquence : **le comportement des sous-domaines existants après changement de NS ne peut pas être garanti** ; l'hypothèse prudente est qu'ils cesseront de fonctionner dès que Wix ne gère plus la zone. Le scénario C n'est donc retenu que sous **confirmation écrite de Wix** (modèle de message dans `V9_VERIFICATIONS_LECTURE_SEULE.md`). Les sous-domaines étant des adresses anciennes à rediriger en 301 de toute façon, le risque est transitoire mais réel pour le SEO et pour les liens externes (dont HotelRunner « Accueil → en. »).
Variante **C-court** : si Wix ne confirme pas, l'étape 1 (NS → OVH) et l'étape 2 (site → OVH + redirections des sous-domaines) sont enchaînées à quelques heures d'écart (validées en préprod) pour réduire la fenêtre où ces sous-domaines seraient hors service ; c'est de fait B préparé et réversible. À défaut → **A** (statu quo NS Wix, seuls l'A de l'apex et le CNAME `www` changent). **Conditions de maintien de A, à vérifier [A]** : (1) le tableau de bord Wix autorise la modification/suppression de l'A apex et du CNAME `www` tant que le site Wix est connecté (sinon il faudrait déconnecter le domaine du site, donc couper Wix) ; (2) Wix continue de servir les 10 sous-domaines de langue tant que NS = Wix, même si l'apex et `www` ne pointent plus vers Wix ; (3) l'abonnement Wix reste actif jusqu'à la fin de la migration (aucune résiliation sans accord).
**Décisions validées par Othmane (17/12/2026)** : C privilégié à terme sous réserve de confirmation écrite Wix, sinon A après vérification de ses conditions ; préproduction sur `recette.legrandalcazar.com` ; décision `he.` **reportée** (Search Console + configuration multilingue Wix). **Aucune exécution autorisée.**

## 3. Comparaison des trois scénarios
| Critère | A. DNS Wix conservés, on ne change que les enregistrements web | B. DNS chez OVH, zone répliquée, bascule du site dans la foulée | C. DNS chez OVH d'abord (site Wix conservé), puis site OVH plus tard |
|---|---|---|---|
| Dépendance Wix à terme | oui (zone chez Wix) | non | non (après étape 2) |
| Mail | inchangé | à recopier à l'identique | à recopier, vérifié avant toute autre étape |
| Site Wix pendant la migration | oui jusqu'à la bascule | non : coupure si zone incomplète | **oui**, via pointage (A/CNAME) [D] |
| Nombre d'étapes à risque | 1 | 1 (grosse) | 2 (petites, séparables) |
| Sous-domaines de langue Wix | inchangés tant que Wix sert le site | à reproduire | à reproduire en étape 1 ; **risque [?]** |
| Retour arrière | modifier 2 enregistrements chez Wix (TTL 3600→300) | long (NS, cache 24-48 h) | étape 1 : rendre les NS à Wix (86400 s côté parent/NS) ; étape 2 : A/CNAME |
| SSL OVH | possible seulement après pointage vers OVH | idem | idem à l'étape 2, avec DNS déjà sous contrôle OVH |
| Cohérence avec ta préférence | non | oui | **oui** |

**Recommandation (révisée) : C privilégié à terme, mais seulement sous confirmation écrite Wix ; A sinon.** C sépare deux risques (mail+DNS, puis site), garde Wix en ligne pendant la stabilisation, et atteint ton objectif (sortir de Wix). **Condition préalable bloquante : confirmation Wix** que le site et les sous-domaines de langue restent servis après passage au pointage. Sans cette confirmation → rester sur A pour la bascule du site et reporter le changement de NS à une phase distincte.
Conditions de maintien Wix pendant l'étape 1 [D/H] : abonnement Wix actif, domaine connecté en pointage (A + CNAME corrects), délai de propagation jusqu'à 48 h, Wix n'assure plus l'assistance DNS en mode pointage.

## 4. Tableau des enregistrements — actuel / futur / retour arrière (rien n'est appliqué)
**Étape 1 de C : zone préparée chez OVH, puis NS → OVH (site toujours Wix).**
| Nom | Type | Actuel (Wix) | Futur (zone OVH, étape 1) | Retour arrière |
|---|---|---|---|---|
| `@` | A | 3 IP Wix | 185.230.63.107 *(valeur Wix pointage [D], à confirmer)* — ou les 3 IP actuelles si Wix le confirme | remettre NS Wix |
| `www` | CNAME | cdn3.wixdns.net. | `pointing.wixdns.net.` *(à confirmer)* — ou cdn3.wixdns.net. | idem |
| fr…ru, he | CNAME | cdn3.wixdns.net. | identiques tant que Wix les sert **[?]** | idem |
| `@` | MX 1/10/100 | mx4 / mx3 / redirect.ovh.net. | **identiques** | idem |
| imap, mail, smtp | CNAME | ssl0.ovh.net. | **identiques** | idem |
| `@` | TXT SPF/DMARC, DKIM | absents | **non ajoutés ici** — selon offre mail (décision §9) | — |
| `@` | NS | ns6/ns7.wixdns.net | NS OVH du domaine | NS Wix |
**Étape 2 : bascule du site vers OVH (zone déjà chez OVH, TTL abaissé à 300 s 48 h avant).**
| Nom | Futur | Retour arrière |
|---|---|---|
| `@` | A 145.239.37.162 (+ AAAA 2001:41d0:301::30 seulement si HTTPS IPv6 testé) | A Wix de l'étape 1 |
| `www` | CNAME `mstmlap.cluster130.hosting.ovh.net.` **ou** A 145.239.37.162 *(à trancher ; l'hôte exact est à relever dans le manager)* | valeur de l'étape 1 |
| fr, en, es, it, de, ar, zh, ko, ru, **he** | CNAME/A vers l'hébergement OVH + redirection 301 (§5) | CNAME cdn3.wixdns.net. |
| `_ovhcontrol`/validation multisite | selon l'assistant OVH | supprimer |
| MX, imap/mail/smtp | inchangés | — |

## 5. Anciens sous-domaines de langue — stratégie SEO
Chaque sous-domaine (`fr.` … `ru.`) doit **répondre en HTTPS** (donc être déclaré sur l'hébergement et figurer dans le certificat) puis rediriger en **301** vers l'équivalent de `https://www.legrandalcazar.com/` : `fr.`→ racine, `en.`→ `/en/`, `es.`→ `/es/`, etc., en conservant le chemin quand une page équivalente existe (la table de `REDIRECTIONS.md` traite les noms de pages). Règle Apache hôte-dépendante à ajouter **avant** les règles actuelles (non appliquée) :
```
RewriteCond %{HTTP_HOST} ^(en|es|it|de|ar|zh|ko|ru)\.legrandalcazar\.com\.?(:\d+)?$ [NC]
RewriteRule ^(.*)$ https://www.legrandalcazar.com/%1/$1 [R=301,L]
RewriteCond %{HTTP_HOST} ^fr\.legrandalcazar\.com\.?(:\d+)?$ [NC]
RewriteRule ^(.*)$ https://www.legrandalcazar.com/$1 [R=301,L]
```
Limite : un ancien chemin renommé subit **deux** 301 (hôte puis page) ; acceptable et à tester, sinon règles croisées. Observation « Accueil → en.legrandalcazar.com » (retour HotelRunner) : dépend de la configuration HotelRunner, **non modifiée ici** ; cette redirection la rendra fonctionnelle une fois en place.
**`he.legrandalcazar.com` (hébreu).** Existence confirmée par l'export [V] ; **historique non vérifié** : je n'ai pas pu charger la page (accès refusé pendant la vérification) ni l'historique d'indexation. Aucune version hébraïque n'existe en V9 et il n'y a pas de hreflang `he`. Stratégie proposée, à valider : **301 de `he.` vers `https://www.legrandalcazar.com/en/`** (page d'accueil anglaise ; chemins connus vers leur équivalent anglais), car (a) la langue la plus proche en V9 est l'anglais pour un public hébréophone, (b) un 301 transfère le signal des liens entrants éventuels, (c) un 410 perdrait ces signaux. Alternative : 410 si Search Console montre **aucune URL hébraïque indexée ni lien entrant**. Décision à prendre après lecture de Search Console (propriété `he.`) et de la configuration multilingue Wix (Hébreu activé ? contenus ?).

## 6. SEO — migration
URL anciennes : 168 couvertes par `REDIRECTIONS.md` (575/575 testées localement, 301 directes, sans boucle) ; `covid-19`, `compte`, `llms.txt` en 410 volontaire. Canonical `https://www…`, hreflang 9 langues + x-default, sitemap 225 URL, robots autorisant tout sauf `/api/`. Après bascule : soumission du sitemap, suivi 404/indexation/liens 14 jours, aperçus WhatsApp/Open Graph. **Avant toute migration SEO** : vérifier dans Search Console les anciennes URL réellement indexées (rapport Pages + Performances par page, 16 mois) et leur destination ; rapprocher l'export de `REDIRECTIONS.md` ; tout chemin indexé sans destination est ajouté (301 vers la meilleure page, ou 410 justifié) avant la bascule. Résultat attendu : tableau « URL ancienne → destination → statut ». Non fait à ce jour [?].
Liens HotelRunner (9 langues) : `https://le-grand-alcazar-riad.hotelrunner.com/bv3/search?locale=<fr-FR|en-US|es-ES|it-IT|de-DE|ar-SA|zh-CN|ko|ru>` + `search=<JSON>` ; **aucune modification HotelRunner**. Limites connues : pas de lien profond par chambre, chinois traditionnel, `child_count:?` brut en arabe, plafonds par chambre, mélange de langues multi-onglets.

## 7. Vérifications DNS restantes (lecture seule)
Interroger depuis ton Mac (`dig` disponible) : `dig +short TXT _dmarc.legrandalcazar.com`, `TXT default._domainkey…` (et sélecteurs OVH usuels après lecture de l'offre mail), `CAA`, `AAAA`, `dig @ns6.wixdns.net legrandalcazar.com ANY`. Ne rien déduire d'une absence unique.

## 8. Procédure et conditions d'annulation
Étape 1 (si C validé) : sauvegarde export Wix ✔ · préparer la zone dans OVH **sans changer les NS** · comparer `dig @<ns OVH>` à l'export enregistrement par enregistrement · confirmation écrite Wix · TTL 300 s (les NS à 86400 s resteront lents à revenir) · fenêtre à faible trafic · changement NS · contrôle : site, 9 sous-domaines, MX, imap/mail/smtp, envoi/réception de test · surveillance 48 h. **Annulation** : tout écart de réponse, site Wix en erreur « non sécurisé », courrier perturbé → NS d'origine (ns6/ns7.wixdns.net).
Étape 2 : voir `V9_PREPARATION_OVH.md` §SSL et §préproduction.

## 9. Décisions à prendre
1. Scénario C (recommandé) sous réserve de confirmation Wix ; sinon A.
2. Stratégie `he.` : **reportée** (analyse Search Console + configuration multilingue Wix) ; hypothèses : 301 → `/en/` ou 410.
3. SPF/DKIM/DMARC : à définir après identification de l'offre mail OVH.
4. Valeurs exactes du pointage Wix (A/CNAME) : à confirmer par Wix.
