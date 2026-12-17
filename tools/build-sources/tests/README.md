# Contrôles de non-régression

À lancer après chaque build, depuis `tools/build-sources/`.

| Commande | Ce qui est vérifié | Prérequis |
| --- | --- | --- |
| `python3 tests/test_site.py <build>` (ajouter `--preview` pour la prévisualisation) | 14 chambres × 9 langues, capacités, superficies, prix, durées, horaires, offres, privilèges, formulaires, liens, canonical, hreflang, titres, données structurées, CGV, circuit désert, sitemap, termes de traduction ciblés, dimensions et priorités des images | `beautifulsoup4`, `Pillow` |
| `python3 tests/test_redirects.py http://127.0.0.1:8088` | Anciennes adresses (un seul saut ou 410), domaine officiel en https://www, environnement temporaire, pages 404, fichiers protégés, en-têtes, cache | Apache local servant le build, `AllowOverride All`, modules rewrite, headers, deflate |
| `python3 tests/test_visual.py <build> http://127.0.0.1:8088` (`--quick` pour un échantillon) | Débordements à 320–1440 px, en-tête lisible, polices chargées, erreurs JavaScript, violations CSP, largeur du champ e-mail | `playwright` et Chrome/Chromium, même serveur local |
| `python3 tests/test_a11y.py http://127.0.0.1:8088` | Clavier et accessibilité : gestionnaire de cookies, formulaire de contact, newsletter, demande de prestation, événements préparés, carte, visionneuse, diaporamas, certificats (aucun envoi réel) | idem |
| `python3 tests/test_forms.py http://127.0.0.1:8088 <racine servie> <journal e-mails>` | Chaque sujet de demande, champs obligatoires, dates, doublons, protections serveur, routage configuré hors du dossier public, newsletter non configurée, aucune donnée écrite dans le dossier public | Apache + PHP locaux avec `sendmail_path` redirigé vers un journal (aucun envoi réel) |

Code de sortie 0 = tout passe. Les valeurs attendues viennent de `build/commercial.py` et `build/rooms_data.py` :
un changement de tarif se fait uniquement là. Ces contrôles ne remplacent pas une relecture linguistique par des locuteurs natifs.

Ajouts (révisions 6 et 7) :

| Commande | Ce qui est vérifié | Prérequis |
| --- | --- | --- |
| `python3 tests/test_preprod_htaccess.py <build> tools/deploy/htaccess.preprod.header` | `.htaccess` de recette sur un hôte virtuel temporaire : 301 HTTP→HTTPS avant toute authentification, 401/200, en-têtes `X-Forwarded-Proto` falsifiés, pas de boucle ni de redirection ouverte, fichiers cachés refusés, HSTS 300 s | Apache local (root), `php` |
| `python3 tests/test_analytics.py <build sans identifiant> <build avec LGA_GA4_ID=G-TEST123456>` | aucune requête Google avant consentement, après refus ou sur l'hôte de recette ; chargement GA4 après acceptation ; événements sans donnée personnelle (requêtes Google interceptées) | `playwright`, Chrome |
