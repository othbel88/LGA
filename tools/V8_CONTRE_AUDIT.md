# V8 — Contre-audit et évaluation actualisée (01/12/2026)

Spécification : `V8_CORRECTIONS_SPECIFICATIONS.md`, §16. Registre des 60 constats : `V8_CORRECTIONS_PROGRESS.md`.

## Contrôles rejoués

| Contrôle | Résultat | Limite |
| --- | --- | --- |
| Builds production et prévisualisation, puis reconstruction depuis une copie neuve | Sans erreur ; production et prévisualisation identiques au fichier près (revérifié sur la version finale) | Même machine ; ne pas lancer deux builds en même temps |
| Contrôles du site (`tests/test_site.py`) : liens, fichiers, prix, désert, langues, métadonnées | 18/18 dans les deux modes | — |
| Formulaires (`tests/test_forms.py`) | 93/93 | E-mails interceptés en local, aucun envoi réel |
| Clavier, accessibilité, consentement, événements (`tests/test_a11y.py`) | 74/74 | API simulée pour une partie ; aucun traceur actif |
| Redirections (`tests/test_redirects.py`) | 575/575, 168 anciennes adresses | Apache local, à rejouer chez OVH |
| Affichage (`tests/test_visual.py`), 320 à 1440 px | 1 200 affichages sans problème | Chrome sans interface, pas d’appareils réels |
| axe-core | 40 analyses sans anomalie détectée | Contrôle automatique, pas une attestation de conformité |
| Titres, descriptions, H1 des pages du sitemap | 225 pages, aucun doublon | — |
| Prévisualisation avec son préfixe d’adresse | 40 674 références sans lien manquant ; 108 pages ouvertes sans erreur, toutes non indexables | Servie en local, pas sur l’hébergeur de prévisualisation |
| Lighthouse, 7 pages, mobile et ordinateur | Voir `V8_PERFORMANCE.md` | Mesures de laboratoire |

Compléments trouvés et corrigés pendant le contre-audit : 12 légendes de galerie restées en anglais dans
7 langues ; 12 originaux inutilisés encore publiés ; en prévisualisation, 3 liens vers une section de l’accueil
sans le préfixe d’adresse.

## Évaluation des 14 domaines

Appréciations, et non mesures scientifiques. Même échelle que l’audit initial.

| Domaine | Avant | Après | Résultats vérifiés qui justifient la note | Ce qui reste ouvert ou dépendant |
| --- | --- | --- | --- | --- |
| Design | 7 | 8 | En-tête lisible, polices servies par le site, galerie, restaurant et avis rééquilibrés | Rendu sur appareils réels ; carte Chefchaouen sans photo |
| UX/UI | 6 | 7,5 | Navigation visible, anciennes pages retirées et redirigées, répétitions réduites, fenêtres utilisables au clavier | Essais avec de vrais visiteurs ; passage vers HotelRunner inchangé |
| Mobile | 6 | 7,5 | Aucun débordement relevé, chinois compris ; zones tactiles agrandies | Appareils réels ; affichage principal au-delà de 2,5 s sur 5 pages mesurées |
| Photographie | 7,5 | 8 | Variantes adaptées, doublons visibles retirés, certificats entiers | Sélection inchangée par décision ; pas de photo Chefchaouen authentique |
| Qualité éditoriale | 6,5 | 7,5 | Prix et durées cohérents, source unique, capacité et suites exactes | Témoignages à fournir ; textes HotelRunner inchangés |
| Multilingue | 5,5 | 7 | Boutons, formulaires, cartes, légendes et métadonnées traduits dans les 9 langues ; formats par langue | Aucune relecture par des locuteurs natifs ; moteur de réservation non couvert |
| SEO | 6 | 8 | Redirections préparées, adresses canoniques unifiées, métadonnées uniques, données structurées complétées | Redirections et données à valider en ligne ; Search Console ; lien Booking à ouvrir |
| Performance | 6 | 7,5 | Pages fortement allégées ; scores mobiles de 80 à 100, ordinateur de 92 à 100 | LCP mobile au-delà de 2,5 s sur 5 pages (La Maison 5,4 s) ; réseau et serveur OVH |
| Accessibilité | 5 | 8 | Formulaires, consentement, visionneuse et fenêtres au clavier ; contrastes ; axe sans anomalie | Lecteur d’écran non testé ; aucune conformité affirmée |
| Conversion | 6,5 | 7 | Informations cohérentes, en-tête et boutons visibles, événements prêts | Réglages HotelRunner inchangés ; aucune mesure de conversion active |
| Fonctionnalités | 6 | 8 | Contact complet, validations, anti-doublon, page 404, événements après réponse du serveur | Réception réelle des e-mails, Turnstile et Brevo non configurés |
| Sécurité | 7 | 7,5 | Contrôles serveur testés, aucune liste d’abonnés dans le dossier public, règles de sécurité documentées | En-têtes chez OVH ; Turnstile inactif ; dépôt GitHub encore public |
| Architecture | 4,5 | 6,5 | Données commerciales et libellés centralisés, gabarits natifs, fichiers hérités retirés | Accueil, La Maison, restaurant, liste des chambres, avis et contact lisent encore des pages sources héritées de Wix |
| Maintenabilité | 4 | 7 | Sources uniques documentées, contrôles automatiques, reconstruction identique, notice | Certains textes restent dans les pages sources ; tests à lancer manuellement |
