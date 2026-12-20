# -*- coding: utf-8 -*-
"""Données centralisées de la page Bien-être & Sérénité, 9 langues.
Source : cahier « LOT CONSOLIDÉ DE FINALISATION COMMERCIALE » §3, validé par Othmane
(30/11/2026) — texte intégral dans tools/build-sources/COMMERCIAL_SPECIFICATIONS.md.
Nouveaux services : Hammam (300 MAD/45 min) et Brushing (150 MAD). Renomme « piscine » en
« Bassin de fraîcheur » partout où l'équipement est décrit (ce n'est pas une piscine de
natation). Résidents uniquement pour tout ce module (hammam, massage, bassin, brushing).
"""

from commercial import LANGS, t as _t

# ---------------------------------------------------------------------------
# Identité de page (remplace WELLBEING/WB_SECTIONS existants dans build.py)
# ---------------------------------------------------------------------------

PAGE_SURTITLE = _t('L’ART DE PRENDRE SOIN DE SOI', 'THE ART OF SELF-CARE', 'EL ARTE DE CUIDARSE',
                    'L’ARTE DI PRENDERSI CURA DI SÉ', 'DIE KUNST DER SELBSTFÜRSORGE', 'فن الاعتناء بالذات',
                    '悉心呵护的艺术', '자신을 돌보는 기술', 'ИСКУССТВО ЗАБОТЫ О СЕБЕ')

PAGE_TITLE = _t('Bien-être & Sérénité', 'Wellness & Serenity', 'Bienestar y Serenidad',
                 'Benessere e Serenità', 'Wohlbefinden & Gelassenheit', 'الاسترخاء والسكينة',
                 '养生与宁静', '웰니스와 평온', 'Велнес и безмятежность')

PAGE_SIGNATURE = _t('Le temps de se retrouver', 'Time to find yourself again', 'El momento de reencontrarse',
                     'Il tempo di ritrovarsi', 'Zeit, zu sich selbst zu finden', 'وقت لاستعادة الذات',
                     '找回自我的时光', '나를 되찾는 시간', 'Время вновь обрести себя')

PAGE_INTRO = _t(
 "Après l’effervescence des ruelles de la médina, retrouvez la douceur et la sérénité du Grand Alcazar.\n\nNotre espace bien-être vous invite à ralentir, à renouer avec vos sens et à découvrir les traditions marocaines de soin du corps.\n\nEntre les rituels ancestraux du hammam, les instants de détente d’un massage et la fraîcheur de notre bassin, offrez-vous une parenthèse de tranquillité au cœur de Fès.\n\nUn univers intimiste, exclusivement réservé aux résidents de notre maison.",
 "After the bustle of the medina’s lanes, rediscover the gentleness and serenity of Le Grand Alcazar.\n\nOur wellness space invites you to slow down, reconnect with your senses and discover Moroccan body-care traditions.\n\nBetween the ancestral rituals of the hammam, the relaxing moments of a massage and the freshness of our plunge pool, treat yourself to a pause of tranquility at the heart of Fez.\n\nAn intimate world, reserved exclusively for guests staying at our house.",
 "Tras la efervescencia de las callejuelas de la medina, recupere la suavidad y la serenidad de Le Grand Alcazar.\n\nNuestro espacio de bienestar le invita a desacelerar, a reconectar con sus sentidos y a descubrir las tradiciones marroquíes de cuidado corporal.\n\nEntre los rituales ancestrales del hammam, los instantes de relajación de un masaje y el frescor de nuestra pequeña piscina de relax, regálese una pausa de tranquilidad en el corazón de Fez.\n\nUn universo íntimo, reservado exclusivamente a los huéspedes de nuestra casa.",
 "Dopo il fermento dei vicoli della medina, ritrovate la dolcezza e la serenità del Grand Alcazar.\n\nIl nostro spazio benessere vi invita a rallentare, a riconnettervi con i vostri sensi e a scoprire le tradizioni marocchine di cura del corpo.\n\nTra i rituali ancestrali dell’hammam, i momenti di relax di un massaggio e la freschezza della nostra piccola piscina relax, concedetevi una pausa di tranquillità nel cuore di Fès.\n\nUn universo intimo, riservato esclusivamente agli ospiti della nostra maison.",
 "Nach dem Trubel der Gassen der Medina finden Sie im Le Grand Alcazar zu Sanftheit und Gelassenheit zurück.\n\nUnser Wellnessbereich lädt Sie ein, zur Ruhe zu kommen, Ihre Sinne neu zu entdecken und die marokkanischen Körperpflegetraditionen kennenzulernen.\n\nZwischen den altehrwürdigen Ritualen des Hamams, den entspannten Momenten einer Massage und der Erfrischung unseres kleinen Erfrischungspools gönnen Sie sich eine Auszeit der Ruhe im Herzen von Fès.\n\nEine intime Welt, ausschließlich unseren Hausgästen vorbehalten.",
 "بعد صخب أزقة المدينة، استعيدوا رقة وسكينة Le Grand Alcazar.\n\nتدعوكم مساحتنا المخصصة للاسترخاء إلى تهدئة الإيقاع، وإعادة التواصل مع حواسكم، واكتشاف التقاليد المغربية في العناية بالجسد.\n\nبين طقوس الحمّام العريقة، ولحظات الاسترخاء في جلسة تدليك، وانتعاش حوضنا الصغير، امنحوا أنفسكم لحظة من الهدوء في قلب فاس.\n\nعالم حميمي، مخصّص حصريًا لنزلاء دارنا.",
 "穿越麦地那喧嚣的小巷之后，在Le Grand Alcazar重拾温柔与宁静。\n\n我们的养生空间邀您放慢脚步，唤醒感官，探索摩洛哥传统的身体护理之道。\n\n在古老的摩洛哥蒸汽浴仪式、按摩理疗的惬意时光与小型休闲泡池的清凉之间，在非斯的中心为自己留一段静谧时光。\n\n这是一处私密天地，仅为入住我们宅邸的宾客专属保留。",
 "메디나 골목의 분주함을 뒤로하고, Le Grand Alcazar에서 부드러움과 평온을 되찾으세요.\n\n저희 웰니스 공간은 속도를 늦추고 감각을 되찾으며 모로코 전통 바디 케어를 경험할 수 있도록 당신을 초대합니다.\n\n유서 깊은 함맘 의식과 편안한 마사지의 순간, 그리고 저희 소형 휴식용 풀의 청량함 사이에서, 페스 한복판에서 고요한 휴식을 만끽하세요.\n\n저희 리아드에 머무는 투숙객만을 위한 은밀하고 특별한 공간입니다.",
 "После суеты улочек медины вновь обретите нежность и безмятежность Le Grand Alcazar.\n\nНаше пространство для отдыха приглашает вас замедлиться, заново открыть свои чувства и познакомиться с марокканскими традициями ухода за телом.\n\nМежду старинными ритуалами хаммама, расслабляющими моментами массажа и свежестью нашего небольшого бассейна для отдыха подарите себе паузу спокойствия в самом сердце Феса.\n\nЭтот камерный мир предназначен исключительно для гостей, проживающих в нашем доме.")

# ---------------------------------------------------------------------------
# Hammam traditionnel marocain (NOUVEAU)
# ---------------------------------------------------------------------------

HAMMAM_SURTITLE = _t('UN RITUEL ANCESTRAL', 'AN ANCESTRAL RITUAL', 'UN RITUAL ANCESTRAL', 'UN RITUALE ANCESTRALE',
                      'EIN URALTES RITUAL', 'طقس عريق', '古老的仪式', '유서 깊은 의식', 'ДРЕВНИЙ РИТУАЛ')

HAMMAM_TITLE = _t('Hammam traditionnel marocain', 'Traditional Moroccan Hammam', 'Hammam tradicional marroquí',
                   'Hammam tradizionale marocchino', 'Traditionelles marokkanisches Hammam', 'الحمام المغربي التقليدي',
                   '摩洛哥传统蒸汽浴', '전통 모로코 함맘', 'Традиционный марокканский хаммам')

HAMMAM_SIGNATURE = _t('La chaleur des traditions marocaines', 'The warmth of Moroccan traditions',
                       'El calor de las tradiciones marroquíes', 'Il calore delle tradizioni marocchine',
                       'Die Wärme marokkanischer Traditionen', 'دفء التقاليد المغربية',
                       '摩洛哥传统的温暖', '모로코 전통의 따스함', 'Тепло марокканских традиций')

HAMMAM_BULLETS = [
 _t('⟦well.hammam⟧ MAD par personne.', '⟦well.hammam⟧ MAD per person.', '⟦well.hammam⟧ MAD por persona.', '⟦well.hammam⟧ MAD a persona.',
    '⟦well.hammam⟧ MAD pro Person.', '⟦well.hammam⟧ درهم للشخص الواحد.', '每位⟦well.hammam⟧迪拉姆。', '1인당 ⟦well.hammam⟧ MAD.', '⟦well.hammam⟧ MAD с человека.'),
 _t('45 minutes.', '45 minutes.', '45 minutos.', '45 minuti.', '45 Minuten.', '45 دقيقة.', '45分钟。',
    '45분.', '45 минут.'),
 _t('Savon noir, gommage traditionnel et ghassoul inclus.', 'Black soap, traditional scrub and ghassoul included.',
    'Jabón negro, exfoliación tradicional y ghassoul incluidos.', 'Sapone nero, scrub tradizionale e ghassoul inclusi.',
    'Schwarze Seife, traditionelles Peeling und Ghassoul inbegriffen.',
    'يشمل الصابون البلدي والتقشير التقليدي والغاسول.', '含黑皂、传统去角质及古拉索尔粘土。',
    '블랙 솝, 전통 스크럽, 가수울 점토 포함.', 'Включены чёрное мыло, традиционный пилинг и гассуль.'),
 _t('Hammam privatisé pour chaque réservation.', 'The hammam is private for each booking.',
    'Hammam privatizado para cada reserva.', 'Hammam privatizzato per ogni prenotazione.',
    'Für jede Buchung privat genutztes Hammam.', 'الحمام مخصص بشكل خاص لكل حجز.',
    '每次预订均享私人专用摩洛哥蒸汽浴。', '예약 시마다 단독으로 이용하는 프라이빗 함맘.', 'Хаммам предоставляется в частное пользование при каждом бронировании.'),
 _t('Sur rendez-vous, résidents uniquement.', 'By appointment, residents only.', 'Con cita previa, solo para huéspedes.',
    'Su appuntamento, solo per gli ospiti.', 'Nach Vereinbarung, nur für Hausgäste.',
    'بموعد مسبق، لنزلاء الدار فقط.', '需预约，仅限入住客人。', '예약제, 투숙객 전용.', 'По предварительной записи, только для гостей дома.'),
]

HAMMAM_CTA = _t('Réserver mon hammam', 'Book My Hammam', 'Reservar mi hammam', 'Prenotare il mio hammam',
                 'Mein Hammam buchen', 'احجزوا جلسة الحمام الخاصة بي', '预订我的摩洛哥蒸汽浴', '함맘 예약하기',
                 'Забронировать хаммам')

HAMMAM_PRICE_DUR = _t('45 minutes', '45 minutes', '45 minutos', '45 minuti', '45 Minuten', '45 دقيقة', '45分钟',
                       '45분', '45 минут')

# ---------------------------------------------------------------------------
# Massage — signature éditoriale (tarifs déjà centralisés dans privileges_data.py)
# ---------------------------------------------------------------------------

MASSAGE_SURTITLE = _t('RETROUVER L’ÉQUILIBRE', 'FINDING BALANCE', 'RECUPERAR EL EQUILIBRIO',
                       'RITROVARE L’EQUILIBRIO', 'DAS GLEICHGEWICHT WIEDERFINDEN', 'استعادة التوازن',
                       '找回平衡', '균형을 되찾다', 'ОБРЕСТИ РАВНОВЕСИЕ')

MASSAGE_TITLE = _t('Massages', 'Massages', 'Masajes', 'Massaggi', 'Massagen', 'جلسات المساج', '按摩理疗',
                    '마사지', 'Массаж')

MASSAGE_SIGNATURE = _t('Retrouver l’équilibre, retrouver la sérénité', 'Finding balance, finding serenity',
                        'Recuperar el equilibrio, recuperar la serenidad', 'Ritrovare l’equilibrio, ritrovare la serenità',
                        'Das Gleichgewicht wiederfinden, die Gelassenheit wiederfinden',
                        'استعادة التوازن، واستعادة الهدوء', '找回平衡，找回宁静', '균형을 되찾고, 평온을 되찾다',
                        'Обрести равновесие, обрести безмятежность')

MASSAGE_NOTE = _t('Sur rendez-vous, résidents uniquement.', 'By appointment, residents only.',
                   'Con cita previa, solo para huéspedes.', 'Su appuntamento, solo per gli ospiti.',
                   'Nach Vereinbarung, nur für Hausgäste.', 'بموعد مسبق، لنزلاء الدار فقط.',
                   '需预约，仅限入住客人。', '예약제, 투숙객 전용.', 'По предварительной записи, только для гостей дома.')

# ---------------------------------------------------------------------------
# Bassin de fraîcheur (renomme « piscine » — ce n'est pas une piscine de natation)
# ---------------------------------------------------------------------------

BASSIN_NAME = {
 'fr': 'Bassin de fraîcheur', 'en': 'Plunge pool', 'es': 'Pequeña piscina de relax',
 'it': 'Piccola piscina relax', 'de': 'Kleiner Erfrischungspool',
 'ar': 'حوض صغير للاسترخاء والانتعاش', 'zh': '小型休闲泡池', 'ko': '소형 휴식용 풀',
 'ru': 'Небольшой бассейн для отдыха',
}

BASSIN_SURTITLE = _t('UNE PARENTHÈSE DE FRAÎCHEUR', 'A MOMENT OF FRESHNESS', 'UNA PAUSA DE FRESCOR',
                      'UNA PARENTESI DI FRESCHEZZA', 'EIN MOMENT DER ERFRISCHUNG', 'استراحة منعشة',
                      '一段清凉时光', '상쾌한 순간', 'МГНОВЕНИЕ ПРОХЛАДЫ')

BASSIN_SIGNATURE = _t('Une invitation à ralentir', 'An invitation to slow down', 'Una invitación a desacelerar',
                       'Un invito a rallentare', 'Eine Einladung zum Innehalten', 'دعوة لتهدئة الإيقاع',
                       '放慢脚步的邀约', '느긋함으로의 초대', 'Приглашение замедлиться')

BASSIN_TEXT = _t(
 "Au cœur du Grand Alcazar, notre petit bassin de fraîcheur vous invite à profiter d’un moment de détente, loin de l’agitation de la médina.\n\nIdéal pour se rafraîchir après une journée de découverte de Fès, il offre une agréable parenthèse de tranquillité dans le cadre intimiste de notre maison.\n\nBassin non chauffé, accessible gratuitement et exclusivement aux résidents du Grand Alcazar.",
 "At the heart of Le Grand Alcazar, our small plunge pool invites you to enjoy a moment of relaxation, far from the bustle of the medina.\n\nIdeal for cooling off after a day of discovering Fez, it offers a pleasant pause of tranquility within the intimate setting of our house.\n\nUnheated pool, accessible free of charge and exclusively to guests staying at Le Grand Alcazar.",
 "En el corazón de Le Grand Alcazar, nuestra pequeña piscina de relax le invita a disfrutar de un momento de relajación, lejos del bullicio de la medina.\n\nIdeal para refrescarse tras un día descubriendo Fez, ofrece una agradable pausa de tranquilidad en el entorno íntimo de nuestra casa.\n\nPiscina sin climatizar, de acceso gratuito y exclusivo para los huéspedes de Le Grand Alcazar.",
 "Nel cuore del Grand Alcazar, la nostra piccola piscina relax vi invita a godervi un momento di relax, lontano dal trambusto della medina.\n\nIdeale per rinfrescarsi dopo una giornata alla scoperta di Fès, offre una piacevole parentesi di tranquillità nella cornice intima della nostra maison.\n\nPiscina non riscaldata, accessibile gratuitamente ed esclusivamente agli ospiti del Grand Alcazar.",
 "Im Herzen des Le Grand Alcazar lädt Sie unser kleiner Erfrischungspool zu einem entspannten Moment ein, fernab der Geschäftigkeit der Medina.\n\nIdeal, um sich nach einem Tag voller Entdeckungen in Fès abzukühlen, bietet er eine angenehme Auszeit der Ruhe im intimen Rahmen unseres Hauses.\n\nUnbeheizter Pool, kostenlos zugänglich und ausschließlich den Hausgästen des Le Grand Alcazar vorbehalten.",
 "في قلب Le Grand Alcazar، يدعوكم حوضنا الصغير المنعش للاستمتاع بلحظة من الاسترخاء، بعيدًا عن صخب المدينة.\n\nوهو مثالي للانتعاش بعد يوم من استكشاف فاس، ويمنحكم استراحة هادئة في الأجواء الحميمية لدارنا.\n\nحوض غير مُدفّأ، يُتاح مجانًا وحصريًا لنزلاء Le Grand Alcazar.",
 "在Le Grand Alcazar的中心，我们的小型清凉泡池邀您远离麦地那的喧嚣，享受一段放松时光。\n\n在游览非斯一整天后，这里是消暑纳凉的理想之选，在我们宅邸私密典雅的氛围中带来一段惬意的宁静时光。\n\n泡池不设加温，仅向Le Grand Alcazar入住客人免费开放。",
 "Le Grand Alcazar의 중심에서, 저희의 작은 휴식용 풀은 메디나의 번잡함에서 벗어나 편안한 순간을 즐기도록 당신을 초대합니다.\n\n페스를 둘러보는 하루를 마친 뒤 더위를 식히기에 더없이 좋은 이곳은, 저희 리아드의 아늑한 분위기 속에서 고요한 휴식을 선사합니다.\n\n가열되지 않는 풀이며, Le Grand Alcazar 투숙객에 한해 무료로 이용하실 수 있습니다.",
 "В самом сердце Le Grand Alcazar наш небольшой бассейн для отдыха приглашает вас насладиться моментом релаксации, вдали от суеты медины.\n\nИдеально подходит, чтобы освежиться после дня знакомства с Фесом, он дарит приятную паузу спокойствия в камерной атмосфере нашего дома.\n\nБассейн без подогрева, доступен бесплатно и исключительно для гостей, проживающих в Le Grand Alcazar.")

# ---------------------------------------------------------------------------
# Beauté & Coiffure (NOUVEAU — brushing uniquement, n'inventer aucun autre soin)
# ---------------------------------------------------------------------------

BEAUTY_SURTITLE = _t('BEAUTÉ & COIFFURE', 'BEAUTY & HAIR', 'BELLEZA Y PEINADO', 'BELLEZZA E ACCONCIATURA',
                      'SCHÖNHEIT & STYLING', 'الجمال وتصفيف الشعر', '美容与造型', '뷰티 & 헤어',
                      'КРАСОТА И УКЛАДКА')

BEAUTY_TITLE = _t('Brushing', 'Blow-Dry', 'Peinado (brushing)', 'Piega (brushing)', 'Föhnen (Brushing)',
                   'تصفيف الشعر (بروشينغ)', '吹风造型', '블로우드라이', 'Укладка феном (брашинг)')

BEAUTY_SIGNATURE = _t('Le confort d’un service personnalisé', 'The comfort of a personalised service',
                       'La comodidad de un servicio personalizado', 'Il comfort di un servizio personalizzato',
                       'Der Komfort eines persönlichen Service', 'راحة خدمة مخصصة لكم',
                       '个性化服务的舒适体验', '맞춤형 서비스의 편안함', 'Комфорт персонального сервиса')

BEAUTY_TEXT = _t(
 "Un brushing directement dans votre chambre ou votre suite, pour un moment de confort sur mesure.",
 "A blow-dry right in your room or suite, for a tailor-made moment of comfort.",
 "Un peinado directamente en su habitación o suite, para un momento de confort a medida.",
 "Una piega direttamente nella vostra camera o suite, per un momento di comfort su misura.",
 "Ein Föhnen direkt in Ihrem Zimmer oder Ihrer Suite, für einen maßgeschneiderten Moment des Komforts.",
 "تصفيف للشعر مباشرة في غرفتكم أو جناحكم، للاستمتاع بلحظة راحة مخصصة لكم.",
 "直接在您的客房或套房内享受吹风造型服务，为您带来专属的舒适时光。",
 "객실이나 스위트에서 바로 받는 블로우드라이로, 맞춤형 편안함을 느껴보세요.",
 "Укладка феном прямо в вашем номере или люксе — для индивидуального момента комфорта.")

BEAUTY_BULLETS = [
 _t('⟦well.brushing⟧ MAD.', '⟦well.brushing⟧ MAD.', '⟦well.brushing⟧ MAD.', '⟦well.brushing⟧ MAD.', '⟦well.brushing⟧ MAD.', '⟦well.brushing⟧ درهم.', '⟦well.brushing⟧迪拉姆。', '⟦well.brushing⟧ MAD.', '⟦well.brushing⟧ MAD.'),
 _t('Sur rendez-vous.', 'By appointment.', 'Con cita previa.', 'Su appuntamento.', 'Nach Vereinbarung.',
    'بموعد مسبق.', '需预约。', '예약제.', 'По предварительной записи.'),
 _t('Résidents uniquement.', 'Residents only.', 'Solo para huéspedes.', 'Solo per gli ospiti.',
    'Nur für Hausgäste.', 'لنزلاء الدار فقط.', '仅限入住客人。', '투숙객 전용.', 'Только для гостей дома.'),
]

BEAUTY_CTA = _t('Prendre rendez-vous', 'Book an Appointment', 'Pedir cita', 'Prendere appuntamento',
                 'Termin vereinbaren', 'حجز موعد', '预约', '예약하기', 'Записаться')

# ---------------------------------------------------------------------------
# CTA / préremplissage contact (cahier §3 : jamais HotelRunner pour le bien-être)
# ---------------------------------------------------------------------------

WA_MESSAGE_HAMMAM = _t(
 "Bonjour, je souhaite réserver un hammam (45 minutes, ⟦well.hammam⟧ MAD) pendant mon séjour au Grand Alcazar. Pourriez-vous me confirmer les disponibilités ?",
 "Hello, I would like to book a hammam session (45 minutes, ⟦well.hammam⟧ MAD) during my stay at Le Grand Alcazar. Could you confirm availability?",
 "Hola, deseo reservar un hammam (45 minutos, ⟦well.hammam⟧ MAD) durante mi estancia en Le Grand Alcazar. ¿Podrían confirmarme la disponibilidad?",
 "Buongiorno, desidero prenotare un hammam (45 minuti, ⟦well.hammam⟧ MAD) durante il mio soggiorno al Grand Alcazar. Potreste confermarmi la disponibilità?",
 "Guten Tag, ich möchte während meines Aufenthalts im Le Grand Alcazar ein Hammam (45 Minuten, ⟦well.hammam⟧ MAD) buchen. Könnten Sie mir die Verfügbarkeit bestätigen?",
 "مرحبًا، أرغب في حجز جلسة حمام (45 دقيقة، ⟦well.hammam⟧ درهم) خلال إقامتي في Le Grand Alcazar. هل يمكنكم تأكيد التوفر؟",
 "您好，我想在入住Le Grand Alcazar期间预订一次摩洛哥蒸汽浴（45分钟，⟦well.hammam⟧迪拉姆），请问能否确认空位情况？",
 "안녕하세요, Le Grand Alcazar에 머무는 동안 함맘(45분, ⟦well.hammam⟧ MAD)을 예약하고 싶습니다. 예약 가능 여부를 확인해 주시겠어요?",
 "Здравствуйте, я хотел(а) бы забронировать хаммам (45 минут, ⟦well.hammam⟧ MAD) во время моего пребывания в Le Grand Alcazar. Не могли бы вы подтвердить наличие свободного времени?")

WA_MESSAGE_BRUSHING = _t(
 "Bonjour, je souhaite prendre rendez-vous pour un brushing en chambre (⟦well.brushing⟧ MAD) pendant mon séjour au Grand Alcazar.",
 "Hello, I would like to book an in-room blow-dry appointment (⟦well.brushing⟧ MAD) during my stay at Le Grand Alcazar.",
 "Hola, deseo pedir una cita para un peinado en la habitación (⟦well.brushing⟧ MAD) durante mi estancia en Le Grand Alcazar.",
 "Buongiorno, desidero prenotare un appuntamento per una piega in camera (⟦well.brushing⟧ MAD) durante il mio soggiorno al Grand Alcazar.",
 "Guten Tag, ich möchte während meines Aufenthalts im Le Grand Alcazar einen Termin für ein Föhnen im Zimmer (⟦well.brushing⟧ MAD) vereinbaren.",
 "مرحبًا، أرغب في حجز موعد لتصفيف الشعر في الغرفة (⟦well.brushing⟧ درهم) خلال إقامتي في Le Grand Alcazar.",
 "您好，我想在入住Le Grand Alcazar期间预约一次客房吹风造型服务（⟦well.brushing⟧迪拉姆）。",
 "안녕하세요, Le Grand Alcazar에 머무는 동안 객실 블로우드라이 예약(⟦well.brushing⟧ MAD)을 하고 싶습니다.",
 "Здравствуйте, я хотел(а) бы записаться на укладку феном в номере (⟦well.brushing⟧ MAD) во время моего пребывания в Le Grand Alcazar.")

CONTACT_CATEGORY_LABEL = {  # doit correspondre à l'option "Bien-être (massage)" déjà présente dans CONTACT_CATEGORY (build.py)
 'fr': 'Bien-être (massage)', 'en': 'Wellness (massage)', 'es': 'Bienestar (masaje)', 'it': 'Benessere (massaggio)',
 'de': 'Wellness (Massage)', 'ar': 'استرخاء وعناية (تدليك)', 'zh': '养生理疗（按摩）', 'ko': '웰니스(마사지)',
 'ru': 'Велнес (массаж)',
}

RITUAL_NAME = _t(
    'Le Rituel Alcazar',
    'The Alcazar Ritual',
    'El Ritual Alcazar',
    'Il Rituale Alcazar',
    'Das Alcazar-Ritual',
    'طقوس ألكازار',
    'Alcazar 尊享仪式',
    '알카사르 리추얼',
    'Ритуал «Алькасар»')

RITUAL_BADGE = _t(
    'Notre rituel signature',
    'Our signature ritual',
    'Nuestro ritual exclusivo',
    'Il nostro rituale esclusivo',
    'Unser Signature-Ritual',
    'طقوسنا المميزة',
    '招牌护理',
    '시그니처 리추얼',
    'Фирменный ритуал')

RITUAL_DESC = _t(
    'Hammam privatif 45 min, massage relaxant 60 min et thé à la menthe.',
    'Private hammam for 45 min, a 60-minute relaxing massage and mint tea.',
    'Hammam privado de 45 min, masaje relajante de 60 min y té a la menta.',
    'Hammam privato di 45 min, massaggio rilassante di 60 min e tè alla menta.',
    '45 Min. privates Hamam, 60 Min. Entspannungsmassage und Minztee.',
    'حمام مغربي خاص لمدة 45 دقيقة، ثم تدليك للاسترخاء لمدة 60 دقيقة وشاي بالنعناع.',
    '45分钟私人摩洛哥蒸汽浴、60分钟放松按摩及薄荷茶。',
    '프라이빗 하맘 45분, 릴랙싱 마사지 60분, 민트차 제공.',
    'Индивидуальный хаммам 45 минут, расслабляющий массаж 60 минут и мятный чай.')

RITUAL_DURATION = _t(
    '1 h 45 de soins · Prévoir 2 h',
    '1 h 45 of treatments · Allow 2 h',
    '1 h 45 de tratamientos · Prevea 2 h',
    '1 h 45 di trattamenti · Prevedere 2 ore',
    '1 Std. 45 Min. Behandlungen · 2 Std. einplanen',
    'ساعة و45 دقيقة للعناية · يرجى تخصيص ساعتين',
    '护理共105分钟，建议预留2小时',
    '관리 1시간 45분 · 총 2시간 소요 예정',
    'Процедуры 1 ч 45 мин · Отведите 2 ч')

RITUAL_DIRECT = _t(
    'Séjour réservé en direct',
    'Stay booked directly',
    'Estancia reservada directamente',
    'Soggiorno prenotato direttamente',
    'Direkt gebuchter Aufenthalt',
    'عند حجز الإقامة مباشرة',
    '直接预订住宿',
    '숙박 직접 예약 시',
    'При прямом бронировании проживания')

TREATMENTS_TITLE = _t(
    'Massages et Rituel Alcazar',
    'Massages and the Alcazar Ritual',
    'Masajes y Ritual Alcazar',
    'Massaggi e Rituale Alcazar',
    'Massagen und Alcazar-Ritual',
    'التدليك وطقوس ألكازار',
    '按摩与 Alcazar 尊享仪式',
    '마사지와 알카사르 리추얼',
    'Массаж и ритуал «Алькасар»')
