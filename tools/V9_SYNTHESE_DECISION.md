# Synthèse pour décision (17/12/2026)
**Fait et publié (dev + prévisualisation, `main` inchangé)** : corrections de la recette iPhone — plus de calendrier automatique, libellé d'âge par enfant, erreur d'âge effacée à la saisie, en-tête de fenêtre fixe, menu mobile en 3 zones, bannière cookies compacte. Tests : suites 20/20, 74/74, 93/93, 575/575, visuel 0 problème ; émulation mobile 531 contrôles, 0 échec.
**À tester par toi (appareil réel)** : checklist iPhone ; recherche 17→18/02/2027 (3 chambres, 7 adultes, 2 enfants) sur la prévisualisation une fois le cache raw.githack renouvelé.
**Non vérifié** : serveur OVH (pas d'accès SSH ici), zone DNS Wix complète, SPF/DKIM/DMARC, effet de `lang` sur le mois arabe iOS.
**Risques bloquants** : zone DNS incomplète (courrier), certificat SSL non prêt, config mail `lga-config.php` absente.
**Risques non bloquants** : mois arabe en français (limite iOS), limites HotelRunner, mélange de langues multi-onglets.
**Décisions à prendre** : scénario DNS A (recommandé) ; mode de déploiement (SFTP manuel recommandé) ; mail expéditeur du formulaire.
**Actions demandées** : export zone Wix ; contrôles SSH §1 ; recette iPhone.
**Prochaine étape recommandée** : ta recette iPhone, puis export DNS ; aucun déploiement OVH ni changement DNS sans ton accord explicite.
