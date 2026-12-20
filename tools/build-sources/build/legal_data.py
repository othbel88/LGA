# -*- coding: utf-8 -*-
"""Cahier v8 §4 — Mentions légales (9 langues).

Reprend tel quel le contenu communiqué par la direction (identité de l'éditeur,
classement touristique, autorisation d'exploitation, direction de la publication,
hébergement, autres dispositions) — aucune donnée inventée. Les identifiants
administratifs (numéros RC/ICE/IF/TP/CNSS, adresse, dates, décisions) restent
identiques dans toutes les langues ; seuls les libellés et phrases de liaison
sont traduits, dans un style clair et sobre (page légale, pas éditoriale).
"""
from rooms_data import LANGS, _t

# ------------------------------------------------------------------ général
LEGAL_SURTITRE = _t('Informations légales', 'Legal information', 'Información legal',
                     'Informazioni legali', 'Rechtliche Hinweise', 'معلومات قانونية',
                     '法律信息', '법적 고지', 'Юридическая информация')
LEGAL_TITLE = _t('Mentions légales', 'Legal Notice', 'Aviso legal',
                  'Note legali', 'Impressum', 'الإشعار القانوني',
                  '法律声明', '법적 고지', 'Юридическая информация')
LEGAL_TAG = _t("Identité de l'éditeur du site, de l'hébergeur et des dispositions applicables.",
               "The identity of the site's publisher and host, and the provisions that apply.",
               'Identidad del editor del sitio, del alojador y de las disposiciones aplicables.',
               "Identità dell'editore del sito, dell'hosting e delle disposizioni applicabili.",
               'Angaben zum Betreiber der Website, zum Hosting-Anbieter und den geltenden Bestimmungen.',
               'هوية ناشر الموقع ومستضيفه والأحكام المعمول بها.',
               '网站发布者、托管方信息及适用条款。',
               '사이트 발행인 및 호스팅 제공업체 정보와 적용 규정.',
               'Сведения об издателе сайта, хостинг-провайдере и применимых положениях.')

# ------------------------------------------------------------------ 4.1 identification de l'éditeur
L4_1_H = _t("Identification de l'éditeur", 'Publisher identification', 'Identificación del editor',
            "Identificazione dell'editore", 'Angaben zum Betreiber', 'هوية الناشر',
            '发布者信息', '발행인 정보', 'Данные издателя')
L4_1_COMPANY_TYPE = _t(
    'Société à responsabilité limitée (S.A.R.L.) de droit marocain.',
    'A limited liability company (S.A.R.L.) under Moroccan law.',
    'Sociedad de responsabilidad limitada (S.A.R.L.) de derecho marroquí.',
    'Società a responsabilità limitata (S.A.R.L.) di diritto marocchino.',
    'Gesellschaft mit beschränkter Haftung (S.A.R.L.) nach marokkanischem Recht.',
    'شركة ذات مسؤولية محدودة (S.A.R.L.) خاضعة للقانون المغربي.',
    '依摩洛哥法律设立的有限责任公司（S.A.R.L.）。',
    '모로코 법률에 따라 설립된 유한책임회사(S.A.R.L.)입니다.',
    'Общество с ограниченной ответственностью (S.A.R.L.) по марокканскому праву.')
# libellés (label, valeur invariable)
L4_1_LABELS = {
 'capital': _t('Capital social', 'Share capital', 'Capital social', 'Capitale sociale',
               'Stammkapital', 'رأس المال الاجتماعي', '注册资本', '자본금', 'Уставный капитал'),
 'rc': _t('Registre du commerce de Fès', 'Trade register of Fès', 'Registro de comercio de Fez',
          'Registro di commercio di Fes', 'Handelsregister Fès', 'السجل التجاري بفاس',
          '非斯商业注册号', '페스 상업등기부', 'Торговый реестр Феса'),
 'ice': _t('ICE', 'ICE (Common Enterprise Identifier)', 'ICE', 'ICE', 'ICE', 'المعرف المشترك للمقاولة (ICE)',
           'ICE（企业统一标识码）', 'ICE(공동기업식별번호)', 'ICE (единый идентификатор предприятия)'),
 'if_': _t('Identifiant fiscal', 'Tax identification number', 'Identificador fiscal',
           'Identificativo fiscale', 'Steuernummer', 'المعرف الضريبي',
           '税务识别号', '세무 등록번호', 'Налоговый идентификатор'),
 'tp': _t('Taxe professionnelle', 'Business tax number', 'Impuesto profesional',
          'Tassa professionale', 'Gewerbesteuernummer', 'الضريبة المهنية',
          '营业税号', '사업세 번호', 'Профессиональный налог (номер)'),
 'cnss': _t('CNSS', 'CNSS (Social Security) number', 'CNSS', 'CNSS (previdenza sociale)',
            'CNSS (Sozialversicherung)', 'الصندوق الوطني للضمان الاجتماعي (CNSS)',
            'CNSS（社会保障号）', 'CNSS(사회보장번호)', 'CNSS (номер соцстрахования)'),
 'siege': _t("Siège social et adresse de l'établissement", 'Registered office and establishment address',
             'Domicilio social y dirección del establecimiento', 'Sede sociale e indirizzo dello stabilimento',
             'Sitz der Gesellschaft und Anschrift des Hauses', 'المقر الاجتماعي وعنوان المؤسسة',
             '注册地址及经营场所地址', '본사 및 사업장 주소', 'Юридический адрес и адрес заведения'),
 'gerants': _t('Gérants', 'Managing directors', 'Gerentes', 'Amministratori', 'Geschäftsführer',
               'المسيّران', '管理人', '공동대표', 'Управляющие'),
 'tel': _t('Téléphone', 'Phone', 'Teléfono', 'Telefono', 'Telefon', 'الهاتف', '电话', '전화', 'Телефон'),
 'email': _t('E-mail actuel', 'Current e-mail', 'Correo electrónico actual', 'E-mail attuale',
             'Derzeitige E-Mail-Adresse', 'البريد الإلكتروني الحالي', '当前电子邮箱', '현재 이메일 주소',
             'Текущий адрес электронной почты'),
 'site': _t('Site', 'Website', 'Sitio web', 'Sito', 'Website', 'الموقع الإلكتروني', '网站', '웹사이트', 'Сайт'),
}
L4_1_VALUES = {
 'capital': '100 000 MAD', 'rc': '56123', 'ice': '002090055000011', 'if_': '25299230',
 'tp': '13900082', 'cnss': '5957800',
 'siege': '15 Derb El Guebbas, Batha, Fès, 30110, Maroc',
 'gerants': _t('Omar Belkhayat et Othmane Belkhayat', 'Omar Belkhayat and Othmane Belkhayat', 'Omar Belkhayat y Othmane Belkhayat',
                'Omar Belkhayat e Othmane Belkhayat', 'Omar Belkhayat und Othmane Belkhayat', 'عمر بلخياط وعثمان بلخياط',
                'Omar Belkhayat、Othmane Belkhayat', 'Omar Belkhayat, Othmane Belkhayat', 'Omar Belkhayat и Othmane Belkhayat'),
 'tel': '+212 662 460 760', 'email': 'contact@legrandalcazar.com',
 'site': 'https://www.legrandalcazar.com/',
}
L4_1_ORDER = ['capital', 'rc', 'ice', 'if_', 'tp', 'cnss', 'siege', 'gerants', 'tel', 'email', 'site']

# ------------------------------------------------------------------ 4.2 classement touristique
L4_2_H = _t('Classement touristique', 'Tourism classification', 'Clasificación turística',
            'Classificazione turistica', 'Touristische Einstufung', 'التصنيف السياحي',
            '旅游等级认定', '관광업 등급 분류', 'Туристическая категория')
L4_2_LABELS = {
 'type': _t("Maison d'hôtes — 1ère catégorie", 'Guesthouse — 1st category', 'Casa de huéspedes — 1.ª categoría',
            'Maison d\'hôtes — 1ª categoria', 'Gästehaus — 1. Kategorie', 'دار ضيافة — الصنف الأول',
            '客栈——一级', '게스트하우스 — 1등급', 'Гостевой дом — 1-я категория'),
 'decision': _t('Décision de classement n°', 'Classification decision no.', 'Decisión de clasificación n.º',
                'Decisione di classificazione n.', 'Einstufungsbescheid Nr.', 'قرار التصنيف رقم',
                '等级认定决定书编号', '등급 분류 결정 번호', 'Решение о классификации №'),
 'date': _t('Date', 'Date', 'Fecha', 'Data', 'Datum', 'التاريخ', '日期', '날짜', 'Дата'),
 'autorite': _t('Autorité', 'Authority', 'Autoridad', 'Autorità', 'Zuständige Behörde', 'الجهة المختصة',
                '主管机关', '관할 기관', 'Орган власти'),
}
L4_2_VALUES = {'decision': '17',
               'date': _t('20 mai 2021', '20 May 2021', '20 de mayo de 2021', '20 maggio 2021', '20. Mai 2021', '20 ماي 2021',
                          '2021年5月20日', '2021년 5월 20일', '20 мая 2021 г.'),
               'autorite': 'Délégation Régionale du Tourisme à Fès'}

# ------------------------------------------------------------------ 4.3 autorisation d'exploitation
L4_3_H = _t("Autorisation d'exploitation", 'Operating licence', 'Autorización de explotación',
            "Autorizzazione all'esercizio", 'Betriebsgenehmigung', 'رخصة الاستغلال',
            '经营许可', '영업 허가', 'Разрешение на эксплуатацию')
L4_3_LABELS = {
 'num': _t('Autorisation n°', 'Licence no.', 'Autorización n.º', 'Autorizzazione n.',
           'Genehmigung Nr.', 'الرخصة رقم', '许可证编号', '허가 번호', 'Разрешение №'),
 'date': L4_2_LABELS['date'],
 'autorite': _t('Autorité communiquée', 'Authority provided', 'Autoridad comunicada',
                'Autorità comunicata', 'Angegebene Behörde', 'الجهة المصرَّح بها',
                '登记机关', '통보된 관할 기관', 'Указанный орган власти'),
}
L4_3_VALUES = {'num': '19/65 474',
               'date': _t('31 janvier 2019', '31 January 2019', '31 de enero de 2019', '31 gennaio 2019', '31. Januar 2019', '31 يناير 2019',
                          '2019年1月31日', '2019년 1월 31일', '31 января 2019 г.'), 'autorite': 'Fès – Médina'}

# ------------------------------------------------------------------ 4.4 direction de la publication
L4_4_H = _t('Direction de la publication', 'Publication management', 'Dirección de la publicación',
            'Direzione della pubblicazione', 'Verantwortlich für die Veröffentlichung', 'مدير النشر',
            '出版负责人', '발행 책임', 'Ответственный за публикацию')
L4_4_P = _t(
    'La direction de la publication du site est assurée par la gérance de LE GRAND ALCAZAR S.A.R.L., '
    'représentée par Omar Belkhayat et Othmane Belkhayat.',
    "Publication of this site is managed by the management of LE GRAND ALCAZAR S.A.R.L., "
    "represented by Omar Belkhayat and Othmane Belkhayat.",
    'La dirección de la publicación del sitio corre a cargo de la gerencia de LE GRAND ALCAZAR S.A.R.L., '
    'representada por Omar Belkhayat y Othmane Belkhayat.',
    "La direzione della pubblicazione del sito è assicurata dalla direzione di LE GRAND ALCAZAR S.A.R.L., "
    "rappresentata da Omar Belkhayat e Othmane Belkhayat.",
    'Für die Veröffentlichung dieser Website ist die Geschäftsführung der LE GRAND ALCAZAR S.A.R.L. '
    'verantwortlich, vertreten durch Omar Belkhayat und Othmane Belkhayat.',
    'يتولى مسؤولية نشر هذا الموقع تسيير شركة LE GRAND ALCAZAR S.A.R.L.، ممثَّلة بعمر بلخياط وعثمان بلخياط.',
    '本网站的出版工作由LE GRAND ALCAZAR S.A.R.L.的管理层负责，由Omar Belkhayat与Othmane Belkhayat代表。',
    '본 사이트의 발행 책임은 LE GRAND ALCAZAR S.A.R.L.의 경영진이 맡고 있으며, Omar Belkhayat와 '
    'Othmane Belkhayat가 대표합니다.',
    'За публикацию данного сайта отвечает руководство компании LE GRAND ALCAZAR S.A.R.L. '
    'в лице Омара Белхаята и Отмана Белхаята.')

# ------------------------------------------------------------------ 4.5 hébergement
L4_5_H = _t('Hébergement', 'Hosting', 'Alojamiento', 'Hosting', 'Hosting', 'الاستضافة',
            '网站托管', '호스팅', 'Хостинг')
L4_5_INTRO = _t(
    'Informations communiquées en vue de la future version officielle du site :',
    'Information provided for the future official version of the site:',
    'Información comunicada de cara a la futura versión oficial del sitio:',
    'Informazioni comunicate in vista della futura versione ufficiale del sito:',
    'Angaben im Hinblick auf die künftige offizielle Version der Website:',
    'معلومات مقدَّمة تحضيرًا للنسخة الرسمية المقبلة من الموقع:',
    '为网站未来正式版本提供的信息：',
    '사이트의 향후 공식 버전을 위해 제공된 정보입니다:',
    'Сведения, предоставленные для будущей официальной версии сайта:')
L4_5_LABELS = {
 'nom': _t('Nom commercial', 'Trade name', 'Nombre comercial', 'Nome commerciale', 'Handelsname',
           'الاسم التجاري', '商业名称', '상호명', 'Коммерческое название'),
 'type': _t('Société à responsabilité limitée.', 'A limited liability company.', 'Sociedad de responsabilidad limitada.',
            'Società a responsabilità limitata.', 'Gesellschaft mit beschränkter Haftung.',
            'شركة ذات مسؤولية محدودة.', '有限责任公司。', '유한책임회사입니다.', 'Общество с ограниченной ответственностью.'),
 'capital': L4_1_LABELS['capital'],
 'rc': _t('Registre du commerce', 'Trade register', 'Registro de comercio', 'Registro di commercio',
          'Handelsregister', 'السجل التجاري', '商业注册号', '상업등기부', 'Торговый реестр'),
 'adresse': _t('Adresse', 'Address', 'Dirección', 'Indirizzo', 'Anschrift', 'العنوان', '地址', '주소', 'Адрес'),
 'site': L4_1_LABELS['site'],
 'contact': _t('Contact', 'Contact', 'Contacto', 'Contatto', 'Kontakt', 'التواصل', '联系方式', '연락처', 'Контакты'),
 'retenu': _t('Hébergement retenu', 'Hosting plan selected', 'Alojamiento elegido', 'Hosting scelto',
              'Gewähltes Hosting-Paket', 'الاستضافة المعتمدة', '选用托管方案', '선택된 호스팅 플랜', 'Выбранный тариф хостинга'),
}
L4_5_VALUES = {
 'raison': 'OVH HOSTING SARL', 'nom': 'OVHcloud', 'rc': '210221',
 'capital': '55 000 MAD',
 'adresse': "Espace Porte d'Anfa, 3 rue Bab El Mansour, Casablanca, Maroc",
 'site': 'https://www.ovhcloud.com/fr-ma/', 'contact': 'https://www.ovhcloud.com/fr-ma/contact/',
 'retenu': 'OVHcloud Startup',
}
L4_5_NOTE = _t(
    "La prévisualisation technique du site n'est pas hébergée chez OVHcloud ; la concordance définitive "
    "avec le contrat d'hébergement sera assurée lors de la souscription.",
    "The technical preview of the site is not hosted with OVHcloud; final alignment with the hosting "
    "contract will be ensured once it is subscribed to.",
    'La previsualización técnica del sitio no está alojada en OVHcloud; la concordancia definitiva con '
    'el contrato de alojamiento se garantizará en el momento de la suscripción.',
    "L'anteprima tecnica del sito non è ospitata presso OVHcloud; la concordanza definitiva con il "
    "contratto di hosting sarà assicurata al momento della sottoscrizione.",
    'Die technische Vorschauversion der Website wird nicht bei OVHcloud gehostet; der endgültige Abgleich '
    'mit dem Hosting-Vertrag erfolgt bei dessen Abschluss.',
    'لا تُستضاف المعاينة التقنية للموقع لدى OVHcloud؛ وستتم المطابقة النهائية مع عقد الاستضافة عند الاشتراك فيه.',
    '本网站的技术预览版并未托管于OVHcloud；与托管合同的最终一致性将在正式签约时予以确认。',
    '사이트의 기술 미리보기는 OVHcloud에서 호스팅되지 않으며, 호스팅 계약과의 최종 일치는 가입 시 보장됩니다.',
    'Техническая предварительная версия сайта не размещена на хостинге OVHcloud; окончательное '
    'соответствие договору хостинга будет обеспечено при его оформлении.')

# ------------------------------------------------------------------ 4.6 autres dispositions
L4_6_H = _t('Autres dispositions', 'Other provisions', 'Otras disposiciones', 'Altre disposizioni',
            'Weitere Bestimmungen', 'أحكام أخرى', '其他条款', '기타 조항', 'Прочие положения')

L4_6_PI_H = _t('Propriété intellectuelle', 'Intellectual property', 'Propiedad intelectual',
               'Proprietà intellettuale', 'Geistiges Eigentum', 'الملكية الفكرية',
               '知识产权', '지적 재산권', 'Интеллектуальная собственность')
L4_6_PI_P = [
 _t('Les textes, photographies, vidéos, illustrations, logos et éléments graphiques appartiennent à '
    'LE GRAND ALCAZAR S.A.R.L. ou à leurs titulaires respectifs et sont protégés par la législation applicable.',
    'The texts, photographs, videos, illustrations, logos and graphic elements belong to LE GRAND ALCAZAR '
    "S.A.R.L. or to their respective rights holders and are protected under applicable legislation.",
    'Los textos, fotografías, vídeos, ilustraciones, logotipos y elementos gráficos pertenecen a LE GRAND '
    'ALCAZAR S.A.R.L. o a sus respectivos titulares y están protegidos por la legislación aplicable.',
    'I testi, le fotografie, i video, le illustrazioni, i loghi e gli elementi grafici appartengono a LE '
    'GRAND ALCAZAR S.A.R.L. o ai rispettivi titolari e sono protetti dalla legislazione applicabile.',
    'Texte, Fotografien, Videos, Illustrationen, Logos und grafische Elemente gehören LE GRAND ALCAZAR '
    'S.A.R.L. oder den jeweiligen Rechteinhabern und sind durch die geltenden Rechtsvorschriften geschützt.',
    'إن النصوص والصور الفوتوغرافية والفيديوهات والرسوم التوضيحية والشعارات والعناصر الرسومية ملك لشركة '
    'LE GRAND ALCAZAR S.A.R.L. أو لأصحابها المعنيين، وهي محمية بموجب التشريع المعمول به.',
    '本网站上的文字、摄影作品、视频、插图、标志及图形元素归LE GRAND ALCAZAR S.A.R.L.或其各自权利人所有，并受相关法律保护。',
    '텍스트, 사진, 영상, 삽화, 로고 및 그래픽 요소는 LE GRAND ALCAZAR S.A.R.L. 또는 각 권리자의 소유이며 '
    '관련 법률에 의해 보호됩니다.',
    'Тексты, фотографии, видео, иллюстрации, логотипы и графические элементы принадлежат LE GRAND ALCAZAR '
    'S.A.R.L. или их соответствующим правообладателям и защищены действующим законодательством.'),
 _t('Leur reproduction ou exploitation est soumise aux autorisations nécessaires, sous réserve des '
    'exceptions légales.',
    'Their reproduction or use is subject to the necessary authorisations, subject to legal exceptions.',
    'Su reproducción o explotación está sujeta a las autorizaciones necesarias, salvo las excepciones legales.',
    'La loro riproduzione o il loro utilizzo sono soggetti alle necessarie autorizzazioni, salve le eccezioni '
    'di legge.',
    'Ihre Vervielfältigung oder Nutzung bedarf der erforderlichen Genehmigungen, vorbehaltlich gesetzlicher '
    'Ausnahmen.',
    'يخضع استنساخها أو استغلالها للحصول على التراخيص اللازمة، مع مراعاة الاستثناءات القانونية.',
    '对其进行复制或利用须取得必要授权，法律另有例外规定的除外。',
    '이를 복제하거나 이용하려면 필요한 허가를 받아야 하며, 법률상 예외는 별도로 적용됩니다.',
    'Их воспроизведение или использование требует необходимых разрешений, за исключением случаев, '
    'предусмотренных законом.'),
 _t('Les marques et distinctions de tiers restent la propriété de leurs titulaires.',
    'Third-party trademarks and awards remain the property of their respective holders.',
    'Las marcas y distinciones de terceros siguen siendo propiedad de sus titulares.',
    'I marchi e i riconoscimenti di terzi restano di proprietà dei rispettivi titolari.',
    'Marken und Auszeichnungen Dritter bleiben Eigentum ihrer jeweiligen Inhaber.',
    'وتبقى العلامات والتكريمات الخاصة بالغير ملكًا لأصحابها.',
    '第三方的商标及荣誉称号仍归其各自所有者所有。',
    '제3자의 상표 및 수상 내역은 각 권리자의 소유로 유지됩니다.',
    'Товарные знаки и награды третьих лиц остаются собственностью их правообладателей.'),
]

L4_6_INFO_H = _t('Informations du site', 'Information on the site', 'Información del sitio',
                  'Informazioni del sito', 'Angaben zur Website', 'معلومات الموقع',
                  '网站信息', '사이트 정보', 'Информация о сайте')
L4_6_INFO_P = [
 _t('Le Grand Alcazar s\'efforce de présenter des informations exactes et actualisées.',
    'Le Grand Alcazar strives to present accurate and up-to-date information.',
    'Le Grand Alcazar se esfuerza por presentar información exacta y actualizada.',
    'Le Grand Alcazar si impegna a presentare informazioni esatte e aggiornate.',
    'Le Grand Alcazar bemüht sich, genaue und aktuelle Informationen bereitzustellen.',
    'يحرص «Le Grand Alcazar» على تقديم معلومات دقيقة ومحدَّثة.',
    'Le Grand Alcazar致力于提供准确、最新的信息。',
    'Le Grand Alcazar는 정확하고 최신의 정보를 제공하기 위해 노력합니다.',
    'Le Grand Alcazar стремится предоставлять точную и актуальную информацию.'),
 _t('Les tarifs, disponibilités et conditions applicables sont ceux communiqués et acceptés lors de la '
    'réservation.',
    'The rates, availability and conditions that apply are those communicated and accepted at the time '
    'of booking.',
    'Las tarifas, disponibilidad y condiciones aplicables son las comunicadas y aceptadas en el momento '
    'de la reserva.',
    'Le tariffe, la disponibilità e le condizioni applicabili sono quelle comunicate e accettate al '
    'momento della prenotazione.',
    'Es gelten die Preise, Verfügbarkeiten und Bedingungen, die bei der Buchung mitgeteilt und akzeptiert '
    'werden.',
    'الأسعار والتوفر والشروط المعمول بها هي تلك المُبلَّغ عنها والمقبولة عند الحجز.',
    '适用的价格、可预订情况及条款，均以预订时所告知并接受的内容为准。',
    '적용되는 요금, 예약 가능 여부 및 조건은 예약 시 안내되고 동의된 내용을 따릅니다.',
    'Применимые тарифы, наличие мест и условия — это те, что были сообщены и приняты при бронировании.'),
 _t('Certaines prestations peuvent faire intervenir des partenaires ; leurs modalités sont précisées lors '
    'de la réservation.',
    'Some services may involve partners; their terms are specified at the time of booking.',
    'Algunas prestaciones pueden implicar la intervención de socios; sus condiciones se precisan en el '
    'momento de la reserva.',
    'Alcune prestazioni possono coinvolgere dei partner; le relative modalità vengono precisate al '
    'momento della prenotazione.',
    'Bei manchen Leistungen können Partner beteiligt sein; deren Bedingungen werden bei der Buchung '
    'mitgeteilt.',
    'قد تستدعي بعض الخدمات تدخل شركاء؛ وتُحدَّد كيفياتها عند الحجز.',
    '部分服务可能涉及合作伙伴，其具体条款将在预订时另行说明。',
    '일부 서비스는 파트너사가 관여할 수 있으며, 그 조건은 예약 시 안내됩니다.',
    'Некоторые услуги могут предоставляться с участием партнёров; их условия уточняются при бронировании.'),
]

L4_6_EXT_H = _t('Services externes', 'External services', 'Servicios externos',
                'Servizi esterni', 'Externe Dienste', 'الخدمات الخارجية',
                '外部服务', '외부 서비스', 'Внешние сервисы')
L4_6_EXT_P = _t(
    'Le site peut comporter des liens vers HotelRunner, les plateformes d\'avis, les réseaux sociaux et '
    'les services de messagerie. Ces services disposent de leurs propres conditions et politiques de '
    'confidentialité.',
    'The site may include links to HotelRunner, review platforms, social networks and messaging services. '
    'These services have their own terms and privacy policies.',
    'El sitio puede incluir enlaces a HotelRunner, plataformas de opiniones, redes sociales y servicios '
    'de mensajería. Estos servicios cuentan con sus propias condiciones y políticas de privacidad.',
    'Il sito può contenere link verso HotelRunner, le piattaforme di recensioni, i social network e i '
    'servizi di messaggistica. Tali servizi dispongono di proprie condizioni e politiche sulla privacy.',
    'Die Website kann Links zu HotelRunner, Bewertungsplattformen, sozialen Netzwerken und '
    'Messaging-Diensten enthalten. Diese Dienste verfügen über eigene Bedingungen und '
    'Datenschutzrichtlinien.',
    'قد يتضمن الموقع روابط نحو HotelRunner ومنصات التقييم والشبكات الاجتماعية وخدمات المراسلة. وتخضع هذه '
    'الخدمات لشروطها وسياسات الخصوصية الخاصة بها.',
    '本网站可能包含指向HotelRunner、点评平台、社交网络及即时通讯服务的链接。上述服务均有其各自的条款与隐私政策。',
    '본 사이트에는 HotelRunner, 리뷰 플랫폼, 소셜 네트워크 및 메신저 서비스로의 링크가 포함될 수 있습니다. '
    '이러한 서비스는 자체 약관 및 개인정보처리방침을 따릅니다.',
    'Сайт может содержать ссылки на HotelRunner, платформы отзывов, социальные сети и сервисы обмена '
    'сообщениями. Эти сервисы имеют собственные условия использования и политики конфиденциальности.')

L4_6_RGPD_H = _t('Protection des données', 'Data protection', 'Protección de datos',
                  'Protezione dei dati', 'Datenschutz', 'حماية المعطيات',
                  '数据保护', '개인정보 보호', 'Защита данных')
L4_6_RGPD_P = _t(
    "Référence générale à la législation marocaine relative à la protection des données personnelles, "
    "notamment la loi n° 09-08.",
    "General reference to Moroccan legislation on the protection of personal data, in particular Law No. "
    "09-08.",
    'Referencia general a la legislación marroquí relativa a la protección de datos personales, en '
    'particular la ley n.º 09-08.',
    'Riferimento generale alla normativa marocchina relativa alla protezione dei dati personali, in '
    'particolare la legge n. 09-08.',
    'Allgemeiner Verweis auf die marokkanische Gesetzgebung zum Schutz personenbezogener Daten, '
    'insbesondere das Gesetz Nr. 09-08.',
    'إشارة عامة إلى التشريع المغربي المتعلق بحماية المعطيات ذات الطابع الشخصي، ولا سيما القانون رقم 09-08.',
    '一般性参照摩洛哥关于个人数据保护的相关立法，尤其是第09-08号法律。',
    '모로코의 개인정보 보호 관련 법령, 특히 제09-08호 법률을 일반적으로 참조합니다.',
    'Общая ссылка на марокканское законодательство о защите персональных данных, в частности на Закон '
    '№ 09-08.')
L4_6_RGPD_LINK = _t('Consulter la politique de confidentialité.', 'Read the privacy policy.',
                     'Consultar la política de privacidad.', "Consultare l'informativa sulla privacy.",
                     'Datenschutzerklärung lesen.', 'الاطلاع على سياسة الخصوصية.',
                     '查看隐私政策。', '개인정보처리방침 보기.', 'Ознакомиться с политикой конфиденциальности.')

L4_6_COOKIES_H = _t('Cookies', 'Cookies', 'Cookies', 'Cookie', 'Cookies', 'ملفات تعريف الارتباط',
                     'Cookie（网络跟踪技术）', '쿠키', 'Файлы cookie')
L4_6_COOKIES_LINK = _t('Consulter la politique de cookies et le gestionnaire de préférences.',
                        'Read the cookie policy and manage your preferences.',
                        'Consultar la política de cookies y el gestor de preferencias.',
                        'Consultare la cookie policy e il gestore delle preferenze.',
                        'Cookie-Richtlinie lesen und Einstellungen verwalten.',
                        'الاطلاع على سياسة ملفات تعريف الارتباط وإدارة التفضيلات.',
                        '查看Cookie政策并管理您的偏好设置。', '쿠키 정책 확인 및 설정 관리하기.',
                        'Ознакомиться с политикой использования файлов cookie и настройками.')

L4_6_CGV_H = _t('Conditions générales de vente', 'Terms and conditions of sale', 'Condiciones generales de venta',
                 'Condizioni generali di vendita', 'Allgemeine Geschäftsbedingungen', 'الشروط العامة للبيع',
                 '销售总条款', '일반 판매 약관', 'Общие условия продажи')
L4_6_CGV_LINK = _t('Consulter les conditions générales de vente.', 'Read the terms and conditions of sale.',
                    'Consultar las condiciones generales de venta.', 'Consultare le condizioni generali di vendita.',
                    'Allgemeine Geschäftsbedingungen lesen.', 'الاطلاع على الشروط العامة للبيع.',
                    '查看销售总条款。', '일반 판매 약관 보기.', 'Ознакомиться с общими условиями продажи.')

L4_6_LAW_H = _t('Droit applicable', 'Governing law', 'Derecho aplicable', 'Legge applicabile',
                'Anwendbares Recht', 'القانون المعمول به', '适用法律', '준거법', 'Применимое право')
L4_6_LAW_P = _t(
    'Droit marocain, sans préjudice des dispositions impératives applicables.',
    'Moroccan law, without prejudice to any applicable mandatory provisions.',
    'Derecho marroquí, sin perjuicio de las disposiciones imperativas aplicables.',
    'Legge marocchina, fatte salve le disposizioni imperative applicabili.',
    'Marokkanisches Recht, unbeschadet geltender zwingender Bestimmungen.',
    'القانون المغربي، دون الإخلال بالأحكام الآمرة المعمول بها.',
    '适用摩洛哥法律，但不影响其他适用强制性规定的效力。',
    '모로코 법률이 적용되며, 적용 가능한 강행 규정의 효력에는 영향을 미치지 않습니다.',
    'Марокканское право, без ущерба для применимых императивных норм.')

L4_6_CONTACT_H = _t('Contact', 'Contact', 'Contacto', 'Contatto', 'Kontakt', 'التواصل',
                     '联系方式', '연락처', 'Контакты')
L4_6_CONTACT_P = _t(
    'Coordonnées officielles de la société : voir ci-dessus (§4.1).',
    "The company's official contact details: see above (§4.1).",
    'Datos de contacto oficiales de la sociedad: véase más arriba (§4.1).',
    'Recapiti ufficiali della società: vedi sopra (§4.1).',
    'Offizielle Kontaktdaten der Gesellschaft: siehe oben (§4.1).',
    'بيانات التواصل الرسمية للشركة: انظر أعلاه (§4.1).',
    '公司官方联系方式：参见上文（§4.1）。',
    '회사의 공식 연락처: 위 §4.1을 참조하십시오.',
    'Официальные контактные данные компании: см. выше (§4.1).')

# ------------------------------------------------------------------ footer : liens légaux
# Nouvelle rangée de liens légaux (absente jusqu'ici du footer()) — cahier §4/§5/§7/§8, 9 langues.
FOOTER_LEGAL_H = _t('Informations légales', 'Legal', 'Información legal', 'Informazioni legali',
                     'Rechtliches', 'معلومات قانونية', '法律信息', '법적 정보', 'Юридическая информация')
FOOTER_LEGAL_MENTIONS = LEGAL_TITLE
FOOTER_LEGAL_CGV = _t('Conditions générales de vente', 'Terms & conditions', 'Condiciones generales de venta',
                       'Condizioni generali di vendita', 'AGB', 'الشروط العامة للبيع',
                       '销售总条款', '일반 판매 약관', 'Общие условия продажи')
FOOTER_LEGAL_CONFIDENTIALITE = _t('Politique de confidentialité', 'Privacy policy', 'Política de privacidad',
                                   'Informativa sulla privacy', 'Datenschutzerklärung', 'سياسة الخصوصية',
                                   '隐私政策', '개인정보처리방침', 'Политика конфиденциальности')
FOOTER_LEGAL_COOKIES = _t('Politique de cookies', 'Cookie policy', 'Política de cookies',
                           'Cookie policy', 'Cookie-Richtlinie', 'سياسة ملفات تعريف الارتباط',
                           'Cookie政策', '쿠키 정책', 'Политика cookie')
FOOTER_LEGAL_MANAGE_COOKIES = _t('Gérer mes cookies', 'Manage cookies', 'Gestionar mis cookies',
                                  'Gestisci i cookie', 'Cookie-Einstellungen', 'إدارة ملفات تعريف الارتباط',
                                  '管理Cookie设置', '쿠키 설정 관리', 'Настройки cookie')
