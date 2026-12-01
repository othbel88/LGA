# Le Grand Alcazar — Document maître du projet

Dernière mise à jour : 01/12/2026. Ce fichier est le point d'entrée : le lire en premier, puis les documents de la
section 12. Après toute compression de contexte, relire `PROJECT_MASTER.md`, `FINAL_V8_SPECIFICATIONS.md`,
`V8_CORRECTIONS_SPECIFICATIONS.md` et `V8_CORRECTIONS_PROGRESS.md`.

## 1. Présentation

Riad Le Grand Alcazar (société LE GRAND ALCAZAR S.A.R.L.), maison d'hôtes dans la médina de Fès : 14 chambres et
suites, restaurant Saveurs de Fès, hammam, massages, Bassin de fraîcheur, terrasses, expériences. Coordonnées
publiques : 15 Derb El Guebbas, Batha, Fès, 30110, Maroc · +212 662 460 760 · legrandalcazar@gmail.com.

## 2. Objectifs

Nouveau site haut de gamme en neuf langues, orienté réservation directe, destiné à remplacer le site Wix
(https://www.legrandalcazar.com/). Phase en cours : lot correctif de la V8 (pas de V9, pas de refonte) pour la
rendre **prête pour une préproduction OVHcloud**.

## 3. Dépôt et branches

| Élément | Valeur |
| --- | --- |
| Dépôt | `othbel88/LGA` (public à ce jour ; passage en privé reporté après la préproduction protégée) |
| Développement | `redesign-grand-alcazar-v2` : site généré à la racine + `tools/` (sources et suivi) |
| Prévisualisation | `preview-recette-v8` : site généré avec préfixe de chemin, sans `tools/` |
| `main` | **Ne jamais modifier** |
| Aperçu | https://raw.githack.com/othbel88/LGA/preview-recette-v8/index.html |
| Référence avant lot correctif | développement `e1b68ea`, prévisualisation `6291e59` |

Le tag local `v8-pre-audit-corrections` (sur `e1b68ea`) n'a pas pu être publié (refus HTTP 403) ; les commits de
référence ci-dessus font foi. Ne pas réécrire l'historique Git.

## 4. Architecture

Site statique produit par un générateur Python (`tools/build-sources/build/build.py`) ; formulaires en PHP
(`src/api/`) ; consentement géré en JavaScript ; serveur cible Apache (OVHcloud) avec `.htaccess`. Le moteur de
réservation HotelRunner est externe et reste l'unique source des tarifs de chambres. Détail : `build-sources/README`
du dossier `tools/` (`README.md`) et section « Où modifier quoi » ci-dessous.

## 5. Charte (à préserver)

Bleu signature `#2E45AE`, bleu nuit `#131B3B`, ivoire `#FAF6EC`, sable `#F1E7D4`, or antique `#B49A69` ;
Cormorant Garamond et DM Sans ; logo ; typographie du menu mobile ; signatures « L'âme de Fès. L'art de
recevoir. » / “The soul of Fez. The art of hospitality.” ; couvertures des 14 chambres validées le 01/12/2026.
Pas de nouvelle couleur dominante.

## 6. Langues

Français (racine), `/en/ /es/ /it/ /de/ /ar/ /zh/ /ko/ /ru/` ; arabe en écriture droite-gauche. Registres formels.
Ne jamais présenter une traduction comme relue par un natif sans preuve.

## 7. Services et décisions commerciales

Les valeurs de référence (prix, durées, horaires, capacités, taxe, remises) sont définies **une seule fois** dans
`build-sources/build/commercial.py` (introduit par le lot correctif) ; les décisions détaillées figurent dans
`build-sources/COMMERCIAL_SPECIFICATIONS.md` et au §3 de `V8_CORRECTIONS_SPECIFICATIONS.md`, qui prévaut.
Circuit désert : non publié en production (`DESERT_CIRCUIT_PUBLISHED = False`), conservé dans les sources et la
prévisualisation ; l'article éditorial Merzouga du Carnet reste. Calendrier saisonnier non affiché.

## 8. Fonctions actives et prévues

- Actives dans les sources : pages en neuf langues, galeries, formulaires PHP (non testés en réel), gestionnaire de
  consentement, liens HotelRunner et WhatsApp, événements `dataLayer`.
- Prévues, **non activées** : Brevo (The Fez Journal, double confirmation obligatoire), Cloudflare Turnstile,
  Google Analytics 4, Google Ads, Meta Pixel, adresses e-mail professionnelles.

## 9. Hébergement prévu

OVHcloud (offre Startup), e-mail OVH, réception dans Thunderbird, gestion dans Apple Mail, Gmail conservé.
Aucune intervention OVH, DNS, Wix ou HotelRunner sans instruction explicite de la direction.

## 10. Règles de développement

1. Travailler sur les branches autorisées uniquement ; commits intermédiaires.
2. Aucun secret, donnée personnelle ou document confidentiel dans le dépôt public ; conditions des contrats
   agences interdites.
3. Les fichiers de travail restent dans `tools/` (jamais dans le site public ni la prévisualisation).
4. Vérifier le résultat généré et le rendu navigateur, pas seulement le fichier modifié.
5. Aucun envoi, paiement ou réservation réels pendant les tests.
6. Ne pas inventer de prestations, tarifs ou informations.

## 11. Construire, synchroniser, sauvegarder

```
pip install -r tools/build-sources/requirements.txt
cd tools/build-sources/build
python3 build.py ../src <SORTIE_PROD>                 # production
LGA_PREVIEW=1 python3 build.py ../src <SORTIE_PREV>   # prévisualisation
python3 tools/sync_generic.py <SORTIE_PROD> <copie_branche_developpement>
python3 tools/prev.py <SORTIE_PREV> <SORTIE_PREFIXEE> othbel88/LGA/preview-recette-v8
python3 tools/sync_generic.py <SORTIE_PREFIXEE> <copie_branche_previsualisation>
```

Ne jamais passer une copie du dépôt comme sortie de build (le dossier de sortie est effacé). Vérifier
`git status` après synchronisation. Sauvegarde : commit + push des deux branches.

## 12. Documents de référence

| Fichier | Contenu |
| --- | --- |
| `V8_CORRECTIONS_SPECIFICATIONS.md` | Cahier des charges du lot correctif (prévaut) |
| `V8_CORRECTIONS_PROGRESS.md` | État réel des 60 anomalies |
| `V8_AUDIT_REPORT.md` | Audit avant corrections (mesures de référence, limites) |
| `FINAL_V8_SPECIFICATIONS.md`, `FINAL_V8_PROGRESS.md` | Lot de finalisation précédent |
| `build-sources/COMMERCIAL_SPECIFICATIONS.md`, `..._PROGRESS.md` | Lot commercial validé |
| `README.md` | Scripts et reconstruction |

## 13. Contraintes permanentes de ce lot

Ne pas modifier `main`, Wix, DNS, comptes OVHcloud, HotelRunner, visibilité du dépôt ; aucun service payant ;
logo et typographies inchangés ; pas d'audit juridique, fiscal ou administratif ; circuit désert et traceurs réels
non activés ; pas de déploiement OVH.
