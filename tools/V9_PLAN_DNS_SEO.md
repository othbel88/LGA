# Plan DNS et migration SEO — **VERSION DÉFINITIVE : révision 5** (17/12/2026, soir)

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

Absents de l'export **et** de la zone publique : SPF, DKIM, DMARC, AAAA, CAA, SRV, TXT de vérification. Requêtes publiques [V, 17/12/2026] : `TXT` à l'apex → aucune réponse ; `_dmarc.legrandalcazar.com` → NXDOMAIN ; `CAA` → aucune réponse. DKIM : sélecteurs `ovhmo-selector-1/2` (fournis par le service MX Plan), **NXDOMAIN** à ce jour ; valeurs : `V9_PLAN_MESSAGERIE_OVH.md`. DNSSEC : aucun DNSKEY, aucun DS chez `.com` → domaine **non signé** [V]. Le fichier BIND n'a pas de SOA ni de TXT : il **ne doit pas être importé tel quel**.
Limites de l'export [H] : Wix peut ne pas exporter des enregistrements gérés par Wix lui-même (validations de certificat, éventuels TXT de service). Une absence de TXT dans la zone **publique** confirme toutefois que rien de tel n'est publié aujourd'hui, au moins à l'apex ; les noms `_dmarc`, `*._domainkey`, `_acme-challenge` n'ont pas été interrogés individuellement (à faire : voir §7).
**Messagerie : ne rien déduire.** L'offre mail OVH exacte (MX Plan, Email Pro, Exchange…) n'est pas connue ; les valeurs SPF/DKIM/DMARC à publier dépendent d'elle et ne sont **pas proposées ici**. À lire dans le manager OVH (Web Cloud → Emails → Zone DNS / « Diagnostic »).


## 1bis. Faits nouveaux du 17/12/2026 (soir) [V = fournis par Othmane ou vérifiés]
- **Structure d'URL Wix par sous-répertoires** [V] : `www.legrandalcazar.com/en`, `/es/...` (Wix : « structure d'URL : sous-répertoires ») ; Search Console ne contient **aucune** URL de sous-domaine de langue. Les 10 CNAME `fr.`…`he.` sont donc très probablement **hérités** de l'ancienne configuration multilingue [H] — leur rôle HTTP actuel (répondent-ils ? redirigent-ils ?) **n'est pas vérifié** (fetch refusé).
- **Hébreu** [V] : langue **masquée** dans Wix (1 075 / 3 146 mots traduits) ; décision d'Othmane : ne pas publier maintenant, pouvoir le réintroduire (§5).
- **Search Console** [V] : une seule propriété, **préfixe d'URL `https://www.legrandalcazar.com/`** — l'absence de données `he.` ne prouve rien. Ownership actuel : balise HTML (§6.3).
- **Messagerie** [V] : offre **MX Plan 100** activée ; MX attendus 1 mx1 / 5 mx2 / 100 mx3 (zone Wix actuelle : mx4 / mx3 / `redirect.ovh.net`) ; SPF, 2 CNAME DKIM et redirection `postmaster` lus — `V9_PLAN_MESSAGERIE_OVH.md`.
- **Adresse technique OVH** : HTTPS invalide (`curl 60`) → pas de recette sur cette adresse.
- **Domaine** [V, assistant OVH] : enregistré chez OVH, **expiration 22/01/2027**, renouvellement automatique ; zone OVH **inactive** (18 enregistrements, `dns113.ovh.net`/`ns113.ovh.net`) ; hébergement `mstmlap.cluster130` : 250 Go, 0 Mo, un seul site (`www`), 100 sites autorisés. **À vérifier : moyen de paiement du renouvellement avant le 22/01/2027** (hors migration, mais un domaine expiré couperait tout).
- Wix : abonnement Business Plus payé le 02/05/2026, échéance 02/05/2028, renouvellement auto apparemment désactivé [V] ; **pas de confirmation écrite Wix** à ce jour.

## 1quater. Confirmation écrite d'un conseiller Wix (17/12/2026, 19 h) [V — fournie par Othmane]
1. **Modifier l'A apex et le CNAME `www` vers OVH est autorisé tout en conservant les serveurs DNS Wix.**
2. **Retour aux anciennes valeurs possible**, sans perte de contenu, de traductions ni de paramètres du site Wix.
3. **Propagation jusqu'à 48 h, y compris lors du retour arrière.**
4. **Sous-domaines multilingues Wix non pris en charge en mode pointage.**
5. **Impossible d'abaisser manuellement le TTL à 300 s.**
**Conséquences** : le **scénario A est retenu** ; le **transfert définitif des serveurs DNS vers OVH (D) est reporté après stabilisation du nouveau site** ; **plus d'attente de 48 h** liée au TTL ; retour arrière à considérer comme **lent** (§8, `V9_PREPARATION_OVH.md` §5.4) ; les anciens sous-domaines de langue ne seront plus servis par Wix après S — leurs CNAME sont repointés vers OVH pour la redirection **si** Wix autorise leur modification (à vérifier, S0), sinon ils restent sans service (aucune URL de sous-domaine dans Search Console, impact SEO attendu faible, non bloquant). Le texte exact de la réponse Wix est à **archiver** par Othmane avec les sauvegardes.

## 1ter. Comparaison des zones : Wix (active, 22 enregistrements) / OVH (inactive, 18 enregistrements) [V]
Zone OVH : 2 NS, 3 MX, 1 A, 1 TXT (SPF), 3 SRV, 8 CNAME (SOA non compté) = 18. **Rien n'a été modifié dans l'une ou l'autre.**
| Élément | Zone Wix (active) | Zone OVH (inactive) | Écart / décision |
|---|---|---|---|
| A apex | 185.230.63.171 / .186 / .107 | **184.72.58.6** (valeur par défaut d'OVH, **pas** l'hébergement) | à **corriger** en 145.239.37.162 avant tout usage de cette zone |
| `www` | CNAME `cdn3.wixdns.net.` | CNAME `legrandalcazar.com.` (suit l'apex) | cohérent seulement une fois l'apex corrigé |
| `fr`…`ru`, `he` (10) | CNAME `cdn3.wixdns.net.` | **absents** | à créer (redirections §5) |
| MX | 1 `mx4` · 10 `mx3` · 100 `redirect.ovh.net.` | **1 `mx1` · 5 `mx2` · 100 `mx3`** (= valeurs attendues par le service) | Wix à aligner (étape M) |
| SPF | absent | `v=spf1 include:mx.ovh.com ~all` (TTL 600) | à publier dans Wix (M) |
| DKIM ×2, DMARC | absents | **absents** | à créer (M) |
| `imap`, `mail`, `smtp` | CNAME `ssl0.ovh.net.` | idem | identiques |
| `pop3` | absent | CNAME `ssl0.ovh.net.` | POP côté Gmail web s'arrête en janvier 2027 ; inoffensif, facultatif |
| `autoconfig`, `autodiscover`, SRV ×3 (`_autodiscover`, `_imaps`, `_submission`) | absents | présents (`mailconfig.ovh.net.`, `ssl0.ovh.net.`) | utiles aux clients mail ; facultatifs côté Wix |
| `ftp` | absent | CNAME vers l'apex | non nécessaire ; à ne pas recopier par défaut |
| `recette`, `ovhcontrol` | absents | absents | à créer dans la zone **active** (Wix) pour la préproduction |
| NS | ns6/ns7.wixdns.net | dns113/ns113.ovh.net | changement de NS = étape D, **reportée** |
Une zone OVH **doit être complétée et recomparée** (`dig @ns113.ovh.net`) avant tout changement de NS : la bascule ne réplique pas l'ancienne zone [D, assistant OVH]. Elle est modifiable dès maintenant sans effet, mais **toute modification reste soumise à autorisation**.

## 2. Constat structurant
Domaine enregistré chez OVH, **délégué à Wix** (NS ns6/ns7.wixdns.net). Trois opérations **distinctes**, avec des risques et des retours arrière différents — le plan ne les mélange plus :
- **M — Messagerie** : activer/configurer le nouveau service MX Plan (comptes, redirections, SPF/DKIM/DMARC). Peut se faire **sans** toucher au site ni aux NS si la zone reste chez Wix (enregistrements ajoutés dans la zone Wix).
- **D — Délégation DNS** : changer les NS (Wix → OVH). Seule opération **lente** à annuler (NS à 86 400 s côté parent ; un TTL bas ne garantirait pas un retour rapide ; chez Wix le TTL **n'est de toute façon pas abaissable**).
- **S — Site** : faire pointer apex/`www` (et sous-domaines) vers l'hébergement OVH. Réversible en ≈ 15 min–1 h si A/CNAME seuls changent.
Sortir de Wix = S ; D n'est **pas nécessaire** pour S.

## 3. Réévaluation des scénarios
| Critère | **A** : NS Wix conservés ; seuls A apex + CNAME `www` (+ CNAME de langue) changent | **B** : D + S ensemble | **C** : D d'abord (site Wix conservé via pointage), S ensuite | **C-court** : D puis S à quelques heures d'écart |
|---|---|---|---|---|
| Opérations | S seul (M à part) | D+S (+ M recopiée) | D, puis S | D+S enchaînés |
| Dépendance Wix à terme | oui (zone chez Wix, tant que D non fait) | non | non | non |
| Sous-domaines de langue | restent des CNAME Wix, **modifiables** (zone chez Wix) → repointés vers OVH pour redirection 301 | à recréer ; risque Wix [?] | **risque [?]** : Wix ne documente pas leur sort hors NS Wix | fenêtre courte |
| Site Wix en repli | oui, jusqu'au dernier moment | non (zone recréée) | oui, via pointage Wix (A 185.230.63.107 + CNAME `pointing.wixdns.net`, valeurs à faire confirmer) | partiel |
| Retour arrière | 2–3 enregistrements ; TTL 3600 non abaissable ; **jusqu'à 48 h** annoncés par Wix (en pratique souvent ≈ 1 h) | **NS : 24–48 h** possibles | étape D : 24–48 h ; étape S : jusqu'à 48 h | 24–48 h |
| Prérequis bloquant | A apex/CNAME `www` **modifiables** dans Wix [A] | zone OVH identique + confirmation Wix | **confirmation écrite Wix** | idem |
| SSL OVH | seulement après pointage ; fenêtre HTTPS à gérer (§5.4 `V9_PREPARATION_OVH.md`) | idem | idem à l'étape S | idem |
| Mail | M indépendant | recopie obligatoire | recopie obligatoire avant S | idem |
**Réévaluation (révision 3).** La découverte que Wix utilise des **sous-répertoires** et non des sous-domaines pour ses 9 langues **réduit** l'enjeu des CNAME de langue (aucun trafic Google sur ces adresses dans les données disponibles) mais ne le supprime pas (liens externes anciens, lien HotelRunner « Accueil → en. » signalé). **Scénario A RETENU (17/12) — faisabilité confirmée par écrit par Wix (§1quater) ; migration DNS vers OVH ultérieure ; messagerie séparée. La préproduction n'attend ni M ni D.** Recommandation de travail : **A pour S** (aucun changement de NS ; retour le plus court ; Wix reste le repli), **M séparément**, et **D (C) reporté** à une phase ultérieure, uniquement après confirmation écrite Wix — ce qui reste conforme à ta décision du 17/12 (« C sous confirmation écrite, sinon A »). **C-court** n'est retenu que si A est impossible (A/CNAME `www` non modifiables sans déconnecter le domaine du site Wix). **B** déconseillé (retour arrière le plus long).
**Conditions de maintien de A [A, à vérifier dans le tableau de bord Wix, sans rien modifier]** : (1) l'enregistrement A apex et le CNAME `www` sont modifiables/supprimables tant que le domaine est connecté à un site Wix — sinon il faudrait déconnecter le domaine du site Wix (= couper Wix, hors décision) ; (2) les CNAME de langue sont modifiables ; (3) abonnement Wix actif jusqu'à la fin ; (4) la zone Wix accepte l'ajout de `recette` et, plus tard, de TXT/CNAME de messagerie (DKIM) — **à vérifier** (la zone Wix gérée est parfois restreinte [H]).
Non vérifié : si, avec A, **Wix continue de répondre en HTTPS** pour les noms qu'il ne dessert plus (non pertinent après repointage : ils vont chez OVH).

## 4. Tableau des enregistrements — actuel / futur / retour arrière (rien n'est appliqué)
**Scénario A — étape S (site)** ; **aucun abaissement de TTL** (impossible chez Wix, confirmé par un conseiller Wix le 17/12) : TTL 3600, propagation jusqu'à 48 h dans les deux sens.
| Nom | Type | Actuel | Futur (S) | Retour arrière |
|---|---|---|---|---|
| `@` | A | 185.230.63.171 / .186 / .107 | **145.239.37.162** (supprimer les 3 A Wix) | remettre les 3 A (liste ci-contre) |
| `@` | AAAA | absent | **non ajouté** (IPv6 OVH 2001:41d0:301::30 seulement si HTTPS IPv6 testé) | — |
| `www` | CNAME | cdn3.wixdns.net. | `mstmlap.cluster130.hosting.ovh.net.` **ou** A 145.239.37.162 (hôte exact à relever dans le manager) | cdn3.wixdns.net. |
| `fr`…`ru`, `he` | CNAME | cdn3.wixdns.net. | CNAME/A vers l'hébergement OVH (pour répondre en HTTPS et rediriger, §5) ; **`he`** : voir §5 | cdn3.wixdns.net. |
| `recette` | A (+ AAAA, + TXT `ovhcontrol` si la Console le demande) | absent | 145.239.37.162 (+ 2001:41d0:301::30), TTL par défaut Wix (**autorisation A2 distincte, avant S, ne dépend pas de M ni de D**) | supprimer |
| MX | — | 1 mx4 · 10 mx3 · 100 redirect.ovh.net. | **inchangés par S** (changés par M, séparément) | — |
| `imap`, `mail`, `smtp` | CNAME | ssl0.ovh.net. | **inchangés** | — |
**Messagerie (M)** — étape indépendante, valeurs exactes et séquence dans `V9_PLAN_MESSAGERIE_OVH.md` §2 (MX 1 mx1 / 5 mx2 / 100 mx3, SPF `v=spf1 include:mx.ovh.com ~all`, CNAME DKIM `ovhmo-selector-1/2._domainkey` vers les cibles fournies par le service, DMARC `p=none` avec une adresse de rapports à désigner) ; suppression de `mx4`, `mx3`/10 et `redirect.ovh.net.` ; **aucune modification avant inventaire du routage actuel** des adresses du site.
**Scénario C (plus tard)** : zone OVH préparée et comparée `dig @ns-OVH` enregistrement par enregistrement ; NS → OVH ; retour = NS ns6/ns7.wixdns.net (24–48 h).

## 5. Anciens sous-domaines de langue et hébreu
**Règles implémentées et testées localement (non déployées)** : `redirects.py` génère des règles conditionnées à l'hôte ; `en.`/`es.`/`it.`/`de.`/`ar.`/`zh.`/`ko.`/`ru.` → **301** direct (un seul saut, y compris pages renommées) vers `https://www.legrandalcazar.com/<langue>/…` ; `fr.` → 301 vers la racine. Tests : 10 sous-domaines × accueil et pages — conformes (CSV).
**Hébreu — analyse (décision d'Othmane : ne pas publier l'hébreu maintenant, pouvoir le réintroduire).** Google [D] : un **301** est un signal de canonicalisation (« à utiliser quand on est sûr que la redirection ne sera pas annulée ») ; un **302** « n'est pas un signal canonique » et la source reste affichée. Options :
| Option | Effet | Réversibilité | Verdict |
|---|---|---|---|
| 301 `he.` → `/en/` | transfère les signaux vers `/en/` | **faible** : à annuler plus tard, caches de navigateurs/Google | à éviter si l'hébreu peut revenir |
| **302 `he.` → `/en/` (retenu par Othmane, 17/12)** | n'attribue **pas** la canonique à `/en/` ; aucun contenu hébreu faux ; préserve la possibilité de remettre `he.` | **forte** (remplacer la règle) | **proposition** |
| 410 | supprime l'adresse et ses signaux | irréversible en pratique | **exclu** (aucune décision de suppression) |
| ne rien servir (NXDOMAIN/erreur) | perd les liens | — | exclu |
| page `he.` indexable sans contenu | contenu vide/faux | — | **interdit** |
Limite honnête : un 302 durable finit par être traité par Google comme permanent [H, non établi par la page lue] ; il ne transfère pas explicitement les signaux. Compromis assumé : conserver la liberté de relancer l'hébreu (`/he/` + `he.`, hreflang `he` ajoutés **seulement** quand des pages réelles existent). Si l'hébreu est relancé : `he.` → 301 vers `/he/` (règle prête à inverser). **Conservés** : CNAME `he`, traductions Wix (1 075 mots), possibilité d'ajouter `/he/`. **Aucune** page hébraïque, aucun hreflang vers une page inexistante.
Pour savoir si `he.` a des URLs indexées/liens : créer une propriété **Domaine** (TXT DNS = modification à autoriser séparément) ou une propriété `https://he.legrandalcazar.com/` ; **[?] à faire**.
**HTTPS des sous-domaines** : un certificat couvrant ces noms est nécessaire avant tout repointage (sinon alerte navigateur sur les vieux liens) ; chacun a sa propre ligne de certificat Let's Encrypt, à activer **après** pointage (`V9_PREPARATION_OVH.md` §4 : même l'import d'un certificat externe exige un pointage préalable) ; la fenêtre HTTPS correspondante est donc à accepter explicitement.

## 6. SEO — migration
### 6.1 Rapprochement exhaustif (fait)
149 URL Search Console (Pages 105 indexées + 42 non indexées + 2 vues seulement en Performances) ∪ 168 anciennes URL de `REDIRECTIONS.md` ∪ 11 pages du sitemap Wix ∪ sitemaps secondaires ∪ 10 sous-domaines : **`V9_MAPPING_REDIRECTIONS_SEO.csv` (302 lignes)** — colonnes : ancienne URL, langue, statut Google, clics/impressions 16 mois, liens externes (renseigné pour `/` : 136 et `/en` : 19 ; **le reste n'est pas ventilé par page dans les exports**), destination, code HTTP, sauts, justification, résultat du test local, source. **Résultat local : 302/302 conformes** ; les 149 URL GSC conformes ; 267×301, 28×410, 6×200, 1×302 (`he.`).
### 6.2 Corrections faites après ce rapprochement
- 12 URL `/…/booking-calendar/*` (noindex) répondaient 404 → 301 vers l'équivalent (bien-être / expériences / restaurant).
- `/en-gb` et `/es-es` (404 dans GSC) → 301 vers `/en/` et `/es/`.
- Variantes avec slash final, `/?sa=X&ved=…` : servies en 200 sur l'accueil/page de langue (canonical propre).
- **`covid-19` : 410 maintenu** (y compris `/en|ru|ar/covid-19`, quelques impressions et 1 clic) — **décision d'Othmane (17/12)**.
### 6.3 Validation de propriété Search Console indépendante de Wix
Méthode actuelle [V, lecture de la page publique] : **balise `google-site-verification`** sur l'accueil (contenu `nbRdItTZgnjWTwBGKNGD9m5YFGeI7tsych3Xix6BufE`) ; aucun GA/GTM. **Confirmer** dans Search Console → Paramètres → Validation de la propriété. La **même balise** est maintenant générée par le build sur `/` (accueil FR), donc la propriété `https://www.legrandalcazar.com/` reste validée après bascule sans changement DNS. Complément recommandé (à autoriser séparément) : TXT DNS de vérification (propriété Domaine, utile pour `he.` et tous les sous-domaines) — modification de zone, **non faite**. Google [D] : l'ajout d'un second moyen de vérification est possible dans les paramètres ; un TXT DNS ne dépend pas de l'hébergeur. Un « changement d'adresse » Search Console n'est **pas** nécessaire (même domaine, mêmes chemins) [D].
### 6.4 Contrôles techniques
Canonical `https://www…`, hreflang 9 langues + x-default, sitemap 225 URL, robots autorisant tout sauf `/api/` ; slash final et URL encodées/accentuées couvertes par `test_redirects.py` (714/714) ; redirections **en un saut** (Google [D] : éviter les chaînes). Garder les 301 **au moins 1 an** [D]. Soumettre le nouveau sitemap après bascule ; les avertissements « URL du sitemap Wix qui redirige » sont attendus [D].
### 6.5 Suivi après lancement (sans promettre l'absence de fluctuation)
J+7, J+14, J+30, J+60, J+90 : Pages (indexées / 404 / redirigées / explorées non indexées), Performances (clics, impressions, position) par pays Maroc/France/États-Unis/Canada et par page clé (`/`, `/en`, `/restaurant`, `/en/suites-chambres-1`), erreurs d'exploration, sitemaps, liens externes (155 liens connus, dont wanderlog.com 54 et guidedtourmorocco.com 29 — vérifier que leurs cibles aboutissent), journaux OVH (Googlebot, 404/5xx). Baseline à comparer : 1 324 clics, 25 766 impressions, CTR 5,1 %, position 7,2 (16/08/2025–15/12/2026). Des fluctuations temporaires de classement sont **normales** lors d'un changement d'hébergement ; elles ne sont pas un critère d'annulation, contrairement aux 5xx ou erreurs de certificat.
Liens HotelRunner (9 langues) : inchangés, **aucune modification HotelRunner** ; limites connues : pas de lien profond par chambre, chinois traditionnel, `child_count:?` brut en arabe, plafonds par chambre, mélange de langues multi-onglets.

## 7. Vérifications DNS restantes (lecture seule, `V9_VERIFICATIONS_LECTURE_SEULE.md`)
`dig` : TXT apex, `_dmarc`, `*._domainkey` (sélecteurs fournis par OVH), CAA, AAAA, `@ns6.wixdns.net` ANY ; en-têtes HTTP/HTTPS des 10 sous-domaines (notamment `he.`) ; manager OVH : diagnostic du service MX Plan, redirection existante (1/2000). Ne rien déduire d'une absence unique.

## 8. Procédure et conditions d'annulation
- **S (scénario A)** : **pas d'attente préparatoire** ; vérifier préproduction validée, délai d'émission mesuré sur `recette.` (`V9_PREPARATION_OVH.md` §5.4), multisite déclaré ; fenêtre à faible trafic ; changer A/CNAME (un enregistrement à la fois, contrôle `dig`/`curl` entre chaque) ; contrôles de `V9_CHECKLIST_MISE_EN_LIGNE.md` ; surveillance 48 h. Annulation : critères §5.4 ; procédure `V9_PLAN_RETOUR_ARRIERE.md`.
- **D (plus tard)** : seulement après confirmation écrite Wix et zone OVH comparée ; **jamais** le même jour que S ni que M.

## 9. Décisions
**Prises (17/12/2026)** : scénario A sous réserve de faisabilité Wix, migration DNS plus tard, messagerie séparée ; `he.` en 302 temporaire, hébreu non publié ; 410 maintenu pour `covid-19` ; Wix et son abonnement conservés comme secours ; préproduction **sans attendre** M ni D.
**Restent à prendre / à vérifier** : (1) faisabilité Wix **confirmée pour l'A apex et le CNAME `www`** ; restent à vérifier dans l'interface : CNAME de langue modifiables, TXT/CNAME acceptés (M) ; (2) autorisations A1–A4 de la préproduction (`V9_PREPARATION_OVH.md` §5.0) ; (3) acceptation de la fenêtre HTTPS au moment de S ; (4) message au support Wix (utile pour D/C seulement) ; (5) renouvellement du domaine (22/01/2027).

## Mise à jour révision 7 (17/12/2026, nuit) — Search Console
Faits relevés en lecture seule par ChatGPT (non revérifiés par Claude) : propriété unique `https://www.legrandalcazar.com/` (ajoutée le 07/01/2025), propriétaire confirmé, validation par balise HTML, sitemap `/sitemap.xml` traité (18 pages découvertes), aucune sanction, 105 pages indexées / 42 non indexées (exclusions pour l'essentiel légitimes), référence 16/09–15/12/2026 : 241 clics, ≈ 4 640 impressions, CTR 5,2 %, position 7,0. **Décisions** : conserver la propriété et son historique ; **ne pas utiliser « Changement d'adresse »** (même domaine) ; la balise HTML reste dans l'accueil FR (vérifiée dans le fichier généré) ; validation DNS complémentaire à prévoir plus tard, rien à modifier maintenant. Tableau des URL prioritaires, 404 `/en-gb` et `/es-es` (301 testées) : `V9_GSC_ANALYTICS_CONVERSIONS.md`. Scénario A, Wix conservé, `he.` en 302, `covid-19` en 410 : inchangés.
