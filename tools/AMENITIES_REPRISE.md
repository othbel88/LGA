# Harmonisation des Amenities — CLÔTURÉ le 16/12/2026

> Chantier terminé : les équipements des 14 chambres et de l'établissement sont validés, saisis dans HotelRunner (ancienne interface) et intégrés au site. Référence unique : `REFERENTIEL_EQUIPEMENTS_SERVICES.md`. Seuls restent les points de la section 4 (photographies) et ceux listés en section F du référentiel. Le contenu ci-dessous est conservé à titre d'historique.

# Ancien point de reprise (historique)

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

### Compléments validés le 16/12/2026 (appliqués au site, à reporter dans HotelRunner)
| Sujet | Chambres concernées |
| --- | --- |
| Bouilloire, TV satellite avec télécommande, articles de toilette gratuits, linge de lit, détecteur de fumée, fenêtres ouvrables, ventilation individuelle | les 14 |
| Espace petit-déjeuner, porte-bagages | les 11 suites (Violette comprise) ; pas Grenadine, Lotus, Lilas |
| Fenêtre de salle de bains | toutes sauf Lilas |
| Moustiquaires aux fenêtres (pas autour des lits) | Saphir, Dahlia, Grenat, Grenadine |
| Hauts plafonds | 6 m : Ambre, Émeraude, Rubis, Turquoise, Moulay Driss, Lalla Meriem, Diamant ; 4 m : Saphir, Dahlia, Grenat, Grenadine (2,50 m, donc non : Violette, Lilas, Lotus) |
| Vue sur le patio | ajouter Violette ; retirer si présente : Saphir, Dahlia, Grenat, Grenadine |
| À ne sélectionner nulle part | téléphone, canapé-lit, réveil, radio, minibar, espace séparé de stockage des bagages |
| Moulay Driss | 40 m² : l'ancienne description anglaise de HotelRunner indique encore 45 m² |

## 2. Méthode proposée pour le prochain lot
1. Relever dans HotelRunner les Amenities réellement enregistrées par chambre (manuellement, après correction du bug).
2. Comparer avec `build/rooms_data.py` (`ROOMS[...]['amen']`) ; traiter les écarts un par un, sans suppression automatique.
3. Ne pas utiliser les cases « Bed types » de HotelRunner comme source de vérité tant que le bug persiste (Queen + Twin, King + Single).

## 3. Points restant à harmoniser (hors décisions closes)
- (clos le 16/12/2026) Liste « habituelle » des suites : remplacée par la validation exhaustive du propriétaire.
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
