# -*- coding: utf-8 -*-
"""Descriptions des 14 chambres, composées à partir de fragments factuels validés (lot HotelRunner, 10/12/2026).

Chaque description = introduction éditoriale + phrases factuelles (situation/vue, architecture, couchage,
salle de bains, équipements). Les faits viennent UNIQUEMENT du référentiel validé (cahier §3-§9) : aucun
fait n'est inventé. Les fragments sont des groupes nominaux (pas d'accord avec le nom de la chambre)."""
LANGS = ['fr', 'en', 'es', 'it', 'de', 'ar', 'zh', 'ko', 'ru']
def _t(*v): return dict(zip(LANGS, v))

SEP = _t(', ', ', ', ', ', ', ', ', ', '، ', '，', ', ', ', ')
END = _t('.', '.', '.', '.', '.', '.', '。', '.', '.')
JOIN = _t(' ', ' ', ' ', ' ', ' ', ' ', '', ' ', ' ')

# ---- situation + vue
LOC = {
 'ground': _t('Au rez-de-chaussée', 'On the ground floor', 'En la planta baja', 'Al piano terra', 'Im Erdgeschoss', 'في الطابق الأرضي', '位于一楼（底层）', '1층(지상층)에 위치하며', 'На первом этаже (на уровне земли)'),
 'f1': _t('Au premier étage', 'On the first floor above ground level', 'En la primera planta', 'Al primo piano', 'Im ersten Obergeschoss', 'في الطابق الأول', '位于二楼（底层之上第一层）', '2층에 위치하며', 'На втором этаже (первый над уровнем земли)'),
 'f2': _t('Au deuxième étage', 'On the second floor above ground level', 'En la segunda planta', 'Al secondo piano', 'Im zweiten Obergeschoss', 'في الطابق الثاني', '位于三楼（底层之上第二层）', '3층에 위치하며', 'На третьем этаже (второй над уровнем земли)'),
 'f3': _t("Au troisième étage, au niveau de la terrasse du riad", "On the third floor above ground level, at the level of the riad's terrace", 'En la tercera planta, a la altura de la terraza del riad', "Al terzo piano, all'altezza della terrazza del riad", 'Im dritten Obergeschoss, auf Höhe der Riad-Terrasse', 'في الطابق الثالث، على مستوى تراس الرياض', '位于四楼（底层之上第三层），与里亚德露台同层', '4층, 리아드 테라스와 같은 높이에 위치하며', 'На четвёртом этаже (третий над уровнем земли), на уровне террасы риада'),
}
VIEW = {
 'patio_bassin': _t('avec vue sur le patio et le bassin de fraîcheur', 'overlooking the patio and the plunge pool', 'con vistas al patio y a la pequeña piscina de relax', 'con vista sul patio e sulla piccola piscina relax', 'mit Blick auf den Patio und den kleinen Erfrischungspool', 'تطل على الباحة والحوض الصغير للاسترخاء والانتعاش', '可俯瞰庭院与小型休闲泡池', '중정과 소형 휴식용 풀이 내려다보입니다', 'с видом на патио и небольшой бассейн для отдыха'),
 'patio': _t('avec vue sur le patio', 'overlooking the patio', 'con vistas al patio', 'con vista sul patio', 'mit Blick auf den Patio', 'تطل على الباحة', '可俯瞰庭院', '중정이 내려다보입니다', 'с видом на патио'),
 'terrasse_medina': _t('avec vue sur la terrasse et la médina de Fès', 'with views of the terrace and the medina of Fez', 'con vistas a la terraza y a la medina de Fez', 'con vista sulla terrazza e sulla medina di Fès', 'mit Blick auf die Terrasse und die Medina von Fès', 'تطل على التراس والمدينة العتيقة لفاس', '可眺望露台与非斯麦地那', '테라스와 페스 메디나가 보입니다', 'с видом на террасу и медину Феса'),
 'terrasse': _t('avec vue sur la terrasse du riad', "with views of the riad's terrace", 'con vistas a la terraza del riad', 'con vista sulla terrazza del riad', 'mit Blick auf die Riad-Terrasse', 'تطل على تراس الرياض', '可眺望里亚德露台', '리아드 테라스가 보입니다', 'с видом на террасу риада'),
 'balcon_medina': _t("avec vue sur la médina historique de Fès depuis son balcon privatif", 'with views of the historic medina of Fez from its private balcony', 'con vistas a la medina histórica de Fez desde su balcón privado', 'con vista sulla medina storica di Fès dal balcone privato', 'mit Blick vom Privatbalkon auf die historische Medina von Fès', 'تطل من شرفتها الخاصة على المدينة العتيقة التاريخية لفاس', '私人阳台可眺望非斯历史麦地那', '전용 발코니에서 페스 역사 지구의 메디나가 보입니다', 'с видом на историческую медину Феса с собственного балкона'),
}
# ---- architecture / décor
ARCH = {
 'h6': _t("hauteur sous plafond de six mètres", 'ceiling height of six metres', 'altura de techo de seis metros', "altezza del soffitto di sei metri", 'Deckenhöhe von sechs Metern', 'ارتفاع السقف ستة أمتار', '层高六米', '천장 높이 6m', 'высота потолков шесть метров'),
 'h4': _t("hauteur sous plafond de quatre mètres", 'ceiling height of four metres', 'altura de techo de cuatro metros', "altezza del soffitto di quattro metri", 'Deckenhöhe von vier Metern', 'ارتفاع السقف أربعة أمتار', '层高四米', '천장 높이 4m', 'высота потолков четыре метра'),
 'h25': _t('hauteur sous plafond de 2,5 mètres', 'ceiling height of 2.5 metres', 'altura de techo de 2,5 metros', 'altezza del soffitto di 2,5 metri', 'Deckenhöhe von 2,5 Metern', 'ارتفاع السقف 2.5 متر', '层高2.5米', '천장 높이 2.5m', 'высота потолков 2,5 метра'),
 'c_peint': _t('plafond traditionnel en bois peint', 'traditional painted wood ceiling', 'techo tradicional de madera pintada', 'soffitto tradizionale in legno dipinto', 'traditionelle bemalte Holzdecke', 'سقف تقليدي من الخشب المرسوم', '传统彩绘木质天花板', '전통 채색 목재 천장', 'традиционный расписной деревянный потолок'),
 'c_sculpte': _t('plafond traditionnel en bois sculpté', 'traditional carved wood ceiling', 'techo tradicional de madera tallada', 'soffitto tradizionale in legno intagliato', 'traditionelle geschnitzte Holzdecke', 'سقف تقليدي من الخشب المنحوت', '传统雕刻木质天花板', '전통 조각 목재 천장', 'традиционный резной деревянный потолок'),
 'c_sculpte_main': _t('magnifique plafond traditionnel en bois sculpté à la main', 'magnificent traditional hand-carved wood ceiling', 'magnífico techo tradicional de madera tallada a mano', 'magnifico soffitto tradizionale in legno intagliato a mano', 'prachtvolle traditionelle handgeschnitzte Holzdecke', 'سقف تقليدي رائع من الخشب المنحوت يدويًا', '精美的传统手工雕刻木质天花板', '수공으로 조각한 아름다운 전통 목재 천장', 'великолепный традиционный потолок из резного дерева ручной работы'),
 'c_bois': _t('plafond traditionnel en bois', 'traditional wood ceiling', 'techo tradicional de madera', 'soffitto tradizionale in legno', 'traditionelle Holzdecke', 'سقف تقليدي من الخشب', '传统木质天花板', '전통 목재 천장', 'традиционный деревянный потолок'),
 'c_platre_sc': _t('plafond en plâtre sculpté', 'sculpted plaster ceiling', 'techo de yeso esculpido', 'soffitto in gesso scolpito', 'Decke aus modelliertem Stuck', 'سقف من الجص المنحوت', '雕花石膏天花板', '조각 석고 천장', 'потолок из лепного гипса'),
 'c_platre': _t('plafond traditionnel en plâtre', 'traditional plaster ceiling', 'techo tradicional de yeso', 'soffitto tradizionale in gesso', 'traditionelle Stuckdecke', 'سقف تقليدي من الجص', '传统石膏天花板', '전통 석고 천장', 'традиционный гипсовый потолок'),
 'c_rustique': _t('plafond en bois rustique', 'rustic wood ceiling', 'techo de madera rústica', 'soffitto in legno rustico', 'rustikale Holzdecke', 'سقف من الخشب الريفي', '质朴木质天花板', '소박한 목재 천장', 'деревянный потолок в рустикальном стиле'),
 'o_platre': _t('ornements en plâtre sculpté', 'sculpted plaster ornaments', 'ornamentos de yeso esculpido', 'ornamenti in gesso scolpito', 'Ornamente aus modelliertem Stuck', 'زخارف من الجص المنحوت', '雕花石膏装饰', '조각 석고 장식', 'лепные гипсовые украшения'),
 'boiseries': _t('boiseries traditionnelles', 'traditional woodwork', 'carpintería tradicional', 'boiserie tradizionali', 'traditionelle Holzvertäfelungen', 'أعمال خشبية تقليدية', '传统木饰', '전통 목공 장식', 'традиционная деревянная отделка'),
 'zellige': _t('zellige marocain', 'Moroccan zellige', 'zellige marroquí', 'zellige marocchino', 'marokkanischer Zellige', 'زليج مغربي', '摩洛哥瓷砖拼花（zellige）', '모로코 젤리지 타일', 'марокканский зеллидж'),
 'zellige_trad': _t('zellige marocain traditionnel', 'traditional Moroccan zellige', 'zellige marroquí tradicional', 'zellige marocchino tradizionale', 'traditioneller marokkanischer Zellige', 'زليج مغربي تقليدي', '传统摩洛哥瓷砖拼花（zellige）', '모로코 전통 젤리지 타일', 'традиционный марокканский зеллидж'),
 'salon': _t('coin salon', 'sitting area', 'zona de estar', 'angolo salotto', 'Sitzecke', 'ركن جلوس', '休息区', '휴식 공간', 'гостиный уголок'),
 'salon_spacieux': _t('spacieux coin salon élégamment aménagé', 'spacious, elegantly furnished sitting area', 'amplia zona de estar elegantemente amueblada', 'ampio angolo salotto elegantemente arredato', 'großzügige, elegant eingerichtete Sitzecke', 'ركن جلوس واسع ومؤثث بأناقة', '宽敞而典雅的休息区', '우아하게 꾸며진 넓은 휴식 공간', 'просторный элегантно обставленный гостиный уголок'),
 'n_turquoise': _t('nuances turquoise', 'turquoise tones', 'tonos turquesa', 'tonalità turchesi', 'Türkistöne', 'درجات الفيروز', '青绿色调', '터키석 색조', 'бирюзовые оттенки'),
 'n_grenat': _t('nuances roses et grenat', 'pink and garnet tones', 'tonos rosas y granate', 'tonalità rosa e granato', 'Rosa- und Granattöne', 'درجات الوردي والعنابي', '粉色与石榴红色调', '핑크와 가넷 색조', 'розовые и гранатовые оттенки'),
 'n_bordeaux': _t('nuances roses et bordeaux', 'pink and burgundy tones', 'tonos rosas y burdeos', 'tonalità rosa e bordeaux', 'Rosa- und Bordeauxtöne', 'درجات الوردي والبوردو', '粉色与酒红色调', '핑크와 버건디 색조', 'розовые и бордовые оттенки'),
 'n_rose': _t('nuances roses', 'pink tones', 'tonos rosas', 'tonalità rosa', 'Rosatöne', 'درجات الوردي', '粉色调', '핑크 색조', 'розовые оттенки'),
 'n_violet': _t('nuances violettes', 'purple tones', 'tonos violeta', 'tonalità viola', 'Violetttöne', 'درجات البنفسجي', '紫色调', '보라색 색조', 'фиолетовые оттенки'),
 'n_saphir': _t('nuances bleu saphir', 'sapphire-blue tones', 'tonos azul zafiro', 'tonalità blu zaffiro', 'saphirblaue Töne', 'درجات الأزرق الياقوتي', '蓝宝石色调', '사파이어 블루 색조', 'сапфирово-синие оттенки'),
 'n_rubis': _t('nuances rouge rubis', 'ruby-red tones', 'tonos rojo rubí', 'tonalità rosso rubino', 'rubinrote Töne', 'درجات الأحمر الياقوتي', '红宝石色调', '루비 레드 색조', 'рубиново-красные оттенки'),
 'n_emeraude': _t('nuances vert émeraude', 'emerald-green tones', 'tonos verde esmeralda', 'tonalità verde smeraldo', 'smaragdgrüne Töne', 'درجات الأخضر الزمردي', '祖母绿色调', '에메랄드 그린 색조', 'изумрудно-зелёные оттенки'),
 'n_ambre': _t('décoration aux nuances ambrées', 'décor in amber tones', 'decoración en tonos ámbar', 'decorazione in tonalità ambrate', 'Dekor in Bernsteintönen', 'ديكور بدرجات العنبر', '琥珀色调装饰', '호박색 색조의 장식', 'декор в янтарных тонах'),
 'n_turq_bleu': _t('nuances bleu turquoise', 'turquoise-blue tones', 'tonos azul turquesa', 'tonalità blu turchese', 'türkisblaue Töne', 'درجات الأزرق الفيروزي', '青绿蓝色调', '터키석 블루 색조', 'бирюзово-голубые оттенки'),
}
# ---- couchage (pièces assemblées : main + sep + extra + alt)
BMAIN = {
 'king': _t('un lit King size de 180 × 200 cm', 'a King-size bed (180 × 200 cm)', 'una cama King size de 180 × 200 cm', 'un letto King size da 180 × 200 cm', 'ein Kingsize-Bett (180 × 200 cm)', 'سرير كينغ مقاس 180 × 200 سم', '一张180 × 200厘米特大床（King）', '180 × 200cm 킹 사이즈 침대', 'кровать King size 180 × 200 см'),
 'king_dais': _t('un lit King size à baldaquin de 180 × 200 cm', 'a King-size canopy bed (180 × 200 cm)', 'una cama King size con dosel de 180 × 200 cm', 'un letto King size a baldacchino da 180 × 200 cm', 'ein Kingsize-Himmelbett (180 × 200 cm)', 'سرير كينغ بأعمدة مقاس 180 × 200 سم', '一张180 × 200厘米四柱特大床（King）', '180 × 200cm 킹 사이즈 캐노피 침대', 'кровать King size с балдахином 180 × 200 см'),
 'queen160': _t('un lit Queen size de 160 × 200 cm', 'a Queen-size bed (160 × 200 cm)', 'una cama Queen size de 160 × 200 cm', 'un letto Queen size da 160 × 200 cm', 'ein Queensize-Bett (160 × 200 cm)', 'سرير كوين مقاس 160 × 200 سم', '一张160 × 200厘米大床（Queen）', '160 × 200cm 퀸 사이즈 침대', 'кровать Queen size 160 × 200 см'),
 'queen': _t('un lit Queen size', 'a Queen-size bed', 'una cama Queen size', 'un letto Queen size', 'ein Queensize-Bett', 'سرير كوين', '一张大床（Queen）', '퀸 사이즈 침대', 'кровать Queen size'),
 'superking': _t('un lit Super King size de 200 × 200 cm', 'a Super King-size bed (200 × 200 cm)', 'una cama Super King size de 200 × 200 cm', 'un letto Super King size da 200 × 200 cm', 'ein Superkingsize-Bett (200 × 200 cm)', 'سرير سوبر كينغ مقاس 200 × 200 سم', '一张200 × 200厘米超大床（Super King）', '200 × 200cm 슈퍼 킹 사이즈 침대', 'кровать Super King size 200 × 200 см'),
 'double140': _t('un lit double de 140 × 190 cm', 'a double bed (140 × 190 cm)', 'una cama doble de 140 × 190 cm', 'un letto matrimoniale da 140 × 190 cm', 'ein Doppelbett (140 × 190 cm)', 'سرير مزدوج مقاس 140 × 190 سم', '一张140 × 190厘米双人床', '140 × 190cm 더블 침대', 'двуспальная кровать 140 × 190 см'),
}
BSEP = _t(', séparable en deux lits individuels', ' that can be split into two single beds', ', séparable en dos camas individuales', ', separabile in due letti singoli', ', trennbar in zwei Einzelbetten', ' قابل للفصل إلى سريرين منفردين', '，可拆分为两张单人床', '(싱글 침대 2개로 분리 가능)', ', которую можно разделить на две односпальные')
BSEP['es'] = ', separable en dos camas individuales'
BEX = {
 1: _t(', et un lit individuel supplémentaire', ', plus one additional single bed', ', y una cama individual adicional', ', e un letto singolo aggiuntivo', ', sowie ein zusätzliches Einzelbett', '، إضافة إلى سرير منفرد واحد', '，另配一张单人床', ', 추가 싱글 침대 1개', ', и одна дополнительная односпальная кровать'),
 2: _t(', et deux lits individuels supplémentaires', ', plus two additional single beds', ', y dos camas individuales adicionales', ', e due letti singoli aggiuntivi', ', sowie zwei zusätzliche Einzelbetten', '، إضافة إلى سريرين منفردين', '，另配两张单人床', ', 추가 싱글 침대 2개', ', и две дополнительные односпальные кровати'),
}
# Les lits individuels supplémentaires des suites sont de vrais lits, aménagés en banquettes de salon en journée :
# ne jamais les qualifier de canapés-lits (aucune langue).
BDAY = {
 1: _t(', aménagé en banquette de salon en journée', ', arranged as seating in the sitting area during the day', ', dispuesta como asiento de la zona de estar durante el día', ', allestito come seduta del salotto durante il giorno', ', das tagsüber als Sitzbank in der Sitzecke dient', '، يُستخدم نهارًا مقعدًا في ركن الجلوس', '（日间布置为休息区座榻）', ' (낮에는 휴식 공간의 좌석으로 활용)', ', которая днём служит местом для сидения в гостином уголке'),
 2: _t(', aménagés en banquettes de salon en journée', ', arranged as seating in the sitting area during the day', ', dispuestas como asientos de la zona de estar durante el día', ', allestiti come sedute del salotto durante il giorno', ', die tagsüber als Sitzbänke in der Sitzecke dienen', '، يُستخدمان نهارًا مقعدين في ركن الجلوس', '（日间布置为休息区座榻）', ' (낮에는 휴식 공간의 좌석으로 활용)', ', которые днём служат местами для сидения в гостином уголке'),
}
BALT = {
 'quatre': _t(' (configuration alternative : quatre lits individuels)', ' (alternative configuration: four single beds)', ' (configuración alternativa: cuatro camas individuales)', ' (configurazione alternativa: quattro letti singoli)', ' (alternative Konfiguration: vier Einzelbetten)', ' (تهيئة بديلة: أربعة أسرّة منفردة)', '（另一种配置：四张单人床）', ' (대체 구성: 싱글 침대 4개)', ' (альтернативная конфигурация: четыре односпальные кровати)'),
 'twin': _t(' (configuration alternative : deux lits Twin)', ' (alternative configuration: two Twin beds)', ' (configuración alternativa: dos camas Twin)', ' (configurazione alternativa: due letti Twin)', ' (alternative Konfiguration: zwei Twin-Betten)', ' (تهيئة بديلة: سريران منفردان Twin)', '（另一种配置：两张Twin分床）', ' (대체 구성: 트윈 침대 2개)', ' (альтернативная конфигурация: две раздельные кровати Twin)'),
}
BLEAD = _t('Couchage : ', 'Sleeping arrangements: ', 'Camas: ', 'Letti: ', 'Betten: ', 'الأسرّة: ', '床型：', '침대: ', 'Кровати: ')
# ---- salle de bains
BTH = {
 'tub': _t('baignoire', 'bathtub', 'bañera', 'vasca da bagno', 'Badewanne', 'حوض استحمام', '浴缸', '욕조', 'ванна'),
 'tub_s': _t('petite baignoire', 'small bathtub', 'bañera pequeña', 'piccola vasca da bagno', 'kleine Badewanne', 'حوض استحمام صغير', '小型浴缸', '작은 욕조', 'небольшая ванна'),
 'shower': _t('douche', 'shower', 'ducha', 'doccia', 'Dusche', 'دش', '淋浴', '샤워', 'душ'),
 'bidet': _t('bidet', 'bidet', 'bidé', 'bidet', 'Bidet', 'بيديه', '坐浴盆', '비데', 'биде'),
 'sink1': _t('une vasque', 'one washbasin', 'un lavabo', 'un lavabo', 'ein Waschbecken', 'مغسلة واحدة', '一个洗手盆', '세면대 1개', 'одна раковина'),
 'sink2': _t('double vasque', 'double washbasin', 'doble lavabo', 'doppio lavabo', 'Doppelwaschtisch', 'مغسلة مزدوجة', '双洗手台', '더블 세면대', 'двойная раковина'),
 'hair': _t('sèche-cheveux', 'hairdryer', 'secador de pelo', 'asciugacapelli', 'Haartrockner', 'مجفف شعر', '吹风机', '헤어드라이어', 'фен'),
}
BTHLEAD = _t('Salle de bains privative : ', 'Private bathroom: ', 'Baño privado: ', 'Bagno privato: ', 'Eigenes Bad: ', 'حمام خاص: ', '独立浴室：', '전용 욕실: ', 'Собственная ванная комната: ')
# ---- équipements
CLIM = _t('climatisation et chauffage à réglage individuel', 'individually controlled air conditioning and heating', 'aire acondicionado y calefacción de control individual', 'aria condizionata e riscaldamento a regolazione individuale', 'individuell regelbare Klimaanlage und Heizung', 'تكييف وتدفئة بتحكم فردي', '可单独调节的空调与暖气', '개별 조절 가능한 냉난방', 'кондиционер и отопление с индивидуальной регулировкой')
TVF = _t('télévision à écran plat', 'flat-screen television', 'televisión de pantalla plana', 'televisore a schermo piatto', 'Flachbildfernseher', 'تلفزيون بشاشة مسطحة', '平板电视', '평면 TV', 'телевизор с плоским экраном')
TV32 = _t('télévision à écran plat de 32 pouces', '32-inch flat-screen television', 'televisión de pantalla plana de 32 pulgadas', 'televisore a schermo piatto da 32 pollici', '32-Zoll-Flachbildfernseher', 'تلفزيون بشاشة مسطحة مقاس 32 بوصة', '32英寸平板电视', '32인치 평면 TV', '32-дюймовый телевизор с плоским экраном')
EQ = {
 'fridge': _t('mini-réfrigérateur', 'mini refrigerator', 'pequeña nevera', 'mini-frigorifero', 'kleiner Kühlschrank', 'ثلاجة صغيرة', '小型冰箱', '소형 냉장고', 'мини-холодильник'),
 'desk': _t('bureau', 'desk', 'escritorio', 'scrivania', 'Schreibtisch', 'مكتب', '书桌', '책상', 'рабочий стол'),
 'safe': _t('coffre-fort', 'safe', 'caja fuerte', 'cassaforte', 'Safe', 'خزنة', '保险箱', '금고', 'сейф'),
 'wifi': _t('Wi-Fi gratuit', 'free Wi-Fi', 'Wi-Fi gratuito', 'Wi-Fi gratuito', 'kostenloses WLAN', 'واي فاي مجاني', '免费无线网络', '무료 Wi-Fi', 'бесплатный Wi-Fi'),
 'bkf': _t('petit-déjeuner inclus', 'breakfast included', 'desayuno incluido', 'colazione inclusa', 'Frühstück inklusive', 'الفطور مشمول', '含早餐', '조식 포함', 'завтрак включён'),
 'robes': _t('peignoirs mis gracieusement à disposition pendant le séjour', 'complimentary bathrobes provided for use during your stay', 'albornoces de cortesía a su disposición durante la estancia', 'accappatoi messi gratuitamente a disposizione durante il soggiorno', 'Bademäntel stehen Ihnen während Ihres Aufenthalts kostenfrei zur Verfügung', 'أرواب استحمام متاحة للاستخدام مجانًا طوال مدة الإقامة', '住宿期间免费提供浴袍供您使用', '숙박 기간 동안 가운을 무료로 이용하실 수 있습니다', 'банные халаты предоставляются бесплатно на время проживания'),
}
EQLEAD = _t('Équipements : ', 'Amenities: ', 'Servicios: ', 'Servizi: ', 'Ausstattung: ', 'المرافق: ', '设施：', '편의시설: ', 'Удобства: ')
BALC = _t('balcon privatif', 'private balcony', 'balcón privado', 'balcone privato', 'Privatbalkon', 'شرفة خاصة', '私人阳台', '전용 발코니', 'собственный балкон')
COMPACT = _t('Chambre compacte, pensée pour un séjour simple et confortable.', 'A compact room, designed for a simple and comfortable stay.', 'Habitación compacta, pensada para una estancia sencilla y confortable.', 'Camera compatta, pensata per un soggiorno semplice e confortevole.', 'Kompaktes Zimmer für einen einfachen, komfortablen Aufenthalt.', 'غرفة مدمجة مصممة لإقامة بسيطة ومريحة.', '紧凑型客房，适合简约舒适的住宿。', '간결하고 편안한 숙박을 위한 아담한 객실입니다.', 'Компактный номер для простого и комфортного отдыха.')
SPACIOUS = _t('La plus spacieuse des suites du Grand Alcazar.', "The most spacious of the Grand Alcazar's suites.", 'La más espaciosa de las suites del Grand Alcazar.', 'La più spaziosa tra le suite del Grand Alcazar.', 'Die geräumigste Suite des Grand Alcazar.', 'أوسع أجنحة Le Grand Alcazar.', 'Le Grand Alcazar最宽敞的套房。', 'Le Grand Alcazar에서 가장 넓은 스위트입니다.', 'Самый просторный люкс Le Grand Alcazar.')

INTRO = {
 'suite-emeraude': _t('Une suite majestueuse aux teintes émeraude.', 'A majestic suite in emerald tones.', 'Una suite majestuosa en tonos esmeralda.', 'Una suite maestosa dalle tonalità smeraldo.', 'Eine majestätische Suite in Smaragdtönen.', 'جناح مهيب بدرجات الزمرد.', '一间笼罩在祖母绿色调中的华丽套房。', '에메랄드빛 색조로 물든 웅장한 스위트.', 'Величественный люкс в изумрудных тонах.'),
 'suite-ambre': _t('Une suite chaleureuse aux nuances ambrées.', 'A warm suite in amber tones.', 'Una suite cálida en tonos ámbar.', 'Una suite calda dalle tonalità ambrate.', 'Eine warmherzige Suite in Bernsteintönen.', 'جناح دافئ بدرجات العنبر.', '琥珀色调营造温暖氛围的套房。', '호박색 색조가 따뜻함을 더하는 스위트.', 'Тёплый люкс в янтарных тонах.'),
 'suite-turquoise': _t('Notre Suite Signature, toute en nuances turquoise.', 'Our Signature Suite, bathed in turquoise tones.', 'Nuestra Suite Signature, bañada en tonos turquesa.', 'La nostra Suite Signature, immersa nelle tonalità turchesi.', 'Unsere Signature-Suite in Türkistönen.', 'جناحنا المميز بدرجات الفيروز.', '我们的特色套房，浸润在青绿色调之中。', '터키석 빛깔로 물든 저희의 시그니처 스위트.', 'Наш фирменный люкс в бирюзовых тонах.'),
 'suite-rubis': _t('Notre suite lune de miel, un décor romantique digne des Mille et Une Nuits.', 'Our honeymoon suite, a romantic setting worthy of the Thousand and One Nights.', 'Nuestra suite de luna de miel, un decorado romántico digno de Las Mil y Una Noches.', "La nostra suite luna di miele, un'atmosfera romantica degna de Le Mille e una Notte.", 'Unsere Flitterwochensuite, ein romantisches Ambiente, würdig von Tausendundeiner Nacht.', 'جناح شهر العسل لدينا، ديكور رومانسي يليق بألف ليلة وليلة.', '我们的蜜月套房，营造出堪比《一千零一夜》的浪漫氛围。', '천일야화에 견줄 만한 로맨틱한 분위기의 허니문 스위트.', 'Наш люкс для медового месяца — романтическая атмосфера, достойная «Тысячи и одной ночи».'),
 'suite-saphir': _t('Une suite Premium aux nuances bleu saphir, à hauteur de terrasse.', 'A Premium suite in sapphire-blue tones, at terrace level.', 'Una suite Premium en tonos azul zafiro, a la altura de la terraza.', "Una suite Premium dalle tonalità blu zaffiro, all'altezza della terrazza.", 'Eine Premium-Suite in Saphirblau, auf Terrassenhöhe.', 'جناح بريميوم بدرجات الأزرق الياقوتي، على مستوى التراس.', '位于露台层、以蓝宝石色调为主的尊贵套房。', '테라스 높이에 자리한 사파이어 블루 색조의 프리미엄 스위트.', 'Люкс Премиум в сапфирово-синих тонах на уровне террасы.'),
 'suite-junior-violette': _t('Une Junior Suite aux nuances violettes.', 'A Junior Suite in purple tones.', 'Una Junior Suite en tonos violeta.', 'Una Junior Suite dalle tonalità viola.', 'Eine Junior-Suite in Violetttönen.', 'جناح جونيور بدرجات البنفسجي.', '一间笼罩在紫色调中的小型套房。', '보라색 색조의 주니어 스위트.', 'Полулюкс в фиолетовых тонах.'),
 'chambre-lilas': _t('Un petit refuge pour le voyageur seul.', 'A small retreat for the solo traveller.', 'Un pequeño refugio para el viajero en solitario.', 'Un piccolo rifugio per il viaggiatore solo.', 'Ein kleines Refugium für Alleinreisende.', 'ملاذ صغير للمسافر المنفرد.', '为独自旅行者准备的小小栖身之所。', '홀로 여행하는 분을 위한 아담한 안식처.', 'Небольшое убежище для путешественника в одиночку.'),
 # introductions historiques conservées (formulations déjà validées, sans fait chiffré)
 'suite-diamant': _t("L'élégance au cœur de la maison.", 'Elegance at the heart of the house.', 'La elegancia en el corazón de la casa.', "L'eleganza nel cuore della casa.", 'Eleganz im Herzen des Hauses.', 'الأناقة في قلب الدار.', '典雅坐落于宅邸核心。', '저택 중심부의 우아함.', 'Элегантность в сердце дома.'),
 'suite-moulay-driss': _t('La majesté des grandes demeures fassies.', "The majesty of Fez's grand residences.", 'La majestuosidad de las grandes mansiones fasíes.', 'La maestosità delle grandi dimore fassi.', 'Die Majestät der großen fassischen Herrenhäuser.', 'جلال الدور الفاسية الكبرى.', '非斯名邸的庄严气度。', '페스 대저택의 위엄.', 'Величие больших фесских особняков.'),
 'suite-lalla-meriem': _t("Un héritage d'élégance et de raffinement.", 'A legacy of elegance and refinement.', 'Un legado de elegancia y refinamiento.', "Un'eredità di eleganza e raffinatezza.", 'Ein Erbe von Eleganz und Raffinesse.', 'إرث من الأناقة والرقي.', '典雅与精致的传承。', '우아함과 세련됨의 유산.', 'Наследие элегантности и изысканности.'),
 'suite-dahlia': _t('La douceur des couleurs, le charme des traditions.', 'The softness of colour, the charm of tradition.', 'La suavidad de los colores, el encanto de las tradiciones.', 'La dolcezza dei colori, il fascino delle tradizioni.', 'Die Sanftheit der Farben, der Charme der Traditionen.', 'رقة الألوان، وسحر التقاليد.', '柔美色调，传统魅力。', '부드러운 색감, 전통의 매력.', 'Нежность красок, очарование традиций.'),
 'suite-grenat': _t('Une parenthèse intime au-dessus de la médina.', 'An intimate retreat above the medina.', 'Un paréntesis íntimo sobre la medina.', 'Una parentesi intima sopra la medina.', 'Eine intime Auszeit über der Medina.', 'استراحة حميمية فوق المدينة العتيقة.', '麦地那之上的静谧时光。', '메디나 위의 아늑한 쉼표.', 'Уединение над мединой.'),
 'chambre-grenadine': _t('Un cocon aux nuances délicates.', 'A cocoon in delicate shades.', 'Un capullo de matices delicados.', 'Un bozzolo dalle sfumature delicate.', 'Ein Kokon in zarten Farbtönen.', 'شرنقة بدرجات رقيقة.', '柔情色调的温馨小巢。', '섬세한 색조로 감싸인 아늑한 공간.', 'Кокон в нежных тонах.'),
 'chambre-lotus': _t("Le charme de l'essentiel.", 'The charm of simplicity.', 'El encanto de lo esencial.', "Il fascino dell'essenziale.", 'Der Charme des Wesentlichen.', 'سحر البساطة.', '返璞归真的魅力。', '본질의 매력.', 'Очарование простоты.'),
}

# ---- fiche par chambre : (étage, vue, [arch...], literie, [salle de bains...], équipements, extras)
# Hauteurs exactes sous plafond, en mètres (validation du propriétaire, 16/12/2026) — source unique.
CEILING = {
 **dict.fromkeys(('suite-ambre', 'suite-emeraude', 'suite-rubis', 'suite-turquoise', 'suite-moulay-driss', 'suite-lalla-meriem', 'suite-diamant'), 6),
 **dict.fromkeys(('suite-saphir', 'suite-dahlia', 'suite-grenat', 'chambre-grenadine'), 4),
 **dict.fromkeys(('suite-junior-violette', 'chambre-lilas', 'chambre-lotus'), 2.5),
}
CEILING_KEY = {6: 'h6', 4: 'h4', 2.5: 'h25'}
SPEC = {
 'suite-moulay-driss':  dict(view='patio_bassin', arch=['c_peint', 'o_platre', 'n_turquoise', 'zellige', 'salon_spacieux'], bed=('king', True, 2, 'quatre'),
                             bth=['tub_s', 'sink2', 'bidet', 'hair'], eq='suite', robes=True, spacious=True),
 'suite-lalla-meriem':  dict(view='patio_bassin', arch=['c_peint', 'o_platre', 'zellige', 'salon'], bed=('king_dais', True, 2, 'quatre'),
                             bth=['tub_s', 'sink1', 'bidet', 'hair'], eq='suite'),
 'suite-diamant':       dict(view='patio_bassin', arch=['c_peint', 'zellige_trad', 'salon'], bed=('king_dais', True, 2, 'quatre'),
                             bth=['shower', 'hair'], eq='suite'),
 'suite-saphir':        dict(view='terrasse_medina', loc_short=True, arch=['c_sculpte_main', 'zellige_trad', 'salon'], bed=('king', False, 2, None),
                             bth=['tub', 'bidet', 'hair'], eq='suite'),
 'suite-turquoise':     dict(view='patio', arch=['c_peint', 'zellige', 'salon'], bed=('queen160', False, 1, None),
                             bth=['tub', 'bidet', 'hair'], eq='suite'),
 'suite-rubis':         dict(view='patio', arch=['c_sculpte', 'zellige', 'salon'], bed=('king_dais', False, 2, None),
                             bth=['tub', 'bidet', 'hair'], eq='suite'),
 'suite-emeraude':      dict(view='patio', arch=['c_bois', 'zellige', 'salon'], bed=('queen160', False, 2, None),
                             bth=['tub', 'bidet', 'hair'], eq='suite'),
 'suite-ambre':         dict(view='patio', arch=['boiseries', 'zellige', 'salon'], bed=('superking', False, 1, None),
                             bth=['tub', 'bidet', 'hair'], eq='suite'),
 'suite-grenat':        dict(view='balcon_medina', arch=['c_platre_sc', 'n_grenat', 'zellige', 'salon', 'BALC'], bed=('king', True, 2, 'quatre'),
                             bth=['tub_s', 'sink1', 'hair'], eq='suite'),
 'suite-dahlia':        dict(view='terrasse', loc_short=True, arch=['c_peint', 'n_bordeaux', 'zellige', 'salon'], bed=('king', True, 2, 'quatre'),
                             bth=['tub_s', 'sink1', 'hair'], eq='suite'),
 'suite-junior-violette': dict(view='patio', arch=['c_bois', 'boiseries', 'zellige', 'salon'], bed=('queen', False, 0, None),
                             bth=['shower'], eq='basic'),
 'chambre-grenadine':   dict(view=None, arch=['n_rose', 'c_platre', 'zellige'], bed=('queen', True, 0, 'twin'),
                             bth=['tub_s', 'sink1', 'hair'], eq='basic'),
 'chambre-lotus':       dict(view='patio_bassin', arch=['c_rustique'], bed=('queen160', True, 0, 'twin'),
                             bth=['shower', 'hair'], eq='small', compact=True),
 'chambre-lilas':       dict(view='patio', arch=['c_rustique'], bed=('double140', False, 0, None),
                             bth=['shower', 'hair'], eq='small', compact=True),
}
FLOORS = {'suite-moulay-driss': 'f2', 'suite-lalla-meriem': 'f2', 'suite-diamant': 'ground', 'suite-saphir': 'f3', 'suite-turquoise': 'f2',
          'suite-rubis': 'f2', 'suite-emeraude': 'ground', 'suite-ambre': 'ground', 'suite-grenat': 'f3', 'suite-dahlia': 'f3',
          'suite-junior-violette': 'f1', 'chambre-grenadine': 'f3', 'chambre-lotus': 'f1', 'chambre-lilas': 'f1'}

def _cap(s):
    return s[:1].upper() + s[1:] if s else s

def build_desc(slug, l):
    sp = SPEC[slug]
    sep, end = SEP[l], END[l]
    out = [INTRO[slug][l]]
    if sp.get('spacious'): out.append(SPACIOUS[l])
    base = LOC[FLOORS[slug]][l]
    if sp.get('loc_short'):  # l'étage seul : la vue (terrasse) dit déjà « à hauteur de terrasse »
        base = '4층에 위치하며' if l == 'ko' else base.split(sep)[0]
    loc = base + ((sep + VIEW[sp['view']][l]) if sp['view'] else '')
    if l == 'ko' and not sp['view']: loc = loc[:-2] + '합니다'  # « …에 위치하며 » → « …에 위치합니다 »
    out.append(_cap(loc) + end)
    arch = [(BALC[l] if k == 'BALC' else ARCH[k][l]) for k in [CEILING_KEY[CEILING[slug]]] + sp['arch']]
    out.append(_cap(sep.join(arch)) + end)
    if sp.get('compact'): out.append(COMPACT[l])
    kind, sepbl, extra, alt = sp['bed']
    b = BMAIN[kind][l] + (BSEP[l] if sepbl else '') + (BEX[extra][l] + BDAY[extra][l] if extra else '') + (BALT[alt][l] if alt else '')
    out.append(BLEAD[l] + b + end)
    out.append(BTHLEAD[l] + sep.join(BTH[k][l] for k in sp['bth']) + end)
    clim = CLIM[l]
    if sp['eq'] == 'suite':
        items = [clim, TVF[l]] + [EQ[k][l] for k in ('fridge', 'desk', 'safe', 'wifi')]
    elif sp['eq'] == 'basic':
        items = [clim, TVF[l], EQ['safe'][l], EQ['wifi'][l]]
    else:
        items = [clim, TV32[l], EQ['safe'][l], EQ['wifi'][l]]
    items.append(EQ['bkf'][l])
    if sp.get('robes'): items.append(EQ['robes'][l])
    out.append(EQLEAD[l] + sep.join(items) + end)
    return JOIN[l].join(out)

def all_desc(slug):
    return {l: build_desc(slug, l) for l in LANGS}
