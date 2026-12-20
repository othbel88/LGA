# -*- coding: utf-8 -*-
"""Lot consolidé §4 — Expériences & Découvertes (réécriture complète).
Source exclusive : COMMERCIAL_SPECIFICATIONS.md (§4 et §5). Aucun fait, prix, durée ou étape
inventé : tout chiffre/texte vient du cahier transmis par Othmane. Traductions fidèles du
français (langue source autorisée) vers les 8 autres langues du site, même registre que
restaurant_data.py / wellbeing_data.py."""

LANGS = ['fr', 'en', 'es', 'it', 'de', 'ar', 'zh', 'ko', 'ru']
from commercial import t as _t, with_transfer_confirm

# ---------------------------------------------------------------------------
# Identité éditoriale de la page
# ---------------------------------------------------------------------------

PAGE_SURTITLE = _t('Au-delà du séjour', 'Beyond your stay', 'Más allá de la estancia',
                    'Oltre il soggiorno', 'Mehr als nur ein Aufenthalt', 'ما وراء الإقامة',
                    '不止于住宿', '숙박을 넘어서', 'Больше, чем просто проживание')

PAGE_TITLE = _t('Fès et ses horizons', 'Fès and beyond', 'Fez y sus horizontes',
                 'Fès e i suoi orizzonti', 'Fès und seine Horizonte', 'فاس وآفاقها',
                 '非斯及其远方', '페스와 그 너머', 'Фес и его горизонты')

PAGE_SIGNATURE = _t('Des découvertes qui deviennent des souvenirs',
                     'Discoveries that become memories',
                     'Descubrimientos que se convierten en recuerdos',
                     'Scoperte che diventano ricordi',
                     'Entdeckungen, die zu Erinnerungen werden',
                     'اكتشافات تتحول إلى ذكريات',
                     '成为回忆的发现之旅',
                     '추억이 되는 발견',
                     'Открытия, которые становятся воспоминаниями')

PAGE_INTRO = _t(
"""Séjourner au Grand Alcazar, c'est aussi s'ouvrir à un territoire d'une richesse exceptionnelle.

Des ruelles millénaires de la médina aux ateliers de ses artisans, des traditions culinaires fassies aux paysages du Moyen Atlas, chaque découverte offre une nouvelle manière de vivre le Maroc.

Notre équipe vous accompagne dans le choix et l'organisation de vos expériences, au gré de vos envies, de votre rythme et de votre curiosité.""",
"""Staying at Le Grand Alcazar also means opening the door to a territory of exceptional richness.

From the centuries-old lanes of the medina to its artisans' workshops, from Fassi culinary traditions to the landscapes of the Middle Atlas, every discovery offers a new way to experience Morocco.

Our team accompanies you in choosing and organising your experiences, following your wishes, your pace and your curiosity.""",
"""Alojarse en Le Grand Alcazar es también abrirse a un territorio de una riqueza excepcional.

Desde las callejuelas milenarias de la medina hasta los talleres de sus artesanos, desde las tradiciones culinarias fasíes hasta los paisajes del Atlas Medio, cada descubrimiento ofrece una nueva manera de vivir Marruecos.

Nuestro equipo le acompaña en la elección y organización de sus experiencias, según sus deseos, su ritmo y su curiosidad.""",
"""Soggiornare al Grand Alcazar significa anche aprirsi a un territorio di eccezionale ricchezza.

Dai vicoli millenari della medina alle botteghe dei suoi artigiani, dalle tradizioni culinarie fassi ai paesaggi del Medio Atlante, ogni scoperta offre un nuovo modo di vivere il Marocco.

Il nostro team vi accompagna nella scelta e nell'organizzazione delle vostre esperienze, secondo i vostri desideri, il vostro ritmo e la vostra curiosità.""",
"""Ein Aufenthalt im Le Grand Alcazar bedeutet auch, sich einer außergewöhnlich reichen Gegend zu öffnen.

Von den jahrhundertealten Gassen der Medina bis zu den Werkstätten ihrer Handwerker, von den kulinarischen Traditionen von Fès bis zu den Landschaften des Mittleren Atlas – jede Entdeckung ist eine neue Art, Marokko zu erleben.

Unser Team begleitet Sie bei der Auswahl und Organisation Ihrer Erlebnisse, ganz nach Ihren Wünschen, Ihrem Rhythmus und Ihrer Neugier.""",
"""الإقامة في Le Grand Alcazar هي أيضًا فرصة للانفتاح على منطقة ذات ثراء استثنائي.

من أزقة المدينة العتيقة التي يعود تاريخها إلى آلاف السنين إلى ورشات حرفييها، ومن التقاليد الطهوية الفاسية إلى مناظر الأطلس المتوسط، يقدم كل اكتشاف طريقة جديدة لعيش المغرب.

يرافقكم فريقنا في اختيار وتنظيم تجاربكم، وفق رغباتكم وإيقاعكم وفضولكم.""",
"""入住Le Grand Alcazar，也意味着向一片极为丰富多彩的土地敞开大门。

从古城麦地那千年的小巷到工匠们的作坊，从非斯的烹饪传统到中阿特拉斯山脉的风光，每一次探索都带来体验摩洛哥的新方式。

我们的团队将根据您的喜好、节奏和好奇心，陪伴您选择并安排各类体验活动。""",
"""Le Grand Alcazar에 머문다는 것은 특별히 풍요로운 지역을 향해 마음을 여는 일이기도 합니다.

수천 년 역사를 간직한 메디나의 골목길에서 장인들의 작업장에 이르기까지, 페스의 요리 전통에서 미들 아틀라스의 풍경에 이르기까지, 모든 발견은 모로코를 경험하는 새로운 방식을 선사합니다.

저희 팀은 고객의 취향과 속도, 호기심에 따라 체험 선택과 준비를 함께해 드립니다.""",
"""Проживание в Le Grand Alcazar — это ещё и возможность открыть для себя исключительно богатый край.

От многовековых улочек медины до мастерских ремесленников, от кулинарных традиций Феса до пейзажей Среднего Атласа — каждое открытие дарит новый способ познать Марокко.

Наша команда поможет вам выбрать и организовать впечатления в соответствии с вашими пожеланиями, темпом и любопытством.""")

ACCESS_NOTE = _t(
 "Accessibles aux résidents et aux visiteurs extérieurs, sur réservation (à l'exception du bien-être, réservé aux résidents).",
 "Open to residents and outside visitors, by reservation (except wellness, reserved for residents).",
 "Accesibles a los residentes y a visitantes externos, con reserva (excepto el bienestar, reservado a los residentes).",
 "Accessibili sia agli ospiti residenti sia ai visitatori esterni, su prenotazione (esclusi i servizi benessere, riservati ai residenti).",
 "Zugänglich für Hausgäste und externe Besucher, auf Reservierung (ausgenommen Wellness, nur für Hausgäste).",
 "متاحة للنزلاء المقيمين والزوار الخارجيين، بالحجز المسبق (باستثناء خدمات الاسترخاء المخصصة للنزلاء المقيمين فقط).",
 "面向住客及外部访客开放，需提前预约（养生项目除外，仅限住客享用）。",
 "투숙객과 외부 방문객 모두 예약을 통해 이용 가능합니다 (웰니스 서비스는 투숙객 전용).",
 "Доступно как для проживающих гостей, так и для внешних посетителей, по предварительному бронированию (кроме спа-услуг — только для проживающих гостей).")

# ---------------------------------------------------------------------------
# Les cinq univers (ordre impératif)
# ---------------------------------------------------------------------------

U1_TITLE = _t('Découvrir Fès', 'Discovering Fès', 'Descubrir Fez', 'Scoprire Fès', 'Fès entdecken',
              'اكتشاف فاس', '探索非斯', '페스 탐방', 'Знакомство с Фесом')
U2_TITLE = _t('Vivre les traditions', 'Living the traditions', 'Vivir las tradiciones',
              'Vivere le tradizioni', 'Traditionen erleben', 'عيش التقاليد', '体验传统文化',
              '전통 체험', 'Жить традициями')
U3_TITLE = _t('Explorer les horizons', 'Exploring further horizons', 'Explorar los horizontes',
              'Esplorare gli orizzonti', 'Horizonte erkunden', 'استكشاف الآفاق', '探索远方',
              '더 넓은 지평선 탐험', 'Исследование новых горизонтов')
U4_TITLE = _t('Des dunes aux cités impériales', 'From the dunes to the imperial cities',
              'De las dunas a las ciudades imperiales', 'Dalle dune alle città imperiali',
              'Von den Dünen zu den Kaiserstädten', 'من الكثبان الرملية إلى المدن الإمبراطورية',
              '从沙丘到帝王之城', '사막 모래언덕에서 제국 도시까지', 'От дюн до имперских городов')
U5_TITLE = _t('Voyager en toute sérénité', 'Travelling with complete peace of mind',
              'Viajar con total tranquilidad', 'Viaggiare in piena serenità',
              'Entspannt unterwegs', 'السفر براحة بال تامة', '安心出行',
              '마음 편한 이동', 'Путешествие без забот')

# --- Univers 1 — Découvrir Fès -------------------------------------------------

U1_MEDINA_HALF_TITLE = _t("Les secrets de la médina — Demi-journée",
                           "The secrets of the medina — Half day",
                           "Los secretos de la medina — Media jornada",
                           "I segreti della medina — Mezza giornata",
                           "Die Geheimnisse der Medina — Halbtagestour",
                           "أسرار المدينة العتيقة — نصف يوم",
                           "麦地那的秘密——半日游",
                           "메디나의 비밀 — 반나절 투어",
                           "Секреты медины — полдня")
U1_MEDINA_HALF_SIG = _t("Une rencontre avec l'âme de Fès", "An encounter with the soul of Fès",
                         "Un encuentro con el alma de Fez", "Un incontro con l'anima di Fès",
                         "Eine Begegnung mit der Seele von Fès", "لقاء مع روح فاس",
                         "与非斯灵魂的邂逅", "페스의 영혼과의 만남", "Встреча с душой Феса")
U1_MEDINA_HALF_DESC = _t(
 "Visite guidée piétonne d'une partie de l'ancienne médina.",
 "Guided walking tour of part of the old medina.",
 "Visita guiada a pie por una parte de la antigua medina.",
 "Visita guidata a piedi di una parte dell'antica medina.",
 "Geführter Spaziergang durch einen Teil der alten Medina.",
 "جولة مشي مرشدة في جزء من المدينة العتيقة.",
 "步行向导带您游览古城麦地那的一部分。",
 "가이드와 함께 메디나 구시가지 일부를 도보로 둘러보는 투어입니다.",
 "Пешеходная экскурсия с гидом по части старой медины.")

U1_MEDINA_FULL_TITLE = _t("Les secrets de la médina — Journée complète",
                           "The secrets of the medina — Full day",
                           "Los secretos de la medina — Jornada completa",
                           "I segreti della medina — Giornata intera",
                           "Die Geheimnisse der Medina — Ganztagestour",
                           "أسرار المدينة العتيقة — يوم كامل",
                           "麦地那的秘密——全日游",
                           "메디나의 비밀 — 하루 종일 투어",
                           "Секреты медины — целый день")
U1_MEDINA_FULL_DESC = _t(
 "Visite guidée piétonne plus approfondie. Pause déjeuner prévue, déjeuner non inclus.",
 "A more in-depth guided walking tour. A lunch break is planned; lunch is not included.",
 "Visita guiada a pie más profunda. Se prevé una pausa para el almuerzo, almuerzo no incluido.",
 "Visita guidata a piedi più approfondita. È prevista una pausa pranzo, pranzo non incluso.",
 "Ausführlicherer geführter Spaziergang. Eine Mittagspause ist vorgesehen, Mittagessen nicht inbegriffen.",
 "جولة مشي مرشدة أكثر تعمقًا. يُخصص وقت لاستراحة الغداء، والغداء غير مشمول.",
 "更深入的步行向导游览。行程中安排午餐休息时间，午餐费用不含在内。",
 "보다 심도 있는 도보 가이드 투어입니다. 점심 휴식 시간이 있으며, 점심 식사비는 포함되지 않습니다.",
 "Более углублённая пешеходная экскурсия с гидом. Предусмотрен перерыв на обед, обед не включён.")

U1_RAMPARTS_TITLE = _t("Au-delà des remparts", "Beyond the ramparts", "Más allá de las murallas",
                        "Oltre le mura", "Jenseits der Stadtmauern", "ما وراء الأسوار",
                        "城墙之外", "성벽 너머로", "За пределами крепостных стен")
U1_RAMPARTS_SIG = _t("La cité impériale dans toute sa splendeur",
                      "The imperial city in all its splendour",
                      "La ciudad imperial en todo su esplendor",
                      "La città imperiale in tutto il suo splendore",
                      "Die Kaiserstadt in ihrer ganzen Pracht",
                      "المدينة الإمبراطورية في كامل روعتها",
                      "尽览帝王之城的辉煌",
                      "제국 도시의 모든 화려함",
                      "Императорский город во всём своём великолепии")
U1_RAMPARTS_DESC = _t("Circuit privé en minivan autour des remparts.",
                       "Private minivan tour around the ramparts.",
                       "Circuito privado en minivan alrededor de las murallas.",
                       "Tour privato in minivan intorno alle mura.",
                       "Private Minivan-Tour entlang der Stadtmauern.",
                       "جولة خاصة بحافلة صغيرة حول الأسوار.",
                       "乘坐私人小型面包车游览城墙周边。",
                       "전용 미니밴으로 성벽 주변을 둘러보는 투어입니다.",
                       "Частная экскурсия на минивэне вокруг крепостных стен.")
U1_RAMPARTS_STOPS = _t(
 ['Palais Royal', 'Bab Boujloud (Porte Bleue)', 'Jnan Sbil', 'Borj Nord', 'Tombeaux des Mérinides',
  'Borj Sud', 'Quartier des potiers'],
 ['Royal Palace', 'Bab Boujloud (the Blue Gate)', 'Jnan Sbil', 'Borj Nord', 'Merinid Tombs',
  'Borj Sud', "Potters' quarter"],
 ['Palacio Real', 'Bab Bujlud (Puerta Azul)', 'Jnan Sbil', 'Borj Nord', 'Tumbas Merínidas',
  'Borj Sud', 'Barrio de los alfareros'],
 ['Palazzo Reale', 'Bab Boujloud (Porta Blu)', 'Jnan Sbil', 'Borj Nord', 'Tombe dei Merinidi',
  'Borj Sud', 'Quartiere dei vasai'],
 ['Königspalast', 'Bab Boujloud (das Blaue Tor)', 'Jnan Sbil', 'Borj Nord', 'Merinidengräber',
  'Borj Sud', 'Töpferviertel'],
 ['القصر الملكي', 'باب بوجلود (الباب الأزرق)', 'جنان السبيل', 'برج الشمال', 'قبور المرينيين',
  'برج الجنوب', 'حي الفخارين'],
 ['皇家宫殿', '布日卢门（蓝色之门）', '塞比勒花园', '北堡', '马林王朝陵墓', '南堡', '陶艺匠人区'],
 ['왕궁', '바브 부즐루드(블루 게이트)', '즈난 스빌 정원', '북쪽 보르즈 요새', '메리니드 왕조 무덤',
  '남쪽 보르즈 요새', '도공들의 구역'],
 ['Королевский дворец', 'Баб Буджлуд (Голубые ворота)', 'Джнан Сбиль', 'Северный форт Борж',
  'Гробницы Меринидов', 'Южный форт Борж', 'Квартал гончаров'])

U_PRICE_GROUP = _t('{p} MAD/groupe (1-9 pers.)', '{p} MAD/group (1-9 people)',
                    '{p} MAD/grupo (1-9 personas)', '{p} MAD/gruppo (1-9 persone)',
                    '{p} MAD/Gruppe (1-9 Personen)', '{p} درهم/مجموعة (1-9 أشخاص)',
                    '{p} 迪拉姆/团（1-9人）', '{p} MAD/그룹 (1-9인)', '{p} MAD/группа (1-9 чел.)')
U_PRICE_VEHICLE = _t('{p} MAD/véhicule, max. 6 passagers', '{p} MAD/vehicle, max. 6 passengers',
                      '{p} MAD/vehículo, máx. 6 pasajeros', '{p} MAD/veicolo, max. 6 passeggeri',
                      '{p} MAD/Fahrzeug, max. 6 Personen', '{p} درهم/سيارة، بحد أقصى 6 ركاب',
                      '{p} 迪拉姆/车（最多6名乘客）', '{p} MAD/차량 (최대 6인)', '{p} MAD/автомобиль, макс. 6 пассажиров')
U_PRICE_PERSON = _t('{p} MAD/personne', '{p} MAD/person', '{p} MAD/persona', '{p} MAD/persona',
                     '{p} MAD/Person', '{p} درهم/شخص', '{p} 迪拉姆/人', '{p} MAD/1인', '{p} MAD/человек')
U_PRICE_MINIVAN = _t('{p} MAD/minivan', '{p} MAD/minivan', '{p} MAD/minivan', '{p} MAD/minivan',
                      '{p} MAD/Minivan', '{p} درهم/حافلة صغيرة', '{p} 迪拉姆/小型面包车',
                      '{p} MAD/미니밴', '{p} MAD/минивэн')
U_DURATION = _t('{d}', '{d}', '{d}', '{d}', '{d}', '{d}', '{d}', '{d}', '{d}')  # durée déjà localisée ci-dessous

# --- Univers 2 — Vivre les traditions ------------------------------------------

U2_COOKING_SURTITLE = _t('Les secrets de la cuisine fassie', 'The secrets of Fassi cuisine',
                          'Los secretos de la cocina fasí', 'I segreti della cucina fassi',
                          'Die Geheimnisse der fassischen Küche', 'أسرار المطبخ الفاسي',
                          '非斯美食的秘密', '페스 요리의 비밀', 'Секреты фасийской кухни')
U2_COOKING_TITLE = _t('Du souk à l’assiette', 'From the souk to the plate', 'Del zoco al plato',
                       'Dal souk al piatto', 'Vom Souk auf den Teller', 'من السوق إلى المائدة',
                       '从市集到餐桌', '수크에서 식탁까지', 'От рынка до тарелки')
U2_COOKING_SIG = _t('Une expérience à savourer et à partager', 'An experience to savour and share',
                     'Una experiencia para saborear y compartir', 'Un’esperienza da gustare e condividere',
                     'Ein Erlebnis zum Genießen und Teilen', 'تجربة للاستمتاع بها ومشاركتها',
                     '一场值得细细品味与分享的体验', '음미하고 나누는 특별한 경험',
                     'Впечатление, которое хочется смаковать и которым хочется делиться')
U2_COOKING_DESC = _t('Atelier de cuisine marocaine. Ingrédients inclus.',
                      'Moroccan cooking workshop. Ingredients included.',
                      'Taller de cocina marroquí. Ingredientes incluidos.',
                      'Laboratorio di cucina marocchina. Ingredienti inclusi.',
                      'Marokkanischer Kochworkshop. Zutaten inbegriffen.',
                      'ورشة للطبخ المغربي. المكونات مشمولة.',
                      '摩洛哥烹饪工作坊，食材已包含在内。',
                      '모로코 요리 워크숍으로, 재료가 포함되어 있습니다.',
                      'Мастер-класс по марокканской кухне. Ингредиенты включены.')
U2_COOKING_STEPS = _t(
 [('01', 'Choisir', 'le plat'), ('02', 'Explorer', 'souk, achats'), ('03', 'Cuisiner', 'retour au Grand Alcazar'), ('04', 'Déguster', '')],
 [('01', 'Choose', 'the dish'), ('02', 'Explore', 'souk, shopping'), ('03', 'Cook', 'back at Le Grand Alcazar'), ('04', 'Taste', '')],
 [('01', 'Elegir', 'el plato'), ('02', 'Explorar', 'zoco, compras'), ('03', 'Cocinar', 'de vuelta en Le Grand Alcazar'), ('04', 'Degustar', '')],
 [('01', 'Scegliere', 'il piatto'), ('02', 'Esplorare', 'souk, acquisti'), ('03', 'Cucinare', 'di ritorno al Grand Alcazar'), ('04', 'Degustare', '')],
 [('01', 'Auswählen', 'das Gericht'), ('02', 'Erkunden', 'Souk, Einkäufe'), ('03', 'Kochen', 'zurück im Le Grand Alcazar'), ('04', 'Genießen', '')],
 [('01', 'الاختيار', 'الطبق'), ('02', 'الاستكشاف', 'السوق والتسوق'), ('03', 'الطهي', 'العودة إلى Le Grand Alcazar'), ('04', 'التذوق', '')],
 [('01', '选择', '菜品'), ('02', '探索', '市集采购'), ('03', '烹饪', '返回Le Grand Alcazar'), ('04', '品尝', '')],
 [('01', '선택하기', '요리 메뉴'), ('02', '탐방하기', '수크 시장에서 장보기'), ('03', '요리하기', 'Le Grand Alcazar로 돌아와서'), ('04', '시식하기', '')],
 [('01', 'Выбор', 'блюда'), ('02', 'Исследование', 'рынок, покупки'), ('03', 'Приготовление', 'по возвращении в Le Grand Alcazar'), ('04', 'Дегустация', '')])

U2_ZELLIGE_TITLE = _t("L'art du zellige", 'The art of zellige', 'El arte del zellige',
                       "L'arte dello zellige", 'Die Kunst des Zellige', 'فن الزليج',
                       '泽利吉瓷砖艺术', '젤리주 타일 예술', 'Искусство зеллиджа')
U2_ZELLIGE_SIG = _t('Quand la tradition prend forme', 'When tradition takes shape',
                     'Cuando la tradición toma forma', 'Quando la tradizione prende forma',
                     'Wenn Tradition Gestalt annimmt', 'عندما يتجسد التقليد',
                     '当传统成形之时', '전통이 형태를 갖출 때', 'Когда традиция обретает форму')
U2_ZELLIGE_DESC = _t('Initiation à l’art traditionnel du zellige.',
                      'Introduction to the traditional art of zellige.',
                      'Iniciación al arte tradicional del zellige.',
                      'Iniziazione all’arte tradizionale dello zellige.',
                      'Einführung in die traditionelle Kunst des Zellige.',
                      'تدريب تمهيدي على فن الزليج التقليدي.',
                      '泽利吉传统工艺入门体验。',
                      '전통 젤리주 공예 입문 체험입니다.',
                      'Знакомство с традиционным искусством зеллиджа.')
U2_ZELLIGE_NOTE = _t(
 "Se déroule par défaut dans un atelier artisanal extérieur au riad. Pour les groupes de 10 personnes et plus, l'atelier peut aussi être organisé au Grand Alcazar.",
 "Takes place by default in an artisan workshop outside the riad. For groups of 10 or more, the workshop can also be organised at Le Grand Alcazar.",
 "Se desarrolla por defecto en un taller artesanal fuera del riad. Para grupos de 10 personas o más, el taller también puede organizarse en Le Grand Alcazar.",
 "Si svolge di norma in un laboratorio artigianale al di fuori del riad. Per gruppi di 10 persone o più, il laboratorio può essere organizzato anche al Grand Alcazar.",
 "Findet standardmäßig in einer Handwerkswerkstatt außerhalb des Riads statt. Für Gruppen ab 10 Personen kann der Workshop auch im Le Grand Alcazar organisiert werden.",
 "تُقام هذه الورشة افتراضيًا في محترف حرفي خارج الرياض. أما بالنسبة للمجموعات التي تضم 10 أشخاص أو أكثر، فيمكن تنظيمها أيضًا داخل Le Grand Alcazar.",
 "默认在里亚德之外的传统手工艺作坊进行。10人及以上的团体，工作坊也可安排在Le Grand Alcazar内举行。",
 "기본적으로 리아드 외부의 전통 공방에서 진행됩니다. 10인 이상 단체의 경우 Le Grand Alcazar 내에서도 진행할 수 있습니다.",
 "По умолчанию проходит в ремесленной мастерской за пределами риада. Для групп от 10 человек мастер-класс может быть организован и в Le Grand Alcazar.")

# --- Univers 3 — Explorer les horizons -----------------------------------------

U3_VOLUBILIS_TITLE = _t("Sur les traces de l'histoire", "In the footsteps of history",
                         "Tras las huellas de la historia", "Sulle tracce della storia",
                         "Auf den Spuren der Geschichte", "على خطى التاريخ",
                         "追寻历史足迹", "역사의 발자취를 따라서", "По следам истории")
U3_VOLUBILIS_DESC = _t('Volubilis, Meknès, Moulay Idriss Zerhoun.',
                        'Volubilis, Meknès, Moulay Idriss Zerhoun.',
                        'Volubilis, Mequínez, Mulay Idriss Zerhun.',
                        'Volubilis, Meknès, Moulay Idriss Zerhoun.',
                        'Volubilis, Meknès, Moulay Idriss Zerhoun.',
                        'وليلي، مكناس، مولاي إدريس زرهون.',
                        '瓦卢比利斯、梅克内斯、穆莱伊德里斯泽尔宏。',
                        '볼루빌리스, 메크네스, 물레이 이드리스 제르혼.',
                        'Волюбилис, Мекнес, Мулай-Идрис-Зерхун.')

U3_ATLAS_TITLE = _t('Au cœur du Moyen Atlas', 'In the heart of the Middle Atlas',
                     'En el corazón del Atlas Medio', 'Nel cuore del Medio Atlante',
                     'Im Herzen des Mittleren Atlas', 'في قلب الأطلس المتوسط',
                     '深入中阿特拉斯山腹地', '미들 아틀라스의 중심에서', 'В сердце Среднего Атласа')
U3_ATLAS_DESC = _t('Ifrane, Azrou, Cèdre Gouraud, forêt des singes.',
                    'Ifrane, Azrou, the Gouraud Cedar, the monkey forest.',
                    'Ifrane, Azrou, Cedro Gouraud, bosque de los monos.',
                    'Ifrane, Azrou, Cedro Gouraud, foresta delle scimmie.',
                    'Ifrane, Azrou, Gouraud-Zeder, Affenwald.',
                    'إفران، أزرو، أرز "غورو"، غابة القرود.',
                    '伊夫兰、阿兹鲁、古罗雪松、猴子森林。',
                    '이프란, 아즈루, 구로 삼나무, 원숭이 숲.',
                    'Ифран, Азру, кедр Гуро, лес обезьян.')

U3_CHEFCHAOUEN_TITLE = _t('Chefchaouen, la perle du Rif', 'Chefchaouen, the pearl of the Rif',
                           'Chefchaouen, la perla del Rif', 'Chefchaouen, la perla del Rif',
                           'Chefchaouen, die Perle des Rif', 'شفشاون، لؤلؤة الريف',
                           '舍夫沙万，里夫山脉的明珠', '쉐프샤우엔, 리프의 진주', 'Шефшауэн, жемчужина Рифа')
U3_CHEFCHAOUEN_ALT = _t('Escalier bleu et pots colorés dans la médina de Chefchaouen',
                         'Blue steps and colourful pots in the medina of Chefchaouen',
                         'Escalera azul y macetas de colores en la medina de Chefchaouen',
                         'Scalinata blu e vasi colorati nella medina di Chefchaouen',
                         'Blaue Treppe und bunte Blumentöpfe in der Medina von Chefchaouen',
                         'درج أزرق وأصص ملونة في المدينة العتيقة بشفشاون',
                         '舍夫沙万老城的蓝色台阶和彩色花盆',
                         '셰프샤우엔 구시가지의 푸른 계단과 알록달록한 화분',
                         'Синяя лестница и разноцветные горшки в медине Шефшауена')
U3_CHEFCHAOUEN_DESC = _t('Médina bleue, montagnes du Rif.',
                          'The blue medina, the mountains of the Rif.',
                          'Medina azul, montañas del Rif.',
                          'Medina blu, montagne del Rif.',
                          'Die blaue Medina, die Berge des Rif.',
                          'المدينة الزرقاء، جبال الريف.',
                          '蓝色古城，里夫山脉。',
                          '블루 메디나와 리프 산맥.',
                          'Голубая медина, горы Рифа.')

U3_CONDITIONS = _t(
 "Excursion à la journée. Minivan privé, max. 6 passagers. Transport aller-retour et chauffeur inclus. Déjeuner, billets d'entrée et guides locaux non inclus. Tarifs par véhicule, pas par personne.",
 "Day excursion. Private minivan, max. 6 passengers. Return transport and driver included. Lunch, entrance tickets and local guides not included. Rates are per vehicle, not per person.",
 "Excursión de un día. Minivan privado, máx. 6 pasajeros. Transporte de ida y vuelta y chófer incluidos. Almuerzo, entradas y guías locales no incluidos. Tarifas por vehículo, no por persona.",
 "Escursione di un giorno. Minivan privato, max. 6 passeggeri. Trasporto andata e ritorno e autista inclusi. Pranzo, biglietti d'ingresso e guide locali non inclusi. Tariffe per veicolo, non per persona.",
 "Tagesausflug. Privater Minivan, max. 6 Passagiere. Hin- und Rücktransport sowie Fahrer inbegriffen. Mittagessen, Eintrittskarten und örtliche Reiseführer nicht inbegriffen. Preise pro Fahrzeug, nicht pro Person.",
 "رحلة ليوم واحد. حافلة صغيرة خاصة، بحد أقصى 6 ركاب. يشمل النقل ذهابًا وإيابًا والسائق. لا يشمل الغداء وتذاكر الدخول والمرشدين المحليين. الأسعار لكل سيارة وليس للفرد.",
 "一日游。私人小型面包车，最多6名乘客。含往返接送及司机服务。不含午餐、景点门票及当地导游费用。价格按车辆计算，非按人头计算。",
 "당일 투어입니다. 전용 미니밴, 최대 6인 탑승. 왕복 교통편과 기사가 포함됩니다. 점심 식사, 입장권, 현지 가이드 비용은 포함되지 않습니다. 요금은 인당이 아닌 차량당 기준입니다.",
 "Однодневная экскурсия. Частный минивэн, макс. 6 пассажиров. Трансфер туда и обратно и водитель включены. Обед, входные билеты и местные гиды не включены. Тарифы указаны за автомобиль, а не за человека.")

# --- Univers 4 — Des dunes aux cités impériales (teaser → page §5) -------------

U4_TEASER = _t(
 "Un circuit privé de trois jours entre Fès et Marrakech, à travers les paysages du Moyen et du Haut Atlas, les kasbahs et les dunes du désert de Merzouga.",
 "A private three-day circuit between Fès and Marrakech, through the landscapes of the Middle and High Atlas, the kasbahs and the dunes of the Merzouga desert.",
 "Un circuito privado de tres días entre Fez y Marrakech, a través de los paisajes del Atlas Medio y Alto, las kasbahs y las dunas del desierto de Merzouga.",
 "Un tour privato di tre giorni tra Fès e Marrakech, attraverso i paesaggi del Medio e dell'Alto Atlante, le kasbah e le dune del deserto di Merzouga.",
 "Eine private Dreitagestour zwischen Fès und Marrakesch, durch die Landschaften des Mittleren und Hohen Atlas, die Kasbahs und die Dünen der Wüste von Merzouga.",
 "جولة خاصة لمدة ثلاثة أيام بين فاس ومراكش، عبر مناظر الأطلس المتوسط والكبير، والقصبات وكثبان صحراء مرزوكة.",
 "一场往返于非斯与马拉喀什之间的三天私人之旅，穿越中阿特拉斯与高阿特拉斯山脉风光、卡斯巴古堡与梅尔祖卡沙漠的沙丘。",
 "페스와 마라케시를 잇는 3일간의 프라이빗 투어로, 미들 아틀라스와 하이 아틀라스의 풍경, 카스바 요새, 메르주가 사막의 모래언덕을 가로지릅니다.",
 "Частный трёхдневный маршрут между Фесом и Марракешем через пейзажи Среднего и Высокого Атласа, касбы и дюны пустыни Мерзуга.")

U4_FROM_PRICE = _t('À partir de {p} MAD par personne (pour 4 à 6 voyageurs)',
                    'From {p} MAD per person (for 4 to 6 travellers)',
                    'Desde {p} MAD por persona (para 4 a 6 viajeros)',
                    'A partire da {p} MAD a persona (per 4-6 viaggiatori)',
                    'Ab {p} MAD pro Person (für 4 bis 6 Reisende)',
                    'ابتداءً من {p} درهم للشخص الواحد (لمجموعة من 4 إلى 6 مسافرين)',
                    '每人起价{p}迪拉姆（适用于4至6人出行）',
                    '{p} MAD부터 (1인 기준, 4~6인 여행 시)',
                    'От {p} MAD на человека (для группы от 4 до 6 путешественников)')

U4_CTA = _t('Découvrir le circuit désert', 'Discover the desert circuit', 'Descubrir el circuito del desierto',
            'Scoprire il tour nel deserto', 'Die Wüstentour entdecken', 'اكتشفوا جولة الصحراء',
            '探索沙漠之旅', '사막 투어 알아보기', 'Узнать о маршруте через пустыню')

# --- Univers 5 — Voyager en toute sérénité (contenu complet §6) ---------------

U5_TRANSFER_ALT = _t(
    'Minivan noir avec porte latérale ouverte, illustration des transferts privés',
    'Black minivan with its side door open, illustrating private transfers',
    'Miniván negro con la puerta lateral abierta para ilustrar los traslados privados',
    'Minivan nero con porta laterale aperta, immagine illustrativa dei trasferimenti privati',
    'Schwarzer Minivan mit offener Seitentür als Beispiel für private Transfers',
    'صورة توضيحية لخدمة النقل الخاص بحافلة صغيرة سوداء وبابها الجانبي مفتوح',
    '私人接送服务示意图：侧门打开的黑色商务车',
    '전용 픽업 서비스 예시 이미지로, 옆문이 열린 검은색 미니밴',
    'Иллюстрация частного трансфера — чёрный минивэн с открытой боковой дверью')

U5_INTRO = _t(
 "Pour tous vos déplacements à Fès, voyagez l'esprit tranquille grâce à nos transferts privés.",
 "For all your journeys in Fès, travel with peace of mind thanks to our private transfers.",
 "Para todos sus desplazamientos en Fez, viaje tranquilo gracias a nuestros traslados privados.",
 "Per tutti i vostri spostamenti a Fès, viaggiate con la mente serena grazie ai nostri transfer privati.",
 "Reisen Sie bei all Ihren Fahrten in Fès entspannt dank unserer privaten Transfers.",
 "لجميع تنقلاتكم في فاس، سافروا براحة بال بفضل خدمات النقل الخاصة التي نوفرها.",
 "在非斯的每一次出行，都有我们的私人接送服务，让您安心无忧。",
 "페스에서의 모든 이동을 저희의 프라이빗 전용 차량 서비스와 함께 편안하게 즐기세요.",
 "Все ваши поездки по Фесу — со спокойной душой благодаря нашим частным трансферам.")

U5_AIRPORT_LABEL = _t('Aéroport (Fès-Saïss)', 'Airport (Fès-Saïss)', 'Aeropuerto (Fez-Saïss)',
                       'Aeroporto (Fès-Saïss)', 'Flughafen (Fès-Saïss)', 'المطار (فاس-سايس)',
                       '机场（非斯-赛斯机场）', '공항 (페스-사이스)', 'Аэропорт (Фес-Саис)')
U5_AIRPORT_PRICE = _t('⟦transfer.airport⟧ MAD/trajet/véhicule', '⟦transfer.airport⟧ MAD/trip/vehicle', '⟦transfer.airport⟧ MAD/trayecto/vehículo',
                       '⟦transfer.airport⟧ MAD/tragitto/veicolo', '⟦transfer.airport⟧ MAD/Fahrt/Fahrzeug', '⟦transfer.airport⟧ درهم/رحلة/سيارة',
                       '⟦transfer.airport⟧迪拉姆/单程/车', '⟦transfer.airport⟧ MAD/편도/차량', '⟦transfer.airport⟧ MAD/поездка/автомобиль')
U5_TRAIN_LABEL = _t('Gare ferroviaire (Fès)', 'Railway station (Fès)', 'Estación de tren (Fez)',
                     'Stazione ferroviaria (Fès)', 'Bahnhof (Fès)', 'محطة القطار (فاس)',
                     '火车站（非斯）', '기차역 (페스)', 'Железнодорожный вокзал (Фес)')
U5_TRAIN_PRICE = _t('⟦transfer.station⟧ MAD/trajet/véhicule', '⟦transfer.station⟧ MAD/trip/vehicle', '⟦transfer.station⟧ MAD/trayecto/vehículo',
                     '⟦transfer.station⟧ MAD/tragitto/veicolo', '⟦transfer.station⟧ MAD/Fahrt/Fahrzeug', '⟦transfer.station⟧ درهم/رحلة/سيارة',
                     '⟦transfer.station⟧迪拉姆/单程/车', '⟦transfer.station⟧ MAD/편도/차량', '⟦transfer.station⟧ MAD/поездка/автомобиль')

U5_PRIV_SURTITLE = _t('Les Privilèges Alcazar', 'The Alcazar Privileges', 'Los Privilegios Alcazar',
                       'I Privilegi Alcazar', 'Die Alcazar-Privilegien', 'امتيازات Alcazar',
                       'Alcazar尊享礼遇', 'Alcazar 프리미엄 혜택', 'Привилегии Alcazar')
U5_PRIV_TITLE = _t('Votre arrivée, offerte', 'Your arrival, on us', 'Su llegada, de regalo',
                    'Il vostro arrivo, offerto', 'Ihre Ankunft, geschenkt', 'وصولكم على حسابنا',
                    '免费接机，欢迎抵达', '도착, 무료로 제공해 드립니다', 'Ваш трансфер при заезде — в подарок')
U5_PRIV_TEXT = _t(
 "Transfert aéroport offert à l'arrivée pour toute réservation directe d'au moins 3 nuits, pour une arrivée en basse ou moyenne saison. Un seul transfert offert par réservation ; le trajet retour n'est pas inclus.",
 "Complimentary airport transfer on arrival for any direct booking of 3 nights or more, for an arrival during the low or mid season. One complimentary transfer per booking; the return trip is not included.",
 "Traslado al aeropuerto de cortesía a la llegada para toda reserva directa de 3 noches o más, para una llegada en temporada baja o media. Un solo traslado de cortesía por reserva; el trayecto de regreso no está incluido.",
 "Transfer aeroportuale offerto all'arrivo per qualsiasi prenotazione diretta di almeno 3 notti, per un arrivo in bassa o media stagione. Un solo transfer offerto per prenotazione; il tragitto di ritorno non è incluso.",
 "Kostenloser Flughafentransfer bei Ankunft für jede Direktbuchung von mindestens 3 Nächten, bei Ankunft in der Neben- oder Zwischensaison. Nur ein kostenloser Transfer pro Buchung; die Rückfahrt ist nicht inbegriffen.",
 "نقل مجاني من المطار عند الوصول لكل حجز مباشر لمدة 3 ليالٍ على الأقل، بشرط أن يكون الوصول في الموسم المنخفض أو المتوسط. يُقدَّم نقل مجاني واحد فقط لكل حجز؛ لا تشمل رحلة العودة.",
 "凡直接预订3晚及以上，且抵达日期在淡季或平季，均可享受免费机场接机服务。每次预订仅限一次免费接送，返程不包含在内。",
 "저희와 직접 3박 이상 예약하시고, 비수기 또는 중간 시즌에 도착하시는 경우 공항 무료 영접 서비스를 제공해 드립니다. 예약당 무료 전용 차량은 1회 제공되며, 귀국 시 이동은 포함되지 않습니다.",
 "Бесплатный трансфер из аэропорта при заезде для любого прямого бронирования от 3 ночей, при заезде в низкий или средний сезон. Один бесплатный трансфер на одно бронирование; обратная поездка не включена.")
U5_PRIV_TEXT = with_transfer_confirm(U5_PRIV_TEXT)

U5_CTA = _t('Organiser mon transfert', 'Arrange my transfer', 'Organizar mi traslado',
            'Organizzare il mio transfer', 'Meinen Transfer organisieren', 'تنظيم نقلي',
            '安排我的接送服务', '전용 차량 예약하기', 'Организовать мой трансфер')

WA_MESSAGE_TRANSFER = _t(
 "Bonjour, je souhaite organiser un transfert privé avec le Grand Alcazar. Pourriez-vous me confirmer la disponibilité ? Sens (aéroport/gare, aller/retour), date, heure, numéro de vol ou de train et nombre de passagers : ",
 "Hello, I would like to arrange a private transfer with Le Grand Alcazar. Could you confirm availability? Direction (airport/station, outbound/return), date, time, flight or train number and number of passengers: ",
 "Hola, deseo organizar un traslado privado con Le Grand Alcazar. ¿Podrían confirmarme la disponibilidad? Sentido (aeropuerto/estación, ida/vuelta), fecha, hora, número de vuelo o tren y número de pasajeros: ",
 "Buongiorno, desidero organizzare un transfer privato con il Grand Alcazar. Potreste confermarmi la disponibilità? Direzione (aeroporto/stazione, andata/ritorno), data, ora, numero di volo o treno e numero di passeggeri: ",
 "Guten Tag, ich möchte gerne einen privaten Transfer mit dem Le Grand Alcazar organisieren. Könnten Sie mir die Verfügbarkeit bestätigen? Richtung (Flughafen/Bahnhof, Hin-/Rückfahrt), Datum, Uhrzeit, Flug- oder Zugnummer und Anzahl der Passagiere: ",
 "مرحبًا، أرغب في تنظيم نقل خاص مع Le Grand Alcazar. هل يمكنكم تأكيد التوفر؟ الاتجاه (المطار/المحطة، ذهاب/إياب)، التاريخ، الوقت، رقم الرحلة أو القطار وعدد الركاب: ",
 "您好，我想与Le Grand Alcazar安排一次私人接送服务，请问能否确认是否有空位？请提供方向（机场/火车站，单程/往返）、日期、时间、航班或火车号及乘客人数：",
 "안녕하세요, Le Grand Alcazar와 함께 전용 차량 서비스를 예약하고 싶습니다. 예약 가능 여부를 확인해 주시겠어요? 방향(공항/기차역, 편도/왕복), 날짜, 시간, 항공편 또는 기차 번호, 탑승 인원 수: ",
 "Здравствуйте, я хотел(а) бы организовать частный трансфер с Le Grand Alcazar. Не могли бы вы подтвердить наличие? Направление (аэропорт/вокзал, туда/обратно), дата, время, номер рейса или поезда и количество пассажиров: ")

CONTACT_CATEGORY_LABEL = {  # doit correspondre exactement à l'option "Visite guidée ou excursion" (build.py)
 'fr': 'Visite guidée ou excursion', 'en': 'Guided tour or excursion', 'es': 'Visita guiada o excursión',
 'it': 'Visita guidata o escursione', 'de': 'Geführte Tour oder Ausflug', 'ar': 'جولة مرشدة أو رحلة',
 'zh': '导览游览或短途游', 'ko': '가이드 투어 또는 여행', 'ru': 'Экскурсия с гидом',
}

WA_MESSAGE_EXPERIENCE = _t(
 "Bonjour, je souhaite réserver une expérience avec le Grand Alcazar. Pourriez-vous me confirmer la disponibilité ? Expérience souhaitée, date et nombre de participants : ",
 "Hello, I would like to book an experience with Le Grand Alcazar. Could you confirm availability? Experience of choice, date and number of participants: ",
 "Hola, deseo reservar una experiencia con Le Grand Alcazar. ¿Podrían confirmarme la disponibilidad? Experiencia deseada, fecha y número de participantes: ",
 "Buongiorno, desidero prenotare un'esperienza con il Grand Alcazar. Potreste confermarmi la disponibilità? Esperienza desiderata, data e numero di partecipanti: ",
 "Guten Tag, ich möchte gerne ein Erlebnis mit dem Le Grand Alcazar buchen. Könnten Sie mir die Verfügbarkeit bestätigen? Gewünschtes Erlebnis, Datum und Teilnehmerzahl: ",
 "مرحبًا، أرغب في حجز إحدى التجارب مع Le Grand Alcazar. هل يمكنكم تأكيد التوفر؟ التجربة المرغوبة والتاريخ وعدد المشاركين: ",
 "您好，我想预订Le Grand Alcazar的一项体验活动，请问能否确认是否有空位？请提供所选体验项目、日期及参加人数：",
 "안녕하세요, Le Grand Alcazar와 함께 체험 프로그램을 예약하고 싶습니다. 예약 가능 여부를 확인해 주시겠어요? 원하시는 체험, 날짜, 참가 인원 수: ",
 "Здравствуйте, я хотел(а) бы забронировать впечатление с Le Grand Alcazar. Не могли бы вы подтвердить наличие? Выбранное впечатление, дата и количество участников: ")

U1_MEDINA_HALF_ALT = _t(
    'Arcades et fontaine dans une cour de la médina de Fès',
    'Arches and a fountain in a courtyard in the Fez medina',
    'Arcos y fuente en un patio de la medina de Fez',
    'Archi e fontana in un cortile della medina di Fès',
    'Bögen und Brunnen in einem Innenhof der Medina von Fès',
    'أقواس ونافورة في فناء بالمدينة القديمة لفاس',
    '非斯老城庭院中的拱廊与喷泉', '페스 메디나 안뜰의 아치와 분수',
    'Арки и фонтан во внутреннем дворе медины Феса')

U1_MEDINA_FULL_ALT = _t(
    'Cuves des tanneries de Chouara à Fès',
    'Dye vats at the Chouara tanneries in Fez',
    'Cubas de las curtidurías de Chouara en Fez',
    'Vasche delle concerie di Chouara a Fès',
    'Färbebecken der Gerbereien von Chouara in Fès',
    'أحواض دباغة الجلود في دار الدباغ شوارة بفاس',
    '非斯舒阿拉皮革染坊的染缸', '페스 슈아라 가죽 공방의 염색 통',
    'Красильные чаны кожевен Шуара в Фесе')
