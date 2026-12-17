# V9 — Audit de préproduction (lecture seule) — mode d'emploi (révisions 6 et 7, 17/12/2026)

**Statut : script prêt, essayé en local ; AUCUNE exécution distante faite par Claude** (le bac à sable ne résout pas `recette.legrandalcazar.com` et n'a pas d'identifiants — ils ne doivent jamais lui être transmis).

## Lancement (révision 7) — sur le Mac d'Othmane, après la correction HTTPS
Le script s'exécute **depuis le dossier du dépôt LGA** (le même clone que celui où vous lancez `tools/deploy/deploy-preprod.sh` ; son chemin n'est pas connu de Claude). La liste des 270 pages est fournie par `tools/audit/pages_expected.txt` : **aucune reconstruction du site n'est nécessaire**.
```
git checkout redesign-grand-alcazar-v2 && git pull --ff-only
python3 -I tools/audit/audit_preprod.py --pages-file tools/audit/pages_expected.txt --csv tools/V9_MAPPING_REDIRECTIONS_SEO.csv --report "$HOME/Desktop/AUDIT_PREPROD_recette.md"
```
Le script demande le mot de passe au clavier (non affiché). **Ne jamais** ajouter `--emulate-lb`, `--no-auth` ni `--base http://…` (réservés à l'essai local sur 127.0.0.1 ; le script refuse HTTP et `--emulate-lb` ailleurs).
Garanties (relues et testées) : identifiants envoyés **uniquement** à `recette.legrandalcazar.com` en HTTPS, via l'en-tête `Authorization` (jamais dans une URL ni un argument) ; **aucune redirection n'est suivie**, donc aucun identifiant ne peut partir ailleurs ; l'essai HTTP port 80 ne contient **aucune** authentification ; GET/HEAD uniquement (aucun POST, formulaire, e-mail, appel HotelRunner) ; le rapport ne contient ni mot de passe ni contenu de fichier sensible ; chaque contrôle porte un statut **OK / ÉCHEC / IGNORÉ / NON APPLICABLE** et un contrôle non applicable (par ex. noindex en essai local) **n'est jamais compté comme réussi**. Les points d'accès PHP légitimes (`/api/contact.php`, attendu 405/400/403 en GET) sont distingués des fichiers de configuration (`lga-config*.php`, `.htpasswd*`, attendus 403/404).

## Couverture
| Domaine | Contrôles |
|---|---|
| HTTPS / sécurité | certificat (chaîne, SAN, échéance, TLS), HTTP→HTTPS avant authentification, 401 sans/avec mauvais identifiants, noindex, HSTS 300 s, en-têtes de sécurité, gzip, 17 chemins sensibles |
| Pages | 261 pages de contenu + 9 pages-relais → 200 ; canonical de production ; hreflang 9 langues + x-default **et réciprocité** ; title/description ; un seul h1 ; `lang`/`dir="rtl"` ; pas de noindex parasite ; temps de réponse |
| Liens et ressources | liens internes, images, vidéos, CSS, JS (HEAD) ; aucun lien interne via redirection ; images sans alt |
| SEO | sitemap, robots.txt, **Open Graph complet et images d'aperçu accessibles**, **JSON-LD valide (Hotel, HotelRoom, BreadcrumbList) et signalement de tout avis/note à valider**, **404 localisées dans les 9 langues** |
| Redirections | 295 cas 301/410 du mapping ; cas liés à l'hôte non testables sur recette |
| HotelRunner | analyse statique des liens (domaine attendu) ; aucune requête vers HotelRunner |

Dernier essai local (build de développement, Apache local simulant le répartiteur) : **OK 58 · ÉCHEC 0 · IGNORÉ 0 · NON APPLICABLE 3** (certificat/HTTP→HTTPS, noindex, gzip : propres à l'hôte réel).

## Ce que le script ne fait PAS (restent « à faire », avec autorisation ou outil dédié)
- **Test des formulaires** : routage strict vérifié par tests locaux (104/104) ; sur OVH, le routage réel exige **un envoi vers une adresse de test personnelle** → **autorisation d'Othmane requise avant tout e-mail**. Vérifier aussi que PHP lit `lga-config-preprod.php` (chmod 600) : sinon la règle « hôte recette » renvoie 503 (aucun e-mail).
- Accessibilité, responsive, performance (Lighthouse) distants ; test visuel sur appareils : faits en local / sur Mac et iPhone par Othmane (menu et navigation) ; mesures distantes complètes **à faire**.
- Tests de bascule DNS, sous-domaines, `he.` : après les étapes A3/A4.

## Protocoles manuels (à faire par Othmane — aucun envoi sans autorisation explicite)
**Formulaires** (adresse de test personnelle déjà configurée ; Brevo vide) : après autorisation, un envoi par catégorie depuis `https://recette.legrandalcazar.com/contact/` : général, réservation, restaurant, bien-être, expériences, transfert, offre de séjour, garantie tarifaire, partenariat, autre. Attendu : message reçu **uniquement** à l'adresse de test, objet/catégorie corrects, accusé affiché ; **rien** dans la boîte professionnelle ni sur le Gmail du riad. Avant : s'assurer que PHP lit `lga-config-preprod.php` (si illisible : 503 sans e-mail). Newsletter : doit échouer proprement (Brevo non configuré). Permissions minimales : `lga-config-preprod.php` 600 si PHP le lit, sinon 604 (hors dossier public) ; `.htpasswd-lga` 604 ; `api/.rl/` inscriptible par PHP uniquement.
**HotelRunner** (aucune réservation, aucun paiement ; s'arrêter sur la page de résultats) : depuis l'accueil et chaque langue (FR EN ES IT DE AR ZH KO RU) : recherche avec dates d'arrivée/départ, 2 adultes, 1 enfant d'âge renseigné, 2 chambres ; vérifier que le moteur s'ouvre dans la bonne langue (`locale`), que dates/voyageurs sont repris, puis depuis 3 fiches chambres, la page offres/Privilèges et sur iPhone ; retour au site. Les limites HotelRunner déjà documentées (`V9_LOT_HOTELRUNNER.md`) **restent applicables** et ne sont pas présentées comme corrigées.
**Appareils** : Safari et Chrome sur Mac ; Safari et Chrome sur iPhone ; un téléphone Android ; mobile, tablette, ordinateur : menu mobile, absence de défilement horizontal, carrousels/galeries, vidéo d'accueil, sélecteur de langue, arabe RTL, chinois/coréen/russe, formulaires, bannière cookies (textes des 9 langues), navigation au clavier. Lighthouse (laboratoire, Chrome du Mac, mode navigation privée) sur accueil, une chambre, restaurant, contact, en mobile et ordinateur : noter les scores **mesurés** ; LCP/CLS/INP de laboratoire ne remplacent pas les données de terrain, **inexistantes** tant que Search Console n'en fournit pas.
