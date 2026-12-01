# -*- coding: utf-8 -*-
"""Lot consolidé §5 — Circuit privé Fès–Marrakech via le désert (nouvelle page individuelle,
liée depuis Expériences). Source exclusive : COMMERCIAL_SPECIFICATIONS.md (§5). Aucun fait,
prix, durée, étape ou hébergement inventé. Page construite et livrée en prévisualisation
uniquement (noindex global du build LGA_PREVIEW=1, cf. build.py) — aucune mise en vente
publique, aucune déclaration d'agrément/garantie juridique non confirmée."""

LANGS = ['fr', 'en', 'es', 'it', 'de', 'ar', 'zh', 'ko', 'ru']
from commercial import t as _t

# ---------------------------------------------------------------------------
# Identité
# ---------------------------------------------------------------------------

SURTITLE = _t('Un voyage au cœur du Maroc', 'A journey into the heart of Morocco',
              'Un viaje al corazón de Marruecos', 'Un viaggio nel cuore del Marocco',
              'Eine Reise ins Herz Marokkos', 'رحلة إلى قلب المغرب',
              '一场深入摩洛哥心脏地带的旅程', '모로코의 심장부로 떠나는 여행',
              'Путешествие в самое сердце Марокко')

TITLE = _t('Des dunes aux cités impériales', 'From the dunes to the imperial cities',
           'De las dunas a las ciudades imperiales', 'Dalle dune alle città imperiali',
           'Von den Dünen zu den Kaiserstädten', 'من الكثبان الرملية إلى المدن الإمبراطورية',
           '从沙丘到帝王之城', '사막 모래언덕에서 제국 도시까지', 'От дюн до имперских городов')

SIGNATURE = _t('Trois jours, deux nuits, des souvenirs pour toujours',
               'Three days, two nights, memories for a lifetime',
               'Tres días, dos noches, recuerdos para siempre',
               'Tre giorni, due notti, ricordi per sempre',
               'Drei Tage, zwei Nächte, Erinnerungen für immer',
               'ثلاثة أيام، ليلتان، وذكريات تدوم إلى الأبد',
               '三天两夜，留下永恒的回忆',
               '3일 2박, 영원히 남을 추억',
               'Три дня, две ночи и воспоминания на всю жизнь')

SEO_LABEL = _t('Circuit privé Fès–Marrakech via le désert — 3 jours et 2 nuits',
                'Private Fès–Marrakech circuit via the desert — 3 days, 2 nights',
                'Circuito privado Fez–Marrakech vía el desierto — 3 días y 2 noches',
                'Tour privato Fès–Marrakech via il deserto — 3 giorni e 2 notti',
                'Private Rundreise Fès–Marrakesch über die Wüste — 3 Tage, 2 Nächte',
                'جولة خاصة فاس-مراكش عبر الصحراء — 3 أيام وليلتان',
                '私人非斯—马拉喀什沙漠之旅——3天2夜',
                '페스-마라케시 사막 경유 프라이빗 투어 — 2박 3일',
                'Частный маршрут Фес–Марракеш через пустыню — 3 дня, 2 ночи')

INTRO = _t(
"""Entre Fès et Marrakech, le Maroc dévoile toute la richesse de ses paysages et de ses traditions.

Le Grand Alcazar vous invite à transformer votre trajet entre ces deux cités impériales en un véritable voyage de découverte, à travers les montagnes de l'Atlas, les vallées verdoyantes, les anciennes kasbahs et les dunes majestueuses du Sahara.

À bord d'un minivan privé avec chauffeur, traversez des paysages fascinants, découvrez des villages chargés d'histoire et vivez une expérience singulière au rythme du Maroc.

Passez une nuit dans un bivouac de luxe à Merzouga et une nuit à Aït Ben Haddou ou dans la région de Ouarzazate.

Proposé dans les deux sens, ce circuit privé de trois jours est à vivre en couple, en famille ou entre amis.""",
"""Between Fès and Marrakech, Morocco reveals the full richness of its landscapes and traditions.

Le Grand Alcazar invites you to turn your journey between these two imperial cities into a true voyage of discovery, through the Atlas mountains, verdant valleys, ancient kasbahs and the majestic dunes of the Sahara.

Aboard a private minivan with driver, cross fascinating landscapes, discover villages steeped in history and live a singular experience at the pace of Morocco.

Spend a night in a luxury bivouac in Merzouga and a night in Aït Ben Haddou or the Ouarzazate region.

Available in both directions, this private three-day circuit is to be lived as a couple, as a family or with friends.""",
"""Entre Fez y Marrakech, Marruecos revela toda la riqueza de sus paisajes y tradiciones.

Le Grand Alcazar le invita a transformar su trayecto entre estas dos ciudades imperiales en un verdadero viaje de descubrimiento, a través de las montañas del Atlas, los valles verdes, las antiguas kasbahs y las majestuosas dunas del Sáhara.

A bordo de un minivan privado con chófer, atraviese paisajes fascinantes, descubra pueblos cargados de historia y viva una experiencia singular al ritmo de Marruecos.

Pase una noche en un vivac de lujo en Merzouga y una noche en Aït Ben Haddou o en la región de Ouarzazate.

Propuesto en ambos sentidos, este circuito privado de tres días está pensado para vivirlo en pareja, en familia o entre amigos.""",
"""Tra Fès e Marrakech, il Marocco svela tutta la ricchezza dei suoi paesaggi e delle sue tradizioni.

Il Grand Alcazar vi invita a trasformare il vostro tragitto tra queste due città imperiali in un vero viaggio di scoperta, attraverso le montagne dell'Atlante, le valli verdeggianti, le antiche kasbah e le maestose dune del Sahara.

A bordo di un minivan privato con autista, attraversate paesaggi affascinanti, scoprite villaggi ricchi di storia e vivete un'esperienza unica al ritmo del Marocco.

Trascorrete una notte in un bivacco di lusso a Merzouga e una notte ad Aït Ben Haddou o nella regione di Ouarzazate.

Proposto nei due sensi, questo tour privato di tre giorni è da vivere in coppia, in famiglia o tra amici.""",
"""Zwischen Fès und Marrakesch offenbart Marokko den ganzen Reichtum seiner Landschaften und Traditionen.

Das Le Grand Alcazar lädt Sie ein, Ihre Fahrt zwischen diesen beiden Kaiserstädten in eine echte Entdeckungsreise zu verwandeln – durch die Atlasberge, grüne Täler, alte Kasbahs und die majestätischen Dünen der Sahara.

An Bord eines privaten Minivans mit Fahrer durchqueren Sie faszinierende Landschaften, entdecken geschichtsträchtige Dörfer und erleben ein einzigartiges Erlebnis im Rhythmus Marokkos.

Verbringen Sie eine Nacht in einem Luxus-Biwak in Merzouga und eine Nacht in Aït Ben Haddou oder in der Region Ouarzazate.

In beide Richtungen angeboten, ist diese private Dreitagestour ideal für Paare, Familien oder Freunde.""",
"""بين فاس ومراكش، يكشف المغرب عن كامل ثراء مناظره الطبيعية وتقاليده.

يدعوكم Le Grand Alcazar لتحويل رحلتكم بين هاتين المدينتين الإمبراطوريتين إلى رحلة اكتشاف حقيقية، عبر جبال الأطلس والوديان الخضراء والقصبات القديمة وكثبان الصحراء الشامخة.

على متن حافلة صغيرة خاصة مع سائق، اعبروا مناظر طبيعية آسرة، واكتشفوا قرى عريقة بتاريخها، وعيشوا تجربة فريدة على إيقاع المغرب.

اقضوا ليلة في مخيم فاخر في مرزوكة وليلة في آيت بن حدو أو في منطقة ورزازات.

تُقترح هذه الجولة الخاصة التي تدوم ثلاثة أيام في كلا الاتجاهين، لتعيشوها كزوجين أو كعائلة أو بين أصدقاء.""",
"""在非斯与马拉喀什之间，摩洛哥展现出其风光与传统的全部魅力。

Le Grand Alcazar邀您将两座帝王之城之间的旅途化作一场真正的探索之旅，穿越阿特拉斯山脉、翠绿的山谷、古老的卡斯巴城堡，以及撒哈拉沙漠雄伟的沙丘。

乘坐带司机的私人小型面包车，穿越令人着迷的风光，探访历史悠久的村庄，以摩洛哥的节奏，体验一段独特的旅程。

在梅尔祖卡的豪华宿营地度过一晚，在艾本哈杜或瓦尔扎扎特地区再度过一晚。

该私人三日行程双向均可预订，适合情侣、家庭或好友结伴而行。""",
"""페스와 마라케시 사이, 모로코는 그 풍경과 전통의 모든 풍요로움을 펼쳐 보입니다.

Le Grand Alcazar는 두 제국 도시를 잇는 여정을, 아틀라스 산맥과 푸른 계곡, 오래된 카스바 요새, 그리고 사하라의 웅장한 모래언덕을 가로지르는 진정한 발견의 여행으로 바꿔드립니다.

기사가 동행하는 전용 미니밴을 타고 매혹적인 풍경을 가로지르며, 역사 깊은 마을들을 발견하고, 모로코의 리듬에 맞춘 특별한 경험을 누려보세요.

메르주가의 럭셔리 비부악(사막 캠프)에서 하룻밤을, 아이트 벤 하두 또는 와르자자트 지역에서 또 하룻밤을 보냅니다.

양방향으로 제공되는 이 3일간의 프라이빗 투어는 커플, 가족, 또는 친구들과 함께 즐기기에 좋습니다.""",
"""Между Фесом и Марракешем Марокко раскрывает всё богатство своих пейзажей и традиций.

Le Grand Alcazar приглашает вас превратить путь между этими двумя имперскими городами в настоящее путешествие-открытие — через горы Атласа, зелёные долины, старинные касбы и величественные дюны Сахары.

На частном минивэне с водителем вы пересечёте завораживающие пейзажи, откроете для себя деревни с богатой историей и проживёте неповторимый опыт в ритме Марокко.

Проведите одну ночь в роскошном бивуаке в Мерзуге и одну ночь в Аит-Бен-Хадду или в регионе Уарзазат.

Этот частный трёхдневный маршрут, предлагаемый в обоих направлениях, можно пережить вдвоём, всей семьёй или с друзьями.""")

CARACTERISTIQUES = _t(
 '3 jours, 2 nuits · 2-6 voyageurs · minivan privé avec chauffeur · hébergements inclus · demi-pension · disponible dans les deux sens · sur réservation préalable',
 '3 days, 2 nights · 2-6 travellers · private minivan with driver · accommodation included · half board · available in both directions · prior reservation required',
 '3 días, 2 noches · 2-6 viajeros · minivan privado con chófer · alojamiento incluido · media pensión · disponible en ambos sentidos · con reserva previa',
 '3 giorni, 2 notti · 2-6 viaggiatori · minivan privato con autista · alloggi inclusi · mezza pensione · disponibile nei due sensi · su prenotazione preventiva',
 '3 Tage, 2 Nächte · 2-6 Reisende · privater Minivan mit Fahrer · Unterkünfte inbegriffen · Halbpension · in beide Richtungen verfügbar · nach vorheriger Reservierung',
 '3 أيام، ليلتان · من 2 إلى 6 مسافرين · حافلة صغيرة خاصة مع سائق · الإقامة مشمولة · نصف إقامة · متاحة في الاتجاهين · بحجز مسبق',
 '3天2夜 · 2-6名旅客 · 配司机的私人小型面包车 · 含住宿 · 半食宿 · 双向可选 · 需提前预订',
 '2박 3일 · 2~6인 · 기사 동행 전용 미니밴 · 숙박 포함 · 조식 및 석식 포함 · 양방향 이용 가능 · 사전 예약 필수',
 '3 дня, 2 ночи · 2-6 путешественников · частный минивэн с водителем · проживание включено · полупансион · доступно в обоих направлениях · по предварительному бронированию')

DIRECTION_A = _t('Fès → Marrakech', 'Fès → Marrakech', 'Fez → Marrakech', 'Fès → Marrakech',
                  'Fès → Marrakesch', 'فاس ← مراكش', '非斯 → 马拉喀什', '페스 → 마라케시', 'Фес → Марракеш')
DIRECTION_B = _t('Marrakech → Fès', 'Marrakech → Fès', 'Marrakech → Fez', 'Marrakech → Fès',
                  'Marrakesch → Fès', 'مراكش ← فاس', '马拉喀什 → 非斯', '마라케시 → 페스', 'Марракеш → Фес')

DAY_LABEL = _t('Jour {n}', 'Day {n}', 'Día {n}', 'Giorno {n}', 'Tag {n}', 'اليوم {n}', '第{n}天', '{n}일차', 'День {n}')

# Itinéraire A — Fès → Marrakech
ITIN_A = [
    _t("De Fès aux dunes de Merzouga",
       "From Fès to the Merzouga dunes", "De Fez a las dunas de Merzouga",
       "Da Fès alle dune di Merzouga", "Von Fès zu den Dünen von Merzouga",
       "من فاس إلى كثبان مرزوكة", "从非斯到梅尔祖卡沙丘", "페스에서 메르주가 모래언덕까지",
       "От Феса до дюн Мерзуги"),
    _t("Fès → Ifrane → Azrou → Midelt → vallée du Ziz → Errachidia → Erfoud → Merzouga. Conduite indicative 7-8h (hors arrêts). Nuit bivouac de luxe à Merzouga. Dîner + petit-déjeuner inclus.",
       "Fès → Ifrane → Azrou → Midelt → Ziz valley → Errachidia → Erfoud → Merzouga. Indicative driving time 7-8h (excluding stops). Night in a luxury bivouac in Merzouga. Dinner + breakfast included.",
       "Fez → Ifrane → Azrou → Midelt → valle del Ziz → Errachidia → Erfoud → Merzouga. Conducción indicativa 7-8h (sin paradas). Noche en vivac de lujo en Merzouga. Cena + desayuno incluidos.",
       "Fès → Ifrane → Azrou → Midelt → valle dello Ziz → Errachidia → Erfoud → Merzouga. Guida indicativa 7-8h (soste escluse). Notte in bivacco di lusso a Merzouga. Cena + colazione incluse.",
       "Fès → Ifrane → Azrou → Midelt → Ziz-Tal → Errachidia → Erfoud → Merzouga. Richtwert Fahrzeit 7-8 Std. (ohne Stopps). Nacht im Luxus-Biwak in Merzouga. Abendessen + Frühstück inbegriffen.",
       "فاس ← إفران ← أزرو ← ميدلت ← وادي زيز ← الراشيدية ← أرفود ← مرزوكة. مدة القيادة التقريبية 7-8 ساعات (دون احتساب التوقفات). ليلة في مخيم فاخر بمرزوكة. العشاء والفطور مشمولان.",
       "非斯 → 伊夫兰 → 阿兹鲁 → 米德勒特 → 齐兹河谷 → 埃拉奇迪亚 → 埃尔福德 → 梅尔祖卡。预计行车时间7-8小时（不含停留）。夜宿梅尔祖卡豪华宿营地，含晚餐和早餐。",
       "페스 → 이프란 → 아즈루 → 미델트 → 지즈 계곡 → 에라시디아 → 에르푸드 → 메르주가. 예상 주행 시간 7~8시간(정차 제외). 메르주가 럭셔리 비부악에서 숙박, 석식 및 조식 포함.",
       "Фес → Ифран → Азру → Мидельт → долина Зиз → Эррашидия → Эрфуд → Мерзуга. Ориентировочное время в пути 7-8 ч (без учёта остановок). Ночь в роскошном бивуаке в Мерзуге. Ужин и завтрак включены."),
    _t("Du Sahara aux anciennes kasbahs",
       "From the Sahara to the ancient kasbahs", "Del Sáhara a las antiguas kasbahs",
       "Dal Sahara alle antiche kasbah", "Von der Sahara zu den alten Kasbahs",
       "من الصحراء إلى القصبات القديمة", "从撒哈拉到古老的卡斯巴城堡", "사하라에서 고대 카스바까지",
       "От Сахары до старинных касб"),
    _t("Merzouga → gorges du Todgha → gorges du Dadès → vallée des Roses → Ouarzazate → Aït Ben Haddou. Conduite indicative 6-7h. Nuit à Aït Ben Haddou ou région de Ouarzazate. Dîner + petit-déjeuner inclus.",
       "Merzouga → Todgha gorges → Dadès gorges → Valley of Roses → Ouarzazate → Aït Ben Haddou. Indicative driving time 6-7h. Night in Aït Ben Haddou or the Ouarzazate region. Dinner + breakfast included.",
       "Merzouga → gargantas del Todgha → gargantas del Dadès → valle de las Rosas → Ouarzazate → Aït Ben Haddou. Conducción indicativa 6-7h. Noche en Aït Ben Haddou o en la región de Ouarzazate. Cena + desayuno incluidos.",
       "Merzouga → gole del Todgha → gole del Dadès → valle delle Rose → Ouarzazate → Aït Ben Haddou. Guida indicativa 6-7h. Notte ad Aït Ben Haddou o nella regione di Ouarzazate. Cena + colazione incluse.",
       "Merzouga → Todgha-Schlucht → Dadès-Schlucht → Rosental → Ouarzazate → Aït Ben Haddou. Richtwert Fahrzeit 6-7 Std. Nacht in Aït Ben Haddou oder der Region Ouarzazate. Abendessen + Frühstück inbegriffen.",
       "مرزوكة ← مضايق تودغى ← مضايق دادس ← وادي الورود ← ورزازات ← آيت بن حدو. مدة القيادة التقريبية 6-7 ساعات. ليلة في آيت بن حدو أو منطقة ورزازات. العشاء والفطور مشمولان.",
       "梅尔祖卡 → 托德拉峡谷 → 达德斯峡谷 → 玫瑰谷 → 瓦尔扎扎特 → 艾本哈杜。预计行车时间6-7小时。夜宿艾本哈杜或瓦尔扎扎特地区，含晚餐和早餐。",
       "메르주가 → 토드라 협곡 → 다데스 협곡 → 장미 계곡 → 와르자자트 → 아이트 벤 하두. 예상 주행 시간 6~7시간. 아이트 벤 하두 또는 와르자자트 지역에서 숙박, 석식 및 조식 포함.",
       "Мерзуга → ущелье Тодра → ущелье Дадес → долина Роз → Уарзазат → Аит-Бен-Хадду. Ориентировочное время в пути 6-7 ч. Ночь в Аит-Бен-Хадду или регионе Уарзазат. Ужин и завтрак включены."),
    _t("À travers le Haut Atlas vers Marrakech",
       "Across the High Atlas to Marrakech", "A través del Alto Atlas hacia Marrakech",
       "Attraverso l'Alto Atlante verso Marrakech", "Durch den Hohen Atlas nach Marrakesch",
       "عبر الأطلس الكبير نحو مراكش", "穿越高阿特拉斯山脉前往马拉喀什", "하이 아틀라스를 지나 마라케시로",
       "Через Высокий Атлас в Марракеш"),
    _t("Aït Ben Haddou → Tamdaght → vallée de l'Ounila → kasbah de Télouet → col du Tizi n'Tichka → Al Haouz → Marrakech. Conduite indicative 4-5h. Arrivée à Marrakech.",
       "Aït Ben Haddou → Tamdaght → Ounila valley → Télouet kasbah → Tizi n'Tichka pass → Al Haouz → Marrakech. Indicative driving time 4-5h. Arrival in Marrakech.",
       "Aït Ben Haddou → Tamdaght → valle del Ounila → kasbah de Télouet → puerto de Tizi n'Tichka → Al Haouz → Marrakech. Conducción indicativa 4-5h. Llegada a Marrakech.",
       "Aït Ben Haddou → Tamdaght → valle dell'Ounila → kasbah di Télouet → colle di Tizi n'Tichka → Al Haouz → Marrakech. Guida indicativa 4-5h. Arrivo a Marrakech.",
       "Aït Ben Haddou → Tamdaght → Ounila-Tal → Kasbah Télouet → Tizi-n'Tichka-Pass → Al Haouz → Marrakesch. Richtwert Fahrzeit 4-5 Std. Ankunft in Marrakesch.",
       "آيت بن حدو ← تمدغت ← وادي أونيلا ← قصبة تيلوت ← ممر تيزي نتيشكا ← الحوز ← مراكش. مدة القيادة التقريبية 4-5 ساعات. الوصول إلى مراكش.",
       "艾本哈杜 → 坦姆达格特 → 乌尼拉山谷 → 泰卢特卡斯巴 → 提兹恩提契卡山口 → 阿尔霍兹 → 马拉喀什。预计行车时间4-5小时。抵达马拉喀什。",
       "아이트 벤 하두 → 탐다그트 → 우닐라 계곡 → 텔루에트 카스바 → 티지 은티슈카 고개 → 알하우즈 → 마라케시. 예상 주행 시간 4~5시간. 마라케시 도착.",
       "Аит-Бен-Хадду → Тамдагт → долина Унила → касба Телуэт → перевал Тизи-н-Тишка → Аль-Хауз → Марракеш. Ориентировочное время в пути 4-5 ч. Прибытие в Марракеш."),
]

# Itinéraire B — Marrakech → Fès (symétrique)
ITIN_B = [
    _t("De Marrakech à Aït Ben Haddou",
       "From Marrakech to Aït Ben Haddou", "De Marrakech a Aït Ben Haddou",
       "Da Marrakech ad Aït Ben Haddou", "Von Marrakesch nach Aït Ben Haddou",
       "من مراكش إلى آيت بن حدو", "从马拉喀什到艾本哈杜", "마라케시에서 아이트 벤 하두까지",
       "От Марракеша до Аит-Бен-Хадду"),
    _t("Marrakech → Al Haouz → col du Tizi n'Tichka → kasbah de Télouet → vallée de l'Ounila → Tamdaght → Aït Ben Haddou. Conduite indicative 4-5h. Nuit à Aït Ben Haddou/région de Ouarzazate. Dîner + petit-déjeuner inclus.",
       "Marrakech → Al Haouz → Tizi n'Tichka pass → Télouet kasbah → Ounila valley → Tamdaght → Aït Ben Haddou. Indicative driving time 4-5h. Night in Aït Ben Haddou/Ouarzazate region. Dinner + breakfast included.",
       "Marrakech → Al Haouz → puerto de Tizi n'Tichka → kasbah de Télouet → valle del Ounila → Tamdaght → Aït Ben Haddou. Conducción indicativa 4-5h. Noche en Aït Ben Haddou/región de Ouarzazate. Cena + desayuno incluidos.",
       "Marrakech → Al Haouz → colle di Tizi n'Tichka → kasbah di Télouet → valle dell'Ounila → Tamdaght → Aït Ben Haddou. Guida indicativa 4-5h. Notte ad Aït Ben Haddou/regione di Ouarzazate. Cena + colazione incluse.",
       "Marrakesch → Al Haouz → Tizi-n'Tichka-Pass → Kasbah Télouet → Ounila-Tal → Tamdaght → Aït Ben Haddou. Richtwert Fahrzeit 4-5 Std. Nacht in Aït Ben Haddou/Region Ouarzazate. Abendessen + Frühstück inbegriffen.",
       "مراكش ← الحوز ← ممر تيزي نتيشكا ← قصبة تيلوت ← وادي أونيلا ← تمدغت ← آيت بن حدو. مدة القيادة التقريبية 4-5 ساعات. ليلة في آيت بن حدو/منطقة ورزازات. العشاء والفطور مشمولان.",
       "马拉喀什 → 阿尔霍兹 → 提兹恩提契卡山口 → 泰卢特卡斯巴 → 乌尼拉山谷 → 坦姆达格特 → 艾本哈杜。预计行车时间4-5小时。夜宿艾本哈杜/瓦尔扎扎特地区，含晚餐和早餐。",
       "마라케시 → 알하우즈 → 티지 은티슈카 고개 → 텔루에트 카스바 → 우닐라 계곡 → 탐다그트 → 아이트 벤 하두. 예상 주행 시간 4~5시간. 아이트 벤 하두/와르자자트 지역에서 숙박, 석식 및 조식 포함.",
       "Марракеш → Аль-Хауз → перевал Тизи-н-Тишка → касба Телуэт → долина Унила → Тамдагт → Аит-Бен-Хадду. Ориентировочное время в пути 4-5 ч. Ночь в Аит-Бен-Хадду/регионе Уарзазат. Ужин и завтрак включены."),
    _t("Des kasbahs aux dunes du Sahara",
       "From the kasbahs to the dunes of the Sahara", "De las kasbahs a las dunas del Sáhara",
       "Dalle kasbah alle dune del Sahara", "Von den Kasbahs zu den Dünen der Sahara",
       "من القصبات إلى كثبان الصحراء", "从卡斯巴城堡到撒哈拉沙丘", "카스바에서 사하라 모래언덕까지",
       "От касб до дюн Сахары"),
    _t("Aït Ben Haddou → Ouarzazate → gorges du Dadès → gorges du Todgha → Merzouga. Conduite indicative 6-7h. Nuit bivouac de luxe à Merzouga. Dîner + petit-déjeuner inclus.",
       "Aït Ben Haddou → Ouarzazate → Dadès gorges → Todgha gorges → Merzouga. Indicative driving time 6-7h. Night in a luxury bivouac in Merzouga. Dinner + breakfast included.",
       "Aït Ben Haddou → Ouarzazate → gargantas del Dadès → gargantas del Todgha → Merzouga. Conducción indicativa 6-7h. Noche en vivac de lujo en Merzouga. Cena + desayuno incluidos.",
       "Aït Ben Haddou → Ouarzazate → gole del Dadès → gole del Todgha → Merzouga. Guida indicativa 6-7h. Notte in bivacco di lusso a Merzouga. Cena + colazione incluse.",
       "Aït Ben Haddou → Ouarzazate → Dadès-Schlucht → Todgha-Schlucht → Merzouga. Richtwert Fahrzeit 6-7 Std. Nacht im Luxus-Biwak in Merzouga. Abendessen + Frühstück inbegriffen.",
       "آيت بن حدو ← ورزازات ← مضايق دادس ← مضايق تودغى ← مرزوكة. مدة القيادة التقريبية 6-7 ساعات. ليلة في مخيم فاخر بمرزوكة. العشاء والفطور مشمولان.",
       "艾本哈杜 → 瓦尔扎扎特 → 达德斯峡谷 → 托德拉峡谷 → 梅尔祖卡。预计行车时间6-7小时。夜宿梅尔祖卡豪华宿营地，含晚餐和早餐。",
       "아이트 벤 하두 → 와르자자트 → 다데스 협곡 → 토드라 협곡 → 메르주가. 예상 주행 시간 6~7시간. 메르주가 럭셔리 비부악에서 숙박, 석식 및 조식 포함.",
       "Аит-Бен-Хадду → Уарзазат → ущелье Дадес → ущелье Тодра → Мерзуга. Ориентировочное время в пути 6-7 ч. Ночь в роскошном бивуаке в Мерзуге. Ужин и завтрак включены."),
    _t("Du Sahara à la cité impériale de Fès",
       "From the Sahara to the imperial city of Fès", "Del Sáhara a la ciudad imperial de Fez",
       "Dal Sahara alla città imperiale di Fès", "Von der Sahara zur Kaiserstadt Fès",
       "من الصحراء إلى مدينة فاس الإمبراطورية", "从撒哈拉到帝王之城非斯", "사하라에서 제국 도시 페스까지",
       "От Сахары до имперского города Фес"),
    _t("Merzouga → Erfoud → Errachidia → vallée du Ziz → Midelt → Azrou → Ifrane → Fès. Conduite indicative 7-8h. Arrivée à Fès.",
       "Merzouga → Erfoud → Errachidia → Ziz valley → Midelt → Azrou → Ifrane → Fès. Indicative driving time 7-8h. Arrival in Fès.",
       "Merzouga → Erfoud → Errachidia → valle del Ziz → Midelt → Azrou → Ifrane → Fez. Conducción indicativa 7-8h. Llegada a Fez.",
       "Merzouga → Erfoud → Errachidia → valle dello Ziz → Midelt → Azrou → Ifrane → Fès. Guida indicativa 7-8h. Arrivo a Fès.",
       "Merzouga → Erfoud → Errachidia → Ziz-Tal → Midelt → Azrou → Ifrane → Fès. Richtwert Fahrzeit 7-8 Std. Ankunft in Fès.",
       "مرزوكة ← أرفود ← الراشيدية ← وادي زيز ← ميدلت ← أزرو ← إفران ← فاس. مدة القيادة التقريبية 7-8 ساعات. الوصول إلى فاس.",
       "梅尔祖卡 → 埃尔福德 → 埃拉奇迪亚 → 齐兹河谷 → 米德勒特 → 阿兹鲁 → 伊夫兰 → 非斯。预计行车时间7-8小时。抵达非斯。",
       "메르주가 → 에르푸드 → 에라시디아 → 지즈 계곡 → 미델트 → 아즈루 → 이프란 → 페스. 예상 주행 시간 7~8시간. 페스 도착.",
       "Мерзуга → Эрфуд → Эррашидия → долина Зиз → Мидельт → Азру → Ифран → Фес. Ориентировочное время в пути 7-8 ч. Прибытие в Фес."),
]

MANDATORY_NOTE_TITLE = _t('Votre voyage, à votre rythme', 'Your journey, at your own pace',
                           'Su viaje, a su ritmo', 'Il vostro viaggio, al vostro ritmo',
                           'Ihre Reise, in Ihrem Tempo', 'رحلتكم، على إيقاعكم',
                           '您的旅程，由您掌控节奏', '당신만의 속도로 떠나는 여행',
                           'Ваше путешествие в вашем темпе')
MANDATORY_NOTE = _t(
 "Les temps de conduite sont donnés à titre indicatif, hors pauses, visites et arrêts touristiques. Notre circuit étant entièrement privé, chaque journée s'adapte à votre rythme et à vos envies, dans le respect de l'itinéraire prévu.",
 "Driving times are given as an indication only, excluding breaks, visits and sightseeing stops. As our circuit is entirely private, each day adapts to your pace and your wishes, within the planned itinerary.",
 "Los tiempos de conducción se indican a título orientativo, sin incluir pausas, visitas ni paradas turísticas. Al ser nuestro circuito totalmente privado, cada jornada se adapta a su ritmo y a sus deseos, respetando el itinerario previsto.",
 "I tempi di guida sono indicati a titolo puramente indicativo, escluse pause, visite e soste turistiche. Essendo il nostro tour interamente privato, ogni giornata si adatta al vostro ritmo e ai vostri desideri, nel rispetto dell'itinerario previsto.",
 "Die Fahrzeiten sind reine Richtwerte, ohne Pausen, Besichtigungen und touristische Zwischenstopps. Da unsere Rundreise vollständig privat ist, passt sich jeder Tag Ihrem Tempo und Ihren Wünschen an, unter Einhaltung der geplanten Route.",
 "مدد القيادة تقريبية فقط، ولا تشمل فترات التوقف والزيارات والمحطات السياحية. وبما أن جولتنا خاصة بالكامل، فإن كل يوم يتكيف مع إيقاعكم ورغباتكم، مع احترام المسار المحدد.",
 "行车时间仅供参考，不包括休息、游览及观光停留。由于我们的行程完全为私人定制，每一天都将根据您的节奏与喜好灵活调整，同时遵循既定路线。",
 "주행 시간은 휴식, 관광, 방문 시간을 제외한 참고용 수치입니다. 본 투어는 완전한 프라이빗 투어이므로, 예정된 일정을 따르는 범위 내에서 각 하루는 고객의 속도와 취향에 맞춰 조정됩니다.",
 "Время в пути указано ориентировочно, без учёта остановок, посещений и туристических пауз. Поскольку наш маршрут полностью частный, каждый день подстраивается под ваш темп и пожелания, в рамках запланированного маршрута.")

HEBERGEMENTS_TITLE = _t('Hébergements', 'Accommodation', 'Alojamientos', 'Alloggi', 'Unterkünfte',
                         'أماكن الإقامة', '住宿安排', '숙박 시설', 'Размещение')
HEBERGEMENT_MERZOUGA = _t('Merzouga : DWO Golden Camp Merzouga ou bivouac de luxe équivalent.',
                           'Merzouga: DWO Golden Camp Merzouga or an equivalent luxury bivouac.',
                           'Merzouga: DWO Golden Camp Merzouga o vivac de lujo equivalente.',
                           'Merzouga: DWO Golden Camp Merzouga o bivacco di lusso equivalente.',
                           'Merzouga: DWO Golden Camp Merzouga oder gleichwertiges Luxus-Biwak.',
                           'مرزوكة: DWO Golden Camp Merzouga أو مخيم فاخر مماثل.',
                           '梅尔祖卡：DWO Golden Camp Merzouga 或同等豪华宿营地。',
                           '메르주가: DWO Golden Camp Merzouga 또는 동급의 럭셔리 비부악.',
                           'Мерзуга: DWO Golden Camp Merzouga или аналогичный роскошный бивуак.')
HEBERGEMENT_AIT = _t("Aït Ben Haddou : Auberge Ayouze ou établissement équivalent.",
                      "Aït Ben Haddou: Auberge Ayouze or an equivalent establishment.",
                      "Aït Ben Haddou: Auberge Ayouze o establecimiento equivalente.",
                      "Aït Ben Haddou: Auberge Ayouze o struttura equivalente.",
                      "Aït Ben Haddou: Auberge Ayouze oder gleichwertige Unterkunft.",
                      "آيت بن حدو: Auberge Ayouze أو منشأة مماثلة.",
                      "艾本哈杜：Auberge Ayouze 或同等级别的住宿。",
                      "아이트 벤 하두: Auberge Ayouze 또는 동급 숙박 시설.",
                      "Аит-Бен-Хадду: Auberge Ayouze или аналогичное заведение.")
HEBERGEMENT_NOTE = _t(
 "Les deux nuits comprennent dîner et petit-déjeuner. Hébergements définitifs confirmés au moment de la réservation.",
 "Both nights include dinner and breakfast. Final accommodation is confirmed at the time of booking.",
 "Ambas noches incluyen cena y desayuno. Los alojamientos definitivos se confirman en el momento de la reserva.",
 "Entrambe le notti includono cena e colazione. Gli alloggi definitivi vengono confermati al momento della prenotazione.",
 "Beide Nächte beinhalten Abendessen und Frühstück. Die endgültigen Unterkünfte werden zum Zeitpunkt der Buchung bestätigt.",
 "تشمل الليلتان العشاء والفطور. يتم تأكيد أماكن الإقامة النهائية عند الحجز.",
 "两晚均含晚餐和早餐。最终住宿安排将在预订时确认。",
 "두 숙박 모두 석식과 조식이 포함됩니다. 최종 숙소는 예약 시 확정됩니다.",
 "Обе ночи включают ужин и завтрак. Окончательное размещение подтверждается в момент бронирования.")

TARIFS_TITLE = _t('Tarifs', 'Rates', 'Tarifas', 'Tariffe', 'Preise', 'الأسعار', '价格', '요금', 'Тарифы')
TARIFS_NOTE = _t('Identiques dans les deux sens.', 'Identical in both directions.',
                  'Idénticas en ambos sentidos.', 'Identiche nei due sensi.',
                  'In beide Richtungen identisch.', 'متماثلة في كلا الاتجاهين.',
                  '双向价格一致。', '양방향 동일 요금.', 'Одинаковы в обоих направлениях.')
TARIFS_ROWS = [  # (nb voyageurs, clé du tarif par personne dans commercial.VALUES)
    (_t('2 voyageurs', '2 travellers', '2 viajeros', '2 viaggiatori', '2 Reisende', 'مسافران',
        '2名旅客', '2인', '2 путешественника'), 'desert.pax2'),
    (_t('3 voyageurs', '3 travellers', '3 viajeros', '3 viaggiatori', '3 Reisende', '3 مسافرين',
        '3名旅客', '3인', '3 путешественника'), 'desert.pax3'),
    (_t('4 à 6 voyageurs', '4 to 6 travellers', '4 a 6 viajeros', 'da 4 a 6 viaggiatori',
        '4 bis 6 Reisende', 'من 4 إلى 6 مسافرين', '4至6名旅客', '4~6인', 'от 4 до 6 путешественников'), 'desert.pax4'),
]
TARIFS_UNIT = _t('MAD/personne', 'MAD/person', 'MAD/persona', 'MAD/persona', 'MAD/Person',
                  'درهم/شخص', '迪拉姆/人', 'MAD/1인', 'MAD/человек')
DISPLAY_FROM_PRICE = _t('À partir de ⟦desert.pax4⟧ MAD par personne, pour 4 à 6 voyageurs',
                         'From ⟦desert.pax4⟧ MAD per person, for 4 to 6 travellers',
                         'Desde ⟦desert.pax4⟧ MAD por persona, para 4 a 6 viajeros',
                         'A partire da ⟦desert.pax4⟧ MAD a persona, per 4-6 viaggiatori',
                         'Ab ⟦desert.pax4⟧ MAD pro Person, für 4 bis 6 Reisende',
                         'ابتداءً من ⟦desert.pax4⟧ درهم للشخص الواحد، لمجموعة من 4 إلى 6 مسافرين',
                         '每人起价⟦desert.pax4⟧迪拉姆，适用于4至6人出行',
                         '1인 ⟦desert.pax4⟧ MAD부터 (4~6인 기준)',
                         'От ⟦desert.pax4⟧ MAD на человека, для группы от 4 до 6 путешественников')

INCLUS_TITLE = _t('Inclus', 'Included', 'Incluido', 'Incluso', 'Inbegriffen', 'يشمل', '包含项目', '포함 사항', 'Включено')
INCLUS_ITEMS = _t(
 ['Minivan privé et chauffeur pendant 3 jours', 'Carburant et frais de transport',
  'Une nuit en bivouac de luxe à Merzouga', 'Une nuit à Aït Ben Haddou / région de Ouarzazate',
  '2 petits-déjeuners', '2 dîners', 'Accès au bivouac et expérience dans les dunes (dromadaire ou 4×4, selon modalités de l’hébergement)'],
 ['Private minivan and driver for 3 days', 'Fuel and transport costs',
  'One night in a luxury bivouac in Merzouga', 'One night in Aït Ben Haddou / Ouarzazate region',
  '2 breakfasts', '2 dinners', 'Access to the bivouac and a desert dune experience (camel or 4x4, depending on the accommodation)'],
 ['Minivan privado y chófer durante 3 días', 'Combustible y gastos de transporte',
  'Una noche en vivac de lujo en Merzouga', 'Una noche en Aït Ben Haddou / región de Ouarzazate',
  '2 desayunos', '2 cenas', 'Acceso al vivac y experiencia en las dunas (dromedario o 4x4, según las modalidades del alojamiento)'],
 ['Minivan privato e autista per 3 giorni', 'Carburante e spese di trasporto',
  'Una notte in bivacco di lusso a Merzouga', 'Una notte ad Aït Ben Haddou / regione di Ouarzazate',
  '2 colazioni', '2 cene', "Accesso al bivacco ed esperienza tra le dune (dromedario o 4x4, secondo le modalità dell'alloggio)"],
 ['Privater Minivan und Fahrer für 3 Tage', 'Kraftstoff- und Transportkosten',
  'Eine Nacht im Luxus-Biwak in Merzouga', 'Eine Nacht in Aït Ben Haddou / Region Ouarzazate',
  '2 Frühstücke', '2 Abendessen', 'Zugang zum Biwak und Dünenerlebnis (Dromedar oder 4x4, je nach Unterkunft)'],
 ['حافلة صغيرة خاصة وسائق لمدة 3 أيام', 'الوقود ومصاريف النقل',
  'ليلة في مخيم فاخر بمرزوكة', 'ليلة في آيت بن حدو / منطقة ورزازات',
  'وجبتا فطور', 'وجبتا عشاء', 'الدخول إلى المخيم وتجربة الكثبان الرملية (الهجين أو السيارة الرباعية الدفع، حسب طريقة الإقامة)'],
 ['3天私人小型面包车及司机服务', '燃油及交通费用',
  '梅尔祖卡豪华宿营地住宿一晚', '艾本哈杜/瓦尔扎扎特地区住宿一晚',
  '2份早餐', '2份晚餐', '宿营地入住及沙丘体验（骆驼或四驱车，视住宿安排而定）'],
 ['3일간 전용 미니밴 및 기사 서비스', '유류비 및 교통비',
  '메르주가 럭셔리 비부악 1박', '아이트 벤 하두/와르자자트 지역 1박',
  '조식 2회', '석식 2회', '비부악 입장 및 사막 모래언덕 체험 (낙타 또는 4x4, 숙소 조건에 따름)'],
 ['Частный минивэн и водитель на 3 дня', 'Топливо и транспортные расходы',
  'Одна ночь в роскошном бивуаке в Мерзуге', 'Одна ночь в Аит-Бен-Хадду / регионе Уарзазат',
  '2 завтрака', '2 ужина', 'Доступ к бивуаку и впечатление от дюн (верблюд или джип, в зависимости от условий проживания)'])

NON_INCLUS_TITLE = _t('Non inclus', 'Not included', 'No incluido', 'Non incluso', 'Nicht inbegriffen',
                       'لا يشمل', '不含项目', '불포함 사항', 'Не включено')
NON_INCLUS_ITEMS = _t(
 ['Déjeuners', "Billets d'entrée aux monuments", 'Guides locaux'],
 ['Lunches', 'Entrance tickets to monuments', 'Local guides'],
 ['Almuerzos', 'Entradas a los monumentos', 'Guías locales'],
 ['Pranzi', "Biglietti d'ingresso ai monumenti", 'Guide locali'],
 ['Mittagessen', 'Eintrittskarten für Sehenswürdigkeiten', 'Örtliche Reiseführer'],
 ['الغداء', 'تذاكر دخول المعالم', 'المرشدون المحليون'],
 ['午餐', '景点门票', '当地导游'],
 ['점심 식사', '유적지 입장권', '현지 가이드'],
 ['Обеды', 'Входные билеты в памятники', 'Местные гиды'])

CALC_TITLE = _t('Calculez votre voyage', 'Calculate your trip', 'Calcule su viaje',
                 'Calcolate il vostro viaggio', 'Berechnen Sie Ihre Reise', 'احسبوا رحلتكم',
                 '计算您的行程费用', '여행 비용 계산하기', 'Рассчитайте свою поездку')
CALC_TRAVELERS_LABEL = _t('Nombre de voyageurs', 'Number of travellers', 'Número de viajeros',
                           'Numero di viaggiatori', 'Anzahl der Reisenden', 'عدد المسافرين',
                           '旅客人数', '여행 인원', 'Количество путешественников')
CALC_PER_PERSON_LABEL = _t('Tarif par personne', 'Rate per person', 'Tarifa por persona',
                            'Tariffa a persona', 'Preis pro Person', 'السعر للشخص الواحد',
                            '每人价格', '1인 요금', 'Цена на человека')
CALC_TOTAL_LABEL = _t('Total', 'Total', 'Total', 'Totale', 'Gesamt', 'الإجمالي', '总计', '합계', 'Итого')
CALC_NO_RATE = _t('Aucun tarif pour ce nombre de voyageurs.', 'No rate available for this number of travellers.',
                   'No hay tarifa disponible para este número de viajeros.', 'Nessuna tariffa disponibile per questo numero di viaggiatori.',
                   'Für diese Anzahl an Reisenden ist kein Preis verfügbar.', 'لا يتوفر سعر لهذا العدد من المسافرين.',
                   '此旅客人数暂无相应价格。', '해당 인원 수에 대한 요금이 없습니다.', 'Для такого числа путешественников тариф отсутствует.')

LEGAL_MENTION = _t(
 "Les aspects juridiques liés à la commercialisation de ce circuit et à l'identité du prestataire contractuel seront précisés dans un prochain lot. Cette page reste en prévisualisation, sans mise en vente publique.",
 "The legal aspects relating to the commercialisation of this circuit and the identity of the contracting service provider will be specified in a future update. This page remains in preview, with no public sale.",
 "Los aspectos jurídicos relacionados con la comercialización de este circuito y la identidad del prestador contractual se precisarán en un próximo lote. Esta página permanece en previsualización, sin puesta a la venta pública.",
 "Gli aspetti giuridici legati alla commercializzazione di questo tour e all'identità del fornitore contrattuale saranno precisati in un prossimo lotto. Questa pagina resta in anteprima, senza messa in vendita pubblica.",
 "Die rechtlichen Aspekte im Zusammenhang mit der Vermarktung dieser Rundreise und der Identität des Vertragspartners werden in einem zukünftigen Update präzisiert. Diese Seite bleibt eine Vorschau, ohne öffentlichen Verkauf.",
 "سيتم توضيح الجوانب القانونية المتعلقة بتسويق هذه الجولة وهوية الجهة المتعاقدة في دفعة لاحقة. تبقى هذه الصفحة في طور المعاينة، دون طرحها للبيع للعموم.",
 "与本行程商业化及合同服务提供方身份相关的法律事项，将在后续版本中明确。本页面目前仅为预览版本，尚未公开发售。",
 "본 투어의 상업화 및 계약 서비스 제공자의 신원과 관련된 법적 사항은 추후 업데이트에서 명시될 예정입니다. 본 페이지는 현재 미리보기 상태이며, 일반 판매는 진행되지 않습니다.",
 "Юридические аспекты, связанные с коммерциализацией этого маршрута и личностью договорного поставщика услуг, будут уточнены в следующем пакете обновлений. Эта страница остаётся в режиме предпросмотра, без публичной продажи.")

CTA = _t('Organiser mon voyage', 'Arrange my trip', 'Organizar mi viaje', 'Organizzare il mio viaggio',
          'Meine Reise organisieren', 'تنظيم رحلتي', '安排我的行程', '여행 예약 문의하기', 'Организовать мою поездку')

WA_MESSAGE = _t(
 "Bonjour, je souhaite organiser le circuit privé Fès-Marrakech via le désert avec le Grand Alcazar. Pourriez-vous me confirmer la disponibilité ? Sens souhaité, date de départ, nombre de voyageurs et montant estimé : ",
 "Hello, I would like to arrange the private Fès-Marrakech desert circuit with Le Grand Alcazar. Could you confirm availability? Direction of choice, departure date, number of travellers and estimated amount: ",
 "Hola, deseo organizar el circuito privado Fez-Marrakech vía el desierto con Le Grand Alcazar. ¿Podrían confirmarme la disponibilidad? Sentido deseado, fecha de salida, número de viajeros e importe estimado: ",
 "Buongiorno, desidero organizzare il tour privato Fès-Marrakech via il deserto con il Grand Alcazar. Potreste confermarmi la disponibilità? Senso desiderato, data di partenza, numero di viaggiatori e importo stimato: ",
 "Guten Tag, ich möchte gerne die private Wüstentour Fès-Marrakesch mit dem Le Grand Alcazar organisieren. Könnten Sie mir die Verfügbarkeit bestätigen? Gewünschte Richtung, Abreisedatum, Anzahl der Reisenden und geschätzter Betrag: ",
 "مرحبًا، أرغب في تنظيم الجولة الخاصة فاس-مراكش عبر الصحراء مع Le Grand Alcazar. هل يمكنكم تأكيد التوفر؟ الاتجاه المرغوب، تاريخ المغادرة، عدد المسافرين والمبلغ التقديري: ",
 "您好，我想与Le Grand Alcazar安排非斯—马拉喀什沙漠私人之旅，请问能否确认是否有空位？请提供所需方向、出发日期、旅客人数及预估金额：",
 "안녕하세요, Le Grand Alcazar와 함께 페스-마라케시 사막 프라이빗 투어를 예약하고 싶습니다. 예약 가능 여부를 확인해 주시겠어요? 희망 방향, 출발 날짜, 여행 인원 수, 예상 금액: ",
 "Здравствуйте, я хотел(а) бы организовать частный маршрут Фес-Марракеш через пустыню с Le Grand Alcazar. Не могли бы вы подтвердить наличие? Нужное направление, дата отправления, количество путешественников и предполагаемая сумма: ")

CONTACT_CATEGORY_LABEL = {  # "Visite guidée ou excursion" — même option que experiences_data.py
 'fr': 'Visite guidée ou excursion', 'en': 'Guided tour or excursion', 'es': 'Visita guiada o excursión',
 'it': 'Visita guidata o escursione', 'de': 'Geführte Tour oder Ausflug', 'ar': 'جولة مرشدة أو رحلة',
 'zh': '导览游览或短途游', 'ko': '가이드 투어 또는 여행', 'ru': 'Экскурсия с гидом',
}
