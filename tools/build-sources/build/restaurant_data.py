# -*- coding: utf-8 -*-
"""Données centralisées de la page Restaurant « Saveurs de Fès », 9 langues.
Source : cahier « LE GRAND ALCAZAR — LOT CONSOLIDÉ DE FINALISATION COMMERCIALE » §2, validé
par Othmane (30/11/2026) — texte intégral conservé dans tools/build-sources/COMMERCIAL_SPECIFICATIONS.md.
Remplace l'ancien tarif Table d'hôtes à 480 MAD (devenu 495 MAD) et l'ancienne grille de plats
sans menu structuré (_restructure_restaurant), par les deux menus réels du cahier.
"""

from rooms_data import LANGS, _t

SURTITLE = _t('L’ART DE LA TABLE FASSIE', 'THE ART OF FASSI DINING', 'EL ARTE DE LA MESA FASSÍ',
              'L’ARTE DELLA TAVOLA FASSI', 'DIE KUNST DER FASSISCHEN TAFEL', 'فن المائدة الفاسية',
              '非斯餐桌艺术', '페스 미식의 예술', 'ИСКУССТВО ФЕССКОЙ ТРАПЕЗЫ')

TITLE = _t('Saveurs de Fès', 'Flavours of Fez', 'Sabores de Fez', 'Sapori di Fès', 'Aromen von Fès',
           'نكهات فاس', '非斯风味', '페스의 맛', 'Вкусы Феса')

SIGNATURE = _t('Une cuisine de mémoire et de partage', 'A cuisine of memory and sharing',
                'Una cocina de memoria y de compartir', 'Una cucina di memoria e condivisione',
                'Eine Küche der Erinnerung und des Teilens', 'مطبخ الذاكرة والمشاركة',
                '承载记忆与分享的美食', '기억과 나눔의 요리', 'Кухня памяти и единения')

INTRO = _t(
 "Au Grand Alcazar, la table est une invitation à découvrir l’âme de Fès à travers ses saveurs, ses traditions et son art de recevoir.\n\nNotre cuisine rend hommage au patrimoine gastronomique fassi, à la richesse de ses recettes et aux gestes transmis de génération en génération.\n\nDes premiers instants du petit-déjeuner aux plaisirs d’un dîner traditionnel, chaque repas est pensé comme un moment de découverte, de convivialité et de partage.",
 "At Le Grand Alcazar, the table is an invitation to discover the soul of Fez through its flavours, its traditions and its art of hospitality.\n\nOur cuisine pays tribute to Fassi culinary heritage, to the richness of its recipes and to gestures passed down from generation to generation.\n\nFrom the first moments of breakfast to the pleasures of a traditional dinner, every meal is designed as a moment of discovery, conviviality and sharing.",
 "En Le Grand Alcazar, la mesa es una invitación a descubrir el alma de Fez a través de sus sabores, sus tradiciones y su arte de recibir.\n\nNuestra cocina rinde homenaje al patrimonio gastronómico fasí, a la riqueza de sus recetas y a los gestos transmitidos de generación en generación.\n\nDesde los primeros instantes del desayuno hasta los placeres de una cena tradicional, cada comida está pensada como un momento de descubrimiento, convivencia y encuentro.",
 "Al Grand Alcazar, la tavola è un invito a scoprire l’anima di Fès attraverso i suoi sapori, le sue tradizioni e la sua arte dell’accoglienza.\n\nLa nostra cucina rende omaggio al patrimonio gastronomico fassi, alla ricchezza delle sue ricette e ai gesti tramandati di generazione in generazione.\n\nDai primi istanti della colazione ai piaceri di una cena tradizionale, ogni pasto è pensato come un momento di scoperta, convivialità e condivisione.",
 "Im Le Grand Alcazar ist die Tafel eine Einladung, die Seele von Fès durch ihre Aromen, ihre Traditionen und ihre Gastfreundschaft zu entdecken.\n\nUnsere Küche würdigt das kulinarische Erbe von Fès, den Reichtum seiner Rezepte und die von Generation zu Generation weitergegebenen Handgriffe.\n\nVon den ersten Momenten des Frühstücks bis zu den Freuden eines traditionellen Abendessens ist jede Mahlzeit als ein Moment der Entdeckung, der Geselligkeit und des Teilens gedacht.",
 "في Le Grand Alcazar، تُعدّ المائدة دعوة لاكتشاف روح فاس من خلال نكهاتها وتقاليدها وفن الضيافة فيها.\n\nيكرّم مطبخنا التراث الغذائي الفاسي، وثراء وصفاته، والحركات المتوارثة جيلاً بعد جيل.\n\nمن أولى لحظات الفطور إلى متع عشاء تقليدي، صُمّمت كل وجبة لتكون لحظة اكتشاف وأُلفة ومشاركة.",
 "在Le Grand Alcazar，餐桌是一场邀约，带您通过风味、传统与待客之道，探索非斯的灵魂。\n\n我们的料理向非斯美食传统致敬，致敬其丰富的食谱与世代相传的烹饪技艺。\n\n从清晨的早餐时光到传统晚宴的愉悦，每一餐都被精心设计为探索、交流与分享的时刻。",
 "Le Grand Alcazar에서 식탁은 맛과 전통, 환대의 기술을 통해 페스의 영혼을 발견하는 초대장과도 같습니다.\n\n저희 요리는 페스의 미식 유산과 풍부한 레시피, 그리고 세대를 거쳐 전해 내려온 손길에 경의를 표합니다.\n\n아침 식사의 첫 순간부터 전통 만찬의 즐거움까지, 모든 식사는 발견과 친밀함, 나눔의 순간으로 설계됩니다.",
 "В Le Grand Alcazar трапеза — это приглашение открыть душу Феса через его вкусы, традиции и искусство гостеприимства.\n\nНаша кухня отдает дань кулинарному наследию Феса, богатству его рецептов и приемам, передаваемым из поколения в поколение.\n\nОт первых мгновений завтрака до удовольствия традиционного ужина каждая трапеза задумана как момент открытия, душевности и единения.")

# ---------------------------------------------------------------------------
# Horaires (cahier §2)
# ---------------------------------------------------------------------------

HOURS_BULLETS = [
 _t('Petit-déjeuner : tous les jours de 7h00 à 12h00.', 'Breakfast: every day from 7:00 am to 12:00 pm.',
    'Desayuno: todos los días de 7:00 a 12:00 h.', 'Colazione: tutti i giorni dalle 7:00 alle 12:00.',
    'Frühstück: täglich von 7:00 bis 12:00 Uhr.', 'الفطور: يوميًا من الساعة 7:00 صباحًا حتى 12:00 ظهرًا.',
    '早餐：每日7:00至12:00。', '조식: 매일 오전 7시~오후 12시.', 'Завтрак: ежедневно с 7:00 до 12:00.'),
 _t('Déjeuner et dîner : service continu de 12h00 à minuit.', 'Lunch and dinner: continuous service from 12:00 pm to midnight.',
    'Comida y cena: servicio continuo de 12:00 h a medianoche.', 'Pranzo e cena: servizio continuo dalle 12:00 a mezzanotte.',
    'Mittag- und Abendessen: durchgehender Service von 12:00 Uhr bis Mitternacht.',
    'الغداء والعشاء: خدمة متواصلة من 12:00 ظهرًا حتى منتصف الليل.', '午餐与晚餐：12:00至午夜连续供应。',
    '점심 및 저녁: 낮 12시부터 자정까지 연속 서비스.', 'Обед и ужин: непрерывное обслуживание с 12:00 до полуночи.'),
 _t('Restaurant accessible aux résidents et aux visiteurs extérieurs.', 'The restaurant is open to both hotel guests and outside visitors.',
    'Restaurante accesible a los huéspedes y a los visitantes externos.', 'Ristorante accessibile sia agli ospiti che ai visitatori esterni.',
    'Das Restaurant steht sowohl Hausgästen als auch externen Besuchern offen.',
    'المطعم متاح لنزلاء الدار وللزوار الخارجيين على حد سواء.', '餐厅同时对入住客人及外部访客开放。',
    '레스토랑은 투숙객과 외부 방문객 모두 이용 가능합니다.', 'Ресторан открыт как для гостей дома, так и для внешних посетителей.'),
 _t('Réservation préalable obligatoire pour le déjeuner et le dîner.', 'Advance reservation required for lunch and dinner.',
    'Reserva previa obligatoria para la comida y la cena.', 'Prenotazione anticipata obbligatoria per pranzo e cena.',
    'Vorherige Reservierung für Mittag- und Abendessen erforderlich.', 'الحجز المسبق إلزامي لتناول الغداء والعشاء.',
    '午餐和晚餐均需提前预订。', '점심과 저녁 식사는 사전 예약이 필수입니다.', 'Для обеда и ужина обязательно предварительное бронирование.'),
 _t('Nous adaptons nos plats à vos allergies et restrictions alimentaires dans la mesure du possible.',
    'We adapt our dishes to accommodate food allergies and dietary restrictions whenever possible.',
    'Siempre que sea posible, adaptamos los platos a sus alergias y restricciones alimentarias.',
    'Quando possibile, adattiamo i piatti alle vostre allergie e restrizioni alimentari.',
    'Bei Lebensmittelallergien und besonderen Ernährungsbedürfnissen passen wir unsere Gerichte nach Möglichkeit an.',
    'نعدّل أطباقنا قدر الإمكان بما يراعي الحساسية الغذائية والقيود على نظامكم الغذائي.',
    '如您有食物过敏或饮食禁忌，我们会尽可能调整菜品。',
    '식품 알레르기나 식이 제한이 있는 경우 가능한 범위에서 요리를 조정해 드립니다.',
    'По возможности мы адаптируем блюда с учётом пищевых аллергий и ограничений в питании.'),
]

MENU_DIET = _t('Signalez-nous vos allergies ou restrictions alimentaires à la réservation. Notre équipe vous confirmera les adaptations possibles.',
    'Please let us know about any food allergies or dietary restrictions when booking. Our team will confirm which adjustments we can make.',
    'Al reservar, indíquenos si tiene alergias o restricciones alimentarias. Nuestro equipo le confirmará qué adaptaciones son posibles.',
    'Segnalateci eventuali allergie o restrizioni alimentari al momento della prenotazione. Il nostro staff vi confermerà quali modifiche sono possibili.',
    'Bitte teilen Sie uns bei der Reservierung Ihre Lebensmittelallergien oder besonderen Ernährungsbedürfnisse mit. Unser Team bestätigt Ihnen, welche Anpassungen möglich sind.',
    'يرجى إبلاغنا عند الحجز بأي حساسية غذائية أو قيود على نظامكم الغذائي. سيؤكد لكم فريقنا التعديلات الممكنة.',
    '预订时请告知我们您的食物过敏情况或饮食禁忌。我们的团队会与您确认可以做哪些调整。',
    '예약 시 식품 알레르기나 식이 제한 사항을 알려 주세요. 가능한 변경 사항을 안내해 드립니다.',
    'При бронировании сообщите нам о пищевых аллергиях или ограничениях в питании. Мы уточним, какие изменения возможны.')

# ---------------------------------------------------------------------------
# Les 6 sections éditoriales (cahier §2, « Présentation »)
# ---------------------------------------------------------------------------

SECTION_HEADINGS = [
 _t('Saveurs de Fès', 'Flavours of Fez', 'Sabores de Fez', 'Sapori di Fès', 'Aromen von Fès',
    'نكهات فاس', '非斯风味', '페스의 맛', 'Вкусы Феса'),
 _t('Le réveil des sens — petit-déjeuner', 'An awakening of the senses — breakfast',
    'El despertar de los sentidos — desayuno', 'Il risveglio dei sensi — colazione',
    'Das Erwachen der Sinne — Frühstück', 'استيقاظ الحواس — الفطور', '感官的苏醒——早餐',
    '감각의 깨어남 — 조식', 'Пробуждение чувств — завтрак'),
 _t('À la table du Grand Alcazar — déjeuner et dîner', 'At the table of Le Grand Alcazar — lunch and dinner',
    'En la mesa de Le Grand Alcazar — comida y cena', 'Alla tavola del Grand Alcazar — pranzo e cena',
    'Am Tisch des Grand Alcazar — Mittag- und Abendessen', 'على مائدة Grand Alcazar — الغداء والعشاء',
    '在Grand Alcazar的餐桌上——午餐与晚餐', 'Grand Alcazar의 식탁에서 — 점심과 저녁',
    'За столом Grand Alcazar — обед и ужин'),
 _t('Deux menus, une même passion', 'Two menus, one shared passion', 'Dos menús, una misma pasión',
    'Due menu, un’unica passione', 'Zwei Menüs, eine gemeinsame Leidenschaft', 'قائمتان، شغف واحد',
    '两款菜单，同一份热忱', '두 가지 메뉴, 하나의 열정', 'Два меню, одна страсть'),
 _t('Une table ouverte à tous', 'A table open to all', 'Una mesa abierta a todos', 'Una tavola aperta a tutti',
    'Eine Tafel, die allen offensteht', 'مائدة مفتوحة للجميع', '一张向所有人敞开的餐桌', '모두에게 열린 식탁',
    'Ресторан открыт для всех'),
 _t('Réservation', 'Reservations', 'Reservas', 'Prenotazioni', 'Reservierung', 'الحجز', '预订', '예약',
    'Бронирование'),
]

BREAKFAST_TEXT = _t(
 "Chaque matin de 7h00 à 12h00, le petit-déjeuner du Grand Alcazar vous accueille pour un premier moment de douceur, au rythme de la maison.",
 "Every morning from 7:00 am to 12:00 pm, breakfast at Le Grand Alcazar welcomes you for a gentle first moment, at the pace of the house.",
 "Cada mañana de 7:00 a 12:00 h, el desayuno de Le Grand Alcazar le recibe para un primer momento de dulzura, al ritmo de la casa.",
 "Ogni mattina dalle 7:00 alle 12:00, la colazione del Grand Alcazar vi accoglie per un primo momento di dolcezza, al ritmo della maison.",
 "Jeden Morgen von 7:00 bis 12:00 Uhr empfängt Sie das Frühstück im Le Grand Alcazar zu einem sanften ersten Moment, im Rhythmus des Hauses.",
 "كل صباح من الساعة 7:00 حتى 12:00، يستقبلكم فطور Le Grand Alcazar للحظة أولى من الرقة، على إيقاع الدار.",
 "每天早上7:00至12:00，Le Grand Alcazar的早餐以家一般的节奏，迎接您开启温柔的一天。",
 "매일 아침 7시부터 12시까지, Le Grand Alcazar의 조식은 리아드만의 느긋한 리듬 속에서 포근한 하루의 시작을 맞이합니다.",
 "Каждое утро с 7:00 до 12:00 завтрак в Le Grand Alcazar встречает вас первым нежным моментом дня, в ритме дома.")

LUNCHDINNER_TEXT = _t(
 "De midi à minuit, en service continu, découvrez nos deux menus au déjeuner comme au dîner. Réservation préalable obligatoire.",
 "From noon to midnight, in continuous service, discover our two menus for lunch and for dinner. Advance reservation required.",
 "De mediodía a medianoche, en servicio continuo, descubra nuestros dos menús tanto en la comida como en la cena. Reserva previa obligatoria.",
 "Da mezzogiorno a mezzanotte, con servizio continuo, scoprite i nostri due menu sia a pranzo sia a cena. Prenotazione anticipata obbligatoria.",
 "Von mittags bis Mitternacht, im durchgehenden Service, entdecken Sie unsere beiden Menüs mittags wie abends. Vorherige Reservierung erforderlich.",
 "من الظهر حتى منتصف الليل، في خدمة متواصلة، اكتشفوا قائمتينا في الغداء والعشاء. الحجز المسبق إلزامي.",
 "从中午到午夜连续供应，午餐与晚餐均可品尝我们的两款菜单。需提前预订。",
 "정오부터 자정까지 연속 서비스로, 점심과 저녁 모두 저희의 두 가지 메뉴를 만나보실 수 있습니다. 사전 예약 필수.",
 "С полудня до полуночи, в режиме непрерывного обслуживания, откройте для себя оба наших меню на обед и на ужин. Предварительное бронирование обязательно.")

OPEN_TO_ALL_TEXT = _t(
 "Notre restaurant accueille aussi bien les résidents du Grand Alcazar que les visiteurs extérieurs, dans le même cadre intimiste et la même attention.",
 "Our restaurant welcomes both Le Grand Alcazar's hotel guests and outside visitors, in the same intimate setting and with the same care.",
 "Nuestro restaurante recibe tanto a los huéspedes de Le Grand Alcazar como a los visitantes externos, en el mismo entorno íntimo y con la misma atención.",
 "Il nostro ristorante accoglie sia gli ospiti del Grand Alcazar sia i visitatori esterni, nella stessa atmosfera intima e con la stessa cura.",
 "Unser Restaurant empfängt sowohl die Hausgäste des Le Grand Alcazar als auch externe Besucher, im selben intimen Rahmen und mit derselben Aufmerksamkeit.",
 "يستقبل مطعمنا نزلاء Le Grand Alcazar والزوار الخارجيين على حد سواء، في الأجواء الحميمية ذاتها وبنفس الاهتمام.",
 "我们的餐厅同样欢迎Le Grand Alcazar的入住客人与外部访客，在同样私密典雅的氛围中，提供同等用心的款待。",
 "저희 레스토랑은 Le Grand Alcazar 투숙객과 외부 방문객 모두를, 동일하게 아늑한 공간과 변함없는 정성으로 맞이합니다.",
 "Наш ресторан принимает как гостей дома Le Grand Alcazar, так и внешних посетителей — в той же камерной атмосфере и с тем же вниманием.")

MENUS_SIGNATURE = _t('À chacun son voyage gourmand', 'A culinary journey for everyone',
                      'A cada cual su viaje gastronómico', 'A ognuno il proprio viaggio gourmand',
                      'Jedem seine eigene kulinarische Reise', 'لكلّ منكم رحلته الذوقية الخاصة',
                      '属于每个人的美食之旅', '각자만의 미식 여행', 'У каждого своё гастрономическое путешествие')

# ---------------------------------------------------------------------------
# Les deux menus (cahier §2 — contenu factuel exact, ne pas modifier sans validation)
# ---------------------------------------------------------------------------

MENU_DECOUVERTE_NAME = _t('Menu Découverte', 'Discovery Menu', 'Menú Descubrimiento', 'Menu Scoperta',
                          'Entdeckungsmenü', 'قائمة الاكتشاف', '探索菜单', '디스커버리 메뉴', 'Меню «Открытие»')

MENU_TABLEHOTES_NAME = _t('Menu Table d’Hôtes', 'Table d’Hôtes Menu', 'Menú Table d’Hôtes', 'Menu Table d’Hôtes',
                           'Table d’Hôtes-Menü', 'قائمة مائدة الضيوف', 'Table d’Hôtes 菜单', '가정식 정찬 메뉴',
                           'Меню «Table d’Hôtes»')

PRICE_PER_PERSON = _t('par personne', 'per person', 'por persona', 'a persona', 'pro Person',
                       'للشخص الواحد', '每位', '1인당', 'с человека')

LABEL_STARTER = _t('Entrée', 'Starter', 'Entrante', 'Antipasto', 'Vorspeise', 'المقبلات', '前菜', '애피타이저', 'Закуска')
LABEL_STARTERS = _t('Entrées', 'Starters', 'Entrantes', 'Antipasti', 'Vorspeisen', 'المقبلات', '前菜', '애피타이저', 'Закуски')
LABEL_MAIN = _t('Plat principal — un plat au choix', 'Main course — choice of one', 'Plato principal — uno a elegir',
                 'Piatto principale — a scelta', 'Hauptgericht — zur Wahl', 'الطبق الرئيسي — اختيار واحد',
                 '主菜——可选其一', '메인 요리 — 택 1', 'Основное блюдо — на выбор')
LABEL_DESSERT = _t('Dessert — un dessert au choix', 'Dessert — choice of one', 'Postre — uno a elegir',
                    'Dessert — a scelta', 'Dessert — zur Wahl', 'الحلوى — اختيار واحد', '甜点——可选其一',
                    '디저트 — 택 1', 'Десерт — на выбор')
LABEL_DRINKS = _t('Boissons incluses', 'Drinks included', 'Bebidas incluidas', 'Bevande incluse',
                   'Inklusive Getränke', 'المشروبات المشمولة', '含饮品', '포함 음료', 'Напитки включены')

STARTER_DECOUVERTE = _t('Une salade au choix parmi notre sélection de salades marocaines.',
 'A salad of your choice from our selection of Moroccan salads.',
 'Una ensalada a elegir de nuestra selección de ensaladas marroquíes.',
 'Un’insalata a scelta tra la nostra selezione di insalate marocchine.',
 'Ein Salat nach Wahl aus unserer Auswahl marokkanischer Salate.',
 'سلطة واحدة حسب اختياركم من تشكيلتنا من السلطات المغربية.',
 '从摩洛哥风味沙拉精选中任选一款。',
 '모로코 샐러드 셀렉션 중 원하시는 샐러드 한 가지.',
 'Салат на выбор из нашей подборки марокканских салатов.')

STARTERS_TABLEHOTES = _t(
 'Assortiment de sept salades marocaines.', 'A selection of seven Moroccan salads.',
 'Surtido de siete ensaladas marroquíes.', 'Assortimento di sette insalate marocchine.',
 'Auswahl von sieben marokkanischen Salaten.', 'تشكيلة من سبع سلطات مغربية.',
 '七种摩洛哥沙拉拼盘。', '모로코식 샐러드 7종 모둠.', 'Ассорти из семи марокканских салатов.')
LABEL_FIRST = _t(
 'Premier plat — une pastilla au choix', 'First course — choose one pastilla',
 'Primer plato — una pastilla a elegir', 'Primo piatto — una pastilla a scelta',
 'Erster Gang — eine Pastilla nach Wahl', 'الطبق الأول — بسطيلة من اختياركم',
 '第一道主菜 — 任选一款帕斯提拉', '첫 번째 요리 — 파스티야 한 가지 선택', 'Первое блюдо — одна пастилья на выбор')
LABEL_SECOND = _t(
 'Deuxième plat — un plat au choix', 'Second course — choose one dish',
 'Segundo plato — uno a elegir', 'Secondo piatto — un piatto a scelta',
 'Zweiter Gang — ein Gericht nach Wahl', 'الطبق الثاني — طبق من اختياركم',
 '第二道主菜 — 任选一道', '두 번째 요리 — 한 가지 선택', 'Второе блюдо — одно на выбор')

MAINS_DECOUVERTE = [
 _t('Tajine d’agneau aux pruneaux', 'Lamb tagine with prunes', 'Tajín de cordero con ciruelas pasas',
    'Tajine di agnello alle prugne', 'Lamm-Tajine mit Pflaumen', 'طاجين الحمل بالبرقوق', '李子炖羊肉塔吉锅',
    '자두를 곁들인 양고기 타진', 'Тажин из баранины с черносливом'),
 _t('Tajine de poulet au citron', 'Chicken tagine with preserved lemon', 'Tajín de pollo al limón',
    'Tajine di pollo al limone', 'Hähnchen-Tajine mit Zitrone', 'طاجين الدجاج بالليمون', '柠檬炖鸡塔吉锅',
    '레몬을 곁들인 치킨 타진', 'Тажин из курицы с лимоном'),
 _t('Boulettes de viande à la sauce tomate', 'Meatballs in tomato sauce', 'Albóndigas en salsa de tomate',
    'Polpette in salsa di pomodoro', 'Hackfleischbällchen in Tomatensauce', 'كفتة باللحم بصلصة الطماطم',
    '番茄酱肉丸', '토마토 소스 미트볼', 'Фрикадельки в томатном соусе'),
 _t('Tajine végétarien', 'Vegetarian tagine', 'Tajín vegetariano', 'Tajine vegetariano', 'Vegetarische Tajine',
    'طاجين نباتي', '素食塔吉锅', '채식 타진', 'Вегетарианский тажин'),
 _t('Pastilla au poulet', 'Chicken pastilla', 'Pastilla de pollo', 'Pastilla di pollo', 'Hähnchen-Pastilla',
    'بسطيلة الدجاج', '鸡肉帕斯提拉', '치킨 파스티야', 'Пастилья с курицей'),
 _t('Pastilla aux fruits de mer', 'Seafood pastilla', 'Pastilla de mariscos', 'Pastilla di frutti di mare',
    'Meeresfrüchte-Pastilla', 'بسطيلة المأكولات البحرية', '海鲜帕斯提拉', '해산물 파스티야',
    'Пастилья с морепродуктами'),
 _t('Pastilla au saumon et aux épinards', 'Salmon and spinach pastilla', 'Pastilla de salmón y espinacas',
    'Pastilla di salmone e spinaci', 'Lachs-Spinat-Pastilla', 'بسطيلة السلمون والسبانخ',
    '三文鱼菠菜帕斯提拉', '연어 시금치 파스티야', 'Пастилья с лососем и шпинатом'),
]

PASTILLAS_TABLEHOTES = MAINS_DECOUVERTE[4:]
MAINS_TABLEHOTES = MAINS_DECOUVERTE[:4]  # mêmes 4 premiers plats (cahier §2) : agneau, poulet-citron, boulettes, végétarien

DESSERTS = [
 _t('Jawhara — pastilla au lait', 'Jawhara — milk pastilla', 'Jawhara — pastilla de leche',
    'Jawhara — pastilla al latte', 'Jawhara — Milch-Pastilla', 'جوهرة — بسطيلة بالحليب', 'Jawhara——牛奶帕斯提拉',
    'Jawhara — 밀크 파스티야', 'Джухара — молочная пастилья'),
 _t('Fruits de saison', 'Seasonal fruit', 'Fruta de temporada', 'Frutta di stagione', 'Saisonales Obst',
    'فواكه الموسم', '时令水果', '제철 과일', 'Сезонные фрукты'),
 _t('Gâteaux marocains', 'Moroccan pastries', 'Pasteles marroquíes', 'Dolci marocchini',
    'Marokkanisches Gebäck', 'حلويات مغربية', '摩洛哥甜点', '모로코 디저트', 'Марокканская выпечка'),
]

DRINKS_DECOUVERTE = [
 _t('Eau minérale', 'Mineral water', 'Agua mineral', 'Acqua minerale', 'Mineralwasser', 'ماء معدني',
    '矿泉水', '미네랄워터', 'Минеральная вода'),
 _t('Eau gazeuse', 'Sparkling water', 'Agua con gas', 'Acqua frizzante', 'Mineralwasser mit Kohlensäure',
    'ماء غازي', '气泡水', '탄산수', 'Газированная вода'),
 _t('Thé', 'Tea', 'Té', 'Tè', 'Tee', 'شاي', '茶', '차', 'Чай'),
]
DRINKS_TABLEHOTES = DRINKS_DECOUVERTE + [
 _t('Sodas', 'Soft drinks', 'Refrescos', 'Bibite gassate', 'Softdrinks', 'مشروبات غازية', '汽水', '탄산음료',
    'Газированные напитки'),
 _t('Café', 'Coffee', 'Café', 'Caffè', 'Kaffee', 'قهوة', '咖啡', '커피', 'Кофе'),
]

NOTE_NO_SODA_COFFEE = _t('Le café et les sodas ne sont pas inclus dans ce menu.',
 'Coffee and soft drinks are not included in this menu.',
 'El café y los refrescos no están incluidos en este menú.',
 'Il caffè e le bibite gassate non sono inclusi in questo menu.',
 'Kaffee und Softdrinks sind in diesem Menü nicht enthalten.',
 'لا تشمل هذه القائمة القهوة ولا المشروبات الغازية.',
 '本菜单不含咖啡及汽水。',
 '커피와 탄산음료는 본 메뉴에 포함되지 않습니다.',
 'Кофе и газированные напитки не включены в это меню.')


# ---------------------------------------------------------------------------
# CTA et parcours de réservation (cahier §2 — WhatsApp + formulaire de contact, jamais HotelRunner)
# ---------------------------------------------------------------------------

CTA_RESERVE = _t('Réserver ma table', 'Reserve My Table', 'Reservar mi mesa', 'Prenotare il mio tavolo',
                  'Meinen Tisch reservieren', 'احجزوا طاولتي', '预订我的餐桌', '테이블 예약하기', 'Забронировать столик')

WA_MESSAGE = _t(
 "Bonjour, je souhaite réserver une table au restaurant du Grand Alcazar (Saveurs de Fès). Pourriez-vous me confirmer la disponibilité ? Date, heure, nombre de convives et menu souhaité : ",
 "Hello, I would like to reserve a table at Le Grand Alcazar's restaurant (Flavours of Fez). Could you confirm availability? Date, time, number of guests and menu of choice: ",
 "Hola, deseo reservar una mesa en el restaurante de Le Grand Alcazar (Sabores de Fez). ¿Podrían confirmarme la disponibilidad? Fecha, hora, número de comensales y menú deseado: ",
 "Buongiorno, desidero prenotare un tavolo presso il ristorante del Grand Alcazar (Sapori di Fès). Potreste confermarmi la disponibilità? Data, ora, numero di ospiti e menu desiderato: ",
 "Guten Tag, ich möchte gerne einen Tisch im Restaurant des Le Grand Alcazar (Aromen von Fès) reservieren. Könnten Sie mir die Verfügbarkeit bestätigen? Datum, Uhrzeit, Personenzahl und gewünschtes Menü: ",
 "مرحبًا، أرغب في حجز طاولة في مطعم Le Grand Alcazar (نكهات فاس). هل يمكنكم تأكيد التوفر؟ التاريخ والوقت وعدد الضيوف والقائمة المرغوبة: ",
 "您好，我想预订Le Grand Alcazar餐厅（非斯风味）的餐桌，请问能否确认是否有空位？请提供日期、时间、用餐人数及所选菜单：",
 "안녕하세요, Le Grand Alcazar 레스토랑(페스의 맛)에 테이블을 예약하고 싶습니다. 예약 가능 여부를 확인해 주시겠어요? 날짜, 시간, 인원수, 원하시는 메뉴: ",
 "Здравствуйте, я хотел(а) бы забронировать столик в ресторане Le Grand Alcazar (Вкусы Феса). Не могли бы вы подтвердить наличие мест? Дата, время, количество гостей и выбранное меню: ")

CONTACT_CATEGORY_LABEL = {  # doit correspondre exactement à l'option "Table / repas" déjà présente dans CONTACT_CATEGORY (build.py)
 'fr': 'Table / repas', 'en': 'Table / meal', 'es': 'Mesa / comida', 'it': 'Tavola / pasto',
 'de': 'Tisch / Essen', 'ar': 'مائدة / وجبة', 'zh': '餐桌用餐', 'ko': '식사', 'ru': 'Столик / трапеза',
}

CONTACT_PREFILL_MSG = _t(
 "Réservation table — Date : / Heure : / Nombre de convives : / Menu souhaité : / Demandes particulières : ",
 "Table reservation — Date: / Time: / Number of guests: / Menu of choice: / Special requests: ",
 "Reserva de mesa — Fecha: / Hora: / Número de comensales: / Menú deseado: / Peticiones especiales: ",
 "Prenotazione tavolo — Data: / Ora: / Numero di ospiti: / Menu desiderato: / Richieste particolari: ",
 "Tischreservierung — Datum: / Uhrzeit: / Personenzahl: / Gewünschtes Menü: / Besondere Wünsche: ",
 "حجز طاولة — التاريخ: / الوقت: / عدد الضيوف: / القائمة المرغوبة: / طلبات خاصة: ",
 "餐桌预订——日期：/ 时间：/ 用餐人数：/ 所选菜单：/ 特殊需求：",
 "테이블 예약 — 날짜: / 시간: / 인원수: / 원하시는 메뉴: / 특별 요청사항: ",
 "Бронирование столика — Дата: / Время: / Количество гостей: / Выбранное меню: / Особые пожелания: ")

MENU_BOOK = CTA_RESERVE
MENU_REQUEST = _t(
    'Bonjour, je souhaite réserver une table au Grand Alcazar pour le {menu}. Pourriez-vous me confirmer la disponibilité ?',
    'Hello, I would like to book a table at Le Grand Alcazar for the {menu}. Could you confirm availability?',
    'Hola, quisiera reservar una mesa en Le Grand Alcazar para el {menu}. ¿Podrían confirmarme la disponibilidad?',
    'Buongiorno, vorrei prenotare un tavolo al Grand Alcazar per il {menu}. Potreste confermarmi la disponibilità?',
    'Guten Tag, ich möchte im Le Grand Alcazar einen Tisch für das Menü „{menu}“ reservieren. Haben Sie noch einen Tisch frei?',
    'مرحبًا، أود حجز طاولة في لو غراند ألكازار واختيار «{menu}». هل يمكنكم تأكيد التوفر؟',
    '您好，我想在 Le Grand Alcazar 预订餐桌，选择「{menu}」。请问还有空位吗？',
    '안녕하세요. Le Grand Alcazar에서 «{menu}»로 테이블을 예약하고 싶습니다. 예약이 가능할까요?',
    'Здравствуйте! Хочу забронировать столик в Le Grand Alcazar и выбрать «{menu}». Подскажите, есть ли свободные столики?')

A_LA_CARTE = _t(
    'À la carte — Choix sur place', 'À la carte — Choose at the restaurant',
    'A la carta — Elija en el restaurante', 'Alla carta — Scelta al ristorante',
    'À la carte — Auswahl vor Ort', 'حسب الطلب — الاختيار في المطعم',
    '单点 — 到店选菜', '단품 메뉴 — 현장에서 선택', 'По меню — выбор на месте')

A_LA_CARTE_NOTE = _t(
    'Pour ceux qui préfèrent composer leur repas au gré de leurs envies, une sélection de plats à la carte est également proposée sur place.',
    'If you prefer to choose your own dishes, a selection is also available à la carte at the restaurant.',
    'Para quienes prefieran elegir cada plato a su gusto, el restaurante también ofrece una selección a la carta.',
    'Per chi preferisce comporre il proprio pasto secondo i propri gusti, al ristorante è disponibile anche una selezione di piatti alla carta.',
    'Wenn Sie Ihr Essen lieber selbst zusammenstellen, können Sie im Restaurant auch aus einer Auswahl an Gerichten à la carte wählen.',
    'لمن يفضّلون اختيار أطباقهم حسب ذوقهم، نقدّم أيضًا في المطعم تشكيلة من الأطباق حسب الطلب.',
    '如您喜欢自由搭配，餐厅也提供多款单点菜品供您到店选择。',
    '취향에 맞게 식사를 구성하고 싶은 분들을 위해 레스토랑에서 단품 요리도 준비해 드립니다.',
    'Если вы предпочитаете составить собственное меню, в ресторане также можно заказать отдельные блюда на выбор.')
