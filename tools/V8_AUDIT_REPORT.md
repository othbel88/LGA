# V8 — Rapport d'audit indépendant (01/12/2026)

> Export du rapport d'audit remis à la direction, **avant** le lot correctif. Il décrit l'état des branches
> `redesign-grand-alcazar-v2` (`e1b68ea`) et `preview-recette-v8` (`6291e59`) ; il n'est pas mis à jour au fil des
> corrections (voir `V8_CORRECTIONS_PROGRESS.md`). Le dépôt étant public, quelques détails de sécurité et de
> paramétrage externe sont abrégés ici ; la version complète reste dans l'espace de travail de la direction.


## A. Résumé exécutif

**La V8 est une base haut de gamme réussie, mais elle n'est pas prête à être mise en production : cinq anomalies bloquantes doivent d'abord être corrigées.** La plupart paraissent peu coûteuses. Deux d'entre elles (polices et redirections) ne se voient pas sur la prévisualisation et n'apparaîtraient qu'après installation sur le serveur ou bascule du domaine.

| Priorité | Nombre | Signification |
| --- | --- | --- |
| P0 | 5 | Bloque le lancement |
| P1 | 21 | À corriger avant la production |
| P2 | 24 | Amélioration significative |
| P3 | 10 | Facultatif |

### Les cinq blocages

1. Les polices Cormorant Garamond et DM Sans ne se chargent jamais avec la configuration serveur prévue (P0-01).
2. Le menu, le logo et le bouton de réservation sont invisibles en haut de 99 pages sur 279 (P0-02).
3. La version chinoise est déformée sur mobile, avec le bouton de menu hors écran (P0-03).
4. Le menu Table d'hôtes est affiché à 480 MAD sur l'accueil et une ancienne page, contre 495 MAD au restaurant et dans les CGV (P0-04).
5. 102 anciennes adresses Wix testées sur 174 aboutiraient à une erreur 404 (P0-05).

### Principales forces

- Identité visuelle cohérente, élégante et fidèle au riad ; photographies fortes ; accueil convaincant.
- Fiches chambres claires, avec capacités concordantes entre le site et HotelRunner.
- Neuf langues réellement construites ; les textes longs examinés par sondage sont fluides.
- Aucun traceur publicitaire ni cookie avant le choix du visiteur.
- Reconstruction complète du site réussie à partir des seules sources GitHub.

### Principales faiblesses

- Des blocs hérités de Wix subsistent et créent des contradictions de prix et de durées, des textes en anglais ou en français et des formulations erronées.
- Défauts d'affichage sur plusieurs gabarits, langues et largeurs d'écran.
- Formulaires, gestionnaire de cookies et mesure marketing à fiabiliser.
- Photographies trop lourdes sur certaines pages.
- Générateur fragile, qui dépend encore de pages Wix aspirées et de remplacements de texte.

### Recommandation générale

Ne pas basculer le domaine en l'état. Corriger les P0 et les P1 sur la branche de développement, installer sur une préproduction OVHcloud, exécuter les tests de la section G, puis seulement changer les DNS. Une refonte graphique n'est pas nécessaire. Conformément au cahier des charges, aucune correction n'a été réalisée.

## B. Évaluation par domaine

Les notes sont des appréciations d'audit sur l'état actuel de la V8, et non des mesures scientifiques.

| Domaine | Note | Justification |
| --- | --- | --- |
| Design | 7/10 | Palette, typographies prévues et photographies cohérentes. Pénalisé par l'en-tête invisible, les polices absentes en production et quelques mises en page inégales (avis, galerie, restaurant). |
| UX/UI | 6/10 | Parcours lisibles et changement de langue qui conserve la page. Navigation invisible sur de nombreuses pages, répétitions et ancienne page de prestations encore accessible. |
| Mobile | 6/10 | La majorité des pages tient à 390 px ; 28 débordent, surtout en chinois et sur Expériences. |
| Photographie | 7,5/10 | Matière de grande qualité, 14 couvertures cohérentes. Quatre doublons visibles et fichiers lourds. |
| Qualité éditoriale | 6,5/10 | Récit et textes commerciaux soignés. Contradictions de prix et de durées, affirmation inexacte sur les suites. |
| Multilingue | 5,5/10 | Structure complète en neuf langues. Défauts concentrés dans les boutons, formulaires, cartes héritées et métadonnées, très visibles pour un client étranger. |
| SEO | 6/10 | Bonnes bases (hreflang, canonicals, sitemap, noindex de prévisualisation). Redirections absentes, titres non traduits, adresses canoniques différentes des adresses servies. |
| Performance | 6/10 | Très bons scores en laboratoire sur accueil et contact ; affichage principal lent sur chambre, restaurant, expériences et histoire en mobile. |
| Accessibilité | 5/10 | Alternatives textuelles et menu corrects. Gestionnaire de cookies et formulaires insuffisants au clavier et au lecteur d'écran. |
| Conversion | 6,5/10 | CTA, WhatsApp, privilèges et garantie tarifaire bien présents. Contradictions, en-tête invisible et réglages HotelRunner affaiblissent la confiance. |
| Fonctionnalités | 6/10 | Menus, galeries, lightbox et liens internes fonctionnent. Formulaire de contact incomplet ; envoi réel non testé. |
| Sécurité | 7/10 | Bons contrôles côté serveur, aucun secret détecté. Politique de sécurité à adapter, stockage des inscriptions à revoir, dépôt public. |
| Architecture | 4,5/10 | Reconstructible, mais fondée sur des pages Wix aspirées, de multiples sources de vérité et des correctifs par remplacement de texte. |
| Maintenabilité | 4/10 | Une modification de prix ou de durée peut laisser des copies obsolètes ailleurs ; code et fichiers morts. |

## C. Registre des anomalies

Le registre compte 60 anomalies ou points à confirmer ; le préfixe de l'identifiant donne la priorité. Effort estimé : XS (moins d'une heure), S (une demi-journée au plus), M (un à deux jours), L (davantage). « 9 L » désigne les neuf langues. Sauf mention contraire, les tests portent sur le build de production reconstruit, servi localement par Apache et PHP.

### P0 — Bloquant

| ID | Domaine | Lieu et langues | Constat et preuve | Impact | Recommandation | Effort |
| --- | --- | --- | --- | --- | --- | --- |
| P0-01 | Performance, design | Toutes les pages, 9 L ; `build.py` (head), `.htaccess` | La politique de sécurité (CSP) bloque l'attribut `onload` qui active la feuille Google Fonts. Dans Chrome, le lien reste en « preload » sur l'accueil, Contact et Restaurant arabe ; il s'applique sans l'en-tête CSP. Invisible sur la prévisualisation. | Polices de marque remplacées par des polices système | Héberger les polices sur le site (`@font-face`), ou charger la feuille sans script en ligne. Vérifier en préproduction. | S |
| P0-02 | UX | 99 pages : 11 gabarits × 9 L (liste des chambres, restaurant, bien-être, expériences, offres, galerie, carnet, 4 pages légales) | En-tête blanc transparent sur un bandeau ivoire ou sable tant qu'on n'a pas défilé : logo, menu, langue, Réserver et icône mobile invisibles. Captures desktop et mobile ; présent aussi sur la prévisualisation. | Navigation et réservation perçues comme absentes | En-tête plein, ou texte foncé, dès que le bandeau est clair (`main.js`, `style.css`). | S |
| P0-03 | Mobile | ZH, majorité des pages ; `style.css` (`word-break: keep-all`) | À 390 px, mise en page de 675 px sur l'accueil et 714 px sur les offres ; bouton de menu à x = 659, hors écran. Chambre Saphir 581 px, CGV 554 px. | Version chinoise difficilement utilisable sur téléphone | Retirer `keep-all` pour le chinois, puis retester toutes les pages ZH. | S |
| P0-04 | Contenu | Accueil et `/book-online`, 9 L (18 pages) | Table d'hôtes à 480 MAD, contre 495 MAD sur Restaurant et dans les CGV. | Prix contradictoire, litige possible à l'addition | Confirmer le prix, puis le tirer d'une source unique. | S |
| P0-05 | SEO | `.htaccess` ; adresses du site Wix | Sur 174 anciennes adresses testées, 72 répondent et 102 renvoient 404 (voir annexe). | Perte de positions et de liens à la bascule | Mettre en place les redirections 301 de l'annexe, complétées par un export Search Console. | M |

### P1 — Avant la mise en production

| ID | Domaine | Lieu et langues | Constat et preuve | Impact | Recommandation | Effort |
| --- | --- | --- | --- | --- | --- | --- |
| P1-01 | Contenu | Accueil, `/book-online`, 9 L | Page héritée indexable, liée depuis l'accueil et Bien-être. Durées différentes d'Expériences et des CGV : médina 3 h / 6 h contre 2–3 h / 4–6 h, remparts 2 h contre 2–3 h, cuisine 2 h contre 3–4 h. Groupe « jusqu'à 8 » contre 1–9. Guides en portugais annoncés seulement ici. Cartes massage sans « résidents uniquement ». | Informations contradictoires | Supprimer la page (avec redirection) et générer les cartes de l'accueil depuis les données actuelles. Confirmer 8 ou 9 personnes et les langues des guides. | M |
| P1-02 | Multilingue | Accueil, ES IT DE AR ZH KO RU | Carrousel des suites en anglais ; libellés génériques (« Premium Suite », répété) sans correspondance avec les 14 chambres ; liens vers la liste seulement. En FR, mêmes libellés génériques. | Rupture de qualité dès l'accueil | Reconstruire le carrousel à partir des données des chambres. | M |
| P1-03 | Multilingue | Formulaires et newsletter | ZH : caractères traditionnels (名字, 發送, 聯繫我們) et bouton « 寄存器 » (registre matériel). RU « Отправлять », « регистр » ; AR « يسجل » ; ES « enviar a » ; IT « Mandare » ; DE tutoiement. KO : « Envoyer », « S'inscrire », « Merci pour votre intérêt ! » en français. | Impression de traduction automatique | Corriger le dictionnaire des formulaires ; relecture native. | S |
| P1-04 | Multilingue | Boutons des offres, RU AR KO | RU « Составить мой побег » et AR « تصميم هروبي » évoquent une évasion ou une fuite ; KO laisse « escapade » non traduit. | Contresens sur un bouton commercial | Remplacer par une formule de séjour ou d'échappée ; validation native. | XS |
| P1-05 | Multilingue | Chambres, accueil, services, cartes de réservation | « Chambre Grenadine / Lotus / Lilas » en français dans 8 L ; « Table d'hôtes de spécialités maison » non traduit ; légendes françaises sur Services ; cartes « Massage » non traduites, une seule carte en FR et EN, deux dans les sept autres langues, avec « Massage 1 h » non traduit (constaté en ES et ZH). | Texte résiduel visible | Traduire et unifier les cartes. | S |
| P1-06 | SEO, multilingue | `<title>` et métadonnées | Titres d'accueil en français en DE, AR, ZH et KO (« Accueil… »), DE « Notre Histoire ». Description et Open Graph de Contact ZH cassés par une balise `<bdi>`. | Résultats de recherche peu crédibles | Traduire les titres ; interdire le HTML dans les attributs. | S |
| P1-07 | Contenu | Accueil et liste des chambres | « Onze suites accueillent jusqu'à 4 personnes, avec salon privé et coin thé » : Violette 2 personnes (12 m²), Ambre et Turquoise 3. « Deux petites chambres single » alors que Lotus accueille 2 personnes. | Promesse inexacte | Réécrire à partir des fiches. | XS |
| P1-08 | Non-régression | CGV, 9 L ; `cgv_data.py` | L'article 30 cite le circuit désert et renvoie aux articles « 37 et 38 » alors que le 37 est absent en production ; l'article 26 mentionne les circuits ; la numérotation saute de 36 à 38. | Clause erronée, contraire à l'exclusion demandée | Conditionner ces phrases à `DESERT_CIRCUIT_PUBLISHED` et gérer la numérotation. | S |
| P1-09 | Responsive | Expériences, offres DE, autres | 28 pages sur 279 débordent à 390 px (dont les pages ZH de P0-03). Sur ordinateur, la troisième carte d'Expériences est coupée : 1 307 à 1 405 px pour un écran de 1 280 px dans 7 L, aussi à 1 024 px. | Prix et contenus coupés | Autoriser le retour à la ligne des prix (`.exp-price`) et la césure des mots longs. | S |
| P1-10 | UI | Pied de page, DE et RU | Colonne newsletter réduite à 16–41 px à 1 280 px (FR : 172 px). | Inscription inutilisable | Revoir la grille du pied de page. | XS |
| P1-11 | Fonctionnalités | `api/contact.php` | Le champ catégorie est ignoré : l'objet choisi, dont la demande d'alignement tarifaire, n'arrive pas dans l'e-mail. | Demandes mal triées ou mal traitées | Inclure la catégorie dans l'objet et le corps. | XS |
| P1-12 | Accessibilité | Contact et formulaires | Champs identifiés par leur seul texte indicatif, liste déroulante sans nom, aucune erreur visible. | Saisie difficile, abandons | Libellés visibles et messages d'erreur annoncés. | S |
| P1-13 | Accessibilité, cookies | Gestionnaire, toutes pages | Quatre cases sans nom ; focus non placé dans la fenêtre ; Échap inactif ; fermeture par la croix sans choix enregistré ; 9 arrêts de tabulation invisibles quand il est fermé. | Choix de consentement peu accessible | Nommer les cases, gérer le focus, masquer réellement les éléments fermés. | S |
| P1-14 | Marketing | `main.js` | « Clic Réserver » compte 72 liens WhatsApp et ignore 279 liens HotelRunner ; l'événement WhatsApp manque plusieurs styles de liens ; catégories traduites. | Mesure faussée dès l'activation | Marquer les liens par destination avec des identifiants stables. | S |
| P1-15 | Sécurité, marketing | `.htaccess` | La CSP n'autorise pas Google Tag Manager, Analytics, Meta, Turnstile ni Brevo ; autorisations Tripadvisor inutiles. | Outils bloqués après consentement | Ajuster la CSP au moment de chaque activation. | S |
| P1-16 | SEO | Canonical, hreflang, sitemap, liens | Adresses publiées sans barre finale, mais le serveur redirige (301) vers la version avec barre. | Signaux contradictoires, redirections en chaîne | Choisir une seule forme partout. | S |
| P1-17 | Hébergement | `.htaccess` | Redirection HTTPS déjà active alors que la documentation la prévoit plus tard (bloquerait une adresse temporaire sans certificat) ; aucune règle www. | Préproduction inaccessible, doublon de domaine | Régler HTTPS et www selon l'environnement. | XS |
| P1-18 | Performance | Photos des chambres, Histoire | Chambre Moulay Driss en mobile : affichage principal à 22,9 s (laboratoire), image de 936 Ko ; 47 photos de chambres dépassent 500 Ko ; Histoire pèse 14,5 Mo sur ordinateur. | Abandons sur réseau mobile | Recompresser (qualité 80, WebP), servir des tailles adaptées, charger en différé. | M |
| P1-19 | Conversion (HotelRunner) | Présentation du moteur, FR et EN | « 8 suites, 1 chambre double et 1 chambre single » au lieu de 14 chambres et suites. | Contradiction au moment de réserver | À mettre à jour dans HotelRunner par l'établissement. | XS |
| P1-20 | Contenu (HotelRunner) | Tarifs affichés | Écart à vérifier entre la taxe appliquée par le moteur et les CGV (détail dans la version complète et la liste HotelRunner). | Montant différent possible | Vérifier le paramétrage dans HotelRunner. | XS |
| P1-21 | Contenu, cohérence | Politique de confidentialité et politique de cookies, 9 L | La confidentialité annonce Cloudflare Turnstile « Déjà utilisé » (vérifié dans les 9 L) et une newsletter à double confirmation. Aucun code Turnstile dans le site construit ; subscribe.php enregistre l'adresse sans courriel de confirmation. | Information publiée inexacte | Mettre en place les deux mécanismes avant le lancement, ou les présenter comme prévus. | S à M |

### P2 — Améliorations significatives

| ID | Domaine | Lieu et langues | Constat et preuve | Impact | Recommandation | Effort |
| --- | --- | --- | --- | --- | --- | --- |
| P2-01 | HotelRunner | Onglet « Forfaits & Offres » | Descriptions affichant « null » ; offre « Réservez directement et recevez 5 % » non retrouvée sur les pages du site vérifiées. | Doute sur les avantages réels | Compléter ou retirer ; aligner avec les Privilèges. | XS |
| P2-02 | HotelRunner | Liens depuis les 9 L | Aucun paramètre de langue ; moteur ouvert en anglais au test ; six langues proposées (ni arabe, ni coréen, ni russe). | Rupture de langue | Demander à HotelRunner le paramètre d'URL et les langues disponibles. | S |
| P2-03 | HotelRunner | Noms des chambres | « Suite Saphir - Suite Royale » en français (le site réserve ce titre à Moulay Driss), Grenat « Deluxe » en FR et « Premium » en EN, orthographe « Idriss » contre « Driss ». | Comparaison confuse | Harmoniser noms et catégories. | S |
| P2-04 | Contenu | CGV art. 21, offres | Le transfert offert dépend de la saison, dont aucun calendrier n'a été trouvé sur le site. | Éligibilité invérifiable par le client | Publier les périodes ou indiquer qu'elles sont confirmées sur demande. | XS |
| P2-05 | Multilingue | ZH AR KO IT RU EN ES | Plusieurs transcriptions de la marque ; 费斯 / 非斯 ; 페스 / 페즈 ; italien mêlant tu et Lei ; « La Table » rendu « Стол » et « 餐桌 » ; « الرياض » ambigu (Riyad) ; Fez / Fès ; titre russe sans majuscule. | Perte de raffinement | Glossaire par langue et relecture native. | M |
| P2-06 | SEO | Métadonnées et titres | Titres des chambres identiques dans les 9 L ; descriptions de chambres très courtes ; Galerie et Carnet : description réduite à quelques mots (« Le Riad en images », « Au-delà du Riad ») ; deux H1 sur Restaurant et Avis ; description DE des offres trop longue ; description ZH du restaurant limitée au petit-déjeuner. | Visibilité réduite | Rédiger titres et descriptions par page et langue. | M |
| P2-07 | SEO | Données structurées | `Hotel` minimal sur l'accueil seul ; fil d'Ariane à deux niveaux. `HotelRoom` et `Restaurant` sont présents. | Résultats enrichis limités | Compléter horaires, commodités, hiérarchie des chambres. | S |
| P2-08 | SEO | `robots.txt` | Pas de ligne `Sitemap:`. | Découverte moins directe | L'ajouter. | XS |
| P2-09 | SEO, contenu | `/services`, 9 L | Page orpheline mais présente dans le sitemap ; élément Merzouga (désert) et légendes françaises. | Contenu obsolète indexé | Retirer et rediriger, ou réécrire et relier. | S |
| P2-10 | Contenu | Carnet de Fès | Fiche Merzouga proposant d'organiser un voyage dans le désert ; excursions proposées « en véhicule privé ou en groupe », Chefchaouen sur « une ou deux journées » et nuitée à Akchour, alors qu'Expériences décrit des journées en minivan privé ; deux cartes Meknès/Volubilis proches. | Possible contradiction avec la non-publication du circuit | Décision de la direction. | XS |
| P2-11 | Design | Avis et distinctions | Certificats recadrés et illisibles, légendes collées au titre, titre et boutons répétés, section « Ils ont vécu l'expérience » sans témoignage. | Preuve de confiance affaiblie | Montrer les certificats entiers ; supprimer ou remplir la section avec des avis réels et attribués. | S |
| P2-12 | Réputation | Liens Booking | Ancienne forme d'adresse avec identifiant d'affiliation (paramètre d'affiliation) et langue forcée. | Attribution tierce possible, langue inadaptée | Utiliser l'adresse officielle de la fiche. | XS |
| P2-13 | Photographie | Grenadine, Diamant, Émeraude, Moulay Driss | Photos 1 et 3 visuellement identiques. | Galerie répétitive | Retirer le doublon, sans changer la couverture. | XS |
| P2-14 | Performance | Images | Sur les fiches : 80 images sur 136 sans variantes, 57 dimensions déclarées inexactes ; 639 balises sans largeur ou hauteur sur le site. | Poids et stabilité d'affichage | Générer dimensions et variantes automatiquement. | S |
| P2-15 | Performance | `.htaccess`, CSS | Ni durée de cache ni compression configurées ; CSS bloquant ; images principales lentes (Restaurant 4,4 s, Expériences 6,5 s, Histoire 6,3 s en mobile, laboratoire). | Visites répétées lentes | Ajouter cache et compression ; précharger l'image principale. | S |
| P2-16 | Fonctionnalités | Contact | Nom vide accepté, bouton non désactivé, repli par e-mail perdant nom et téléphone, pas de champs dates ni voyageurs. | Demandes incomplètes ou en double | Valider, verrouiller l'envoi, ajouter les champs utiles. | S |
| P2-17 | Sécurité | Inscription à la newsletter | Stockage et confirmation des inscriptions à revoir (détail dans la version complète). | Protection des données | Aucun stockage dans un dossier public ; Brevo avec double confirmation. | S |
| P2-18 | Accessibilité | Fenêtre de demande de prestation | Focus non déplacé ; date manquante signalée par un contour rouge sans texte. | Blocage au clavier | Gérer le focus, ajouter un message. | S |
| P2-19 | Accessibilité | Plusieurs pages | Contraste 4,4:1 sur du texte de 12 px (or foncé sur sable) ; liens de galerie sans nom ; libellé du bouton de langue différent du texte ; tableau CGV non défilable au clavier ; lien d'évitement « ⇩ » ; ordre des titres. | Lecture et navigation gênées | Corrections ciblées sans changer la palette de base. | S |
| P2-20 | Accessibilité | Lightbox, accueil | Focus non retenu dans la lightbox ; diaporama automatique sans pause, actif malgré la réduction des animations. | Gêne pour certains visiteurs | Retenir le focus ; respecter le réglage et ajouter une pause. | S |
| P2-21 | UX | Adresse inexistante | Pas de page 404 personnalisée. | Impasse | Créer une page 404 multilingue avec liens utiles. | S |
| P2-22 | Sécurité | GitHub `othbel88/LGA` | Dépôt public : sources, notes internes et circuit non publié consultables. | Confidentialité | Passer en privé et choisir une autre prévisualisation protégée (RawGitHack exige un dépôt public). | S |
| P2-23 | Architecture | `tools/build-sources` | Le générateur lit des pages Wix aspirées et corrige le HTML par remplacements ; plusieurs sources pour un même prix (cause de P0-04, P1-01, P1-02, P1-05). | Régressions probables | Migrer vers des données structurées uniques et des gabarits. | L |
| P2-24 | Contenu | Suite Ambre | Aucune surface indiquée, contrairement aux autres fiches vérifiées. | Comparaison incomplète | Ajouter la surface exacte. | XS |

### P3 — Facultatif

| ID | Domaine | Lieu et langues | Constat et preuve | Impact | Recommandation | Effort |
| --- | --- | --- | --- | --- | --- | --- |
| P3-01 | Photographie | `assets` | 36 fichiers non référencés (12 Mo), dont visuel Covid-19, menu 2022, distinction 2020 et photos restaurant écartées. Aucune copie exacte des 73 photos de chambres retirées n'a été trouvée, mais d'anciennes photos héritées de Wix restent affichées sur l'accueil et la galerie. | Fichiers anciens accessibles | Les exclure du build, en les gardant dans les sources. | XS |
| P3-02 | Code | JS, CSS, sources | `js/account.js`, fichiers `embeds`, ancien espace compte, copies leurres de CSS/JS, 42 classes CSS non retrouvées (dont celles du désert). | Maintenance alourdie | Nettoyer après vérification. | S |
| P3-03 | Design | Galerie, restaurant, histoire, cartes | Dernières photos de table en pleine largeur ; image en arche surdimensionnée ; même photo de tannerie sur plusieurs en-têtes ; récit répété sur Histoire ; alignement des cartes « Découvrez aussi » ; carte Chefchaouen sans image (choix assumé faute de photo réelle) ; noms d'offres proches. Appréciations visuelles. | Finition | Ajuster au fil de l'eau. | M |
| P3-04 | UX | Sélecteur de langue | Drapeaux saoudien pour l'arabe et américain pour l'anglais. | Association nationale discutable | Afficher les noms des langues. | XS |
| P3-05 | Multilingue | Pages légales, ZH | Dates en français ; note « 9,1 » avec virgule en chinois. | Détail | Localiser dates et nombres. | XS |
| P3-06 | Documentation | Build, `FINAL_V8_PROGRESS.md` | Noms d'images variables d'une reconstruction à l'autre ; le décompte 153/162 omet les 126 fiches chambres. | Suivi imprécis | Noms stables ; corriger le décompte. | S |
| P3-07 | HotelRunner | Tarifs | Deux tarifs flexibles au prix identique sous des noms différents. | Choix confus | N'en garder qu'un. | XS |
| P3-08 | Accessibilité | Cookies, retour | Zones cliquables de 22 px et 17 px de haut. | Clic imprécis | Agrandir. | XS |
| P3-09 | SEO local | Pied de page, Contact | Format d'adresse et de téléphone variable ; nom « The Grand Alcazar - Riad » en anglais. | Cohérence des coordonnées | Adopter une forme unique, identique à la fiche Google. | XS |
| P3-10 | Réputation | Histoire, presse | Article « Le Temps », 20 novembre 2020, cité sans lien ; référence non vérifiée. | Preuve incomplète | Ajouter le lien. | XS |

## D. Priorités

**Les cinq P0 se traitent en premier, et six décisions de la direction sont attendues, dont une conditionne P0-04.** Les P1 conditionnent la mise en production. Les P2 et P3 peuvent suivre le lancement.

| Niveau | Critère | Identifiants |
| --- | --- | --- |
| P0 | Empêche le lancement ou présente un risque technique majeur | P0-01 à P0-05 |
| P1 | À corriger avant la production | P1-01 à P1-21 |
| P2 | Significatif, non bloquant | P2-01 à P2-24 |
| P3 | Facultatif | P3-01 à P3-10 |

Les six points relevant d'HotelRunner (P1-19, P1-20, P2-01 à P2-03, P3-07) ne viennent pas du code du site. Les deux P1 peuvent être traités dès maintenant par l'établissement.

### Décisions attendues de la direction

| Question | Anomalies liées |
| --- | --- |
| Prix exact de la Table d'hôtes : 495 MAD partout ? | P0-04 |
| Visites guidées : 8 ou 9 personnes au maximum ? Quelles langues de guide, dont le portugais ? | P1-01 |
| Turnstile et double confirmation : les installer avant le lancement, ou corriger la politique ? | P1-21 |
| Conserver ou retirer la fiche Merzouga du Carnet de Fès ? | P2-10, P2-09 |
| Publier les dates des saisons haute, moyenne et basse ? | P2-04 |
| Passer le dépôt GitHub en privé, avec une autre solution de prévisualisation ? | P2-22 |

Deux informations restent à fournir : la surface de la suite Ambre (P2-24) et la confirmation du montant de la taxe appliqué par HotelRunner (P1-20).

## E. Éléments à préserver

**L'identité, la photographie et les règles commerciales actuelles sont solides : les corrections ne doivent pas les remettre en cause.**

| Élément | Constat |
| --- | --- |
| Identité visuelle | Couleurs #2E45AE, #131B3B, #FAF6EC, #F1E7D4 et #B49A69, Cormorant Garamond et DM Sans, logo, typographie du menu mobile, signatures « L'âme de Fès. L'art de recevoir. » et « The soul of Fez. The art of hospitality. » |
| Accueil | Photographie principale forte, première impression convaincante |
| Chambres | 14 fiches avec encadré de caractéristiques lisible ; 14 couvertures validées le 1er décembre 2026, à ne changer que pour une raison importante |
| Photographie | Ensemble chaleureux et cohérent ; deux photos de hammam validées ; aucune image fictive pour Chefchaouen |
| Cohérence multilingue | Prix, surfaces, capacités et pourcentages concordants dans la comparaison automatisée des 9 L, hors cartes héritées signalées |
| CGV | Version au 1er décembre 2026 : tarifs flexibles et non remboursables, horaires, enfants, taxe, prestations |
| Réputation | Quatre plateformes datées (839 avis, présentés comme « plus de 800 ») et trois distinctions 2026 |
| Consentement | Refus par défaut ; aucun cookie ni stockage avant le choix ; choix enregistré |
| Appels externes avant choix | Limités à Google Fonts sur toutes les pages et à la carte Google sur Contact |
| Réservation | HotelRunner seul moteur et seule source de prix ; conditions d'annulation concordantes avec les CGV |
| Technique | Aucun lien interne cassé ni ancre manquante ; hreflang réciproques et x-default ; préfixes de langue identiques au site actuel ; arabe en lecture droite à gauche |
| Formulaires | Refus des origines non autorisées, piège anti-robot, limite de 5 envois par heure, neutralisation des formules dans le fichier d'abonnés |

### Contrôle de non-régression

| Contenu | Résultat |
| --- | --- |
| 14 chambres et suites ; Grenat et Grenadine communicantes | Présentes |
| Saveurs de Fès ; Menu Découverte (325 MAD) et Table d'Hôtes (495 MAD) | Présents ; écart de prix ailleurs (P0-04) |
| Bien-être réservé aux résidents ; bassin | Présents ; mention absente des cartes héritées (P1-01) |
| Visites, remparts, ateliers cuisine et zellige, 3 excursions, transferts | Présents ; durées divergentes ailleurs (P1-01) |
| 4 offres sur devis et 9 Privilèges Alcazar | Présents |
| Séjour minimum | Aucun hors condition de 3 nuits pour le transfert offert, dans les pages contrôlées |
| Circuit désert exclu de la production | Pages, liens, sitemap, formulaires, scripts et images absents ; mentions textuelles restantes (P1-08, P2-09, P2-10) |

## F. Recommandations stratégiques

**La priorité n'est pas d'ajouter des fonctions, mais de rendre exact et fluide ce qui existe, puis de rapprocher le visiteur de la réservation.**

| Axe | Recommandation |
| --- | --- |
| Positionnement haut de gamme | Fiabiliser typographie, traductions et prix avant tout. Supprimer les blocs hérités de Wix. Moins de répétitions sur Histoire et Avis. |
| Expérience client | Donner à chaque chambre un court récit et ce qui la distingue (lumière, étage, vue, usage idéal), uniquement avec des informations confirmées. Ajouter un témoignage réel et attribué sur les pages clés. |
| Réservations directes | Proposer un choix de dates qui transmet la recherche à HotelRunner, si HotelRunner le permet. Montrer plus tôt les avantages du direct. Garder des boutons distincts pour chambre, table et bien-être. |
| Prix | N'afficher un « à partir de » pour les chambres que s'il vient de HotelRunner et reste à jour. |
| SEO international et local | Redirections, titres par langue, adresses canoniques unifiées, données `Hotel` complètes, coordonnées identiques à la fiche Google. Après bascule, suivre Search Console langue par langue. |
| Performance | Polices hébergées sur le site, images recompressées et adaptées, cache et compression, puis mesures sur données réelles de visiteurs. |
| Maintenabilité | Une seule source par information (prix, durée, capacité, coordonnées), des gabarits sans pages Wix, des contrôles automatiques à chaque build : prix contradictoires, débordements, langues résiduelles, exclusion du désert. |

### Comparaison avec six sites

Les neuf langues du Grand Alcazar sont un net avantage : les sites comparables consultés où l'offre linguistique a été relevée en proposaient deux. Examen le 1er décembre 2026, limité aux pages d'accueil (et une fiche chambre pour Karawan).

| Site | Ce qui a été observé | Idée à adapter, sans copier |
| --- | --- | --- |
| [Riad Fès](https://riadfes.com/fr/) | Relais & Châteaux et Michelin 2025 mis en avant, bloc d'avantages du direct, boutons distincts séjour, table et spa ; fenêtre promotionnelle et bandeau cumulés | Boutons distincts ; éviter d'empiler les fenêtres |
| [Palais Amani, Fès](https://www.palaisamani.com/en/palais-amani-luxury-riad-in-fez/) | Maison familiale de 21 chambres, vidéo d'accueil, moteur HotelRunner, expériences détaillées, engagement local | Récit des expériences et des personnes qui les portent |
| [Karawan Riad, Fès](https://karawanriad.com/fr/) | Dates et voyageurs dès l'accueil, distinction Michelin ; [fiche chambre](https://karawanriad.com/fr/themo_room/suite-zephyr) avec prix d'appel, récit, équipements et témoignage | Fiche chambre plus incarnée |
| [El Fenn, Marrakech](https://el-fenn.com/) | 41 chambres, photographie affirmée, disponibilité intégrée, prix « From » par catégorie, art et décoration racontés | Raconter l'artisanat de la maison |
| [Riad Kniza, Marrakech](https://riadkniza.com/) | Photo immersive et récit patrimonial ; offre « secrète » ; navigation peu visible | Héritage mis en scène, sans sacrifier le menu |
| [Corral del Rey, Séville](https://www.corraldelrey.com/) | 17 chambres, sélecteur de dates avec meilleur tarif annoncé, menu court, citation de presse, expériences choisies | Menu resserré et sélection d'expériences |

Le site Wix actuel du riad annonce encore « 12 Suites and Rooms » dans sa description, alors que la V8 en présente 14 ; le texte de HotelRunner doit être actualisé en même temps (P1-19).

## G. Plan d'action par lots

**Les corrections se font sur la branche de développement, puis les tests propres au serveur s'exécutent sur une préproduction OVHcloud avant tout changement de DNS.** Aucun lot ne doit commencer avant la validation de ce rapport par la direction.

### Corrections immédiates

| Lot | Contenu | Anomalies | Terminé quand |
| --- | --- | --- | --- |
| 0. Décisions | Prix, groupes et guides, Turnstile et newsletter, Merzouga, saisons, dépôt | Voir section D | Réponses écrites de la direction |
| 1. Blocages | Polices, en-tête, chinois mobile, prix, redirections préparées | P0-01 à P0-05 | Chaque test d'origine repasse avec succès |
| 2. Contenu et langues | Blocs Wix, carrousel, formulaires, boutons, titres, CGV, glossaires | P1-01 à P1-08 ; P2-04, P2-05, P2-10, P2-24 ; P3-05 | Aucun prix ni durée contradictoire ; relecture native des termes corrigés |
| 3. Affichage et accessibilité | Débordements, pied de page, formulaires, cookies, clavier, 404, design | P1-09, P1-10, P1-12, P1-13 ; P2-11, P2-18 à P2-21 ; P3-03, P3-04, P3-08 | Aucun débordement ; parcours complet au clavier |
| 4. Formulaires, mesure, sécurité | Catégorie, politiques, événements, CSP, abonnés, dépôt | P1-11, P1-14, P1-15, P1-21 ; P2-16, P2-17, P2-22 | Demande complète reçue en test ; événements exacts |
| 5. Performance et photos | Compression, variantes, doublons, cache, fichiers inutiles | P1-18 ; P2-13 à P2-15 ; P3-01 | Nouvelles mesures sur les 7 pages, comparées à l'annexe |
| 6. SEO et réputation | Barre finale, métadonnées, données structurées, robots, services, liens d'avis | P1-16 ; P2-06 à P2-09, P2-12 ; P3-09, P3-10 | Sitemap, canonical et réponses serveur concordants |
| 7. HotelRunner, en parallèle | Présentation, taxe, offres, langue, noms, tarifs | P1-19, P1-20 ; P2-01 à P2-03 ; P3-07 | Contrôle visuel dans le moteur, sans réservation |

### Tests à réaliser sur la préproduction OVHcloud (lot 8)

- [ ] Régler HTTPS et www pour l'adresse temporaire (P1-17), avec la préproduction en noindex et protégée.
- [ ] Vérifier le chargement des polices avec les en-têtes réellement servis.
- [ ] Rejouer les 174 anciennes adresses, les barres finales, la page 404, le cache et la compression.
- [ ] Envoyer de vrais messages vers une boîte de test : formulaires, newsletter, délivrabilité, SPF et DKIM.
- [ ] Vérifier les droits d'écriture, la limite d'envois et le refus d'accès aux fichiers privés.
- [ ] Tester Safari sur iPhone et Mac, Chrome Android, Firefox et Edge sur de vrais appareils.
- [ ] Faire un passage avec lecteur d'écran sur les parcours réservation, contact et cookies.
- [ ] Activer les outils de mesure en mode test, avec les vrais identifiants, après consentement seulement.
- [ ] Contrôler les liens HotelRunner et leur langue, sans réservation ni paiement.
- [ ] Mesurer les performances à travers le réseau.

### Bascule et suites

1. Sauvegarder le site Wix et l'inventaire de ses adresses, puis exporter les pages indexées depuis Search Console.
2. Changer les DNS sans modifier les enregistrements de messagerie, en gardant la possibilité de revenir en arrière.
3. Le jour même, vérifier redirections, robots.txt, absence de noindex en production, sitemap, formulaires et HotelRunner.
4. Suivre Search Console et les erreurs 404 les premières semaines, puis les données réelles de performance.
5. Planifier la refonte du générateur et le nettoyage (lot 9 : P2-23, P3-02, P3-06).

## H. Limites de l'audit

**L'audit repose sur un build local et sur des tests en navigateur Chromium : il ne remplace ni la préproduction OVHcloud, ni les appareils réels, ni une relecture par des locuteurs natifs.** Références examinées le 1er décembre 2026 : branche `redesign-grand-alcazar-v2` (`e1b68ea`) et `preview-recette-v8` (`6291e59`). Aucun fichier, branche, compte ou service n'a été modifié. Aucune réservation, aucun paiement ni aucune demande réelle n'a été envoyé.

| Domaine | Ce qui a été testé | Ce qui reste non vérifié |
| --- | --- | --- |
| Reconstruction | Build depuis GitHub, identique aux deux branches hors horodatages d'images | Reconstruction sur une autre machine ou chez OVHcloud |
| Affichage | Chrome sans interface, tailles émulées de 320 à 2 560 px (302 combinaisons) ; débordements recherchés sur 279 pages à 390 px | Safari, Firefox, Edge et appareils réels : comportement seulement estimé |
| Design | Captures d'un échantillon de pages, avec polices de substitution en local | Rendu final de toutes les pages avec les polices de marque |
| Accessibilité | axe sur 22 pages en deux largeurs, scores Lighthouse, essais au clavier | Lecteur d'écran ; aucune conformité n'est affirmée |
| Performance | Lighthouse 13.6.0, serveur Apache local, un passage, polices et carte bloquées, bandeau cookies affiché | Réseau réel, serveur OVHcloud, données de visiteurs (CrUX) |
| Langues | Comparaison automatisée des données sur 9 L, lecture par sondage | Relecture intégrale et validation par des natifs |
| Formulaires | PHP local avec faux serveur de courrier | Réception réelle des e-mails, SPF, comportement chez OVHcloud |
| HotelRunner | Consultation du moteur (présentation, chambres, tarifs, onglet offres) | Calendrier et séjour minimum, détail des offres, paramètre de langue (essai non concluant), parcours de paiement |
| Réputation | Contenu publié sur le site et forme des liens | Notes, volumes, distinctions et article de presse non recontrôlés à la source |
| Site actuel | Inventaire des adresses et métadonnées relevées sur le Web | Rendu complet (contenu non affiché dans le navigateur intégré) ; Search Console |
| Prévisualisation | Accueil ouvert via RawGitHack, après une page intermédiaire de l'hébergeur | Autres pages à distance ; ni `.htaccess` ni PHP sur cet hébergement |
| Comptes externes | Aucun accès | Fiche Google, Analytics, extranets des plateformes |

**Obstacles rencontrés.** L'environnement de test ne pouvait pas joindre les sites externes en ligne de commande ; les consultations ont passé par les outils web et un navigateur. La prévisualisation masque les anomalies liées au serveur, notamment P0-01 et P0-05. Les procédures de sauvegarde et les scripts de synchronisation n'ont pas été évalués en détail.

## Annexe 1. Mesures de performance en laboratoire

Les bonnes pratiques obtiennent 92/100 et le SEO Lighthouse 100/100 sur les 14 mesures ; ce score SEO ne couvre ni les redirections ni les traductions. FCP, LCP et SI sont en secondes.

| Page et format | Perf. | Access. | FCP | LCP | CLS | TBT (ms) | SI | Requêtes | Poids (Ko) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Accueil mobile | 100 | 95 | 1,4 | 1,4 | 0 | 6 | 1,4 | 33 | 5 102 |
| Accueil ordinateur | 100 | 95 | 0,4 | 0,4 | 0 | 0 | 0,5 | 33 | 5 102 |
| Liste des chambres mobile | 100 | 91 | 1,4 | 1,4 | 0 | 0 | 1,5 | 27 | 838 |
| Liste des chambres ordinateur | 98 | 91 | 0,4 | 1,1 | 0 | 0 | 0,4 | 35 | 1 082 |
| Moulay Driss mobile | 75 | 92 | 1,4 | 22,9 | 0 | 0 | 1,4 | 30 | 6 543 |
| Moulay Driss ordinateur | 80 | 92 | 0,4 | 3,8 | 0 | 0 | 0,4 | 31 | 6 590 |
| Restaurant mobile | 85 | 91 | 1,4 | 4,4 | 0 | 0 | 1,4 | 23 | 937 |
| Restaurant ordinateur | 100 | 91 | 0,4 | 0,8 | 0 | 0 | 0,4 | 22 | 851 |
| Expériences mobile | 77 | 91 | 1,4 | 6,5 | 0 | 5 | 1,4 | 28 | 3 687 |
| Expériences ordinateur | 98 | 91 | 0,4 | 1,1 | 0 | 0 | 0,4 | 29 | 5 047 |
| Histoire mobile | 77 | 90 | 1,4 | 6,3 | 0 | 20 | 1,4 | 34 | 7 828 |
| Histoire ordinateur | 86 | 90 | 0,4 | 2,6 | 0 | 0 | 0,5 | 44 | 14 503 |
| Contact mobile | 95 | 90 | 1,4 | 2,9 | 0 | 21 | 1,4 | 21 | 359 |
| Contact ordinateur | 100 | 90 | 0,5 | 0,5 | 0 | 0 | 0,5 | 21 | 359 |

Les images forment l'essentiel du poids ; CSS et JavaScript pèsent chacun environ 21 à 25 Ko. Les 313 fichiers du dossier `assets` totalisent 129,3 Mo, dont une vidéo de 14,2 Mo et une photo de patio de 1,47 Mo.

## Annexe 2. Redirections Wix proposées (non activées)

Sur 174 adresses, 72 répondent déjà (directement ou après ajout de la barre finale). Les 102 autres sont couvertes ci-dessous. `{l}` représente la racine française ou le préfixe `/en`, `/es`, `/it`, `/de`, `/ar`, `/zh`, `/ko`, `/ru`. Les adresses accentuées doivent être traitées sous leur forme encodée.

| Ancienne adresse | Nombre | Destination proposée |
| --- | --- | --- |
| `{l}/suites-chambres` | 9 | `{l}/suites-chambres-1/` |
| `{l}/service-page/massage-1-h`, `massage-30-min` | 18 | `{l}/bien-etre/` |
| `{l}/service-page/table-d-hôtes-de-spécialités-maison` | 9 | `{l}/restaurant/` |
| `{l}/service-page/` : deux visites guidées, remparts, cuisine | 36 | `{l}/experiences/` |
| `{l}/fès-gourmet` | 9 | `{l}/restaurant/` |
| `{l}/covid-19` | 9 | `{l}/` |
| `/service-page/massage`, `/en/service-page/massage` | 2 | page Bien-être de la langue |
| `/service-page/visite-guidée-de-la-médina` | 1 | `/experiences/` |
| `/en/accueil` | 1 | `/en/` |
| `/fr`, `/compte`, `/post/covid-19` | 3 | `/` |
| `/zh-cn/suites/rubis-suite-honeymoon-suite` | 1 | `/zh/suites-chambres-1/suite-rubis/` |
| `/it/suites-chambres` | 1 | `/it/suites-chambres-1/` |
| `/pages-sitemap.xml`, `/booking-services-sitemap.xml` | 2 | `/sitemap.xml` |
| `/llms.txt` | 1 | Choix : recréer le fichier ou laisser en 404 |

Cet inventaire n'est probablement pas complet : le robots.txt actuel déclare un plan de site par langue, et des adresses sous `/zh-cn/` sont indexées. Compléter avec Search Console avant la bascule.

### Site actuel et V8 sur le plan SEO

| Élément | Site Wix actuel | V8 |
| --- | --- | --- |
| Langues déclarées | 9 langues et x-default | 9 langues et x-default, réciproques |
| Préfixes d'adresses | `/en/`, `/zh/`, etc. | Conservés |
| Données structurées relevées | `LocalBusiness`, `WebSite` | `Hotel`, `HotelRoom`, `Restaurant`, `BreadcrumbList` |
| Plans de site | Un par langue | Un seul, 234 adresses |
| Fiches par chambre | Pages de liste et au moins une ancienne fiche indexée | 14 fiches × 9 langues |

## Annexe 3. État des fonctionnalités

| Fonction | État | Observation |
| --- | --- | --- |
| Menus, changement de langue, galeries, lightbox, filtres, carrousels | Implémenté et testable | Réserves P0-02, P2-20 |
| Liens HotelRunner, WhatsApp, téléphone, e-mail, réseaux, avis | Implémenté et testable | Liens contrôlés ; aucun message envoyé |
| Formulaire de contact et newsletter (PHP) | Implémenté et testable | Envoi réel à tester ; P1-11, P2-16, P2-17 |
| Fenêtre de demande de prestation | Implémenté et testable | Interface examinée ; P2-18 |
| Anti-spam simple (origine, champ piège, limite d'envois) | Implémenté et testable | Réponses 400, 403, 422 et 429 obtenues selon le cas |
| Bandeau, gestionnaire de cookies, Consent Mode v2 par défaut refusé | Implémenté et testable | P1-13 |
| Événements `dataLayer` | Implémenté et testable | Aucun outil ne les reçoit ; P1-14 |
| Circuit désert | Implémenté mais désactivé | Présent dans les sources et la prévisualisation uniquement |
| Turnstile, Brevo, WhatsApp Business | Documenté seulement | P1-21 pour Turnstile |
| Google Analytics 4, Google Ads, Meta Pixel | À développer | Mécanisme de déblocage prévu ; ni balise ni identifiant |
| Double confirmation et désinscription de la newsletter | À développer | P1-21 |
| Page 404, redirections Wix | À développer | P2-21, P0-05 |

## Annexe 4. Inventaire des pages

Le build de production contient 295 fichiers HTML, parmi 623 fichiers (environ 137 Mo).

| Catégorie | Nombre |
| --- | --- |
| 17 types de pages × 9 langues | 153 |
| 14 fiches chambres × 9 langues | 126 |
| Pages de redirection interne | 9 |
| Fragments de widgets d'avis | 7 |
| Total | 295 |
| Adresses dans le sitemap | 234 |

La prévisualisation compte 304 fichiers HTML, dont les 9 pages du circuit désert.

## Annexe 5. Parcours utilisateur

Les 14 parcours ont une entrée sur le site, mais plusieurs comportent des frictions. Il s'agit d'un examen d'auditeur, sans panel de visiteurs.

| Parcours | Constat | Anomalies |
| --- | --- | --- |
| Découvrir le riad | Accueil et Histoire convaincants ; carrousel et texte des suites à corriger | P1-02, P1-07 |
| Comparer les chambres | Liste et caractéristiques lisibles | P0-02, P2-24 |
| Choisir une chambre | Fiches claires ; photos en double sur quatre chambres | P2-13, P1-18 |
| Atteindre HotelRunner | Liens présents ; rupture de langue et informations divergentes | P1-19, P1-20, P2-02, P2-03 |
| Comprendre les avantages du direct | Privilèges et garantie tarifaire présents | P2-01, P2-04 |
| Consulter restaurant et menus | Menus détaillés ; prix contradictoire ailleurs | P0-04 |
| Demander un soin | Accès direct ; cartes héritées et fenêtre à améliorer | P1-01, P2-18 |
| Choisir une expérience | Contenu riche ; cartes coupées et durées divergentes | P1-09, P1-01 |
| Demander un devis pour une offre | WhatsApp et formulaire proposés ; traductions et catégorie à corriger | P1-04, P1-11 |
| Lire les avis | Quatre plateformes et trois distinctions ; présentation à revoir | P2-11, P2-12 |
| Contacter le riad | Formulaire, WhatsApp, téléphone et e-mail | P1-12, P2-16 |
| Changer de langue | La page courante est conservée | P3-04 |
| Lire les conditions de réservation | CGV détaillées | P1-08, P2-19 |
| Modifier les préférences cookies | Lien en pied de page, choix enregistré | P1-13 |
