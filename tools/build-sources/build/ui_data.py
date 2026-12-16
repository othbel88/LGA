# -*- coding: utf-8 -*-
"""Textes d'interface en neuf langues (en-tête, pied de page, formulaires, fenêtre de demande, carte, 404).

Ils remplacent les libellés hérités des pages Wix. Registres formels (vous, usted, voi, Sie), chinois simplifié.
Traductions non relues par des locuteurs natifs.
"""
from commercial import t as _t

BOOK = _t('Réserver', 'Book Now', 'Reservar', 'Prenotare', 'Reservieren', 'احجز', '预订', '예약', 'Забронировать')
MENU = _t('Menu', 'Menu', 'Menú', 'Menu', 'Menü', 'القائمة', '菜单', '메뉴', 'Меню')
SKIP = _t('Aller au contenu', 'Skip to content', 'Saltar al contenido', 'Vai al contenuto', 'Zum Inhalt springen',
          'الانتقال إلى المحتوى', '跳到正文', '본문 바로가기', 'Перейти к содержимому')
LANGUAGE = _t('Langue : {n}', 'Language: {n}', 'Idioma: {n}', 'Lingua: {n}', 'Sprache: {n}', 'اللغة: {n}', '语言：{n}',
              '언어: {n}', 'Язык: {n}')

NEWS_TITLE = _t('Gardons le lien', 'Stay in touch', 'Mantengamos el contacto', 'Restiamo in contatto',
                'Bleiben wir in Verbindung', 'لنبقَ على تواصل', '保持联系', '소식을 계속 전해드릴게요', 'Останемся на связи')
NEWS_BUTTON = _t('S’inscrire', 'Subscribe', 'Suscribirse', 'Iscriversi', 'Anmelden', 'اشتراك', '订阅', '구독하기', 'Подписаться')
# Newsletter non encore reliée à un service d'envoi : aucune inscription n'est enregistrée.
NEWS_SOON = _t(
    'Les inscriptions ne sont pas encore ouvertes : aucune adresse n’a été enregistrée.',
    'Sign-ups are not open yet: no address has been recorded.',
    'Las suscripciones aún no están abiertas: no se ha registrado ninguna dirección.',
    'Le iscrizioni non sono ancora aperte: nessun indirizzo è stato registrato.',
    'Die Anmeldung ist noch nicht freigeschaltet: Es wurde keine Adresse gespeichert.',
    'لم يُفتح الاشتراك بعد: لم يُسجَّل أي عنوان.',
    '订阅功能尚未开放：未记录任何邮箱地址。',
    '아직 구독 신청을 받지 않습니다. 어떤 주소도 저장되지 않았습니다.',
    'Подписка пока не открыта: адрес не был сохранён.')
NEWS_PENDING = _t(
    'Un e-mail de confirmation vient de vous être envoyé. Votre inscription sera active après confirmation.',
    'A confirmation email has been sent to you. Your subscription will be active once confirmed.',
    'Le hemos enviado un correo de confirmación. Su suscripción se activará tras confirmarla.',
    'Vi abbiamo inviato un’e-mail di conferma. L’iscrizione sarà attiva dopo la conferma.',
    'Wir haben Ihnen eine Bestätigungs-E-Mail gesendet. Ihre Anmeldung wird nach der Bestätigung aktiv.',
    'أرسلنا إليكم رسالة تأكيد. يصبح اشتراككم فعّالاً بعد التأكيد.',
    '确认邮件已发送给您。确认后订阅方可生效。',
    '확인 이메일을 보내드렸습니다. 확인을 완료하시면 구독이 활성화됩니다.',
    'Мы отправили вам письмо для подтверждения. Подписка начнёт действовать после подтверждения.')
EMAIL_INVALID = _t('Indiquez une adresse e-mail valide.', 'Enter a valid email address.', 'Indique un correo electrónico válido.',
                   'Indicate un indirizzo e-mail valido.', 'Bitte geben Sie eine gültige E-Mail-Adresse an.',
                   'يرجى إدخال بريد إلكتروني صحيح.', '请输入有效的电子邮箱。', '올바른 이메일 주소를 입력해 주세요.',
                   'Укажите действительный адрес эл. почты.')

CONTACT_US = _t('Nous contacter', 'Contact us', 'Contáctenos', 'Contattateci', 'Kontaktieren Sie uns', 'اتصلوا بنا', '联系我们', '문의하기',
                'Связаться с нами')
COPYRIGHT = _t('© 2026 Le Grand Alcazar', '© 2026 Le Grand Alcazar', '© 2026 Le Grand Alcazar', '© 2026 Le Grand Alcazar',
               '© 2026 Le Grand Alcazar', '© 2026 Le Grand Alcazar', '© 2026 Le Grand Alcazar', '© 2026 Le Grand Alcazar',
               '© 2026 Le Grand Alcazar')
ADDRESS = _t('15 Derb El Guebbas, Batha, Fès, 30110, Maroc', '15 Derb El Guebbas, Batha, Fès, 30110, Morocco',
             '15 Derb El Guebbas, Batha, Fès, 30110, Marruecos', '15 Derb El Guebbas, Batha, Fès, 30110, Marocco',
             '15 Derb El Guebbas, Batha, Fès, 30110, Marokko', '15 Derb El Guebbas, Batha، فاس 30110، المغرب',
             '摩洛哥非斯 30110，Batha，Derb El Guebbas 15号', '모로코 페스 30110, Batha, Derb El Guebbas 15',
             '15 Derb El Guebbas, Batha, Фес, 30110, Марокко')

LIGHTBOX = {
    'close': _t('Fermer', 'Close', 'Cerrar', 'Chiudi', 'Schließen', 'إغلاق', '关闭', '닫기', 'Закрыть'),
    'prev': _t('Photo précédente', 'Previous photo', 'Foto anterior', 'Foto precedente', 'Vorheriges Foto', 'الصورة السابقة',
               '上一张', '이전 사진', 'Предыдущее фото'),
    'next': _t('Photo suivante', 'Next photo', 'Foto siguiente', 'Foto successiva', 'Nächstes Foto', 'الصورة التالية',
               '下一张', '다음 사진', 'Следующее фото'),
}
QUICK_CONTACT = _t('Réservation et contact rapides', 'Quick booking and contact', 'Reserva y contacto rápidos', 'Prenotazione e contatto rapidi',
                   'Schnell buchen und Kontakt', 'الحجز والتواصل السريع', '快速预订与联系', '빠른 예약 및 문의', 'Быстрое бронирование и связь')
PHOTO_N = _t('Agrandir la photo {n}', 'Enlarge photo {n}', 'Ampliar la foto {n}', 'Ingrandire la foto {n}', 'Foto {n} vergrößern',
             'تكبير الصورة {n}', '放大第{n}张照片', '사진 {n} 확대', 'Увеличить фото {n}')
PAUSE = _t('Mettre le diaporama en pause', 'Pause the slideshow', 'Pausar el pase de fotos', 'Mettere in pausa lo scorrimento',
           'Diashow anhalten', 'إيقاف عرض الصور مؤقتًا', '暂停轮播', '슬라이드 일시정지', 'Приостановить слайд-шоу')
PLAY = _t('Reprendre le diaporama', 'Resume the slideshow', 'Reanudar el pase de fotos', 'Riprendere lo scorrimento',
          'Diashow fortsetzen', 'متابعة عرض الصور', '继续轮播', '슬라이드 재생', 'Продолжить слайд-шоу')
PREV = _t('Précédent', 'Previous', 'Anterior', 'Precedente', 'Zurück', 'السابق', '上一个', '이전', 'Назад')
NEXT = _t('Suivant', 'Next', 'Siguiente', 'Successivo', 'Weiter', 'التالي', '下一个', '다음', 'Далее')
GALLERY_OPEN = _t('Agrandir la photo', 'Enlarge photo', 'Ampliar la foto', 'Ingrandisci la foto', 'Foto vergrößern',
                  'تكبير الصورة', '放大照片', '사진 확대', 'Увеличить фото')

# ------------------------------------------------------------------ accueil et cartes de prestations
SUITES_BUTTON = _t('Vérifier les disponibilités', 'Check availability', 'Consultar disponibilidad', 'Verifica la disponibilità',
                   'Verfügbarkeit prüfen', 'التحقق من التوفر', '查询空房', '객실 예약 가능 여부 확인', 'Проверить наличие мест')
ALL_ROOMS = _t('Voir les 14 chambres et suites', 'See all 14 rooms and suites', 'Ver las 14 habitaciones y suites',
               'Scoprire le 14 camere e suite', 'Alle 14 Zimmer und Suiten ansehen', 'عرض الغرف والأجنحة الأربعة عشر',
               '查看全部14间客房与套房', '객실 및 스위트 14실 모두 보기', 'Все 14 номеров и люксов')
REQUEST = _t('Faire une demande', 'Send a request', 'Enviar una solicitud', 'Inviare una richiesta', 'Anfrage senden',
             'إرسال طلب', '提交需求', '문의하기', 'Отправить запрос')
DISCOVER_WELLNESS = _t('Découvrir le bien-être', 'Discover our wellness', 'Descubrir el bienestar', 'Scoprire il benessere',
                       'Wellness entdecken', 'اكتشفوا العناية والاسترخاء', '了解养生理疗', '웰니스 자세히 보기', 'Подробнее о велнесе')
DISCOVER_EXPERIENCES = _t('Découvrir les expériences', 'Discover our experiences', 'Descubrir las experiencias',
                          'Scoprire le esperienze', 'Erlebnisse entdecken', 'اكتشفوا التجارب', '了解特色体验', '체험 자세히 보기',
                          'Подробнее о впечатлениях')
SERVICE_MASSAGE = {
    'well.m30': _t('Massage 30 min', '30-minute massage', 'Masaje de 30 min', 'Massaggio di 30 min', 'Massage 30 Min.',
                   'تدليك 30 دقيقة', '30分钟按摩', '마사지 30분', 'Массаж 30 мин'),
    'well.m60': _t('Massage 1 h', '1-hour massage', 'Masaje de 1 hora', 'Massaggio di 1 ora', 'Massage 1 Stunde',
                   'تدليك لمدة ساعة', '1小时按摩', '마사지 1시간', 'Массаж 1 час'),
}
RESIDENTS = _t('Résidents uniquement', 'Residents only', 'Solo para huéspedes', 'Solo per gli ospiti', 'Nur für Hausgäste',
               'لنزلاء الدار فقط', '仅限入住客人', '투숙객 전용', 'Только для гостей дома')
AT_RIAD = _t('Au riad', 'At the riad', 'En el riad', 'Al riad', 'Im Riad', 'داخل رياضنا', '在里亚德内', '리아드 내', 'В риаде')
PER_PERSON = _t('{p} / personne', '{p} / person', '{p} / persona', '{p} / persona', '{p} / Person', '{p} / للشخص', '{p} / 每人',
                '{p} / 1인', '{p} / чел.')
PER_GROUP = _t('{p} / groupe de {a} à {b}', '{p} / group of {a}–{b}', '{p} / grupo de {a} a {b}', '{p} / gruppo da {a} a {b}',
               '{p} / Gruppe ({a}–{b} Pers.)', '{p} / لمجموعة من {a} إلى {b}', '{p} / 每团（{a}–{b}人）', '{p} / 그룹({a}~{b}인)',
               '{p} / группа {a}–{b} чел.')
PER_VEHICLE = _t('{p} / véhicule, {n} passagers max.', '{p} / vehicle, up to {n} passengers', '{p} / vehículo, máx. {n} pasajeros',
                 '{p} / veicolo, max {n} passeggeri', '{p} / Fahrzeug, max. {n} Personen', '{p} / للسيارة، حتى {n} ركاب',
                 '{p} / 每车，最多{n}人', '{p} / 차량당, 최대 {n}인', '{p} / автомобиль, до {n} пассажиров')

# ------------------------------------------------------------------ suites (texte construit depuis les fiches)
SUITES_INTRO = _t(
    '<b>Quatorze chambres et suites, aucune ne ressemble à une autre.</b> Mobilier d’artisan, zellige, bois peint à la main : chacune porte son propre caractère. Nos {suites} suites accueillent de {smin} à {smax} personnes selon la suite ; {rooms} chambres, pour {rmin} à {rmax} personnes, complètent la maison.',
    '<b>Fourteen rooms and suites, no two alike.</b> Handcrafted furniture, zellige tiles, hand-painted wood: each has a character of its own. Our {suites} suites sleep {smin} to {smax} guests depending on the suite; {rooms} rooms, for {rmin} to {rmax} guests, complete the house.',
    '<b>Catorce habitaciones y suites, ninguna igual a otra.</b> Muebles artesanales, zellige, madera pintada a mano: cada una tiene su propio carácter. Nuestras {suites} suites acogen de {smin} a {smax} personas según la suite; {rooms} habitaciones, para {rmin} a {rmax} personas, completan la casa.',
    '<b>Quattordici camere e suite, nessuna uguale all’altra.</b> Arredi artigianali, zellige, legno dipinto a mano: ognuna ha un carattere proprio. Le nostre {suites} suite accolgono da {smin} a {smax} persone a seconda della suite; {rooms} camere, per {rmin} o {rmax} persone, completano la dimora.',
    '<b>Vierzehn Zimmer und Suiten, keines gleicht dem anderen.</b> Handgefertigte Möbel, Zellige, handbemaltes Holz: Jedes hat seinen eigenen Charakter. Unsere {suites} Suiten bieten je nach Suite Platz für {smin} bis {smax} Personen; {rooms} Zimmer für {rmin} bis {rmax} Personen ergänzen das Haus.',
    '<b>أربع عشرة غرفة وجناحًا، لا يشبه أحدها الآخر.</b> أثاث من صنع الحرفيين، وزليج، وخشب مرسوم يدويًا: لكل منها طابعها الخاص. تستقبل أجنحتنا، وعددها {suites}، من {smin} إلى {smax} أشخاص حسب الجناح؛ وتكملها {rooms} غرف تتسع لـ{rmin} إلى {rmax} أشخاص.',
    '<b>14间客房与套房，间间各异。</b>手工家具、摩洛哥瓷砖镶嵌、手绘木艺：每一间都独具个性。{suites}间套房可入住{smin}至{smax}人（依套房而定）；另有{rooms}间客房，可入住{rmin}至{rmax}人。',
    '<b>14개의 객실과 스위트는 저마다 다릅니다.</b> 장인의 가구, 젤리주 타일, 손으로 그린 목공예까지 각기 고유한 개성을 지닙니다. 스위트 {suites}실은 스위트에 따라 {smin}~{smax}인이 머물 수 있으며, {rmin}~{rmax}인용 객실 {rooms}실이 함께합니다.',
    '<b>Четырнадцать номеров и люксов, и ни один не повторяет другой.</b> Мебель ручной работы, зеллидж, расписное дерево: у каждого свой характер. Наши люксы ({suites}) вмещают от {smin} до {smax} гостей в зависимости от люкса; дополняют их номера ({rooms}) на {rmin}–{rmax} гостей.')
SUITES_COMFORT = _t(
    '<b>Partout le même confort :</b> WiFi gratuit, télévision, literie haut de gamme, salle de bains privative, climatisation et chauffage. Les équipements propres à chaque chambre sont indiqués sur sa fiche.',
    '<b>The same comfort everywhere:</b> free WiFi, television, premium bedding, private bathroom, air conditioning and heating. Each room’s own amenities are listed on its page.',
    '<b>El mismo confort en todas:</b> WiFi gratuito, televisión, ropa de cama de alta gama, baño privado, aire acondicionado y calefacción. El equipamiento de cada habitación figura en su ficha.',
    '<b>Lo stesso comfort ovunque:</b> WiFi gratuito, televisione, biancheria e letti di alta gamma, bagno privato, aria condizionata e riscaldamento. Le dotazioni di ogni camera sono indicate nella relativa scheda.',
    '<b>Überall derselbe Komfort:</b> kostenfreies WLAN, Fernseher, hochwertige Betten, eigenes Bad, Klimaanlage und Heizung. Die Ausstattung jedes Zimmers finden Sie auf seiner Seite.',
    '<b>الراحة نفسها في كل مكان:</b> واي فاي مجاني، وتلفاز، وأسرّة فاخرة، وحمّام خاص، وتكييف وتدفئة. وترد تجهيزات كل غرفة في صفحتها.',
    '<b>处处同样舒适：</b>免费WiFi、电视、高品质寝具、独立卫浴、空调与暖气。各房间的专属设施见其详情页。',
    '<b>모든 객실의 공통 편의:</b> 무료 WiFi, TV, 고급 침구, 전용 욕실, 에어컨과 난방. 객실별 시설은 각 객실 페이지에서 확인하실 수 있습니다.',
    '<b>Одинаковый комфорт везде:</b> бесплатный Wi-Fi, телевизор, постельные принадлежности высокого класса, собственная ванная комната, кондиционер и отопление. Оснащение каждого номера указано на его странице.')

# ------------------------------------------------------------------ contact
C_KICKER = _t('Contact & Conciergerie', 'Contact & Concierge', 'Contacto y Conserjería', 'Contatti e Concierge',
              'Kontakt & Concierge', 'التواصل وخدمة الكونسيرج', '联系与礼宾服务', '문의 및 컨시어지', 'Контакты и консьерж-сервис')
C_LEAD = _t('<b>Une question ? Écrivez-nous.</b> Nous vous répondons dans les meilleurs délais.',
            '<b>A question? Write to us.</b> We will reply as soon as possible.',
            '<b>¿Alguna pregunta? Escríbanos.</b> Le responderemos lo antes posible.',
            '<b>Una domanda? Scriveteci.</b> Vi risponderemo al più presto.',
            '<b>Haben Sie eine Frage? Schreiben Sie uns.</b> Wir antworten so bald wie möglich.',
            '<b>هل لديكم سؤال؟ راسلونا.</b> سنرد عليكم في أقرب وقت.',
            '<b>有疑问？欢迎写信给我们。</b>我们将尽快回复。',
            '<b>궁금한 점이 있으신가요? 문의해 주세요.</b> 최대한 빨리 답변드리겠습니다.',
            '<b>Есть вопрос? Напишите нам.</b> Мы ответим в кратчайшие сроки.')
C_HOW = _t('Pour réserver une chambre, utilisez le bouton « Réserver » en haut de page. Pour une table, une visite, un soin ou toute autre demande, utilisez le formulaire ci-dessous.',
           'To book a room, use the “Book Now” button at the top of the page. For a table, a tour, a treatment or any other request, use the form below.',
           'Para reservar una habitación, utilice el botón «Reservar» en la parte superior de la página. Para una mesa, una visita, un tratamiento u otra solicitud, utilice el formulario siguiente.',
           'Per prenotare una camera, usate il pulsante «Prenotare» in cima alla pagina. Per un tavolo, una visita, un trattamento o qualsiasi altra richiesta, usate il modulo qui sotto.',
           'Zimmer reservieren Sie über die Schaltfläche „Reservieren“ oben auf der Seite. Für einen Tisch, eine Führung, eine Anwendung oder andere Anliegen nutzen Sie bitte das folgende Formular.',
           'لحجز غرفة، استخدموا زر «احجز» أعلى الصفحة. ولحجز مائدة أو جولة أو جلسة عناية أو لأي طلب آخر، استخدموا النموذج أدناه.',
           '预订客房请点击页面顶部的“预订”按钮。预订餐位、游览、护理或其他事宜，请填写下方表单。',
           '객실 예약은 페이지 상단의 ‘예약’ 버튼을 이용해 주세요. 식사, 투어, 트리트먼트 및 기타 문의는 아래 양식을 이용해 주세요.',
           'Чтобы забронировать номер, нажмите кнопку «Забронировать» в верхней части страницы. Для брони стола, экскурсии, процедуры и по другим вопросам заполните форму ниже.')
C_ACCESS = _t(
    '<b>Bien situé, facile d’accès :</b> à 200 m de la médersa Bouanania et de la place Batha, à 5 minutes en voiture de la ville nouvelle, à 15 km de l’aéroport de Fès-Saïs. Accès sans marches depuis la rue ; les espaces communs sont accessibles en fauteuil roulant.',
    '<b>Well located, easy to reach:</b> 200 m from the Bouanania Madrasa and Batha Square, 5 minutes by car from the new town, 15 km from Fès-Saïs airport. Step-free access from the street; the common areas are wheelchair accessible.',
    '<b>Bien situado y de fácil acceso:</b> a 200 m de la madraza Bouanania y de la plaza Batha, a 5 minutos en coche de la ciudad nueva y a 15 km del aeropuerto de Fez-Saïs. Acceso sin escalones desde la calle; las zonas comunes son accesibles en silla de ruedas.',
    '<b>Posizione comoda e facile da raggiungere:</b> a 200 m dalla madrasa Bouanania e da piazza Batha, a 5 minuti d’auto dalla città nuova, a 15 km dall’aeroporto di Fès-Saïs. Accesso senza gradini dalla strada; gli spazi comuni sono accessibili in sedia a rotelle.',
    '<b>Gut gelegen und leicht erreichbar:</b> 200 m von der Medersa Bou Inania und der Place Batha, 5 Autominuten von der Neustadt, 15 km vom Flughafen Fès-Saïs. Stufenloser Zugang von der Straße; die Gemeinschaftsbereiche sind rollstuhlgerecht zugänglich.',
    '<b>موقع مميز وسهل الوصول:</b> على بعد 200 متر من المدرسة البوعنانية وساحة البطحاء، و5 دقائق بالسيارة من المدينة الجديدة، و15 كلم من مطار فاس سايس. مدخل من الشارع بلا درج؛ والأماكن المشتركة يمكن الوصول إليها بالكرسي المتحرك.',
    '<b>位置优越，交通便利：</b>距布伊纳尼亚经学院和Batha广场200米，驾车5分钟可达新城，距非斯-赛斯机场15公里。从街道进入无台阶；公共区域可供轮椅通行。',
    '<b>편리한 위치:</b> 부 이나니아 마드라사와 바타 광장에서 200m, 신시가지까지 차로 5분, 페스-사이스 공항에서 15km 거리입니다. 거리에서 계단 없이 진입할 수 있으며, 공용 공간은 휠체어로 이용하실 수 있습니다.',
    '<b>Удобное расположение:</b> 200 м от медресе Бу-Инания и площади Батха, 5 минут на машине от нового города, 15 км от аэропорта Фес-Саис. Вход с улицы без ступеней; общие зоны доступны для гостей на инвалидных колясках.')
MAP_BUTTON = _t('Afficher la carte Google Maps', 'Show the Google map', 'Mostrar el mapa de Google', 'Mostra la mappa di Google',
                'Google-Karte anzeigen', 'عرض خريطة Google', '显示 Google 地图', 'Google 지도 보기', 'Показать карту Google')
MAP_NOTE = _t('En affichant la carte, votre navigateur se connecte aux services de Google, qui peut déposer des cookies.',
              'Showing the map connects your browser to Google services, which may set cookies.',
              'Al mostrar el mapa, su navegador se conecta a los servicios de Google, que puede instalar cookies.',
              'Mostrando la mappa, il vostro browser si collega ai servizi di Google, che può installare cookie.',
              'Beim Anzeigen der Karte verbindet sich Ihr Browser mit Google-Diensten, die Cookies setzen können.',
              'عند عرض الخريطة يتصل متصفحكم بخدمات Google التي قد تضع ملفات تعريف الارتباط.',
              '显示地图时，您的浏览器将连接 Google 服务，Google 可能会放置 Cookie。',
              '지도를 표시하면 브라우저가 Google 서비스에 연결되며 Google이 쿠키를 저장할 수 있습니다.',
              'При показе карты ваш браузер подключается к сервисам Google, которые могут сохранять cookie-файлы.')
MAP_LINK = _t('Itinéraire sur Google Maps', 'Directions on Google Maps', 'Cómo llegar en Google Maps', 'Indicazioni su Google Maps',
              'Route auf Google Maps', 'الاتجاهات على خرائط Google', '在 Google 地图查看路线', 'Google 지도에서 길찾기',
              'Маршрут в Google Картах')

F_TITLE = _t('Votre demande', 'Your request', 'Su solicitud', 'La vostra richiesta', 'Ihre Anfrage', 'طلبكم', '您的需求', '문의 내용', 'Ваш запрос')
F_REQUIRED_NOTE = _t('Les champs marqués d’un astérisque (*) sont obligatoires.', 'Fields marked with an asterisk (*) are required.',
                     'Los campos marcados con un asterisco (*) son obligatorios.', 'I campi contrassegnati da un asterisco (*) sono obbligatori.',
                     'Mit einem Sternchen (*) gekennzeichnete Felder sind Pflichtfelder.', 'الحقول المميزة بنجمة (*) إلزامية.',
                     '带星号（*）的项目为必填项。', '별표(*)가 있는 항목은 필수입니다.', 'Поля, отмеченные звёздочкой (*), обязательны.')
F_CATEGORY = _t('Sujet de la demande', 'Subject of your request', 'Motivo de su solicitud', 'Oggetto della richiesta', 'Betreff Ihrer Anfrage',
                'موضوع الطلب', '咨询主题', '문의 주제', 'Тема обращения')
F_CHOOSE = _t('Choisissez un sujet', 'Choose a subject', 'Elija un motivo', 'Scegliete un oggetto', 'Bitte Betreff wählen',
              'اختاروا موضوعًا', '请选择主题', '주제를 선택해 주세요', 'Выберите тему')
# identifiants stables (envoyés au serveur et à la mesure d'audience), libellés traduits
CATEGORIES = [
    ('general', _t('Question générale', 'General enquiry', 'Consulta general', 'Informazioni generali', 'Allgemeine Anfrage', 'استفسار عام', '一般咨询', '일반 문의', 'Общий вопрос')),
    ('reservation', _t('Réservation d’une chambre ou suite', 'Room or suite booking', 'Reserva de habitación o suite', 'Prenotazione di camera o suite', 'Zimmer- oder Suitenbuchung', 'حجز غرفة أو جناح', '客房或套房预订', '객실·스위트 예약', 'Бронирование номера или люкса')),
    ('restaurant', _t('Restaurant : table ou repas', 'Restaurant: table or meal', 'Restaurante: mesa o comida', 'Ristorante: tavolo o pasto', 'Restaurant: Tisch oder Mahlzeit', 'المطعم: مائدة أو وجبة', '餐厅：订位或用餐', '레스토랑: 좌석·식사', 'Ресторан: стол или трапеза')),
    ('bien-etre', _t('Bien-être : hammam, massage, brushing', 'Wellness: hammam, massage, blow-dry', 'Bienestar: hammam, masaje, peinado', 'Benessere: hammam, massaggio, piega', 'Wellness: Hammam, Massage, Föhnen', 'العناية: حمام، تدليك، تصفيف الشعر', '养生：哈曼、按摩、吹风造型', '웰니스: 하맘, 마사지, 블로우드라이', 'Велнес: хаммам, массаж, укладка')),
    ('experiences', _t('Expériences : visites, ateliers, excursions', 'Experiences: tours, workshops, excursions', 'Experiencias: visitas, talleres, excursiones', 'Esperienze: visite, laboratori, escursioni', 'Erlebnisse: Führungen, Workshops, Ausflüge', 'التجارب: جولات وورشات ورحلات', '体验：游览、工坊、短途旅行', '체험: 투어, 워크숍, 당일 여행', 'Впечатления: экскурсии, мастер-классы, поездки')),
    ('transfert', _t('Transfert aéroport ou gare', 'Airport or station transfer', 'Traslado al aeropuerto o la estación', 'Trasferimento aeroporto o stazione', 'Flughafen- oder Bahnhofstransfer', 'النقل من المطار أو المحطة', '机场或火车站接送', '공항·기차역 픽업', 'Трансфер из аэропорта или с вокзала')),
    ('offre', _t('Offre de séjour', 'Stay offer', 'Oferta de estancia', 'Offerta soggiorno', 'Aufenthaltsangebot', 'عرض إقامة', '住宿套餐', '숙박 패키지', 'Предложение для проживания')),
    ('tarif', _t('Garantie d’alignement tarifaire', 'Price match guarantee', 'Garantía de igualación de precio', 'Garanzia di allineamento tariffario', 'Preisanpassungsgarantie', 'ضمان مطابقة السعر', '价格匹配保障', '최저가 맞춤 보장', 'Гарантия соответствия цены')),
    ('partenariat', _t('Partenariat ou presse', 'Partnership or press', 'Colaboración o prensa', 'Collaborazione o stampa', 'Partnerschaft oder Presse', 'شراكة أو صحافة', '合作或媒体', '제휴·언론', 'Партнёрство или пресса')),
    ('autre', _t('Autre demande', 'Other request', 'Otra solicitud', 'Altra richiesta', 'Sonstiges', 'طلب آخر', '其他', '기타 문의', 'Другое')),
]
F_NAME = _t('Nom et prénom', 'Full name', 'Nombre y apellidos', 'Nome e cognome', 'Vor- und Nachname', 'الاسم الكامل', '姓名', '성명', 'Имя и фамилия')
F_EMAIL = _t('E-mail', 'Email', 'Correo electrónico', 'E-mail', 'E-Mail', 'البريد الإلكتروني', '电子邮箱', '이메일', 'Эл. почта')
F_PHONE = _t('Téléphone (facultatif)', 'Phone (optional)', 'Teléfono (opcional)', 'Telefono (facoltativo)', 'Telefon (optional)', 'الهاتف (اختياري)', '电话（选填）', '전화번호(선택)', 'Телефон (необязательно)')
F_DATE = _t('Date souhaitée (facultatif)', 'Preferred date (optional)', 'Fecha deseada (opcional)', 'Data desiderata (facoltativa)', 'Wunschdatum (optional)', 'التاريخ المرغوب (اختياري)', '期望日期（选填）', '희망 날짜(선택)', 'Желаемая дата (необязательно)')
F_DATE_IN = _t('Date d’arrivée (facultatif)', 'Arrival date (optional)', 'Fecha de llegada (opcional)', 'Data di arrivo (facoltativa)', 'Anreisedatum (optional)', 'تاريخ الوصول (اختياري)', '入住日期（选填）', '도착일(선택)', 'Дата заезда (необязательно)')
F_DATE_OUT = _t('Date de départ (facultatif)', 'Departure date (optional)', 'Fecha de salida (opcional)', 'Data di partenza (facoltativa)', 'Abreisedatum (optional)', 'تاريخ المغادرة (اختياري)', '退房日期（选填）', '출발일(선택)', 'Дата выезда (необязательно)')
F_ERR_DATES = _t('La date de départ doit suivre la date d’arrivée.', 'The departure date must be after the arrival date.', 'La fecha de salida debe ser posterior a la de llegada.', 'La data di partenza deve essere successiva a quella di arrivo.', 'Das Abreisedatum muss nach dem Anreisedatum liegen.', 'يجب أن يكون تاريخ المغادرة بعد تاريخ الوصول.', '退房日期必须晚于入住日期。', '출발일은 도착일 이후여야 합니다.', 'Дата выезда должна быть позже даты заезда.')
F_PEOPLE = _t('Nombre de personnes (facultatif)', 'Number of guests (optional)', 'Número de personas (opcional)', 'Numero di persone (facoltativo)', 'Anzahl Personen (optional)', 'عدد الأشخاص (اختياري)', '人数（选填）', '인원(선택)', 'Количество человек (необязательно)')
F_MESSAGE = _t('Message', 'Message', 'Mensaje', 'Messaggio', 'Nachricht', 'الرسالة', '留言内容', '메시지', 'Сообщение')
F_SEND = _t('Envoyer la demande', 'Send request', 'Enviar la solicitud', 'Inviare la richiesta', 'Anfrage senden', 'إرسال الطلب', '发送', '보내기', 'Отправить запрос')
F_SENDING = _t('Envoi en cours…', 'Sending…', 'Enviando…', 'Invio in corso…', 'Wird gesendet …', 'جارٍ الإرسال…', '正在发送…', '보내는 중…', 'Отправка…')
F_OK = _t('Merci, votre demande a bien été transmise. Nous revenons vers vous rapidement.',
          'Thank you, your request has been sent. We will get back to you shortly.',
          'Gracias, su solicitud se ha enviado. Le responderemos en breve.',
          'Grazie, la vostra richiesta è stata inviata. Vi risponderemo a breve.',
          'Vielen Dank, Ihre Anfrage wurde übermittelt. Wir melden uns in Kürze.',
          'شكرًا لكم، تم إرسال طلبكم. سنعود إليكم قريبًا.',
          '感谢您，需求已成功发送，我们将尽快与您联系。',
          '감사합니다. 문의가 전송되었습니다. 곧 연락드리겠습니다.',
          'Спасибо, ваш запрос отправлен. Мы скоро свяжемся с вами.')
F_FAIL = _t('L’envoi n’a pas abouti. Vos informations sont conservées dans le formulaire : réessayez ou écrivez-nous directement.',
            'Your message could not be sent. Your details are still in the form: try again or email us directly.',
            'No se ha podido enviar. Sus datos siguen en el formulario: inténtelo de nuevo o escríbanos directamente.',
            'Invio non riuscito. I vostri dati restano nel modulo: riprovate o scriveteci direttamente.',
            'Die Nachricht konnte nicht gesendet werden. Ihre Angaben bleiben im Formular: Versuchen Sie es erneut oder schreiben Sie uns direkt.',
            'تعذر الإرسال. ما زالت بياناتكم في النموذج: أعيدوا المحاولة أو راسلونا مباشرة.',
            '发送未成功。您填写的信息仍保留在表单中：请重试或直接发邮件给我们。',
            '전송하지 못했습니다. 입력하신 내용은 그대로 남아 있습니다. 다시 시도하거나 직접 이메일을 보내주세요.',
            'Отправить не удалось. Ваши данные сохранены в форме: попробуйте ещё раз или напишите нам напрямую.')
F_MAILTO = _t('Envoyer par e-mail', 'Send by email', 'Enviar por correo', 'Inviare per e-mail', 'Per E-Mail senden', 'الإرسال بالبريد الإلكتروني', '通过邮件发送', '이메일로 보내기', 'Отправить по эл. почте')
F_ERR_REQUIRED = _t('Ce champ est obligatoire.', 'This field is required.', 'Este campo es obligatorio.', 'Questo campo è obbligatorio.', 'Dieses Feld ist erforderlich.', 'هذا الحقل إلزامي.', '此项为必填项。', '필수 입력 항목입니다.', 'Это поле обязательно.')
F_ERR_SUMMARY = _t('Veuillez corriger les champs signalés.', 'Please correct the highlighted fields.', 'Corrija los campos señalados.', 'Correggete i campi segnalati.', 'Bitte korrigieren Sie die markierten Felder.', 'يرجى تصحيح الحقول المشار إليها.', '请更正标出的项目。', '표시된 항목을 수정해 주세요.', 'Исправьте отмеченные поля.')
F_PRIVACY = _t('Vos données sont traitées conformément à notre', 'Your data is processed in accordance with our', 'Sus datos se tratan conforme a nuestra', 'I vostri dati sono trattati secondo la nostra', 'Ihre Daten werden verarbeitet gemäß unserer', 'تُعالَج بياناتكم وفقًا لـ', '您的数据处理方式见我们的', '개인정보 처리 방식은 다음을 참조하세요:', 'Ваши данные обрабатываются в соответствии с документом:')
F_PRIVACY_LINK = _t('politique de confidentialité', 'privacy policy', 'política de privacidad', 'informativa sulla privacy', 'Datenschutzerklärung', 'سياسة الخصوصية', '隐私政策', '개인정보 보호정책', '«Политика конфиденциальности»')

# ------------------------------------------------------------------ fenêtre de demande de prestation
M_CHOOSE = _t('Choisissez une date', 'Choose a date', 'Elija una fecha', 'Scegliete una data', 'Datum wählen', 'اختاروا تاريخًا', '请选择日期', '날짜를 선택해 주세요', 'Выберите дату')
M_TIME = _t('Heure souhaitée', 'Preferred time', 'Hora deseada', 'Orario desiderato', 'Wunschuhrzeit', 'الوقت المرغوب', '期望时间', '희망 시간', 'Желаемое время')
M_ERR_DATE = _t('Choisissez une date.', 'Please choose a date.', 'Elija una fecha.', 'Scegliete una data.', 'Bitte wählen Sie ein Datum.', 'يرجى اختيار تاريخ.', '请先选择日期。', '날짜를 선택해 주세요.', 'Выберите дату.')
M_ERR_TIME = _t('Choisissez une heure.', 'Please choose a time.', 'Elija una hora.', 'Scegliete un orario.', 'Bitte wählen Sie eine Uhrzeit.', 'يرجى اختيار الوقت.', '请先选择时间。', '시간을 선택해 주세요.', 'Выберите время.')
M_NOTE = _t('Demande à confirmer par le riad ; aucun paiement à cette étape.', 'Request subject to confirmation by the riad; no payment at this stage.', 'Solicitud sujeta a confirmación del riad; sin pago en esta fase.', 'Richiesta soggetta a conferma del riad; nessun pagamento in questa fase.', 'Anfrage vorbehaltlich der Bestätigung durch das Riad; in diesem Schritt keine Zahlung.', 'الطلب خاضع لتأكيد الرياض؛ لا دفع في هذه المرحلة.', '需求以里亚德确认为准；此步骤无需付款。', '리아드의 확인 후 확정되며, 이 단계에서는 결제하지 않습니다.', 'Запрос требует подтверждения риадом; на этом этапе оплата не взимается.')
M_SERVICE = _t('Prestation', 'Service', 'Servicio', 'Servizio', 'Leistung', 'الخدمة', '服务项目', '서비스', 'Услуга')
M_DATE = _t('Date', 'Date', 'Fecha', 'Data', 'Datum', 'التاريخ', '日期', '날짜', 'Дата')
M_PREV = _t('Mois précédent', 'Previous month', 'Mes anterior', 'Mese precedente', 'Vorheriger Monat', 'الشهر السابق', '上个月', '이전 달', 'Предыдущий месяц')
M_NEXT = _t('Mois suivant', 'Next month', 'Mes siguiente', 'Mese successivo', 'Nächster Monat', 'الشهر التالي', '下个月', '다음 달', 'Следующий месяц')
MONTHS = _t('Janvier,Février,Mars,Avril,Mai,Juin,Juillet,Août,Septembre,Octobre,Novembre,Décembre',
            'January,February,March,April,May,June,July,August,September,October,November,December',
            'Enero,Febrero,Marzo,Abril,Mayo,Junio,Julio,Agosto,Septiembre,Octubre,Noviembre,Diciembre',
            'Gennaio,Febbraio,Marzo,Aprile,Maggio,Giugno,Luglio,Agosto,Settembre,Ottobre,Novembre,Dicembre',
            'Januar,Februar,März,April,Mai,Juni,Juli,August,September,Oktober,November,Dezember',
            'يناير,فبراير,مارس,أبريل,ماي,يونيو,يوليوز,غشت,شتنبر,أكتوبر,نونبر,دجنبر',
            '1月,2月,3月,4月,5月,6月,7月,8月,9月,10月,11月,12月', '1월,2월,3월,4월,5월,6월,7월,8월,9월,10월,11월,12월',
            'Январь,Февраль,Март,Апрель,Май,Июнь,Июль,Август,Сентябрь,Октябрь,Ноябрь,Декабрь')
WEEKDAYS = _t('Lu,Ma,Me,Je,Ve,Sa,Di', 'Mo,Tu,We,Th,Fr,Sa,Su', 'Lu,Ma,Mi,Ju,Vi,Sá,Do', 'Lu,Ma,Me,Gi,Ve,Sa,Do', 'Mo,Di,Mi,Do,Fr,Sa,So',
              'ن,ث,ر,خ,ج,س,ح', '一,二,三,四,五,六,日', '월,화,수,목,금,토,일', 'Пн,Вт,Ср,Чт,Пт,Сб,Вс')

# ------------------------------------------------------------------ page introuvable
E404_TITLE = _t('Page introuvable', 'Page not found', 'Página no encontrada', 'Pagina non trovata', 'Seite nicht gefunden', 'الصفحة غير موجودة', '未找到页面', '페이지를 찾을 수 없습니다', 'Страница не найдена')
E404_TEXT = _t('Cette adresse n’existe pas ou a changé. Voici de quoi poursuivre votre visite.',
               'This address does not exist or has changed. Here is where to continue your visit.',
               'Esta dirección no existe o ha cambiado. Puede continuar su visita desde aquí.',
               'Questo indirizzo non esiste o è cambiato. Potete continuare la visita da qui.',
               'Diese Adresse existiert nicht oder hat sich geändert. Hier können Sie Ihren Besuch fortsetzen.',
               'هذا العنوان غير موجود أو تغيّر. يمكنكم متابعة زيارتكم من هنا.',
               '该网址不存在或已变更。您可以从以下页面继续浏览。',
               '존재하지 않거나 변경된 주소입니다. 아래에서 계속 둘러보세요.',
               'Этот адрес не существует или изменился. Продолжить знакомство можно отсюда.')
E404_HOME = _t('Accueil', 'Home', 'Inicio', 'Home', 'Startseite', 'الرئيسية', '首页', '홈', 'Главная')
