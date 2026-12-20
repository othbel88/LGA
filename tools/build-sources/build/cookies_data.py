"""Cahier v8 §8 — Politique de cookies et consentement.

Deux usages de ce module :
1. Contenu de la page « Politique de cookies » (politique_de_cookies_body_html dans build.py) :
   explique simplement les cookies/technologies similaires, les catégories (nécessaires,
   préférences, statistiques, publicité), les services externes, la gestion et le retrait du
   consentement, la durée de conservation des choix (6 mois), les paramètres du navigateur et
   les coordonnées de contact. Conformément au cahier §8.1 : aucun nom de cookie ni durée propre
   à un service non encore configuré n'est inventé ici — l'inventaire définitif sera complété
   lors de l'activation réelle des outils (GA4, Google Ads, Meta Pixel, Brevo).
2. Chaînes de l'interface du bandeau de consentement et du gestionnaire de préférences
   (BANNER_*, CATEGORY_*, MANAGER_*), sérialisées en JSON par build.py et injectées dans
   /js/cookie-consent.js (un seul fichier, identique pour toutes les pages/langues — la langue
   active est déterminée côté client via l'attribut lang de <html>).
"""
from rooms_data import LANGS, _t

# ------------------------------------------------------------------ page : politique de cookies
COOKIES_SURTITRE = _t('Informations légales', 'Legal information', 'Información legal',
                       'Informazioni legali', 'Rechtliche Hinweise', 'معلومات قانونية',
                       '法律信息', '법적 정보', 'Правовая информация')
COOKIES_TITLE = _t('Politique de cookies', 'Cookie policy', 'Política de cookies',
                    'Politica sui cookie', 'Cookie-Richtlinie', 'سياسة ملفات تعريف الارتباط',
                    'Cookie政策', '쿠키 정책', 'Политика использования файлов cookie')
COOKIES_TAG = _t(
    'Comment le site utilise les cookies et comment gérer vos préférences.',
    'How the site uses cookies and how to manage your preferences.',
    'Cómo utiliza el sitio las cookies y cómo gestionar sus preferencias.',
    'Come il sito utilizza i cookie e come gestire le proprie preferenze.',
    'Wie die Website Cookies verwendet und wie Sie Ihre Einstellungen verwalten.',
    'كيف يستخدم الموقع ملفات تعريف الارتباط وكيفية إدارة تفضيلاتك.',
    '本网站如何使用Cookie以及如何管理您的偏好设置。',
    '웹사이트가 쿠키를 사용하는 방식과 환경설정 관리 방법.',
    'Как сайт использует файлы cookie и как управлять своими настройками.')

C1_H = _t('Les cookies et technologies similaires', 'Cookies and similar technologies',
          'Las cookies y tecnologías similares', 'I cookie e le tecnologie simili',
          'Cookies und ähnliche Technologien', 'ملفات تعريف الارتباط والتقنيات المماثلة',
          'Cookie及类似技术', '쿠키 및 유사 기술', 'Файлы cookie и аналогичные технологии')
C1_P = _t(
    "Un cookie est un petit fichier déposé sur votre appareil lors de la visite d'un site, qui "
    "permet de le reconnaître lors de visites ultérieures ou de faire fonctionner certaines "
    "fonctionnalités. Le stockage local du navigateur (local storage) remplit un rôle similaire "
    "pour certains choix, par exemple la mémorisation de vos préférences de consentement.",
    'A cookie is a small file placed on your device when you visit a site, which allows it to be '
    'recognised on later visits or enables certain features to work. Browser local storage serves '
    'a similar purpose for certain choices, for example remembering your consent preferences.',
    'Una cookie es un pequeño archivo depositado en su dispositivo al visitar un sitio, que '
    'permite reconocerlo en visitas posteriores o hacer funcionar ciertas funcionalidades. El '
    'almacenamiento local del navegador cumple una función similar para ciertas opciones, por '
    'ejemplo memorizar sus preferencias de consentimiento.',
    "Un cookie è un piccolo file depositato sul dispositivo durante la visita di un sito, che "
    "consente di riconoscerlo nelle visite successive o di far funzionare determinate "
    "funzionalità. L'archiviazione locale del browser svolge un ruolo simile per alcune scelte, "
    "ad esempio la memorizzazione delle preferenze di consenso.",
    'Ein Cookie ist eine kleine Datei, die beim Besuch einer Website auf Ihrem Gerät abgelegt '
    'wird und es ermöglicht, dieses bei späteren Besuchen wiederzuerkennen oder bestimmte '
    'Funktionen zu ermöglichen. Der lokale Speicher des Browsers erfüllt eine ähnliche Funktion '
    'für bestimmte Einstellungen, zum Beispiel das Speichern Ihrer Einwilligungspräferenzen.',
    'ملف تعريف الارتباط هو ملف صغير يُودَع على جهازك عند زيارة موقع ما، ويتيح التعرف عليه في '
    'الزيارات اللاحقة أو تشغيل بعض الوظائف. ويؤدي التخزين المحلي للمتصفح دورًا مماثلًا لبعض '
    'الخيارات، مثل حفظ تفضيلات موافقتك.',
    'Cookie是在您访问网站时存放于您设备上的一个小文件，使网站能够在后续访问时识别您，或使某些功能得以'
    '运行。浏览器本地存储（local storage）在某些选项上发挥类似作用，例如记住您的同意偏好设置。',
    '쿠키는 웹사이트 방문 시 기기에 저장되는 작은 파일로, 이후 방문 시 사용자를 인식하거나 특정 기능이 '
    '작동하도록 합니다. 브라우저 로컬 스토리지는 동의 환경설정을 기억하는 등 일부 선택사항에 대해 '
    '유사한 역할을 합니다.',
    'Файл cookie — это небольшой файл, размещаемый на вашем устройстве при посещении сайта, '
    'который позволяет распознать его при последующих посещениях или обеспечивает работу '
    'определённых функций. Локальное хранилище браузера выполняет похожую роль для некоторых '
    'настроек, например для запоминания ваших предпочтений в отношении согласия.')

C2_H = _t('Les cookies strictement nécessaires', 'Strictly necessary cookies',
          'Las cookies estrictamente necesarias', 'I cookie strettamente necessari',
          'Unbedingt erforderliche Cookies', 'ملفات تعريف الارتباط الضرورية للغاية',
          '严格必要类Cookie', '엄격히 필요한 쿠키', 'Строго необходимые файлы cookie')
C2_P = _t("Ces cookies et équivalents de stockage local sont indispensables au fonctionnement du site et ne peuvent pas être désactivés : mémorisation de vos choix de consentement et, lors d'une réservation, les éléments techniques nécessaires au bon déroulement du parcours sur le moteur de réservation HotelRunner. La protection anti-robots Cloudflare Turnstile est prévue pour les formulaires mais n'est pas encore en service ; cette politique sera mise à jour lors de son activation.",
       'These cookies and equivalent local storage are essential for the site to function and cannot be disabled: remembering your consent choices and, when booking, the technical elements necessary for the booking journey on the HotelRunner booking engine to work properly. The Cloudflare Turnstile anti-bot protection is planned for the forms but is not yet in service; this policy will be updated when it is activated.',
       'Estas cookies y los equivalentes de almacenamiento local son indispensables para el funcionamiento del sitio y no pueden desactivarse: memorización de sus opciones de consentimiento y, durante una reserva, los elementos técnicos necesarios para el buen desarrollo del proceso en el motor de reservas HotelRunner. La protección antibots Cloudflare Turnstile está prevista para los formularios, pero aún no está en servicio; esta política se actualizará cuando se active.',
       'Questi cookie e gli equivalenti di archiviazione locale sono indispensabili al funzionamento del sito e non possono essere disattivati: memorizzazione delle scelte di consenso e, durante una prenotazione, gli elementi tecnici necessari al corretto svolgimento del percorso sul motore di prenotazione HotelRunner. La protezione anti-bot Cloudflare Turnstile è prevista per i moduli ma non è ancora in servizio; questa informativa sarà aggiornata alla sua attivazione.',
       'Diese Cookies und vergleichbaren lokalen Speicher sind für den Betrieb der Website unerlässlich und können nicht deaktiviert werden: Speicherung Ihrer Einwilligungsentscheidungen und, bei einer Buchung, die technischen Elemente, die für den reibungslosen Ablauf auf der Buchungsmaschine HotelRunner erforderlich sind. Der Bot-Schutz Cloudflare Turnstile ist für die Formulare vorgesehen, aber noch nicht in Betrieb; diese Richtlinie wird bei seiner Aktivierung aktualisiert.',
       'ملفات تعريف الارتباط هذه وما يعادلها من التخزين المحلي ضرورية لتشغيل الموقع ولا يمكن تعطيلها: حفظ خيارات موافقتك، وعند الحجز، العناصر التقنية اللازمة لحسن سير العملية على محرك الحجز HotelRunner. أما الحماية من الروبوتات Cloudflare Turnstile فمُزمَعة للاستمارات لكنها لم تدخل الخدمة بعد، وسيتم تحديث هذه السياسة عند تفعيلها.',
       '这些Cookie及类似的本地存储是网站运行所必需的，无法停用：用于记住您的同意选择，以及在预订时保证HotelRunner预订引擎流程正常进行所需的技术要素。计划为表单启用Cloudflare Turnstile反机器人防护，但目前尚未投入使用；启用时本政策将相应更新。',
       '이 쿠키와 이에 준하는 로컬 저장소는 사이트 운영에 필수적이며 비활성화할 수 없습니다. 동의 선택 사항을 저장하고, 예약 시 HotelRunner 예약 엔진의 절차가 정상적으로 진행되는 데 필요한 기술 요소를 처리합니다. 양식용 Cloudflare Turnstile 봇 방지 기능은 도입 예정이며 아직 운영되지 않습니다. 활성화되면 본 방침을 갱신합니다.',
       'Эти файлы cookie и аналогичное локальное хранилище необходимы для работы сайта и не могут быть отключены: они запоминают ваш выбор согласия, а при бронировании обеспечивают технические элементы, нужные для корректной работы системы бронирования HotelRunner. Защита от ботов Cloudflare Turnstile запланирована для форм, но пока не введена в действие; настоящая политика будет обновлена при её подключении.')

C3_H = _t('Les préférences facultatives', 'Optional preferences', 'Las preferencias facultativas',
          'Le preferenze facoltative', 'Optionale Präferenzen', 'التفضيلات الاختيارية',
          '可选偏好设置', '선택적 환경설정', 'Необязательные настройки')
C3_P = _t(
    "Cette catégorie est réservée à de futurs réglages de confort (par exemple la mémorisation "
    "d'une langue ou d'une préférence d'affichage autre que celles déjà gérées techniquement). "
    "Aucune technologie n'y est active à ce jour.",
    'This category is reserved for future comfort settings (for example remembering a language '
    'or display preference beyond those already handled technically). No technology is currently '
    'active in this category.',
    'Esta categoría está reservada para futuros ajustes de confort (por ejemplo, la memorización '
    'de un idioma o una preferencia de visualización distinta de las ya gestionadas técnicamente). '
    'Ninguna tecnología está activa en esta categoría a día de hoy.',
    "Questa categoria è riservata a future impostazioni di comfort (ad esempio la memorizzazione "
    "di una lingua o di una preferenza di visualizzazione diversa da quelle già gestite "
    "tecnicamente). Nessuna tecnologia è attualmente attiva in questa categoria.",
    'Diese Kategorie ist für zukünftige Komfort-Einstellungen vorgesehen (zum Beispiel das '
    'Speichern einer Sprache oder einer Anzeigepräferenz über die bereits technisch verwalteten '
    'hinaus). Derzeit ist in dieser Kategorie keine Technologie aktiv.',
    'هذه الفئة مخصصة لإعدادات راحة مستقبلية (مثل حفظ لغة أو تفضيل عرض غير تلك المُدارة تقنيًا '
    'بالفعل). لا تعمل أي تقنية في هذه الفئة حتى تاريخه.',
    '此类别预留给未来的便利性设置（例如记住语言或显示偏好，超出目前已通过技术方式处理的范围）。截至'
    '目前，该类别下尚无任何技术处于启用状态。',
    '이 범주는 향후 편의 설정(예: 이미 기술적으로 처리되는 항목 외의 언어 또는 화면 표시 환경설정 '
    '기억)을 위해 예약되어 있습니다. 현재 이 범주에서 작동 중인 기술은 없습니다.',
    'Эта категория зарезервирована для будущих настроек удобства (например, запоминания языка или '
    'предпочтения отображения, помимо уже технически реализованных). На сегодняшний день в этой '
    'категории не активна ни одна технология.')

C4_H = _t('Les statistiques', 'Statistics', 'Las estadísticas', 'Le statistiche', 'Statistiken',
          'الإحصاءات', '统计分析', '통계', 'Статистика')
C4_P = _t(
    "Cette catégorie est destinée à une mesure d'audience (par exemple Google Analytics 4) "
    "permettant de mieux comprendre la fréquentation du site. Cet outil est prévu mais n'est pas "
    "encore configuré ni actif à ce jour : aucune donnée de ce type n'est collectée pour le "
    "moment, avec ou sans consentement.",
    'This category is intended for audience measurement (for example Google Analytics 4) to '
    'better understand site traffic. This tool is planned but is not yet configured or active to '
    'date: no data of this kind is currently collected, with or without consent.',
    'Esta categoría está destinada a una medición de audiencia (por ejemplo Google Analytics 4) '
    'que permite comprender mejor la frecuentación del sitio. Esta herramienta está prevista pero '
    'aún no está configurada ni activa a día de hoy: no se recopila ningún dato de este tipo por '
    'el momento, con o sin consentimiento.',
    "Questa categoria è destinata a una misurazione dell'audience (ad esempio Google Analytics "
    "4) che consente di comprendere meglio la frequentazione del sito. Questo strumento è "
    "previsto ma non è ancora configurato né attivo ad oggi: nessun dato di questo tipo viene "
    "attualmente raccolto, con o senza consenso.",
    'Diese Kategorie ist für eine Reichweitenmessung vorgesehen (zum Beispiel Google Analytics 4), '
    'um die Besucherzahlen der Website besser zu verstehen. Dieses Tool ist geplant, aber derzeit '
    'noch nicht konfiguriert oder aktiv: Es werden derzeit keine Daten dieser Art erhoben, weder '
    'mit noch ohne Einwilligung.',
    'هذه الفئة مخصصة لقياس الجمهور (مثل Google Analytics 4) الذي يتيح فهمًا أفضل لمعدل زيارة '
    'الموقع. هذه الأداة مُزمَعة لكنها غير مُهيَّأة ولا نشطة حتى تاريخه: لا تُجمَع أي بيانات من هذا '
    'النوع حاليًا، سواء بموافقة أو بدونها.',
    '此类别用于受众统计分析（例如Google Analytics 4），以更好地了解网站访问情况。该工具已被纳入计划，'
    '但截至目前尚未配置或启用：目前无论是否获得同意，均不会收集此类数据。',
    '이 범주는 사이트 방문 현황을 더 잘 파악하기 위한 방문자 통계(예: Google Analytics 4) 측정을 '
    '위한 것입니다. 이 도구는 도입이 예정되어 있으나 현재까지 아직 구성되거나 작동하지 않습니다. '
    '동의 여부와 관계없이 현재 이러한 유형의 데이터는 수집되지 않습니다.',
    'Эта категория предназначена для измерения посещаемости (например, Google Analytics 4), '
    'позволяющего лучше понимать трафик сайта. Этот инструмент запланирован, но на сегодняшний '
    'день ещё не настроен и не активен: данные такого рода в настоящее время не собираются, '
    'независимо от наличия согласия.')

C5_H = _t('La publicité', 'Advertising', 'La publicidad', 'La pubblicità', 'Werbung',
          'الإعلانات', '广告', '광고', 'Реклама')
C5_P = _t(
    "Cette catégorie est destinée à une mesure et une personnalisation publicitaires (par "
    "exemple Google Ads, Meta Pixel). Ces outils sont prévus mais ne sont pas encore configurés "
    "ni actifs à ce jour : aucune donnée de ce type n'est collectée pour le moment, avec ou sans "
    "consentement. Le consentement à la catégorie « Statistiques » n'autorise jamais "
    "automatiquement cette catégorie.",
    'This category is intended for advertising measurement and personalisation (for example '
    'Google Ads, Meta Pixel). These tools are planned but are not yet configured or active to '
    'date: no data of this kind is currently collected, with or without consent. Consent to the '
    '"Statistics" category never automatically authorises this category.',
    'Esta categoría está destinada a una medición y personalización publicitarias (por ejemplo '
    'Google Ads, Meta Pixel). Estas herramientas están previstas pero aún no están configuradas '
    'ni activas a día de hoy: no se recopila ningún dato de este tipo por el momento, con o sin '
    'consentimiento. El consentimiento a la categoría «Estadísticas» nunca autoriza '
    'automáticamente esta categoría.',
    "Questa categoria è destinata a una misurazione e personalizzazione pubblicitaria (ad "
    "esempio Google Ads, Meta Pixel). Questi strumenti sono previsti ma non sono ancora "
    "configurati né attivi ad oggi: nessun dato di questo tipo viene attualmente raccolto, con "
    "o senza consenso. Il consenso alla categoria «Statistiche» non autorizza mai "
    "automaticamente questa categoria.",
    'Diese Kategorie ist für Werbemessung und -personalisierung vorgesehen (zum Beispiel Google '
    'Ads, Meta Pixel). Diese Tools sind geplant, aber derzeit noch nicht konfiguriert oder aktiv: '
    'Es werden derzeit keine Daten dieser Art erhoben, weder mit noch ohne Einwilligung. Die '
    'Einwilligung zur Kategorie „Statistiken" berechtigt niemals automatisch zu dieser Kategorie.',
    'هذه الفئة مخصصة لقياس وتخصيص الإعلانات (مثل Google Ads وMeta Pixel). هذه الأدوات مُزمَعة لكنها '
    'غير مُهيَّأة ولا نشطة حتى تاريخه: لا تُجمَع أي بيانات من هذا النوع حاليًا، سواء بموافقة أو '
    'بدونها. ولا تمنح الموافقة على فئة «الإحصاءات» الإذن تلقائيًا لهذه الفئة أبدًا.',
    '此类别用于广告效果评估与个性化投放（例如Google Ads、Meta Pixel）。这些工具已被纳入计划，但截至目'
    '前尚未配置或启用：目前无论是否获得同意，均不会收集此类数据。对"统计"类别的同意绝不会自动授权此'
    '类别。',
    '이 범주는 광고 측정 및 맞춤화(예: Google Ads, Meta Pixel)를 위한 것입니다. 이 도구들은 도입이 '
    '예정되어 있으나 현재까지 아직 구성되거나 작동하지 않습니다. 동의 여부와 관계없이 현재 이러한 '
    '유형의 데이터는 수집되지 않습니다. "통계" 범주에 대한 동의가 이 범주를 자동으로 승인하는 것은 '
    '결코 아닙니다.',
    'Эта категория предназначена для измерения и персонализации рекламы (например, Google Ads, '
    'Meta Pixel). Эти инструменты запланированы, но на сегодняшний день ещё не настроены и не '
    'активны: данные такого рода в настоящее время не собираются, независимо от наличия '
    'согласия. Согласие на категорию «Статистика» никогда автоматически не распространяется на '
    'эту категорию.')

C6_H = _t('Les services externes', 'External services', 'Los servicios externos',
          'I servizi esterni', 'Externe Dienste', 'الخدمات الخارجية', '第三方服务',
          '외부 서비스', 'Внешние сервисы')
C6_P = _t("Certains éléments du site font appel à des services externes pour fonctionner (par exemple le moteur de réservation HotelRunner, ou la carte Google Maps lorsque vous choisissez de l'afficher) et peuvent, à ce titre, déposer leurs propres cookies. Le détail des prestataires, utilisés ou prévus, est présenté dans la politique de confidentialité.",
       'Certain elements of the site rely on external services to function (for example the HotelRunner booking engine, or the Google Maps map when you choose to display it) and may, in that capacity, set their own cookies. Details of the providers, in use or planned, are presented in the privacy policy.',
       'Algunos elementos del sitio recurren a servicios externos para funcionar (por ejemplo, el motor de reservas HotelRunner o el mapa de Google Maps cuando usted decide mostrarlo) y pueden, en consecuencia, instalar sus propias cookies. El detalle de los proveedores, utilizados o previstos, figura en la política de privacidad.',
       "Alcuni elementi del sito si avvalgono di servizi esterni per funzionare (ad esempio il motore di prenotazione HotelRunner o la mappa di Google Maps quando si sceglie di visualizzarla) e possono, a tale titolo, installare i propri cookie. Il dettaglio dei fornitori, utilizzati o previsti, è riportato nell'informativa sulla privacy.",
       'Einige Elemente der Website nutzen für ihren Betrieb externe Dienste (zum Beispiel die Buchungsmaschine HotelRunner oder die Google-Maps-Karte, wenn Sie sie anzeigen lassen) und können dabei eigene Cookies setzen. Einzelheiten zu den genutzten oder geplanten Anbietern finden Sie in der Datenschutzerklärung.',
       'تعتمد بعض عناصر الموقع على خدمات خارجية لكي تعمل (مثل محرك الحجز HotelRunner أو خريطة Google Maps عندما تختارون عرضها)، وقد تضع بهذه الصفة ملفات تعريف ارتباط خاصة بها. وترد تفاصيل مقدمي الخدمات، المستخدَمين أو المُزمَعين، في سياسة الخصوصية.',
       '网站的某些功能依赖外部服务运行（例如HotelRunner预订引擎，或在您选择显示时的Google地图），这些服务可能因此设置自身的Cookie。已使用或计划使用的服务提供商详见隐私政策。',
       '사이트의 일부 요소는 외부 서비스(예: HotelRunner 예약 엔진, 또는 표시를 선택한 경우의 Google 지도)를 이용하며, 이에 따라 해당 서비스가 자체 쿠키를 설정할 수 있습니다. 사용 중이거나 도입 예정인 제공업체의 상세 내용은 개인정보처리방침에 안내되어 있습니다.',
       'Некоторые элементы сайта используют внешние сервисы (например, систему бронирования HotelRunner или карту Google Maps, если вы решите её отобразить) и в связи с этим могут устанавливать собственные файлы cookie. Сведения об используемых и запланированных поставщиках приведены в политике конфиденциальности.')

C7_H = _t('Gestion et retrait du consentement', 'Managing and withdrawing consent',
          'Gestión y retirada del consentimiento', 'Gestione e revoca del consenso',
          'Verwaltung und Widerruf der Einwilligung', 'إدارة الموافقة وسحبها',
          '同意的管理与撤回', '동의 관리 및 철회', 'Управление и отзыв согласия')
C7_P = _t(
    "Vous pouvez à tout moment modifier ou retirer votre consentement via le lien « Gérer mes "
    "cookies », présent dans le pied de page de chaque langue. Le retrait du consentement "
    "interrompt les traitements facultatifs concernés et supprime, lorsque cela est techniquement "
    "possible, les cookies ou données de stockage local associés. Aucun refus ou retrait "
    "n'empêche jamais de réserver un séjour.",
    'You can modify or withdraw your consent at any time via the "Manage my cookies" link, '
    'present in the footer of every language. Withdrawing consent stops the optional processing '
    'concerned and deletes, where technically possible, the associated cookies or local storage '
    'data. No refusal or withdrawal ever prevents booking a stay.',
    'Puede modificar o retirar su consentimiento en cualquier momento a través del enlace '
    '«Gestionar mis cookies», presente en el pie de página de cada idioma. La retirada del '
    'consentimiento interrumpe los tratamientos facultativos afectados y suprime, cuando ello es '
    'técnicamente posible, las cookies o datos de almacenamiento local asociados. Ningún rechazo '
    'o retirada impide nunca reservar una estancia.',
    "È possibile modificare o revocare il proprio consenso in qualsiasi momento tramite il link "
    "«Gestisci i miei cookie», presente nel footer di ogni lingua. La revoca del consenso "
    "interrompe i trattamenti facoltativi interessati ed elimina, quando tecnicamente possibile, "
    "i cookie o i dati di archiviazione locale associati. Nessun rifiuto o revoca impedisce mai "
    "di prenotare un soggiorno.",
    'Sie können Ihre Einwilligung jederzeit über den Link „Meine Cookies verwalten" im Footer '
    'jeder Sprache ändern oder widerrufen. Der Widerruf der Einwilligung beendet die betroffenen '
    'optionalen Verarbeitungen und löscht, soweit technisch möglich, die zugehörigen Cookies oder '
    'lokalen Speicherdaten. Keine Ablehnung oder kein Widerruf verhindert jemals eine Buchung.',
    'يمكنك في أي وقت تعديل موافقتك أو سحبها عبر رابط «إدارة ملفات تعريف الارتباط الخاصة بي» '
    'الموجود في تذييل كل لغة. ويؤدي سحب الموافقة إلى إيقاف المعالجات الاختيارية المعنية وحذف ملفات '
    'تعريف الارتباط أو بيانات التخزين المحلي المرتبطة بها، عندما يكون ذلك ممكنًا تقنيًا. ولا يمنع '
    'أي رفض أو سحب أبدًا من حجز الإقامة.',
    '您可以随时通过每种语言页脚中的"管理我的Cookie"链接修改或撤回您的同意。撤回同意将停止相关的可选处'
    '理，并在技术上可行的情况下删除相关的Cookie或本地存储数据。任何拒绝或撤回都绝不会妨碍预订入住。',
    '모든 언어 페이지 하단에 있는 "쿠키 관리" 링크를 통해 언제든지 동의를 수정하거나 철회할 수 '
    '있습니다. 동의를 철회하면 해당 선택적 처리가 중단되며, 기술적으로 가능한 경우 관련 쿠키 또는 '
    '로컬 스토리지 데이터가 삭제됩니다. 어떠한 거부나 철회도 숙박 예약을 방해하지 않습니다.',
    'Вы можете в любой момент изменить или отозвать своё согласие через ссылку «Управление моими '
    'файлами cookie», присутствующую в нижнем колонтитуле на каждом языке. Отзыв согласия '
    'прекращает соответствующую необязательную обработку и удаляет, если это технически '
    'возможно, связанные файлы cookie или данные локального хранилища. Ни отказ, ни отзыв '
    'никогда не препятствуют бронированию проживания.')

C8_H = _t('Durée de conservation des choix', 'Retention period of your choices',
          'Duración de conservación de las opciones', 'Durata di conservazione delle scelte',
          'Speicherdauer Ihrer Einstellungen', 'مدة الاحتفاظ بالخيارات',
          '选择结果的保存期限', '선택 사항 보관 기간', 'Срок хранения выбора')
C8_P = _t('Votre choix de consentement est conservé pendant six mois, puis le bandeau vous sera '
          'présenté à nouveau.',
          'Your consent choice is kept for six months, after which the banner will be shown to '
          'you again.',
          'Su elección de consentimiento se conserva durante seis meses, tras lo cual se le '
          'presentará de nuevo el banner.',
          'La scelta di consenso viene conservata per sei mesi, dopodiché il banner le sarà '
          'nuovamente presentato.',
          'Ihre Einwilligungsentscheidung wird sechs Monate lang gespeichert; danach wird Ihnen '
          'das Banner erneut angezeigt.',
          'يُحتفظ باختيار موافقتك لمدة ستة أشهر، وبعدها سيُعرَض عليك البانر من جديد.',
          '您的同意选择结果将保存六个月，期满后将再次向您展示该提示横幅。',
          '동의 선택 사항은 6개월간 보관되며, 이후 배너가 다시 표시됩니다.',
          'Ваш выбор в отношении согласия сохраняется в течение шести месяцев, после чего баннер '
          'будет показан вам снова.')

C9_H = _t('Paramètres du navigateur', 'Browser settings', 'Configuración del navegador',
          'Impostazioni del browser', 'Browsereinstellungen', 'إعدادات المتصفح',
          '浏览器设置', '브라우저 설정', 'Настройки браузера')
C9_P = _t(
    "Indépendamment de vos choix sur ce site, vous pouvez à tout moment configurer votre "
    "navigateur pour bloquer ou supprimer les cookies, ou être averti avant leur dépôt. Ce "
    "réglage s'applique à l'ensemble des sites que vous visitez et peut affecter le "
    "fonctionnement de certaines fonctionnalités.",
    'Independently of your choices on this site, you can configure your browser at any time to '
    'block or delete cookies, or to be warned before they are placed. This setting applies to '
    'all the sites you visit and may affect the operation of certain features.',
    'Independientemente de sus elecciones en este sitio, puede configurar su navegador en '
    'cualquier momento para bloquear o eliminar las cookies, o para ser advertido antes de su '
    'depósito. Este ajuste se aplica al conjunto de los sitios que visita y puede afectar al '
    'funcionamiento de ciertas funcionalidades.',
    "Indipendentemente dalle proprie scelte su questo sito, è possibile configurare il browser in "
    "qualsiasi momento per bloccare o eliminare i cookie, o per essere avvisati prima del loro "
    "deposito. Questa impostazione si applica all'insieme dei siti visitati e può incidere sul "
    "funzionamento di alcune funzionalità.",
    'Unabhängig von Ihren Entscheidungen auf dieser Website können Sie Ihren Browser jederzeit so '
    'konfigurieren, dass Cookies blockiert oder gelöscht werden oder dass Sie vor deren Setzung '
    'gewarnt werden. Diese Einstellung gilt für alle von Ihnen besuchten Websites und kann die '
    'Funktion bestimmter Funktionen beeinträchtigen.',
    'بصرف النظر عن اختياراتك على هذا الموقع، يمكنك في أي وقت ضبط متصفحك لحظر ملفات تعريف الارتباط '
    'أو حذفها، أو لتنبيهك قبل وضعها. ينطبق هذا الإعداد على جميع المواقع التي تزورها وقد يؤثر على '
    'عمل بعض الوظائف.',
    '无论您在本网站上作出何种选择，您都可以随时设置浏览器以阻止或删除Cookie，或在存入前收到提示。此设'
    '置适用于您访问的所有网站，并可能影响某些功能的正常运行。',
    '이 사이트에서의 선택과 관계없이, 언제든지 브라우저를 설정하여 쿠키를 차단 또는 삭제하거나 쿠키가 '
    '저장되기 전에 알림을 받을 수 있습니다. 이 설정은 방문하는 모든 사이트에 적용되며 일부 기능의 '
    '작동에 영향을 줄 수 있습니다.',
    'Независимо от вашего выбора на этом сайте, вы можете в любой момент настроить свой браузер '
    'так, чтобы блокировать или удалять файлы cookie либо получать предупреждение перед их '
    'установкой. Эта настройка применяется ко всем посещаемым вами сайтам и может повлиять на '
    'работу некоторых функций.')

C10_H = _t('Coordonnées de contact', 'Contact details', 'Datos de contacto', 'Recapiti di contatto',
           'Kontaktdaten', 'بيانات التواصل', '联系方式', '연락처', 'Контактные данные')
C10_P = _t('Pour toute question sur cette politique, vous pouvez écrire à contact@legrandalcazar.com.',
           'For any question about this policy, you can write to contact@legrandalcazar.com.',
           'Para cualquier pregunta sobre esta política, puede escribir a contact@legrandalcazar.com.',
           'Per qualsiasi domanda su questa politica, è possibile scrivere a '
           'contact@legrandalcazar.com.',
           'Bei Fragen zu dieser Richtlinie können Sie sich an contact@legrandalcazar.com wenden.',
           'لأي استفسار بخصوص هذه السياسة، يمكنكم مراسلتنا على contact@legrandalcazar.com.',
           '如对本政策有任何疑问，请发送邮件至contact@legrandalcazar.com。',
           '본 정책에 대해 문의 사항이 있으시면 contact@legrandalcazar.com으로 연락해 주십시오.',
           'По любым вопросам, касающимся настоящей политики, вы можете написать по адресу '
           'contact@legrandalcazar.com.')

# ------------------------------------------------------------------ bandeau de consentement
BANNER_TITLE = _t('Votre vie privée, notre attention.', 'Your privacy, our attention.',
                   'Su privacidad, nuestra atención.', 'La vostra privacy, la nostra attenzione.',
                   'Ihre Privatsphäre, unsere Aufmerksamkeit.', 'خصوصيتكم تحظى باهتمامنا.',
                   '您的隐私，我们的关注。', '고객님의 프라이버시, 저희의 관심사입니다.',
                   'Ваша конфиденциальность — наше внимание.')
BANNER_TEXT_1 = _t(
    'Nous utilisons des cookies nécessaires au fonctionnement de notre site. Avec votre accord, '
    'nous utilisons également des cookies pour mesurer notre audience et améliorer nos '
    'communications publicitaires.',
    'We use cookies necessary for our site to function. With your agreement, we also use cookies '
    'to measure our audience and improve our advertising communications.',
    'Utilizamos cookies necesarias para el funcionamiento de nuestro sitio. Con su acuerdo, '
    'también utilizamos cookies para medir nuestra audiencia y mejorar nuestras comunicaciones '
    'publicitarias.',
    'Utilizziamo cookie necessari al funzionamento del nostro sito. Con il vostro accordo, '
    'utilizziamo anche cookie per misurare la nostra audience e migliorare le nostre '
    'comunicazioni pubblicitarie.',
    'Wir verwenden Cookies, die für den Betrieb unserer Website erforderlich sind. Mit Ihrer '
    'Zustimmung verwenden wir außerdem Cookies, um unsere Reichweite zu messen und unsere '
    'Werbekommunikation zu verbessern.',
    'نستخدم ملفات تعريف ارتباط ضرورية لتشغيل موقعنا. وبموافقتكم، نستخدم أيضًا ملفات تعريف '
    'ارتباط لقياس جمهورنا وتحسين اتصالاتنا الإعلانية.',
    '我们使用网站运行所必需的Cookie。在您同意的情况下，我们还会使用Cookie来衡量受众情况并改善我们的'
    '广告传播效果。',
    '저희는 웹사이트 운영에 필요한 쿠키를 사용합니다. 고객님의 동의하에 방문자 통계 측정 및 광고 '
    '커뮤니케이션 개선을 위한 쿠키도 사용합니다.',
    'Мы используем файлы cookie, необходимые для работы нашего сайта. С вашего согласия мы также '
    'используем файлы cookie для измерения нашей аудитории и улучшения наших рекламных '
    'коммуникаций.')
BANNER_TEXT_2 = _t('Vous restez libre de choisir vos préférences à tout moment.',
                    'You remain free to choose your preferences at any time.',
                    'Usted sigue siendo libre de elegir sus preferencias en cualquier momento.',
                    'Siete liberi di scegliere le vostre preferenze in qualsiasi momento.',
                    'Sie können Ihre Einstellungen jederzeit frei wählen.',
                    'تظلون أحرارًا في اختيار تفضيلاتكم في أي وقت.',
                    '您随时可以自由选择您的偏好设置。',
                    '언제든지 자유롭게 환경설정을 선택하실 수 있습니다.',
                    'Вы в любой момент можете свободно выбрать свои настройки.')
BTN_ACCEPT_ALL = _t('Tout accepter', 'Accept all', 'Aceptar todo', 'Accetta tutto', 'Alle akzeptieren',
                     'قبول الكل', '全部接受', '모두 수락', 'Принять всё')
BTN_REJECT_ALL = _t('Tout refuser', 'Reject all', 'Rechazar todo', 'Rifiuta tutto', 'Alle ablehnen',
                     'رفض الكل', '全部拒绝', '모두 거부', 'Отклонить всё')
BTN_CUSTOMIZE = _t('Personnaliser mes choix', 'Customise my choices', 'Personalizar mis opciones',
                    'Personalizza le mie scelte', 'Meine Auswahl anpassen', 'تخصيص خياراتي',
                    '自定义我的选择', '선택 사항 맞춤 설정', 'Настроить мой выбор')

# catégories (ordre d'affichage dans le gestionnaire) : id, libellé, description courte
CAT_NECESSARY_LABEL = _t('Strictement nécessaires', 'Strictly necessary', 'Estrictamente necesarias',
                          'Strettamente necessari', 'Unbedingt erforderlich', 'ضرورية للغاية',
                          '严格必要', '엄격히 필요함', 'Строго необходимые')
CAT_NECESSARY_DESC = _t('Toujours actifs — indispensables au fonctionnement du site (réservation, '
                         'formulaires, mémorisation de vos choix).',
                         'Always active — essential for the site to function (booking, forms, '
                         'remembering your choices).',
                         'Siempre activas — indispensables para el funcionamiento del sitio '
                         '(reserva, formularios, memorización de sus elecciones).',
                         'Sempre attivi — indispensabili al funzionamento del sito (prenotazione, '
                         'moduli, memorizzazione delle scelte).',
                         'Immer aktiv — für den Betrieb der Website unerlässlich (Buchung, '
                         'Formulare, Speicherung Ihrer Entscheidungen).',
                         'نشطة دائمًا — لا غنى عنها لتشغيل الموقع (الحجز، الاستمارات، حفظ '
                         'خياراتكم).',
                         '始终启用 — 网站运行（预订、表单、记住您的选择）所必需。',
                         '항상 활성화됨 — 예약, 양식, 선택 사항 기억 등 사이트 운영에 필수적입니다.',
                         'Всегда активны — необходимы для работы сайта (бронирование, формы, '
                         'запоминание вашего выбора).')
CAT_PREFERENCES_LABEL = _t('Préférences', 'Preferences', 'Preferencias', 'Preferenze', 'Präferenzen',
                            'التفضيلات', '偏好设置', '환경설정', 'Предпочтения')
CAT_PREFERENCES_DESC = _t("Réservées à de futurs réglages de confort. Aucune technologie active à "
                           "ce jour.",
                           'Reserved for future comfort settings. No technology currently active.',
                           'Reservadas para futuros ajustes de confort. Ninguna tecnología activa '
                           'a día de hoy.',
                           'Riservate a future impostazioni di comfort. Nessuna tecnologia '
                           'attualmente attiva.',
                           'Für zukünftige Komfort-Einstellungen vorgesehen. Derzeit keine '
                           'Technologie aktiv.',
                           'مخصصة لإعدادات راحة مستقبلية. لا توجد أي تقنية نشطة حتى تاريخه.',
                           '预留用于未来的便利性设置。截至目前尚无任何技术处于启用状态。',
                           '향후 편의 설정을 위해 예약되어 있습니다. 현재 작동 중인 기술은 없습니다.',
                           'Зарезервированы для будущих настроек удобства. На сегодняшний день ни '
                           'одна технология не активна.')
CAT_STATS_LABEL = _t('Statistiques', 'Statistics', 'Estadísticas', 'Statistiche', 'Statistiken',
                      'الإحصاءات', '统计分析', '통계', 'Статистика')
CAT_STATS_DESC = _t('Mesure d\'audience (Google Analytics 4 prévu). Pas encore configuré ni actif.',
                     'Audience measurement (Google Analytics 4 planned). Not yet configured or '
                     'active.',
                     'Medición de audiencia (Google Analytics 4 previsto). Aún no configurado ni '
                     'activo.',
                     "Misurazione dell'audience (Google Analytics 4 previsto). Non ancora "
                     "configurato né attivo.",
                     'Reichweitenmessung (Google Analytics 4 geplant). Noch nicht konfiguriert '
                     'oder aktiv.',
                     'قياس الجمهور (Google Analytics 4 مُزمَع). غير مُهيَّأ ولا نشط حتى تاريخه.',
                     '受众统计分析（计划接入Google Analytics 4）。目前尚未配置或启用。',
                     '방문자 통계 측정(Google Analytics 4 도입 예정). 아직 구성되거나 작동하지 '
                     '않습니다.',
                     'Измерение посещаемости (планируется Google Analytics 4). Пока не настроено '
                     'и не активно.')
CAT_ADS_LABEL = _t('Publicité', 'Advertising', 'Publicidad', 'Pubblicità', 'Werbung', 'الإعلانات',
                    '广告', '광고', 'Реклама')
CAT_ADS_DESC = _t('Mesure et personnalisation publicitaires (Google Ads, Meta Pixel prévus). Pas '
                   'encore configuré ni actif.',
                   'Advertising measurement and personalisation (Google Ads, Meta Pixel planned). '
                   'Not yet configured or active.',
                   'Medición y personalización publicitarias (Google Ads, Meta Pixel previstos). '
                   'Aún no configurado ni activo.',
                   'Misurazione e personalizzazione pubblicitaria (Google Ads, Meta Pixel '
                   'previsti). Non ancora configurato né attivo.',
                   'Werbemessung und -personalisierung (Google Ads, Meta Pixel geplant). Noch '
                   'nicht konfiguriert oder aktiv.',
                   'قياس وتخصيص الإعلانات (Google Ads وMeta Pixel مُزمَعان). غير مُهيَّأين ولا '
                   'نشطين حتى تاريخه.',
                   '广告效果评估与个性化投放（计划接入Google Ads、Meta Pixel）。目前尚未配置或启用。',
                   '광고 측정 및 맞춤화(Google Ads, Meta Pixel 도입 예정). 아직 구성되거나 작동하지 '
                   '않습니다.',
                   'Измерение и персонализация рекламы (планируются Google Ads, Meta Pixel). Пока '
                   'не настроено и не активно.')

MANAGER_TITLE = _t('Gérer mes cookies', 'Manage my cookies', 'Gestionar mis cookies',
                    'Gestisci i miei cookie', 'Meine Cookies verwalten',
                    'إدارة ملفات تعريف الارتباط الخاصة بي', '管理我的Cookie', '쿠키 관리',
                    'Управление моими файлами cookie')
MANAGER_ALWAYS_ON = _t('Toujours actif', 'Always active', 'Siempre activas', 'Sempre attivo',
                        'Immer aktiv', 'نشط دائمًا', '始终启用', '항상 활성화됨', 'Всегда активно')
MANAGER_SAVE = _t('Enregistrer mes choix', 'Save my choices', 'Guardar mis opciones',
                   'Salva le mie scelte', 'Meine Auswahl speichern', 'حفظ خياراتي', '保存我的选择',
                   '선택 사항 저장', 'Сохранить мой выбор')
MANAGER_CLOSE = _t('Fermer', 'Close', 'Cerrar', 'Chiudi', 'Schließen', 'إغلاق', '关闭', '닫기',
                    'Закрыть')
MANAGER_POLICY_LINK = _t('Consulter la politique de cookies', 'View the cookie policy',
                          'Consultar la política de cookies', 'Consultare la politica sui cookie',
                          'Cookie-Richtlinie ansehen', 'الاطلاع على سياسة ملفات تعريف الارتباط',
                          '查看Cookie政策', '쿠키 정책 보기', 'Ознакомиться с политикой cookie')
