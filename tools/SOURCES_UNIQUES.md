# Où modifier chaque information

Dossier : `tools/build-sources/build/`. Après toute modification : reconstruire puis lancer les contrôles (`tests/README.md`).

| Information | Fichier | Remarque |
| --- | --- | --- |
| Tarifs, durées, capacités des prestations, horaires d'arrivée et de départ | `commercial.py` (`VALUES`, `HOURS`, `MINUTES`, `CHECKIN`, `CHECKOUT`) | Les textes des 9 langues reprennent ces valeurs par jetons `⟦clé⟧` ; ne jamais écrire un prix dans une traduction |
| Nom, adresse, téléphone, e-mail, liens (réservation, WhatsApp, réseaux, Booking.com, carte) | `commercial.py` | L'adresse e-mail de réception des formulaires se règle côté serveur (`lga-config.php`, voir `V8_SECURITE_FORMULAIRES.md`) |
| Chambres : noms, catégories, superficies, capacités, literie, équipements, étage, descriptions, photos, couvertures | `rooms_data.py` | Les fiches, la liste, le carrousel d'accueil et les données structurées en dérivent |
| Restaurant (menus, composition, conditions) | `restaurant_data.py` | |
| Bien-être | `wellbeing_data.py` | |
| Expériences et transferts | `experiences_data.py` | |
| Neuf Privilèges Alcazar | `privileges_data.py` | |
| Offres de séjour | `offers_data.py` | |
| Circuit désert (désactivé en production) | `desert_data.py` ; commutateur `DESERT_CIRCUIT_PUBLISHED` dans `build.py` | |
| Conditions générales de vente | `cgv_data.py` | Voir ci-dessous |
| Libellés d'interface et formulaires | `ui_data.py` | |
| Titres et descriptions pour les moteurs de recherche | `seo_data.py` | |
| Avis et distinctions | `reviews_data.py` | Notes à dater lors de chaque mise à jour |
| Photographies | originaux dans `src/assets/media/` et `build/rooms/` ; dérivés WebP générés par `respimg.py` | Ne jamais retoucher un dérivé ; fichiers non publiés listés dans `build/media_hors_public.txt` ; doublons de chambres dans `ROOM_DUPLICATE_PHOTOS` (`build.py`) |
| Redirections des anciennes adresses | `redirects.py` | Le `.htaccess` et `tools/REDIRECTIONS.md` en sont générés |

## Changer un tarif sans modifier rétroactivement les CGV

Les CGV reprennent un instantané daté des tarifs (`CGV_VERSIONS`), pas les valeurs courantes.

1. Modifier la valeur dans `VALUES`.
2. Ajouter une entrée datée dans `CGV_VERSIONS` (sans modifier les précédentes) et mettre à jour `CGV_VERSION`.
3. Mettre à jour la date de version affichée dans `cgv_data.py`.
4. Archiver l'ancienne version des CGV pour les réservations déjà confirmées.

`tests/test_site.py` échoue tant que les tarifs courants et la version de CGV publiée divergent.
