# -*- coding: utf-8 -*-
"""Lot consolidé §7 — Offres & Séjours (réécriture complète). Source exclusive :
COMMERCIAL_SPECIFICATIONS.md §7. Suppression de l'ancien forfait « Parenthèse de Sérénité ».
Politique tarifaire strictement sur devis — aucun prix fixe, forfaitaire ou tarif enfant
inventé nulle part dans ce module."""

from commercial import with_transfer_confirm

LANGS = ['fr', 'en', 'es', 'it', 'de', 'ar', 'zh', 'ko', 'ru']
def _t(*v): return dict(zip(LANGS, v))

# ---------------------------------------------------------------------------
# Identité de la page
# ---------------------------------------------------------------------------

NAV_LABEL = _t('Offres & Séjours', 'Offers & Stays', 'Ofertas y Estancias', 'Offerte & Soggiorni',
                'Angebote & Aufenthalte', 'العروض والإقامات', '优惠与住宿方案', '오퍼 & 스테이',
                'Предложения и проживание')

PAGE_SEO_DESC = _t(
 "Découvrez les quatre séjours du Grand Alcazar : Escapade à deux, Escapade en famille, L'Âme de Fès, Fès en Famille. Séjours sur mesure, devis personnalisé.",
 "Discover Le Grand Alcazar's four stays: Getaway for Two, Family Getaway, The Soul of Fès, Fès as a Family. Tailor-made stays, personalised quote.",
 "Descubra las cuatro estancias de Le Grand Alcazar: Escapada en pareja, Escapada en familia, El Alma de Fez, Fez en Familia. Estancias a medida, presupuesto personalizado.",
 "Scoprite i quattro soggiorni di Le Grand Alcazar: Fuga in due, Fuga in famiglia, L'Anima di Fès, Fès in Famiglia. Soggiorni su misura, preventivo personalizzato.",
 "Entdecken Sie die vier Aufenthalte des Le Grand Alcazar: Kurzurlaub zu zweit, Familienkurzurlaub, Die Seele von Fès, Fès mit der Familie. Maßgeschneiderte Aufenthalte, individuelles Angebot.",
 "اكتشفوا الإقامات الأربع في Le Grand Alcazar: إقامة لشخصين، إقامة عائلية، روح فاس، فاس بصحبة العائلة. إقامات مصممة خصيصًا وعرض سعر شخصي.",
 "探索Le Grand Alcazar的四种住宿方案：双人小憩之旅、家庭小憩之旅、非斯之魂、家庭版非斯之旅。专属定制，个性化报价。",
 "Le Grand Alcazar의 네 가지 숙박 패키지를 만나보세요: 둘만의 여행, 가족 여행, 페스의 영혼, 가족과 함께하는 페스. 맞춤 숙박, 개인화된 견적.",
 "Откройте для себя четыре варианта пребывания в Le Grand Alcazar: отдых вдвоём, семейный отдых, душа Феса, Фес всей семьёй. Индивидуальное пребывание, персональный расчёт.")

PAGE_SURTITLE = _t('Des séjours qui vous ressemblent', 'Stays that reflect who you are',
                    'Estancias a su imagen', 'Soggiorni su misura per voi',
                    'Aufenthalte, die zu Ihnen passen', 'إقامات تشبهكم',
                    '专属于您的住宿体验', '당신을 닮은 특별한 숙박', 'Пребывание, которое отражает вас')

PAGE_TITLE = _t('Votre séjour, autrement', 'Your stay, reimagined', 'Su estancia, de otra manera',
                 'Il vostro soggiorno, in un altro modo', 'Ihr Aufenthalt, neu gedacht',
                 'إقامتكم، بأسلوب مختلف', '以不一样的方式，开启您的旅程', '색다르게 즐기는 당신의 숙박',
                 'Ваше пребывание по-новому')

PAGE_SIGNATURE = _t('Plus qu\'une destination, une expérience à vivre',
                     'More than a destination, an experience to live',
                     'Más que un destino, una experiencia para vivir',
                     'Più di una destinazione, un\'esperienza da vivere',
                     'Mehr als ein Reiseziel, ein Erlebnis zum Leben',
                     'أكثر من مجرد وجهة، إنها تجربة تُعاش',
                     '不仅是目的地，更是一段值得体验的旅程',
                     '목적지를 넘어, 살아 숨 쉬는 경험',
                     'Больше, чем направление, — впечатление, которое стоит прожить')

PAGE_INTRO = _t(
"""Chaque voyage a sa propre histoire. Au Grand Alcazar, nous avons imaginé des séjours associant l'intimité de notre maison, les richesses de Fès, les plaisirs de la gastronomie marocaine et les traditions de notre région.

Que vous rêviez d'une escapade romantique, d'un moment privilégié en famille ou d'une immersion au cœur de la culture fassie, nos quatre offres vous invitent à vivre le Maroc à votre manière.

Chacune de nos offres peut être personnalisée selon vos envies, vos dates de séjour, la composition de votre famille et la catégorie de chambre souhaitée.

Notre équipe prépare pour vous une proposition sur mesure.""",
"""Every journey has its own story. At Le Grand Alcazar, we have designed stays combining the intimacy of our house, the richness of Fès, the pleasures of Moroccan gastronomy and the traditions of our region.

Whether you dream of a romantic getaway, a privileged family moment or an immersion into Fassi culture, our four offers invite you to experience Morocco your own way.

Each of our offers can be personalised according to your wishes, your travel dates, your family composition and your preferred room category.

Our team prepares a tailor-made proposal for you.""",
"""Cada viaje tiene su propia historia. En Le Grand Alcazar, hemos ideado estancias que combinan la intimidad de nuestra casa, las riquezas de Fez, los placeres de la gastronomía marroquí y las tradiciones de nuestra región.

Ya sueñe con una escapada romántica, un momento privilegiado en familia o una inmersión en el corazón de la cultura fasí, nuestras cuatro ofertas le invitan a vivir Marruecos a su manera.

Cada una de nuestras ofertas puede personalizarse según sus deseos, sus fechas de estancia, la composición de su familia y la categoría de habitación deseada.

Nuestro equipo prepara para usted una propuesta a medida.""",
"""Ogni viaggio ha la sua storia. Al Grand Alcazar, abbiamo ideato soggiorni che uniscono l'intimità della nostra casa, le ricchezze di Fès, i piaceri della gastronomia marocchina e le tradizioni della nostra regione.

Che sogniate una fuga romantica, un momento privilegiato in famiglia o un'immersione nel cuore della cultura fassi, le nostre quattro offerte vi invitano a vivere il Marocco a modo vostro.

Ciascuna delle nostre offerte può essere personalizzata secondo i vostri desideri, le vostre date di soggiorno, la composizione della vostra famiglia e la categoria di camera desiderata.

Il nostro team prepara per voi una proposta su misura.""",
"""Jede Reise hat ihre eigene Geschichte. Im Le Grand Alcazar haben wir Aufenthalte entworfen, die die Intimität unseres Hauses, den Reichtum von Fès, die Freuden der marokkanischen Gastronomie und die Traditionen unserer Region vereinen.

Ob Sie von einem romantischen Kurzurlaub, einem besonderen Familienmoment oder einem Eintauchen in die fassische Kultur träumen – unsere vier Angebote laden Sie ein, Marokko auf Ihre Weise zu erleben.

Jedes unserer Angebote kann nach Ihren Wünschen, Ihren Reisedaten, Ihrer Familienzusammensetzung und der gewünschten Zimmerkategorie individuell gestaltet werden.

Unser Team erstellt für Sie ein maßgeschneidertes Angebot.""",
"""لكل رحلة قصتها الخاصة. في Le Grand Alcazar، تصورنا إقامات تجمع بين حميمية بيتنا، وثراء فاس، ومتع المطبخ المغربي، وتقاليد منطقتنا.

سواء كنتم تحلمون بإقامة رومانسية، أو لحظة مميزة بصحبة العائلة، أو غوص في قلب الثقافة الفاسية، فإن عروضنا الأربعة تدعوكم لعيش المغرب على طريقتكم الخاصة.

يمكن تخصيص كل عرض من عروضنا وفق رغباتكم وتواريخ إقامتكم وتركيبة عائلتكم وفئة الغرفة المرغوبة.

يُعدّ فريقنا من أجلكم عرضًا مصممًا خصيصًا لكم.""",
"""每一次旅行都有属于自己的故事。在Le Grand Alcazar，我们精心设计了融合本宅私密氛围、非斯城市丰富底蕴、摩洛哥美食乐趣与本地区传统的住宿体验。

无论您向往浪漫的二人时光、珍贵的家庭时刻，还是想深入非斯文化之中，我们的四款套餐都邀您以自己的方式探索摩洛哥。

每款套餐均可根据您的喜好、入住日期、家庭成员构成及理想的房型类别进行个性化定制。

我们的团队将为您精心准备一份专属方案。""",
"""모든 여행에는 저마다의 이야기가 있습니다. Le Grand Alcazar는 저희 리아드의 아늑함, 페스의 풍요로움, 모로코 미식의 즐거움, 그리고 이 지역의 전통을 하나로 엮은 특별한 숙박을 기획했습니다.

로맨틱한 휴가를 꿈꾸시든, 특별한 가족 시간을 원하시든, 혹은 페스 문화 속으로 깊이 빠져들고 싶으시든, 저희의 네 가지 패키지는 고객님만의 방식으로 모로코를 경험할 수 있도록 안내해 드립니다.

각 패키지는 고객님의 취향, 체류 일정, 가족 구성, 원하시는 객실 등급에 따라 맞춤 구성이 가능합니다.

저희 팀이 고객님을 위한 맞춤 제안을 준비해 드립니다.""",
"""У каждого путешествия своя история. В Le Grand Alcazar мы создали пребывания, сочетающие уют нашего дома, богатство Феса, удовольствия марокканской гастрономии и традиции нашего региона.

Мечтаете ли вы о романтическом отдыхе, особенном семейном моменте или погружении в самое сердце фесской культуры — наши четыре предложения приглашают вас познать Марокко по-своему.

Каждое из наших предложений может быть персонализировано в соответствии с вашими пожеланиями, датами пребывания, составом семьи и желаемой категорией номера.

Наша команда подготовит для вас индивидуальное предложение.""")

# ---------------------------------------------------------------------------
# Les quatre offres (ordre impératif)
# ---------------------------------------------------------------------------

O1_SURTITLE = _t('Romance & Intimité', 'Romance & Intimacy', 'Romance e Intimidad',
                  'Romanticismo & Intimità', 'Romantik & Intimität', 'الرومانسية والحميمية',
                  '浪漫与私密', '로맨스 & 프라이버시', 'Романтика и уединение')
O1_SIG = _t('Le bonheur de se retrouver', 'The happiness of being together again',
            'La felicidad de reencontrarse', 'La felicità di ritrovarsi',
            'Das Glück, sich wiederzufinden', 'سعادة إعادة الالتقاء',
            '重逢的幸福时光', '다시 만나는 행복', 'Счастье снова быть вместе')
O1_DURATION = _t('2 nuits, 2 personnes', '2 nights, 2 people', '2 noches, 2 personas',
                  '2 notti, 2 persone', '2 Nächte, 2 Personen', 'ليلتان، شخصان',
                  '2晚，2人', '2박, 2인', '2 ночи, 2 человека')
O1_TITLE = _t("L'Escapade à deux", 'The Getaway for Two', 'La Escapada en pareja',
              'La Fuga in due', 'Der Kurzurlaub zu zweit', 'إقامة لشخصين',
              '双人小憩之旅', '둘만의 여행', 'Отдых вдвоём')
O1_DESC = _t(
 "Offrez-vous une parenthèse romantique au cœur de Fès. Entre l'intimité d'une demeure fassie, les plaisirs d'un dîner traditionnel et la douceur d'un massage, savourez chaque instant à deux.",
 "Treat yourselves to a romantic break in the heart of Fès. Between the intimacy of a Fassi residence, the pleasures of a traditional dinner and the gentleness of a massage, savour every moment together.",
 "Regálense un paréntesis romántico en el corazón de Fez. Entre la intimidad de una mansión fasí, los placeres de una cena tradicional y la suavidad de un masaje, saboreen cada instante en pareja.",
 "Regalatevi una parentesi romantica nel cuore di Fès. Tra l'intimità di una dimora fassi, i piaceri di una cena tradizionale e la dolcezza di un massaggio, gustate ogni istante in due.",
 "Gönnen Sie sich eine romantische Auszeit im Herzen von Fès. Zwischen der Intimität eines fassischen Hauses, den Freuden eines traditionellen Abendessens und der Sanftheit einer Massage genießen Sie jeden Moment zu zweit.",
 "امنحوا أنفسكم استراحة رومانسية في قلب فاس. بين حميمية دار فاسية، ومتع عشاء تقليدي، ولطف جلسة تدليك، استمتعوا بكل لحظة سويًا.",
 "在非斯的中心，为自己留出一段浪漫时光。在非斯传统宅邸的私密氛围中，享受传统晚餐的美味与按摩的温柔呵护，细细品味二人世界的每一刻。",
 "페스의 중심에서 로맨틱한 휴식을 선사하세요. 전통 페스 저택의 아늑함과 전통 만찬의 즐거움, 그리고 부드러운 마사지 속에서 둘만의 순간을 만끽하세요.",
 "Подарите себе романтическую передышку в сердце Феса. Среди уюта фесского дома, удовольствия традиционного ужина и нежности массажа наслаждайтесь каждым моментом вдвоём.")
O1_INCLUS = _t(
 ['2 nuits en chambre/suite au choix', 'Petits-déjeuners', 'Visite guidée privée de la médina (demi-journée)',
  'Un dîner Menu Table d\'hôtes pour deux', 'Un massage 60 min par personne', 'Décoration romantique en chambre/suite',
  'Privilèges Alcazar selon leurs conditions'],
 ['2 nights in the room/suite of your choice', 'Breakfasts', 'Private guided tour of the medina (half day)',
  'A Table d\'Hôtes Menu dinner for two', 'A 60-minute massage per person', 'Romantic room/suite decoration',
  'Alcazar Privileges according to their conditions'],
 ['2 noches en la habitación/suite a elegir', 'Desayunos', 'Visita guiada privada de la medina (media jornada)',
  'Una cena Menú Table d\'hôtes para dos', 'Un masaje de 60 min por persona', 'Decoración romántica en la habitación/suite',
  'Privilegios Alcazar según sus condiciones'],
 ['2 notti nella camera/suite a scelta', 'Colazioni', 'Visita guidata privata della medina (mezza giornata)',
  'Una cena Menu Table d\'hôtes per due', 'Un massaggio di 60 min a persona', 'Decorazione romantica in camera/suite',
  'Privilegi Alcazar secondo le loro condizioni'],
 ['2 Nächte im Zimmer/Suite Ihrer Wahl', 'Frühstücke', 'Private geführte Medina-Tour (halbtägig)',
  'Ein Table d\'Hôtes-Abendessen für zwei', 'Eine 60-minütige Massage pro Person', 'Romantische Zimmer-/Suitendekoration',
  'Alcazar-Privilegien gemäß ihren Bedingungen'],
 ['ليلتان في الغرفة/الجناح المختار', 'وجبات الفطور', 'جولة خاصة مرشدة في المدينة العتيقة (نصف يوم)',
  'عشاء من قائمة المائدة المشتركة لشخصين', 'جلسة تدليك لمدة 60 دقيقة للشخص الواحد', 'ديكور رومانسي في الغرفة/الجناح',
  'امتيازات Alcazar وفق شروطها'],
 ['2晚客房/套房（自选）', '含早餐', '麦地那私人向导游览（半日）',
  '双人餐桌共享菜单晚餐一份', '每人60分钟按摩一次', '客房/套房浪漫布置',
  'Alcazar尊享礼遇（依其条件）'],
 ['원하시는 객실/스위트 2박', '조식 포함', '메디나 프라이빗 가이드 투어(반나절)',
  '2인용 가정식 정찬 메뉴 저녁 식사 1회', '1인당 60분 마사지 1회', '객실/스위트 로맨틱 데코레이션',
  'Alcazar 프리미엄 혜택(해당 조건에 따름)'],
 ['2 ночи в номере/люксе на выбор', 'Завтраки', 'Частная экскурсия с гидом по медине (полдня)',
  'Ужин по меню табльдот на двоих', 'Массаж 60 минут на человека', 'Романтическое оформление номера/люкса',
  'Привилегии Alcazar согласно их условиям'])
O1_CTA = _t('Composer mon escapade', 'Design my getaway', 'Componer mi escapada',
            'Personalizzare il soggiorno', 'Meinen Kurzurlaub gestalten', 'تصميم إقامتي',
            '定制我的小憩之旅', '나만의 여행 설계하기', 'Спланировать мой отдых')

O2_SURTITLE = _t('Découverte & Partage', 'Discovery & Sharing', 'Descubrimiento y Compartir',
                  'Scoperta & Condivisione', 'Entdeckung & Gemeinsamkeit', 'الاكتشاف والمشاركة',
                  '探索与共享', '발견 & 나눔', 'Открытие и единение')
O2_SIG = _t('De petits voyages, de grands souvenirs', 'Small journeys, great memories',
            'Pequeños viajes, grandes recuerdos', 'Piccoli viaggi, grandi ricordi',
            'Kleine Reisen, große Erinnerungen', 'رحلات صغيرة، ذكريات كبيرة',
            '小小旅程，大大回忆', '작은 여행, 큰 추억', 'Небольшие путешествия, большие воспоминания')
O2_DURATION = _t('2 nuits, 2 adultes + enfants', '2 nights, 2 adults + children', '2 noches, 2 adultos + niños',
                  '2 notti, 2 adulti + bambini', '2 Nächte, 2 Erwachsene + Kinder', 'ليلتان، شخصان بالغان + أطفال',
                  '2晚，2成人+儿童', '2박, 성인 2인 + 자녀', '2 ночи, 2 взрослых + дети')
O2_TITLE = _t("L'Escapade en famille", 'The Family Getaway', 'La Escapada en familia',
              'La Fuga in famiglia', 'Der Familienkurzurlaub', 'إقامة عائلية',
              '家庭小憩之旅', '가족 여행', 'Семейный отдых')
O2_DESC = _t(
 "Le temps d'une escapade, découvrez les trésors de Fès en famille. Explorez les ruelles de la médina, partagez les saveurs de la cuisine marocaine et retrouvez le confort chaleureux de notre maison après une journée de découvertes.",
 "For the time of a getaway, discover the treasures of Fès as a family. Explore the medina's lanes, share the flavours of Moroccan cuisine, and return to the warm comfort of our house after a day of discoveries.",
 "Durante una escapada, descubran los tesoros de Fez en familia. Exploren las callejuelas de la medina, compartan los sabores de la cocina marroquí y reencuentren el cálido confort de nuestra casa tras un día de descubrimientos.",
 "Il tempo di una fuga, scoprite i tesori di Fès in famiglia. Esplorate i vicoli della medina, condividete i sapori della cucina marocchina e ritrovate il caldo comfort della nostra casa dopo una giornata di scoperte.",
 "Entdecken Sie während eines Kurzurlaubs die Schätze von Fès als Familie. Erkunden Sie die Gassen der Medina, teilen Sie die Aromen der marokkanischen Küche und genießen Sie den warmen Komfort unseres Hauses nach einem Tag voller Entdeckungen.",
 "خلال إقامة قصيرة، اكتشفوا كنوز فاس بصحبة العائلة. استكشفوا أزقة المدينة العتيقة، وشاركوا نكهات المطبخ المغربي، واستعيدوا الراحة الدافئة لبيتنا بعد يوم من الاكتشافات.",
 "在短暂的假期时光里，与家人一同探索非斯的瑰宝。漫步麦地那小巷，分享摩洛哥美食的滋味，在一天的探索之后，回到我们温馨舒适的家中。",
 "짧은 여행 동안 온 가족이 함께 페스의 보물을 발견해 보세요. 메디나의 골목길을 탐험하고, 모로코 요리의 풍미를 함께 나누며, 하루의 발견을 마친 후 저희 리아드의 따뜻한 안락함으로 돌아오세요.",
 "За несколько дней отдыха откройте для себя сокровища Феса всей семьёй. Исследуйте улочки медины, разделите вкусы марокканской кухни и вернитесь в тёплый уют нашего дома после дня открытий.")
O2_INCLUS = _t(
 ['2 nuits en hébergement familial adapté', 'Petits-déjeuners', 'Visite guidée privée de la médina (demi-journée)',
  'Un dîner Menu Table d\'hôtes en famille', 'Privilèges Alcazar selon leurs conditions'],
 ['2 nights in suitable family accommodation', 'Breakfasts', 'Private guided tour of the medina (half day)',
  'A family Table d\'Hôtes Menu dinner', 'Alcazar Privileges according to their conditions'],
 ['2 noches en alojamiento familiar adaptado', 'Desayunos', 'Visita guiada privada de la medina (media jornada)',
  'Una cena Menú Table d\'hôtes en familia', 'Privilegios Alcazar según sus condiciones'],
 ['2 notti in un alloggio familiare adeguato', 'Colazioni', 'Visita guidata privata della medina (mezza giornata)',
  'Una cena Menu Table d\'hôtes in famiglia', 'Privilegi Alcazar secondo le loro condizioni'],
 ['2 Nächte in einer passenden Familienunterkunft', 'Frühstücke', 'Private geführte Medina-Tour (halbtägig)',
  'Ein familiäres Table d\'Hôtes-Abendessen', 'Alcazar-Privilegien gemäß ihren Bedingungen'],
 ['ليلتان في إقامة عائلية مناسبة', 'وجبات الفطور', 'جولة خاصة مرشدة في المدينة العتيقة (نصف يوم)',
  'عشاء عائلي من قائمة المائدة المشتركة', 'امتيازات Alcazar وفق شروطها'],
 ['2晚合适的家庭住宿', '含早餐', '麦地那私人向导游览（半日）',
  '家庭餐桌共享菜单晚餐一份', 'Alcazar尊享礼遇（依其条件）'],
 ['가족에게 적합한 숙소 2박', '조식 포함', '메디나 프라이빗 가이드 투어(반나절)',
  '가족 가정식 정찬 메뉴 저녁 식사 1회', 'Alcazar 프리미엄 혜택(해당 조건에 따름)'],
 ['2 ночи в подходящем семейном размещении', 'Завтраки', 'Частная экскурсия с гидом по медине (полдня)',
  'Семейный ужин по меню табльдот', 'Привилегии Alcazar согласно их условиям'])
O2_CTA = _t('Préparer mon escapade en famille', 'Plan my family getaway', 'Preparar mi escapada en familia',
            'Organizzare la fuga in famiglia', 'Meinen Familienkurzurlaub planen', 'تحضير إقامتنا العائلية',
            '准备我的家庭小憩之旅', '가족 여행 준비하기', 'Спланировать семейный отдых')

O3_SURTITLE = _t('Culture & Patrimoine', 'Culture & Heritage', 'Cultura y Patrimonio',
                  'Cultura & Patrimonio', 'Kultur & Erbe', 'الثقافة والتراث',
                  '文化与遗产', '문화 & 유산', 'Культура и наследие')
O3_SIG = _t('Au plus près des traditions fassies', 'As close as possible to Fassi traditions',
            'Lo más cerca posible de las tradiciones fasíes', 'Il più vicino possibile alle tradizioni fassi',
            'Ganz nah an den fassischen Traditionen', 'في قلب التقاليد الفاسية',
            '近距离感受非斯传统', '페스 전통을 가장 가까이에서', 'Максимально близко к фесским традициям')
O3_DURATION = _t('3 nuits', '3 nights', '3 noches', '3 notti', '3 Nächte', '3 ليالٍ', '3晚', '3박', '3 ночи')
O3_TITLE = _t("L'Âme de Fès", 'The Soul of Fès', 'El Alma de Fez', "L'Anima di Fès",
              'Die Seele von Fès', 'روح فاس', '非斯之魂', '페스의 영혼', 'Душа Феса')
O3_DESC = _t(
 "Plongez au cœur d'une cité millénaire, explorez son patrimoine, initiez-vous à ses savoir-faire ancestraux et découvrez les secrets de sa gastronomie.",
 "Dive into the heart of a thousand-year-old city, explore its heritage, discover its ancestral know-how and uncover the secrets of its gastronomy.",
 "Sumérjase en el corazón de una ciudad milenaria, explore su patrimonio, inícese en sus saberes ancestrales y descubra los secretos de su gastronomía.",
 "Immergetevi nel cuore di una città millenaria, esplorate il suo patrimonio, avvicinatevi ai suoi saperi ancestrali e scoprite i segreti della sua gastronomia.",
 "Tauchen Sie ein in das Herz einer jahrtausendealten Stadt, erkunden Sie ihr Erbe, lernen Sie ihr überliefertes Handwerk kennen und entdecken Sie die Geheimnisse ihrer Gastronomie.",
 "انغمسوا في قلب مدينة عريقة يمتد تاريخها لآلاف السنين، واستكشفوا تراثها، وتعرّفوا على حرفها المتوارثة، واكتشفوا أسرار مطبخها.",
 "深入探索这座千年古城的核心，领略其深厚底蕴，体验世代相传的传统技艺，揭开其美食的奥秘。",
 "천년의 역사를 간직한 도시의 중심으로 깊이 들어가, 그 유산을 탐험하고, 대대로 전해 내려온 전통 기술을 체험하며, 그 미식의 비밀을 발견해 보세요.",
 "Погрузитесь в сердце тысячелетнего города, познайте его наследие, приобщитесь к его вековому мастерству и откройте секреты его гастрономии.")
O3_INCLUS = _t(
 ['3 nuits en chambre/suite au choix', 'Petits-déjeuners', 'Visite guidée privée de la médina (journée complète)',
  'Tour des remparts en minivan privé', 'Atelier de zellige (2h)', 'Atelier de cuisine marocaine (3-4h, ingrédients inclus)',
  'Un dîner Menu Table d\'hôtes', 'Privilèges Alcazar selon leurs conditions'],
 ['3 nights in the room/suite of your choice', 'Breakfasts', 'Private guided tour of the medina (full day)',
  'Private minivan tour of the ramparts', 'Zellige workshop (2h)', 'Moroccan cooking workshop (3-4h, ingredients included)',
  'A Table d\'Hôtes Menu dinner', 'Alcazar Privileges according to their conditions'],
 ['3 noches en la habitación/suite a elegir', 'Desayunos', 'Visita guiada privada de la medina (jornada completa)',
  'Circuito de las murallas en minivan privado', 'Taller de zellige (2h)', 'Taller de cocina marroquí (3-4h, ingredientes incluidos)',
  'Una cena Menú Table d\'hôtes', 'Privilegios Alcazar según sus condiciones'],
 ['3 notti nella camera/suite a scelta', 'Colazioni', 'Visita guidata privata della medina (giornata intera)',
  'Tour delle mura in minivan privato', 'Laboratorio di zellige (2h)', 'Laboratorio di cucina marocchina (3-4h, ingredienti inclusi)',
  'Una cena Menu Table d\'hôtes', 'Privilegi Alcazar secondo le loro condizioni'],
 ['3 Nächte im Zimmer/Suite Ihrer Wahl', 'Frühstücke', 'Private geführte Medina-Tour (ganztägig)',
  'Private Minivan-Tour entlang der Stadtmauern', 'Zellige-Workshop (2 Std.)', 'Marokkanischer Kochworkshop (3-4 Std., Zutaten inbegriffen)',
  'Ein Table d\'Hôtes-Abendessen', 'Alcazar-Privilegien gemäß ihren Bedingungen'],
 ['3 ليالٍ في الغرفة/الجناح المختار', 'وجبات الفطور', 'جولة خاصة مرشدة في المدينة العتيقة (يوم كامل)',
  'جولة الأسوار بحافلة صغيرة خاصة', 'ورشة الزليج (ساعتان)', 'ورشة الطبخ المغربي (3-4 ساعات، المكونات مشمولة)',
  'عشاء من قائمة المائدة المشتركة', 'امتيازات Alcazar وفق شروطها'],
 ['3晚客房/套房（自选）', '含早餐', '麦地那私人向导游览（全日）',
  '私人小型面包车城墙之旅', '泽利吉瓷砖工作坊（2小时）', '摩洛哥烹饪工作坊（3-4小时，含食材）',
  '餐桌共享菜单晚餐一份', 'Alcazar尊享礼遇（依其条件）'],
 ['원하시는 객실/스위트 3박', '조식 포함', '메디나 프라이빗 가이드 투어(하루 종일)',
  '전용 미니밴 성벽 투어', '젤리주 타일 워크숍(2시간)', '모로코 요리 워크숍(3~4시간, 재료 포함)',
  '가정식 정찬 메뉴 저녁 식사 1회', 'Alcazar 프리미엄 혜택(해당 조건에 따름)'],
 ['3 ночи в номере/люксе на выбор', 'Завтраки', 'Частная экскурсия с гидом по медине (полный день)',
  'Частный тур на минивэне вокруг крепостных стен', 'Мастер-класс по зеллиджу (2 ч)', 'Мастер-класс марокканской кухни (3-4 ч, ингредиенты включены)',
  'Ужин по меню табльдот', 'Привилегии Alcazar согласно их условиям'])
O3_CTA = _t("Vivre l'âme de Fès", 'Live the soul of Fès', 'Vivir el alma de Fez',
            "Vivere l'anima di Fès", 'Die Seele von Fès erleben', 'عيش روح فاس',
            '体验非斯之魂', '페스의 영혼을 경험하기', 'Почувствовать душу Феса')

O4_SURTITLE = _t('Famille & Aventure', 'Family & Adventure', 'Familia y Aventura',
                  'Famiglia & Avventura', 'Familie & Abenteuer', 'العائلة والمغامرة',
                  '家庭与探险', '가족 & 모험', 'Семья и приключения')
O4_SIG = _t('Les plus beaux souvenirs se partagent', 'The finest memories are shared',
            'Los recuerdos más hermosos se comparten', 'I ricordi più belli si condividono',
            'Die schönsten Erinnerungen teilt man', 'أجمل الذكريات تُشارك',
            '最美的回忆值得分享', '가장 아름다운 추억은 함께 나누는 것', 'Самые прекрасные воспоминания — те, которыми делятся')
O4_DURATION = _t('4 nuits', '4 nights', '4 noches', '4 notti', '4 Nächte', '4 ليالٍ', '4晚', '4박', '4 ночи')
O4_TITLE = _t('Fès en Famille', 'Fès as a Family', 'Fez en Familia', 'Fès in Famiglia',
              'Fès mit der Familie', 'فاس بصحبة العائلة', '家庭版非斯之旅', '가족과 함께하는 페스', 'Фес всей семьёй')
O4_DESC = _t(
 "Vivez une véritable aventure en famille, entre découvertes culturelles, expériences artisanales, plaisirs gourmands et escapades au grand air. Un séjour pensé pour éveiller la curiosité des petits comme des grands.",
 "Experience a true family adventure, between cultural discoveries, artisanal experiences, culinary pleasures and outdoor escapes. A stay designed to awaken the curiosity of young and old alike.",
 "Viva una verdadera aventura en familia, entre descubrimientos culturales, experiencias artesanales, placeres gastronómicos y escapadas al aire libre. Una estancia pensada para despertar la curiosidad de pequeños y mayores.",
 "Vivete una vera avventura in famiglia, tra scoperte culturali, esperienze artigianali, piaceri gastronomici e fughe all'aria aperta. Un soggiorno pensato per risvegliare la curiosità dei più piccoli come dei più grandi.",
 "Erleben Sie ein echtes Familienabenteuer zwischen kulturellen Entdeckungen, handwerklichen Erlebnissen, kulinarischen Genüssen und Ausflügen an der frischen Luft. Ein Aufenthalt, der die Neugier von Groß und Klein weckt.",
 "عيشوا مغامرة عائلية حقيقية، بين اكتشافات ثقافية، وتجارب حرفية، ومتع الطهي، ونزهات في الهواء الطلق. إقامة صُممت لإيقاظ فضول الصغار والكبار على حد سواء.",
 "开启一场真正的家庭冒险，涵盖文化探索、手工艺体验、美食乐趣与户外出游。这是一段为唤起大人与孩子好奇心而精心设计的旅程。",
 "문화 탐방, 공예 체험, 미식의 즐거움, 야외 나들이가 어우러진 진정한 가족 모험을 경험해 보세요. 어린이와 어른 모두의 호기심을 일깨우기 위해 설계된 특별한 숙박입니다.",
 "Проживите настоящее семейное приключение — культурные открытия, ремесленные мастер-классы, гастрономические удовольствия и вылазки на свежий воздух. Пребывание, созданное, чтобы пробудить любопытство и у детей, и у взрослых.")
O4_INCLUS = _t(
 ['4 nuits en suite familiale / chambres communicantes (selon disponibilité et composition de la famille)',
  'Petits-déjeuners', 'Visite guidée privée de la médina (demi-journée)', 'Tour des remparts en minivan privé',
  'Atelier de cuisine marocaine en famille', 'Atelier de zellige (2h)', 'Un repas Menu Découverte en famille',
  'Une excursion privée à la journée au choix (Moyen Atlas ou Meknès/Volubilis/Moulay Idriss — une seule incluse)',
  'Privilèges Alcazar selon leurs conditions'],
 ['4 nights in a family suite / connecting rooms (subject to availability and family size)',
  'Breakfasts', 'Private guided tour of the medina (half day)', 'Private minivan tour of the ramparts',
  'Family Moroccan cooking workshop', 'Zellige workshop (2h)', 'A family Discovery Menu meal',
  'A private day excursion of choice (Middle Atlas or Meknès/Volubilis/Moulay Idriss — only one included)',
  'Alcazar Privileges according to their conditions'],
 ['4 noches en suite familiar / habitaciones comunicadas (según disponibilidad y composición familiar)',
  'Desayunos', 'Visita guiada privada de la medina (media jornada)', 'Circuito de las murallas en minivan privado',
  'Taller de cocina marroquí en familia', 'Taller de zellige (2h)', 'Una comida Menú Descubrimiento en familia',
  'Una excursión privada de un día a elegir (Atlas Medio o Mequínez/Volubilis/Mulay Idriss — solo una incluida)',
  'Privilegios Alcazar según sus condiciones'],
 ['4 notti in suite familiare / camere comunicanti (secondo disponibilità e composizione familiare)',
  'Colazioni', 'Visita guidata privata della medina (mezza giornata)', 'Tour delle mura in minivan privato',
  'Laboratorio di cucina marocchina in famiglia', 'Laboratorio di zellige (2h)', 'Un pasto Menu Scoperta in famiglia',
  'Un\'escursione privata di un giorno a scelta (Medio Atlante o Meknès/Volubilis/Moulay Idriss — solo una inclusa)',
  'Privilegi Alcazar secondo le loro condizioni'],
 ['4 Nächte in Familiensuite / Verbindungszimmern (je nach Verfügbarkeit und Familiengröße)',
  'Frühstücke', 'Private geführte Medina-Tour (halbtägig)', 'Private Minivan-Tour entlang der Stadtmauern',
  'Marokkanischer Kochworkshop für die Familie', 'Zellige-Workshop (2 Std.)', 'Eine Mahlzeit nach dem Entdeckermenü für die Familie',
  'Ein privater Tagesausflug nach Wahl (Mittlerer Atlas oder Meknès/Volubilis/Moulay Idriss — nur einer inbegriffen)',
  'Alcazar-Privilegien gemäß ihren Bedingungen'],
 ['4 ليالٍ في جناح عائلي / غرف متصلة (حسب التوفر وتركيبة العائلة)',
  'وجبات الفطور', 'جولة خاصة مرشدة في المدينة العتيقة (نصف يوم)', 'جولة الأسوار بحافلة صغيرة خاصة',
  'ورشة الطبخ المغربي بصحبة العائلة', 'ورشة الزليج (ساعتان)', 'وجبة من قائمة الاكتشاف بصحبة العائلة',
  'رحلة خاصة ليوم واحد حسب الاختيار (الأطلس المتوسط أو مكناس/وليلي/مولاي إدريس — واحدة فقط مشمولة)',
  'امتيازات Alcazar وفق شروطها'],
 ['4晚家庭套房/相连客房（视可订情况及家庭构成而定）',
  '含早餐', '麦地那私人向导游览（半日）', '私人小型面包车城墙之旅',
  '家庭摩洛哥烹饪工作坊', '泽利吉瓷砖工作坊（2小时）', '家庭探索菜单用餐一份',
  '自选一日私人短途游（中阿特拉斯 或 梅克内斯/瓦卢比利斯/穆莱伊德里斯，仅含其中一项）',
  'Alcazar尊享礼遇（依其条件）'],
 ['가족 스위트 / 연결 객실 4박 (가용성 및 가족 구성에 따름)',
  '조식 포함', '메디나 프라이빗 가이드 투어(반나절)', '전용 미니밴 성벽 투어',
  '가족 모로코 요리 워크숍', '젤리주 타일 워크숍(2시간)', '가족 디스커버리 메뉴 식사 1회',
  '선택 가능한 당일 프라이빗 투어 (미들 아틀라스 또는 메크네스/볼루빌리스/물레이 이드리스 중 1개만 포함)',
  'Alcazar 프리미엄 혜택(해당 조건에 따름)'],
 ['4 ночи в семейном люксе / смежных номерах (в зависимости от наличия и состава семьи)',
  'Завтраки', 'Частная экскурсия с гидом по медине (полдня)', 'Частный тур на минивэне вокруг крепостных стен',
  'Семейный мастер-класс марокканской кухни', 'Мастер-класс по зеллиджу (2 ч)', 'Семейный приём пищи по меню "Открытие"',
  'Частная однодневная экскурсия на выбор (Средний Атлас или Мекнес/Волюбилис/Мулай-Идрис — включена только одна)',
  'Привилегии Alcazar согласно их условиям'])
O4_CTA = _t('Organiser mon séjour en famille', 'Plan my family stay', 'Organizar mi estancia en familia',
            'Organizzare il mio soggiorno in famiglia', 'Meinen Familienaufenthalt organisieren', 'تنظيم إقامتي العائلية',
            '安排我的家庭之旅', '가족 숙박 준비하기', 'Организовать моё семейное пребывание')
O4_EXCURSION_A = _t('Moyen Atlas (Ifrane, Azrou, Cèdre Gouraud, forêt des singes)',
                     'Middle Atlas (Ifrane, Azrou, the Gouraud Cedar, the monkey forest)',
                     'Atlas Medio (Ifrane, Azrou, Cedro Gouraud, bosque de los monos)',
                     'Medio Atlante (Ifrane, Azrou, Cedro Gouraud, foresta delle scimmie)',
                     'Mittlerer Atlas (Ifrane, Azrou, Gouraud-Zeder, Affenwald)',
                     'الأطلس المتوسط (إفران، أزرو، أرز "غورو"، غابة القرود)',
                     '中阿特拉斯山（伊夫兰、阿兹鲁、古罗雪松、猴子森林）',
                     '미들 아틀라스 (이프란, 아즈루, 구로 삼나무, 원숭이 숲)',
                     'Средний Атлас (Ифран, Азру, кедр Гуро, лес обезьян)')
O4_EXCURSION_B = _t('Meknès, Volubilis, Moulay Idriss Zerhoun', 'Meknès, Volubilis, Moulay Idriss Zerhoun',
                     'Mequínez, Volubilis, Mulay Idriss Zerhun', 'Meknès, Volubilis, Moulay Idriss Zerhoun',
                     'Meknès, Volubilis, Moulay Idriss Zerhoun', 'مكناس، وليلي، مولاي إدريس زرهون',
                     '梅克内斯、瓦卢比利斯、穆莱伊德里斯泽尔宏', '메크네스, 볼루빌리스, 물레이 이드리스 제르혼',
                     'Мекнес, Волюбилис, Мулай-Идрис-Зерхун')

OFFERS = [
    (O1_SURTITLE, O1_TITLE, O1_SIG, O1_DURATION, O1_DESC, O1_INCLUS, O1_CTA),
    (O2_SURTITLE, O2_TITLE, O2_SIG, O2_DURATION, O2_DESC, O2_INCLUS, O2_CTA),
    (O3_SURTITLE, O3_TITLE, O3_SIG, O3_DURATION, O3_DESC, O3_INCLUS, O3_CTA),
    (O4_SURTITLE, O4_TITLE, O4_SIG, O4_DURATION, O4_DESC, O4_INCLUS, O4_CTA),
]
OFFER_PHOTOS = [
    '/assets/media/rooms/suite-moulay-driss/1-card.jpg',
    '/assets/media/rooms/suite-grenat/1-card.jpg',
    '/assets/media/bo-tour.jpg',
    '/assets/media/bo-cuisine.jpg',
]

# ---------------------------------------------------------------------------
# Politique tarifaire (strictement sur devis)
# ---------------------------------------------------------------------------

TARIFF_POLICY_TITLE = _t('Un séjour sur mesure', 'A tailor-made stay', 'Una estancia a medida',
                          'Un soggiorno su misura', 'Ein maßgeschneiderter Aufenthalt', 'إقامة مصممة خصيصًا لكم',
                          '专属定制的住宿体验', '맞춤형 숙박', 'Пребывание на заказ')
TARIFF_POLICY_TEXT = _t(
 "Chaque offre est réservée directement auprès de notre maison et fait l'objet d'un devis personnalisé — aucun prix fixe ni tarif « à partir de ». Le devis tient compte des dates, de la catégorie de chambre, du nombre de voyageurs, de l'âge des enfants et des prestations sélectionnées. Les conditions de paiement, de modification et d'annulation vous sont communiquées avec votre devis.",
 "Each offer is booked directly with our house and is the subject of a personalised quote — no fixed price or \"from\" rate. The quote takes into account dates, room category, number of travellers, children's ages and selected services. Payment, modification and cancellation terms are provided with your quote.",
 "Cada oferta se reserva directamente con nuestra casa y es objeto de un presupuesto personalizado: sin precio fijo ni tarifa «desde». El presupuesto tiene en cuenta las fechas, la categoría de habitación, el número de viajeros, la edad de los niños y las prestaciones seleccionadas. Las condiciones de pago, modificación y cancelación se le comunican junto con su presupuesto.",
 "Ogni offerta si prenota direttamente con la nostra casa ed è oggetto di un preventivo personalizzato: nessun prezzo fisso né tariffa \"a partire da\". Il preventivo tiene conto delle date, della categoria di camera, del numero di viaggiatori, dell'età dei bambini e dei servizi selezionati. Le condizioni di pagamento, modifica e cancellazione vi vengono comunicate insieme al preventivo.",
 "Jedes Angebot wird direkt bei unserem Haus gebucht und ist Gegenstand eines individuellen Angebots – kein Festpreis, kein „ab“-Preis. Das Angebot berücksichtigt die Daten, die Zimmerkategorie, die Anzahl der Reisenden, das Alter der Kinder und die gewählten Leistungen. Zahlungs-, Änderungs- und Stornobedingungen werden Ihnen mit Ihrem Angebot mitgeteilt.",
 "يُحجز كل عرض مباشرة لدى بيتنا ويخضع لعرض سعر مخصص — دون سعر ثابت أو سعر «ابتداءً من». يأخذ عرض السعر بعين الاعتبار التواريخ، وفئة الغرفة، وعدد المسافرين، وأعمار الأطفال، والخدمات المختارة. تُبلَّغون بشروط الدفع والتعديل والإلغاء مع عرض السعر الخاص بكم.",
 "每款套餐均需直接向我们预订，并提供个性化报价——没有固定价格，也没有“起价”说法。报价将综合考虑入住日期、房型类别、旅客人数、儿童年龄及所选服务项目。付款、变更及取消条款将随报价一并告知。",
 "모든 패키지는 저희 리아드와 직접 예약하며, 맞춤형 견적을 통해 안내됩니다. 고정 가격이나 '~부터' 요금은 없습니다. 견적은 날짜, 객실 등급, 여행 인원, 자녀 연령, 선택하신 서비스를 종합적으로 고려합니다. 결제, 변경, 취소 조건은 견적과 함께 안내해 드립니다.",
 "Каждое предложение бронируется напрямую у нас и сопровождается индивидуальным расчётом — без фиксированной цены или тарифа «от». Расчёт учитывает даты, категорию номера, количество путешественников, возраст детей и выбранные услуги. Условия оплаты, изменения и отмены сообщаются вместе с вашим расчётом.")
TARIFF_ELIGIBILITY_NOTE = _t(
 "Transfert aéroport offert : les deux offres de 2 nuits ne l'incluent pas automatiquement (éligibles seulement si le séjour est prolongé à 3 nuits ou plus, et si la date d'arrivée correspond à la basse ou moyenne saison) ; les offres de 3 et 4 nuits y sont éligibles dans les mêmes conditions de saison.",
 "Complimentary airport transfer: the two 2-night offers do not automatically include it (eligible only if the stay is extended to 3 nights or more, and if the arrival date falls in the low or mid season); the 3- and 4-night offers are eligible under the same season conditions.",
 "Traslado al aeropuerto de cortesía: las dos ofertas de 2 noches no lo incluyen automáticamente (elegibles solo si la estancia se prolonga a 3 noches o más, y si la fecha de llegada corresponde a temporada baja o media); las ofertas de 3 y 4 noches son elegibles en las mismas condiciones de temporada.",
 "Transfer aeroportuale offerto: le due offerte di 2 notti non lo includono automaticamente (idonee solo se il soggiorno è prolungato a 3 notti o più, e se la data di arrivo corrisponde alla bassa o media stagione); le offerte di 3 e 4 notti sono idonee alle stesse condizioni di stagione.",
 "Kostenloser Flughafentransfer: Die beiden 2-Nächte-Angebote beinhalten ihn nicht automatisch (nur berechtigt, wenn der Aufenthalt auf 3 Nächte oder mehr verlängert wird und das Ankunftsdatum in die Neben- oder Zwischensaison fällt); die 3- und 4-Nächte-Angebote sind unter denselben Saisonbedingungen berechtigt.",
 "النقل المجاني من المطار: لا يشمل العرضان لليلتين هذا النقل تلقائيًا (يحق الاستفادة منه فقط إذا مُددت الإقامة إلى 3 ليالٍ أو أكثر، وكان تاريخ الوصول يوافق الموسم المنخفض أو المتوسط)؛ أما عروض 3 و4 ليالٍ فتستفيد منه وفق نفس شروط الموسم.",
 "免费机场接机：两款2晚套餐不自动包含此服务（仅当住宿延长至3晚及以上，且抵达日期在淡季或平季时方可享有）；3晚及4晚套餐在相同季节条件下可享有此服务。",
 "무료 공항 영접: 2박 패키지 두 가지는 자동으로 포함되지 않습니다(3박 이상으로 연장하고, 도착일이 비수기 또는 중간 시즌에 해당하는 경우에만 적용). 3박 및 4박 패키지는 동일한 시즌 조건 하에 적용됩니다.",
 "Бесплатный трансфер из аэропорта: два предложения на 2 ночи не включают его автоматически (право на него возникает только при продлении пребывания до 3 ночей и более, и если дата заезда приходится на низкий или средний сезон); предложения на 3 и 4 ночи имеют право на него при тех же сезонных условиях.")
TARIFF_ELIGIBILITY_NOTE = with_transfer_confirm(TARIFF_ELIGIBILITY_NOTE)

# ---------------------------------------------------------------------------
# Demande de devis
# ---------------------------------------------------------------------------

CTA_QUOTE_LABEL = _t('Demande de devis', 'Quote request', 'Solicitud de presupuesto',
                      'Richiesta di preventivo', 'Angebotsanfrage', 'طلب عرض سعر',
                      '申请报价', '견적 요청', 'Запрос на расчёт')

CONTACT_PREFILL_MSG = _t(
 "Demande de devis — Offre : {offer} / Date d'arrivée : / Durée : / Nombre d'adultes : / Nombre d'enfants et âges : / Préférence d'hébergement : / Excursion choisie (si Fès en Famille, A = Moyen Atlas ou B = Meknès/Volubilis/Moulay Idriss) : / Demandes particulières : ",
 "Quote request — Offer: {offer} / Arrival date: / Duration: / Number of adults: / Number of children and ages: / Accommodation preference: / Chosen excursion (if Fès as a Family, A = Middle Atlas or B = Meknès/Volubilis/Moulay Idriss): / Special requests: ",
 "Solicitud de presupuesto — Oferta: {offer} / Fecha de llegada: / Duración: / Número de adultos: / Número de niños y edades: / Preferencia de alojamiento: / Excursión elegida (si Fez en Familia, A = Atlas Medio o B = Mequínez/Volubilis/Mulay Idriss): / Peticiones especiales: ",
 "Richiesta di preventivo — Offerta: {offer} / Data di arrivo: / Durata: / Numero di adulti: / Numero di bambini ed età: / Preferenza di alloggio: / Escursione scelta (se Fès in Famiglia, A = Medio Atlante o B = Meknès/Volubilis/Moulay Idriss): / Richieste particolari: ",
 "Angebotsanfrage — Angebot: {offer} / Ankunftsdatum: / Dauer: / Anzahl Erwachsene: / Anzahl Kinder und Alter: / Unterkunftspräferenz: / Gewählter Ausflug (bei Fès mit der Familie, A = Mittlerer Atlas oder B = Meknès/Volubilis/Moulay Idriss): / Besondere Wünsche: ",
 "طلب عرض سعر — العرض: {offer} / تاريخ الوصول: / المدة: / عدد البالغين: / عدد الأطفال وأعمارهم: / تفضيل الإقامة: / الرحلة المختارة (في حال فاس بصحبة العائلة، أ = الأطلس المتوسط أو ب = مكناس/وليلي/مولاي إدريس): / طلبات خاصة: ",
 "报价申请 — 套餐：{offer} / 抵达日期： / 时长： / 成人人数： / 儿童人数及年龄： / 住宿偏好： / 所选短途游（若为家庭版非斯之旅，A=中阿特拉斯 或 B=梅克内斯/瓦卢比利斯/穆莱伊德里斯）： / 特殊要求： ",
 "견적 요청 — 패키지: {offer} / 도착 날짜: / 숙박 기간: / 성인 인원수: / 자녀 인원수 및 연령: / 숙소 선호 사항: / 선택 투어(가족과 함께하는 페스의 경우, A = 미들 아틀라스 또는 B = 메크네스/볼루빌리스/물레이 이드리스): / 특별 요청 사항: ",
 "Запрос на расчёт — Предложение: {offer} / Дата заезда: / Продолжительность: / Количество взрослых: / Количество детей и возраст: / Предпочтения по размещению: / Выбранная экскурсия (для «Фес всей семьёй»: A = Средний Атлас или B = Мекнес/Волюбилис/Мулай-Идрис): / Особые пожелания: ")

CONTACT_CATEGORY_LABEL = {  # réutilise l'option "Réservation (chambre/suite)" déjà existante dans
 # le formulaire de contact (build.py CONTACT_CATEGORY) — un séjour/offre est avant tout une
 # réservation de chambre ou suite, aucune nouvelle catégorie n'est créée pour §7.
 'fr': 'Réservation (chambre/suite)', 'en': 'Room/suite booking', 'es': 'Reserva de habitación/suite',
 'it': 'Prenotazione camera/suite', 'de': 'Zimmer-/Suitenbuchung', 'ar': 'حجز غرفة/جناح',
 'zh': '客房/套房预订', 'ko': '객실/스위트 예약', 'ru': 'Бронирование номера/люкса',
}

WA_MESSAGE = _t(
 "Bonjour, je souhaite demander un devis personnalisé pour un séjour au Grand Alcazar. Offre souhaitée : {offer}. Pourriez-vous me faire une proposition ? Date d'arrivée, durée, nombre d'adultes et d'enfants (avec âges) : ",
 "Hello, I would like to request a personalised quote for a stay at Le Grand Alcazar. Offer of choice: {offer}. Could you send me a proposal? Arrival date, duration, number of adults and children (with ages): ",
 "Hola, deseo solicitar un presupuesto personalizado para una estancia en Le Grand Alcazar. Oferta deseada: {offer}. ¿Podrían enviarme una propuesta? Fecha de llegada, duración, número de adultos y niños (con edades): ",
 "Buongiorno, desidero richiedere un preventivo personalizzato per un soggiorno al Grand Alcazar. Offerta desiderata: {offer}. Potreste inviarmi una proposta? Data di arrivo, durata, numero di adulti e bambini (con età): ",
 "Guten Tag, ich möchte gerne ein individuelles Angebot für einen Aufenthalt im Le Grand Alcazar anfragen. Gewünschtes Angebot: {offer}. Könnten Sie mir einen Vorschlag zusenden? Ankunftsdatum, Dauer, Anzahl Erwachsene und Kinder (mit Alter): ",
 "مرحبًا، أرغب في طلب عرض سعر مخصص لإقامة في Le Grand Alcazar. العرض المرغوب: {offer}. هل يمكنكم إرسال اقتراح لي؟ تاريخ الوصول، المدة، عدد البالغين والأطفال (مع أعمارهم): ",
 "您好，我想为在Le Grand Alcazar的住宿申请一份个性化报价。所选套餐：{offer}。请问能否为我提供方案？抵达日期、时长、成人及儿童人数（含年龄）：",
 "안녕하세요, Le Grand Alcazar 숙박을 위한 맞춤 견적을 요청하고 싶습니다. 희망 패키지: {offer}. 제안서를 보내주실 수 있을까요? 도착 날짜, 숙박 기간, 성인 및 자녀 인원수(연령 포함): ",
 "Здравствуйте, я хотел(а) бы запросить индивидуальный расчёт для пребывания в Le Grand Alcazar. Выбранное предложение: {offer}. Не могли бы вы прислать мне предложение? Дата заезда, продолжительность, количество взрослых и детей (с возрастом): ")

CONNECTING_ROOMS_NOTE = _t(
 "Pour un séjour en famille ou entre amis, nous pouvons vous proposer les chambres communicantes Grenat et Grenadine, selon leur disponibilité.",
 "For a family or group stay, we can offer you the connecting rooms Grenat and Grenadine, subject to availability.",
 "Para una estancia en familia o entre amigos, podemos proponerles las habitaciones comunicadas Grenat y Grenadine, según su disponibilidad.",
 "Per un soggiorno in famiglia o tra amici, possiamo proporvi le camere comunicanti Grenat e Grenadine, secondo la loro disponibilità.",
 "Für einen Aufenthalt mit der Familie oder unter Freunden können wir Ihnen die Verbindungszimmer Grenat und Grenadine anbieten, vorbehaltlich ihrer Verfügbarkeit.",
 "من أجل إقامة عائلية أو بين الأصدقاء، يمكننا أن نقترح عليكم الغرفتين المتصلتين «الغرنيط» و«الغرناتين»، حسب توفرهما.",
 "如家庭或好友结伴出行，我们可根据可订情况为您推荐相连客房 Grenat 与 Grenadine。",
 "가족 또는 친구와 함께하는 숙박의 경우, 가용성에 따라 연결 객실인 그르나(Grenat)와 그르나딘(Grenadine)을 제안해 드릴 수 있습니다.",
 "Для семейного отдыха или отдыха с друзьями мы можем предложить вам смежные номера Грена и Гренадин, при наличии свободных мест.")

CTA_BOOK_HINT = _t('Réservation directe uniquement — devis sur demande, jamais via le moteur de réservation en ligne.',
                     'Direct booking only — quote on request, never through the online booking engine.',
                     'Solo reserva directa — presupuesto a petición, nunca a través del motor de reservas en línea.',
                     'Solo prenotazione diretta — preventivo su richiesta, mai tramite il motore di prenotazione online.',
                     'Nur Direktbuchung — Angebot auf Anfrage, niemals über die Online-Buchungsmaschine.',
                     'الحجز المباشر فقط — عرض السعر عند الطلب، وليس أبدًا عبر محرك الحجز عبر الإنترنت.',
                     '仅限直接预订——报价需申请获取，绝不通过在线预订系统办理。',
                     '직접 예약만 가능 — 견적은 요청 시 제공되며, 온라인 예약 시스템을 통해서는 제공되지 않습니다.',
                     'Только прямое бронирование — расчёт по запросу, никогда через систему онлайн-бронирования.')
