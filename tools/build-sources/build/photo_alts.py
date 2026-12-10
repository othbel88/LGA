# -*- coding: utf-8 -*-
"""Textes alternatifs (attribut alt) des photographies des chambres — source centrale (lot du 10/12/2026).

Chaque photographie informative est décrite par une liste de termes du vocabulaire ci-dessous, traduits dans les 9 langues ;
le texte final est composé : « <nom de la chambre> — <description> » (salle de bains : « … — salle de bains : <description> »).
Les termes d'architecture et de salle de bains réutilisent le vocabulaire déjà validé de rooms_desc.py (ARCH, BTH).
Règle : on ne décrit que ce qui est visible sur la photographie ; aucun matériau ni équipement non confirmé.
Pour ajouter / corriger une photo : modifier PHOTOS (clé = dossier de la chambre, puis nom du fichier source)."""
from rooms_desc import ARCH, BTH, LANGS

def _t(*v): return dict(zip(LANGS, v))

V = {
 'bed':          _t('lit', 'bed', 'cama', 'letto', 'Bett', 'سرير', '床', '침대', 'кровать'),
 'bed_dais':     _t('lit à baldaquin', 'canopy bed', 'cama con dosel', 'letto a baldacchino', 'Himmelbett', 'سرير بمظلة', '四柱床', '캐노피 침대', 'кровать с балдахином'),
 'headboard':    _t('tête de lit', 'headboard', 'cabecero', 'testiera', 'Kopfteil', 'لوح رأس السرير', '床头板', '헤드보드', 'изголовье'),
 'headboard_carved': _t('tête de lit sculptée', 'carved headboard', 'cabecero tallado', 'testiera scolpita', 'geschnitztes Kopfteil', 'لوح رأس منحوت', '雕花床头板', '조각 헤드보드', 'резное изголовье'),
 'headboard_open': _t('tête de lit ajourée', 'openwork headboard', 'cabecero calado', 'testiera traforata', 'durchbrochenes Kopfteil', 'لوح رأس مفرّغ', '镂空床头板', '투각 헤드보드', 'ажурное изголовье'),
 'bed_detail':   _t('détail du lit et de sa literie', 'detail of the bed and its bedding', 'detalle de la cama y su ropa de cama', 'dettaglio del letto e della biancheria', 'Detail von Bett und Bettwäsche', 'تفصيل السرير وأغطيته', '床与床品细节', '침대와 침구 디테일', 'деталь кровати и постельного белья'),
 'curtains':     _t('rideaux', 'curtains', 'cortinas', 'tende', 'Vorhänge', 'ستائر', '窗帘', '커튼', 'шторы'),
 'chandelier':   _t('lustre', 'chandelier', 'lámpara de araña', 'lampadario', 'Kronleuchter', 'ثريا', '吊灯', '샹들리에', 'люстра'),
 'tv':           _t('télévision', 'television', 'televisión', 'televisore', 'Fernseher', 'تلفزيون', '电视', 'TV', 'телевизор'),
 'desk':         _t('bureau', 'desk', 'escritorio', 'scrivania', 'Schreibtisch', 'مكتب', '书桌', '책상', 'рабочий стол'),
 'wardrobe':     _t('armoire', 'wardrobe', 'armario', 'armadio', 'Kleiderschrank', 'خزانة ملابس', '衣柜', '옷장', 'шкаф'),
 'mirror':       _t('miroir', 'mirror', 'espejo', 'specchio', 'Spiegel', 'مرآة', '镜子', '거울', 'зеркало'),
 'windows':      _t('fenêtres', 'windows', 'ventanas', 'finestre', 'Fenster', 'نوافذ', '窗户', '창문', 'окна'),
 'window':       _t('fenêtre', 'window', 'ventana', 'finestra', 'Fenster', 'نافذة', '窗户', '창문', 'окно'),
 'sofa':         _t('banquette', 'sofa', 'sofá', 'divano', 'Sofa', 'أريكة', '沙发', '소파', 'диван'),
 'sofa_violet':  _t('banquette violette', 'purple sofa', 'sofá violeta', 'divano viola', 'violettes Sofa', 'أريكة بنفسجية', '紫色沙发', '보라색 소파', 'фиолетовый диван'),
 'sofa_turq':    _t('banquette turquoise', 'turquoise sofa', 'sofá turquesa', 'divano turchese', 'türkisfarbenes Sofa', 'أريكة بلون الفيروز', '青绿色沙发', '터키석색 소파', 'бирюзовый диван'),
 'armchairs':    _t('fauteuils', 'armchairs', 'sillones', 'poltrone', 'Sessel', 'مقاعد وثيرة', '扶手椅', '안락의자', 'кресла'),
 'lowtable':     _t('table basse', 'coffee table', 'mesa baja', 'tavolino', 'Couchtisch', 'طاولة قهوة', '茶几', '커피 테이블', 'журнальный столик'),
 'carved_furn':  _t('mobilier en bois ouvragé', 'ornately worked wooden furniture', 'mobiliario de madera labrada', 'mobili in legno lavorato', 'kunstvoll gearbeitete Holzmöbel', 'أثاث خشبي مزخرف', '精雕木质家具', '정교한 목재 가구', 'резная деревянная мебель'),
 'painted_furn': _t('mobilier peint', 'painted furniture', 'mobiliario pintado', 'mobili dipinti', 'bemalte Möbel', 'أثاث مرسوم', '彩绘家具', '채색 가구', 'расписная мебель'),
 'woodwork_open': _t('menuiseries ajourées', 'openwork woodwork', 'carpintería calada', 'infissi in legno traforato', 'durchbrochene Holzarbeiten', 'أعمال خشبية مفرّغة', '镂空木作', '투각 목공 장식', 'ажурная деревянная резьба'),
 'entrance':     _t("vue depuis l'entrée", 'view from the entrance', 'vista desde la entrada', "vista dall'ingresso", 'Blick vom Eingang', 'منظر من المدخل', '入口视角', '입구에서 본 전경', 'вид от входа'),
 'overview':     _t("vue d'ensemble", 'overview', 'vista general', "vista d'insieme", 'Gesamtansicht', 'نظرة عامة', '整体视图', '전경', 'общий вид'),
 'washbasin':    _t('vasque', 'washbasin', 'lavabo', 'lavabo', 'Waschbecken', 'مغسلة', '洗手盆', '세면대', 'раковина'),
 'toilet':       _t('WC', 'toilet', 'inodoro', 'WC', 'WC', 'مرحاض', '马桶', '변기', 'унитаз'),
 'tub_screen':   _t('baignoire avec pare-douche', 'bathtub with shower screen', 'bañera con mampara', 'vasca con parete doccia', 'Badewanne mit Duschwand', 'حوض استحمام مع حاجز دش', '带淋浴挡板的浴缸', '샤워 스크린이 있는 욕조', 'ванна со стеклянной шторкой'),
 'shower_glass': _t('douche vitrée', 'glass-enclosed shower', 'ducha con mampara de cristal', 'doccia con box in vetro', 'Dusche mit Glaswand', 'دش بحاجز زجاجي', '玻璃隔断淋浴', '유리 샤워 부스', 'душ со стеклянной перегородкой'),
}
# termes déjà validés dans rooms_desc.py
for _k in ('c_peint', 'c_sculpte', 'c_bois', 'c_platre_sc', 'c_platre', 'c_rustique', 'zellige', 'salon', 'boiseries'):
    V[_k] = ARCH[_k]
for _k in ('tub', 'shower', 'bidet'):
    V[_k] = BTH[_k]

BATH = _t('salle de bains', 'bathroom', 'baño', 'bagno', 'Bad', 'حمام', '浴室', '욕실', 'ванная комната')
AND = _t(' et ', ' and ', ' y ', ' e ', ' und ', ' و', '和', ' 및 ', ' и ')
COMMA = _t(', ', ', ', ', ', ', ', ', ', '، ', '、', ', ', ', ')
COLON = _t(' : ', ': ', ': ', ': ', ': ', ': ', '：', ': ', ': ')
DASH = ' — '

# dossier de chambre -> {fichier source: ('r' pièce | 'b' salle de bains, [termes])}
PHOTOS = {
 'suite-ambre': {'1.jpg': ('r', ['overview', 'bed', 'c_bois', 'zellige']), '2.jpg': ('r', ['bed', 'curtains', 'chandelier']),
                 '3.jpg': ('r', ['salon', 'sofa', 'tv', 'desk']), '4.jpg': ('b', ['tub_screen'])},
 'suite-emeraude': {'1.jpg': ('r', ['bed', 'carved_furn', 'zellige']), '2.jpg': ('r', ['chandelier', 'curtains', 'salon']),
                    '4.jpg': ('r', ['salon', 'sofa', 'lowtable']), '5.jpg': ('r', ['bed_detail']),
                    '6.jpg': ('b', ['washbasin', 'tub_screen', 'bidet']), '7.jpg': ('b', ['washbasin', 'mirror'])},
 'suite-junior-violette': {'1.jpg': ('r', ['sofa_violet', 'bed']), '2.jpg': ('r', ['overview', 'bed', 'armchairs', 'c_bois']),
                           '3.jpg': ('r', ['bed', 'headboard_open']), '4.jpg': ('b', ['washbasin', 'shower', 'zellige'])},
 'chambre-lilas': {'1.jpg': ('r', ['bed', 'c_rustique']), '2.jpg': ('r', ['bed', 'tv']), '3.jpg': ('r', ['bed', 'mirror', 'window']),
                   '4.jpg': ('b', ['shower', 'toilet'])},
 'suite-rubis': {'1.jpg': ('r', ['salon', 'bed_dais', 'zellige']), '2.jpg': ('r', ['bed_dais', 'desk']),
                 '3.jpg': ('r', ['bed_dais', 'headboard_carved']), '4.jpg': ('r', ['entrance', 'bed_dais']),
                 '5.jpg': ('b', ['tub_screen', 'washbasin'])},
 'suite-turquoise': {'1.jpg': ('r', ['bed', 'painted_furn', 'c_bois']), '2.jpg': ('r', ['bed', 'sofa_turq']),
                     '3.jpg': ('r', ['bed', 'painted_furn']), '4.jpg': ('r', ['desk', 'sofa', 'mirror']),
                     '5.jpg': ('r', ['salon', 'windows']), '6.jpg': ('b', ['washbasin', 'windows']),
                     '7.jpg': ('b', ['bidet', 'tub', 'washbasin'])},
 'suite-saphir': {'1.jpg': ('r', ['overview', 'c_sculpte', 'bed', 'salon']), '2.jpg': ('r', ['bed', 'c_sculpte']),
                  '3.jpg': ('r', ['bed', 'tv']), '4.jpg': ('r', ['bed', 'curtains', 'c_sculpte']),
                  '5.jpg': ('b', ['tub', 'bidet']), '6.jpg': ('b', ['washbasin', 'bidet'])},
 'suite-dahlia': {'1.jpg': ('r', ['salon', 'bed', 'c_peint']), '2.jpg': ('r', ['bed', 'salon']),
                  '3.jpg': ('b', ['washbasin', 'toilet']), '4.jpg': ('b', ['washbasin', 'shower_glass'])},
 'suite-grenat': {'1.jpg': ('r', ['salon', 'tv', 'c_platre_sc']), '2.jpg': ('r', ['salon', 'bed']),
                  '3.jpg': ('r', ['bed', 'c_platre_sc']), '4.jpg': ('r', ['bed', 'headboard']),
                  '5.jpg': ('b', ['washbasin', 'toilet']), '6.jpg': ('b', ['tub', 'toilet'])},
 'chambre-grenadine': {'1.jpg': ('r', ['bed', 'c_platre']), '2.jpg': ('r', ['bed', 'tv', 'wardrobe']),
                       '4.jpg': ('b', ['tub', 'washbasin']), '5.jpg': ('b', ['washbasin', 'toilet'])},
 'suite-moulay-driss': {'1.jpg': ('r', ['overview', 'bed', 'salon', 'c_peint']), '2.jpg': ('r', ['bed', 'c_peint']),
                        '4.jpg': ('r', ['bed', 'headboard_carved']), '5.jpg': ('r', ['salon', 'armchairs']),
                        '6.jpg': ('r', ['salon', 'sofa', 'woodwork_open', 'mirror']),
                        '7.jpg': ('b', ['tub']), '8.jpg': ('b', ['bidet', 'washbasin'])},
 'suite-lalla-meriem': {'1.jpg': ('r', ['bed_dais', 'curtains']), '2.jpg': ('r', ['bed_dais', 'salon', 'wardrobe']),
                        '3.jpg': ('r', ['overview', 'c_peint']), '4.jpg': ('r', ['bed_dais', 'zellige']),
                        '5.jpg': ('r', ['c_peint', 'chandelier']), '6.jpg': ('b', ['bidet', 'tub']),
                        '7.jpg': ('b', ['washbasin', 'bidet'])},
 'chambre-lotus': {'1.jpg': ('r', ['bed', 'c_rustique']), '2.jpg': ('r', ['bed', 'tv']), '3.jpg': ('b', ['shower', 'toilet'])},
 'suite-diamant': {'1.jpg': ('r', ['bed_dais', 'salon', 'c_peint']), '2.jpg': ('r', ['bed_dais', 'salon']),
                   '4.jpg': ('r', ['salon', 'desk', 'entrance']), '5.jpg': ('b', ['washbasin', 'mirror']),
                   '6.jpg': ('b', ['shower_glass', 'washbasin'])},
}

def _join(terms, l):
    parts = [V[t][l] for t in terms]
    if len(parts) == 1: return parts[0]
    if l == 'zh': return '、'.join(parts[:-1]) + '和' + parts[-1]
    last = AND[l]
    head = COMMA[l].join(parts[:-1])
    return head + last + parts[-1]

def photo_alt(slug, fname, l, name):
    """Texte alternatif d'une photo de chambre ; retombe sur le seul nom de la chambre si la photo n'est pas décrite."""
    e = PHOTOS.get(slug, {}).get(fname)
    if not e: return name
    kind, terms = e
    desc = _join(terms, l)
    if kind == 'b': desc = BATH[l] + COLON[l] + desc
    return name + DASH + desc
