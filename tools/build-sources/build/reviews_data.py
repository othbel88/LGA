# -*- coding: utf-8 -*-
"""Données centralisées §3 (cahier FINAL_V8_SPECIFICATIONS.md) — Avis clients et distinctions,
9 langues. Notes et distinctions communiquées et validées par la direction à partir des
captures d'écran des plateformes et des fichiers officiels de `LGA_Distinctions_2026_et_Presse.zip`
(relevé au 1er décembre 2026). §3.4 (témoignages individuels) : présélection à confirmer, non
intégrée ici conformément à la clause de repli du cahier (« si les témoignages ne sont pas
accessibles ou utilisables, afficher les notes globales et des liens vers les plateformes »)
— aucune citation n'a pu être vérifiée dans le temps imparti sans risque d'erreur d'attribution ;
seules les notes officielles, déjà validées par la direction, et les liens vers Tripadvisor et
Booking.com (déjà utilisés par le mécanisme de repli existant) sont affichés. Ne bloque pas le
reste du développement, comme demandé.
"""

from rooms_data import LANGS, _t

RATED_DATE_ISO = '2026-12-01'
RATED_DATE_DISPLAY = _t('1er décembre 2026', '1 December 2026', '1 de diciembre de 2026', '1° dicembre 2026',
                         '1. Dezember 2026', '1 دجنبر 2026', '2026年12月1日', '2026년 12월 1일', '1 декабря 2026 г.')

# (plateforme, note affichée, nombre d'avis, lien ou None si non validé/communiqué)
OFFICIAL_RATINGS = [
    ('Booking.com', '9,1/10', 254, 'https://www.booking.com/reviews/ma/hotel/le-grand-alcazar.html?aid=356980&lang=en-us&order=featuredreviews&page=1&r_lang=fr&rows=75'),
    ('Tripadvisor', '4,9/5', 260, 'https://www.tripadvisor.fr/Hotel_Review-g293733-d16805556-Reviews-Le_Grand_Alcazar-Fes_Fes_Boulemane_Region.html'),
    ('Google', '4,8/5', 229, None),
    ('Expedia', '9,4/10', 96, None),
]
TOTAL_REVIEWS = 839  # somme des 4 plateformes, sans déduplication (cf. cahier §3.1)

MARKETING_CLAIM = _t('Plus de 800 avis de voyageurs', 'More than 800 guest reviews',
                      'Más de 800 opiniones de viajeros', 'Oltre 800 recensioni di viaggiatori',
                      'Über 800 Gästebewertungen', 'أكثر من 800 تقييم من المسافرين',
                      '逾800条旅客评价', '800건 이상의 여행객 후기', 'Более 800 отзывов путешественников')

RATED_ON = _t('Relevé au', 'As of', 'Datos al', 'Dati al', 'Stand', 'بتاريخ', '数据截至', '기준일', 'По состоянию на')

REVIEWS_COUNT_LABEL = _t('avis', 'reviews', 'opiniones', 'recensioni', 'Bewertungen', 'تقييم', '条评价', '건의 후기', 'отзывов')

SEE_ON_TA = _t('Voir sur Tripadvisor', 'View on Tripadvisor', 'Ver en Tripadvisor', 'Vedi su Tripadvisor',
                'Auf Tripadvisor ansehen', 'مشاهدة على Tripadvisor', '在Tripadvisor上查看', 'Tripadvisor에서 보기',
                'Смотреть на Tripadvisor')
SEE_ON_BK = _t('Voir sur Booking.com', 'View on Booking.com', 'Ver en Booking.com', 'Vedi su Booking.com',
                'Auf Booking.com ansehen', 'مشاهدة على Booking.com', '在Booking.com上查看', 'Booking.com에서 보기',
                'Смотреть на Booking.com')

# ---------------------------------------------------------------------------
# Distinctions 2026 (3 exclusivement, cahier §3.2) — images : voir ASSET ci-dessous
# ---------------------------------------------------------------------------
AWARD_BOOKING_IMG = '/assets/media/lga-award-booking-tra-2026.jpg'
AWARD_TA_IMG = '/assets/media/lga-award-tripadvisor-tc-2026.png'
AWARD_RG_IMG = '/assets/media/lga-award-restaurantguru-2026.jpg'

AWARD_BOOKING_NAME = _t('Traveller Review Awards 2026', 'Traveller Review Awards 2026',
                         'Traveller Review Awards 2026', 'Traveller Review Awards 2026',
                         'Traveller Review Awards 2026', 'Traveller Review Awards 2026',
                         'Traveller Review Awards 2026', 'Traveller Review Awards 2026',
                         'Traveller Review Awards 2026')
AWARD_BOOKING_DESC = _t('Décerné par Booking.com — note du certificat : 9,2/10.',
                         'Awarded by Booking.com — certificate rating: 9.2/10.',
                         'Otorgado por Booking.com — nota del certificado: 9,2/10.',
                         'Assegnato da Booking.com — punteggio del certificato: 9,2/10.',
                         'Verliehen von Booking.com — Zertifikatsbewertung: 9,2/10.',
                         'ممنوحة من Booking.com — التقييم في الشهادة: 9.2/10.',
                         'Booking.com颁发——证书评分：9.2/10。',
                         'Booking.com이 수여 — 인증서 평점: 9.2/10.',
                         'Присуждена Booking.com — оценка в сертификате: 9,2/10.')

AWARD_TA_NAME = _t("Travellers' Choice 2026", "Travellers' Choice 2026", "Travellers' Choice 2026",
                    "Travellers' Choice 2026", "Travellers' Choice 2026", "Travellers' Choice 2026",
                    "Travellers' Choice 2026", "Travellers' Choice 2026", "Travellers' Choice 2026")
AWARD_TA_DESC = _t('Tripadvisor — lauréat parmi les 10 % des établissements les mieux évalués au monde.',
                    'Tripadvisor — winner among the top 10% of the highest-rated properties worldwide.',
                    'Tripadvisor — galardonado entre el 10 % de los alojamientos mejor valorados del mundo.',
                    'Tripadvisor — premiato tra il 10% delle strutture meglio valutate al mondo.',
                    'Tripadvisor — ausgezeichnet unter den 10 % der weltweit am besten bewerteten Unterkünfte.',
                    'Tripadvisor — من الفائزين ضمن أفضل 10٪ من المنشآت تقييمًا في العالم.',
                    'Tripadvisor——荣列全球评分最高的10%住宿之列。',
                    'Tripadvisor — 전 세계 평점 상위 10% 숙소로 선정.',
                    'Tripadvisor — победитель среди 10% лучших объектов размещения в мире.')

AWARD_RG_NAME = _t('Recommended on Restaurant Guru 2026', 'Recommended on Restaurant Guru 2026',
                    'Recommended on Restaurant Guru 2026', 'Recommended on Restaurant Guru 2026',
                    'Recommended on Restaurant Guru 2026', 'Recommended on Restaurant Guru 2026',
                    'Recommended on Restaurant Guru 2026', 'Recommended on Restaurant Guru 2026',
                    'Recommended on Restaurant Guru 2026')
AWARD_RG_DESC = _t('Le restaurant Saveurs de Fès, recommandé par Restaurant Guru.',
                    'Our restaurant, Saveurs de Fès, recommended by Restaurant Guru.',
                    'Nuestro restaurante, Saveurs de Fès, recomendado por Restaurant Guru.',
                    'Il nostro ristorante, Saveurs de Fès, consigliato da Restaurant Guru.',
                    'Unser Restaurant Saveurs de Fès, empfohlen von Restaurant Guru.',
                    'مطعمنا Saveurs de Fès، موصى به من طرف Restaurant Guru.',
                    '我们的餐厅Saveurs de Fès，获Restaurant Guru推荐。',
                    '저희 레스토랑 Saveurs de Fès가 Restaurant Guru의 추천을 받았습니다.',
                    'Наш ресторан Saveurs de Fès рекомендован Restaurant Guru.')

AWARDS = [
    (AWARD_BOOKING_IMG, AWARD_BOOKING_NAME, AWARD_BOOKING_DESC),
    (AWARD_TA_IMG, AWARD_TA_NAME, AWARD_TA_DESC),
    (AWARD_RG_IMG, AWARD_RG_NAME, AWARD_RG_DESC),
]

# ---------------------------------------------------------------------------
# Texte éditorial (§3.3)
# ---------------------------------------------------------------------------
SURTITLE = _t('AVIS & DISTINCTIONS', 'REVIEWS & AWARDS', 'OPINIONES Y DISTINCIONES', 'RECENSIONI E RICONOSCIMENTI',
              'BEWERTUNGEN & AUSZEICHNUNGEN', 'التقييمات والتكريمات', '评价与荣誉', '후기 및 수상 내역', 'ОТЗЫВЫ И НАГРАДЫ')

PAGE_TITLE = _t('Les mots de nos voyageurs', 'The words of our travellers', 'Las palabras de nuestros viajeros',
                 'Le parole dei nostri viaggiatori', 'Die Worte unserer Reisenden', 'كلمات مسافرينا',
                 '旅人的心声', '여행객들의 이야기', 'Слова наших путешественников')

SIGNATURE = _t('Votre confiance est notre plus belle récompense.', 'Your trust is our greatest reward.',
                'Su confianza es nuestra mayor recompensa.', 'La vostra fiducia è la nostra più grande ricompensa.',
                'Ihr Vertrauen ist unser größter Lohn.', 'ثقتكم هي أجمل مكافأة لنا.',
                '您的信任，是我们最美的回报。', '여러분의 신뢰가 저희에게 가장 큰 보람입니다.',
                'Ваше доверие — наша лучшая награда.')

INTRO_PARAGRAPHS = [
    _t('Chaque séjour au Grand Alcazar est une rencontre, chaque voyageur une nouvelle histoire.',
       'Every stay at Le Grand Alcazar is an encounter, every traveller a new story.',
       'Cada estancia en Le Grand Alcazar es un encuentro, cada viajero una nueva historia.',
       'Ogni soggiorno a Le Grand Alcazar è un incontro, ogni viaggiatore una nuova storia.',
       'Jeder Aufenthalt im Le Grand Alcazar ist eine Begegnung, jeder Reisende eine neue Geschichte.',
       'كل إقامة في القصر الكبير هي لقاء، وكل مسافر قصة جديدة.',
       '每一次入住Le Grand Alcazar都是一场相遇，每一位旅人都是一段新的故事。',
       'Le Grand Alcazar에서의 모든 투숙은 하나의 만남이며, 모든 여행객은 새로운 이야기입니다.',
       'Каждое пребывание в Le Grand Alcazar — это встреча, каждый путешественник — новая история.'),
    _t("Au fil des années, les témoignages de nos hôtes venus du monde entier ont donné tout leur sens à notre engagement : préserver l'âme des demeures fassies et faire vivre un art de recevoir sincère, attentionné et généreux.",
       "Over the years, the words of our guests from around the world have given full meaning to our commitment: preserving the soul of Fassi residences and keeping alive a sincere, attentive and generous art of hospitality.",
       'Con los años, los testimonios de nuestros huéspedes llegados de todo el mundo han dado pleno sentido a nuestro compromiso: preservar el alma de las mansiones fasíes y hacer vivir un arte de recibir sincero, atento y generoso.',
       "Nel corso degli anni, le testimonianze dei nostri ospiti giunti da tutto il mondo hanno dato pieno significato al nostro impegno: preservare l'anima delle dimore fassi e far vivere un'arte dell'accoglienza sincera, attenta e generosa.",
       'Im Laufe der Jahre haben die Worte unserer Gäste aus aller Welt unserem Engagement seinen vollen Sinn gegeben: die Seele der fassischen Anwesen zu bewahren und eine aufrichtige, aufmerksame und großzügige Gastfreundschaft zu leben.',
       'على مرّ السنين، أعطت شهادات ضيوفنا القادمين من شتى أنحاء العالم معنى كاملًا لالتزامنا: صون روح الديار الفاسية، وإحياء فن ضيافة صادق، مهتم وكريم.',
       '多年来，来自世界各地宾客的心声，为我们的承诺赋予了完整的意义：守护非斯宅邸的灵魂，延续一种真诚、细致而慷慨的待客之道。',
       '수년에 걸쳐 전 세계에서 찾아온 손님들의 이야기는 저희의 다짐에 온전한 의미를 더해주었습니다. 바로 페스 저택의 영혼을 지키고, 진실되고 세심하며 너그러운 환대의 기예를 이어가는 것입니다.',
       'С годами отзывы наших гостей со всего мира придали полный смысл нашему обязательству: сохранять душу фесских домов и воплощать искреннее, внимательное и щедрое искусство гостеприимства.'),
    _t('Leurs mots racontent mieux que nous ce que signifie séjourner au Grand Alcazar.',
       'Their words tell, better than we ever could, what it means to stay at Le Grand Alcazar.',
       'Sus palabras cuentan mejor que nosotros lo que significa hospedarse en Le Grand Alcazar.',
       'Le loro parole raccontano meglio di noi cosa significhi soggiornare a Le Grand Alcazar.',
       'Ihre Worte erzählen besser als wir, was es bedeutet, im Le Grand Alcazar zu wohnen.',
       'كلماتهم تحكي أفضل منا ما يعنيه الإقامة في القصر الكبير.',
       '他们的言语，比我们更能道出入住Le Grand Alcazar的真正意义。',
       '그들의 말은 저희보다 더 생생하게 Le Grand Alcazar에서 머무는 것이 어떤 의미인지 전해줍니다.',
       'Их слова лучше нас расскажут о том, что значит остановиться в Le Grand Alcazar.'),
]

SECTION_RECOGNISED_H = _t('Une hospitalité reconnue', 'Hospitality recognised', 'Una hospitalidad reconocida',
                           "Un'ospitalità riconosciuta", 'Eine anerkannte Gastfreundschaft', 'ضيافة معترف بها',
                           '广受认可的待客之道', '인정받은 환대', 'Признанное гостеприимство')
SECTION_RECOGNISED_P = _t(
    "En 2026, Le Grand Alcazar est à nouveau distingué pour la qualité de son hospitalité. Récompensé par Booking.com, recommandé par Restaurant Guru et classé parmi les 10 % des établissements les mieux évalués au monde dans le cadre des Tripadvisor Travellers' Choice Awards, Le Grand Alcazar poursuit son engagement envers un art de recevoir sincère, attentionné et généreux. Ces distinctions sont avant tout celles de notre équipe et des voyageurs qui nous accordent leur confiance.",
    "In 2026, Le Grand Alcazar is once again recognised for the quality of its hospitality. Awarded by Booking.com, recommended by Restaurant Guru, and ranked among the top 10% of the world's highest-rated properties in the Tripadvisor Travellers' Choice Awards, Le Grand Alcazar continues its commitment to a sincere, attentive and generous art of hospitality. These distinctions belong, above all, to our team and to the travellers who place their trust in us.",
    "En 2026, Le Grand Alcazar vuelve a ser distinguido por la calidad de su hospitalidad. Premiado por Booking.com, recomendado por Restaurant Guru y clasificado entre el 10 % de los alojamientos mejor valorados del mundo en los Tripadvisor Travellers' Choice Awards, Le Grand Alcazar continúa su compromiso con un arte de recibir sincero, atento y generoso. Estas distinciones son, ante todo, las de nuestro equipo y de los viajeros que nos brindan su confianza.",
    "Nel 2026, Le Grand Alcazar viene nuovamente premiato per la qualità della sua ospitalità. Premiato da Booking.com, consigliato da Restaurant Guru e classificato tra il 10% delle strutture meglio valutate al mondo nell'ambito dei Tripadvisor Travellers' Choice Awards, Le Grand Alcazar prosegue il proprio impegno verso un'arte dell'accoglienza sincera, attenta e generosa. Questi riconoscimenti sono, prima di tutto, quelli del nostro team e dei viaggiatori che ci accordano la loro fiducia.",
    "2026 wird Le Grand Alcazar erneut für die Qualität seiner Gastfreundschaft ausgezeichnet. Prämiert von Booking.com, empfohlen von Restaurant Guru und bei den Tripadvisor Travellers' Choice Awards unter den weltweit 10 % am besten bewerteten Unterkünften eingestuft, setzt Le Grand Alcazar sein Engagement für eine aufrichtige, aufmerksame und großzügige Gastfreundschaft fort. Diese Auszeichnungen gebühren vor allem unserem Team und den Reisenden, die uns ihr Vertrauen schenken.",
    "في عام 2026، تم تكريم القصر الكبير مجددًا لجودة ضيافته. فبعد حصوله على جائزة من Booking.com، وتوصية من Restaurant Guru، وتصنيفه ضمن أفضل 10٪ من المنشآت تقييمًا في العالم في إطار جوائز Tripadvisor Travellers' Choice، يواصل القصر الكبير التزامه بفن ضيافة صادق، مهتم وكريم. هذه التكريمات تعود أولًا إلى فريقنا وإلى المسافرين الذين يمنحوننا ثقتهم.",
    "2026年，Le Grand Alcazar再度因其卓越的待客品质获得认可。荣获Booking.com颁奖、获Restaurant Guru推荐，并在Tripadvisor旅行者之选奖中跻身全球评分最高的10%住宿之列，Le Grand Alcazar将继续秉持真诚、细致而慷慨的待客精神。这些荣誉首先属于我们的团队，以及始终信任我们的每一位旅人。",
    "2026년, Le Grand Alcazar는 다시 한번 환대의 품격을 인정받았습니다. Booking.com으로부터 수상하고, Restaurant Guru의 추천을 받았으며, Tripadvisor 여행자의 선택 어워드에서 전 세계 평점 상위 10% 숙소로 선정된 Le Grand Alcazar는 진실되고 세심하며 너그러운 환대의 정신을 계속 이어가고 있습니다. 이러한 영예는 무엇보다 저희 팀과, 저희를 믿고 찾아주신 여행객들의 몫입니다.",
    "В 2026 году Le Grand Alcazar вновь отмечен за качество своего гостеприимства. Удостоенный награды Booking.com, рекомендованный Restaurant Guru и вошедший в число 10% лучших объектов размещения в мире по версии Tripadvisor Travellers' Choice Awards, Le Grand Alcazar продолжает воплощать искреннее, внимательное и щедрое искусство гостеприимства. Эти награды принадлежат прежде всего нашей команде и путешественникам, которые оказывают нам доверие.",
)

SECTION_LIVED_H = _t("Ils ont vécu l'expérience Alcazar", 'They have lived the Alcazar experience',
                      'Vivieron la experiencia Alcazar', "Hanno vissuto l'esperienza Alcazar",
                      'Sie haben die Alcazar-Erfahrung erlebt', 'عاشوا تجربة الألكازار',
                      '他们亲历了Alcazar的体验', '알카자르의 경험을 함께한 이들', 'Они пережили опыт Alcazar')
SECTION_LIVED_P = _t('Découvrez les témoignages de celles et ceux qui ont partagé un instant de leur voyage avec nous, au cœur de la médina de Fès.',
                      'Discover the accounts of those who shared a moment of their journey with us, in the heart of the Fez medina.',
                      'Descubra los testimonios de quienes compartieron un instante de su viaje con nosotros, en el corazón de la medina de Fez.',
                      'Scoprite le testimonianze di coloro che hanno condiviso con noi un momento del loro viaggio, nel cuore della medina di Fès.',
                      'Entdecken Sie die Erfahrungsberichte derer, die einen Moment ihrer Reise mit uns geteilt haben, im Herzen der Medina von Fès.',
                      'اكتشفوا شهادات أولئك الذين تقاسموا معنا لحظة من رحلتهم، في قلب مدينة فاس العتيقة.',
                      '探寻那些曾与我们共度旅途片刻的旅人心声，就在非斯老城的核心地带。',
                      '페스 메디나 한가운데에서 저희와 여행의 한순간을 함께한 이들의 이야기를 만나보세요.',
                      'Откройте для себя рассказы тех, кто разделил с нами частицу своего путешествия в самом сердце медины Феса.')

SECTION_CTA_H = _t('À votre tour d’écrire votre histoire', "Now it's your turn to write your story",
                    'Ahora le toca a usted escribir su historia', 'Ora tocca a voi scrivere la vostra storia',
                    'Jetzt sind Sie an der Reihe, Ihre Geschichte zu schreiben', 'حان دوركم لكتابة قصتكم',
                    '轮到您书写属于自己的故事', '이제 당신의 이야기를 써 내려갈 차례입니다', 'Теперь ваша очередь написать свою историю')

# ---------------------------------------------------------------------------
# Bloc compact pour la page d'accueil (§3.5)
# ---------------------------------------------------------------------------
HOME_SNIPPET_CTA = _t('Voir tous les avis et distinctions', 'See all reviews and awards',
                       'Ver todas las opiniones y distinciones', 'Vedi tutte le recensioni e i riconoscimenti',
                       'Alle Bewertungen und Auszeichnungen ansehen', 'مشاهدة جميع التقييمات والتكريمات',
                       '查看全部评价与荣誉', '모든 후기 및 수상 내역 보기', 'Смотреть все отзывы и награды')
