# -*- coding: utf-8 -*-
"""Données des suites et chambres (14) + libellés dans les 9 langues.

Référentiel central validé par la direction (lot HotelRunner, 10/12/2026) : superficies, capacités, étages,
literie, équipements confirmés et appellations commerciales (TAG) des 14 chambres. Les descriptions sont
composées dans rooms_desc.py à partir de ces mêmes faits.
Tant qu'une fiche n'a pas de photo, sa page est "à venir" (noindex)."""
from rooms_desc import all_desc as _all_desc, CEILING as _CEILING

LANGS = ['fr', 'en', 'es', 'it', 'de', 'ar', 'zh', 'ko', 'ru']
# clés : fr en es it de ar zh ko ru
def _t(*v): return dict(zip(LANGS, v))

# ordre d'affichage demandé
ORDER = ['chambre-grenadine', 'suite-junior-violette', 'suite-ambre', 'suite-emeraude', 'suite-diamant', 'suite-turquoise',
         'suite-rubis', 'suite-lalla-meriem', 'suite-saphir', 'suite-dahlia', 'suite-grenat', 'suite-moulay-driss',
         'chambre-lotus', 'chambre-lilas']

# --- équipements (clés de AMEN). Pas de « minibar » : les mini-réfrigérateurs sont vides (cahier §9.3).
# Validation exhaustive du propriétaire (16/12/2026) : équipements communs aux 14 chambres, puis par groupe.
# Inexistants partout : téléphone, canapé-lit, réveil, radio, minibar, espace séparé de stockage des bagages.
def _amen(bath, suite=True, fridge_desk=True, tv='tv', bathwin=True, mosquito=False, extra=()):
    """Liste ordonnée : confort, espace, salle de bains, literie/sécurité, particularités."""
    return (['climheat', 'vent', 'wifi', tv, 'safe']
            + (['fridge', 'desk'] if fridge_desk else []) + ['kettle']
            + (['bkspace', 'luggage'] if suite else [])           # toutes les suites, Violette comprise
            + list(bath) + (['bathwin'] if bathwin else [])       # fenêtre de salle de bains : partout sauf Lilas
            + ['toiletries', 'towels', 'hair', 'linen', 'windows']
            + (['mosquito'] if mosquito else [])                  # Saphir, Dahlia, Grenat, Grenadine uniquement
            + ['smoke', 'nosmoke'] + list(extra))
# Salle de bains : baignoire (pommeau inclus) OU douche, jamais les deux (cahier §8).
_TUB = ['bath', 'bidet']
_TUB_S1 = ['bath_small', 'sink1']

# slug -> fiche (français = source des chiffres). tag = clé de TAG (qualificatif commercial).
ROOMS = {
 'suite-emeraude': dict(name='Suite Emeraude', kind='suite', path='suite-emeraude', tag='suite-emeraude', floor='ground', people=4, size=35,
   beds=[(1, 'queen160'), (2, 'single')], amen=_amen(_TUB)),
 'suite-ambre': dict(name='Suite Ambre', kind='suite', path='suite-ambre', tag='suite-ambre', floor='ground', people=3, size=35,
   beds=[(1, 'superking'), (1, 'single')], amen=_amen(_TUB)),
 'suite-diamant': dict(name='Suite Diamant', kind='suite', path='suite-diamant', tag='suite-diamant', floor='ground', people=4, size=35,
   beds=[(1, 'king'), (2, 'single')], beds_alt=True, amen=_amen(['shower'])),
 'suite-turquoise': dict(name='Suite Turquoise', kind='suite', path='suite-turquoise', tag='suite-turquoise', floor='f2', people=3, size=40,
   beds=[(1, 'queen160'), (1, 'single')], amen=_amen(_TUB)),
 'suite-rubis': dict(name='Suite Rubis', kind='suite', path='suite-rubis', tag='suite-rubis', floor='f2', people=4, size=35,
   beds=[(1, 'king'), (2, 'single')], amen=_amen(_TUB)),
 'suite-moulay-driss': dict(name='Suite Moulay Driss', kind='suite', path='suite-moulay-driss', tag='suite-moulay-driss', floor='f2', people=4, size=40,
   beds=[(1, 'king'), (2, 'single')], beds_alt=True,
   amen=_amen(['bath_small', 'sink2', 'bidet'], extra=['bathrobe'])),
 'suite-lalla-meriem': dict(name='Suite Lalla Meriem', kind='suite', path='suite-lalla-meriem', tag='suite-lalla-meriem', floor='f2', people=4, size=35,
   beds=[(1, 'king'), (2, 'single')], beds_alt=True, amen=_amen(_TUB_S1 + ['bidet'])),
 'suite-saphir': dict(name='Suite Saphir', kind='suite', path='suite-saphir', tag='suite-saphir', floor='f3', people=4, size=35,
   beds=[(1, 'king'), (2, 'single')], amen=_amen(_TUB, mosquito=True)),
 'suite-dahlia': dict(name='Suite Dahlia', kind='suite', path='suite-dahlia', tag='suite-dahlia', floor='f3', people=4, size=25,
   beds=[(1, 'king'), (2, 'single')], beds_alt=True, amen=_amen(_TUB_S1, mosquito=True)),
 'suite-grenat': dict(name='Suite Grenat', kind='suite', path='suite-grenat', tag='suite-grenat', floor='f3', people=4, size=25,
   beds=[(1, 'king'), (2, 'single')], beds_alt=True, amen=_amen(_TUB_S1, mosquito=True, extra=['balcony']), link_room='chambre-grenadine'),
 # Violette / Grenadine : ni bureau ni mini-réfrigérateur ; Violette a l'espace petit-déjeuner et le porte-bagages des suites.
 'suite-junior-violette': dict(name='Suite Violette', kind='suite', path='suite-junior-violette', tag='suite-junior-violette', floor='f1', people=2, size=19,
   beds=[(1, 'queen')], amen=_amen(['shower'], fridge_desk=False)),
 'chambre-grenadine': dict(name='Chambre Grenadine', kind='chambre', path='chambre/grenadine', tag='chambre-grenadine', floor='f3', people=2, size=12,
   beds=[(1, 'queen')], beds_alt=True, link_room='suite-grenat',
   amen=_amen(_TUB_S1, suite=False, fridge_desk=False, mosquito=True)),
 # Lotus / Lilas : disponibles exclusivement sur demande (cahier §6) — fiches conservées, CTA « Nous contacter ».
 'chambre-lotus': dict(name='Chambre Lotus', kind='chambre', path='chambre/lotus', tag='chambre-lotus', floor='f1', people=2, size=9,
   beds=[(1, 'queen160')], beds_alt=True, on_request=True,
   amen=_amen(['shower'], suite=False, fridge_desk=False, tv='tv32')),
 'chambre-lilas': dict(name='Chambre Lilas', kind='chambre', path='chambre/lilas', tag='chambre-lilas', floor='f1', people=1, size=8,
   beds=[(1, 'double140')], on_request=True,
   amen=_amen(['shower'], suite=False, fridge_desk=False, tv='tv32', bathwin=False)),
}
for _s, _r in ROOMS.items():
    _r['desc'] = _all_desc(_s)
    _r['ceiling'] = _CEILING[_s]  # hauteur exacte sous plafond (m)

# ------------------------------------------------------------------ libellés
UI = {
 'back':   _t('Toutes les suites et chambres', 'All suites & rooms', 'Todas las suites y habitaciones', 'Tutte le suite e camere', 'Alle Suiten & Zimmer', 'جميع الأجنحة والغرف', '所有套房和客房', '모든 스위트 & 객실', 'Все люксы и номера'),
 'soon':   _t('Descriptif à venir', 'Description coming soon', 'Descripción próximamente', 'Descrizione in arrivo', 'Beschreibung folgt in Kürze', 'الوصف قريبًا', '介绍即将上线', '설명이 곧 공개됩니다', 'Описание скоро появится'),
 'view':   _t('Découvrir', 'Discover', 'Descubrir', 'Scoprire', 'Entdecken', 'اكتشفوا', '了解详情', '자세히 보기', 'Подробнее'),
 'cap':    _t('Capacité', 'Sleeps', 'Capacidad', 'Capacità', 'Kapazität', 'السعة', '可住人数', '수용 인원', 'Вместимость'),
 'size':   _t('Surface', 'Size', 'Superficie', 'Superficie', 'Größe', 'المساحة', '面积', '면적', 'Площадь'),
 'beds':   _t('Couchage', 'Beds', 'Camas', 'Letti', 'Betten', 'الأسرّة', '床型', '침대', 'Кровати'),
 'floor':  _t('Étage', 'Floor', 'Planta', 'Piano', 'Etage', 'الطابق', '楼层', '층', 'Этаж'),
 'p1':     _t('1 personne', '1 guest', '1 persona', '1 persona', '1 Person', 'ضيف واحد', '1 人', '1명', '1 гость'),
 'pN':     _t('{n} personnes', '{n} guests', '{n} personas', '{n} persone', '{n} Personen', '{n} ضيوف', '{n} 人', '{n}명', '{n} гостя'),
 'amen':   _t('Équipements', 'Amenities', 'Servicios', 'Servizi', 'Ausstattung', 'المرافق', '设施', '편의시설', 'Удобства'),
 'incl':   _t('Petit déjeuner offert · Wifi gratuit', 'Breakfast included · Free WiFi', 'Desayuno incluido · WiFi gratis', 'Colazione inclusa · WiFi gratuito', 'Frühstück inklusive · Kostenloses WLAN', 'الفطور مجاني · واي فاي مجاني', '含早餐 · 免费 WiFi', '조식 포함 · 무료 WiFi', 'Завтрак включён · Бесплатный WiFi'),
 'ci':     _t('Arrivée à partir de 15h00', 'Check-in from 3:00 pm', 'Llegada desde las 15:00', 'Arrivo dalle 15:00', 'Anreise ab 15:00 Uhr', 'الوصول من الساعة 15:00', '入住时间 15:00 起', '체크인 15:00부터', 'Заезд с 15:00'),
 'co':     _t('Départ avant 12h00', 'Check-out by 12:00 pm', 'Salida hasta las 12:00', 'Partenza entro le 12:00', 'Abreise bis 12:00 Uhr', 'المغادرة قبل الساعة 12:00', '退房时间 12:00 前', '체크아웃 12:00까지', 'Выезд до 12:00'),
 'more':   _t('Découvrez aussi', 'You may also like', 'Descubra también', 'Scoprite anche', 'Das könnte Sie auch interessieren', 'اكتشفوا أيضًا', '您可能还喜欢', '함께 보기', 'Посмотрите также'),
 'wa':     _t('Une question ? Écrivez-nous', 'A question? Write to us', '¿Una pregunta? Escríbanos', 'Una domanda? Scriveteci', 'Fragen? Schreiben Sie uns', 'هل لديكم سؤال؟ راسلونا', '有疑问？欢迎联系我们', '문의가 있으신가요? 메시지를 보내세요', 'Есть вопрос? Напишите нам'),
 'kind_suite':  _t('Suite', 'Suite', 'Suite', 'Suite', 'Suite', 'جناح', '套房', '스위트', 'Люкс'),
 'kind_chambre': _t('Chambre', 'Room', 'Habitación', 'Camera', 'Zimmer', 'غرفة', '客房', '객실', 'Номер'),
 'rooms_heading': _t('Nos suites et chambres', 'Our suites & rooms', 'Nuestras suites y habitaciones', 'Le nostre suite e camere', 'Unsere Suiten & Zimmer', 'أجنحتنا وغرفنا', '我们的套房与客房', '저희 스위트 & 객실', 'Наши люксы и номера'),
}

UI['onreq'] = _t('Cette chambre est disponible exclusivement sur demande auprès de notre équipe.',
                 'This room is available exclusively upon request through our team.',
                 'Esta habitación está disponible exclusivamente previa solicitud a nuestro equipo.',
                 'Questa camera è disponibile esclusivamente su richiesta al nostro staff.',
                 'Dieses Zimmer ist ausschließlich auf Anfrage bei unserem Team verfügbar.',
                 'هذه الغرفة متاحة حصريًا عند الطلب من فريقنا.',
                 '此客房仅限通过我们的团队申请预订。',
                 '이 객실은 저희 직원에게 직접 문의하시는 경우에만 예약하실 수 있습니다.',
                 'Этот номер доступен исключительно по запросу через нашу команду.')
from ui_data import CONTACT_US as _CONTACT_US
UI['contact'] = _CONTACT_US  # même libellé que les autres appels à l'action « Nous contacter » du site
UI['onreq_short'] = _t('Disponible exclusivement sur demande', 'Available exclusively upon request', 'Disponible exclusivamente previa solicitud', 'Disponibile esclusivamente su richiesta', 'Ausschließlich auf Anfrage verfügbar', 'متاحة حصريًا عند الطلب', '仅限预订申请', '문의를 통해서만 예약 가능', 'Только по запросу')
FLOOR = {
 'ground': _t('Rez-de-chaussée', 'Ground floor', 'Planta baja', 'Piano terra', 'Erdgeschoss', 'الطابق الأرضي', '一楼（底层）', '1층(지상층)', 'Первый этаж (уровень земли)'),
 'f1': _t('1er étage', 'First floor above ground level', 'Primera planta (sobre la planta baja)', '1º piano (sopra il piano terra)', 'Erstes Obergeschoss', 'الطابق الأول (فوق الطابق الأرضي)', '二楼（底层之上第一层）', '2층(지상 기준 첫 번째 층)', 'Второй этаж (первый над уровнем земли)'),
 'f2': _t('2e étage', 'Second floor above ground level', 'Segunda planta (sobre la planta baja)', '2º piano (sopra il piano terra)', 'Zweites Obergeschoss', 'الطابق الثاني (فوق الطابق الأرضي)', '三楼（底层之上第二层）', '3층(지상 기준 두 번째 층)', 'Третий этаж (второй над уровнем земли)'),
 'f3': _t('3e étage, niveau terrasse', 'Third floor above ground level (terrace level)', 'Tercera planta (nivel de la terraza)', '3º piano (livello terrazza)', 'Drittes Obergeschoss (Terrassenebene)', 'الطابق الثالث (مستوى التراس)', '四楼（底层之上第三层，露台层）', '4층(지상 기준 세 번째 층, 테라스 층)', 'Четвёртый этаж (третий над уровнем земли, уровень террасы)'),
}
# Appellations commerciales (cahier §11.1) — noms propres jamais traduits.
def _q(fr, en, es, it, de, ar, zh, ko, ru): return _t(fr, en, es, it, de, ar, zh, ko, ru)
TAG = {
 'suite-moulay-driss': _q('Suite royale', 'Royal Suite', 'Suite Real', 'Suite Reale', 'Königssuite', 'الجناح الملكي', '皇家套房', '로열 스위트', 'Королевский люкс'),
 'suite-lalla-meriem': _q('Suite présidentielle', 'Presidential Suite', 'Suite Presidencial', 'Suite Presidenziale', 'Präsidentensuite', 'جناح رئاسي', '总统套房', '프레지덴셜 스위트', 'Президентский люкс'),
 'suite-diamant': _q('Suite de luxe', 'Luxury Suite', 'Suite de Lujo', 'Suite di Lusso', 'Luxussuite', 'جناح فاخر', '奢华套房', '럭셔리 스위트', 'Роскошный люкс'),
 'suite-saphir': _q('Suite Premium', 'Premium Suite', 'Suite Premium', 'Suite Premium', 'Premium-Suite', 'جناح بريميوم', '尊贵套房', '프리미엄 스위트', 'Люкс Премиум'),
 'suite-turquoise': _q('Suite Signature', 'Signature Suite', 'Suite Signature', 'Suite Signature', 'Signature-Suite', 'جناح سيغنتشر', '特色套房', '시그니처 스위트', 'Люкс Signature'),
 'suite-rubis': _q('Suite Lune de miel', 'Honeymoon Suite', 'Suite Luna de Miel', 'Suite Luna di Miele', 'Flitterwochensuite', 'جناح شهر العسل', '蜜月套房', '허니문 스위트', 'Люкс для молодожёнов'),
 'suite-emeraude': _q('Suite majestueuse', 'Grand Suite', 'Suite Majestuosa', 'Suite Maestosa', 'Grand Suite', 'جناح مهيب', '华丽套房', '그랜드 스위트', 'Величественный люкс'),
 'suite-ambre': _q('Suite Supérieure', 'Superior Suite', 'Suite Superior', 'Suite Superior', 'Superior-Suite', 'جناح سوبيريور', '高级套房', '슈페리어 스위트', 'Улучшенный люкс'),
 'suite-grenat': _q('Suite panoramique avec balcon privatif', 'Panoramic Suite with Private Balcony', 'Suite Panorámica con Balcón Privado', 'Suite Panoramica con Balcone Privato', 'Panorama-Suite mit Privatbalkon', 'جناح بإطلالة بانورامية وشرفة خاصة', '带私人阳台的全景套房', '전용 발코니가 있는 파노라마 스위트', 'Панорамный люкс с собственным балконом'),
 'suite-dahlia': _q('Suite romantique', 'Romantic Suite', 'Suite Romántica', 'Suite Romantica', 'Romantische Suite', 'جناح رومانسي', '浪漫套房', '로맨틱 스위트', 'Романтический люкс'),
 'suite-junior-violette': _q('Junior Suite', 'Junior Suite', 'Junior Suite', 'Junior Suite', 'Junior-Suite', 'جناح جونيور', '小型套房', '주니어 스위트', 'Полулюкс'),
 'chambre-grenadine': _q('Chambre double Deluxe', 'Deluxe Double Room', 'Habitación Doble Deluxe', 'Camera Matrimoniale Deluxe', 'Deluxe-Doppelzimmer', 'غرفة مزدوجة ديلوكس', '豪华双人房', '디럭스 더블룸', 'Двухместный номер Делюкс'),
 'chambre-lotus': _q('Chambre double Standard', 'Standard Double Room', 'Habitación Doble Estándar', 'Camera Matrimoniale Standard', 'Standard-Doppelzimmer', 'غرفة مزدوجة قياسية', '标准双人房', '스탠다드 더블룸', 'Стандартный двухместный номер'),
 'chambre-lilas': _q('Chambre individuelle Standard', 'Standard Single Room', 'Habitación Individual Estándar', 'Camera Singola Standard', 'Standard-Einzelzimmer', 'غرفة فردية قياسية', '标准单人房', '스탠다드 싱글룸', 'Стандартный одноместный номер'),
}
# Literie (dimensions confirmées uniquement — cahier §7). Queen/King/Super King distingués.
BED = {
 'single':    _t('{n} lit 1 place', '{n} single bed', '{n} cama individual', '{n} letto singolo', '{n} Einzelbett', '{n} سرير مفرد', '{n} 张单人床', '싱글 침대 {n}개', '{n} односпальная кровать'),
 'queen':     _t('{n} lit Queen size', '{n} Queen-size bed', '{n} cama Queen size', '{n} letto Queen size', '{n} Queensize-Bett', '{n} سرير كوين', '{n} 张大床（Queen）', '퀸 사이즈 침대 {n}개', '{n} кровать Queen size'),
 'queen160':  _t('{n} lit Queen size (160 × 200 cm)', '{n} Queen-size bed (160 × 200 cm)', '{n} cama Queen size (160 × 200 cm)', '{n} letto Queen size (160 × 200 cm)', '{n} Queensize-Bett (160 × 200 cm)', '{n} سرير كوين (160 × 200 سم)', '{n} 张大床（Queen，160 × 200 厘米）', '퀸 사이즈 침대 {n}개 (160 × 200cm)', '{n} кровать Queen size (160 × 200 см)'),
 'king':      _t('{n} lit King size (180 × 200 cm)', '{n} King-size bed (180 × 200 cm)', '{n} cama King size (180 × 200 cm)', '{n} letto King size (180 × 200 cm)', '{n} Kingsize-Bett (180 × 200 cm)', '{n} سرير كينغ (180 × 200 سم)', '{n} 张特大床（King，180 × 200 厘米）', '킹 사이즈 침대 {n}개 (180 × 200cm)', '{n} кровать King size (180 × 200 см)'),
 'superking': _t('{n} lit Super King size (200 × 200 cm)', '{n} Super King-size bed (200 × 200 cm)', '{n} cama Super King size (200 × 200 cm)', '{n} letto Super King size (200 × 200 cm)', '{n} Superkingsize-Bett (200 × 200 cm)', '{n} سرير سوبر كينغ (200 × 200 سم)', '{n} 张超大床（Super King，200 × 200 厘米）', '슈퍼 킹 사이즈 침대 {n}개 (200 × 200cm)', '{n} кровать Super King size (200 × 200 см)'),
 'double140': _t('{n} lit double (140 × 190 cm)', '{n} double bed (140 × 190 cm)', '{n} cama doble (140 × 190 cm)', '{n} letto matrimoniale (140 × 190 cm)', '{n} Doppelbett (140 × 190 cm)', '{n} سرير مزدوج (140 × 190 سم)', '{n} 张双人床（140 × 190 厘米）', '더블 침대 {n}개 (140 × 190cm)', '{n} двуспальная кровать (140 × 190 см)'),
}
# forme plurale (n != 1), seulement quand elle diffère (seul 'single' apparaît avec n=2)
BED_PLURAL = {
 'single': _t('{n} lits 1 place', '{n} single beds', '{n} camas individuales', '{n} letti singoli', '{n} Einzelbetten', '{n} سريران منفردان', '{n} 张单人床', '싱글 침대 {n}개', '{n} односпальные кровати'),
}
# Lit principal séparable en 2 lits individuels (cahier §7) — accolé au lit non-individuel (cf. build.py room_facts).
BED_ALT_TWIN = _t(', séparable en 2 lits 1 place', ', can be split into 2 single beds', ', separable en 2 camas individuales',
                  ', separabile in 2 letti singoli', ', in 2 Einzelbetten trennbar', '، قابل للفصل إلى سريرين منفردين',
                  '，可拆分为2张单人床', ', 싱글 침대 2개로 분리 가능', ', можно разделить на 2 односпальные кровати')
AMEN = {
 'climheat': _t('Climatisation et chauffage individuels', 'Individual air conditioning and heating', 'Aire acondicionado y calefacción individuales', 'Aria condizionata e riscaldamento individuali', 'Individuelle Klimaanlage und Heizung', 'تكييف وتدفئة بتحكم فردي', '独立调节空调与暖气', '개별 냉난방', 'Индивидуальный кондиционер и отопление'),
 'wifi':    _t('Wi-Fi gratuit', 'Free Wi-Fi', 'Wi-Fi gratuito', 'Wi-Fi gratuito', 'Kostenloses WLAN', 'واي فاي مجاني', '免费无线网络', '무료 Wi-Fi', 'Бесплатный Wi-Fi'),
 'tv':      _t('Télévision satellite à écran plat avec télécommande', 'Flat-screen satellite television with remote control', 'Televisión por satélite de pantalla plana con mando a distancia', 'TV satellitare a schermo piatto con telecomando', 'Satelliten-Flachbildfernseher mit Fernbedienung', 'تلفزيون فضائي بشاشة مسطحة مع جهاز تحكم عن بُعد', '平板卫星电视（配遥控器）', '평면 위성 TV (리모컨 포함)', 'Телевизор с плоским экраном, спутниковыми каналами и пультом'),
 'tv32':    _t('Télévision satellite à écran plat de 32 pouces avec télécommande', '32-inch flat-screen satellite television with remote control', 'Televisión por satélite de pantalla plana de 32 pulgadas con mando a distancia', 'TV satellitare a schermo piatto da 32 pollici con telecomando', '32-Zoll-Satelliten-Flachbildfernseher mit Fernbedienung', 'تلفزيون فضائي بشاشة مسطحة مقاس 32 بوصة مع جهاز تحكم عن بُعد', '32英寸平板卫星电视（配遥控器）', '32인치 평면 위성 TV (리모컨 포함)', '32-дюймовый телевизор с плоским экраном, спутниковыми каналами и пультом'),
 'safe':    _t('Coffre-fort', 'Safe', 'Caja fuerte', 'Cassaforte', 'Safe', 'خزنة', '保险箱', '금고', 'Сейф'),
 'fridge':  _t('Mini-réfrigérateur', 'Mini refrigerator', 'Pequeña nevera', 'Mini-frigorifero', 'Kleiner Kühlschrank', 'ثلاجة صغيرة', '小型冰箱', '소형 냉장고', 'Мини-холодильник'),
 'shower':  _t('Douche', 'Shower', 'Ducha', 'Doccia', 'Dusche', 'دش', '淋浴', '샤워', 'Душ'),
 'bath':    _t('Baignoire', 'Bathtub', 'Bañera', 'Vasca da bagno', 'Badewanne', 'حوض استحمام', '浴缸', '욕조', 'Ванна'),
 'bath_small': _t('Petite baignoire', 'Small bathtub', 'Bañera pequeña', 'Piccola vasca da bagno', 'Kleine Badewanne', 'حوض استحمام صغير', '小型浴缸', '작은 욕조', 'Небольшая ванна'),
 'desk':    _t('Bureau', 'Desk', 'Escritorio', 'Scrivania', 'Schreibtisch', 'مكتب', '书桌', '책상', 'Рабочий стол'),
 'towels':  _t('Serviettes de toilette', 'Towels', 'Toallas', 'Asciugamani', 'Handtücher', 'مناشف', '毛巾', '수건', 'Полотенца'),
 'nosmoke': _t('Non-fumeur', 'Non-smoking', 'No fumadores', 'Non fumatori', 'Nichtraucher', 'ممنوع التدخين', '禁烟', '금연', 'Для некурящих'),
 'hair':    _t('Sèche-cheveux', 'Hairdryer', 'Secador de pelo', 'Asciugacapelli', 'Haartrockner', 'مجفف شعر', '吹风机', '헤어드라이어', 'Фен'),
 'bidet':   _t('Bidet', 'Bidet', 'Bidé', 'Bidet', 'Bidet', 'بيديه', '坐浴盆', '비데', 'Биде'),
 'sink1':   _t('Une vasque', 'One washbasin', 'Un lavabo', 'Un lavabo', 'Ein Waschbecken', 'مغسلة واحدة', '一个洗手盆', '세면대 1개', 'Одна раковина'),
 'sink2':   _t('Double vasque', 'Double washbasin', 'Doble lavabo', 'Doppio lavabo', 'Doppelwaschtisch', 'مغسلة مزدوجة', '双洗手台', '더블 세면대', 'Двойная раковина'),
 'balcony': _t('Balcon privatif', 'Private balcony', 'Balcón privado', 'Balcone privato', 'Privatbalkon', 'شرفة خاصة', '私人阳台', '전용 발코니', 'Собственный балкон'),
 # ajouts validés par le propriétaire le 16/12/2026
 'vent':    _t('Ventilation individuelle', 'Individual ventilation', 'Ventilación individual', 'Ventilazione individuale', 'Individuelle Lüftung', 'تهوية مستقلة', '独立通风', '개별 환기', 'Индивидуальная вентиляция'),
 'kettle':  _t('Bouilloire électrique', 'Electric kettle', 'Hervidor eléctrico', 'Bollitore elettrico', 'Wasserkocher', 'غلاية كهربائية', '电热水壶', '전기 주전자', 'Электрический чайник'),
 'bkspace': _t('Espace petit-déjeuner dans la suite', 'In-suite breakfast area', 'Zona para desayunar en la suite', 'Angolo colazione nella suite', 'Frühstücksbereich in der Suite', 'ركن لتناول الفطور داخل الجناح', '套房内早餐区', '스위트 내 조식 공간', 'Зона для завтрака в люксе'),
 'luggage': _t('Porte-bagages', 'Luggage rack', 'Soporte para maletas', 'Reggivaligie', 'Kofferablage', 'حامل أمتعة', '行李架', '수하물 받침대', 'Подставка для багажа'),
 'bathwin': _t('Fenêtre dans la salle de bains', 'Bathroom window', 'Ventana en el baño', 'Finestra in bagno', 'Fenster im Bad', 'نافذة في الحمام', '浴室带窗', '욕실 창문', 'Окно в ванной комнате'),
 'toiletries': _t('Articles de toilette gratuits', 'Free toiletries', 'Artículos de aseo gratuitos', 'Articoli da toeletta gratuiti', 'Kostenlose Pflegeprodukte', 'مستلزمات استحمام مجانية', '免费洗浴用品', '무료 세면도구', 'Бесплатные туалетные принадлежности'),
 'linen':   _t('Linge de lit', 'Bed linen', 'Ropa de cama', 'Biancheria da letto', 'Bettwäsche', 'بياضات الأسرّة', '床上用品', '침구', 'Постельное бельё'),
 'windows': _t('Fenêtres ouvrables', 'Windows that open', 'Ventanas que se abren', 'Finestre apribili', 'Fenster zum Öffnen', 'نوافذ قابلة للفتح', '可开启的窗户', '개폐 가능한 창문', 'Открывающиеся окна'),
 'mosquito': _t('Moustiquaires aux fenêtres', 'Window mosquito screens', 'Mosquiteras en las ventanas', 'Zanzariere alle finestre', 'Mückenschutzgitter an den Fenstern', 'شبك واقٍ من البعوض على النوافذ', '防蚊纱窗', '창문 방충망', 'Москитные сетки на окнах'),
 'smoke':   _t('Détecteur de fumée', 'Smoke detector', 'Detector de humo', 'Rilevatore di fumo', 'Rauchmelder', 'كاشف دخان', '烟雾探测器', '연기 감지기', 'Датчик дыма'),
 'bathrobe': _t('Peignoirs mis gracieusement à disposition pendant le séjour', 'Complimentary bathrobes provided for use during your stay', 'Albornoces de cortesía a su disposición durante la estancia', 'Accappatoi messi gratuitamente a disposizione durante il soggiorno', 'Bademäntel stehen Ihnen während Ihres Aufenthalts kostenfrei zur Verfügung', 'أرواب استحمام متاحة للاستخدام مجانًا طوال مدة الإقامة', '住宿期间免费提供浴袍供您使用', '숙박 기간 중 가운 무료 이용', 'Банные халаты предоставляются бесплатно на время проживания'),
}
UI['communicating'] = _t('Communicante avec {n}', 'Connects with {n}', 'Comunicada con {n}', 'Comunicante con {n}', 'Verbunden mit {n}', 'متصلة بـ{n}', '与{n}相通', '{n}과(와) 연결됨', 'Сообщается с {n}')
# Offre combinée Grenat + Grenadine (cahier §5) — informatif, sous réserve de disponibilité simultanée ;
# jamais un nouveau produit HotelRunner, jamais comptée comme 15e chambre.
COMBO_GRENAT_GRENADINE = _t(
 "Grenat et Grenadine : deux chambres communicantes. Réservées ensemble, elles forment un ensemble de 37 m² (Grenat 25 m² + Grenadine 12 m²) pouvant accueillir jusqu'à six personnes, avec deux salles de bains privatives, chacune dotée d'une petite baignoire, et l'accès au balcon privatif de Grenat avec vue sur la médina. Configurations possibles : (A) un lit King size et deux lits individuels dans Grenat, un lit Queen size dans Grenadine ; (B) quatre lits individuels dans Grenat, un lit Queen size dans Grenadine ; (C) un lit King size et deux lits individuels dans Grenat, deux lits individuels dans Grenadine ; (D) six lits individuels au total. Réservation conjointe soumise à la disponibilité simultanée des deux chambres.",
 "Grenat and Grenadine: two connecting rooms. Booked together, they form a 37 m² suite of rooms (Grenat 25 m² + Grenadine 12 m²) sleeping up to six guests, with two private bathrooms, each with a small bathtub, and access to Grenat's private balcony overlooking the medina. Possible configurations: (A) one King-size bed and two single beds in Grenat, one Queen-size bed in Grenadine; (B) four single beds in Grenat, one Queen-size bed in Grenadine; (C) one King-size bed and two single beds in Grenat, two single beds in Grenadine; (D) six single beds in total. Joint bookings are subject to both rooms being available at the same time.",
 "Grenat y Grenadine: dos habitaciones comunicadas. Reservadas juntas, forman un conjunto de 37 m² (Grenat 25 m² + Grenadine 12 m²) con capacidad para hasta seis personas, con dos baños privados, cada uno con una bañera pequeña, y acceso al balcón privado de Grenat con vistas a la medina. Configuraciones posibles: (A) una cama King size y dos camas individuales en Grenat, una cama Queen size en Grenadine; (B) cuatro camas individuales en Grenat, una cama Queen size en Grenadine; (C) una cama King size y dos camas individuales en Grenat, dos camas individuales en Grenadine; (D) seis camas individuales en total. La reserva conjunta está sujeta a la disponibilidad simultánea de ambas habitaciones.",
 "Grenat e Grenadine: due camere comunicanti. Prenotate insieme, formano un insieme di 37 m² (Grenat 25 m² + Grenadine 12 m²) con capacità fino a sei persone, con due bagni privati, ciascuno con una piccola vasca da bagno, e accesso al balcone privato di Grenat con vista sulla medina. Configurazioni possibili: (A) un letto King size e due letti singoli in Grenat, un letto Queen size in Grenadine; (B) quattro letti singoli in Grenat, un letto Queen size in Grenadine; (C) un letto King size e due letti singoli in Grenat, due letti singoli in Grenadine; (D) sei letti singoli in totale. La prenotazione congiunta è soggetta alla disponibilità simultanea di entrambe le camere.",
 "Grenat und Grenadine: zwei miteinander verbundene Zimmer. Gemeinsam gebucht, bilden sie eine Einheit von 37 m² (Grenat 25 m² + Grenadine 12 m²) für bis zu sechs Personen, mit zwei eigenen Bädern, jeweils mit kleiner Badewanne, und Zugang zum Privatbalkon von Grenat mit Blick auf die Medina. Mögliche Konfigurationen: (A) ein Kingsize-Bett und zwei Einzelbetten in Grenat, ein Queensize-Bett in Grenadine; (B) vier Einzelbetten in Grenat, ein Queensize-Bett in Grenadine; (C) ein Kingsize-Bett und zwei Einzelbetten in Grenat, zwei Einzelbetten in Grenadine; (D) insgesamt sechs Einzelbetten. Die gemeinsame Buchung setzt die gleichzeitige Verfügbarkeit beider Zimmer voraus.",
 "Grenat وGrenadine: غرفتان متصلتان. عند حجزهما معًا تشكّلان وحدة مساحتها 37 م² (Grenat 25 م² + Grenadine 12 م²) تتسع لما يصل إلى ستة أشخاص، مع حمامين خاصين، في كل منهما حوض استحمام صغير، وإمكانية الوصول إلى الشرفة الخاصة بجناح Grenat المطلة على المدينة العتيقة. التهيئات الممكنة: (أ) سرير كينغ وسريران منفردان في Grenat، وسرير كوين في Grenadine؛ (ب) أربعة أسرّة منفردة في Grenat، وسرير كوين في Grenadine؛ (ج) سرير كينغ وسريران منفردان في Grenat، وسريران منفردان في Grenadine؛ (د) ستة أسرّة منفردة في المجموع. الحجز المشترك مرهون بتوفر الغرفتين في الوقت نفسه.",
 "Grenat 与 Grenadine：两间相通的客房。联合预订时共 37 平方米（Grenat 25 平方米 + Grenadine 12 平方米），最多可入住六人，设两间独立浴室（各配小型浴缸），并可使用 Grenat 的私人阳台，远眺麦地那。可选配置：(A) Grenat 一张特大床（King）和两张单人床，Grenadine 一张大床（Queen）；(B) Grenat 四张单人床，Grenadine 一张大床（Queen）；(C) Grenat 一张特大床（King）和两张单人床，Grenadine 两张单人床；(D) 共六张单人床。联合预订须两间客房同时有空房。",
 "Grenat과 Grenadine: 서로 연결된 두 객실입니다. 함께 예약하시면 총 37㎡(Grenat 25㎡ + Grenadine 12㎡)에 최대 6명까지 머무실 수 있으며, 작은 욕조를 갖춘 전용 욕실이 각각 하나씩 있고, 메디나가 내려다보이는 Grenat의 전용 발코니를 이용하실 수 있습니다. 가능한 구성: (A) Grenat 킹 사이즈 침대 1개와 싱글 침대 2개, Grenadine 퀸 사이즈 침대 1개; (B) Grenat 싱글 침대 4개, Grenadine 퀸 사이즈 침대 1개; (C) Grenat 킹 사이즈 침대 1개와 싱글 침대 2개, Grenadine 싱글 침대 2개; (D) 싱글 침대 총 6개. 공동 예약은 두 객실을 동시에 이용할 수 있어야 가능합니다.",
 "Grenat и Grenadine: два смежных номера. При совместном бронировании они образуют комплекс площадью 37 м² (Grenat 25 м² + Grenadine 12 м²) на шесть гостей, с двумя отдельными ванными комнатами (в каждой небольшая ванна) и доступом на собственный балкон Grenat с видом на медину. Возможные конфигурации: (A) в Grenat одна кровать King size и две односпальные, в Grenadine одна кровать Queen size; (B) в Grenat четыре односпальные кровати, в Grenadine одна кровать Queen size; (C) в Grenat одна кровать King size и две односпальные, в Grenadine две односпальные; (D) всего шесть односпальных кроватей. Совместное бронирование возможно при одновременной доступности обоих номеров.")
