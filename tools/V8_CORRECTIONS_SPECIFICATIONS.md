# V8 — Cahier des charges du lot correctif (01/12/2026)

> Copie intégrale de l'instruction de la direction reçue le 01/12/2026 à 14:26. Ce document prévaut sur les
> recommandations de `V8_AUDIT_REPORT.md`. Suivi : `V8_CORRECTIONS_PROGRESS.md`. Vue d'ensemble : `PROJECT_MASTER.md`.

---

# LE GRAND ALCAZAR
# LOT CORRECTIF CONSOLIDÉ — AUDIT GÉNÉRAL V8

## 0. CONTEXTE ET VALIDATION DE LA MISSION

Nous avons examiné ton rapport d'audit général indépendant du 1er décembre 2026.

Nous validons ses principaux constats et souhaitons désormais engager une phase de corrections et d'optimisations.

Le rapport a fait l'objet d'une contre-analyse par la direction avec ChatGPT.

Le présent cahier des charges précise les décisions retenues pour chacun des 60 constats de l'audit.

Il prévaut sur les recommandations initiales lorsque des arbitrages différents sont explicitement indiqués.

Nous ne souhaitons pas recommencer la conception du site, effectuer une nouvelle refonte graphique ou créer une V9.

Nous souhaitons obtenir une V8 corrigée, cohérente, performante, maintenable et prête pour son installation en préproduction OVHcloud.

---

# 1. CONTINUITÉ DU PROJET ET CENTRALISATION DU CONTEXTE

## 1.1. Conversation principale

La présente conversation devient désormais la conversation principale du projet Le Grand Alcazar.

L'ancienne conversation ayant réalisé le développement historique du site reste conservée comme archive.

Nous ne souhaitons plus travailler simultanément dans plusieurs conversations Claude.

Toute la mémoire technique et éditoriale du projet doit désormais reposer sur des documents durables et les sources sauvegardées.

## 1.2. Références techniques

Dépôt GitHub :

`othbel88/LGA`

Branche de développement :

`redesign-grand-alcazar-v2`

Commit de référence avant corrections :

`e1b68ea`

Branche de prévisualisation :

`preview-recette-v8`

Commit de référence avant corrections :

`6291e59`

Prévisualisation :

https://raw.githack.com/othbel88/LGA/preview-recette-v8/index.html

Site Wix actuel :

https://www.legrandalcazar.com/

La branche `main` ne doit pas être modifiée.

## 1.3. Reprise du contexte historique

Avant toute correction :

- Vérifier les accès GitHub.
- Vérifier l'état des branches et du working tree.
- Relire `FINAL_V8_SPECIFICATIONS.md`.
- Relire `FINAL_V8_PROGRESS.md`.
- Consulter les précédents documents de suivi.
- Examiner les sources sauvegardées dans `tools/build-sources/`.
- Prendre connaissance des décisions commerciales, éditoriales et graphiques déjà validées.
- Relire ton propre rapport d'audit.

Ne pas demander à la direction de renvoyer les informations déjà présentes dans ces documents.

## 1.4. Documents permanents de référence

Créer ou compléter les documents suivants :

### `PROJECT_MASTER.md`

Document central de référence du projet, comprenant :

- Présentation du Grand Alcazar.
- Objectifs du site.
- Architecture technique.
- Dépôt et branches.
- Charte graphique.
- Langues.
- Prestations.
- Principales décisions commerciales.
- Organisation des données.
- Sources de référence.
- Fonctionnalités actives et futures.
- Configuration d'hébergement prévue.
- Règles de développement.
- Procédure de build.
- Procédure de synchronisation.
- Procédure de sauvegarde.
- Contraintes à respecter.

Ne pas recopier inutilement des milliers de lignes déjà présentes ailleurs.

Utiliser des références précises vers les documents détaillés.

### `V8_AUDIT_REPORT.md`

Conserver le contenu technique du rapport d'audit, notamment :

- Les 60 identifiants d'anomalies.
- Leurs constats.
- Les mesures de référence.
- Les recommandations.
- Les limites de l'audit.

### `V8_CORRECTIONS_SPECIFICATIONS.md`

Sauvegarder le présent cahier des charges consolidé.

### `V8_CORRECTIONS_PROGRESS.md`

Créer un registre de progression indiquant pour chaque anomalie :

- Identifiant.
- Décision de la direction.
- Statut.
- Fichier concerné.
- Correction effectuée.
- Test réalisé.
- Résultat.
- Commit correspondant.
- Éventuelle dépendance externe.

Statuts possibles :

- À traiter.
- En cours.
- Corrigé et vérifié.
- Préparé pour OVH.
- À traiter dans HotelRunner.
- Reporté.
- Non retenu.
- À confirmer par la direction.

Les fichiers de travail internes doivent rester hors des fichiers publics du site.

Le dépôt GitHub étant actuellement public, ne pas y déposer de données confidentielles, de secrets, de contrats agences ou de nouvelles informations internes sensibles.

Conserver les documents sensibles uniquement dans l'espace de travail approprié.

## 1.5. Sauvegarde de référence

Préserver intégralement les commits de référence V8.

Si un tag de sauvegarde peut être créé et poussé avec les autorisations existantes, utiliser :

`v8-pre-audit-corrections`

Si les autorisations GitHub ne permettent pas de publier un tag, ne pas perdre de temps à contourner cette limitation.

Les deux commits de référence suffisent.

Utiliser exclusivement le pipeline de synchronisation corrigé et documenté.

Préserver le dossier `tools/` et l'intégralité des sources nécessaires à la reconstruction.

---

# 2. CONTRAINTES ABSOLUES

- Ne pas modifier `main`.
- Ne pas modifier Wix.
- Ne pas modifier les DNS.
- Ne pas intervenir sur les comptes OVHcloud.
- Ne pas modifier HotelRunner.
- Ne pas lancer de réservation réelle.
- Ne pas effectuer de paiement.
- Ne pas envoyer de demande commerciale réelle.
- Ne pas modifier la visibilité du dépôt GitHub à ce stade.
- Ne pas souscrire de service payant.
- Ne pas modifier le logo.
- Ne pas remplacer les typographies.
- Ne pas modifier la typographie du menu mobile.
- Ne pas introduire de nouvelle couleur dominante.
- Ne pas refaire la sélection générale des couvertures.
- Ne pas inventer de prestations, de tarifs ou d'informations.
- Ne pas lancer d'audit juridique, fiscal ou administratif.
- Ne pas ajouter de mentions relatives aux démarches administratives indépendantes du site.
- Ne pas réintroduire les conditions confidentielles des contrats agences.
- Ne pas activer le circuit désert en production.
- Ne pas activer les véritables traceurs marketing.
- Ne pas déployer le site chez OVH pendant ce lot.

Conserver le nom V8 pour la version corrigée.

Ne pas engager de nouvelle refonte générale sans validation explicite.

---

# 3. DÉCISIONS COMMERCIALES ET ÉDITORIALES DE LA DIRECTION

Les informations suivantes constituent les valeurs de référence.

## 3.1. Restaurant

Menu Découverte :

325 MAD par personne.

Menu Table d'hôtes :

495 MAD par personne.

Le tarif de 480 MAD est obsolète et doit disparaître de tous les contenus commerciaux publics.

Petit-déjeuner :

7h–12h.

Déjeuner et dîner :

12h–minuit, service continu.

Résidents et visiteurs extérieurs.

Réservation préalable obligatoire pour déjeuner et dîner.

Préserver intégralement les menus et inclusions précédemment validés.

## 3.2. Visites et expériences

Visite guidée de la médina en demi-journée :

- 2 à 3 heures.
- 500 MAD par groupe.
- 1 à 9 personnes.

Visite guidée de la médina en journée complète :

- 4 à 6 heures.
- 800 MAD par groupe.
- 1 à 9 personnes.
- Déjeuner non inclus.

Langues de visite :

- Français.
- Anglais.
- Espagnol.
- Italien.
- Allemand.
- Arabe.

Selon disponibilité des guides.

Ne pas annoncer le portugais comme une langue systématiquement disponible.

Tour des remparts :

- 2 à 3 heures.
- 400 MAD par minivan.
- Six passagers maximum.

Atelier de cuisine :

- 3 à 4 heures.
- 600 MAD par personne.
- Ingrédients inclus.

Atelier de zellige :

- 2 heures.
- 300 MAD par personne.
- Chez un artisan.
- Organisation au riad possible pour les groupes d'au moins dix personnes, sur confirmation.

Excursions :

- Volubilis, Meknès et Moulay Idriss Zerhoun : 1 490 MAD.
- Moyen Atlas, Ifrane et Azrou : 1 490 MAD.
- Chefchaouen : 2 590 MAD.

Tarifs par véhicule privé, six passagers maximum.

Transport aller-retour et chauffeur inclus.

Déjeuner, billets d'entrée et guides locaux non inclus.

## 3.3. Bien-être

Prestations exclusivement réservées aux résidents.

Hammam privatif :

300 MAD par personne, 45 minutes.

Massage 30 minutes :

350 MAD.

Massage 60 minutes :

500 MAD.

Réduction de 10 % pour les réservations directes :

315 MAD et 450 MAD.

Brushing en chambre :

150 MAD.

Ne pas appliquer la réduction massage au hammam ou au brushing.

Conserver la terminologie « Bassin de fraîcheur » et ses adaptations validées dans les neuf langues.

## 3.4. Chambres

Suite Ambre :

35 m².

Préserver les autres caractéristiques validées des 14 chambres.

Ne pas généraliser les capacités ou équipements de toutes les suites.

Certaines suites accueillent deux ou trois personnes et non quatre.

Lotus accueille jusqu'à deux personnes.

Ne pas la présenter comme exclusivement single.

Utiliser les données individuelles des chambres pour construire les descriptions générales.

Conserver les couvertures validées le 1er décembre 2026.

## 3.5. Taxes touristiques

Conserver sur le site :

45 MAD par personne âgée de 12 ans ou plus et par nuitée.

Enfants de moins de 12 ans : non facturés selon les conditions communiquées.

L'écart relevé dans HotelRunner sera examiné séparément.

Ne pas modifier les CGV sur la base du seul écart observé lors de l'audit.

## 3.6. Réservation directe

Aucune nouvelle durée minimale ne doit être imposée par le site.

Un client peut réserver une seule nuit lorsque HotelRunner le permet.

Les trois nuits minimum concernent uniquement le transfert aéroport offert.

Conserver les neuf Privilèges Alcazar.

Ne pas ajouter de nouvel avantage ou modifier leurs conditions.

## 3.7. Saisons tarifaires

Ne pas afficher le calendrier des saisons.

Ne pas créer de calculateur.

L'éligibilité au transfert offert est confirmée par notre équipe.

Ne pas déduire les tarifs des chambres des saisons internes.

HotelRunner reste la seule source des prix et disponibilités des hébergements.

## 3.8. Merzouga et circuit désert

Conserver l'article touristique consacré à Merzouga dans le Carnet de Fès.

Supprimer ses propositions commerciales relatives à l'organisation ou à la réservation d'un circuit désert auprès du Grand Alcazar.

Les informations touristiques et culturelles sur le désert peuvent rester présentes.

Conserver impérativement :

`DESERT_CIRCUIT_PUBLISHED = False`

Les contenus commerciaux du circuit restent disponibles dans les sources et la prévisualisation.

Ils restent exclus de la production.

## 3.9. Newsletter et formulaires

Brevo est retenu pour The Fez Journal.

Double opt-in obligatoire avant activation réelle.

Cloudflare Turnstile sera configuré pendant la phase OVH.

Les politiques publiques doivent distinguer les fonctionnalités réellement actives de celles prévues.

Aucune fausse affirmation concernant une protection ou fonctionnalité non mise en service.

## 3.10. Dépôt GitHub

Le dépôt sera rendu privé après la mise en place d'une préproduction protégée chez OVHcloud.

Ne pas modifier sa visibilité maintenant.

RawGitHack doit continuer de fonctionner pendant cette phase de développement.

## 3.11. Sélecteur de dates

Étudier simplement la faisabilité d'un sélecteur de dates qui transmettrait la recherche au moteur HotelRunner.

Identifier les éventuels paramètres d'URL ou intégrations officiellement pris en charge.

Ne pas développer cette fonctionnalité tant que sa faisabilité et son fonctionnement ne sont pas confirmés.

Ne pas modifier HotelRunner.

Ne pas créer de moteur de réservation parallèle.

---

# 4. LOT 1 — CORRECTIONS P0

Les cinq anomalies P0 sont validées.

## P0-01 — Polices bloquées

Corriger le chargement de Cormorant Garamond et DM Sans avec la politique de sécurité prévue en production.

Solution privilégiée :

Héberger localement les fichiers de polices nécessaires au site, dans des formats adaptés au Web, avec leurs licences.

Préserver :

- Les familles typographiques.
- Les graisses réellement utilisées.
- Le rendu.
- La typographie du menu mobile.
- Les polices de remplacement nécessaires aux différentes écritures.

Utiliser des déclarations `@font-face` appropriées.

Éviter de télécharger des variantes inutilisées.

Vérifier les caractères latins étendus et cyrilliques, ainsi que les polices nécessaires aux versions arabe, chinoise et coréenne.

Optimiser le chargement des polices prioritaires.

Ne pas affaiblir inutilement la CSP pour autoriser du JavaScript inline.

Tester le chargement réel sous Apache avec la CSP active.

## P0-02 — Header invisible

Corriger l'en-tête blanc transparent sur fond ivoire ou sable.

Conserver l'en-tête transparent lorsque celui-ci est lisible sur une photographie immersive.

Sur les pages présentant un fond clair dès leur ouverture, utiliser l'état adapté du header existant :

- Logo lisible.
- Menu lisible.
- Sélecteur de langue lisible.
- Bouton Réserver visible.
- Icône de menu mobile visible.

Ne pas appliquer arbitrairement un header opaque à toutes les pages.

Respecter l'identité visuelle actuelle.

Tester les 11 gabarits signalés, dans les neuf langues, en haut de page et après défilement.

## P0-03 — Débordements en chinois

Corriger la gestion des retours à la ligne des textes chinois.

Examiner l'utilisation de :

- `word-break`.
- `overflow-wrap`.
- `min-width`.
- Grilles et conteneurs flexibles.
- Largeurs minimales des composants.

Ne pas masquer simplement les débordements avec `overflow-x: hidden`.

Corriger les causes réelles.

Tester toutes les pages chinoises, notamment :

- Accueil.
- Offres.
- Expériences.
- Fiches chambres.
- CGV.
- Formulaires.
- Footer.

Tester au minimum à 320, 375, 390 et 430 px, puis tablette et ordinateur.

Vérifier que le menu reste accessible.

## P0-04 — Prix contradictoire du restaurant

Le prix définitif est 495 MAD.

Corriger toutes les occurrences obsolètes de 480 MAD concernant le Menu Table d'hôtes.

Ne pas effectuer un remplacement global aveugle du nombre 480.

Identifier les blocs qui affichent ce tarif.

Faire dépendre l'ensemble des occurrences du prix d'une donnée commerciale unique.

Vérifier les neuf langues, l'accueil, les cartes de prestations, les pages héritées, le restaurant, les formulaires et les CGV.

## P0-05 — Redirections Wix

Préparer une cartographie complète des anciennes URL et de leurs destinations.

Utiliser l'inventaire des 174 URL testées pendant l'audit.

Traiter les 102 URL actuellement en erreur.

Préserver la langue du visiteur.

Prendre en compte les URL accentuées, encodées et les anciennes variantes de préfixes linguistiques.

Éviter :

- Les boucles.
- Les chaînes de redirections inutiles.
- Les redirections vers des pages sans rapport.
- Les redirections généralisées vers l'accueil.
- Les redirections vers des contenus désactivés.

Pour les pages réellement supprimées sans équivalent pertinent, évaluer une réponse 410 ou une page 404 adaptée plutôt qu'une redirection artificielle.

Préparer les règles Apache dans les sources.

Tester leur fonctionnement localement.

Ne pas les activer sur le site Wix actuel.

Prévoir de compléter l'inventaire avec Search Console avant la migration définitive.

---

# 5. LOT 2 — ARCHITECTURE, MAINTENABILITÉ ET DONNÉES COMMERCIALES

## 5.1. Décision concernant P2-23

Nous ne souhaitons pas reporter toute l'amélioration de l'architecture après le lancement.

L'audit a identifié les multiples sources d'information et les contenus hérités de Wix comme la cause de plusieurs anomalies importantes.

Nous souhaitons traiter cette cause dès maintenant, sans réécrire intégralement le générateur.

L'objectif est une centralisation ciblée des données et des composants commerciaux.

## 5.2. Sources uniques

Centraliser notamment :

### Hébergements

- Noms.
- Catégories.
- Superficies.
- Capacités.
- Literie.
- Équipements.
- Étage.
- Salles de bains.
- Caractéristiques distinctives.
- Photographies.
- Couvertures.
- Liens de réservation.

### Prestations

- Prix.
- Durées.
- Capacités.
- Inclusions.
- Exclusions.
- Conditions d'accès.
- Conditions d'annulation.
- Disponibilité pour résidents et visiteurs extérieurs.

### Restaurant

- Prix des menus.
- Horaires.
- Composition des menus.
- Boissons incluses.
- Conditions de réservation.

### Privilèges Alcazar

- Liste des neuf avantages.
- Conditions propres à chaque avantage.
- Réduction massage.
- Conditions du transfert offert.
- Garantie d'alignement tarifaire.

### Offres de séjour

- Durées.
- Prestations incluses.
- Conditions de demande de devis.
- CTA.

### Coordonnées

- Nom officiel.
- Adresse.
- Téléphone.
- E-mail.
- Liens externes.

### Données contractuelles

- Valeurs numériques réutilisées dans les CGV.
- Tarifs des prestations.
- Horaires.
- Délais d'annulation.

Respecter la nécessité de conserver une version identifiable des conditions contractuelles.

Une mise à jour future d'un tarif ne doit pas modifier rétroactivement les conditions déjà acceptées par des clients.

## 5.3. Organisation technique

Réutiliser les modules existants lorsqu'ils sont satisfaisants.

Créer des modules supplémentaires uniquement lorsque nécessaire.

Éviter de créer une seconde source de vérité en parallèle des données déjà centralisées.

Séparer les valeurs commerciales des formulations traduites.

Un prix ou une durée ne doit pas être copié indépendamment dans neuf traductions.

Le générateur doit injecter la valeur commune dans les formulations localisées.

Documenter où modifier chaque information.

## 5.4. Composants hérités de Wix

Reconstruire progressivement les composants responsables des anomalies identifiées, en particulier :

- Cartes de prestations de l'accueil.
- Carrousel des chambres.
- Ancienne page de réservation des prestations.
- Ancienne page Services.
- Métadonnées héritées.
- Formulaires et libellés résiduels.

Privilégier des gabarits natifs alimentés par les données locales.

Préserver leur apparence générale lorsqu'elle est satisfaisante.

Ne pas entreprendre une migration complète de tous les gabarits si cela n'est pas nécessaire à la résolution des anomalies.

## P1-01 — Ancienne page `/book-online`

Retirer cette page commerciale héritée du site actif si elle est effectivement devenue redondante.

Remplacer les liens internes qui y conduisent par les destinations pertinentes :

- Restaurant.
- Bien-être.
- Expériences.
- Contact.

Préparer une redirection appropriée pour les anciennes URL dans les neuf langues.

Retirer du sitemap les anciennes pages supprimées.

Reconstruire les cartes de prestations de l'accueil à partir des données commerciales actuelles.

Uniformiser les cartes dans les neuf langues.

Conserver les modalités spécifiques de chaque prestation.

## P1-02 — Carrousel des suites

Reconstruire le carrousel de l'accueil à partir des données des 14 chambres.

Utiliser :

- Noms réels.
- Catégories traduites.
- Couvertures validées.
- Caractéristiques pertinentes.
- Liens vers les fiches individuelles.

Ne pas répéter des libellés génériques tels que « Premium Suite » sans correspondance avec une chambre réelle.

Le nombre de cartes mises en avant peut rester adapté au design actuel.

Il n'est pas nécessaire d'afficher les 14 chambres simultanément dans ce carrousel si cela l'alourdit.

La liste complète doit rester accessible.

## P1-07 — Descriptions générales inexactes

Réécrire les formulations indiquant que toutes les suites accueillent quatre personnes et disposent des mêmes équipements.

Utiliser les caractéristiques réelles.

Corriger également la présentation de Lotus.

Ne pas inventer de nouvelle caractéristique.

## P2-09 — Ancienne page Services

Retirer la page Services héritée si son contenu est déjà couvert par les rubriques actuelles.

Préparer des redirections pertinentes.

Ne plus l'inclure dans le sitemap.

Retirer les contenus commerciaux obsolètes et les légendes non traduites.

## P2-10 — Carnet de Fès

Conserver l'article éditorial sur Merzouga.

Retirer les propositions de réservation ou d'organisation commerciale du circuit désert.

Harmoniser les autres contenus éditoriaux lorsque ceux-ci contredisent directement les prestations commerciales actuelles.

Distinguer un article touristique général d'une offre commerciale du Grand Alcazar.

Ne pas supprimer une information touristique pertinente simplement parce qu'elle ne correspond pas à une prestation vendue.

Examiner les doublons éditoriaux Meknès/Volubilis et les regrouper uniquement si cela améliore réellement le Carnet.

## P2-24 — Suite Ambre

Ajouter la superficie de 35 m².

Mettre à jour :

- Fiche détaillée.
- Caractéristiques.
- Données structurées lorsque pertinent.
- Cartes affichant la superficie.
- Neuf langues.

## 5.5. Contrôles automatiques de non-régression

Créer des tests automatiques exécutables après chaque build.

Contrôler notamment :

- Présence des 14 chambres dans les neuf langues.
- Cohérence des capacités.
- Cohérence des superficies.
- Cohérence des prix commerciaux.
- Cohérence des durées.
- Cohérence des horaires.
- Présence des quatre offres.
- Présence des neuf privilèges.
- Présence des données structurées nécessaires.
- Liens internes.
- Hreflang réciproques.
- Canonicals.
- Absence de pages commerciales obsolètes.
- Exclusion du circuit désert en production.
- Absence de références contractuelles vers des articles inexistants.
- Absence de prix obsolètes dans les contextes commerciaux concernés.

Prévoir également des contrôles ciblés sur les traductions résiduelles et les débordements.

Ne pas créer de tests trop fragiles ou générant de nombreux faux positifs.

Documenter leur utilisation.

---

# 6. LOT 3 — CORRECTIONS MULTILINGUES ET ÉDITORIALES

Le site doit réellement proposer neuf versions linguistiques cohérentes.

Préserver la charte éditoriale validée.

## P1-03 — Formulaires et newsletter

Corriger tous les libellés incorrects relevés dans le rapport.

Notamment :

- Chinois traditionnel mélangé au chinois simplifié.
- Traduction chinoise incorrecte de « S'inscrire ».
- Formulations russes maladroites.
- Traductions arabes inadaptées.
- Espagnol incorrect.
- Italien incorrect.
- Tutoiement allemand.
- Boutons et messages français dans la version coréenne.

Utiliser des formulations naturelles correspondant au contexte réel :

- Envoyer une demande.
- S'inscrire à la newsletter.
- Nous contacter.
- Demander un devis.
- Confirmer une inscription.

Ne pas traduire les termes isolément sans tenir compte de leur fonction.

## P1-04 — Boutons des offres

Corriger les traductions de « Composer mon escapade » lorsqu'elles évoquent une fuite, une évasion carcérale ou un sens inapproprié.

Utiliser une formulation naturelle de création ou de personnalisation d'un séjour.

Adapter les formulations dans les neuf langues.

## P1-05 — Textes résiduels

Supprimer les textes français ou anglais résiduels dans les autres versions linguistiques.

Notamment :

- Chambre Grenadine.
- Chambre Lotus.
- Chambre Lilas.
- Table d'hôtes de spécialités maison.
- Massage 1 h.
- Légendes héritées de Services.
- Cartes de réservation.

Les noms propres des chambres restent inchangés.

Les catégories et descriptions doivent être traduites.

Uniformiser le nombre, le contenu et l'ordre des cartes de prestations entre les langues, sauf différence éditoriale explicitement justifiée.

## P1-06 — Métadonnées

Corriger les titles, descriptions et balises Open Graph restés en français.

Supprimer le HTML inapproprié dans les attributs de métadonnées.

Corriger notamment la balise `bdi` ayant cassé la description de Contact en chinois.

Vérifier l'échappement correct des caractères spéciaux.

Générer des métadonnées naturelles et pertinentes dans les neuf langues.

## P2-05 — Glossaire multilingue

Créer un glossaire de référence pour les termes récurrents :

- Fès.
- Riad.
- Maison d'hôtes.
- Chambre.
- Suite.
- Médina.
- Hammam.
- Bassin de fraîcheur.
- Table d'hôtes.
- Restaurant.
- Bien-être.
- Expériences.
- Offres de séjour.
- Réservation directe.
- Privilèges Alcazar.

Uniformiser les transcriptions chinoises et coréennes de Fès.

Préserver une dénomination cohérente de la marque.

Corriger les traductions littérales maladroites de « La Table ».

Harmoniser le registre italien, allemand, espagnol et les autres langues.

Utiliser le chinois simplifié de manière cohérente.

Ne pas prétendre qu'une relecture par des locuteurs natifs a été effectuée si ce n'est pas le cas.

## P3-05 — Dates et nombres

Localiser correctement :

- Dates.
- Séparateurs décimaux.
- Notes d'avis.
- Formats numériques.
- Unités.

Préserver les valeurs numériques réelles.

## 6.1. Contrôle final des langues

Examiner en priorité les composants présentant des défauts récurrents :

- Header.
- Footer.
- Formulaires.
- Newsletter.
- Cartes.
- CTA.
- Métadonnées.
- Gestionnaire de cookies.
- CGV.
- Réservation directe.
- Prestations.
- Avis.

Préserver les textes longs déjà satisfaisants.

Ne pas retraduire systématiquement tout le site sans justification.

---

# 7. LOT 4 — AFFICHAGE, UX ET ACCESSIBILITÉ

## P1-09 — Débordements responsive

Corriger tous les débordements identifiés.

Notamment :

- Cartes Expériences.
- Prix empêchant les retours à la ligne.
- Textes allemands longs.
- Offres.
- Tableaux.
- Colonnes flexibles.

Tester les 279 pages de contenu du build de production ou leur nombre actualisé, à 390 px.

Effectuer également des tests représentatifs à 320, 375, 430, 768, 1024, 1280 et 1440 px.

Corriger les causes et non uniquement les symptômes.

## P1-10 — Footer newsletter

Corriger la grille du footer en allemand et en russe.

Le champ e-mail doit disposer d'une largeur utilisable sur toutes les langues et résolutions.

Préserver l'amélioration précédemment demandée concernant sa largeur.

Autoriser une réorganisation responsive des colonnes lorsque nécessaire.

Ne pas réduire excessivement la taille des textes pour faire tenir les colonnes.

## P1-12 — Accessibilité des formulaires

Ajouter des labels clairement identifiables.

Les placeholders ne doivent pas constituer le seul moyen d'identifier les champs.

Prévoir :

- Associations label/champ.
- Indication des champs obligatoires.
- Messages d'erreur lisibles.
- Messages annoncés aux technologies d'assistance.
- Gestion du focus.
- Navigation clavier.

Respecter le design existant.

## P1-13 — Gestionnaire de cookies

Corriger l'accessibilité du gestionnaire.

Prévoir :

- Libellés accessibles des cases.
- Focus initial dans la fenêtre.
- Navigation clavier cohérente.
- Gestion de la touche Échap.
- Retour du focus à l'élément déclencheur.
- Aucun élément invisible accessible à la tabulation lorsque la fenêtre est fermée.

La fermeture sans choix ne doit jamais être assimilée à une acceptation.

Conserver le refus par défaut et l'absence de traceurs facultatifs avant consentement.

Vérifier :

- Acceptation globale.
- Refus global.
- Personnalisation.
- Retrait.
- Changement de langue.
- Persistance des préférences.

## P2-11 — Avis et distinctions

Corriger impérativement les certificats recadrés et illisibles.

Présenter les visuels officiels dans leur intégralité.

Utiliser des dimensions adaptées et un comportement de type `object-fit: contain` lorsque pertinent.

Préserver les proportions originales.

Prévoir un agrandissement lisible.

Corriger :

- Légendes collées aux titres.
- Titres répétés.
- Boutons redondants.
- Sections vides.

Si aucun témoignage individuel utilisable n'a été trouvé, ne pas afficher un titre introduisant des témoignages inexistants.

Conserver :

- Les quatre plateformes.
- Les notes validées.
- La date du relevé.
- Les 839 avis cumulés.
- Les trois distinctions 2026.

Ne pas inventer de témoignage pour remplir la section.

## P2-18 — Fenêtre de demande de prestation

Corriger la gestion du focus.

Afficher un message explicite lorsqu'une date obligatoire est absente.

Ne pas signaler une erreur uniquement par une bordure rouge.

Préserver le fonctionnement des CTA existants.

## P2-19 — Contrastes et sémantique

Corriger les contrastes insuffisants de manière ciblée.

Conserver la palette du Grand Alcazar.

Utiliser les couleurs existantes dans des combinaisons plus lisibles lorsque possible.

Ajouter :

- Noms accessibles aux liens de galerie.
- Libellé cohérent du sélecteur de langue.
- Navigation clavier adaptée aux tableaux.
- Lien d'évitement compréhensible.
- Hiérarchie correcte des titres.

Ne pas modifier inutilement l'identité graphique.

## P2-20 — Lightbox et diaporama

Corriger la gestion du focus dans la lightbox.

Prévoir :

- Fermeture clavier.
- Retour du focus.
- Navigation accessible entre les images.
- Pause du diaporama automatique.
- Respect de `prefers-reduced-motion`.

Préserver l'expérience visuelle actuelle.

## P2-21 — Page 404

Créer une page 404 personnalisée dans l'identité visuelle du Grand Alcazar.

Prévoir une adaptation linguistique cohérente avec les préfixes du site.

Inclure des liens utiles vers :

- Accueil.
- Chambres et suites.
- Restaurant.
- Expériences.
- Contact.

Ne pas transformer une véritable erreur 404 en réponse HTTP 200.

Préparer les règles serveur nécessaires.

## P3-03 — Finitions graphiques

Traiter les défauts visuels réellement observés :

- Fin de galerie déséquilibrée.
- Dernières photographies du restaurant mal dimensionnées.
- Image en arche disproportionnée.
- Cartes « Découvrez aussi » mal alignées.
- Répétitions inutiles sur Histoire et Avis.

Examiner les photographies de tanneries répétées sur plusieurs pages.

Remplacer uniquement lorsqu'une meilleure alternative authentique existe.

Ne pas inventer de photographie pour Chefchaouen.

Ne pas renommer les quatre offres de séjour.

Ne pas refaire le portrait des fondateurs.

## P3-04 — Sélecteur de langue

Conserver l'organisation actuelle du sélecteur si elle reste claire et fonctionnelle.

Ne pas supprimer systématiquement les drapeaux sur la seule base d'une préférence esthétique.

Vérifier que chaque langue est clairement identifiable par son nom et accessible.

Présenter une éventuelle amélioration visuelle en option, sans modifier profondément le menu.

## P3-08 — Zones cliquables

Agrandir les zones cliquables trop petites lorsque cela peut être fait sans modifier significativement le design.

Accorder une attention particulière aux interfaces mobiles et aux boutons du gestionnaire de cookies.

---

# 8. LOT 5 — PHOTOGRAPHIES ET PERFORMANCES

## 8.1. Principe général

Les photographies représentent un élément fondamental du positionnement haut de gamme du Grand Alcazar.

Nous souhaitons améliorer les performances sans dégrader leur qualité visuelle.

Ne pas recommencer la sélection générale de la photothèque.

Conserver les 14 couvertures validées.

Ne pas supprimer les originaux.

## P1-18 — Poids des photographies et LCP

Le temps LCP de 22,9 secondes relevé sur Moulay Driss en simulation mobile doit être investigué et corrigé.

Examiner également la page Histoire, mesurée à environ 14,5 Mo sur ordinateur.

Identifier précisément :

- L'élément LCP.
- Son poids.
- Sa résolution.
- Son mode de chargement.
- La priorité réseau.
- Le chargement des autres images de la galerie.
- Les ressources susceptibles de retarder son affichage.

Ne pas supposer que la compression seule explique ou corrigera l'intégralité du problème.

## 8.2. Variantes responsives

Générer les tailles d'images réellement nécessaires.

Prévoir des variantes adaptées :

- Cartes.
- Mobile.
- Tablette.
- Desktop.
- Affichage grand écran.
- Lightbox.

Utiliser WebP ou un autre format adapté si un bénéfice réel est démontré.

Préserver une qualité suffisante pour les photographies architecturales et les détails du zellige.

Comparer visuellement les résultats avant/après compression.

Éviter les doubles recompressions successives.

Utiliser les originaux ou les meilleures sources disponibles pour générer les dérivés.

## P2-14 — Dimensions et balises d'images

Corriger les dimensions HTML inexactes.

Ajouter les dimensions nécessaires lorsqu'elles manquent.

Utiliser `srcset` et `sizes` de manière cohérente.

Générer automatiquement les dimensions depuis les fichiers réels lorsque possible.

Préserver les ratios.

Ne pas déformer les photographies.

## 8.3. Chargement

Les images immédiatement visibles doivent être chargées avec les priorités appropriées.

Les images de galerie hors écran doivent être chargées en différé.

Ne pas appliquer de lazy-loading à l'image LCP.

Ne pas précharger toutes les photographies d'une page.

Vérifier que l'ouverture de la lightbox reste rapide et fonctionnelle.

## P2-13 — Doublons photographiques

Supprimer de l'affichage les doublons identifiés sur :

- Grenadine.
- Diamant.
- Émeraude.
- Moulay Driss.

Préserver les couvertures.

Comparer les images avant retrait pour éviter de supprimer un angle distinct.

Ne pas supprimer les originaux sauvegardés.

## P2-15 — Cache et compression

Préparer les directives serveur compatibles avec Apache et le futur hébergement OVH :

- Cache des ressources statiques.
- Compression des ressources textuelles.
- Gestion adaptée des fichiers versionnés.
- Priorité de chargement des ressources principales.

Ne pas appliquer un cache excessif aux pages HTML ou fichiers de configuration qui devront être actualisés.

Documenter ce qui devra être validé sur OVH.

## P3-01 — Fichiers inutilisés

Exclure du build public les fichiers obsolètes réellement inutilisés :

- Visuels Covid.
- Ancien menu 2022.
- Anciennes récompenses non retenues.
- Photographies écartées.
- Ressources héritées inutilisées.

Ne pas supprimer les fichiers des sauvegardes.

Ne pas exclure une ressource uniquement parce qu'une recherche textuelle simple n'a pas trouvé sa référence.

Vérifier les usages dynamiques et les usages spécifiques à la prévisualisation.

## 8.4. Objectifs de performance

Viser, autant que raisonnablement possible :

- LCP mobile inférieur ou égal à 2,5 secondes sur les pages représentatives, dans des conditions de test comparables.
- CLS inférieur ou égal à 0,1.
- Scores Lighthouse mobile améliorés, idéalement supérieurs ou égaux à 90.
- Réduction importante du poids des fiches chambres et de la page Histoire.

Ces objectifs ne constituent pas une obligation de produire des scores artificiellement élevés.

Ne pas retirer des contenus utiles ou dégrader les photographies uniquement pour améliorer une note Lighthouse.

Les résultats définitifs devront être confirmés chez OVHcloud.

---

# 9. LOT 6 — FORMULAIRES, FONCTIONNALITÉS ET SÉCURITÉ

## P1-11 — Sujet des demandes

Corriger `api/contact.php` et les composants concernés.

Le sujet ou la catégorie sélectionnée doit apparaître :

- Dans l'objet de l'e-mail reçu.
- Dans son corps.
- Dans les données de routage nécessaires.

Utiliser des identifiants internes stables et non les seules traductions affichées.

Prévoir notamment :

- Contact général.
- Réservation.
- Restaurant.
- Bien-être.
- Expériences.
- Transfert.
- Offre de séjour.
- Garantie d'alignement tarifaire.
- Partenariat.
- Autre demande.

Préserver le routage prévu vers les futures adresses OVH.

Ne pas activer ces adresses avant leur création effective.

Tester les envois localement avec interception du courrier.

Aucun envoi réel pendant ce lot.

## P2-16 — Fiabilité des formulaires

Corriger :

- Acceptation d'un nom vide.
- Soumissions répétées.
- Bouton restant actif pendant l'envoi.
- Perte d'informations dans les mécanismes de secours par e-mail.
- Messages de succès ou d'erreur incomplets.

Prévoir les champs dates et nombre de voyageurs lorsque ceux-ci sont pertinents pour la catégorie choisie.

Ne pas alourdir le formulaire général avec des champs obligatoires inutiles.

Préserver les formulaires existants et leur simplicité.

## P1-14 — Événements marketing

Corriger le système de mesure préparé.

Utiliser des attributs ou identifiants stables permettant de distinguer :

- Clic vers HotelRunner.
- Clic WhatsApp.
- Clic téléphone.
- Clic e-mail.
- Demande de restaurant.
- Demande de bien-être.
- Demande d'expérience.
- Demande de transfert.
- Demande de devis.
- Consultation d'une chambre.
- Inscription newsletter confirmée.

Ne pas identifier les événements à partir du seul texte traduit des boutons.

Ne pas compter un clic WhatsApp comme un clic de réservation HotelRunner.

Ne pas compter un clic HotelRunner comme une réservation confirmée.

Ne déclencher un événement de réussite d'envoi qu'après réussite réelle.

Ne transmettre aucune donnée personnelle aux outils marketing.

## P1-15 — Politique CSP

Adapter la politique de sécurité aux fonctionnalités actuellement utilisées.

Retirer les autorisations manifestement inutiles lorsque leur absence ne provoque aucune régression.

Préparer une documentation des domaines et directives qui devront éventuellement être autorisés lors de l'activation réelle de :

- Google Analytics 4.
- Google Ads.
- Meta Pixel.
- Brevo.
- Cloudflare Turnstile.

Ne pas autoriser préventivement un ensemble excessif de domaines.

Ne pas désactiver la CSP pour simplifier le développement.

Ne pas assouplir globalement les règles de sécurité pour corriger un problème isolé.

Les ajustements définitifs seront effectués au moment de chaque activation.

Examiner également les appels Google Maps avant consentement.

Privilégier une solution respectueuse des choix du visiteur, par exemple une carte chargée après action volontaire si nécessaire, sans supprimer les coordonnées ni l'accès à l'itinéraire.

## P1-21 — Politiques et fonctionnalités réelles

Corriger les neuf versions de la politique de confidentialité et de la politique de cookies.

Cloudflare Turnstile n'est pas encore en service.

Le double opt-in Brevo n'est pas encore en service.

Ne pas présenter ces fonctionnalités comme actives.

Distinguer clairement les services utilisés et ceux prévus.

Préparer leur intégration sans inventer de clés ou identifiants.

Ne pas ajouter de mentions administratives indépendantes du fonctionnement du site.

## P2-17 — Données des abonnés

Ce point est considéré comme prioritaire par la direction.

Aucune liste d'abonnés ne doit être enregistrée dans un dossier publiquement accessible.

Ne pas se contenter d'une protection HTTP 403 sur un fichier conservé dans le webroot.

Préparer l'intégration Brevo avec double opt-in.

Tant que Brevo n'est pas configuré :

- Ne pas collecter silencieusement des inscriptions réelles.
- Ne pas enregistrer les abonnés dans les fichiers publics.
- Ne pas afficher de fausse confirmation.
- Maintenir une prévisualisation clairement démonstrative.

Prévoir l'utilisation de secrets côté serveur.

Ne pas exposer de clé API.

## P2-22 — Dépôt GitHub public

Décision de la direction :

Ne pas rendre le dépôt privé pendant ce lot.

Préparer cette opération pour le moment où une préproduction OVH protégée sera disponible.

Ne pas ajouter de nouveaux fichiers confidentiels au dépôt public.

Vérifier la séparation des fichiers de site, des sources et des données sensibles.

Ne pas considérer RawGitHack ou noindex comme des mécanismes de confidentialité.

Ne pas réécrire l'historique Git sans demande explicite.

---

# 10. LOT 7 — SEO ET PRÉPARATION DE LA MIGRATION

## P1-16 — Canonicals et barres finales

Choisir une convention unique d'URL, adaptée à l'architecture statique et à Apache.

Privilégier les URL avec barre finale lorsque celles-ci correspondent aux répertoires contenant les fichiers `index.html`.

Uniformiser :

- Liens internes.
- Canonicals.
- Hreflang.
- X-default.
- Sitemap.
- Open Graph.
- JSON-LD.
- Redirections.

Éviter les chaînes de redirections.

Conserver les préfixes linguistiques actuels.

## P1-17 — HTTPS et www

Préparer une configuration distincte pour :

- Développement local.
- Prévisualisation.
- Préproduction OVH.
- Production officielle.

Éviter qu'une redirection HTTPS obligatoire bloque un environnement temporaire dépourvu de certificat.

Préparer la canonicalisation du domaine de production.

Domaine officiel retenu :

https://www.legrandalcazar.com/

Ne modifier aucun DNS.

Ne pas appliquer de règle susceptible de perturber le site Wix actuel.

Le fonctionnement définitif sera testé chez OVH.

## P2-06 — Métadonnées SEO

Améliorer les titles et descriptions :

- Accueil.
- Chambres.
- Fiches individuelles.
- Restaurant.
- Bien-être.
- Expériences.
- Offres.
- Galerie.
- Carnet de Fès.
- Histoire.
- Contact.
- Avis.

Rédiger des métadonnées propres à chaque langue et chaque page.

Éviter les descriptions génériques, trop courtes ou répétées.

Corriger les doublons de H1.

Conserver les informations factuelles.

Ne pas ajouter de mots-clés de manière artificielle.

## P2-07 — Données structurées

Améliorer les données structurées existantes lorsque les informations nécessaires sont confirmées.

Préserver notamment :

- Hotel.
- HotelRoom.
- Restaurant.
- BreadcrumbList.

Compléter les équipements, horaires et relations entre pages lorsque pertinent.

Ne pas inventer :

- Prix des chambres.
- Disponibilités.
- Étoiles hôtelières.
- Distinctions.
- Avis.
- Notes agrégées.
- Informations géographiques.

Ne pas créer de balisage trompeur dans le but d'obtenir des résultats enrichis.

## P2-08 — Robots.txt

Ajouter la référence correcte au sitemap dans le robots.txt de production.

Vérifier la cohérence des instructions d'indexation.

Préserver le noindex de la prévisualisation.

Ne pas empêcher l'indexation future des pages de production.

## P2-12 — Liens Booking.com

Remplacer les anciennes URL comportant des identifiants d'affiliation inutiles par les liens appropriés vers la fiche officielle de l'établissement.

Ne pas inventer d'URL.

Vérifier les destinations.

Préserver les autres liens vers Tripadvisor, Google et Expedia.

## P3-09 — Coordonnées et SEO local

Centraliser et uniformiser les coordonnées officielles.

Nom :

Le Grand Alcazar.

Dénomination juridique lorsque nécessaire :

LE GRAND ALCAZAR S.A.R.L.

Adresse :

15 Derb El Guebbas, Batha, Fès, 30110, Maroc.

Téléphone :

+212 662 460 760.

E-mail actuel :

legrandalcazar@gmail.com.

Préserver les coordonnées spécifiques des futures adresses professionnelles dans la documentation technique.

Ne pas modifier la fiche Google Business Profile.

## P3-10 — Article de presse

Conserver l'article « Trajectoires jumelles », Le Temps, 20 novembre 2020.

Conserver son résumé éditorial.

Ajouter un lien uniquement si l'URL authentique est retrouvée facilement.

Ne pas inventer de lien.

Ne pas bloquer la correction du site sur ce point.

Ne pas republier le scan complet dans ce lot.

## 10.1. Sitemap

Vérifier que le sitemap comprend toutes les pages réellement destinées à l'indexation.

Clarifier pourquoi le précédent sitemap comptait 234 URL pour 279 pages de contenu.

L'écart peut être légitime si certaines pages sont volontairement non indexables.

Documenter ces exclusions.

Inclure les fiches chambres et les pages commerciales indexables dans les neuf langues.

Exclure :

- Anciennes pages supprimées.
- Redirections internes.
- Pages non indexables.
- Pages de démonstration.
- Circuit désert désactivé.
- Fragments techniques.
- Pages 404.

## 10.2. Cartographie des redirections

Créer un document durable avec :

- Ancienne URL.
- Nouvelle URL.
- Langue.
- Type de redirection.
- Statut du test local.
- Commentaire lorsque nécessaire.

Couvrir l'inventaire des 174 anciennes URL.

Prévoir l'ajout ultérieur des URL obtenues depuis Search Console.

Ne pas considérer cet inventaire comme exhaustif avant la migration réelle.

---

# 11. CIRCUIT DÉSERT — NON-RÉGRESSION

## P1-08 — CGV et mentions commerciales

Le circuit désert doit rester exclu de la production.

Corriger les références résiduelles dans :

- Article 26 des CGV.
- Article 30 des CGV.
- Renvoi à l'article 37.
- Sommaire.
- Autres dispositions commerciales éventuelles.
- Ancienne page Services.
- Ancienne page de réservation.
- Formulaires.
- CTA.
- Sitemap.

Gérer la numérotation et les liens internes sans référence à un article absent.

Préserver la version complète des CGV dans les sources et la prévisualisation.

Ne pas modifier les conditions spécifiques du circuit déjà validées.

Ne pas supprimer l'article éditorial de Merzouga.

La présence de mots tels que « désert » ou « Merzouga » dans un contexte touristique n'est pas automatiquement une anomalie.

Le contrôle de non-régression doit distinguer les contenus éditoriaux des propositions commerciales.

Tester les deux modes de build.

---

# 12. HOTELRUNNER — CHANTIER INDÉPENDANT

Les anomalies suivantes ne doivent pas entraîner de modification du compte HotelRunner par Claude pendant ce lot.

## P1-19 — Présentation de l'établissement

Préparer une proposition de texte de présentation actualisée indiquant :

- Deux demeures traditionnelles.
- Quatorze chambres et suites.
- Restaurant Saveurs de Fès.
- Hammam.
- Massages.
- Bassin de fraîcheur.
- Terrasses.
- Expériences.

Prévoir une version française et anglaise.

Ne pas modifier le compte.

## P1-20 — Écart de taxes

Documenter le constat de l'audit :

Pour deux adultes, une nuit, écart observé de 77,02 MAD entre prix et total taxes comprises.

Conditions communiquées par la direction : 45 MAD par personne de 12 ans ou plus et par nuit.

Ne pas conclure à une erreur de taxe sans examiner le détail du calcul.

Ne pas modifier les tarifs ou CGV sur cette seule base.

La direction traitera ce point dans HotelRunner.

## P2-01 — Forfaits et offres

Documenter :

- Descriptions « null ».
- Offre de réduction directe de 5 %.

Préparer des recommandations pour que la direction puisse examiner ces paramètres.

Ne pas supprimer ou désactiver d'offre.

## P2-02 — Langue du moteur

Étudier les paramètres de langue officiellement pris en charge par HotelRunner.

Identifier les langues réellement disponibles.

Ne pas inventer de paramètre d'URL.

Préparer une solution de repli pour les langues non disponibles.

Ne pas modifier les liens tant que le fonctionnement n'est pas confirmé.

## P2-03 — Noms et catégories des chambres

Préparer un tableau de correspondance entre les 14 chambres du site et leurs appellations HotelRunner.

Identifier les divergences de catégories et d'orthographe.

Le site doit conserver les noms validés.

Ne pas renommer les produits HotelRunner.

## P3-07 — Tarifs flexibles

Identifier les deux tarifs flexibles affichés au même prix.

Ne pas supposer qu'ils sont identiques.

La direction vérifiera leurs conditions, restrictions et usages avant toute éventuelle suppression.

## 12.1. Livrable HotelRunner

Fournir une checklist opérationnelle distincte, courte et claire, comprenant :

- Présentation.
- Noms et catégories.
- Taxes.
- Langues.
- Offres.
- Tarifs flexibles.
- Faisabilité du sélecteur de dates.
- Informations à demander au support HotelRunner.

Aucune intervention réelle dans le compte.

---

# 13. NETTOYAGE ET MAINTENABILITÉ

## P3-02 — Code et fichiers obsolètes

Examiner le code mort et les ressources héritées signalées.

Notamment :

- Ancien espace compte.
- `account.js`.
- Embeds inutilisés.
- Copies de fichiers CSS et JavaScript.
- Classes CSS obsolètes.

Retirer uniquement les éléments dont l'inutilité est démontrée.

Attention aux classes utilisées dynamiquement ou uniquement en prévisualisation.

Ne pas supprimer les composants nécessaires au circuit désert dans les sources.

Ne pas lancer une réécriture complète du CSS.

## P3-06 — Reproductibilité

Corriger les problèmes de noms de fichiers variables entre les builds.

Privilégier des noms déterministes.

Identifier les causes des différences entre deux reconstructions identiques.

Documenter précisément :

- Pages principales.
- Fiches chambres.
- Pages de redirection.
- Fragments techniques.
- Fichiers HTML totaux.
- Pages indexables.
- URL dans le sitemap.

Le précédent compteur 153/162 ne doit plus être présenté comme le nombre total de pages du site s'il exclut les 126 fiches chambres.

L'objectif est une reconstruction fiable et reproductible.

---

# 14. DÉCISIONS RÉCAPITULATIVES SUR LES 60 CONSTATS

Ce registre fait foi pour l'exécution du lot.

## P0 — 5 constats

| ID | Décision |
|---|---|
| P0-01 | Corriger les polices, hébergement local privilégié |
| P0-02 | Corriger le header |
| P0-03 | Corriger le responsive chinois |
| P0-04 | Centraliser le prix à 495 MAD |
| P0-05 | Préparer et tester les redirections Wix |

## P1 — 21 constats

| ID | Décision |
|---|---|
| P1-01 | Supprimer les contenus hérités obsolètes et reconstruire les cartes |
| P1-02 | Reconstruire le carrousel des chambres |
| P1-03 | Corriger les formulaires et traductions |
| P1-04 | Corriger les CTA des offres |
| P1-05 | Supprimer les textes résiduels |
| P1-06 | Corriger les métadonnées |
| P1-07 | Corriger les descriptions générales des chambres |
| P1-08 | Exclure les références commerciales au circuit désert |
| P1-09 | Corriger les débordements |
| P1-10 | Corriger le footer newsletter |
| P1-11 | Transmettre le sujet des demandes |
| P1-12 | Améliorer l'accessibilité des formulaires |
| P1-13 | Corriger le gestionnaire de cookies |
| P1-14 | Corriger les événements marketing |
| P1-15 | Adapter la CSP actuelle et documenter les activations futures |
| P1-16 | Uniformiser les URL |
| P1-17 | Préparer les configurations serveur par environnement |
| P1-18 | Optimiser les photographies et le LCP |
| P1-19 | HotelRunner : chantier indépendant |
| P1-20 | HotelRunner : vérifier l'écart de taxes séparément |
| P1-21 | Corriger les politiques décrivant des outils non actifs |

## P2 — 24 constats

| ID | Décision |
|---|---|
| P2-01 | HotelRunner : chantier indépendant |
| P2-02 | Étudier les paramètres linguistiques HotelRunner |
| P2-03 | Préparer le tableau de correspondance des chambres |
| P2-04 | Conserver le calendrier privé et la confirmation par l'équipe |
| P2-05 | Créer un glossaire multilingue |
| P2-06 | Améliorer les métadonnées SEO |
| P2-07 | Améliorer les données structurées |
| P2-08 | Corriger robots.txt |
| P2-09 | Retirer l'ancienne page Services et rediriger |
| P2-10 | Conserver Merzouga en éditorial, sans proposition commerciale |
| P2-11 | Corriger les distinctions illisibles et sections vides |
| P2-12 | Corriger les liens Booking |
| P2-13 | Éliminer les doublons photographiques |
| P2-14 | Corriger les dimensions et variantes des images |
| P2-15 | Préparer cache et compression |
| P2-16 | Fiabiliser les formulaires |
| P2-17 | Sortir les données d'abonnés des fichiers publics |
| P2-18 | Corriger la fenêtre de demande de prestation |
| P2-19 | Corriger les défauts d'accessibilité |
| P2-20 | Corriger lightbox et diaporama |
| P2-21 | Créer une page 404 |
| P2-22 | Reporter le passage du dépôt en privé après préproduction |
| P2-23 | Centralisation ciblée maintenant, refonte complète non demandée |
| P2-24 | Ajouter Ambre : 35 m² |

## P3 — 10 constats

| ID | Décision |
|---|---|
| P3-01 | Exclure les ressources publiques inutilisées |
| P3-02 | Nettoyer prudemment le code obsolète |
| P3-03 | Corriger les véritables défauts graphiques |
| P3-04 | Préserver le sélecteur actuel, améliorer sa lisibilité |
| P3-05 | Localiser dates et nombres |
| P3-06 | Améliorer la reproductibilité et les comptages |
| P3-07 | HotelRunner : vérifier les tarifs flexibles séparément |
| P3-08 | Agrandir les zones cliquables trop petites |
| P3-09 | Uniformiser les coordonnées |
| P3-10 | Ajouter le lien presse uniquement s'il est authentique et disponible |

---

# 15. ÉLÉMENTS À PRÉSERVER

Ne pas remettre en question les acquis suivants :

## Identité visuelle

- Bleu signature : #2E45AE.
- Bleu nuit : #131B3B.
- Ivoire : #FAF6EC.
- Sable : #F1E7D4.
- Or antique : #B49A69.
- Cormorant Garamond.
- DM Sans.
- Logo.
- Typographie actuelle du menu mobile.

Signature française :

« L'âme de Fès. L'art de recevoir. »

Signature anglaise :

“The soul of Fez. The art of hospitality.”

## Hébergements

- 14 chambres et suites.
- Couvertures définitivement sélectionnées.
- Combinaison Grenat + Grenadine.
- Caractéristiques individuelles.
- Galeries authentiques.

## Contenus commerciaux

- Restaurant Saveurs de Fès.
- Deux menus.
- Bien-être.
- Bassin de fraîcheur.
- Expériences.
- Transferts.
- Quatre offres de séjour.
- Neuf Privilèges Alcazar.
- Conditions commerciales et CGV.

## Contenus éditoriaux

- Histoire des deux demeures.
- Portrait des fondateurs.
- Texte signé des fondateurs.
- Frise chronologique.
- Article de presse.
- Carnet de Fès.
- Distinctions 2026.
- Quatre plateformes d'avis.

## Technique

- Site statique.
- Générateur Python.
- Neuf langues.
- RTL arabe.
- HotelRunner comme seul moteur de réservation.
- Hébergement OVHcloud Startup prévu.
- Messagerie OVH.
- Thunderbird à la réception.
- Apple Mail pour la direction.
- Gmail historique conservé.
- Brevo pour The Fez Journal.
- Gestion du consentement.

---

# 16. CONTRE-AUDIT DES CORRECTIONS

Une fois les lots correctifs terminés, effectuer un contre-audit.

Il ne s'agit pas de recommencer intégralement le benchmark concurrentiel ou de produire une nouvelle liste de préférences esthétiques.

Il s'agit de vérifier que chaque anomalie retenue a réellement été corrigée.

## 16.1. Rejouer les tests initiaux

Pour chaque anomalie :

- Reprendre le test ayant permis de l'identifier.
- Vérifier la correction.
- Fournir un résultat concret.
- Indiquer les éventuelles limites.

Ne pas considérer une anomalie comme corrigée uniquement parce qu'un fichier a été modifié.

Vérifier le résultat généré et, lorsque pertinent, son comportement dans le navigateur.

## 16.2. Build

Effectuer :

- Un build de production.
- Un build de prévisualisation.
- Une reconstruction depuis les sources sauvegardées.

Vérifier :

- Absence d'erreurs.
- Absence de liens internes cassés.
- Absence d'assets manquants.
- Absence de régression commerciale.
- Absence de références résiduelles aux pages supprimées.
- Exclusion correcte du circuit désert en production.

## 16.3. Responsive

Rejouer les tests de débordements.

Vérifier les pages signalées initialement.

Accorder une attention particulière au chinois, à l'allemand, au russe et à l'arabe.

Vérifier le header sur tous les types de pages concernés.

Tester le footer newsletter.

## 16.4. Lighthouse

Rejouer les tests sur les sept pages de référence :

- Accueil.
- Liste des chambres.
- Moulay Driss.
- Restaurant.
- Expériences.
- Histoire.
- Contact.

Mobile et ordinateur.

Utiliser des conditions aussi comparables que possible à celles de l'audit initial.

Effectuer plusieurs passages ciblés lorsqu'un résultat paraît anormal.

Fournir les mesures avant/après :

- Performance.
- LCP.
- CLS.
- TBT.
- FCP.
- Poids.
- Nombre de requêtes.
- Accessibilité.

Ne pas comparer des configurations incompatibles sans le signaler.

Ne pas présenter des mesures locales comme des données réelles de visiteurs.

## 16.5. SEO

Vérifier :

- Canonicals.
- Hreflang.
- X-default.
- Titles.
- Descriptions.
- Open Graph.
- Données structurées.
- Sitemap.
- Robots.txt.
- Redirections.
- Codes HTTP.

## 16.6. Accessibilité et fonctionnalités

Rejouer les tests concernant :

- Formulaires.
- Gestionnaire de cookies.
- Fenêtres de prestation.
- Lightbox.
- Navigation clavier.
- Contrastes.
- Messages d'erreur.
- Événements marketing.

Intercepter les envois de test localement.

Ne pas envoyer de véritables demandes.

Ne pas activer les services externes.

## 16.7. Évaluation finale

Fournir une évaluation actualisée des 14 domaines de l'audit.

Justifier les éventuelles améliorations par les résultats obtenus.

Ne pas attribuer arbitrairement des notes de 9 ou 10 pour satisfaire la direction.

Distinguer les résultats vérifiés des points restant dépendants d'OVH, HotelRunner ou des appareils réels.

---

# 17. ORGANISATION DU TRAVAIL ET GESTION DU QUOTA

Travailler par lots cohérents.

Ordre recommandé :

1. Sauvegarde et continuité du contexte.
2. Corrections P0.
3. Centralisation des données commerciales.
4. Suppression des contenus hérités problématiques.
5. Corrections multilingues.
6. Affichage et accessibilité.
7. Photographies et performances.
8. Formulaires et sécurité.
9. SEO et redirections.
10. Nettoyage et reproductibilité.
11. Contre-audit.

Effectuer des commits intermédiaires.

Mettre à jour les fichiers de suivi après chaque lot.

Pousser uniquement sur les branches autorisées.

Ne pas interrompre systématiquement le travail pour demander une validation.

La direction a déjà fourni les arbitrages nécessaires.

Si une question mineure ne peut être résolue, appliquer l'option conservatrice et documenter le point.

Si une fonctionnalité dépend d'un service externe non configuré, préparer ce qui peut l'être et poursuivre.

Ne pas prétendre avoir effectué une opération qui n'a pas été réalisée.

Ne pas lancer de nouvel audit général après chaque correction.

Préserver le quota en évitant les vérifications redondantes.

En cas de compression du contexte, relire :

- `PROJECT_MASTER.md`
- `FINAL_V8_SPECIFICATIONS.md`
- `V8_CORRECTIONS_SPECIFICATIONS.md`
- `V8_CORRECTIONS_PROGRESS.md`

Ne pas perdre les décisions précédemment validées.

---

# 18. RAPPORT FINAL ATTENDU

À la clôture du lot, fournir un rapport synthétique et exploitable.

## A. Résumé exécutif

- Principales corrections.
- Niveau de préparation du site.
- Anomalies résolues.
- Anomalies restant ouvertes.
- Éventuelles limites.

## B. Registre des 60 constats

Pour chaque identifiant :

- Décision retenue.
- Statut réel.
- Correction effectuée.
- Test et résultat.
- Dépendance éventuelle.

Ne pas compter comme corrigée une anomalie simplement reportée.

## C. Architecture et maintenabilité

Expliquer :

- Quelles données ont été centralisées.
- Quels composants hérités ont été remplacés.
- Quelles dépendances Wix restent présentes.
- Comment modifier facilement un prix, un horaire ou une prestation.
- Quels tests automatiques préviennent les régressions.
- Quels travaux d'architecture restent éventuellement utiles à long terme.

## D. Performances

Tableau avant/après des sept pages de référence.

Indiquer les conditions de mesure.

Documenter les optimisations photographiques et les gains de poids.

## E. SEO

- Redirections préparées.
- URL uniformisées.
- Sitemap final.
- Métadonnées.
- Données structurées.
- Contrôles effectués.

## F. HotelRunner

Checklist distincte des actions à réaliser par la direction.

## G. Configuration OVH

Liste des éléments à configurer ultérieurement :

- Hébergement.
- HTTPS.
- Préproduction protégée.
- Messagerie.
- MX, SPF, DKIM et DMARC.
- Formulaires.
- Turnstile.
- Brevo.
- GA4.
- Google Ads.
- Meta Pixel.
- Consentement.
- Paramètres de sécurité.
- Cache et compression.
- Redirections.
- Search Console.

## H. Sauvegardes

Fournir :

- Commit final de développement.
- Commit final de prévisualisation.
- Lien de prévisualisation.
- Comptage exact des pages.
- Confirmation de la sauvegarde des sources.
- Confirmation de la présence des documents de référence.
- Instructions de reconstruction.

## I. Confirmation des contraintes

Confirmer que :

- `main` n'a pas été modifiée.
- Wix n'a pas été modifié.
- OVH n'a pas été modifié.
- Les DNS n'ont pas été modifiés.
- HotelRunner n'a pas été modifié.
- Le dépôt n'a pas été rendu privé pendant ce lot.
- Le circuit désert reste désactivé en production.
- Aucun paiement ou envoi réel n'a été effectué.
- Aucun traceur réel n'a été activé.

La mission se termine avec une V8 corrigée, vérifiée et sauvegardée.

Ne pas commencer la configuration OVH sans instruction explicite de la direction.

FIN DU CAHIER DES CHARGES.