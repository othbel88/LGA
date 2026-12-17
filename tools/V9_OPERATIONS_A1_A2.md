# Opérations A1 et A2 — guide pas à pas (17/12/2026) — **VERSION DÉFINITIVE : révision 5**

Objet : déclarer `recette.legrandalcazar.com` sur l'hébergement OVH (A1) puis créer les enregistrements correspondants dans la zone **Wix** (A2). **Claude ne modifie rien** : Othmane exécute, Claude vérifie ses captures et les résultats `dig`. A3 (certificat) et A4 (serveur, déploiement) sont **hors de ce guide** et seront validés ensuite.
Effet sur la production : **aucun**. On ajoute un sous-domaine neuf ; l'apex, `www`, les MX, les CNAME de langue, le site Wix et HotelRunner ne sont pas touchés.

## 0. Vérifications préalables
**Faites par Claude (lecture seule, résolveur public dns.google, 17/12/2026)** [V] : `recette.legrandalcazar.com` → **NXDOMAIN** (n'existe pas) ; `ovhcontrol.legrandalcazar.com` TXT → **absent** ; zone active = Wix (SOA `ns6.wixdns.net`, minimum négatif 3600 s). État de départ propre. *Note* : un NXDOMAIN peut rester en cache jusqu'à ≈ 1 h après création des lignes.
**À faire par Othmane avant de commencer (cocher chaque point ; aucun ne modifie quoi que ce soit)**
- [ ] Confirmation écrite du conseiller Wix **archivée** (capture ou copie du texte).
- [ ] Export de la zone Wix (CSV) du jour conservé ; export de la zone OVH inactive conservé (déjà fournis aujourd'hui).
- [ ] Console OVH → Hébergements web → `mstmlap.cluster130.hosting.ovh.net` → **Mes sites** : capture montrant **1 site** (`mstmlap.cluster130.hosting.ovh.net`, dossier `www`).
- [ ] Wix → Domaines → `legrandalcazar.com` → gérer les enregistrements DNS : la page s'ouvre, le bouton « ajouter un enregistrement » est visible (**ne rien enregistrer**).
- [ ] Deux fenêtres de navigateur ouvertes côte à côte : Console OVH et zone DNS Wix (le TXT doit être créé **rapidement** après A1, sinon l'ajout peut être annulé).
- [ ] Une heure calme devant soi (≈ 30 min actives) ; aucune autre opération DNS en cours.
**Feu vert** : tous les points cochés. Sinon, on s'arrête.

## A1 — Déclarer le site de recette (Console OVH)
1. Web Cloud → Hébergements web → `mstmlap.cluster130.hosting.ovh.net` → onglet **Mes sites** → **Ajouter un site**.
2. **Dossier racine** : saisir `www-preprod` (nouveau dossier ; **jamais** `www`).
3. **Association du nom de domaine** : « Nom de domaine OVHcloud existant ».
4. **Nom du site** : libre (ex. « Recette LGA »). **Nom de domaine** : `legrandalcazar.com` **et cocher « Créer un sous-domaine »**, saisir `recette`. Le nom final doit s'afficher `recette.legrandalcazar.com`.
5. **Options** : laisser **décochées**.
6. **Configuration DNS** : **« Configuration manuelle »** (obligatoire : la zone active est chez Wix). **Ne jamais** choisir la configuration automatique (elle écrit dans la zone OVH et peut supprimer des entrées).
7. **STOP avant de valider** : envoyer à Claude une capture de l'écran récapitulatif. Claude contrôle : dossier `www-preprod`, nom `recette.legrandalcazar.com`, aucune case cochée, configuration manuelle, **ni l'apex ni `www` ajoutés**.
8. Après accord : **Valider**. La Console affiche alors la liste des enregistrements à créer ; **la laisser ouverte** et envoyer à Claude une capture (ou la recopie des valeurs : le contenu du TXT n'est pas un secret mais n'est pas à publier).
Valeurs attendues par Claude pour cohérence : A → `145.239.37.162` ; AAAA → `2001:41d0:301::30` (optionnel) ; TXT sur `ovhcontrol.legrandalcazar.com` si la Console le demande. **En cas d'écart (autre IP, autre nom) : ne rien créer, envoyer la capture.**

## A2 — Créer les enregistrements dans la zone Wix (immédiatement après A1)
Dans l'interface Wix des enregistrements DNS, ajouter **uniquement** ce que la Console OVH a affiché :
| Type | Nom d'hôte à saisir (relatif au domaine) | Valeur | TTL |
|---|---|---|---|
| TXT (si demandé) | `ovhcontrol` | valeur exacte copiée depuis la Console | défaut Wix |
| A | `recette` | `145.239.37.162` | défaut Wix (Wix n'autorise pas 300 s ; ne pas insister) |
| AAAA (facultatif, si affiché) | `recette` | `2001:41d0:301::30` | défaut Wix |
Règles : un enregistrement à la fois, **enregistrer chaque ligne**, relire le nom complet affiché par Wix (`recette.legrandalcazar.com`, `ovhcontrol.legrandalcazar.com`) — s'il affiche un doublon du domaine (`recette.legrandalcazar.com.legrandalcazar.com`), corriger avant d'enregistrer. **Ne modifier ni supprimer aucune autre ligne.** Capture de la liste après ajout.

## Vérifications après A2 (Mac, lecture seule)
```
dig +short A recette.legrandalcazar.com @ns6.wixdns.net        # 145.239.37.162 (serveur autoritaire : immédiat)
dig +short AAAA recette.legrandalcazar.com @ns6.wixdns.net     # 2001:41d0:301::30 (si créé)
dig +short TXT ovhcontrol.legrandalcazar.com @ns6.wixdns.net   # valeur créée (si demandée)
dig +short A recette.legrandalcazar.com @8.8.8.8               # peut rester vide ≈ 1 h (cache négatif), jusqu'à 48 h au pire
dig +short A legrandalcazar.com @ns6.wixdns.net                # TOUJOURS les 3 IP Wix (production inchangée)
dig +short CNAME www.legrandalcazar.com @ns6.wixdns.net        # TOUJOURS cdn3.wixdns.net.
dig +short MX legrandalcazar.com @ns6.wixdns.net               # TOUJOURS mx4 / mx3 / redirect.ovh.net
```
Console OVH : « Mes sites » → le site `recette` passe à l'état **actif** (jusqu'à 1 h). Le site de production Wix doit s'ouvrir normalement (`https://www.legrandalcazar.com`).
**Critère de succès A1+A2** : résolution autoritaire correcte, site `recette` actif, production inchangée. Ensuite seulement : **A3** (certificat) puis **A4** (serveur) — validations séparées.

## Si quelque chose ne va pas
- La Console annule l'ajout (TXT tardif) : supprimer l'éventuel site partiel, recommencer A1 en ayant la zone Wix ouverte.
- Mauvaise ligne créée dans Wix : supprimer **uniquement** cette ligne (`recette`, `ovhcontrol`).
- Retour complet : supprimer le site `recette` dans « Mes sites » et les lignes Wix `recette`/`ovhcontrol` ; le dossier `www-preprod` peut rester vide.
- Doute sur un écran : s'arrêter et envoyer la capture ; rien n'est urgent.
