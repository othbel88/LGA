# Point de reprise — harmonisation exhaustive des Amenities (reporté)

À traiter dans un prochain lot, **une fois le dysfonctionnement de sauvegarde des Amenities HotelRunner résolu** (cahier §7.3 et §9.7).
Ne pas confondre : les corrections d'équipements déjà confirmées ont été appliquées dans le lot du 10/12/2026.

## Méthode proposée pour le prochain lot
1. Relever dans HotelRunner les Amenities réellement enregistrées par chambre (manuellement, après correction du bug).
2. Comparer avec `build/rooms_data.py` (`ROOMS[...]['amen']`) et le tableau ci-dessous ; traiter les écarts un par un, sans suppression automatique.
3. Ne pas utiliser les cases « Bed types » de HotelRunner comme source de vérité tant que le bug persiste (Queen + Twin, King + Single).

## Écarts / points en attente de validation (liste séparée, rien n'a été inventé)
| Chambre | Point | Statut actuel dans le site |
| --- | --- | --- |
| Violette | Coffre-fort, téléphone : présents dans les anciennes données, non cités dans le cahier | conservés |
| Grenadine | Coffre-fort, téléphone, bureau : anciennes données ; mini-réfrigérateur non confirmé | coffre-fort/téléphone/bureau conservés, mini-bar retiré, pas de mini-réfrigérateur |
| Lotus | Serviettes / non-fumeur non cités | non affichés |
| Lilas | Serviettes / non-fumeur : anciennes données | conservés |
| Toutes | Climatisation « réversible » : formulé ainsi d'après §9.4 (chauffage assuré par la clim réversible) | affiché « Climatisation réversible » + « Chauffage » |
| Suites | Équipements « habituels » = liste Ambre (§9.2) appliquée aux 10 suites sauf Violette | appliqué |
| Rubis | Les photos 05–07 de la galerie montrent des pétales de rose dans la salle de bains ; le texte ne promet aucune prestation romantique | à confirmer si ces photos sont conservées |
| Grenat | Aucune photo du balcon privatif dans la galerie (pas d'ajout d'une photo d'une autre chambre) | à signaler à la prochaine séance photo |
| Lalla Meriem | Photo n°5 (plafond) en vue plongeante, orientation ambiguë | conservée telle que validée |
| Dahlia | Petite baignoire confirmée par le cahier, non identifiable sur les photos de la galerie | texte conforme au cahier |
| Alt des images | Textes alternatifs génériques (« Nom – n ») | inchangés |
