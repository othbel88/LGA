# -*- coding: utf-8 -*-
"""Cahier v8 §7 — Politique de confidentialité (9 langues).

Texte correspondant au fonctionnement réel ou prévu du site (cf. FINAL_V8_SPECIFICATIONS.md §7) :
distingue les prestataires effectivement utilisés (HotelRunner, Gmail) des
intégrations prévues mais non encore actives (Cloudflare Turnstile, OVHcloud hébergement/messagerie, GA4, Google Ads,
Meta Pixel, WhatsApp Business, Brevo) — aucune présentée comme déjà opérationnelle si elle ne
l'est pas. Durées de conservation données à titre de référence (cf. §7.10), non comme déjà
appliquées formellement.
"""
from rooms_data import LANGS, _t

PRIV_SURTITRE = _t('Protection des données', 'Data protection', 'Protección de datos',
                    'Protezione dei dati', 'Datenschutz', 'حماية المعطيات', '数据保护',
                    '개인정보 보호', 'Защита данных')
PRIV_TITLE = _t('Politique de confidentialité', 'Privacy Policy', 'Política de privacidad',
                 'Informativa sulla privacy', 'Datenschutzerklärung', 'سياسة الخصوصية',
                 '隐私政策', '개인정보처리방침', 'Политика конфиденциальности')
PRIV_TAG = _t("Comment le Riad Le Grand Alcazar collecte et utilise vos données personnelles.",
              'How Riad Le Grand Alcazar collects and uses your personal data.',
              'Cómo el Riad Le Grand Alcazar recopila y utiliza sus datos personales.',
              'Come il Riad Le Grand Alcazar raccoglie e utilizza i suoi dati personali.',
              'Wie das Riad Le Grand Alcazar Ihre personenbezogenen Daten erhebt und nutzt.',
              'كيف يجمع رياض Le Grand Alcazar معطياتكم الشخصية ويستخدمها.',
              'Le Grand Alcazar里亚德如何收集及使用您的个人数据。',
              'Le Grand Alcazar 리아드가 귀하의 개인정보를 수집 및 활용하는 방식.',
              'Как риад Le Grand Alcazar собирает и использует ваши персональные данные.')
PRIV_UPDATED_LABEL = _t('Dernière mise à jour', 'Last updated', 'Última actualización',
                         'Ultimo aggiornamento', 'Letzte Aktualisierung', 'آخر تحديث',
                         '最后更新', '최종 업데이트', 'Последнее обновление')
PRIV_UPDATED_DATE = _t('1 décembre 2026', 'December 1, 2026', '1 de diciembre de 2026',
                        '1° dicembre 2026', '1. Dezember 2026', '1 ديسمبر 2026',
                        '2026年12月1日', '2026년 12월 1일', '1 декабря 2026 г.')

# ------------------------------------------------------------------ 7.1 responsable du traitement
P1_H = _t('Responsable du traitement', 'Data controller', 'Responsable del tratamiento',
          'Titolare del trattamento', 'Verantwortlicher für die Datenverarbeitung', 'المسؤول عن المعالجة',
          '数据处理负责方', '개인정보 처리 책임자', 'Оператор данных')
P1_P = _t(
    "LE GRAND ALCAZAR S.A.R.L. (coordonnées complètes dans les mentions légales) est responsable "
    "du traitement des données collectées sur ce site. Le contact actuel pour toute question "
    "relative à vos données est contact@legrandalcazar.com. Une adresse dédiée "
    "(privacy@legrandalcazar.com) sera utilisée une fois la messagerie professionnelle activée et "
    "vérifiée.",
    "LE GRAND ALCAZAR S.A.R.L. (full details in the legal notice) is responsible for processing "
    "the data collected on this site. The current contact for any question about your data is "
    "contact@legrandalcazar.com. A dedicated address (privacy@legrandalcazar.com) will be used once "
    "the professional mailbox is activated and verified.",
    "LE GRAND ALCAZAR S.A.R.L. (datos completos en el aviso legal) es responsable del tratamiento "
    "de los datos recabados en este sitio. El contacto actual para cualquier pregunta relativa a "
    "sus datos es contact@legrandalcazar.com. Se utilizará una dirección específica "
    "(privacy@legrandalcazar.com) una vez activado y verificado el correo profesional.",
    "LE GRAND ALCAZAR S.A.R.L. (dati completi nelle note legali) è responsabile del trattamento dei "
    "dati raccolti su questo sito. Il contatto attuale per qualsiasi domanda relativa ai suoi dati "
    "è contact@legrandalcazar.com. Un indirizzo dedicato (privacy@legrandalcazar.com) sarà utilizzato "
    "una volta attivata e verificata la posta professionale.",
    "LE GRAND ALCAZAR S.A.R.L. (vollständige Angaben im Impressum) ist für die Verarbeitung der auf "
    "dieser Website erhobenen Daten verantwortlich. Die derzeitige Kontaktadresse für Fragen zu "
    "Ihren Daten ist contact@legrandalcazar.com. Eine eigene Adresse (privacy@legrandalcazar.com) "
    "wird verwendet, sobald das professionelle E-Mail-Postfach aktiviert und verifiziert ist.",
    "شركة LE GRAND ALCAZAR S.A.R.L. (البيانات الكاملة في الإشعار القانوني) هي المسؤولة عن معالجة "
    "المعطيات المجمَّعة عبر هذا الموقع. وعنوان التواصل الحالي بخصوص أي استفسار يتعلق بمعطياتكم هو "
    "contact@legrandalcazar.com. وسيُستخدم عنوان مخصص (privacy@legrandalcazar.com) بمجرد تفعيل "
    "المراسلة الاحترافية والتحقق منها.",
    "LE GRAND ALCAZAR S.A.R.L.（完整信息见法律声明页）为本网站所收集数据的处理负责方。目前关于数据相关"
    "问题的联系邮箱为contact@legrandalcazar.com。待专用企业邮箱启用并完成核实后，将改用专属地址"
    "（privacy@legrandalcazar.com）。",
    "LE GRAND ALCAZAR S.A.R.L.(전체 정보는 법적 고지 참조)는 본 사이트에서 수집된 데이터 처리에 대한 "
    "책임자입니다. 현재 귀하의 데이터 관련 문의처는 contact@legrandalcazar.com입니다. 전용 비즈니스 "
    "이메일이 활성화 및 확인되면 전용 주소(privacy@legrandalcazar.com)를 사용할 예정입니다.",
    "LE GRAND ALCAZAR S.A.R.L. (полные данные указаны в юридической информации) является "
    "оператором обработки данных, собираемых на этом сайте. Текущий контакт по любым вопросам о "
    "ваших данных — contact@legrandalcazar.com. Выделенный адрес (privacy@legrandalcazar.com) будет "
    "использоваться после активации и проверки корпоративной почты.")

# ------------------------------------------------------------------ 7.2 cadre général
P2_H = _t('Cadre général', 'General framework', 'Marco general', 'Quadro generale',
          'Allgemeiner Rahmen', 'الإطار العام', '总体框架', '일반 원칙', 'Общие положения')
P2_P = _t(
    "La protection de vos données personnelles est assurée conformément aux principes généraux de "
    "la loi marocaine n° 09-08 relative à la protection des personnes physiques à l'égard du "
    "traitement des données à caractère personnel.",
    "Your personal data is protected in accordance with the general principles of Moroccan Law "
    "No. 09-08 on the protection of individuals with regard to the processing of personal data.",
    "La protección de sus datos personales se garantiza de conformidad con los principios "
    "generales de la ley marroquí n.º 09-08 relativa a la protección de las personas físicas con "
    "respecto al tratamiento de datos de carácter personal.",
    "La protezione dei suoi dati personali è garantita conformemente ai principi generali della "
    "legge marocchina n. 09-08 relativa alla protezione delle persone fisiche riguardo al "
    "trattamento dei dati personali.",
    "Der Schutz Ihrer personenbezogenen Daten erfolgt gemäß den allgemeinen Grundsätzen des "
    "marokkanischen Gesetzes Nr. 09-08 über den Schutz natürlicher Personen bei der Verarbeitung "
    "personenbezogener Daten.",
    "تُضمَن حماية معطياتكم الشخصية وفقًا للمبادئ العامة للقانون المغربي رقم 09-08 المتعلق بحماية "
    "الأشخاص الذاتيين تجاه معالجة المعطيات ذات الطابع الشخصي.",
    "我们依据摩洛哥第09-08号法律关于个人数据处理中自然人保护的一般原则，保障您个人数据的安全。",
    "귀하의 개인정보는 개인정보 처리에 관한 자연인 보호를 규정한 모로코 제09-08호 법률의 일반 원칙에 "
    "따라 보호됩니다.",
    "Защита ваших персональных данных обеспечивается в соответствии с общими принципами "
    "марокканского Закона № 09-08 о защите физических лиц при обработке персональных данных.")

# ------------------------------------------------------------------ 7.3 données collectées
P3_H = _t('Données collectées', 'Data collected', 'Datos recopilados', 'Dati raccolti',
          'Erhobene Daten', 'المعطيات المجمَّعة', '所收集的数据', '수집하는 정보', 'Собираемые данные')
P3_INTRO = _t(
    "Selon votre interaction avec le site, nous pouvons collecter les catégories de données "
    "suivantes :",
    "Depending on your interaction with the site, we may collect the following categories of "
    "data:",
    "Según su interacción con el sitio, podemos recopilar las siguientes categorías de datos:",
    "A seconda della sua interazione con il sito, possiamo raccogliere le seguenti categorie di "
    "dati:",
    "Je nach Ihrer Interaktion mit der Website können wir folgende Datenkategorien erheben:",
    "حسب تفاعلكم مع الموقع، يمكننا جمع فئات المعطيات التالية:",
    "根据您与本网站的互动情况，我们可能会收集以下类别的数据：",
    "사이트 이용 방식에 따라 다음과 같은 범주의 정보를 수집할 수 있습니다:",
    "В зависимости от вашего взаимодействия с сайтом мы можем собирать следующие категории "
    "данных:")
P3_ITEMS = [
    _t('Identité et coordonnées.', 'Identity and contact details.', 'Identidad y datos de contacto.',
       'Identità e recapiti.', 'Identität und Kontaktdaten.', 'الهوية وبيانات التواصل.',
       '身份及联系方式。', '신원 및 연락처 정보.', 'Личность и контактные данные.'),
    _t('Langue de communication.', 'Preferred language.', 'Idioma de comunicación.',
       'Lingua di comunicazione.', 'Kommunikationssprache.', 'لغة التواصل.', '沟通语言。',
       '선호 언어.', 'Язык общения.'),
    _t('Dates du séjour.', 'Stay dates.', 'Fechas de la estancia.', 'Date del soggiorno.',
       'Aufenthaltsdaten.', 'تواريخ الإقامة.', '入住日期。', '숙박 일정.', 'Даты пребывания.'),
    _t("Catégorie d'hébergement.", 'Accommodation category.', 'Categoría de alojamiento.',
       'Categoria di alloggio.', 'Unterkunftskategorie.', 'فئة الإقامة.', '房型类别。', '숙박 유형.',
       'Категория размещения.'),
    _t("Nombre de voyageurs et âge des enfants.", 'Number of travellers and children\'s ages.',
       'Número de viajeros y edad de los niños.', 'Numero di ospiti ed età dei bambini.',
       'Anzahl der Reisenden und Alter der Kinder.', 'عدد المسافرين وأعمار الأطفال.',
       '旅客人数及儿童年龄。', '여행자 수 및 아동 연령.', 'Количество путешественников и возраст детей.'),
    _t('Préférences et prestations réservées.', 'Preferences and booked services.',
       'Preferencias y prestaciones reservadas.', 'Preferenze e prestazioni prenotate.',
       'Präferenzen und gebuchte Leistungen.', 'التفضيلات والخدمات المحجوزة.',
       '偏好及已预订的服务项目。', '선호 사항 및 예약한 서비스.', 'Предпочтения и забронированные услуги.'),
    _t('Historique des séjours.', 'Stay history.', 'Historial de estancias.',
       'Cronologia dei soggiorni.', 'Aufenthaltsverlauf.', 'سجل الإقامات السابقة.', '入住历史记录。',
       '숙박 이력.', 'История пребывания.'),
    _t('Informations administratives lorsque nécessaires.',
       'Administrative information when required.',
       'Información administrativa cuando sea necesaria.',
       'Informazioni amministrative quando necessarie.', 'Verwaltungsangaben, sofern erforderlich.',
       'معلومات إدارية عند الاقتضاء.', '必要时所需的行政信息。', '필요시 행정 관련 정보.',
       'Административная информация при необходимости.'),
    _t('Informations de facturation, de paiement et de garantie.',
       'Billing, payment and guarantee information.',
       'Información de facturación, pago y garantía.',
       'Informazioni di fatturazione, pagamento e garanzia.',
       'Rechnungs-, Zahlungs- und Garantieinformationen.',
       'معلومات الفوترة والأداء والضمان.', '账单、付款及担保信息。', '청구, 결제 및 보증 관련 정보.',
       'Информация о выставлении счетов, оплате и гарантии.'),
    _t('Références de vol ou de train pour les transferts.',
       'Flight or train references for transfers.',
       'Referencias de vuelo o tren para los traslados.',
       'Riferimenti di volo o treno per i transfer.', 'Flug- oder Zugdaten für Transfers.',
       'مراجع الرحلة الجوية أو القطار بخصوص خدمات النقل.', '接送服务所需的航班或列车信息。',
       '픽업 서비스를 위한 항공편 또는 열차 정보.', 'Данные о рейсе или поезде для трансферов.'),
    _t('Échanges par formulaire, e-mail, téléphone et WhatsApp.',
       'Exchanges via form, e-mail, phone and WhatsApp.',
       'Intercambios por formulario, correo electrónico, teléfono y WhatsApp.',
       'Scambi tramite modulo, e-mail, telefono e WhatsApp.',
       'Kommunikation über Formular, E-Mail, Telefon und WhatsApp.',
       'المراسلات عبر الاستمارة والبريد الإلكتروني والهاتف وواتساب.',
       '通过表单、电子邮件、电话及WhatsApp的往来沟通记录。',
       '양식, 이메일, 전화 및 WhatsApp을 통한 소통 내역.',
       'Переписка через форму, электронную почту, телефон и WhatsApp.'),
    _t('Données techniques de navigation.', 'Technical browsing data.',
       'Datos técnicos de navegación.', 'Dati tecnici di navigazione.', 'Technische Navigationsdaten.',
       'المعطيات التقنية للتصفح.', '浏览相关的技术数据。', '기술적 탐색 정보.',
       'Технические данные о навигации.'),
    _t('Identifiants de cookies et interactions publicitaires lorsque autorisés.',
       'Cookie identifiers and advertising interactions, when authorised.',
       'Identificadores de cookies e interacciones publicitarias cuando se autoricen.',
       'Identificativi dei cookie e interazioni pubblicitarie quando autorizzati.',
       'Cookie-Kennungen und Werbeinteraktionen, sofern zugelassen.',
       'معرِّفات ملفات تعريف الارتباط والتفاعلات الإعلانية عند السماح بها.',
       '经授权情况下的Cookie标识符及广告互动数据。', '허용된 경우 쿠키 식별자 및 광고 상호작용 정보.',
       'Идентификаторы cookie и взаимодействие с рекламой, при наличии согласия.'),
]
P3_NOTE = _t(
    "Les champs nécessaires à la réservation sont distingués des champs facultatifs. Le refus des "
    "communications commerciales n'empêche jamais une réservation.",
    "Fields required for booking are distinguished from optional fields. Declining marketing "
    "communications never prevents a booking.",
    "Los campos necesarios para la reserva se distinguen de los campos facultativos. La negativa a "
    "recibir comunicaciones comerciales nunca impide una reserva.",
    "I campi necessari per la prenotazione sono distinti dai campi facoltativi. Il rifiuto delle "
    "comunicazioni commerciali non impedisce mai una prenotazione.",
    "Für die Buchung erforderliche Felder werden von optionalen Feldern unterschieden. Die Ablehnung "
    "kommerzieller Mitteilungen verhindert niemals eine Buchung.",
    "تُميَّز الحقول اللازمة للحجز عن الحقول الاختيارية. ولا يحول رفض التواصل التجاري أبدًا دون "
    "إتمام الحجز.",
    "预订所需的必填项与选填项将予以区分。拒绝接收商业推广信息绝不会影响预订的进行。",
    "예약에 필요한 필수 항목과 선택 항목은 구분되어 있습니다. 마케팅 수신 거부는 예약에 어떠한 영향도 "
    "주지 않습니다.",
    "Поля, необходимые для бронирования, отличаются от необязательных полей. Отказ от получения "
    "рекламных сообщений никогда не препятствует бронированию.")

# ------------------------------------------------------------------ 7.4 finalités
P4_H = _t('Finalités', 'Purposes', 'Finalidades', 'Finalità', 'Zwecke', 'الأغراض', '处理目的',
          '처리 목적', 'Цели обработки')
P4_INTRO = _t('Vos données peuvent être utilisées pour :', 'Your data may be used to:',
               'Sus datos pueden utilizarse para:', 'I suoi dati possono essere utilizzati per:',
               'Ihre Daten können verwendet werden, um:', 'يمكن استخدام معطياتكم من أجل:',
               '您的数据可能用于以下目的：', '귀하의 정보는 다음 목적으로 활용될 수 있습니다:',
               'Ваши данные могут использоваться для:')
P4_ITEMS = [
    _t('Répondre aux demandes de renseignements et de devis.',
       'Responding to enquiries and quote requests.',
       'Responder a las solicitudes de información y presupuestos.',
       'Rispondere alle richieste di informazioni e preventivi.',
       'Beantwortung von Anfragen und Angebotsersuchen.', 'الرد على طلبات الاستفسار وعروض الأسعار.',
       '回复咨询及报价请求。', '문의 및 견적 요청에 응답.', 'Ответы на запросы информации и расчётов.'),
    _t('Gérer les réservations.', 'Managing bookings.', 'Gestionar las reservas.',
       'Gestire le prenotazioni.', 'Verwaltung von Buchungen.', 'إدارة الحجوزات.',
       '管理预订事宜。', '예약 관리.', 'Управление бронированиями.'),
    _t('Organiser les séjours et les prestations.', 'Organising stays and services.',
       'Organizar las estancias y las prestaciones.', 'Organizzare i soggiorni e le prestazioni.',
       'Organisation von Aufenthalten und Leistungen.', 'تنظيم الإقامات والخدمات.',
       '安排入住及各项服务。', '숙박 및 서비스 운영.', 'Организация пребывания и услуг.'),
    _t('Assurer la facturation et les obligations administratives.',
       'Ensuring billing and administrative obligations.',
       'Garantizar la facturación y las obligaciones administrativas.',
       'Garantire la fatturazione e gli obblighi amministrativi.',
       'Sicherstellung der Rechnungsstellung und behördlicher Pflichten.',
       'ضمان الفوترة والالتزامات الإدارية.', '确保账单开具及行政合规事宜。', '청구 및 행정 의무 이행.',
       'Обеспечение выставления счетов и административных обязательств.'),
    _t('Maintenir la sécurité du site.', "Maintaining the site's security.",
       'Mantener la seguridad del sitio.', 'Mantenere la sicurezza del sito.',
       'Aufrechterhaltung der Sicherheit der Website.', 'الحفاظ على أمن الموقع.',
       '维护网站安全。', '사이트 보안 유지.', 'Обеспечение безопасности сайта.'),
    _t('Gérer les éventuelles réclamations.', 'Handling any complaints.',
       'Gestionar las eventuales reclamaciones.', 'Gestire eventuali reclami.',
       'Bearbeitung etwaiger Beschwerden.', 'معالجة الشكاوى المحتملة.', '处理可能产生的投诉。',
       '불만 사항 처리.', 'Рассмотрение возможных претензий.'),
    _t('Envoyer la newsletter, avec votre consentement.',
       'Sending the newsletter, with your consent.', 'Enviar el boletín, con su consentimiento.',
       'Inviare la newsletter, con il suo consenso.',
       'Versand des Newsletters, mit Ihrer Einwilligung.',
       'إرسال النشرة الإخبارية، بموافقتكم.', '在您同意的情况下发送电子通讯。',
       '동의하신 경우 뉴스레터 발송.', 'Рассылка информационного бюллетеня с вашего согласия.'),
    _t("Mesurer l'audience, avec votre consentement.", 'Measuring audience, with your consent.',
       'Medir la audiencia, con su consentimiento.', "Misurare l'audience, con il suo consenso.",
       'Reichweitenmessung, mit Ihrer Einwilligung.', 'قياس حركة الزوار، بموافقتكم.',
       '在您同意的情况下进行访问量统计分析。', '동의하신 경우 방문자 통계 측정.',
       'Измерение посещаемости с вашего согласия.'),
    _t('Mesurer les campagnes publicitaires, avec votre consentement.',
       'Measuring advertising campaigns, with your consent.',
       'Medir las campañas publicitarias, con su consentimiento.',
       'Misurare le campagne pubblicitarie, con il suo consenso.',
       'Messung von Werbekampagnen, mit Ihrer Einwilligung.',
       'قياس الحملات الإعلانية، بموافقتكم.', '在您同意的情况下评估广告投放效果。',
       '동의하신 경우 광고 캠페인 측정.',
       'Измерение эффективности рекламных кампаний с вашего согласия.'),
]

# ------------------------------------------------------------------ 7.5 prestataires
P5_H = _t('Prestataires', 'Service providers', 'Proveedores', 'Fornitori di servizi', 'Dienstleister',
          'مقدمو الخدمات', '服务提供方', '서비스 제공업체', 'Поставщики услуг')
P5_INTRO = _t(
    "Selon leur rôle, les prestataires suivants sont utilisés ou prévus. Les services déjà "
    "effectivement utilisés sont distingués de ceux dont l'intégration est seulement prévue.",
    "Depending on their role, the following providers are used or planned. Services already "
    "actually in use are distinguished from those whose integration is only planned.",
    "Según su función, se utilizan o están previstos los siguientes proveedores. Los servicios ya "
    "efectivamente utilizados se distinguen de aquellos cuya integración solo está prevista.",
    "A seconda del loro ruolo, vengono utilizzati o previsti i seguenti fornitori. I servizi già "
    "effettivamente utilizzati sono distinti da quelli la cui integrazione è solo prevista.",
    "Je nach Funktion werden folgende Dienstleister genutzt oder sind dafür vorgesehen. Bereits "
    "tatsächlich genutzte Dienste werden von solchen unterschieden, deren Einbindung erst geplant "
    "ist.",
    "تُستخدم أو يُزمع استخدام مقدمي الخدمات التاليين حسب دورهم. وتُميَّز الخدمات المُستخدمة فعليًا "
    "بالفعل عن تلك التي لا يزال دمجها في طور التخطيط فقط.",
    "根据各自职能，以下服务提供方目前已投入使用或计划接入。已实际投入使用的服务将与仅处于计划接入阶段的"
    "服务加以区分。",
    "역할에 따라 다음 제공업체가 사용되거나 도입이 예정되어 있습니다. 실제로 이미 사용 중인 서비스와 "
    "도입이 예정된 서비스는 구분하여 안내합니다.",
    "В зависимости от роли используются или планируются следующие поставщики услуг. Уже "
    "фактически используемые сервисы отличаются от тех, интеграция которых только "
    "планируется.")
P5_ITEMS = [
    ('active', _t('Gmail', 'Gmail', 'Gmail', 'Gmail', 'Gmail', 'Gmail', 'Gmail', 'Gmail', 'Gmail'),
     _t('messagerie actuelle.', 'current mailbox.', 'mensajería actual.', 'posta elettronica attuale.',
        'derzeitiges E-Mail-Postfach.', 'المراسلة الحالية.', '当前使用的邮箱服务。',
        '현재 사용 중인 이메일.', 'текущая почта.')),
    ('active', _t('HotelRunner', 'HotelRunner', 'HotelRunner', 'HotelRunner', 'HotelRunner',
                   'HotelRunner', 'HotelRunner', 'HotelRunner', 'HotelRunner'),
     _t('moteur de réservation, PMS et Channel Manager.',
        'booking engine, PMS and Channel Manager.',
        'motor de reservas, PMS y Channel Manager.',
        'motore di prenotazione, PMS e Channel Manager.',
        'Buchungsmaschine, PMS und Channel Manager.',
        'محرك الحجز ونظام إدارة الممتلكات (PMS) ومدير القنوات (Channel Manager).',
        '预订引擎、PMS系统及渠道管理系统（Channel Manager）。',
        '예약 엔진, PMS 및 채널 매니저.',
        'система бронирования, PMS и канальный менеджер.')),
    ('planned', _t('Cloudflare Turnstile', 'Cloudflare Turnstile', 'Cloudflare Turnstile', 'Cloudflare Turnstile', 'Cloudflare Turnstile', 'Cloudflare Turnstile', 'Cloudflare Turnstile', 'Cloudflare Turnstile', 'Cloudflare Turnstile'),
     _t('protection des formulaires contre les soumissions automatisées (prévue, pas encore en service).',
       'protection of forms against automated submissions (planned, not yet in service).',
       'protección de los formularios contra envíos automatizados (prevista, aún no está en servicio).',
       'protezione dei moduli contro gli invii automatizzati (prevista, non ancora in servizio).',
       'Schutz der Formulare vor automatisierten Übermittlungen (geplant, noch nicht in Betrieb).',
       'حماية الاستمارات من عمليات الإرسال الآلية (مُزمَعة، لم تدخل الخدمة بعد).',
       '保护表单免受自动化提交（计划接入，尚未启用）。',
       '양식 자동 제출 방지 보호(도입 예정, 아직 운영 전).',
       'защита форм от автоматизированных отправок (планируется, ещё не подключена).')),
    ('planned', _t('OVHcloud', 'OVHcloud', 'OVHcloud', 'OVHcloud', 'OVHcloud', 'OVHcloud',
                    'OVHcloud', 'OVHcloud', 'OVHcloud'),
     _t('hébergement et messagerie professionnelle (prévus).',
        'hosting and professional mailbox (planned).',
        'alojamiento y mensajería profesional (previstos).',
        'hosting e posta elettronica professionale (previsti).',
        'Hosting und professionelles E-Mail-Postfach (geplant).',
        'الاستضافة والمراسلة الاحترافية (مُزمَعتان).', '网站托管及企业邮箱服务（计划接入）。',
        '호스팅 및 비즈니스 이메일(도입 예정).', 'хостинг и корпоративная почта (планируется).')),
    ('planned', _t('Google Analytics 4', 'Google Analytics 4', 'Google Analytics 4',
                    'Google Analytics 4', 'Google Analytics 4', 'Google Analytics 4',
                    'Google Analytics 4', 'Google Analytics 4', 'Google Analytics 4'),
     _t('statistiques de fréquentation (prévu, avec consentement).',
        'audience statistics (planned, with consent).',
        'estadísticas de audiencia (previsto, con consentimiento).',
        'statistiche di frequentazione (previsto, con consenso).',
        'Besucherstatistiken (geplant, mit Einwilligung).',
        'إحصاءات الزيارات (مُزمَعة، بموافقة المستخدم).', '访问统计数据（计划接入，须经用户同意）。',
        '방문 통계(도입 예정, 동의 필요).', 'статистика посещаемости (планируется, с согласия).')),
    ('planned', _t('Google Ads', 'Google Ads', 'Google Ads', 'Google Ads', 'Google Ads',
                    'Google Ads', 'Google Ads', 'Google Ads', 'Google Ads'),
     _t('mesure publicitaire (prévu, avec consentement).',
        'advertising measurement (planned, with consent).',
        'medición publicitaria (previsto, con consentimiento).',
        'misurazione pubblicitaria (previsto, con consenso).',
        'Werbemessung (geplant, mit Einwilligung).',
        'قياس الفعالية الإعلانية (مُزمَع، بموافقة المستخدم).', '广告效果评估（计划接入，须经用户同意）。',
        '광고 측정(도입 예정, 동의 필요).',
        'измерение эффективности рекламы (планируется, с согласия).')),
    ('planned', _t('Meta Pixel', 'Meta Pixel', 'Meta Pixel', 'Meta Pixel', 'Meta Pixel',
                    'Meta Pixel', 'Meta Pixel', 'Meta Pixel', 'Meta Pixel'),
     _t('mesure des campagnes Facebook et Instagram (prévu, avec consentement).',
        'measurement of Facebook and Instagram campaigns (planned, with consent).',
        'medición de las campañas de Facebook e Instagram (previsto, con consentimiento).',
        'misurazione delle campagne Facebook e Instagram (previsto, con consenso).',
        'Messung von Facebook- und Instagram-Kampagnen (geplant, mit Einwilligung).',
        'قياس فعالية حملات فيسبوك وإنستغرام (مُزمَع، بموافقة المستخدم).',
        'Facebook及Instagram广告投放效果评估（计划接入，须经用户同意）。',
        'Facebook 및 Instagram 캠페인 측정(도입 예정, 동의 필요).',
        'измерение эффективности кампаний Facebook и Instagram (планируется, с согласия).')),
    ('planned', _t('WhatsApp Business', 'WhatsApp Business', 'WhatsApp Business',
                    'WhatsApp Business', 'WhatsApp Business', 'WhatsApp Business',
                    'WhatsApp Business', 'WhatsApp Business', 'WhatsApp Business'),
     _t('échanges avec les voyageurs (prévu).', 'exchanges with travellers (planned).',
        'intercambios con los viajeros (previsto).', 'scambi con gli ospiti (previsto).',
        'Kommunikation mit Reisenden (geplant).', 'المراسلات مع المسافرين (مُزمَعة).',
        '与旅客的沟通往来（计划接入）。', '여행자와의 소통(도입 예정).',
        'переписка с путешественниками (планируется).')),
    ('planned', _t('Brevo', 'Brevo', 'Brevo', 'Brevo', 'Brevo', 'Brevo', 'Brevo', 'Brevo', 'Brevo'),
     _t('envoi de la newsletter (prévu).', 'sending the newsletter (planned).',
        'envío del boletín (previsto).', 'invio della newsletter (previsto).',
        'Versand des Newsletters (geplant).', 'إرسال النشرة الإخبارية (مُزمَع).',
        '电子通讯发送服务（计划接入）。', '뉴스레터 발송(도입 예정).',
        'рассылка информационного бюллетеня (планируется).')),
]
P5_ACTIVE_LABEL = _t('Déjà utilisé', 'Currently in use', 'Ya utilizado', 'Già utilizzato',
                      'Bereits im Einsatz', 'مستخدَم حاليًا', '现已使用', '현재 사용 중',
                      'Уже используется')
P5_PLANNED_LABEL = _t('Intégration prévue', 'Integration planned', 'Integración prevista',
                       'Integrazione prevista', 'Integration geplant', 'دمج مُزمَع',
                       '计划接入', '도입 예정', 'Интеграция планируется')

# ------------------------------------------------------------------ 7.6 hotelrunner
P6_H = _t('HotelRunner', 'HotelRunner', 'HotelRunner', 'HotelRunner', 'HotelRunner',
          'HotelRunner', 'HotelRunner', 'HotelRunner', 'HotelRunner')
P6_P = [
    _t('HotelRunner est le moteur de réservation, le PMS et le Channel Manager du riad : il centralise les réservations reçues directement et celles transmises par les plateformes partenaires (agences, OTA).',
       "HotelRunner is the riad's booking engine, PMS and Channel Manager: it centralises bookings received directly and those transmitted by partner platforms (agencies, OTAs).",
       'HotelRunner es el motor de reservas, el PMS y el Channel Manager del riad: centraliza las reservas recibidas directamente y las transmitidas por las plataformas asociadas (agencias, OTA).',
       'HotelRunner è il motore di prenotazione, il PMS e il Channel Manager del riad: centralizza le prenotazioni ricevute direttamente e quelle trasmesse dalle piattaforme partner (agenzie, OTA).',
       'HotelRunner ist die Buchungsmaschine, das PMS und der Channel Manager des Riads: Es bündelt direkt eingehende Buchungen sowie jene, die von Partnerplattformen (Agenturen, OTAs) übermittelt werden.',
       'منصة HotelRunner هي محرك الحجز ونظام إدارة الممتلكات ومدير القنوات الخاص بالرياض: فهي تجمع الحجوزات الواردة مباشرة وتلك المُحالة من المنصات الشريكة (الوكالات، مواقع الحجز).',
       'HotelRunner是riad的预订引擎、PMS系统及渠道管理系统：它集中管理直接收到的预订以及由合作平台（代理商、OTA）转发的预订。',
       'HotelRunner는 리아드의 예약 엔진, PMS 및 채널 매니저로서 직접 접수된 예약과 제휴 플랫폼(여행사, OTA)을 통해 전달된 예약을 통합 관리합니다.',
       'HotelRunner — это система бронирования, PMS и канальный менеджер риада: она централизует бронирования, полученные напрямую, и бронирования, переданные партнёрскими платформами (агентствами, OTA).'),
    _t("Les plateformes partenaires peuvent, dans le cadre de l'exécution de la réservation, transmettre à leur tour certaines données au riad (coordonnées du voyageur, dates, montant). Le riad traite ces données uniquement pour honorer le séjour réservé.",
       'As part of fulfilling the booking, partner platforms may in turn transmit certain data to the riad (traveller contact details, dates, amount). The riad processes this data solely to honour the booked stay.',
       'En el marco de la ejecución de la reserva, las plataformas asociadas pueden a su vez transmitir ciertos datos al riad (datos de contacto del viajero, fechas, importe). El riad trata estos datos únicamente para honrar la estancia reservada.',
       "Nell'ambito dell'esecuzione della prenotazione, le piattaforme partner possono a loro volta trasmettere alcuni dati al riad (recapiti del viaggiatore, date, importo). Il riad tratta questi dati unicamente per onorare il soggiorno prenotato.",
       'Im Rahmen der Abwicklung der Buchung können die Partnerplattformen ihrerseits bestimmte Daten an das Riad übermitteln (Kontaktdaten des Reisenden, Daten, Betrag). Das Riad verarbeitet diese Daten ausschließlich, um den gebuchten Aufenthalt zu gewährleisten.',
       'في إطار تنفيذ الحجز، قد تقوم المنصات الشريكة بدورها بإحالة بعض البيانات إلى الرياض (بيانات التواصل الخاصة بالمسافر، التواريخ، المبلغ). ولا يعالج الرياض هذه البيانات إلا من أجل ضمان تنفيذ الإقامة المحجوزة.',
       '在执行预订的过程中，合作平台可能会向riad转发部分数据（旅客联系方式、日期、金额）。riad仅出于履行已预订住宿的目的处理这些数据。',
       '예약 이행 과정에서 제휴 플랫폼이 리아드에 일부 데이터(여행자 연락처, 날짜, 금액)를 전달할 수 있습니다. 리아드는 이 데이터를 예약된 숙박을 이행하는 목적으로만 처리합니다.',
       'В рамках исполнения бронирования партнёрские платформы могут, в свою очередь, передавать риаду некоторые данные (контактные данные путешественника, даты, сумма). Риад обрабатывает эти данные исключительно для выполнения забронированного проживания.'),
]

# ------------------------------------------------------------------ 7.7 newsletter
P7_H = _t('Newsletter « The Fez Journal »', 'Newsletter "The Fez Journal"',
          'Boletín «The Fez Journal»', 'Newsletter «The Fez Journal»',
          'Newsletter „The Fez Journal"', 'النشرة الإخبارية «The Fez Journal»',
          '《The Fez Journal》电子通讯', '뉴스레터 "The Fez Journal"',
          'Информационный бюллетень «The Fez Journal»')
P7_P = [
    _t("L'inscription à la newsletter « The Fez Journal » est volontaire et distincte de toute réservation : refuser la newsletter n'empêche jamais de réserver un séjour.",
       'Signing up for "The Fez Journal" newsletter is voluntary and separate from any booking: declining the newsletter never prevents booking a stay.',
       'La inscripción al boletín «The Fez Journal» es voluntaria y distinta de cualquier reserva: rechazar el boletín nunca impide reservar una estancia.',
       "L'iscrizione alla newsletter «The Fez Journal» è volontaria e distinta da qualsiasi prenotazione: rifiutare la newsletter non impedisce mai di prenotare un soggiorno.",
       'Die Anmeldung zum Newsletter „The Fez Journal“ ist freiwillig und von jeder Buchung getrennt: Das Ablehnen des Newsletters verhindert niemals die Buchung eines Aufenthalts.',
       'الاشتراك في النشرة الإخبارية «The Fez Journal» اختياري ومنفصل عن أي حجز: ورفضه لا يمنع أبدًا من حجز الإقامة.',
       '订阅《The Fez Journal》电子通讯完全自愿，且与任何预订无关：不订阅绝不会妨碍预订入住。',
       '"The Fez Journal" 뉴스레터 구독은 자발적이며 예약과는 별개입니다. 수신을 거부해도 숙박 예약에는 영향이 없습니다.',
       'Подписка на бюллетень «The Fez Journal» добровольна и не связана с бронированием: отказ от неё никогда не препятствует бронированию.'),
    _t("Le service d'inscription n'est pas encore en service : tant qu'il n'est pas activé, aucune adresse saisie n'est enregistrée ni inscrite.",
       'The sign-up service is not yet in service: until it is activated, no address entered is stored or subscribed.',
       'El servicio de inscripción aún no está en funcionamiento: mientras no se active, ninguna dirección introducida se guarda ni se inscribe.',
       'Il servizio di iscrizione non è ancora attivo: finché non sarà attivato, nessun indirizzo inserito viene salvato o iscritto.',
       'Der Anmeldedienst ist noch nicht in Betrieb: Bis zu seiner Aktivierung wird keine eingegebene Adresse gespeichert oder angemeldet.',
       'خدمة الاشتراك لم تدخل الخدمة بعد: وإلى حين تفعيلها، لا يُحفَظ أي عنوان مُدخَل ولا يُسجَّل.',
       '订阅服务尚未启用：在启用之前，您输入的任何邮箱地址都不会被保存或订阅。',
       '구독 서비스는 아직 운영 전입니다. 활성화되기 전까지 입력한 이메일 주소는 저장되거나 등록되지 않습니다.',
       'Сервис подписки пока не работает: до его подключения введённые адреса не сохраняются и не добавляются в рассылку.'),
    _t("À son ouverture, une confirmation en deux étapes (double opt-in) sera requise : un courriel de confirmation sera envoyé après l'inscription, et seule la confirmation du destinataire activera l'abonnement.",
       "Once it opens, a two-step confirmation (double opt-in) will be required: a confirmation email will be sent after sign-up, and only the recipient's confirmation will activate the subscription.",
       'Cuando se abra, se exigirá una confirmación en dos pasos (doble opt-in): se enviará un correo de confirmación tras la inscripción, y solo la confirmación del destinatario activará la suscripción.',
       "All'apertura sarà richiesta una doppia conferma (double opt-in): dopo l'iscrizione verrà inviata un'email di conferma, e solo la conferma del destinatario attiverà l'abbonamento.",
       'Nach der Freischaltung ist eine zweistufige Bestätigung (Double-Opt-in) erforderlich: Nach der Anmeldung wird eine Bestätigungs-E-Mail versendet, und erst die Bestätigung durch den Empfänger aktiviert das Abonnement.',
       'عند فتح الخدمة سيُشترط تأكيد على مرحلتين (double opt-in): يُرسَل بريد تأكيد بعد التسجيل، ولا يُفعَّل الاشتراك إلا بتأكيد المستلم.',
       '服务开放后将实行双重确认（double opt-in）：订阅后会发送确认邮件，只有收件人确认后订阅才生效。',
       '서비스가 시작되면 이중 확인(더블 옵트인)이 필요합니다. 가입 후 확인 이메일이 발송되며, 수신자가 확인해야 구독이 활성화됩니다.',
       'После запуска потребуется двойное подтверждение (double opt-in): после регистрации будет отправлено письмо, и подписка начнёт действовать только после подтверждения получателем.'),
    _t('Un lien de désabonnement figurera dans chaque communication, et aucun client ayant réservé via HotelRunner ne sera inscrit automatiquement à la newsletter.',
       'An unsubscribe link will appear in every communication, and no customer who has booked via HotelRunner will be automatically enrolled in the newsletter.',
       'Cada comunicación incluirá un enlace de baja, y ningún cliente que haya reservado a través de HotelRunner se inscribirá automáticamente en el boletín.',
       'Ogni comunicazione conterrà un link di disiscrizione, e nessun cliente che abbia prenotato tramite HotelRunner sarà iscritto automaticamente alla newsletter.',
       'Jede Mitteilung wird einen Abmeldelink enthalten, und kein Kunde, der über HotelRunner gebucht hat, wird automatisch für den Newsletter angemeldet.',
       'ستتضمّن كل مراسلة رابطًا لإلغاء الاشتراك، ولن يُسجَّل تلقائيًا في النشرة أي عميل حجز عبر HotelRunner.',
       '每封邮件都将附有退订链接，通过HotelRunner预订的客户不会被自动订阅该电子通讯。',
       '모든 메일에는 구독 취소 링크가 포함되며, HotelRunner를 통해 예약한 고객이 자동으로 뉴스레터에 가입되는 일은 없습니다.',
       'В каждом письме будет ссылка для отписки, и ни один клиент, забронировавший через HotelRunner, не будет подписан на рассылку автоматически.'),
]

# ------------------------------------------------------------------ 7.8 destinataires et sécurité
P8_H = _t('Destinataires et sécurité', 'Recipients and security', 'Destinatarios y seguridad',
          'Destinatari e sicurezza', 'Empfänger und Sicherheit', 'المستلمون والأمن',
          '数据接收方与安全保障', '수신자 및 보안', 'Получатели и безопасность')
P8_P = [
    _t("Les données sont accessibles au personnel autorisé du riad et aux prestataires nécessaires à l'exécution du séjour ou du site, dans la limite de ce qui est utile à leur mission.",
       "Data is accessible to the riad's authorised staff and to the providers necessary for the stay or the site to function, limited to what is useful for their role.",
       'Los datos son accesibles al personal autorizado del riad y a los proveedores necesarios para la ejecución de la estancia o del sitio, limitado a lo útil para su función.',
       "I dati sono accessibili al personale autorizzato del riad e ai fornitori necessari per l'esecuzione del soggiorno o del sito, nei limiti di quanto utile alla loro funzione.",
       'Die Daten sind für befugtes Personal des Riads sowie für die für den Aufenthalt oder die Website erforderlichen Dienstleister zugänglich, beschränkt auf das für ihre Aufgabe Nötige.',
       'يمكن للموظفين المخوَّلين بالرياض وللجهات المزودة للخدمات اللازمة لتنفيذ الإقامة أو تشغيل الموقع الاطلاع على البيانات، في حدود ما تستلزمه مهمتهم.',
       '数据可供riad的授权员工及履行住宿或网站运营所需的服务提供方查阅，且仅限于履行其职责所必需的范围。',
       '데이터는 리아드의 권한 있는 직원과 숙박 또는 사이트 운영에 필요한 서비스 제공업체가 그 직무 수행에 필요한 범위 내에서 열람할 수 있습니다.',
       'Доступ к данным имеют уполномоченные сотрудники риада и поставщики услуг, необходимые для организации проживания или функционирования сайта, в пределах, полезных для их задач.'),
    _t('Une communication des données aux autorités compétentes peut intervenir lorsque la loi le prévoit.',
       'Data may be disclosed to the competent authorities where the law so requires.',
       'Puede producirse una comunicación de los datos a las autoridades competentes cuando la ley lo prevea.',
       'Una comunicazione dei dati alle autorità competenti può intervenire quando la legge lo prevede.',
       'Eine Übermittlung der Daten an die zuständigen Behörden kann erfolgen, wenn das Gesetz dies vorsieht.',
       'يمكن أن يتم إبلاغ البيانات إلى السلطات المختصة عندما ينص القانون على ذلك.',
       '在法律有要求的情况下，数据可能会被告知有关主管当局。',
       '법률에서 요구하는 경우 관할 당국에 데이터가 제공될 수 있습니다.',
       'Передача данных компетентным органам может иметь место, когда это предусмотрено законом.'),
    _t("Certains prestataires utilisés ou envisagés peuvent être situés hors du Maroc ; le riad veille à ne recourir qu'à des services répondant à un usage professionnel reconnu, sans pouvoir garantir ici le détail des pays d'hébergement de chaque prestataire.",
       "Some providers used or planned may be located outside Morocco; the riad takes care to use only services with recognised professional use, without being able to guarantee here the exact hosting country of each provider.",
       'Algunos proveedores utilizados o previstos pueden estar ubicados fuera de Marruecos; el riad procura recurrir únicamente a servicios de uso profesional reconocido, sin poder garantizar aquí el detalle de los países de alojamiento de cada proveedor.',
       "Alcuni fornitori utilizzati o previsti possono trovarsi al di fuori del Marocco; il riad si impegna a ricorrere solo a servizi di uso professionale riconosciuto, senza poter garantire qui il dettaglio dei paesi di hosting di ciascun fornitore.",
       'Einige genutzte oder geplante Dienstleister können sich außerhalb Marokkos befinden; das Riad achtet darauf, nur Dienste mit anerkannter beruflicher Nutzung einzusetzen, kann hier jedoch nicht im Detail das Hosting-Land jedes Anbieters garantieren.',
       'قد يكون بعض مقدمي الخدمات المستخدمين أو المُزمَع استخدامهم موجودين خارج المغرب؛ ويحرص الرياض على عدم اللجوء إلا إلى خدمات ذات استخدام مهني معترف به، دون أن يتسنى له هنا ضمان تفاصيل بلدان الاستضافة الخاصة بكل مزود.',
       '部分已使用或计划使用的服务提供方可能位于摩洛哥境外；riad将确保仅使用具有公认专业用途的服务，但在此无法就每个服务提供方的具体托管所在国作出保证。',
       '사용 중이거나 도입을 검토 중인 일부 제공업체는 모로코 외부에 위치할 수 있습니다. 리아드는 공인된 전문적 용도로 사용되는 서비스만 이용하도록 유의하나, 각 제공업체의 정확한 데이터 호스팅 국가를 여기서 보장할 수는 없습니다.',
       'Некоторые используемые или планируемые поставщики услуг могут находиться за пределами Марокко; риад следит за тем, чтобы прибегать только к услугам с признанным профессиональным использованием, не имея возможности гарантировать здесь точную страну хостинга каждого поставщика.'),
    _t("Le riad applique un principe de minimisation des données et des accès, et ne collecte jamais de numéro de carte bancaire complet ni de cryptogramme visuel par un canal non sécurisé.",
       'The riad applies a principle of data and access minimisation, and never collects a full card number or security code through an unsecured channel.',
       'El riad aplica un principio de minimización de los datos y de los accesos, y nunca recopila un número de tarjeta bancaria completo ni un código de seguridad por un canal no seguro.',
       "Il riad applica un principio di minimizzazione dei dati e degli accessi, e non raccoglie mai un numero di carta bancaria completo né un codice di sicurezza tramite un canale non protetto.",
       'Das Riad wendet den Grundsatz der Daten- und Zugriffsminimierung an und erfasst niemals eine vollständige Kartennummer oder einen Sicherheitscode über einen ungesicherten Kanal.',
       'يطبق الرياض مبدأ تقليل البيانات والصلاحيات، ولا يجمع أبدًا رقم بطاقة مصرفية كاملًا أو رمز الأمان عبر قناة غير آمنة.',
       'riad遵循数据与访问最小化原则，绝不通过非安全渠道收集完整的银行卡号或安全验证码。',
       '리아드는 데이터 및 접근 권한 최소화 원칙을 적용하며, 보안되지 않은 경로로 전체 카드 번호나 보안 코드를 수집하는 일은 결코 없습니다.',
       'Риад применяет принцип минимизации данных и доступа и никогда не собирает полный номер банковской карты или код безопасности по незащищённому каналу.'),
    _t("Les formulaires sont protégés contre les envois automatisés ou répétés par des contrôles effectués sur le serveur ; à cette seule fin, des empreintes techniques (adresse IP, contenu de la demande) et l'heure des envois sont conservées temporairement, en principe pas plus de 24 heures.",
       'The forms are protected against automated or repeated submissions by checks performed on the server; for this purpose only, technical fingerprints (IP address, content of the request) and the time of submissions are kept temporarily, in principle for no more than 24 hours.',
       'Los formularios están protegidos contra envíos automatizados o repetidos mediante controles realizados en el servidor; con este único fin, se conservan temporalmente, en principio durante un máximo de 24 horas, huellas técnicas (dirección IP, contenido de la solicitud) y la hora de los envíos.',
       "I moduli sono protetti dagli invii automatizzati o ripetuti tramite controlli effettuati sul server; a questo solo scopo, impronte tecniche (indirizzo IP, contenuto della richiesta) e l'ora degli invii sono conservate temporaneamente, in linea di principio non oltre 24 ore.",
       'Die Formulare sind durch serverseitige Prüfungen vor automatisierten oder wiederholten Übermittlungen geschützt; ausschließlich zu diesem Zweck werden technische Fingerabdrücke (IP-Adresse, Inhalt der Anfrage) und der Zeitpunkt der Übermittlungen vorübergehend gespeichert, in der Regel höchstens 24 Stunden.',
       'تُحمى الاستمارات من الإرسال الآلي أو المتكرر عبر فحوص تُجرى على الخادم؛ ولهذا الغرض وحده تُحفَظ مؤقتًا بصمات تقنية (عنوان IP ومحتوى الطلب) ووقت الإرسال، لمدة لا تتجاوز مبدئيًا 24 ساعة.',
       '表单通过服务器端检查防止自动或重复提交；仅为此目的，技术特征值（IP地址、请求内容）和提交时间会被临时保存，原则上不超过24小时。',
       '양식은 서버에서 수행하는 검사를 통해 자동 제출이나 중복 제출로부터 보호됩니다. 이 목적에 한해 기술적 식별값(IP 주소, 문의 내용)과 전송 시각이 임시로 보관되며, 원칙적으로 24시간을 넘지 않습니다.',
       'Формы защищены от автоматических и повторных отправок проверками на сервере; исключительно для этой цели временно, как правило не более 24 часов, хранятся технические отпечатки (IP-адрес, содержание запроса) и время отправки.'),
]

# ------------------------------------------------------------------ 7.9 enfants et informations particulières
P9_H = _t('Enfants et informations particulières', 'Children and special information',
          'Niños e información particular', 'Bambini e informazioni particolari',
          'Kinder und besondere Angaben', 'الأطفال والمعلومات الخاصة',
          '儿童及特殊信息', '아동 및 특수 정보', 'Дети и особая информация')
P9_P = [
    _t("Les données concernant les enfants accompagnant un voyageur ne sont utilisées que dans la mesure nécessaire à l'organisation de la réservation et du séjour (tarification, capacité d'accueil, confort).",
       "Data concerning children accompanying a traveller is used only to the extent necessary to organise the booking and the stay (pricing, accommodation capacity, comfort).",
       'Los datos relativos a los niños que acompañan a un viajero solo se utilizan en la medida necesaria para la organización de la reserva y de la estancia (tarificación, capacidad de alojamiento, confort).',
       "I dati relativi ai bambini che accompagnano un viaggiatore sono utilizzati solo nella misura necessaria all'organizzazione della prenotazione e del soggiorno (tariffazione, capacità di accoglienza, comfort).",
       'Daten über Kinder, die einen Reisenden begleiten, werden nur in dem Umfang verwendet, der für die Organisation der Buchung und des Aufenthalts erforderlich ist (Tarifierung, Aufnahmekapazität, Komfort).',
       'لا تُستخدم البيانات المتعلقة بالأطفال المرافقين للمسافر إلا بالقدر اللازم لتنظيم الحجز والإقامة (التسعير، سعة الاستقبال، الراحة).',
       '涉及陪同旅客出行的儿童的数据，仅在组织预订及住宿安排（定价、接待容量、舒适度）所必需的范围内使用。',
       '여행자를 동반하는 자녀와 관련된 데이터는 예약 및 숙박 준비(요금 산정, 수용 인원, 편안함)에 필요한 범위 내에서만 사용됩니다.',
       'Данные о детях, сопровождающих путешественника, используются только в той мере, в какой это необходимо для организации бронирования и проживания (тарификация, вместимость, комфорт).'),
    _t("Les informations relatives aux allergies ou précautions particulières, lorsqu'elles sont communiquées, ne sont utilisées que pour adapter les prestations (restauration, activités) et ne font l'objet d'aucune exploitation publicitaire.",
       'Information about allergies or special precautions, when provided, is used only to adapt the services (catering, activities) and is never used for advertising purposes.',
       'La información relativa a alergias o precauciones particulares, cuando se comunica, solo se utiliza para adaptar las prestaciones (restauración, actividades) y no es objeto de ninguna explotación publicitaria.',
       "Le informazioni relative ad allergie o precauzioni particolari, quando comunicate, sono utilizzate solo per adattare le prestazioni (ristorazione, attività) e non sono oggetto di alcuno sfruttamento pubblicitario.",
       'Angaben zu Allergien oder besonderen Vorsichtsmaßnahmen, sofern mitgeteilt, werden ausschließlich zur Anpassung der Leistungen (Verpflegung, Aktivitäten) verwendet und niemals werblich genutzt.',
       'لا تُستخدم المعلومات المتعلقة بالحساسية أو الاحتياطات الخاصة، عند الإفصاح عنها، إلا من أجل تكييف الخدمات (المطعم، الأنشطة)، ولا تخضع لأي استغلال إعلاني.',
       '涉及过敏或特殊注意事项的信息（如有提供），仅用于调整相关服务（餐饮、活动），绝不用于任何广告用途。',
       '알레르기 또는 특별 주의사항에 관한 정보는 제공되는 경우 서비스(식사, 액티비티) 조정 목적으로만 사용되며, 어떠한 광고 목적으로도 활용되지 않습니다.',
       'Сведения об аллергии или особых мерах предосторожности, если они сообщаются, используются исключительно для адаптации услуг (питание, мероприятия) и никогда не используются в рекламных целях.'),
]

# ------------------------------------------------------------------ 7.10 conservation
P10_H = _t('Conservation', 'Retention', 'Conservación', 'Conservazione', 'Aufbewahrung',
           'مدة الاحتفاظ', '数据保存期限', '보관 기간', 'Хранение')
P10_INTRO = _t(
    "À titre indicatif, les durées de conservation envisagées sont les suivantes ; elles seront ajustées et confirmées lors de la configuration effective des outils, et ne reflètent donc pas des pratiques déjà appliquées à ce jour.",
    'For indicative purposes, the retention periods envisaged are as follows; they will be adjusted and confirmed when the tools are actually configured, and therefore do not reflect practices already applied to date.',
    'A título indicativo, los plazos de conservación previstos son los siguientes; se ajustarán y confirmarán durante la configuración efectiva de las herramientas, por lo que no reflejan prácticas ya aplicadas hasta la fecha.',
    'A titolo indicativo, le durate di conservazione previste sono le seguenti; saranno adeguate e confermate al momento della configurazione effettiva degli strumenti, e pertanto non riflettono pratiche già applicate ad oggi.',
    'Zur Orientierung gelten folgende vorgesehene Aufbewahrungsfristen; sie werden bei der tatsächlichen Konfiguration der Tools angepasst und bestätigt und spiegeln daher keine bereits heute angewandten Praktiken wider.',
    'على سبيل الإشارة، فإن مدد الاحتفاظ المُزمَعة هي كالتالي؛ وستُعدَّل وتُؤكَّد عند الإعداد الفعلي للأدوات، وبالتالي فهي لا تعكس ممارسات مُطبَّقة فعليًا حتى تاريخه.',
    '以下为拟定的数据保存期限，仅供参考；具体期限将在相关工具实际配置完成后予以调整并确认，因此并不代表截至目前已施行的做法。',
    '다음은 예시적인 보관 기간이며, 실제 도구 설정 시 조정 및 확정될 예정이므로 현재까지 이미 적용되고 있는 방식을 의미하지는 않습니다.',
    'В справочных целях предусмотренные сроки хранения указаны ниже; они будут скорректированы и подтверждены при фактической настройке инструментов и, следовательно, не отражают практику, уже применяемую на сегодняшний день.')
P10_ITEMS = [
    _t('Demandes sans réservation : 12 mois.', 'Inquiries without booking: 12 months.',
       'Solicitudes sin reserva: 12 meses.', 'Richieste senza prenotazione: 12 mesi.',
       'Anfragen ohne Buchung: 12 Monate.', 'الطلبات بدون حجز: 12 شهرًا.',
       '未产生预订的咨询请求：12个月。', '예약으로 이어지지 않은 문의: 12개월.',
       'Запросы без бронирования: 12 месяцев.'),
    _t('Devis non acceptés : 12 mois.', 'Unaccepted quotes: 12 months.',
       'Presupuestos no aceptados: 12 meses.', 'Preventivi non accettati: 12 mesi.',
       'Nicht angenommene Angebote: 12 Monate.', 'العروض غير المقبولة: 12 شهرًا.',
       '未被接受的报价单：12个月。', '수락되지 않은 견적: 12개월.',
       'Непринятые коммерческие предложения: 12 месяцев.'),
    _t('Historique commercial des clients : 3 ans.', 'Customers\' commercial history: 3 years.',
       'Historial comercial de los clientes: 3 años.', 'Storico commerciale dei clienti: 3 anni.',
       'Geschäftlicher Verlauf der Kunden: 3 Jahre.', 'السجل التجاري للعملاء: 3 سنوات.',
       '客户的商业往来记录：3年。', '고객의 상거래 이력: 3년.',
       'Коммерческая история клиентов: 3 года.'),
    _t('Pièces comptables : durées légales applicables.', 'Accounting records: applicable legal periods.',
       'Documentos contables: plazos legales aplicables.', 'Documenti contabili: durate legali applicabili.',
       'Buchhaltungsunterlagen: geltende gesetzliche Fristen.', 'المستندات المحاسبية: المدد القانونية المعمول بها.',
       '会计凭证：适用的法定保存期限。', '회계 자료: 관련 법정 보관 기간.',
       'Бухгалтерские документы: применимые законные сроки.'),
    _t("Newsletter : jusqu'au désabonnement ou 3 ans d'inactivité.",
       'Newsletter: until unsubscription or 3 years of inactivity.',
       'Boletín: hasta la baja o 3 años de inactividad.',
       'Newsletter: fino alla disiscrizione o 3 anni di inattività.',
       'Newsletter: bis zur Abmeldung oder 3 Jahre Inaktivität.',
       'النشرة الإخبارية: حتى إلغاء الاشتراك أو مرور 3 سنوات من عدم النشاط.',
       '电子通讯：保存至退订或连续3年无互动为止。',
       '뉴스레터: 구독 취소 시 또는 3년간 활동이 없을 경우까지.',
       'Информационный бюллетень: до отписки или 3 лет неактивности.'),
    _t('Journaux techniques : 90 jours.', 'Technical logs: 90 days.',
       'Registros técnicos: 90 días.', 'Log tecnici: 90 giorni.',
       'Technische Protokolle: 90 Tage.', 'السجلات التقنية: 90 يومًا.',
       '技术日志：90天。', '기술 로그: 90일.', 'Технические журналы: 90 дней.'),
    _t('Données individuelles et événements Google Analytics 4 : 14 mois.',
       'Google Analytics 4 individual data and events: 14 months.',
       'Datos individuales y eventos de Google Analytics 4: 14 meses.',
       'Dati individuali ed eventi di Google Analytics 4: 14 mesi.',
       'Google-Analytics-4-Einzeldaten und -Ereignisse: 14 Monate.',
       'بيانات وأحداث Google Analytics 4 الفردية: 14 شهرًا.',
       'Google Analytics 4的个体数据及事件数据：14个月。',
       'Google Analytics 4 개별 데이터 및 이벤트: 14개월.',
       'Индивидуальные данные и события Google Analytics 4: 14 месяцев.'),
    _t('Préférences de cookies : 6 mois.', 'Cookie preferences: 6 months.',
       'Preferencias de cookies: 6 meses.', 'Preferenze sui cookie: 6 mesi.',
       'Cookie-Einstellungen: 6 Monate.', 'تفضيلات ملفات تعريف الارتباط: 6 أشهر.',
       'Cookie偏好设置：6个月。', '쿠키 환경설정: 6개월.',
       'Настройки файлов cookie: 6 месяцев.'),
]

# ------------------------------------------------------------------ 7.11 droits et contact
P11_H = _t('Droits et contact', 'Rights and contact', 'Derechos y contacto', 'Diritti e contatto',
           'Rechte und Kontakt', 'الحقوق والاتصال', '权利与联系方式', '권리 및 연락처',
           'Права и контакты')
P11_P = [
    _t("Conformément à la loi 09-08, toute personne dispose d'un droit d'accès, de rectification et d'opposition pour motif légitime concernant ses données, ainsi que, le cas échéant, d'un droit de retrait de son consentement et des autres droits applicables.",
       'In accordance with Law 09-08, every person has a right of access, rectification and objection on legitimate grounds regarding their data, as well as, where applicable, a right to withdraw consent and other applicable rights.',
       'De conformidad con la ley 09-08, toda persona dispone de un derecho de acceso, rectificación y oposición por motivo legítimo respecto a sus datos, así como, en su caso, de un derecho de retirada de su consentimiento y otros derechos aplicables.',
       "Conformemente alla legge 09-08, ogni persona dispone di un diritto di accesso, rettifica e opposizione per motivo legittimo riguardo ai propri dati, nonché, se del caso, di un diritto di revoca del proprio consenso e degli altri diritti applicabili.",
       'Gemäß Gesetz 09-08 hat jede Person ein Recht auf Zugang, Berichtigung und Widerspruch aus berechtigtem Grund bezüglich ihrer Daten sowie gegebenenfalls ein Recht auf Widerruf ihrer Einwilligung und weitere anwendbare Rechte.',
       'وفقًا للقانون رقم 09-08، يتمتع كل شخص بالحق في الوصول إلى بياناته وتصحيحها والاعتراض عليها لسبب مشروع، وكذلك، عند الاقتضاء، بالحق في سحب موافقته وبالحقوق الأخرى المعمول بها.',
       '根据第09-08号法律，任何人均享有对其数据的查阅权、更正权，以及基于合法理由提出异议的权利，并在适用情况下享有撤回同意的权利及其他相关权利。',
       '09-08호 법률에 따라, 모든 개인은 자신의 데이터에 대한 열람권, 정정권, 정당한 사유에 의한 이의제기권을 가지며, 해당되는 경우 동의 철회권 및 기타 적용 가능한 권리를 가집니다.',
       'В соответствии с законом 09-08 каждое лицо имеет право на доступ, исправление и возражение по законному основанию в отношении своих данных, а также, при необходимости, право на отзыв согласия и другие применимые права.'),
    _t('Ces droits peuvent être exercés en écrivant à contact@legrandalcazar.com ; une vérification raisonnable de identité pourra être demandée avant toute suite donnée à la demande.',
       "These rights may be exercised by writing to contact@legrandalcazar.com; reasonable identity verification may be requested before any action is taken on the request.",
       'Estos derechos pueden ejercerse escribiendo a contact@legrandalcazar.com; se podrá solicitar una verificación razonable de identidad antes de dar curso a la solicitud.',
       "Questi diritti possono essere esercitati scrivendo a contact@legrandalcazar.com; potrà essere richiesta una ragionevole verifica dell'identità prima di dare seguito alla richiesta.",
       'Diese Rechte können durch eine Nachricht an contact@legrandalcazar.com ausgeübt werden; vor einer Bearbeitung der Anfrage kann eine angemessene Identitätsprüfung verlangt werden.',
       'يمكن ممارسة هذه الحقوق بمراسلة contact@legrandalcazar.com؛ وقد يُطلب التحقق المعقول من الهوية قبل أي معالجة للطلب.',
       '如需行使上述权利，请发送邮件至contact@legrandalcazar.com；在处理相关请求前，可能会要求进行合理的身份核实。',
       '이러한 권리는 contact@legrandalcazar.com으로 서면 요청하여 행사할 수 있으며, 요청 처리 전에 합리적인 범위의 본인 확인을 요구할 수 있습니다.',
       'Эти права можно реализовать, написав по адресу contact@legrandalcazar.com; перед рассмотрением запроса может быть запрошена разумная проверка личности.'),
]
P11_COOKIES_LINK = _t(
    'Pour la gestion des cookies et traceurs, voir la Politique de cookies.',
    'For the management of cookies and trackers, see the Cookie Policy.',
    'Para la gestión de las cookies y rastreadores, véase la Política de cookies.',
    'Per la gestione dei cookie e dei traccianti, vedere la Politica sui cookie.',
    'Zur Verwaltung von Cookies und Trackern siehe die Cookie-Richtlinie.',
    'لإدارة ملفات تعريف الارتباط وأدوات التتبع، يُرجى الاطلاع على سياسة ملفات تعريف الارتباط.',
    '关于Cookie及跟踪工具的管理，请参阅《Cookie政策》。',
    '쿠키 및 추적 도구 관리에 대해서는 쿠키 정책을 참고하시기 바랍니다.',
    'Об управлении файлами cookie и трекерами см. Политику использования файлов cookie.')
