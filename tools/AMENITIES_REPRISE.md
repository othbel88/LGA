# Point de reprise — harmonisation exhaustive des Amenities (reporté)

À traiter dans un prochain lot, **une fois le dysfonctionnement de sauvegarde des Amenities HotelRunner résolu** (cahier §7.3 et §9.7).
HotelRunner n'a pas été modifié dans le lot V9 : tout ce qui suit est à reporter dans HotelRunner lors de la reprise du chantier.

## 1. Corrections déjà validées par le propriétaire (appliquées au site, à reporter dans HotelRunner)
Ces informations prévalent sur les anciennes données, les précédents rapports et les informations actuellement enregistrées dans HotelRunner. Elles ne sont plus des décisions en attente.

| Sujet | Règle définitive | Site (lot V9) | HotelRunner |
| --- | --- | --- | --- |
| Téléphone | Retiré de toutes les chambres et suites (14), sans exception. Les coordonnées téléphoniques du Grand Alcazar restent dans Contact, Réservation, Conciergerie. | appliqué (données, fiches 9 langues, JSON-LD, tests) | **à retirer des Amenities des 14 chambres** |
| Suite Violette | coffre-fort : oui ; téléphone, bureau, mini-réfrigérateur, minibar : non | appliqué | à aligner |
| Chambre Grenadine | coffre-fort : oui ; téléphone, bureau, mini-réfrigérateur, minibar : non | appliqué | à aligner |
| Toutes les chambres | non-fumeur et serviettes de toilette | appliqué (incohérence Lotus corrigée) | à aligner |
| Climatisation / chauffage | un seul intitulé « Climatisation et chauffage individuels » (réglage individuel, pas de chauffage central) | appliqué | à regrouper |
| Peignoirs | uniquement Suite royale Moulay Driss, mis gracieusement à disposition pendant le séjour (propriété du Grand Alcazar, jamais un cadeau) | appliqué | à vérifier |
| Mini-réfrigérateur / minibar | mini-réfrigérateur seulement (jamais « minibar ») | appliqué | à aligner |

## 2. Méthode proposée pour le prochain lot
1. Relever dans HotelRunner les Amenities réellement enregistrées par chambre (manuellement, après correction du bug).
2. Comparer avec `build/rooms_data.py` (`ROOMS[...]['amen']`) ; traiter les écarts un par un, sans suppression automatique.
3. Ne pas utiliser les cases « Bed types » de HotelRunner comme source de vérité tant que le bug persiste (Queen + Twin, King + Single).

## 3. Points restant à harmoniser (hors décisions closes)
- Liste « habituelle » des suites (équipements validés pour Ambre, cahier §9.2) appliquée aux 10 suites concernées, sous réserve de l'harmonisation exhaustive ultérieure.
- Dahlia : petite baignoire confirmée par le cahier, non identifiable sur les photos de la galerie.

## 4. Photographies à réaliser ultérieurement (ne bloquent pas le lot V9)
- Balcon privatif de Grenat photographié depuis la suite.
- Vue sur la médina depuis le balcon de Grenat.
- Vue extérieure du balcon de Grenat, si possible.
- Photographie claire de la baignoire de Dahlia.
Le texte du site conserve la description du balcon privatif de Grenat et de sa vue sur la médina en attendant ces photos.

## 5. Décisions photographiques appliquées (V9)
- Lalla Meriem photo 5 : remplacée par la version correctement orientée (format vertical conservé).
- Rubis : photos « pétales au sol » et « pétales dans la baignoire » retirées ; l'ancienne photo 7 (salle de bains sans pétales) devient la 5.
- Saphir photo 4 (pétales sur le lit) conservée : les textes ne présentent jamais une décoration romantique comme comprise dans la réservation.
- Originaux retirés : conservés hors production (`build/rooms/_retired/` dans les sources, archive locale hors dépôt).
- Textes alternatifs : centralisés dans `build/photo_alts.py`, décrits photo par photo dans les 9 langues.
