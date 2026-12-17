# V9 — Audit de préproduction (lecture seule) — mode d'emploi (révision 6, 17/12/2026)

**Statut : script prêt, essayé en local ; AUCUNE exécution distante faite par Claude** (le bac à sable ne résout pas `recette.legrandalcazar.com` et n'a pas d'identifiants — ils ne doivent jamais lui être transmis).

## Lancement (sur le Mac d'Othmane, après correction HTTPS)
```
git pull   # branche redesign-grand-alcazar-v2
python3 -I tools/audit/audit_preprod.py --site-dir <dossier du build prod34 ou équivalent> \
  --csv tools/V9_MAPPING_REDIRECTIONS_SEO.csv --report ~/Desktop/AUDIT_PREPROD.md
```
Le mot de passe est demandé au clavier (non affiché), jamais écrit nulle part, envoyé seulement à `recette.legrandalcazar.com` en HTTPS (HTTP refusé hors 127.0.0.1). Méthode **GET/HEAD uniquement** : aucun formulaire, e-mail, réservation ni appel HotelRunner.

## Couverture
| Domaine | Contrôles |
|---|---|
| HTTPS / sécurité | certificat (chaîne, SAN, échéance, TLS), HTTP→HTTPS avant authentification, 401 sans/avec mauvais identifiants, noindex, en-têtes de sécurité, HSTS, gzip, 17 chemins sensibles (`.git`, `tools/`, `.htpasswd-lga`, configs, `api/`, listing) |
| Pages | **261 pages de contenu + 9 pages-relais** (270 fichiers) → 200 ; canonical = URL de production ; hreflang 9 langues + x-default ; title/description ; un h1 ; `lang`/`dir="rtl"` ; pas de noindex parasite ; temps de réponse |
| Liens et ressources | tous les liens internes, images, vidéos, CSS, JS (HEAD) ; aucun lien interne via redirection ; images sans alt |
| SEO | sitemap (URL de production, sans doublon, toutes présentes au build), robots.txt |
| Redirections | **295 cas 301/410** du fichier de mapping (code + chemin de destination) — les 714 cas du test local complet restent exécutés en local ; les cas liés à l'hôte (anciens sous-domaines, `he.`) sont **non testables sur recette** |
| HotelRunner | analyse **statique** des liens de réservation (domaine attendu) ; aucune requête vers HotelRunner |

Résultat de l'essai local (Apache 8088, simulateur de répartiteur) : **44/45** ; le seul écart est l'absence d'`X-Robots-Tag` hors recette (normal).

## Ce que le script ne fait PAS (restent « à faire », avec autorisation ou outil dédié)
- **Test des formulaires** : routage strict vérifié par tests locaux (104/104) ; sur OVH, le routage réel exige **un envoi vers une adresse de test personnelle** → **autorisation d'Othmane requise avant tout e-mail**. Vérifier aussi que PHP lit `lga-config-preprod.php` (chmod 600) : sinon la règle « hôte recette » renvoie 503 (aucun e-mail).
- Accessibilité, responsive, performance (Lighthouse) distants ; test visuel sur appareils : faits en local / sur Mac et iPhone par Othmane (menu et navigation) ; mesures distantes complètes **à faire**.
- Tests de bascule DNS, sous-domaines, `he.` : après les étapes A3/A4.
