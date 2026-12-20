# -*- coding: utf-8 -*-
"""Cahier v8 §5 — Conditions générales de vente (hébergement + prestations complémentaires),
9 langues. Contenu rédigé à partir des conditions communiquées et validées commercialement par
la direction (cf. FINAL_V8_SPECIFICATIONS.md §5) — aucun audit juridique/fiscal, aucune donnée
inventée, aucune mention de travail laissée dans le texte destiné aux voyageurs.

Structure : chaque article est un tuple (numéro, titre_t, blocs) où blocs est une liste de
('p', texte_t) | ('ul', [texte_t, ...]) | ('table', [(col1_t, col2_t), ...]).
"""
from commercial import LANGS, cgv_t as _t

CGV_SURTITRE = _t('Conditions générales de vente', 'Terms and conditions of sale',
                   'Condiciones generales de venta', 'Condizioni generali di vendita',
                   'Allgemeine Geschäftsbedingungen', 'الشروط العامة للبيع',
                   '销售总条款', '일반 판매 약관', 'Общие условия продажи')
CGV_TITLE = _t('Conditions générales de vente', 'Terms & Conditions of Sale',
               'Condiciones generales de venta', 'Condizioni generali di vendita',
               'Allgemeine Geschäftsbedingungen', 'الشروط العامة للبيع',
               '销售总条款', '일반 판매 약관', 'Общие условия продажи')
CGV_TAG = _t("Hébergement et prestations complémentaires du Riad Le Grand Alcazar.",
             'Accommodation and complementary services at Riad Le Grand Alcazar.',
             'Alojamiento y prestaciones complementarias del Riad Le Grand Alcazar.',
             'Soggiorno e prestazioni complementari del Riad Le Grand Alcazar.',
             'Unterkunft und ergänzende Leistungen im Riad Le Grand Alcazar.',
             'الإقامة والخدمات التكميلية برياض Le Grand Alcazar.',
             'Le Grand Alcazar里亚德的住宿及附加服务。',
             'Le Grand Alcazar 리아드의 숙박 및 부대 서비스.',
             'Проживание и дополнительные услуги в риаде Le Grand Alcazar.')
CGV_VERSION_LABEL = _t('Version en vigueur', 'Current version', 'Versión vigente', 'Versione in vigore',
                        'Gültige Fassung', 'النسخة السارية', '现行版本', '현행 버전', 'Действующая версия')
CGV_VERSION_DATE = '20 décembre 2026'
CGV_VERSION_DATE_DISPLAY = _t(
    '20 décembre 2026',
    'December 20, 2026',
    '20 de diciembre de 2026',
    '20 dicembre 2026',
    '20. Dezember 2026',
    '20 ديسمبر 2026',
    '2026年12月20日',
    '2026년 12월 20일',
    '20 декабря 2026 г.')
CGV_INTRO = _t(
    "Les présentes conditions générales de vente régissent les réservations directes auprès du "
    "Riad Le Grand Alcazar — hébergement (Partie 1) et prestations complémentaires (Partie 2).",
    "These terms and conditions of sale govern direct bookings with Riad Le Grand Alcazar — "
    "accommodation (Part 1) and complementary services (Part 2).",
    "Las presentes condiciones generales de venta rigen las reservas directas en el Riad Le Grand "
    "Alcazar — alojamiento (Parte 1) y prestaciones complementarias (Parte 2).",
    "Le presenti condizioni generali di vendita disciplinano le prenotazioni dirette presso il Riad "
    "Le Grand Alcazar — soggiorno (Parte 1) e prestazioni complementari (Parte 2).",
    "Diese Allgemeinen Geschäftsbedingungen regeln Direktbuchungen beim Riad Le Grand Alcazar — "
    "Unterkunft (Teil 1) und ergänzende Leistungen (Teil 2).",
    "تنظم هذه الشروط العامة للبيع الحجوزات المباشرة لدى رياض Le Grand Alcazar — الإقامة (الجزء 1) "
    "والخدمات التكميلية (الجزء 2).",
    "本销售总条款适用于Le Grand Alcazar里亚德的直接预订——住宿（第一部分）及附加服务（第二部分）。",
    "본 일반 판매 약관은 Le Grand Alcazar 리아드의 직접 예약 — 숙박(제1부) 및 부대 서비스(제2부) — 에 "
    "적용됩니다.",
    "Настоящие общие условия продажи регулируют прямые бронирования в риаде Le Grand Alcazar — "
    "проживание (часть 1) и дополнительные услуги (часть 2).")
CGV_PART1_H = _t('Partie 1 — Hébergement (articles 1 à 25)', 'Part 1 — Accommodation (articles 1 to 25)',
                  'Parte 1 — Alojamiento (artículos 1 a 25)', 'Parte 1 — Soggiorno (articoli 1-25)',
                  'Teil 1 — Unterkunft (Artikel 1 bis 25)', 'الجزء 1 — الإقامة (المواد 1 إلى 25)',
                  '第一部分——住宿（第1至25条）', '제1부 — 숙박(제1조~제25조)',
                  'Часть 1 — Проживание (статьи 1–25)')
CGV_PART2_H = _t('Partie 2 — Prestations complémentaires (articles 26 à 44)',
                  'Part 2 — Complementary services (articles 26 to 44)',
                  'Parte 2 — Prestaciones complementarias (artículos 26 a 44)',
                  'Parte 2 — Prestazioni complementari (articoli 26-44)',
                  'Teil 2 — Ergänzende Leistungen (Artikel 26 bis 44)',
                  'الجزء 2 — الخدمات التكميلية (المواد 26 إلى 44)',
                  '第二部分——附加服务（第26至44条）', '제2부 — 부대 서비스(제26조~제44조)',
                  'Часть 2 — Дополнительные услуги (статьи 26–44)')
CGV_SOMMAIRE_H = _t('Sommaire', 'Contents', 'Índice', 'Sommario', 'Inhalt', 'الفهرس', '目录', '목차', 'Содержание')

ART = _t('Article', 'Article', 'Artículo', 'Articolo', 'Artikel', 'المادة', '第 条', '제 조', 'Статья')

# ================================================================== PARTIE 1 — HÉBERGEMENT (1-25)
ARTICLES_HEBERGEMENT = []
def _a(num, title, blocks):
    ARTICLES_HEBERGEMENT.append((num, title, blocks))

_a(1, _t('Identification', 'Identification', 'Identificación', 'Identificazione', 'Identifikation',
         'التعريف', '身份信息', '신원 정보', 'Идентификация'), [
    ('p', _t(
        "LE GRAND ALCAZAR S.A.R.L. exploite le Riad Le Grand Alcazar, maison d'hôtes classée 1ère "
        "catégorie (décision n° 17 du 20 mai 2021, Délégation Régionale du Tourisme à Fès), sous "
        "l'autorisation d'exploitation n° 19/65 474 du 31 janvier 2019 (Fès – Médina). L'identité "
        "complète de l'éditeur figure dans les mentions légales.",
        "LE GRAND ALCAZAR S.A.R.L. operates Riad Le Grand Alcazar, a guesthouse classified 1st "
        "category (classification decision no. 17 of May 20, 2021, Regional Tourism Delegation of "
        "Fès), under operating licence no. 19/65 474 of January 31, 2019 (Fès – Médina). The "
        "publisher's full identity appears in the legal notice.",
        "LE GRAND ALCAZAR S.A.R.L. explota el Riad Le Grand Alcazar, casa de huéspedes clasificada "
        "de 1.ª categoría (decisión de clasificación n.º 17 de 20 de mayo de 2021, Delegación "
        "Regional de Turismo de Fez), bajo la autorización de explotación n.º 19/65 474 de 31 de "
        "enero de 2019 (Fez – Medina). La identidad completa del editor figura en el aviso legal.",
        "LE GRAND ALCAZAR S.A.R.L. gestisce il Riad Le Grand Alcazar, maison d'hôtes classificata "
        "1ª categoria (decisione di classificazione n. 17 del 20 maggio 2021, Delegazione Regionale "
        "del Turismo di Fes), sotto l'autorizzazione all'esercizio n. 19/65 474 del 31 gennaio 2019 "
        "(Fes – Medina). L'identità completa dell'editore figura nelle note legali.",
        "LE GRAND ALCAZAR S.A.R.L. betreibt das Riad Le Grand Alcazar, ein als 1. Kategorie "
        "eingestuftes Gästehaus (Einstufungsbescheid Nr. 17 vom 20. Mai 2021, Regionale "
        "Tourismusdelegation Fès), unter der Betriebsgenehmigung Nr. 19/65 474 vom 31. Januar 2019 "
        "(Fès – Medina). Die vollständigen Angaben zum Betreiber finden sich im Impressum.",
        "تدير شركة LE GRAND ALCAZAR S.A.R.L. رياض Le Grand Alcazar، وهو دار ضيافة مصنفة في الصنف الأول "
        "(قرار التصنيف رقم 17 بتاريخ 20 ماي 2021، المندوبية الجهوية للسياحة بفاس)، بموجب رخصة "
        "الاستغلال رقم 19/65 474 بتاريخ 31 يناير 2019 (فاس – المدينة). وترد الهوية الكاملة للناشر في "
        "الإشعار القانوني.",
        "LE GRAND ALCAZAR S.A.R.L.负责运营Le Grand Alcazar里亚德，该客栈获评一级（分类决定书编号17，"
        "2021年5月20日，非斯地区旅游局），并持有编号19/65 474、2019年1月31日颁发的经营许可证（非斯——麦地那）。"
        "发布者的完整身份信息载于法律声明页。",
        "LE GRAND ALCAZAR S.A.R.L.는 1등급으로 분류된 게스트하우스(2021년 5월 20일자 등급 분류 결정 "
        "제17호, 페스 지역 관광청) Le Grand Alcazar 리아드를 운영하며, 2019년 1월 31일자 영업 허가 "
        "제19/65 474호(페스 - 메디나)에 따라 운영됩니다. 발행인의 전체 신원 정보는 법적 고지에 명시되어 "
        "있습니다.",
        "Компания LE GRAND ALCAZAR S.A.R.L. управляет риадом Le Grand Alcazar — гостевым домом "
        "1-й категории (решение о классификации № 17 от 20 мая 2021 г., Региональное управление "
        "по туризму Феса) на основании разрешения на эксплуатацию № 19/65 474 от 31 января 2019 г. "
        "(Фес – Медина). Полные данные издателя указаны в юридической информации.")),
])

_a(2, _t("Champ d'application", 'Scope', 'Ámbito de aplicación', 'Ambito di applicazione',
         'Anwendungsbereich', 'نطاق التطبيق', '适用范围', '적용 범위', 'Сфера применения'), [
    ('p', _t(
        "Les présentes conditions concernent principalement les réservations effectuées directement "
        "auprès du riad.",
        "These terms mainly concern bookings made directly with the riad.",
        "Las presentes condiciones conciernen principalmente a las reservas realizadas directamente "
        "con el riad.",
        "Le presenti condizioni riguardano principalmente le prenotazioni effettuate direttamente "
        "presso il riad.",
        "Diese Bedingungen betreffen in erster Linie Buchungen, die direkt beim Riad vorgenommen "
        "werden.",
        "تتعلق هذه الشروط بالأساس بالحجوزات التي تتم مباشرة لدى الرياض.",
        "本条款主要适用于直接向本里亚德预订的情形。",
        "본 약관은 주로 리아드에 직접 예약한 경우에 적용됩니다.",
        "Настоящие условия касаются главным образом бронирований, сделанных непосредственно в "
        "риаде.")),
    ('p', _t(
        "Les réservations effectuées auprès d'agences ou de plateformes sont soumises aux conditions "
        "particulières acceptées auprès de ces intermédiaires ; celles-ci prévalent en cas de "
        "divergence, sous réserve des dispositions légales impératives.",
        "Bookings made through agencies or platforms are subject to the specific terms accepted with "
        "those intermediaries; those terms prevail in the event of any discrepancy, subject to "
        "mandatory legal provisions.",
        "Las reservas realizadas a través de agencias o plataformas están sujetas a las condiciones "
        "particulares aceptadas con dichos intermediarios; estas prevalecen en caso de discrepancia, "
        "sin perjuicio de las disposiciones legales imperativas.",
        "Le prenotazioni effettuate tramite agenzie o piattaforme sono soggette alle condizioni "
        "particolari accettate con tali intermediari; queste prevalgono in caso di divergenza, fatte "
        "salve le disposizioni di legge imperative.",
        "Buchungen über Agenturen oder Plattformen unterliegen den bei diesen Vermittlern akzeptierten "
        "besonderen Bedingungen; diese haben im Falle von Abweichungen Vorrang, vorbehaltlich "
        "zwingender gesetzlicher Bestimmungen.",
        "تخضع الحجوزات التي تتم عبر الوكالات أو المنصات للشروط الخاصة المقبولة لدى هؤلاء الوسطاء، "
        "وتُغلَّب هذه الأخيرة عند التعارض، مع مراعاة الأحكام القانونية الآمرة.",
        "通过代理商或平台完成的预订，适用于与该中介机构约定的特别条款；若有冲突，以该特别条款为准，但不影响"
        "强制性法律规定的效力。",
        "여행사나 플랫폼을 통해 이루어진 예약은 해당 중개업체와 합의된 특별 조건이 적용되며, 상충될 경우 "
        "강행 법규의 효력을 저해하지 않는 범위 내에서 그 특별 조건이 우선합니다.",
        "Бронирования через агентства или платформы регулируются особыми условиями, принятыми с этими "
        "посредниками; в случае расхождений эти условия имеют приоритет, без ущерба для императивных "
        "норм законодательства.")),
])

_a(3, _t('Réservation et confirmation', 'Booking and confirmation', 'Reserva y confirmación',
         'Prenotazione e conferma', 'Buchung und Bestätigung', 'الحجز والتأكيد',
         '预订与确认', '예약 및 확정', 'Бронирование и подтверждение'), [
    ('p', _t(
        "La réservation est soumise à disponibilité ; elle est confirmée après réception du paiement "
        "ou de la garantie exigée.",
        "Booking is subject to availability; it is confirmed upon receipt of the required payment or "
        "guarantee.",
        "La reserva está sujeta a disponibilidad; se confirma tras la recepción del pago o de la "
        "garantía exigida.",
        "La prenotazione è soggetta a disponibilità; viene confermata dopo la ricezione del pagamento "
        "o della garanzia richiesta.",
        "Die Buchung erfolgt vorbehaltlich Verfügbarkeit und wird nach Eingang der erforderlichen "
        "Zahlung oder Garantie bestätigt.",
        "يخضع الحجز للتوفر، ويُؤكَّد بعد استلام الأداء أو الضمان المطلوب.",
        "预订须视房态而定，收到所需付款或担保后方予确认。",
        "예약은 객실 상황에 따라 달라지며, 필요한 결제 또는 보증금 수령 후 확정됩니다.",
        "Бронирование осуществляется при наличии мест; оно подтверждается после получения требуемой "
        "оплаты или гарантии.")),
    ('p', _t(
        "Le client s'engage à communiquer des informations exactes concernant son identité, les "
        "dates de séjour, le nombre de voyageurs et l'âge des enfants.",
        "The guest undertakes to provide accurate information regarding their identity, the dates of "
        "stay, the number of travellers and the age of any children.",
        "El cliente se compromete a comunicar información exacta sobre su identidad, las fechas de "
        "estancia, el número de viajeros y la edad de los niños.",
        "Il cliente si impegna a comunicare informazioni esatte riguardo alla propria identità, alle "
        "date del soggiorno, al numero di ospiti e all'età dei bambini.",
        "Der Gast verpflichtet sich, genaue Angaben zu seiner Identität, dem Aufenthaltszeitraum, der "
        "Anzahl der Reisenden und dem Alter etwaiger Kinder zu machen.",
        "يلتزم العميل بتقديم معلومات دقيقة بخصوص هويته وتواريخ الإقامة وعدد المسافرين وأعمار الأطفال.",
        "客人承诺提供准确的身份信息、入住日期、旅客人数及儿童年龄。",
        "투숙객은 본인의 신원, 숙박 일정, 여행자 수 및 동반 아동의 연령에 관한 정확한 정보를 제공할 것을 "
        "약속합니다.",
        "Клиент обязуется предоставить точные сведения о своей личности, датах пребывания, количестве "
        "путешественников и возрасте детей.")),
    ('p', _t(
        "Les caractéristiques, le prix et les conditions applicables sont communiqués avant tout "
        "engagement.",
        "The features, price and applicable terms are communicated before any commitment is made.",
        "Las características, el precio y las condiciones aplicables se comunican antes de cualquier "
        "compromiso.",
        "Le caratteristiche, il prezzo e le condizioni applicabili sono comunicati prima di qualsiasi "
        "impegno.",
        "Die Merkmale, der Preis und die geltenden Bedingungen werden vor jeder Verbindlichkeit "
        "mitgeteilt.",
        "تُبلَّغ الخصائص والسعر والشروط المعمول بها قبل أي التزام.",
        "相关特性、价格及适用条款将在任何预订确认之前告知。",
        "세부 사항, 가격 및 적용 조건은 어떠한 확정 이전에도 사전에 안내됩니다.",
        "Характеристики, цена и применимые условия сообщаются до принятия каких-либо обязательств.")),
])

_a(4, _t('Tarifs et inclusions', 'Rates and inclusions', 'Tarifas e inclusiones', 'Tariffe e inclusioni',
         'Preise und Leistungen', 'الأسعار والخدمات المشمولة', '价格与包含项目', '요금 및 포함 사항',
         'Тарифы и включённые услуги'), [
    ('p', _t(
        "Les tarifs sont exprimés en dirhams marocains (MAD) et varient selon les dates, les "
        "disponibilités et les conditions sélectionnées.",
        "Rates are expressed in Moroccan dirhams (MAD) and vary according to the dates, availability "
        "and conditions selected.",
        "Las tarifas se expresan en dirhams marroquíes (MAD) y varían según las fechas, la "
        "disponibilidad y las condiciones seleccionadas.",
        "Le tariffe sono espresse in dirham marocchini (MAD) e variano in base alle date, alla "
        "disponibilità e alle condizioni selezionate.",
        "Die Preise sind in marokkanischen Dirham (MAD) angegeben und variieren je nach Datum, "
        "Verfügbarkeit und gewählten Bedingungen.",
        "تُحدَّد الأسعار بالدرهم المغربي (MAD) وتتفاوت حسب التواريخ والتوفر والشروط المختارة.",
        "价格以摩洛哥迪拉姆（MAD）标示，并依据日期、房态及所选条件而有所不同。",
        "요금은 모로코 디르함(MAD)으로 표시되며, 날짜와 예약 가능 여부 및 선택한 조건에 따라 달라집니다.",
        "Тарифы указаны в марокканских дирхамах (MAD) и варьируются в зависимости от дат, наличия "
        "мест и выбранных условий.")),
    ('p', _t(
        "Le petit-déjeuner est systématiquement inclus, servi de 7h à 12h. L'accès au bassin de "
        "fraîcheur est inclus pour les résidents. Les autres prestations sont facturées séparément, "
        "sauf inclusion expresse.",
        "Breakfast is always included, served from 7am to noon. Access to the plunge pool is "
        "included for residents. Other services are billed separately, unless expressly included.",
        "El desayuno está siempre incluido, servido de 7h a 12h. El acceso a la piscina refrescante "
        "está incluido para los residentes. Las demás prestaciones se facturan por separado, salvo "
        "inclusión expresa.",
        "La colazione è sempre inclusa, servita dalle 7 alle 12. L'accesso alla piscina rinfrescante "
        "è incluso per i residenti. Le altre prestazioni sono fatturate separatamente, salvo "
        "inclusione espressa.",
        "Das Frühstück ist stets inbegriffen und wird von 7 bis 12 Uhr serviert. Der Zugang zum "
        "Erfrischungsbecken ist für Hausgäste inbegriffen. Andere Leistungen werden gesondert "
        "berechnet, sofern nicht ausdrücklich enthalten.",
        "تشمل الإقامة دومًا الإفطار، ويُقدَّم من الساعة 7 إلى 12. ويشمل أيضًا ولوج حوض الاستجمام "
        "مجانًا للمقيمين. أما باقي الخدمات فتُحتسب على حدة، ما لم يُنص صراحة على شمولها.",
        "早餐始终包含在内，供应时间为7点至12点。清凉泳池的使用对住客免费开放。其他服务项目除非明确说明包含，"
        "否则均另行收费。",
        "조식은 항상 포함되며 오전 7시부터 정오까지 제공됩니다. 쿨링 풀 이용은 투숙객에게 포함되어 "
        "제공됩니다. 그 외 서비스는 별도로 명시되지 않는 한 추가 요금이 청구됩니다.",
        "Завтрак всегда включён и подаётся с 7:00 до 12:00. Доступ к бассейну для охлаждения "
        "включён для проживающих гостей. Прочие услуги оплачиваются отдельно, если иное прямо не "
        "указано.")),
    ('p', _t(
        "HotelRunner gère exclusivement les tarifs et disponibilités des hébergements ; aucun "
        "système tarifaire parallèle n'est mis en place.",
        "HotelRunner exclusively manages accommodation rates and availability; no parallel pricing "
        "system is used.",
        "HotelRunner gestiona exclusivamente las tarifas y la disponibilidad del alojamiento; no "
        "existe ningún sistema tarifario paralelo.",
        "HotelRunner gestisce in esclusiva le tariffe e la disponibilità degli alloggi; non viene "
        "utilizzato alcun sistema tariffario parallelo.",
        "Die Preise und Verfügbarkeiten der Unterkünfte werden ausschließlich über HotelRunner "
        "verwaltet; es besteht kein paralleles Preissystem.",
        "تتولى منصة HotelRunner حصريًا إدارة أسعار وتوفر الإقامة؛ ولا يُعتمد أي نظام تسعير مواز.",
        "住宿价格及可订情况完全由HotelRunner统一管理，不存在任何平行报价体系。",
        "숙박 요금 및 예약 가능 여부는 전적으로 HotelRunner를 통해 관리되며, 별도의 병행 요금 체계는 "
        "운영되지 않습니다.",
        "Тарифы и наличие мест по размещению управляются исключительно через HotelRunner; "
        "параллельная система ценообразования отсутствует.")),
])

_a(5, _t('Taxes touristiques', 'Tourist tax', 'Tasa turística', 'Tassa di soggiorno', 'Tourismusabgabe',
         'الرسم السياحي', '旅游税', '관광세', 'Туристический сбор'), [
    ('p', _t(
        "La taxe touristique s'élève à ⟦tax.adult⟧ MAD par personne âgée de 12 ans ou plus et par nuitée. Les "
        "enfants de moins de 12 ans en sont exonérés. Les taxes applicables sont communiquées avant "
        "confirmation.",
        "The tourist tax is ⟦tax.adult⟧ MAD per person aged 12 or over, per night. Children under 12 are "
        "exempt. Applicable taxes are communicated before confirmation.",
        "La tasa turística asciende a ⟦tax.adult⟧ MAD por persona de 12 años o más y por noche. Los niños "
        "menores de 12 años están exentos. Las tasas aplicables se comunican antes de la "
        "confirmación.",
        "La tassa di soggiorno ammonta a ⟦tax.adult⟧ MAD per persona di età pari o superiore a 12 anni e per "
        "notte. I bambini di età inferiore a 12 anni ne sono esentati. Le tasse applicabili sono "
        "comunicate prima della conferma.",
        "Die Tourismusabgabe beträgt ⟦tax.adult⟧ MAD pro Person ab 12 Jahren und pro Nacht. Kinder unter 12 "
        "Jahren sind davon befreit. Die geltenden Abgaben werden vor der Bestätigung mitgeteilt.",
        "يبلغ الرسم السياحي ⟦tax.adult⟧ درهمًا للشخص الواحد البالغ 12 سنة فأكثر عن كل ليلة. ويُعفى الأطفال "
        "دون 12 سنة من هذا الرسم. وتُبلَّغ الرسوم المعمول بها قبل التأكيد.",
        "旅游税为每位12岁及以上旅客每晚⟦tax.adult⟧迪拉姆。12岁以下儿童免征。适用税费将在确认预订前告知。",
        "관광세는 12세 이상 1인당 1박에 ⟦tax.adult⟧디르함입니다. 12세 미만 아동은 면제됩니다. 적용 세금은 예약 "
        "확정 전에 안내됩니다.",
        "Туристический сбор составляет ⟦tax.adult⟧ MAD с человека от 12 лет за одну ночь. Дети младше 12 лет "
        "освобождаются от сбора. Применимые сборы сообщаются до подтверждения бронирования.")),
])

_a(6, _t('Moyens de paiement', 'Means of payment', 'Medios de pago', 'Mezzi di pagamento', 'Zahlungsmittel',
         'وسائل الأداء', '付款方式', '결제 수단', 'Способы оплаты'), [
    ('p', _t(
        "Espèces, cartes Visa et Mastercard, et virement bancaire. Les frais de conversion ou frais "
        "propres à la banque du client restent à sa charge.",
        "Cash, Visa and Mastercard cards, and bank transfer. Conversion fees or charges specific to "
        "the guest's own bank remain their responsibility.",
        "Efectivo, tarjetas Visa y Mastercard, y transferencia bancaria. Los gastos de conversión o "
        "propios del banco del cliente corren por su cuenta.",
        "Contanti, carte Visa e Mastercard e bonifico bancario. Le spese di conversione o proprie "
        "della banca del cliente restano a suo carico.",
        "Barzahlung, Visa- und Mastercard-Karten sowie Banküberweisung. Umrechnungsgebühren oder "
        "bankeigene Gebühren des Gastes gehen zu dessen Lasten.",
        "الأداء نقدًا أو ببطاقتي Visa وMastercard أو بالتحويل البنكي. وتبقى مصاريف الصرف أو المصاريف "
        "الخاصة ببنك العميل على عاتقه.",
        "可使用现金、Visa及万事达卡支付，亦可银行转账。货币兑换费用或客户自身银行收取的费用由客户自行承担。",
        "현금, Visa 및 Mastercard 카드, 계좌 이체로 결제 가능합니다. 환전 수수료 또는 고객 은행 자체 "
        "수수료는 고객 부담입니다.",
        "Оплата наличными, картами Visa и Mastercard, а также банковским переводом. Комиссии за "
        "конвертацию валюты или сборы, взимаемые банком клиента, несёт сам клиент.")),
])

_a(7, _t('Garantie et paiement', 'Guarantee and payment', 'Garantía y pago', 'Garanzia e pagamento',
         'Garantie und Zahlung', 'الضمان والأداء', '担保与付款', '보증 및 결제', 'Гарантия и оплата'), [
    ('ul', [_t(
        "Tarif flexible : aucun acompte à la réservation ; une carte bancaire valide est demandée uniquement à titre de garantie ; le séjour est réglé à l'arrivée.",
        "Flexible rate: no deposit at booking; a valid bank card is required only as a guarantee; the stay is paid on arrival.",
        "Tarifa flexible: sin anticipo en la reserva; se exige una tarjeta bancaria válida únicamente como garantía; la estancia se abona a la llegada.",
        "Tariffa flessibile: nessun anticipo alla prenotazione; è richiesta una carta bancaria valida solo a titolo di garanzia; il soggiorno si salda all'arrivo.",
        "Flexibler Tarif: keine Anzahlung bei der Buchung; eine gültige Bankkarte wird ausschließlich als Garantie verlangt; der Aufenthalt wird bei Anreise bezahlt.",
        "التعريفة المرنة: لا دفعة مسبقة عند الحجز؛ تُطلب بطاقة بنكية سارية كضمان فقط؛ ويُؤدَّى ثمن الإقامة عند الوصول.",
        "灵活价格：预订时无需预付定金；仅需提供有效银行卡作为担保；住宿费用于抵达时支付。",
        "유연 요금제: 예약 시 선입금 없음; 유효한 은행 카드는 보증 용도로만 요구되며, 숙박 요금은 도착 시 결제합니다.",
        "Гибкий тариф: предоплата при бронировании не требуется; действующая банковская карта запрашивается только в качестве гарантии; проживание оплачивается по прибытии."),
        _t(
        "Tarif non remboursable : paiement intégral immédiat.",
        "Non-refundable rate: full payment immediately.",
        "Tarifa no reembolsable: pago íntegro inmediato.",
        "Tariffa non rimborsabile: pagamento integrale immediato.",
        "Nicht erstattungsfähiger Tarif: sofortige vollständige Zahlung.",
        "التعريفة غير القابلة للاسترداد: أداء فوري وكامل.",
        "不可退款价格：需立即全额付款。",
        "환불 불가 요금제: 즉시 전액 결제.",
        "Невозвратный тариф: немедленная полная оплата.")]),
    ('p', _t(
        "Les paiements et éventuels débits sont effectués conformément aux conditions acceptées et "
        "aux autorisations bancaires. Le riad ne demande jamais de numéro de carte complet ou de "
        "cryptogramme par e-mail, WhatsApp ou formulaire non sécurisé.",
        "Payments and any charges are made in accordance with the accepted terms and banking "
        "authorisations. The riad never asks for a full card number or security code by e-mail, "
        "WhatsApp or an unsecured form.",
        "Los pagos y eventuales cargos se efectúan de conformidad con las condiciones aceptadas y "
        "las autorizaciones bancarias. El riad nunca solicita el número completo de la tarjeta ni "
        "el código de seguridad por correo electrónico, WhatsApp o formulario no seguro.",
        "I pagamenti ed eventuali addebiti sono effettuati conformemente alle condizioni accettate e "
        "alle autorizzazioni bancarie. Il riad non richiede mai il numero completo della carta o il "
        "codice di sicurezza via e-mail, WhatsApp o modulo non sicuro.",
        "Zahlungen und etwaige Belastungen erfolgen gemäß den akzeptierten Bedingungen und "
        "Bankautorisierungen. Das Riad fragt niemals per E-Mail, WhatsApp oder über ein ungesichertes "
        "Formular nach der vollständigen Kartennummer oder dem Sicherheitscode.",
        "تُجرى عمليات الأداء وأي اقتطاعات محتملة وفقًا للشروط المقبولة والتفويضات البنكية. ولا يطلب "
        "الرياض أبدًا رقم البطاقة الكامل أو رمز الأمان عبر البريد الإلكتروني أو واتساب أو أي استمارة "
        "غير مؤمَّنة.",
        "付款及任何扣款均按照约定条款及银行授权进行。本里亚德绝不会通过电子邮件、WhatsApp或不安全的表单索取"
        "完整卡号或安全码。",
        "결제 및 청구는 동의된 조건과 은행 승인에 따라 이루어집니다. 리아드는 이메일, WhatsApp 또는 "
        "보안되지 않은 양식을 통해 카드 전체 번호나 보안 코드를 요구하지 않습니다.",
        "Платежи и возможные списания производятся в соответствии с принятыми условиями и "
        "банковскими авторизациями. Риад никогда не запрашивает полный номер карты или код "
        "безопасности по электронной почте, WhatsApp или через незащищённую форму.")),
])

_a(8, _t('Tarif flexible', 'Flexible rate', 'Tarifa flexible', 'Tariffa flessibile', 'Flexibler Tarif',
         'التعريفة المرنة', '灵活价格', '유연 요금제', 'Гибкий тариф'), [
    ('p', _t(
        "L'annulation est gratuite jusqu'à 00h00, heure locale de Fès, le jour situé sept jours "
        "calendaires avant la date d'arrivée. Exemple : pour une arrivée le 20 mai, l'annulation est "
        "gratuite jusqu'au 13 mai à 00h00 (minuit entre le 12 et le 13 mai).",
        "Cancellation is free until midnight local Fès time, on the day seven calendar days before "
        "the arrival date. Example: for an arrival on May 20, free cancellation runs until May 13 at "
        "midnight (between May 12 and 13).",
        "La cancelación es gratuita hasta las 00h00, hora local de Fez, el día situado siete días "
        "naturales antes de la fecha de llegada. Ejemplo: para una llegada el 20 de mayo, la "
        "cancelación es gratuita hasta el 13 de mayo a las 00h00 (medianoche entre el 12 y el 13 de "
        "mayo).",
        "La cancellazione è gratuita fino alle ore 00:00, ora locale di Fes, nel giorno situato sette "
        "giorni di calendario prima della data di arrivo. Esempio: per un arrivo il 20 maggio, la "
        "cancellazione è gratuita fino al 13 maggio alle ore 00:00 (mezzanotte tra il 12 e il 13 "
        "maggio).",
        "Die Stornierung ist bis 00:00 Uhr Ortszeit Fès an dem Tag kostenlos, der sieben "
        "Kalendertage vor dem Anreisedatum liegt. Beispiel: Bei Anreise am 20. Mai ist die "
        "Stornierung bis zum 13. Mai, 00:00 Uhr (Mitternacht zwischen dem 12. und 13. Mai), "
        "kostenlos.",
        "الإلغاء مجاني إلى غاية الساعة 00:00 بتوقيت فاس المحلي، في اليوم الواقع سبعة أيام تقويمية "
        "قبل تاريخ الوصول. مثال: بالنسبة لوصول يوم 20 ماي، يكون الإلغاء مجانيًا إلى غاية 13 ماي عند "
        "الساعة 00:00 (أي منتصف الليل بين 12 و13 ماي).",
        "免费取消截止时间为抵达日期前第七个日历日的非斯当地时间0点。例如：若预计5月20日抵达，则可在5月13日"
        "0点（即5月12日与13日之间的午夜）前免费取消。",
        "무료 취소는 도착일 기준 역산 7일째 되는 날 페스 현지 시간 자정까지 가능합니다. 예: 5월 20일 "
        "도착 예정이라면 5월 13일 자정(5월 12일과 13일 사이)까지 무료로 취소할 수 있습니다.",
        "Бесплатная отмена возможна до 00:00 по местному времени Феса в день, наступающий за семь "
        "календарных дней до даты заезда. Пример: при заезде 20 мая бесплатная отмена действует до "
        "13 мая 00:00 (полночь между 12 и 13 мая).")),
    ('p', _t(
        "Passé ce délai, le montant dû correspond à 100 % du montant de l'hébergement réservé, hors taxes touristiques non exigibles.",
        "After this deadline, the amount due is 100% of the accommodation price booked, excluding any tourist tax not yet due.",
        "Pasado este plazo, el importe adeudado corresponde al 100 % del importe del alojamiento reservado, excluidas las tasas turísticas no exigibles.",
        "Trascorso tale termine, l'importo dovuto corrisponde al 100% dell'importo del soggiorno prenotato, escluse le tasse di soggiorno non esigibili.",
        "Nach Ablauf dieser Frist entspricht der fällige Betrag 100 % des Preises der gebuchten Unterkunft, ohne nicht fällige Tourismusabgaben.",
        "بعد انقضاء هذا الأجل، يُستحق كامل مبلغ الإقامة المحجوزة (100%)، باستثناء الرسوم السياحية غير المستحقة.",
        "超过此期限，须支付所订住宿金额的100%（不含尚未产生的旅游税）。",
        "이 기한이 지나면 예약된 숙박 요금의 100%(미발생 관광세 제외)가 청구됩니다.",
        "По истечении этого срока взимается 100 % стоимости забронированного проживания, за исключением ещё не начисленного туристического сбора.")),
    ('p', _t(
        "L'annulation s'effectue par écrit ou auprès du canal de réservation initial. Toute "
        "modification est possible selon la disponibilité, le tarif et les conditions d'annulation "
        "applicables.",
        "Cancellation is made in writing or through the original booking channel. Any change is "
        "possible subject to availability, the rate and the applicable cancellation terms.",
        "La cancelación se realiza por escrito o a través del canal de reserva inicial. Cualquier "
        "modificación es posible según la disponibilidad, la tarifa y las condiciones de cancelación "
        "aplicables.",
        "La cancellazione avviene per iscritto o tramite il canale di prenotazione originario. "
        "Qualsiasi modifica è possibile in base alla disponibilità, alla tariffa e alle condizioni "
        "di cancellazione applicabili.",
        "Die Stornierung erfolgt schriftlich oder über den ursprünglichen Buchungskanal. Änderungen "
        "sind je nach Verfügbarkeit, Tarif und geltenden Stornobedingungen möglich.",
        "يتم الإلغاء كتابةً أو عبر قناة الحجز الأصلية. ويمكن إجراء أي تعديل حسب التوفر والتعريفة "
        "وشروط الإلغاء المعمول بها.",
        "取消须以书面形式或通过最初的预订渠道进行。任何变更均可根据房态、价格及相应的取消条款进行处理。",
        "취소는 서면으로 또는 최초 예약 채널을 통해 이루어집니다. 모든 변경은 객실 상황, 요금 및 적용되는 "
        "취소 조건에 따라 가능합니다.",
        "Отмена оформляется в письменном виде или через первоначальный канал бронирования. Любое "
        "изменение возможно с учётом наличия мест, тарифа и применимых условий отмены.")),
])

_a(9, _t('Tarif non remboursable', 'Non-refundable rate', 'Tarifa no reembolsable',
         'Tariffa non rimborsabile', 'Nicht erstattungsfähiger Tarif', 'التعريفة غير القابلة للاسترداد',
         '不可退款价格', '환불 불가 요금제', 'Невозвратный тариф'), [
    ('p', _t(
        "Ce tarif implique un paiement intégral immédiat. Il n'est ni modifiable ni remboursable : "
        "aucun remboursement n'est accordé en cas d'annulation, de modification demandée, de "
        "non-présentation ou de départ anticipé à l'initiative du client, sous réserve des "
        "dispositions légales impératives.",
        "This rate requires immediate payment in full. It cannot be changed or refunded: no refund "
        "is granted in the event of cancellation, a requested change, no-show, or early departure "
        "at the guest's initiative, subject to mandatory legal provisions.",
        "Esta tarifa implica el pago íntegro inmediato. No es modificable ni reembolsable: no se "
        "concede ningún reembolso en caso de cancelación, modificación solicitada, no presentación "
        "o salida anticipada por iniciativa del cliente, sin perjuicio de las disposiciones legales "
        "imperativas.",
        "Questa tariffa implica il pagamento integrale immediato. Non è modificabile né rimborsabile: "
        "nessun rimborso è concesso in caso di cancellazione, modifica richiesta, mancata "
        "presentazione o partenza anticipata su iniziativa del cliente, fatte salve le disposizioni "
        "di legge imperative.",
        "Dieser Tarif erfordert die sofortige vollständige Zahlung. Er ist weder änderbar noch "
        "erstattungsfähig: Es erfolgt keine Rückerstattung bei Stornierung, beantragter Änderung, "
        "Nichtanreise oder vorzeitiger Abreise auf Initiative des Gastes, vorbehaltlich zwingender "
        "gesetzlicher Bestimmungen.",
        "تستلزم هذه التعريفة أداءً فوريًا وكاملًا. وهي غير قابلة للتعديل أو الاسترداد: لا يُمنح أي "
        "استرداد في حال الإلغاء أو طلب التعديل أو عدم الحضور أو المغادرة المبكرة بمبادرة من العميل، "
        "مع مراعاة الأحكام القانونية الآمرة.",
        "此价格须立即全额付款，且不可变更、不可退款：若因客人原因取消、要求变更、未入住或提前离店，概不退款，"
        "但不影响强制性法律规定的效力。",
        "이 요금은 즉시 전액 결제가 필요합니다. 변경 및 환불이 불가하며, 고객의 요청에 의한 취소, 변경, "
        "노쇼 또는 조기 퇴실 시 환불되지 않습니다. 단, 강행 법규의 효력에는 영향을 미치지 않습니다.",
        "Этот тариф предполагает немедленную полную оплату. Он не подлежит изменению или возврату: "
        "возврат средств не производится в случае отмены, запрошенного изменения, неявки или "
        "досрочного отъезда по инициативе клиента, без ущерба для императивных норм "
        "законодательства.")),
])

_a(10, _t('Droit de rétractation', 'Right of withdrawal', 'Derecho de desistimiento', 'Diritto di recesso',
          'Widerrufsrecht', 'الحق في العدول', '撤回权', '철회권', 'Право на отказ'), [
    ('p', _t(
        "Conformément aux dispositions applicables aux prestations d'hébergement fournies à une date "
        "ou selon une périodicité déterminée, le droit de rétractation ne s'applique pas aux "
        "réservations d'hébergement.",
        "In accordance with the provisions applicable to accommodation services provided on a set "
        "date or at set intervals, the right of withdrawal does not apply to accommodation bookings.",
        "De conformidad con las disposiciones aplicables a las prestaciones de alojamiento prestadas "
        "en una fecha o periodicidad determinada, el derecho de desistimiento no se aplica a las "
        "reservas de alojamiento.",
        "Conformemente alle disposizioni applicabili alle prestazioni di alloggio fornite in una data "
        "o con una periodicità determinata, il diritto di recesso non si applica alle prenotazioni "
        "di alloggio.",
        "Gemäß den für Beherbergungsleistungen zu einem bestimmten Termin oder in einem bestimmten "
        "Zeitraum geltenden Bestimmungen findet das Widerrufsrecht auf Unterkunftsbuchungen keine "
        "Anwendung.",
        "طبقًا للأحكام المعمول بها بخصوص خدمات الإقامة المقدَّمة في تاريخ محدد أو وفق دورية محددة، لا "
        "ينطبق الحق في العدول على حجوزات الإقامة.",
        "根据适用于特定日期或特定周期提供的住宿服务的相关规定，撤回权不适用于住宿预订。",
        "특정 일자 또는 특정 기간에 제공되는 숙박 서비스에 적용되는 규정에 따라, 철회권은 숙박 예약에 "
        "적용되지 않습니다.",
        "В соответствии с положениями, применимыми к услугам размещения, предоставляемым на "
        "определённую дату или с определённой периодичностью, право на отказ не применяется к "
        "бронированию проживания.")),
])

_a(11, _t('Non-présentation', 'No-show', 'No presentación', 'Mancata presentazione', 'Nichtanreise',
          'عدم الحضور', '未入住（No-show）', '노쇼', 'Неявка'), [
    ('p', _t(
        "En cas de non-présentation, une indemnité de 100 % du montant de l'hébergement réservé est "
        "due, hors taxes touristiques non exigibles, déduction faite des sommes déjà versées. Les "
        "clients sont invités à signaler toute arrivée tardive ; l'hébergement peut être remis à "
        "disposition après constatation de la non-présentation.",
        "In the event of a no-show, compensation of 100% of the accommodation price booked is due, "
        "excluding any tourist tax not yet due, less any sums already paid. Guests are invited to "
        "report any late arrival; the room may be released once the no-show is confirmed.",
        "En caso de no presentación, se adeuda una indemnización del 100 % del importe del "
        "alojamiento reservado, excluidas las tasas turísticas no exigibles, deducidas las cantidades "
        "ya abonadas. Se invita a los clientes a comunicar cualquier llegada tardía; el alojamiento "
        "puede volver a ponerse a disposición tras constatarse la no presentación.",
        "In caso di mancata presentazione, è dovuta un'indennità pari al 100% dell'importo "
        "dell'alloggio prenotato, escluse le tasse di soggiorno non esigibili, dedotte le somme già "
        "versate. I clienti sono invitati a segnalare eventuali arrivi tardivi; l'alloggio può "
        "essere rimesso a disposizione dopo l'accertamento della mancata presentazione.",
        "Im Falle der Nichtanreise ist eine Entschädigung in Höhe von 100 % des Preises der gebuchten "
        "Unterkunft fällig, ohne nicht fällige Tourismusabgaben, abzüglich bereits geleisteter "
        "Zahlungen. Gäste werden gebeten, eine verspätete Ankunft mitzuteilen; die Unterkunft kann "
        "nach Feststellung der Nichtanreise erneut vergeben werden.",
        "في حال عدم الحضور، يُستحق تعويض بنسبة 100% من مبلغ الإقامة المحجوزة، باستثناء الرسوم "
        "السياحية غير المستحقة، بعد خصم المبالغ المؤداة سلفًا. ويُدعى العملاء إلى الإبلاغ عن أي وصول "
        "متأخر؛ ويمكن إعادة طرح الإقامة بعد معاينة عدم الحضور.",
        "若未入住，须支付所订住宿金额的100%赔偿金（不含尚未产生的旅游税），并扣除已付款项。建议客人提前告知"
        "任何延迟抵达情况；在确认未入住后，该房间可重新投入使用。",
        "노쇼(No-show) 발생 시 예약된 숙박 요금의 100%(미발생 관광세 제외)에서 기지급액을 차감한 금액이 "
        "위약금으로 청구됩니다. 늦은 도착 시에는 미리 알려 주시기 바라며, 노쇼가 확인되면 해당 객실은 "
        "재배정될 수 있습니다.",
        "В случае неявки взимается компенсация в размере 100 % стоимости забронированного "
        "проживания, за исключением ещё не начисленного туристического сбора, за вычетом уже "
        "внесённых сумм. Гостям предлагается сообщать о любой задержке прибытия; номер может быть "
        "вновь предложен к заселению после констатации неявки.")),
])

_a(12, _t('Départ anticipé', 'Early departure', 'Salida anticipada', 'Partenza anticipata',
          'Vorzeitige Abreise', 'المغادرة المبكرة', '提前离店', '조기 퇴실', 'Досрочный выезд'), [
    ('p', _t(
        "Lorsque le départ est à l'initiative du client, les nuitées non utilisées ne sont pas "
        "remboursées et les prestations déjà consommées restent dues, sous réserve des dispositions "
        "légales impératives.",
        "When departure is at the guest's initiative, unused nights are not refunded and services "
        "already consumed remain payable, subject to mandatory legal provisions.",
        "Cuando la salida es por iniciativa del cliente, las noches no utilizadas no se reembolsan y "
        "las prestaciones ya consumidas siguen siendo debidas, sin perjuicio de las disposiciones "
        "legales imperativas.",
        "Quando la partenza avviene su iniziativa del cliente, le notti non utilizzate non vengono "
        "rimborsate e le prestazioni già consumate restano dovute, fatte salve le disposizioni di "
        "legge imperative.",
        "Erfolgt die Abreise auf Initiative des Gastes, werden nicht genutzte Nächte nicht erstattet, "
        "und bereits in Anspruch genommene Leistungen bleiben geschuldet, vorbehaltlich zwingender "
        "gesetzlicher Bestimmungen.",
        "عندما تكون المغادرة بمبادرة من العميل، لا تُرَدّ الليالي غير المستغلة وتبقى الخدمات "
        "المستهلكة سلفًا مستحقة الأداء، مع مراعاة الأحكام القانونية الآمرة.",
        "若因客人自身原因提前离店，未入住的夜晚不予退款，已消费的服务项目仍须支付，但不影响强制性法律规定的"
        "效力。",
        "고객의 요청으로 조기 퇴실하는 경우, 사용하지 않은 숙박일은 환불되지 않으며 이미 이용한 서비스 "
        "요금은 계속 청구됩니다. 단, 강행 법규의 효력에는 영향을 미치지 않습니다.",
        "Если отъезд происходит по инициативе клиента, неиспользованные ночи не возвращаются, а уже "
        "оказанные услуги подлежат оплате, без ущерба для императивных норм законодательства.")),
])

_a(13, _t('Arrivée et départ', 'Arrival and departure', 'Llegada y salida', 'Arrivo e partenza',
          'Anreise und Abreise', 'الوصول والمغادرة', '入住与离店', '체크인 및 체크아웃',
          'Заезд и выезд'), [
    ('p', _t(
        "L'arrivée (check-in) s'effectue à partir de 15h et le départ (check-out) au plus tard à 12h. "
        "Une arrivée anticipée ou un départ tardif peuvent être accordés sur demande et selon "
        "disponibilité ; lorsqu'ils sont confirmés, ces avantages sont gratuits pour les réservations "
        "directes, conformément aux Privilèges Alcazar. Un dépassement non autorisé peut entraîner des "
        "frais préalablement communiqués.",
        "Check-in is from 3pm and check-out no later than noon. Early check-in or late check-out may "
        "be granted on request, subject to availability; once confirmed, these benefits are free for "
        "direct bookings, in line with the Alcazar Privileges. Any unauthorised overstay may incur "
        "charges communicated in advance.",
        "La llegada (check-in) se efectúa a partir de las 15h y la salida (check-out) a más tardar a "
        "las 12h. Una llegada anticipada o una salida tardía pueden concederse previa solicitud y "
        "según disponibilidad; una vez confirmadas, estas ventajas son gratuitas para las reservas "
        "directas, conforme a los Privilegios Alcazar. Una prolongación no autorizada puede dar lugar "
        "a gastos comunicados previamente.",
        "L'arrivo (check-in) avviene a partire dalle 15 e la partenza (check-out) entro e non oltre "
        "le 12. Un arrivo anticipato o una partenza posticipata possono essere concessi su richiesta "
        "e secondo disponibilità; una volta confermati, questi vantaggi sono gratuiti per le "
        "prenotazioni dirette, conformemente ai Privilegi Alcazar. Un superamento non autorizzato può "
        "comportare spese comunicate preventivamente.",
        "Die Anreise (Check-in) erfolgt ab 15 Uhr, die Abreise (Check-out) spätestens um 12 Uhr. "
        "Eine frühere Anreise oder spätere Abreise kann auf Anfrage und je nach Verfügbarkeit gewährt "
        "werden; sobald bestätigt, sind diese Vorteile bei Direktbuchungen gemäß den "
        "Alcazar-Privilegien kostenlos. Eine nicht genehmigte Überschreitung kann vorab mitgeteilte "
        "Gebühren nach sich ziehen.",
        "يتم الوصول (تسجيل الدخول) ابتداءً من الساعة 15:00 وتتم المغادرة (تسجيل الخروج) في أجل أقصاه "
        "الساعة 12:00. ويمكن منح وصول مبكر أو مغادرة متأخرة بناءً على الطلب وحسب التوفر؛ وعند "
        "تأكيدهما، تكون هذه المزايا مجانية بالنسبة للحجوزات المباشرة، طبقًا لامتيازات Alcazar. وقد "
        "يترتب عن أي تجاوز غير مرخَّص به مصاريف تُبلَّغ مسبقًا.",
        "入住（Check-in）时间为下午3点起，退房（Check-out）时间最迟为中午12点。提前入住或延迟退房可根据"
        "请求及房态予以安排；一旦确认，该等优惠对直接预订客人免费提供，依据Alcazar尊享礼遇执行。未经授权的"
        "超时将产生事先告知的费用。",
        "체크인은 오후 3시부터, 체크아웃은 늦어도 정오까지입니다. 얼리 체크인 또는 레이트 체크아웃은 "
        "요청 시 객실 상황에 따라 허용될 수 있으며, 확정될 경우 Alcazar 프리빌리지에 따라 직접 예약 "
        "고객에게 무료로 제공됩니다. 승인되지 않은 초과 이용에는 사전 안내된 비용이 부과될 수 있습니다.",
        "Заезд (check-in) осуществляется с 15:00, выезд (check-out) — не позднее 12:00. Ранний "
        "заезд или поздний выезд могут быть предоставлены по запросу и при наличии возможности; "
        "после подтверждения эти преимущества бесплатны для прямых бронирований в рамках программы "
        "«Привилегии Alcazar». Несанкционированное превышение времени может повлечь заранее "
        "сообщённые сборы.")),
])

_a(14, _t('Enfants et personnes supplémentaires', 'Children and additional guests',
          'Niños y personas adicionales', 'Bambini e persone aggiuntive',
          'Kinder und zusätzliche Personen', 'الأطفال والأشخاص الإضافيون',
          '儿童及加床人员', '어린이 및 추가 인원', 'Дети и дополнительные гости'), [
    ('ul', [
        _t("Enfant de moins de 2 ans partageant le lit parental : gratuit.",
           "Child under 2 sharing the parents' bed: free.",
           "Niño menor de 2 años que comparte la cama de los padres: gratis.",
           "Bambino sotto i 2 anni che condivide il letto dei genitori: gratuito.",
           "Kind unter 2 Jahren im Elternbett: kostenlos.",
           "الطفل دون سنتين الذي يشارك سرير الوالدين: مجانًا.",
           "2岁以下与父母同床的儿童：免费。",
           "부모와 침대를 공유하는 만 2세 미만 아동: 무료.",
           "Ребёнок младше 2 лет, спящий в одной кровати с родителями: бесплатно."),
        _t("Lit bébé : ⟦child.cot⟧ MAD par nuitée, sur demande et selon disponibilité.",
           "Baby cot: ⟦child.cot⟧ MAD per night, on request and subject to availability.",
           "Cuna: ⟦child.cot⟧ MAD por noche, previa solicitud y según disponibilidad.",
           "Lettino per neonati: ⟦child.cot⟧ MAD a notte, su richiesta e secondo disponibilità.",
           "Babybett: ⟦child.cot⟧ MAD pro Nacht, auf Anfrage und je nach Verfügbarkeit.",
           "سرير الرضيع: ⟦child.cot⟧ درهمًا لليلة الواحدة، بناءً على الطلب وحسب التوفر.",
           "婴儿床：每晚⟦child.cot⟧迪拉姆，需提前申请并视供应情况而定。",
           "유아용 침대: 1박당 ⟦child.cot⟧디르함, 요청 시 재고 상황에 따라 제공.",
           "Детская кроватка: ⟦child.cot⟧ MAD за ночь, по запросу и при наличии."),
        _t("Enfant supplémentaire de 1 à 11 ans : ⟦child.extra_child⟧ MAD par nuitée.",
           "Additional child aged 1 to 11: ⟦child.extra_child⟧ MAD per night.",
           "Niño adicional de 1 a 11 años: ⟦child.extra_child⟧ MAD por noche.",
           "Bambino aggiuntivo da 1 a 11 anni: ⟦child.extra_child⟧ MAD a notte.",
           "Zusätzliches Kind im Alter von 1 bis 11 Jahren: ⟦child.extra_child⟧ MAD pro Nacht.",
           "الطفل الإضافي من سنة إلى 11 سنة: ⟦child.extra_child⟧ درهمًا لليلة الواحدة.",
           "1至11岁加床儿童：每晚⟦child.extra_child⟧迪拉姆。",
           "만 1세~11세 추가 아동: 1박당 ⟦child.extra_child⟧디르함.",
           "Дополнительный ребёнок в возрасте от 1 до 11 лет: ⟦child.extra_child⟧ MAD за ночь."),
        _t("Personne supplémentaire de 12 ans ou plus : ⟦child.extra_person⟧ MAD par nuitée.",
           "Additional person aged 12 or over: ⟦child.extra_person⟧ MAD per night.",
           "Persona adicional de 12 años o más: ⟦child.extra_person⟧ MAD por noche.",
           "Persona aggiuntiva di 12 anni o più: ⟦child.extra_person⟧ MAD a notte.",
           "Zusätzliche Person ab 12 Jahren: ⟦child.extra_person⟧ MAD pro Nacht.",
           "الشخص الإضافي البالغ 12 سنة فأكثر: ⟦child.extra_person⟧ درهمًا لليلة الواحدة.",
           "12岁及以上加床人员：每晚⟦child.extra_person⟧迪拉姆。",
           "만 12세 이상 추가 인원: 1박당 ⟦child.extra_person⟧디르함.",
           "Дополнительное лицо от 12 лет: ⟦child.extra_person⟧ MAD за ночь."),
    ]),
    ('p', _t(
        "La gratuité applicable à l'enfant de moins de 2 ans partageant le lit parental prévaut sur "
        "le supplément de ⟦child.extra_child⟧ MAD. Les suppléments concernent uniquement les personnes qui ne sont "
        "pas déjà incluses dans le tarif réservé. Les capacités maximales des chambres doivent être "
        "respectées.",
        "The free policy for a child under 2 sharing the parents' bed takes precedence over the 250 "
        "MAD supplement. Supplements apply only to persons not already included in the rate booked. "
        "Maximum room capacities must be respected.",
        "La gratuidad aplicable al niño menor de 2 años que comparte la cama de los padres prevalece "
        "sobre el suplemento de ⟦child.extra_child⟧ MAD. Los suplementos conciernen únicamente a las personas que no "
        "están ya incluidas en la tarifa reservada. Deben respetarse las capacidades máximas de las "
        "habitaciones.",
        "La gratuità applicabile al bambino sotto i 2 anni che condivide il letto dei genitori "
        "prevale sul supplemento di ⟦child.extra_child⟧ MAD. I supplementi riguardano unicamente le persone non già "
        "incluse nella tariffa prenotata. Vanno rispettate le capacità massime delle camere.",
        "Die Kostenfreiheit für ein Kind unter 2 Jahren im Elternbett hat Vorrang vor dem Zuschlag "
        "von ⟦child.extra_child⟧ MAD. Zuschläge gelten nur für Personen, die nicht bereits im gebuchten Tarif "
        "enthalten sind. Die maximale Belegung der Zimmer ist einzuhalten.",
        "تُغلَّب المجانية الخاصة بالطفل دون سنتين المشارك لسرير الوالدين على المبلغ الإضافي البالغ "
        "⟦child.extra_child⟧ درهمًا. ولا تخص المبالغ الإضافية إلا الأشخاص غير المشمولين أصلًا بالتعريفة المحجوزة. "
        "ويجب احترام الطاقة الاستيعابية القصوى للغرف.",
        "2岁以下与父母同床儿童的免费政策优先于⟦child.extra_child⟧迪拉姆的加床费。加床费仅适用于未包含在已订价格中的人员。"
        "须遵守各房型的最大入住人数限制。",
        "부모와 침대를 공유하는 만 2세 미만 아동의 무료 정책이 ⟦child.extra_child⟧디르함 추가 요금에 우선 적용됩니다. "
        "추가 요금은 예약 요금에 이미 포함되지 않은 인원에게만 적용됩니다. 객실별 최대 수용 인원을 "
        "준수해야 합니다.",
        "Бесплатное размещение ребёнка младше 2 лет в кровати родителей имеет приоритет перед "
        "доплатой в ⟦child.extra_child⟧ MAD. Доплаты применяются только к лицам, не включённым в забронированный "
        "тариф. Необходимо соблюдать максимальную вместимость номеров.")),
])

_a(15, _t('Identification des voyageurs', 'Guest identification', 'Identificación de los viajeros',
          'Identificazione degli ospiti', 'Identifizierung der Gäste', 'تحديد هوية المسافرين',
          '旅客身份核验', '투숙객 신원 확인', 'Идентификация гостей'), [
    ('p', _t(
        "Les voyageurs présentent les documents d'identité nécessaires et accomplissent les "
        "formalités réglementaires requises. Les données ainsi recueillies sont traitées "
        "conformément à la politique de confidentialité.",
        "Guests must present the necessary identity documents and complete the required regulatory "
        "formalities. Data collected in this way is processed in accordance with the privacy "
        "policy.",
        "Los viajeros deben presentar los documentos de identidad necesarios y cumplir los trámites "
        "reglamentarios requeridos. Los datos así recabados se tratan de conformidad con la política "
        "de privacidad.",
        "Gli ospiti presentano i documenti d'identità necessari e adempiono alle formalità "
        "regolamentari richieste. I dati così raccolti sono trattati conformemente all'informativa "
        "sulla privacy.",
        "Die Gäste legen die erforderlichen Ausweisdokumente vor und erfüllen die vorgeschriebenen "
        "behördlichen Formalitäten. Die dabei erhobenen Daten werden gemäß der Datenschutzerklärung "
        "verarbeitet.",
        "يُبرز المسافرون وثائق الهوية اللازمة ويستوفون الإجراءات التنظيمية المطلوبة. وتُعالَج "
        "المعطيات المجمَّعة على هذا النحو وفقًا لسياسة الخصوصية.",
        "旅客须出示必要的身份证件并完成规定的相关手续。由此收集的数据将按照隐私政策进行处理。",
        "투숙객은 필요한 신분증을 제시하고 규정된 절차를 이행해야 합니다. 이렇게 수집된 정보는 "
        "개인정보처리방침에 따라 처리됩니다.",
        "Гости предъявляют необходимые документы, удостоверяющие личность, и выполняют требуемые "
        "регламентные формальности. Собранные таким образом данные обрабатываются в соответствии с "
        "политикой конфиденциальности.")),
])

_a(16, _t('Animaux', 'Pets', 'Animales', 'Animali', 'Haustiere', 'الحيوانات الأليفة', '宠物',
          '반려동물', 'Животные'), [
    ('p', _t(
        "Les animaux de compagnie ne sont pas autorisés, sous réserve des obligations légales "
        "applicables.",
        "Pets are not allowed, subject to applicable legal obligations.",
        "No se admiten animales de compañía, sin perjuicio de las obligaciones legales aplicables.",
        "Gli animali domestici non sono ammessi, fatte salve le obbligazioni di legge applicabili.",
        "Haustiere sind nicht gestattet, vorbehaltlich der geltenden gesetzlichen Verpflichtungen.",
        "لا يُسمح بإدخال الحيوانات الأليفة، مع مراعاة الالتزامات القانونية المعمول بها.",
        "本店不接受携带宠物入住，但不影响相关法律规定的效力。",
        "반려동물 동반은 허용되지 않습니다. 단, 적용되는 법적 의무의 효력에는 영향을 미치지 않습니다.",
        "Домашние животные не допускаются, без ущерба для применимых правовых обязательств.")),
])

_a(17, _t('Politique non-fumeur', 'No-smoking policy', 'Política de no fumadores', 'Politica antifumo',
          'Nichtraucherregelung', 'سياسة منع التدخين', '禁烟政策', '금연 정책',
          'Политика некурения'), [
    ('p', _t(
        "Il est interdit de fumer et de vapoter dans les chambres, les suites et les espaces "
        "intérieurs. Cela reste autorisé sur les terrasses, dans le respect des autres voyageurs.",
        "Smoking and vaping are prohibited in the rooms, suites and indoor areas. It remains allowed "
        "on the terraces, out of consideration for other guests.",
        "Está prohibido fumar y vapear en las habitaciones, las suites y los espacios interiores. "
        "Sigue permitido en las terrazas, respetando a los demás viajeros.",
        "È vietato fumare e svapare nelle camere, nelle suite e negli spazi interni. Resta "
        "consentito sulle terrazze, nel rispetto degli altri ospiti.",
        "Rauchen und Dampfen sind in den Zimmern, Suiten und Innenräumen untersagt. Auf den "
        "Terrassen ist dies unter Rücksichtnahme auf die anderen Gäste weiterhin gestattet.",
        "يُمنع التدخين والتدخين الإلكتروني داخل الغرف والأجنحة والفضاءات الداخلية. ويبقى ذلك مسموحًا "
        "به في السطوح، مع مراعاة باقي المسافرين.",
        "客房、套房及室内区域内禁止吸烟及使用电子烟。露台区域在顾及其他客人感受的前提下仍可吸烟。",
        "객실, 스위트룸 및 실내 공간에서는 흡연 및 전자담배 사용이 금지됩니다. 테라스에서는 다른 "
        "투숙객을 배려하는 범위 내에서 허용됩니다.",
        "Курение и использование электронных сигарет запрещены в номерах, люксах и внутренних "
        "помещениях. На террасах это по-прежнему разрешено при уважительном отношении к другим "
        "гостям.")),
    ('p', _t(
        "En cas de non-respect, les frais réels et justifiés de nettoyage, de désodorisation et de "
        "remise en état sont facturés, dans la limite de ⟦stay.damage_cap⟧ MAD. Des dommages matériels distincts "
        "peuvent donner lieu à une indemnisation complémentaire justifiée, sans double facturation "
        "d'un même dommage.",
        "In the event of non-compliance, the actual, justified costs of cleaning, deodorising and "
        "restoration are charged, up to a limit of ⟦stay.damage_cap⟧ MAD. Separate material damage may give rise "
        "to additional, justified compensation, with no double-billing for the same damage.",
        "En caso de incumplimiento, se facturan los gastos reales y justificados de limpieza, "
        "desodorización y reparación, con un límite de ⟦stay.damage_cap⟧ MAD. Los daños materiales distintos "
        "pueden dar lugar a una indemnización complementaria justificada, sin doble facturación de "
        "un mismo daño.",
        "In caso di inosservanza, vengono fatturate le spese reali e giustificate di pulizia, "
        "deodorizzazione e ripristino, nel limite di ⟦stay.damage_cap⟧ MAD. Danni materiali distinti possono dare "
        "luogo a un risarcimento complementare giustificato, senza doppia fatturazione dello stesso "
        "danno.",
        "Bei Nichteinhaltung werden die tatsächlichen, nachgewiesenen Kosten für Reinigung, "
        "Geruchsbeseitigung und Instandsetzung bis zu einer Obergrenze von ⟦stay.damage_cap⟧ MAD berechnet. "
        "Gesonderte Sachschäden können zu einer zusätzlichen, nachgewiesenen Entschädigung führen, "
        "ohne doppelte Berechnung desselben Schadens.",
        "في حال عدم الالتزام، تُحتسب المصاريف الفعلية والمبررة للتنظيف وإزالة الروائح وإعادة "
        "التهيئة، في حدود سقف ⟦stay.damage_cap⟧ درهم. ويمكن أن تترتب عن أضرار مادية منفصلة تعويضات إضافية مبررة، "
        "دون أي ازدواج في احتساب نفس الضرر.",
        "如违反规定，将收取实际且有理有据的清洁、除味及修复费用，上限为⟦stay.damage_cap⟧迪拉姆。若存在其他独立的财产"
        "损坏，可另行收取有依据的赔偿金，但不得对同一损失重复收费。",
        "이를 위반할 경우 실제 발생하고 근거가 입증된 청소, 탈취 및 복구 비용이 청구되며, 상한액은 "
        "⟦stay.damage_cap⟧디르함입니다. 별도의 물적 손해가 발생한 경우 추가로 입증된 배상이 청구될 수 있으나, 동일한 "
        "손해에 대해 이중으로 청구되지 않습니다.",
        "В случае несоблюдения взимаются фактические и обоснованные расходы на уборку, устранение "
        "запаха и восстановление в пределах ⟦stay.damage_cap⟧ MAD. Отдельный материальный ущерб может повлечь "
        "дополнительную обоснованную компенсацию, без двойного начисления за один и тот же "
        "ущерб.")),
])

_a(18, _t('Dégradations et patrimoine', 'Damage and heritage', 'Daños y patrimonio',
          'Danni e patrimonio', 'Beschädigungen und historische Bausubstanz',
          'الأضرار والإرث المعماري', '损坏与文物保护', '손상 및 유산 보호',
          'Повреждения и историческое наследие'), [
    ('p', _t(
        "Les voyageurs respectent le mobilier, les boiseries, le zellige, les objets artisanaux et "
        "le patrimoine architectural du riad. Tout préjudice réel et justifié qui leur est imputable "
        "donne lieu à indemnisation ; l'usure normale ne donne lieu à aucune facturation.",
        "Guests must respect the furniture, woodwork, zellige, craft objects and architectural "
        "heritage of the riad. Any real and substantiated damage attributable to them gives rise to "
        "compensation; normal wear and tear is never charged.",
        "Los viajeros respetan el mobiliario, las maderas, el zellige, los objetos artesanales y el "
        "patrimonio arquitectónico del riad. Cualquier perjuicio real y justificado que les sea "
        "imputable da lugar a indemnización; el desgaste normal no da lugar a facturación alguna.",
        "Gli ospiti rispettano l'arredamento, i lavori in legno, lo zellige, gli oggetti artigianali "
        "e il patrimonio architettonico del riad. Qualsiasi danno reale e giustificato a loro "
        "imputabile dà luogo a indennizzo; l'usura normale non dà luogo ad alcuna fatturazione.",
        "Die Gäste behandeln Möbel, Holzarbeiten, Zellige, Kunsthandwerksobjekte und das "
        "architektonische Erbe des Riads pfleglich. Jeder ihnen zurechenbare, tatsächliche und "
        "nachgewiesene Schaden wird entschädigt; normale Abnutzung wird nicht in Rechnung gestellt.",
        "يحترم المسافرون الأثاث والأشغال الخشبية والزليج والتحف الحرفية والإرث المعماري للرياض. "
        "ويترتب عن أي ضرر فعلي ومبرر يُعزى إليهم تعويض؛ في حين لا يترتب عن الاستعمال العادي أي "
        "احتساب.",
        "客人须爱护里亚德内的家具、木作、瓷砖拼花（zellige）、手工艺品及建筑遗产。因客人原因造成的实际且有"
        "依据的损害须予赔偿；正常磨损不收取任何费用。",
        "투숙객은 리아드의 가구, 목공예, 젤리지 타일, 수공예품 및 건축 유산을 소중히 다루어야 합니다. "
        "고객의 귀책으로 발생한 실제적이고 입증된 손해는 배상 대상이 되며, 통상적인 마모에는 어떠한 "
        "비용도 청구되지 않습니다.",
        "Гости обязаны бережно относиться к мебели, деревянной отделке, зеллиджу, предметам "
        "ремесленного искусства и архитектурному наследию риада. Любой реальный и обоснованный "
        "ущерб по их вине подлежит компенсации; обычный износ не оплачивается.")),
    ('ul', [_t(
        "Réparation.", "Repair.", "Reparación.", "Riparazione.", "Reparatur.", "الإصلاح.", "维修。",
        "수리.", "Ремонт."),
        _t("Restauration.", "Restoration.", "Restauración.", "Restauro.", "Restaurierung.",
           "الترميم.", "修复。", "복원.", "Реставрация."),
        _t("Remplacement nécessaire.", "Necessary replacement.", "Sustitución necesaria.",
           "Sostituzione necessaria.", "Erforderlicher Ersatz.", "الاستبدال الضروري.", "必要的更换。",
           "필요시 교체.", "Необходимая замена."),
        _t("Nettoyage exceptionnel.", "Exceptional cleaning.", "Limpieza excepcional.",
           "Pulizia straordinaria.", "Außerordentliche Reinigung.", "التنظيف الاستثنائي.",
           "特别清洁。", "특별 청소.", "Внеплановая уборка."),
        _t("Pertes d'exploitation directement liées à une immobilisation nécessaire.",
           "Operating losses directly linked to a necessary period out of service.",
           "Pérdidas de explotación directamente ligadas a una inmovilización necesaria.",
           "Perdite di esercizio direttamente legate a un fermo necessario.",
           "Betriebsausfälle, die unmittelbar mit einer erforderlichen Außerbetriebnahme "
           "zusammenhängen.",
           "خسائر التشغيل المرتبطة مباشرة بتوقف ضروري عن الاستغلال.",
           "与必要停用直接相关的经营性损失。",
           "불가피한 사용 중단과 직접적으로 관련된 영업 손실.",
           "Операционные потери, непосредственно связанные с необходимым простоем.")]),
    ('p', _t(
        "Le client est informé de la nature des dommages constatés et des justificatifs "
        "correspondants.",
        "The guest is informed of the nature of the damage found and the corresponding supporting "
        "evidence.",
        "El cliente es informado de la naturaleza de los daños constatados y de los justificantes "
        "correspondientes.",
        "Il cliente è informato della natura dei danni constatati e dei relativi giustificativi.",
        "Der Gast wird über die Art der festgestellten Schäden und die entsprechenden Nachweise "
        "informiert.",
        "يُبلَّغ العميل بطبيعة الأضرار المعاينة والمستندات المثبتة لها.",
        "客人将被告知所认定损害的性质及相应的证明材料。",
        "고객은 확인된 손해의 내용과 이를 입증하는 자료에 대해 안내받습니다.",
        "Клиент информируется о характере выявленного ущерба и соответствующих подтверждающих "
        "документах.")),
])

_a(19, _t('Comportement', 'Conduct', 'Comportamiento', 'Comportamento', 'Verhalten', 'السلوك',
          '行为规范', '행동 수칙', 'Поведение'), [
    ('p', _t(
        "Les voyageurs respectent les autres voyageurs, le personnel et les lieux. En cas de "
        "comportement violent, dangereux, gravement perturbateur ou illicite, des mesures adaptées "
        "peuvent être prises.",
        "Guests must respect other guests, staff and the premises. In the event of violent, "
        "dangerous, seriously disruptive or unlawful conduct, appropriate measures may be taken.",
        "Los viajeros respetan a los demás viajeros, al personal y las instalaciones. En caso de "
        "comportamiento violento, peligroso, gravemente perturbador o ilícito, pueden adoptarse las "
        "medidas adecuadas.",
        "Gli ospiti rispettano gli altri ospiti, il personale e i luoghi. In caso di comportamento "
        "violento, pericoloso, gravemente perturbante o illecito, possono essere adottate misure "
        "adeguate.",
        "Die Gäste respektieren andere Gäste, das Personal und die Räumlichkeiten. Bei gewalttätigem, "
        "gefährlichem, schwerwiegend störendem oder rechtswidrigem Verhalten können angemessene "
        "Maßnahmen ergriffen werden.",
        "يحترم المسافرون باقي المسافرين والموظفين والأماكن. وفي حال وقوع سلوك عنيف أو خطير أو مخل "
        "بشكل جسيم أو غير مشروع، يمكن اتخاذ التدابير المناسبة.",
        "客人应尊重其他旅客、工作人员及场所环境。若出现暴力、危险、严重扰乱秩序或违法行为，本店可采取相应"
        "措施。",
        "투숙객은 다른 투숙객, 직원 및 시설을 존중해야 합니다. 폭력적이거나 위험하거나 심각하게 소란을 "
        "일으키거나 불법적인 행위가 있을 경우 적절한 조치가 취해질 수 있습니다.",
        "Гости обязаны уважительно относиться к другим гостям, персоналу и помещениям. В случае "
        "агрессивного, опасного, серьёзно нарушающего порядок или противоправного поведения могут "
        "быть приняты соответствующие меры.")),
])

_a(20, _t('Bassin de fraîcheur', 'Plunge pool', 'Piscina refrescante', 'Piscina rinfrescante',
          'Erfrischungsbecken', 'حوض الاستجمام', '清凉泳池', '쿨링 풀', 'Бассейн для охлаждения'), [
    ('p', _t(
        "Le petit bassin non chauffé est réservé gratuitement aux résidents. Les consignes de "
        "sécurité doivent être respectées et les enfants surveillés en permanence par un adulte "
        "responsable.",
        "The small, unheated pool is reserved free of charge for residents. Safety instructions must "
        "be respected and children supervised at all times by a responsible adult.",
        "La pequeña piscina sin calefacción está reservada gratuitamente a los residentes. Deben "
        "respetarse las normas de seguridad y los niños deben estar siempre vigilados por un adulto "
        "responsable.",
        "La piccola piscina non riscaldata è riservata gratuitamente ai residenti. Vanno rispettate "
        "le norme di sicurezza e i bambini devono essere sempre sorvegliati da un adulto "
        "responsabile.",
        "Das kleine, unbeheizte Becken ist kostenlos den Hausgästen vorbehalten. "
        "Sicherheitsvorschriften sind einzuhalten, und Kinder müssen jederzeit von einem "
        "verantwortlichen Erwachsenen beaufsichtigt werden.",
        "حوض الاستجمام الصغير غير المسخَّن مخصص مجانًا للمقيمين. ويجب احترام تعليمات السلامة ومراقبة "
        "الأطفال باستمرار من قبل شخص بالغ مسؤول.",
        "这座未加温的小型泳池仅供住客免费使用。须遵守安全须知，儿童须始终由负责任的成年人全程看护。",
        "소형 비가열식 풀은 투숙객에게 무료로 제공됩니다. 안전 수칙을 준수해야 하며, 어린이는 반드시 "
        "책임 있는 성인이 상시 보호해야 합니다.",
        "Небольшой неподогреваемый бассейн предоставляется проживающим гостям бесплатно. "
        "Необходимо соблюдать правила безопасности; дети должны постоянно находиться под "
        "присмотром ответственного взрослого.")),
])

_a(21, _t('Privilèges Alcazar', 'Alcazar Privileges', 'Privilegios Alcazar', 'Privilegi Alcazar',
          'Alcazar-Privilegien', 'امتيازات Alcazar', 'Alcazar尊享礼遇', 'Alcazar 프리빌리지',
          'Привилегии Alcazar'), [
    ('p', _t(
        "Les neuf avantages des Privilèges Alcazar s'appliquent tels que présentés sur le site ; les "
        "avantages soumis à disponibilité ne sont pas garantis. Aucune durée minimale de séjour "
        "n'est imposée pour une réservation directe : un client peut réserver une seule nuit si "
        "elle est disponible dans HotelRunner.",
        "The nine Alcazar Privileges benefits apply as presented on the site; benefits subject to "
        "availability are not guaranteed. No minimum stay is required for a direct booking: a guest "
        "may book a single night if it is available in HotelRunner.",
        "Las nueve ventajas de los Privilegios Alcazar se aplican tal como se presentan en el sitio; "
        "las ventajas sujetas a disponibilidad no están garantizadas. No se impone ninguna duración "
        "mínima de estancia para una reserva directa: un cliente puede reservar una sola noche si "
        "está disponible en HotelRunner.",
        "I nove vantaggi dei Privilegi Alcazar si applicano come presentati sul sito; i vantaggi "
        "soggetti a disponibilità non sono garantiti. Nessuna durata minima di soggiorno è imposta "
        "per una prenotazione diretta: un cliente può prenotare una sola notte se disponibile su "
        "HotelRunner.",
        "Die neun Vorteile der Alcazar-Privilegien gelten wie auf der Website dargestellt; "
        "verfügbarkeitsabhängige Vorteile sind nicht garantiert. Für eine Direktbuchung ist keine "
        "Mindestaufenthaltsdauer vorgeschrieben: Ein Gast kann eine einzelne Nacht buchen, sofern "
        "diese in HotelRunner verfügbar ist.",
        "تُطبَّق المزايا التسع لامتيازات Alcazar كما هي معروضة في الموقع؛ ولا تُضمَن المزايا الخاضعة "
        "للتوفر. ولا تُفرض أي مدة إقامة دنيا بالنسبة للحجز المباشر: يمكن للعميل حجز ليلة واحدة فقط "
        "إذا كانت متوفرة في HotelRunner.",
        "Alcazar尊享礼遇的九项优惠均按网站所列内容执行；视供应情况提供的优惠不作保证。直接预订不设最低"
        "入住晚数限制：只要HotelRunner系统中有空房，客人即可仅预订一晚。",
        "Alcazar 프리빌리지의 9가지 혜택은 사이트에 안내된 대로 적용되며, 재고 상황에 따른 혜택은 "
        "보장되지 않습니다. 직접 예약 시 최소 숙박 일수 제한은 없으며, HotelRunner에 객실이 있는 경우 "
        "1박만 예약할 수도 있습니다.",
        "Девять преимуществ программы «Привилегии Alcazar» действуют в том виде, в котором они "
        "представлены на сайте; преимущества, зависящие от наличия, не гарантируются. Минимальный "
        "срок проживания для прямого бронирования не устанавливается: гость может забронировать "
        "всего одну ночь, если она доступна в HotelRunner.")),
    ('p', _t(
        "Le minimum de trois nuits concerne exclusivement le transfert aéroport offert, aux "
        "conditions suivantes :",
        "The three-night minimum applies solely to the complimentary airport transfer, under the "
        "following conditions:",
        "El mínimo de tres noches concierne exclusivamente al traslado al aeropuerto ofrecido, en "
        "las siguientes condiciones:",
        "Il minimo di tre notti riguarda esclusivamente il transfer aeroportuale offerto, alle "
        "seguenti condizioni:",
        "Die Mindestaufenthaltsdauer von drei Nächten gilt ausschließlich für den kostenlosen "
        "Flughafentransfer, unter folgenden Bedingungen:",
        "لا يخص الحد الأدنى بثلاث ليالٍ سوى خدمة نقل المطار المجانية، وفق الشروط التالية:",
        "三晚最低入住要求仅适用于所赠送的机场接送服务，条件如下：",
        "3박 최소 숙박 조건은 무료 공항 픽업 서비스에만 적용되며, 조건은 다음과 같습니다:",
        "Минимум в три ночи относится исключительно к бесплатному трансферу из аэропорта на "
        "следующих условиях:")),
    ('ul', [
        _t("Réservation directe d'au moins trois nuits.", "Direct booking of at least three nights.",
           "Reserva directa de al menos tres noches.", "Prenotazione diretta di almeno tre notti.",
           "Direktbuchung von mindestens drei Nächten.", "حجز مباشر لثلاث ليالٍ على الأقل.",
           "至少三晚的直接预订。", "최소 3박 직접 예약.", "Прямое бронирование не менее трёх ночей."),
        _t("Date d'arrivée en basse ou moyenne saison (les nuits suivantes peuvent être en haute "
           "saison).",
           "Arrival date in low or mid season (subsequent nights may fall in high season).",
           "Fecha de llegada en temporada baja o media (las noches siguientes pueden ser en "
           "temporada alta).",
           "Data di arrivo in bassa o media stagione (le notti successive possono essere in alta "
           "stagione).",
           "Anreisedatum in der Neben- oder Zwischensaison (die folgenden Nächte können in der "
           "Hochsaison liegen).",
           "تاريخ الوصول في الموسم المنخفض أو المتوسط (يمكن أن تكون الليالي الموالية في الموسم "
           "المرتفع).",
           "抵达日期须在淡季或平季（后续夜晚可处于旺季）。",
           "도착일은 비수기 또는 중간 시즌이어야 합니다(이후 숙박일은 성수기일 수 있음).",
           "Дата заезда — в низкий или средний сезон (последующие ночи могут приходиться на высокий "
           "сезон)."),
        _t("Un seul transfert par réservation, indépendamment du nombre de chambres.",
           "One transfer per booking, regardless of the number of rooms.",
           "Un solo traslado por reserva, independientemente del número de habitaciones.",
           "Un solo transfer per prenotazione, indipendentemente dal numero di camere.",
           "Ein Transfer pro Buchung, unabhängig von der Anzahl der Zimmer.",
           "نقل واحد فقط لكل حجز، بغض النظر عن عدد الغرف.",
           "每个预订仅提供一次接送服务，与客房数量无关。",
           "예약 1건당 1회 픽업 제공, 객실 수와 무관.",
           "Один трансфер на одно бронирование, независимо от количества номеров."),
        _t("Trajet depuis l'aéroport de Fès-Saïss jusqu'au riad ; le retour n'est pas inclus.",
           "Journey from Fès-Saïss airport to the riad; the return trip is not included.",
           "Trayecto desde el aeropuerto de Fez-Saïss hasta el riad; el regreso no está incluido.",
           "Tragitto dall'aeroporto di Fes-Saïss al riad; il ritorno non è incluso.",
           "Fahrt vom Flughafen Fès-Saïss zum Riad; die Rückfahrt ist nicht inbegriffen.",
           "الرحلة من مطار فاس-سايس إلى الرياض؛ ولا تشمل رحلة العودة.",
           "仅提供从非斯-赛斯机场至里亚德的单程接机，不含返程。",
           "페스-사이스 공항에서 리아드까지 편도 이동이며, 돌아가는 편은 포함되지 않습니다.",
           "Поездка из аэропорта Фес-Саисс до риада; обратная поездка не включена."),
        _t("Éligibilité confirmée par notre équipe.", "Eligibility confirmed by our team.",
           "Elegibilidad confirmada por nuestro equipo.", "Idoneità confermata dal nostro team.",
           "Anspruchsberechtigung wird von unserem Team bestätigt.", "يؤكد فريقنا الأهلية لهذه "
           "الخدمة.", "资格须经本店团队确认。", "자격 요건은 저희 팀이 확인합니다.",
           "Право на услугу подтверждается нашей командой."),
    ]),
])

_a(22, _t('Force majeure', 'Force majeure', 'Fuerza mayor', 'Forza maggiore', 'Höhere Gewalt',
          'القوة القاهرة', '不可抗力', '불가항력', 'Форс-мажор'), [
    ('p', _t(
        "En cas de force majeure, une solution adaptée est recherchée conformément à la législation "
        "applicable et aux circonstances.",
        "In the event of force majeure, a suitable solution is sought in accordance with applicable "
        "law and the circumstances.",
        "En caso de fuerza mayor, se busca una solución adecuada conforme a la legislación aplicable "
        "y a las circunstancias.",
        "In caso di forza maggiore, si ricerca una soluzione adeguata conformemente alla normativa "
        "applicabile e alle circostanze.",
        "Im Falle höherer Gewalt wird eine den geltenden Rechtsvorschriften und den Umständen "
        "angemessene Lösung gesucht.",
        "في حالة القوة القاهرة، يُبحث عن حل مناسب وفقًا للتشريع المعمول به والظروف القائمة.",
        "如遇不可抗力情形，本店将依据适用法律及实际情况寻求适当的解决方案。",
        "불가항력이 발생한 경우, 적용 법률과 상황에 맞는 적절한 해결책을 모색합니다.",
        "В случае форс-мажора решение ищется в соответствии с применимым законодательством и "
        "обстоятельствами.")),
])

_a(23, _t('Réclamations', 'Complaints', 'Reclamaciones', 'Reclami', 'Beschwerden', 'الشكاوى',
          '投诉', '불만 접수', 'Претензии'), [
    ('p', _t(
        "Les voyageurs sont invités à signaler toute difficulté rencontrée durant leur séjour "
        "auprès de la direction, dont les coordonnées figurent dans les mentions légales.",
        "Guests are invited to report any difficulty encountered during their stay to management, "
        "whose contact details appear in the legal notice.",
        "Se invita a los viajeros a comunicar cualquier dificultad encontrada durante su estancia a "
        "la dirección, cuyos datos de contacto figuran en el aviso legal.",
        "Gli ospiti sono invitati a segnalare qualsiasi difficoltà riscontrata durante il soggiorno "
        "alla direzione, i cui recapiti figurano nelle note legali.",
        "Die Gäste werden gebeten, Schwierigkeiten während ihres Aufenthalts der Geschäftsleitung "
        "mitzuteilen, deren Kontaktdaten im Impressum zu finden sind.",
        "يُدعى المسافرون إلى إبلاغ الإدارة بأي صعوبة تواجههم خلال إقامتهم، وترد بيانات التواصل "
        "معها في الإشعار القانوني.",
        "欢迎旅客在入住期间如遇任何问题，及时联系管理方反映，相关联系方式载于法律声明页。",
        "투숙객은 체류 중 겪은 어려움을 경영진에게 알려 주시기 바라며, 연락처는 법적 고지에 명시되어 "
        "있습니다.",
        "Гостям предлагается сообщать о любых трудностях, возникших во время пребывания, "
        "руководству, контактные данные которого указаны в юридической информации.")),
])

_a(24, _t('Droit applicable', 'Governing law', 'Derecho aplicable', 'Legge applicabile',
          'Anwendbares Recht', 'القانون المعمول به', '适用法律', '준거법', 'Применимое право'), [
    ('p', _t(
        "Les présentes conditions sont soumises au droit marocain, sous réserve des dispositions "
        "impératives applicables. Une résolution amiable est recherchée avant tout recours aux "
        "juridictions compétentes.",
        "These terms are governed by Moroccan law, subject to applicable mandatory provisions. An "
        "amicable resolution is sought before resorting to the competent courts.",
        "Las presentes condiciones están sujetas al derecho marroquí, sin perjuicio de las "
        "disposiciones imperativas aplicables. Se busca una resolución amistosa antes de recurrir a "
        "las jurisdicciones competentes.",
        "Le presenti condizioni sono soggette alla legge marocchina, fatte salve le disposizioni "
        "imperative applicabili. Si ricerca una risoluzione amichevole prima di qualsiasi ricorso "
        "alle giurisdizioni competenti.",
        "Diese Bedingungen unterliegen marokkanischem Recht, vorbehaltlich geltender zwingender "
        "Bestimmungen. Vor jeder Anrufung der zuständigen Gerichte wird eine gütliche Einigung "
        "angestrebt.",
        "تخضع هذه الشروط للقانون المغربي، مع مراعاة الأحكام الآمرة المعمول بها. ويُبحث عن تسوية "
        "ودية قبل اللجوء إلى الجهات القضائية المختصة.",
        "本条款适用摩洛哥法律，但不影响适用强制性规定的效力。在诉诸有管辖权的司法机关之前，双方应优先寻求"
        "友好协商解决。",
        "본 약관은 모로코 법률의 적용을 받으며, 적용 가능한 강행 규정의 효력에는 영향을 미치지 않습니다. "
        "관할 법원에 제소하기 전에 우호적인 해결을 우선적으로 모색합니다.",
        "Настоящие условия регулируются марокканским правом, без ущерба для применимых "
        "императивных норм. До обращения в компетентные судебные органы стороны стремятся к "
        "мирному урегулированию.")),
])

_a(25, _t('Acceptation', 'Acceptance', 'Aceptación', 'Accettazione', 'Annahme der Bedingungen',
          'القبول', '条款接受', '약관 동의', 'Принятие условий'), [
    ('p', _t(
        "Les présentes conditions sont disponibles avant tout engagement. La version applicable est "
        "celle acceptée lors de la réservation ; aucune modification rétroactive n'est appliquée.",
        "These terms are available before any commitment is made. The applicable version is the one "
        "accepted at the time of booking; no retroactive change applies.",
        "Las presentes condiciones están disponibles antes de cualquier compromiso. La versión "
        "aplicable es la aceptada en el momento de la reserva; no se aplica ninguna modificación "
        "retroactiva.",
        "Le presenti condizioni sono disponibili prima di qualsiasi impegno. La versione applicabile "
        "è quella accettata al momento della prenotazione; nessuna modifica retroattiva viene "
        "applicata.",
        "Diese Bedingungen stehen vor jeder Verbindlichkeit zur Verfügung. Maßgeblich ist die bei "
        "der Buchung akzeptierte Fassung; es erfolgt keine rückwirkende Änderung.",
        "تكون هذه الشروط متاحة قبل أي التزام. والنسخة المعمول بها هي تلك المقبولة عند الحجز؛ ولا "
        "يُطبَّق أي تعديل بأثر رجعي.",
        "本条款在客人作出任何预订承诺之前即可查阅。适用版本为预订时所接受的版本；条款不作任何追溯性修改。",
        "본 약관은 예약 확정 전에 확인할 수 있습니다. 적용되는 버전은 예약 시 동의한 버전이며, 소급 "
        "적용되는 변경 사항은 없습니다.",
        "Настоящие условия доступны до принятия каких-либо обязательств. Применяется версия, "
        "принятая на момент бронирования; обратное изменение условий не применяется.")),
])

ARTICLES_HEBERGEMENT_END = True  # sentinel

# ============================================================ PARTIE 2 — PRESTATIONS (26-44)
ARTICLES_PRESTATIONS = []
def _b(num, title, blocks):
    ARTICLES_PRESTATIONS.append((num, title, blocks))

_b(26, _t("Champ d'application", 'Scope', 'Ámbito de aplicación', 'Ambito di applicazione',
          'Anwendungsbereich', 'نطاق التطبيق', '适用范围', '적용 범위', 'Сфера применения'), [
    ('p', _t(
        "La présente partie concerne la restauration, le bien-être, la coiffure, les visites, les "
        "ateliers, les excursions, les transferts, les circuits et les offres personnalisées.",
        "This part concerns dining, wellness, hairstyling, guided tours, workshops, excursions, "
        "transfers, circuits and tailor-made packages.",
        "La presente parte concierne a la restauración, el bienestar, la peluquería, las visitas, "
        "los talleres, las excursiones, los traslados, los circuitos y las ofertas personalizadas.",
        "La presente parte riguarda la ristorazione, il benessere, il parrucchiere, le visite, i "
        "laboratori, le escursioni, i transfer, i tour e le offerte personalizzate.",
        "Dieser Teil betrifft Gastronomie, Wellness, Haarstyling, Führungen, Workshops, Ausflüge, "
        "Transfers, Touren und maßgeschneiderte Angebote.",
        "يخص هذا الجزء المطعم والعناية والاسترخاء وتصفيف الشعر والجولات والورشات والرحلات وخدمات "
        "النقل والجولات والعروض المخصصة.",
        "本部分涉及餐饮、康养、美发、游览、工作坊、短途游、接送服务、环线旅行及定制套餐。",
        "본 부문은 다이닝, 웰니스, 헤어 스타일링, 가이드 투어, 워크숍, 당일 투어, 픽업 서비스, 투어 "
        "코스 및 맞춤형 패키지에 적용됩니다.",
        "Данная часть касается ресторана, велнес-услуг, парикмахерских услуг, экскурсий, "
        "мастер-классов, поездок, трансферов, туров и индивидуальных предложений.")),
])

_b(27, _t('Réservation', 'Booking', 'Reserva', 'Prenotazione', 'Buchung', 'الحجز', '预订',
          '예약', 'Бронирование'), [
    ('p', _t(
        "Les prestations s'effectuent sur réservation préalable et selon disponibilité. Une demande "
        "par formulaire, téléphone, e-mail ou WhatsApp ne constitue pas une réservation ferme : la "
        "confirmation intervient par l'équipe, avec réception de la garantie ou du paiement "
        "lorsque demandé.",
        "Services are provided by advance booking and subject to availability. A request made by "
        "form, phone, e-mail or WhatsApp does not constitute a firm booking: confirmation is given "
        "by our team, together with receipt of the guarantee or payment when required.",
        "Las prestaciones se realizan con reserva previa y según disponibilidad. Una solicitud por "
        "formulario, teléfono, correo electrónico o WhatsApp no constituye una reserva en firme: la "
        "confirmación corre a cargo del equipo, con recepción de la garantía o del pago cuando se "
        "solicite.",
        "Le prestazioni vengono effettuate previa prenotazione e secondo disponibilità. Una "
        "richiesta tramite modulo, telefono, e-mail o WhatsApp non costituisce una prenotazione "
        "ferma: la conferma avviene da parte del nostro team, con ricezione della garanzia o del "
        "pagamento quando richiesto.",
        "Leistungen erfolgen nach vorheriger Buchung und je nach Verfügbarkeit. Eine Anfrage per "
        "Formular, Telefon, E-Mail oder WhatsApp stellt keine verbindliche Buchung dar: Die "
        "Bestätigung erfolgt durch unser Team, zusammen mit dem Eingang der Garantie oder Zahlung, "
        "sofern erforderlich.",
        "تُقدَّم الخدمات بحجز مسبق وحسب التوفر. ولا يُعدّ الطلب عبر الاستمارة أو الهاتف أو البريد "
        "الإلكتروني أو واتساب حجزًا نهائيًا: ويتم التأكيد من قبل فريقنا، مع استلام الضمان أو الأداء "
        "عند الاقتضاء.",
        "各项服务须提前预约并视供应情况而定。通过表单、电话、电子邮件或WhatsApp提出的申请并不构成正式预订："
        "须经本店团队确认，并在要求时收到担保金或付款方可生效。",
        "서비스는 사전 예약 및 재고 상황에 따라 제공됩니다. 양식, 전화, 이메일 또는 WhatsApp을 통한 "
        "요청은 확정 예약이 아니며, 저희 팀의 확인과 필요시 보증금 또는 결제 수령을 통해 확정됩니다.",
        "Услуги предоставляются по предварительному бронированию и при наличии возможности. Запрос "
        "через форму, телефон, электронную почту или WhatsApp не является подтверждённым "
        "бронированием: подтверждение осуществляется нашей командой вместе с получением гарантии "
        "или оплаты, если это требуется.")),
])

_b(28, _t('Tarifs', 'Rates', 'Tarifas', 'Tariffe', 'Preise', 'الأسعار', '价格', '요금', 'Тарифы'), [
    ('p', _t(
        "Les prix sont exprimés en MAD, par personne, groupe, véhicule ou trajet selon la "
        "prestation. Les inclusions et exclusions sont communiquées avant tout engagement ; aucun "
        "supplément non accepté n'est facturé.",
        "Prices are expressed in MAD, per person, group, vehicle or journey depending on the "
        "service. Inclusions and exclusions are communicated before any commitment is made; no "
        "unaccepted supplement is charged.",
        "Los precios se expresan en MAD, por persona, grupo, vehículo o trayecto según la "
        "prestación. Las inclusiones y exclusiones se comunican antes de cualquier compromiso; no "
        "se factura ningún suplemento no aceptado.",
        "I prezzi sono espressi in MAD, per persona, gruppo, veicolo o tragitto a seconda della "
        "prestazione. Le inclusioni e le esclusioni sono comunicate prima di qualsiasi impegno; "
        "nessun supplemento non accettato viene fatturato.",
        "Die Preise sind in MAD angegeben, je nach Leistung pro Person, Gruppe, Fahrzeug oder "
        "Fahrt. Ein- und Ausschlüsse werden vor jeder Verbindlichkeit mitgeteilt; nicht akzeptierte "
        "Zuschläge werden nicht berechnet.",
        "تُحدَّد الأسعار بالدرهم المغربي، للشخص أو للمجموعة أو للمركبة أو للرحلة حسب الخدمة. "
        "وتُبلَّغ الخدمات المشمولة وغير المشمولة قبل أي التزام؛ ولا يُحتسب أي مبلغ إضافي غير مقبول.",
        "价格以摩洛哥迪拉姆标示，视服务项目而定，按每人、每组、每车或每程计价。包含及不包含项目将在确认预订"
        "前告知；未经同意的附加费用不予收取。",
        "가격은 서비스별로 1인, 그룹, 차량 또는 구간 단위로 모로코 디르함(MAD)으로 표시됩니다. 포함 및 "
        "불포함 사항은 사전에 안내되며, 동의하지 않은 추가 요금은 청구되지 않습니다.",
        "Цены указаны в MAD — за человека, группу, автомобиль или поездку, в зависимости от "
        "услуги. Включённые и невключённые позиции сообщаются до принятия обязательств; "
        "непринятая доплата не взимается.")),
])

_b(29, _t('Paiement', 'Payment', 'Pago', 'Pagamento', 'Zahlung', 'الأداء', '付款', '결제',
          'Оплата'), [
    ('p', _t(
        "Les résidents règlent le jour de la prestation. Les visiteurs extérieurs versent une "
        "avance ou fournissent une carte bancaire de garantie lors de la confirmation ; le montant "
        "et les conditions sont précisés avant tout engagement. Les moyens de paiement acceptés "
        "sont les espèces, Visa, Mastercard et le virement bancaire.",
        "Residents pay on the day of the service. External visitors pay a deposit or provide a "
        "guarantee card upon confirmation; the amount and terms are specified before any "
        "commitment. Accepted means of payment are cash, Visa, Mastercard and bank transfer.",
        "Los residentes pagan el día de la prestación. Los visitantes externos abonan un anticipo "
        "o proporcionan una tarjeta bancaria de garantía en el momento de la confirmación; el "
        "importe y las condiciones se precisan antes de cualquier compromiso. Los medios de pago "
        "aceptados son efectivo, Visa, Mastercard y transferencia bancaria.",
        "I residenti pagano il giorno della prestazione. I visitatori esterni versano un anticipo o "
        "forniscono una carta bancaria di garanzia al momento della conferma; l'importo e le "
        "condizioni sono precisati prima di qualsiasi impegno. I mezzi di pagamento accettati sono "
        "contanti, Visa, Mastercard e bonifico bancario.",
        "Hausgäste zahlen am Tag der Leistung. Externe Besucher leisten bei der Bestätigung eine "
        "Anzahlung oder hinterlegen eine Garantiekarte; Betrag und Bedingungen werden vor jeder "
        "Verbindlichkeit mitgeteilt. Akzeptierte Zahlungsmittel sind Bargeld, Visa, Mastercard und "
        "Banküberweisung.",
        "يؤدي المقيمون المبلغ يوم تقديم الخدمة. أما الزوار الخارجيون فيؤدون دفعة مسبقة أو يقدمون "
        "بطاقة بنكية كضمان عند التأكيد؛ ويُحدَّد المبلغ والشروط قبل أي التزام. وتُقبل وسائل الأداء "
        "التالية: النقد وVisa وMastercard والتحويل البنكي.",
        "住客于服务当日结算。非住店访客须在确认时支付定金或提供银行卡作为担保；具体金额及条款将在预订确认"
        "前告知。可接受的付款方式包括现金、Visa、万事达卡及银行转账。",
        "투숙객은 서비스 당일 결제합니다. 외부 방문객은 확정 시 선입금을 지불하거나 보증 카드를 "
        "제공해야 하며, 금액 및 조건은 사전에 안내됩니다. 가능한 결제 수단은 현금, Visa, Mastercard 및 "
        "계좌 이체입니다.",
        "Проживающие гости оплачивают услугу в день её оказания. Внешние посетители вносят "
        "предоплату или предоставляют гарантийную карту при подтверждении; сумма и условия "
        "уточняются до принятия обязательств. Принимаются оплата наличными, картами Visa, "
        "Mastercard и банковским переводом.")),
])

_b(30, _t("Conditions générales d'annulation", 'General cancellation terms',
          'Condiciones generales de cancelación', 'Condizioni generali di cancellazione',
          'Allgemeine Stornobedingungen', 'الشروط العامة للإلغاء', '一般取消条款',
          '일반 취소 조건', 'Общие условия отмены'), [
    ('p', _t(
        "Les délais sont calculés selon la date et l'heure de début de la prestation, heure locale "
        "du Maroc. Toute annulation s'effectue par écrit. Un remboursement est accordé en cas "
        "d'annulation dans le délai gratuit ; une annulation tardive ou une non-présentation "
        "entraîne l'exigibilité de 100 % du prix de la prestation réservée, sous réserve des "
        "conditions particulières et des dispositions légales impératives. Les avances déjà "
        "versées sont déduites du montant dû.",
        "Deadlines are calculated according to the start date and time of the service, Morocco "
        "local time. Any cancellation must be made in writing. A refund is granted for cancellation "
        "within the free period; a late cancellation or no-show makes 100% of the price of the "
        "booked service payable, subject to specific terms and mandatory legal provisions. Deposits "
        "already paid are deducted from the amount due.",
        "Los plazos se calculan según la fecha y hora de inicio de la prestación, hora local de "
        "Marruecos. Toda cancelación se realiza por escrito. Se concede un reembolso en caso de "
        "cancelación dentro del plazo gratuito; una cancelación tardía o una no presentación "
        "implica la exigibilidad del 100 % del precio de la prestación reservada, sin perjuicio de "
        "las condiciones particulares y las disposiciones legales imperativas. Los anticipos ya "
        "abonados se deducen del importe adeudado.",
        "I termini sono calcolati in base alla data e all'ora di inizio della prestazione, ora "
        "locale del Marocco. Qualsiasi cancellazione avviene per iscritto. Un rimborso viene "
        "concesso in caso di cancellazione entro il termine gratuito; una cancellazione tardiva o "
        "una mancata presentazione comporta l'esigibilità del 100% del prezzo della prestazione "
        "prenotata, fatte salve le condizioni particolari e le disposizioni di legge imperative. "
        "Gli anticipi già versati vengono dedotti dall'importo dovuto.",
        "Die Fristen werden anhand des Beginndatums und der Beginnzeit der Leistung, marokkanische "
        "Ortszeit, berechnet. Jede Stornierung erfolgt schriftlich. Bei Stornierung innerhalb der "
        "kostenlosen Frist wird eine Rückerstattung gewährt; eine verspätete Stornierung oder "
        "Nichtanreise macht 100 % des Preises der gebuchten Leistung fällig, vorbehaltlich "
        "besonderer Bedingungen und zwingender gesetzlicher Vorschriften. Bereits geleistete "
        "Anzahlungen werden vom fälligen Betrag abgezogen.",
        "تُحتسب الآجال وفقًا لتاريخ وساعة بداية الخدمة، بالتوقيت المحلي للمغرب. ويتم كل إلغاء "
        "كتابةً. ويُمنح الاسترداد في حال الإلغاء داخل الأجل المجاني؛ أما الإلغاء المتأخر أو عدم "
        "الحضور فيستوجب أداء كامل ثمن الخدمة المحجوزة (100%)، مع مراعاة الشروط الخاصة والأحكام "
        "القانونية الآمرة. وتُخصَم الدفعات المسبقة المؤداة سلفًا من المبلغ المستحق.",
        "各项期限均依据服务开始的日期及时间（摩洛哥当地时间）计算。所有取消须以书面形式提出。若在免费取消"
        "期限内取消，将予退款；逾期取消或未到场将须支付所订服务价格的100%，但特别条款及强制性法律规定的"
        "效力不受影响。已付定金将从应付金额中扣除。",
        "기한은 서비스 시작 날짜 및 시간(모로코 현지 시간 기준)을 기준으로 산정됩니다. 모든 취소는 "
        "서면으로 이루어져야 합니다. 무료 취소 기한 내 취소 시 환불되며, 기한 경과 후 취소 또는 노쇼 "
        "시에는 예약된 서비스 가격의 100%가 청구됩니다. 단, 개별 조건 및 강행 법규의 효력에는 영향을 "
        "미치지 않습니다. 기지급된 선입금은 청구 금액에서 차감됩니다.",
        "Сроки рассчитываются исходя из даты и времени начала услуги по местному времени Марокко. "
        "Любая отмена оформляется в письменном виде. Возврат средств предоставляется при отмене в "
        "бесплатный период; поздняя отмена или неявка влечёт обязанность оплатить 100 % стоимости "
        "забронированной услуги, без ущерба для особых условий и императивных норм "
        "законодательства. Уже внесённые авансы вычитаются из причитающейся суммы.")),
    ('table', [
        (_t('Prestation', 'Service', 'Prestación', 'Prestazione', 'Leistung', 'الخدمة', '服务项目',
            '서비스', 'Услуга'),
         _t('Annulation gratuite', 'Free cancellation', 'Cancelación gratuita', 'Cancellazione gratuita',
            'Kostenlose Stornierung', 'الإلغاء المجاني', '免费取消条件', '무료 취소 조건', 'Бесплатная отмена')),
        (_t('Restaurant', 'Restaurant', 'Restaurante', 'Ristorante', 'Restaurant', 'المطعم', '餐厅',
            '레스토랑', 'Ресторан'),
         _t('Au moins 24 heures avant', 'At least 24 hours before', 'Al menos 24 horas antes',
            'Almeno 24 ore prima', 'Mindestens 24 Stunden vorher', 'قبل 24 ساعة على الأقل',
            '至少提前24小时', '최소 24시간 전', 'Не менее чем за 24 часа')),
        (_t('Hammam', 'Hammam', 'Hammam', 'Hammam', 'Hammam', 'الحمام', '汉马姆浴（Hammam）',
            '하맘', 'Хаммам'),
         _t('Au moins 24 heures avant', 'At least 24 hours before', 'Al menos 24 horas antes',
            'Almeno 24 ore prima', 'Mindestens 24 Stunden vorher', 'قبل 24 ساعة على الأقل',
            '至少提前24小时', '최소 24시간 전', 'Не менее чем за 24 часа')),
        (_t('Massage', 'Massage', 'Masaje', 'Massaggio', 'Massage', 'التدليك', '按摩',
            '마사지', 'Массаж'),
         _t('Au moins 24 heures avant', 'At least 24 hours before', 'Al menos 24 horas antes',
            'Almeno 24 ore prima', 'Mindestens 24 Stunden vorher', 'قبل 24 ساعة على الأقل',
            '至少提前24小时', '최소 24시간 전', 'Не менее чем за 24 часа')),
        (_t('Brushing', 'Blow-dry', 'Secado y peinado', 'Piega', 'Föhnen', 'تصفيف الشعر',
            '吹风造型', '드라이 스타일링', 'Укладка феном'),
         _t('Au moins 24 heures avant', 'At least 24 hours before', 'Al menos 24 horas antes',
            'Almeno 24 ore prima', 'Mindestens 24 Stunden vorher', 'قبل 24 ساعة على الأقل',
            '至少提前24小时', '최소 24시간 전', 'Не менее чем за 24 часа')),
        (_t('Visite guidée', 'Guided tour', 'Visita guiada', 'Visita guidata', 'Führung',
            'الجولة المرشدة', '导览游览', '가이드 투어', 'Экскурсия с гидом'),
         _t('Au moins 24 heures avant', 'At least 24 hours before', 'Al menos 24 horas antes',
            'Almeno 24 ore prima', 'Mindestens 24 Stunden vorher', 'قبل 24 ساعة على الأقل',
            '至少提前24小时', '최소 24시간 전', 'Не менее чем за 24 часа')),
        (_t('Tour des remparts', 'Ramparts tour', 'Tour de las murallas', 'Tour delle mura',
            'Stadtmauer-Tour', 'جولة الأسوار', '城墙之旅', '성벽 투어', 'Тур по крепостным стенам'),
         _t('Au moins 24 heures avant', 'At least 24 hours before', 'Al menos 24 horas antes',
            'Almeno 24 ore prima', 'Mindestens 24 Stunden vorher', 'قبل 24 ساعة على الأقل',
            '至少提前24小时', '최소 24시간 전', 'Не менее чем за 24 часа')),
        (_t('Atelier de cuisine', 'Cooking workshop', 'Taller de cocina', 'Laboratorio di cucina',
            'Kochworkshop', 'ورشة الطبخ', '烹饪工作坊', '쿠킹 클래스', 'Кулинарный мастер-класс'),
         _t('Au moins 48 heures avant', 'At least 48 hours before', 'Al menos 48 horas antes',
            'Almeno 48 ore prima', 'Mindestens 48 Stunden vorher', 'قبل 48 ساعة على الأقل',
            '至少提前48小时', '최소 48시간 전', 'Не менее чем за 48 часов')),
        (_t('Atelier de zellige', 'Zellige workshop', 'Taller de zellige', 'Laboratorio di zellige',
            'Zellige-Workshop', 'ورشة الزليج', '瓷砖拼花工作坊', '젤리지 공예 워크숍',
            'Мастер-класс по зеллиджу'),
         _t('Au moins 48 heures avant', 'At least 48 hours before', 'Al menos 48 horas antes',
            'Almeno 48 ore prima', 'Mindestens 48 Stunden vorher', 'قبل 48 ساعة على الأقل',
            '至少提前48小时', '최소 48시간 전', 'Не менее чем за 48 часов')),
        (_t('Excursions à la journée', 'Day excursions', 'Excursiones de un día',
            'Escursioni giornaliere', 'Tagesausflüge', 'الرحلات اليومية', '一日游', '당일 투어',
            'Однодневные экскурсии'),
         _t('Au moins 48 heures avant', 'At least 48 hours before', 'Al menos 48 horas antes',
            'Almeno 48 ore prima', 'Mindestens 48 Stunden vorher', 'قبل 48 ساعة على الأقل',
            '至少提前48小时', '최소 48시간 전', 'Не менее чем за 48 часов')),
        (_t('Transferts payants', 'Paid transfers', 'Traslados de pago', 'Transfer a pagamento',
            'Kostenpflichtige Transfers', 'خدمات النقل المؤدى عنها', '付费接送服务', '유료 픽업 서비스',
            'Платные трансферы'),
         _t('Au moins 24 heures avant', 'At least 24 hours before', 'Al menos 24 horas antes',
            'Almeno 24 ore prima', 'Mindestens 24 Stunden vorher', 'قبل 24 ساعة على الأقل',
            '至少提前24小时', '최소 24시간 전', 'Не менее чем за 24 часа')),
    ]),
    ('p', _t(
        "Les offres de séjour et le circuit désert ont leurs propres conditions, précisées aux "
        "articles 37 et 38.",
        "Stay packages and the desert circuit have their own terms, set out in articles 37 and 38.",
        "Las ofertas de estancia y el circuito del desierto tienen sus propias condiciones, "
        "precisadas en los artículos 37 y 38.",
        "Le offerte di soggiorno e il tour del deserto hanno condizioni proprie, precisate agli "
        "articoli 37 e 38.",
        "Aufenthaltsangebote und die Wüstentour haben eigene Bedingungen, die in den Artikeln 37 "
        "und 38 festgelegt sind.",
        "تخضع عروض الإقامة وجولة الصحراء لشروط خاصة بها، مفصَّلة في المادتين 37 و38.",
        "住宿套餐及沙漠之旅另有专门条款，详见第37条及第38条。",
        "스테이 패키지 및 사막 투어는 제37조 및 제38조에 명시된 별도의 조건이 적용됩니다.",
        "Пакетные предложения и пустынный тур имеют собственные условия, указанные в статьях 37 "
        "и 38.")),
])

_b(31, _t('Restaurant Saveurs de Fès', 'Restaurant — Saveurs de Fès', 'Restaurante — Saveurs de Fès',
          'Ristorante — Saveurs de Fès', 'Restaurant — Saveurs de Fès',
          'مطعم ساڤور دو فاس (نكهات فاس)', '餐厅——Saveurs de Fès（非斯风味）',
          '레스토랑 — Saveurs de Fès', 'Ресторан Saveurs de Fès'), [
    ('p', _t(
        "Le restaurant est accessible aux résidents comme aux visiteurs extérieurs. Petit-déjeuner "
        "de 7h à 12h ; déjeuner et dîner en service continu de 12h à minuit. La réservation "
        "préalable est obligatoire pour le déjeuner et le dîner.",
        "The restaurant is open to residents and outside visitors alike. Breakfast from 7am to "
        "noon; lunch and dinner served continuously from noon to midnight. Advance booking is "
        "mandatory for lunch and dinner.",
        "El restaurante es accesible tanto para los residentes como para los visitantes externos. "
        "Desayuno de 7h a 12h; almuerzo y cena en servicio continuo de 12h a medianoche. La reserva "
        "previa es obligatoria para el almuerzo y la cena.",
        "Il ristorante è accessibile sia ai residenti che ai visitatori esterni. Colazione dalle 7 "
        "alle 12; pranzo e cena con servizio continuo dalle 12 a mezzanotte. La prenotazione "
        "preventiva è obbligatoria per il pranzo e la cena.",
        "Das Restaurant steht Hausgästen ebenso wie externen Besuchern offen. Frühstück von 7 bis "
        "12 Uhr; Mittag- und Abendessen durchgehend von 12 Uhr bis Mitternacht. Für Mittag- und "
        "Abendessen ist eine vorherige Reservierung verpflichtend.",
        "يمكن للمقيمين والزوار الخارجيين على حد سواء ارتياد المطعم. الإفطار من 7 إلى 12؛ والغداء "
        "والعشاء بخدمة متواصلة من 12 إلى منتصف الليل. الحجز المسبق إلزامي بالنسبة للغداء والعشاء.",
        "住客与非住店访客均可光顾本餐厅。早餐时间为7点至12点；午餐与晚餐自12点至午夜连续供应。午餐及晚餐均须"
        "提前预订。",
        "레스토랑은 투숙객과 외부 방문객 모두 이용 가능합니다. 조식은 오전 7시~정오, 점심 및 저녁은 "
        "정오부터 자정까지 연속 운영됩니다. 점심과 저녁 식사는 사전 예약이 필수입니다.",
        "Ресторан открыт как для проживающих гостей, так и для внешних посетителей. Завтрак с 7:00 "
        "до 12:00; обед и ужин подаются без перерыва с 12:00 до полуночи. Предварительное "
        "бронирование обязательно для обеда и ужина.")),
    ('p', _t(
        "Menu Découverte : ⟦resto.discovery⟧ MAD par personne. Menu Table d'hôtes : ⟦resto.table⟧ MAD par personne (menus "
        "détaillés disponibles). Les consommations supplémentaires sont facturées séparément.",
        "Menu Découverte: ⟦resto.discovery⟧ MAD per person. Menu Table d'hôtes: ⟦resto.table⟧ MAD per person (detailed "
        "menus available). Additional items are billed separately.",
        "Menú Découverte: ⟦resto.discovery⟧ MAD por persona. Menú Table d'hôtes: ⟦resto.table⟧ MAD por persona (menús "
        "detallados disponibles). Los consumos adicionales se facturan por separado.",
        "Menu Découverte: ⟦resto.discovery⟧ MAD a persona. Menu Table d'hôtes: ⟦resto.table⟧ MAD a persona (menu dettagliati "
        "disponibili). I consumi supplementari sono fatturati separatamente.",
        "Menü Découverte: ⟦resto.discovery⟧ MAD pro Person. Menü Table d'hôtes: ⟦resto.table⟧ MAD pro Person (detaillierte "
        "Menüs verfügbar). Zusätzlicher Verzehr wird gesondert berechnet.",
        "قائمة الاكتشاف: ⟦resto.discovery⟧ درهمًا للشخص الواحد. قائمة مائدة الضيافة: ⟦resto.table⟧ درهمًا للشخص الواحد "
        "(القوائم التفصيلية متوفرة). وتُحتسب المشروبات والأطباق الإضافية على حدة.",
        "探索菜单（Menu Découverte）：每人⟦resto.discovery⟧迪拉姆。待客菜单（Menu Table d'hôtes）：每人⟦resto.table⟧迪拉姆"
        "（详细菜单可供查阅）。额外点单将另行收费。",
        "Découverte 메뉴: 1인당 ⟦resto.discovery⟧디르함. Table d'hôtes 메뉴: 1인당 ⟦resto.table⟧디르함(상세 메뉴 확인 가능). "
        "추가 주문 항목은 별도로 청구됩니다.",
        "Меню Découverte: ⟦resto.discovery⟧ MAD с человека. Меню Table d'hôtes: ⟦resto.table⟧ MAD с человека (подробные "
        "меню доступны). Дополнительные заказы оплачиваются отдельно.")),
    ('p', _t(
        "Les clients sont invités à signaler leurs allergies, intolérances et restrictions "
        "alimentaires ; les possibilités d'adaptation sont confirmées avant réservation. "
        "Annulation gratuite au moins 24 heures avant, 100 % au-delà.",
        "Guests are invited to report any allergies, intolerances and dietary restrictions; "
        "possible adaptations are confirmed before booking. Free cancellation at least 24 hours "
        "before, 100% thereafter.",
        "Se invita a los clientes a comunicar sus alergias, intolerancias y restricciones "
        "alimentarias; las posibilidades de adaptación se confirman antes de la reserva. "
        "Cancelación gratuita al menos 24 horas antes, 100 % después.",
        "I clienti sono invitati a segnalare le proprie allergie, intolleranze e restrizioni "
        "alimentari; le possibilità di adattamento sono confermate prima della prenotazione. "
        "Cancellazione gratuita almeno 24 ore prima, 100% oltre.",
        "Die Gäste werden gebeten, Allergien, Unverträglichkeiten und Ernährungseinschränkungen "
        "mitzuteilen; Anpassungsmöglichkeiten werden vor der Buchung bestätigt. Kostenlose "
        "Stornierung mindestens 24 Stunden vorher, danach 100 %.",
        "يُدعى العملاء إلى الإبلاغ عن حساسياتهم وعدم تحملهم لبعض الأطعمة وقيودهم الغذائية؛ وتُؤكَّد "
        "إمكانيات التكيف قبل الحجز. الإلغاء مجاني قبل 24 ساعة على الأقل، و100% بعد ذلك.",
        "欢迎客人提前告知过敏、不耐受及饮食限制等情况；相关调整可行性将在预订前予以确认。至少提前24小时"
        "取消可免费取消，逾期取消须支付全额费用（100%）。",
        "알레르기, 음식 불내증 및 식이 제한 사항이 있을 경우 사전에 알려 주시기 바라며, 조정 가능 여부는 "
        "예약 전에 확인됩니다. 최소 24시간 전 취소 시 무료이며, 그 이후에는 100%가 청구됩니다.",
        "Гостям предлагается сообщать об аллергиях, непереносимости и пищевых ограничениях; "
        "возможности адаптации меню подтверждаются до бронирования. Бесплатная отмена не менее "
        "чем за 24 часа, после этого — 100 %.")),
])

_b(32, _t('Bien-être et coiffure', 'Wellness and hairstyling', 'Bienestar y peluquería',
          'Benessere e parrucchiere', 'Wellness und Haarstyling', 'العناية والاسترخاء وتصفيف الشعر',
          '康养与美发', '웰니스 및 헤어 스타일링', 'Велнес и укладка'), [
    ('p', _t(
        "Ces prestations sont exclusivement réservées aux résidents, sur rendez-vous.",
        "These services are reserved exclusively for residents, by appointment.",
        "Estas prestaciones están reservadas exclusivamente a los residentes, con cita previa.",
        "Queste prestazioni sono riservate esclusivamente ai residenti, su appuntamento.",
        "Diese Leistungen sind ausschließlich Hausgästen vorbehalten und erfolgen nach "
        "Terminvereinbarung.",
        "تقتصر هذه الخدمات حصريًا على المقيمين، بموعد مسبق.",
        "此类服务仅供住客预约使用。",
        "이 서비스는 투숙객 전용이며 사전 예약이 필요합니다.",
        "Эти услуги предоставляются исключительно проживающим гостям по предварительной записи.")),
    ('ul', [
        _t("Hammam privatif : ⟦well.hammam⟧ MAD par personne, 45 minutes — savon noir, gommage et ghassoul.",
           "Private hammam: ⟦well.hammam⟧ MAD per person, 45 minutes — black soap, scrub and ghassoul.",
           "Hammam privado: ⟦well.hammam⟧ MAD por persona, 45 minutos — jabón negro, exfoliación y ghassoul.",
           "Hammam privato: ⟦well.hammam⟧ MAD a persona, 45 minuti — sapone nero, scrub e ghassoul.",
           "Privates Hammam: ⟦well.hammam⟧ MAD pro Person, 45 Minuten — schwarze Seife, Peeling und "
           "Ghassoul-Lehm.",
           "الحمام الخاص: ⟦well.hammam⟧ درهم للشخص الواحد، 45 دقيقة — الصابون البلدي والتقشير والغاسول.",
           "私人汉马姆浴：每人⟦well.hammam⟧迪拉姆，时长45分钟——含黑皂、去角质及盖苏尔泥。",
           "프라이빗 하맘: 1인당 ⟦well.hammam⟧디르함, 45분 — 블랙 솝, 스크럽, 가수울 점토 포함.",
           "Частный хаммам: ⟦well.hammam⟧ MAD с человека, 45 минут — чёрное мыло, скраб и гассуль."),
        _t("Massage 30 minutes : ⟦well.m30⟧ MAD. Massage 60 minutes : ⟦well.m60⟧ MAD.",
           "30-minute massage: ⟦well.m30⟧ MAD. 60-minute massage: ⟦well.m60⟧ MAD.",
           "Masaje de 30 minutos: ⟦well.m30⟧ MAD. Masaje de 60 minutos: ⟦well.m60⟧ MAD.",
           "Massaggio di 30 minuti: ⟦well.m30⟧ MAD. Massaggio di 60 minuti: ⟦well.m60⟧ MAD.",
           "30-minütige Massage: ⟦well.m30⟧ MAD. 60-minütige Massage: ⟦well.m60⟧ MAD.",
           "تدليك لمدة 30 دقيقة: ⟦well.m30⟧ درهمًا. تدليك لمدة 60 دقيقة: ⟦well.m60⟧ درهم.",
           "30分钟按摩：⟦well.m30⟧迪拉姆。60分钟按摩：⟦well.m60⟧迪拉姆。",
           "30분 마사지: ⟦well.m30⟧디르함. 60분 마사지: ⟦well.m60⟧디르함.",
           "Массаж 30 минут: ⟦well.m30⟧ MAD. Массаж 60 минут: ⟦well.m60⟧ MAD."),
        _t(
    'En réservation directe, profitez de 10\xa0% de réduction sur le hammam privatif (⟦well.hammam_direct⟧ MAD pour 45 minutes) et les massages (⟦well.m30_direct⟧ MAD pour 30 minutes ou ⟦well.m60_direct⟧ MAD pour une heure). Brushing exclu. Non cumulable avec une autre promotion sur le même soin.',
    'Direct booking — 10% off massages and hammam. Private hammam (45 minutes) ⟦well.hammam_direct⟧ MAD, Massage (30 minutes) ⟦well.m30_direct⟧ MAD, Massage (1 hour) ⟦well.m60_direct⟧ MAD. Blow-dries excluded. Cannot be combined with another offer on the same treatment.',
    'Reserva directa — 10\xa0% de descuento en masajes y hammam. Hammam privado (45 minutos) ⟦well.hammam_direct⟧ MAD, Masaje (30 minutos) ⟦well.m30_direct⟧ MAD, Masaje (1 hora) ⟦well.m60_direct⟧ MAD. Se excluye el peinado. No acumulable con otras promociones para el mismo tratamiento.',
    'Prenotazione diretta — 10% di sconto su massaggi e hammam. Hammam privato (45 minuti) ⟦well.hammam_direct⟧ MAD, Massaggio (30 minuti) ⟦well.m30_direct⟧ MAD, Massaggio (1 ora) ⟦well.m60_direct⟧ MAD. Piega esclusa. Non cumulabile con altre promozioni sullo stesso trattamento.',
    'Direktbuchung — 10\xa0% Rabatt auf Massagen und Hamam. Privates Hamam (45 Minuten) ⟦well.hammam_direct⟧ MAD, Massage (30 Minuten) ⟦well.m30_direct⟧ MAD, Massage (1 Stunde) ⟦well.m60_direct⟧ MAD. Föhnen ausgenommen. Nicht mit anderen Angeboten für dieselbe Behandlung kombinierbar.',
    'الحجز المباشر — خصم 10% على التدليك والحمام المغربي. حمام مغربي خاص (45 دقيقة) ⟦well.hammam_direct⟧ درهم, تدليك (30 دقيقة) ⟦well.m30_direct⟧ درهم, تدليك (ساعة واحدة) ⟦well.m60_direct⟧ درهم. لا يشمل الخصم تصفيف الشعر ولا يُجمع مع عرض آخر على الخدمة نفسها.',
    '直接预订 — 按摩及摩洛哥蒸汽浴享9折优惠. 私人摩洛哥蒸汽浴 (45分钟) ⟦well.hammam_direct⟧迪拉姆, 按摩 (30分钟) ⟦well.m30_direct⟧迪拉姆, 按摩 (1小时) ⟦well.m60_direct⟧迪拉姆. 吹风造型除外。不可与同一项目的其他优惠叠加使用。',
    '직접 예약 — 마사지 및 하맘 10% 할인. 프라이빗 하맘 (45분) ⟦well.hammam_direct⟧디르함, 마사지 (30분) ⟦well.m30_direct⟧디르함, 마사지 (1시간) ⟦well.m60_direct⟧디르함. 헤어 드라이는 제외되며 동일 서비스의 다른 할인과 중복 적용되지 않습니다.',
    'Прямое бронирование — Скидка 10% на массаж и хаммам. Индивидуальный хаммам (45 минут) ⟦well.hammam_direct⟧ MAD, Массаж (30 минут) ⟦well.m30_direct⟧ MAD, Массаж (1 час) ⟦well.m60_direct⟧ MAD. Укладка феном исключена. Скидка не суммируется с другими акциями на ту же процедуру.'),
        _t(
    'Le Rituel Alcazar — Hammam privatif 45 min, massage relaxant 60 min et thé à la menthe. 1 h 45 de soins · Prévoir 2 h. ⟦well.ritual⟧ MAD par personne, ou ⟦well.ritual_direct⟧ MAD si l’hébergement est réservé en direct.',
    'The Alcazar Ritual — Private hammam for 45 min, a 60-minute relaxing massage and mint tea. 1 h 45 of treatments · Allow 2 h. ⟦well.ritual⟧ MAD per person, or ⟦well.ritual_direct⟧ MAD for stays booked directly.',
    'El Ritual Alcazar — Hammam privado de 45 min, masaje relajante de 60 min y té a la menta. 1 h 45 de tratamientos · Prevea 2 h. ⟦well.ritual⟧ MAD por persona, o ⟦well.ritual_direct⟧ MAD con reserva directa del alojamiento.',
    'Il Rituale Alcazar — Hammam privato di 45 min, massaggio rilassante di 60 min e tè alla menta. 1 h 45 di trattamenti · Prevedere 2 ore. ⟦well.ritual⟧ MAD a persona, oppure ⟦well.ritual_direct⟧ MAD per soggiorni prenotati direttamente.',
    'Das Alcazar-Ritual — 45 Min. privates Hamam, 60 Min. Entspannungsmassage und Minztee. 1 Std. 45 Min. Behandlungen · 2 Std. einplanen. ⟦well.ritual⟧ MAD pro Person, bei Direktbuchung der Unterkunft ⟦well.ritual_direct⟧ MAD.',
    'طقوس ألكازار — حمام مغربي خاص لمدة 45 دقيقة، ثم تدليك للاسترخاء لمدة 60 دقيقة وشاي بالنعناع. ساعة و45 دقيقة للعناية · يرجى تخصيص ساعتين. ⟦well.ritual⟧ درهمًا للشخص، أو ⟦well.ritual_direct⟧ درهمًا عند حجز الإقامة مباشرة.',
    'Alcazar 尊享仪式 — 45分钟私人摩洛哥蒸汽浴、60分钟放松按摩及薄荷茶。 护理共105分钟，建议预留2小时。 每人⟦well.ritual⟧迪拉姆，直接预订住宿的住客每人⟦well.ritual_direct⟧迪拉姆。',
    '알카사르 리추얼 — 프라이빗 하맘 45분, 릴랙싱 마사지 60분, 민트차 제공. 관리 1시간 45분 · 총 2시간 소요 예정. 1인당 ⟦well.ritual⟧ MAD, 숙박 직접 예약 시 ⟦well.ritual_direct⟧ MAD.',
    'Ритуал «Алькасар» — Индивидуальный хаммам 45 минут, расслабляющий массаж 60 минут и мятный чай. Процедуры 1 ч 45 мин · Отведите 2 ч. ⟦well.ritual⟧ MAD с человека, при прямом бронировании проживания — ⟦well.ritual_direct⟧ MAD.'),
        _t("Brushing en chambre ou en suite : ⟦well.brushing⟧ MAD.",
           "Blow-dry in room or suite: ⟦well.brushing⟧ MAD.",
           "Secado y peinado en la habitación o suite: ⟦well.brushing⟧ MAD.",
           "Piega in camera o in suite: ⟦well.brushing⟧ MAD.",
           "Föhnen im Zimmer oder in der Suite: ⟦well.brushing⟧ MAD.",
           "تصفيف الشعر في الغرفة أو الجناح: ⟦well.brushing⟧ درهمًا.",
           "客房或套房内吹风造型服务：⟦well.brushing⟧迪拉姆。",
           "객실 또는 스위트룸 내 드라이 스타일링: ⟦well.brushing⟧디르함.",
           "Укладка феном в номере или люксе: ⟦well.brushing⟧ MAD."),
    ]),
    ('p', _t(
        "Les clients sont invités à signaler au professionnel les précautions nécessaires. "
        "Annulation gratuite au moins 24 heures avant, 100 % au-delà.",
        "Guests are invited to inform the practitioner of any necessary precautions. Free "
        "cancellation at least 24 hours before, 100% thereafter.",
        "Se invita a los clientes a comunicar al profesional las precauciones necesarias. "
        "Cancelación gratuita al menos 24 horas antes, 100 % después.",
        "I clienti sono invitati a segnalare al professionista le precauzioni necessarie. "
        "Cancellazione gratuita almeno 24 ore prima, 100% oltre.",
        "Die Gäste werden gebeten, dem Fachpersonal notwendige Vorsichtsmaßnahmen mitzuteilen. "
        "Kostenlose Stornierung mindestens 24 Stunden vorher, danach 100 %.",
        "يُدعى العملاء إلى إبلاغ المختص بالاحتياطات اللازمة. الإلغاء مجاني قبل 24 ساعة على الأقل، "
        "و100% بعد ذلك.",
        "请客人提前告知服务人员所需的注意事项。至少提前24小时取消可免费取消，逾期取消须支付全额费用。",
        "시술자에게 필요한 주의 사항을 미리 알려 주시기 바랍니다. 최소 24시간 전 취소 시 무료이며, 그 "
        "이후에는 100%가 청구됩니다.",
        "Гостям предлагается сообщить специалисту о необходимых мерах предосторожности. "
        "Бесплатная отмена не менее чем за 24 часа, после этого — 100 %.")),
])

_b(33, _t('Visites et remparts', 'Guided tours and ramparts', 'Visitas y murallas',
          'Visite e mura', 'Führungen und Stadtmauer', 'الجولات والأسوار', '导览游览与城墙之旅',
          '가이드 투어 및 성벽 투어', 'Экскурсии и крепостные стены'), [
    ('ul', [
        _t("Visite guidée de la médina à pied, demi-journée (2 à 3 heures) : ⟦exp.medina_half⟧ MAD par groupe de "
           "1 à 9 personnes.",
           "Half-day (2 to 3 hours) walking tour of the medina: ⟦exp.medina_half⟧ MAD per group of 1 to 9 people.",
           "Visita guiada de la medina a pie, media jornada (2 a 3 horas): ⟦exp.medina_half⟧ MAD por grupo de 1 a "
           "9 personas.",
           "Visita guidata della medina a piedi, mezza giornata (2-3 ore): ⟦exp.medina_half⟧ MAD a gruppo di 1-9 "
           "persone.",
           "Geführte Rundgang durch die Medina, halber Tag (2 bis 3 Stunden): ⟦exp.medina_half⟧ MAD pro Gruppe von "
           "1 bis 9 Personen.",
           "جولة مرشدة سيرًا على الأقدام في المدينة القديمة، نصف يوم (من ساعتين إلى 3 ساعات): 500 "
           "درهم لكل مجموعة من 1 إلى 9 أشخاص.",
           "徒步游览麦地那老城半日游（2至3小时）：每组（1至9人）⟦exp.medina_half⟧迪拉姆。",
           "반나절(2~3시간) 메디나 도보 가이드 투어: 1~9인 그룹당 ⟦exp.medina_half⟧디르함.",
           "Пешая экскурсия по медине на полдня (2–3 часа): ⟦exp.medina_half⟧ MAD за группу от 1 до 9 человек."),
        _t("Journée complète (4 à 6 heures) : ⟦exp.medina_full⟧ MAD par groupe de 1 à 9 personnes, déjeuner non "
           "inclus.",
           "Full day (4 to 6 hours): ⟦exp.medina_full⟧ MAD per group of 1 to 9 people, lunch not included.",
           "Jornada completa (4 a 6 horas): ⟦exp.medina_full⟧ MAD por grupo de 1 a 9 personas, almuerzo no "
           "incluido.",
           "Giornata intera (4-6 ore): ⟦exp.medina_full⟧ MAD a gruppo di 1-9 persone, pranzo non incluso.",
           "Ganztägig (4 bis 6 Stunden): ⟦exp.medina_full⟧ MAD pro Gruppe von 1 bis 9 Personen, Mittagessen nicht "
           "inbegriffen.",
           "يوم كامل (من 4 إلى 6 ساعات): ⟦exp.medina_full⟧ درهم لكل مجموعة من 1 إلى 9 أشخاص، دون شمول الغداء.",
           "全日游（4至6小时）：每组（1至9人）⟦exp.medina_full⟧迪拉姆，不含午餐。",
           "전일(4~6시간) 투어: 1~9인 그룹당 ⟦exp.medina_full⟧디르함, 점심 식사 불포함.",
           "Полный день (4–6 часов): ⟦exp.medina_full⟧ MAD за группу от 1 до 9 человек, обед не включён."),
        _t("Tour des remparts : 2 à 3 heures, ⟦exp.ramparts⟧ MAD par minivan, six passagers maximum.",
           "Ramparts tour: 2 to 3 hours, ⟦exp.ramparts⟧ MAD per minivan, maximum six passengers.",
           "Tour de las murallas: 2 a 3 horas, ⟦exp.ramparts⟧ MAD por furgoneta, máximo seis pasajeros.",
           "Tour delle mura: 2-3 ore, ⟦exp.ramparts⟧ MAD a minivan, massimo sei passeggeri.",
           "Stadtmauer-Tour: 2 bis 3 Stunden, ⟦exp.ramparts⟧ MAD pro Kleinbus, maximal sechs Fahrgäste.",
           "جولة الأسوار: من ساعتين إلى 3 ساعات، ⟦exp.ramparts⟧ درهم لكل حافلة صغيرة، بحد أقصى ستة ركاب.",
           "城墙之旅：时长2至3小时，每辆小巴⟦exp.ramparts⟧迪拉姆，最多可载6人。",
           "성벽 투어: 2~3시간, 미니밴당 ⟦exp.ramparts⟧디르함, 최대 6인 탑승.",
           "Тур по крепостным стенам: 2–3 часа, ⟦exp.ramparts⟧ MAD за минивэн, максимум шесть пассажиров."),
    ]),
    ('p', _t(
        "Les itinéraires peuvent faire l'objet d'une adaptation raisonnable selon les circonstances. "
        "Annulation gratuite au moins 24 heures avant, 100 % au-delà.",
        "Itineraries may be reasonably adapted according to circumstances. Free cancellation at "
        "least 24 hours before, 100% thereafter.",
        "Los itinerarios pueden adaptarse razonablemente según las circunstancias. Cancelación "
        "gratuita al menos 24 horas antes, 100 % después.",
        "Gli itinerari possono essere ragionevolmente adattati secondo le circostanze. "
        "Cancellazione gratuita almeno 24 ore prima, 100% oltre.",
        "Die Routen können je nach Umständen in angemessenem Rahmen angepasst werden. Kostenlose "
        "Stornierung mindestens 24 Stunden vorher, danach 100 %.",
        "يمكن إدخال تعديل معقول على المسارات حسب الظروف. الإلغاء مجاني قبل 24 ساعة على الأقل، "
        "و100% بعد ذلك.",
        "行程路线可根据实际情况做出合理调整。至少提前24小时取消可免费取消，逾期取消须支付全额费用。",
        "경로는 상황에 따라 합리적인 범위 내에서 조정될 수 있습니다. 최소 24시간 전 취소 시 무료이며, "
        "그 이후에는 100%가 청구됩니다.",
        "Маршруты могут быть разумно скорректированы в зависимости от обстоятельств. Бесплатная "
        "отмена не менее чем за 24 часа, после этого — 100 %.")),
])

_b(34, _t('Ateliers', 'Workshops', 'Talleres', 'Laboratori', 'Workshops', 'الورشات', '工作坊',
          '워크숍', 'Мастер-классы'), [
    ('ul', [
        _t("Atelier de cuisine marocaine : 3 à 4 heures, ⟦exp.cooking⟧ MAD par personne, ingrédients inclus — "
           "choix du plat, achat des ingrédients au souk, préparation au riad et dégustation.",
           "Moroccan cooking workshop: 3 to 4 hours, ⟦exp.cooking⟧ MAD per person, ingredients included — "
           "choice of dish, buying ingredients at the souk, preparation at the riad and tasting.",
           "Taller de cocina marroquí: 3 a 4 horas, ⟦exp.cooking⟧ MAD por persona, ingredientes incluidos — "
           "elección del plato, compra de ingredientes en el zoco, preparación en el riad y "
           "degustación.",
           "Laboratorio di cucina marocchina: 3-4 ore, ⟦exp.cooking⟧ MAD a persona, ingredienti inclusi — "
           "scelta del piatto, acquisto degli ingredienti al souk, preparazione al riad e "
           "degustazione.",
           "Workshop für marokkanische Küche: 3 bis 4 Stunden, ⟦exp.cooking⟧ MAD pro Person, Zutaten "
           "inbegriffen — Gerichtwahl, Einkauf der Zutaten auf dem Souk, Zubereitung im Riad und "
           "Verkostung.",
           "ورشة الطبخ المغربي: من 3 إلى 4 ساعات، ⟦exp.cooking⟧ درهم للشخص الواحد، شاملة المكونات — اختيار "
           "الطبق وشراء المكونات من السوق وتحضيره بالرياض وتذوقه.",
           "摩洛哥烹饪工作坊：时长3至4小时，每人⟦exp.cooking⟧迪拉姆，含食材——自选菜品、前往露天市场（souk）采购食材、"
           "于里亚德内烹制并品尝成品。",
           "모로코 쿠킹 클래스: 3~4시간, 1인당 ⟦exp.cooking⟧디르함, 재료 포함 — 요리 선택, 수크(시장)에서 재료 "
           "구매, 리아드에서 조리 및 시식.",
           "Мастер-класс по марокканской кухне: 3–4 часа, ⟦exp.cooking⟧ MAD с человека, ингредиенты включены "
           "— выбор блюда, покупка продуктов на суке, приготовление в риаде и дегустация."),
        _t("Atelier de zellige : 2 heures, ⟦exp.zellige⟧ MAD par personne, chez un artisan — organisation au "
           "riad possible pour les groupes d'au moins dix personnes, sur confirmation.",
           "Zellige workshop: 2 hours, ⟦exp.zellige⟧ MAD per person, at an artisan's workshop — can be "
           "organised at the riad for groups of ten or more, on confirmation.",
           "Taller de zellige: 2 horas, ⟦exp.zellige⟧ MAD por persona, en el taller de un artesano — "
           "organización en el riad posible para grupos de al menos diez personas, previa "
           "confirmación.",
           "Laboratorio di zellige: 2 ore, ⟦exp.zellige⟧ MAD a persona, presso un artigiano — organizzazione "
           "al riad possibile per gruppi di almeno dieci persone, su conferma.",
           "Zellige-Workshop: 2 Stunden, ⟦exp.zellige⟧ MAD pro Person, bei einem Kunsthandwerker — Organisation "
           "im Riad für Gruppen ab zehn Personen auf Bestätigung möglich.",
           "ورشة الزليج: ساعتان، ⟦exp.zellige⟧ درهم للشخص الواحد، لدى حرفي — يمكن تنظيمها بالرياض بالنسبة "
           "للمجموعات المكونة من عشرة أشخاص على الأقل، رهن التأكيد.",
           "瓷砖拼花（zellige）工作坊：时长2小时，每人⟦exp.zellige⟧迪拉姆，于工匠作坊进行——如为10人以上团体，经确认后"
           "可安排于里亚德内举行。",
           "젤리지 공예 워크숍: 2시간, 1인당 ⟦exp.zellige⟧디르함, 장인의 작업장에서 진행 — 10인 이상 단체의 경우 "
           "확정 시 리아드 내 진행도 가능합니다.",
           "Мастер-класс по зеллиджу: 2 часа, ⟦exp.zellige⟧ MAD с человека, в мастерской ремесленника — "
           "возможна организация в риаде для групп от десяти человек, по согласованию."),
    ]),
    ('p', _t(
        "Annulation gratuite au moins 48 heures avant, 100 % au-delà.",
        "Free cancellation at least 48 hours before, 100% thereafter.",
        "Cancelación gratuita al menos 48 horas antes, 100 % después.",
        "Cancellazione gratuita almeno 48 ore prima, 100% oltre.",
        "Kostenlose Stornierung mindestens 48 Stunden vorher, danach 100 %.",
        "الإلغاء مجاني قبل 48 ساعة على الأقل، و100% بعد ذلك.",
        "至少提前48小时取消可免费取消，逾期取消须支付全额费用。",
        "최소 48시간 전 취소 시 무료이며, 그 이후에는 100%가 청구됩니다.",
        "Бесплатная отмена не менее чем за 48 часов, после этого — 100 %.")),
])

_b(35, _t('Excursions à la journée', 'Day excursions', 'Excursiones de un día',
          'Escursioni giornaliere', 'Tagesausflüge', 'الرحلات اليومية', '一日游', '당일 투어',
          'Однодневные экскурсии'), [
    ('p', _t(
        "Minivan privé, six passagers maximum.",
        "Private minivan, maximum six passengers.",
        "Furgoneta privada, máximo seis pasajeros.",
        "Minivan privato, massimo sei passeggeri.",
        "Privater Kleinbus, maximal sechs Fahrgäste.",
        "حافلة صغيرة خاصة، بحد أقصى ستة ركاب.",
        "私人小巴，最多可载6人。",
        "전용 미니밴, 최대 6인 탑승.",
        "Частный минивэн, максимум шесть пассажиров.")),
    ('ul', [
        _t("Volubilis, Meknès et Moulay Idriss Zerhoun : ⟦exp.volubilis⟧ MAD par véhicule.",
           "Volubilis, Meknes and Moulay Idriss Zerhoun: ⟦exp.atlas⟧ MAD per vehicle.",
           "Volubilis, Mequínez y Mulay Idris Zerhún: ⟦exp.volubilis⟧ MAD por vehículo.",
           "Volubilis, Meknes e Moulay Idriss Zerhoun: ⟦exp.atlas⟧ MAD a veicolo.",
           "Volubilis, Meknès und Moulay Idriss Zerhoun: ⟦exp.volubilis⟧ MAD pro Fahrzeug.",
           "وليلي ومكناس ومولاي إدريس زرهون: ⟦exp.atlas⟧ درهمًا للمركبة الواحدة.",
           "瓦卢比利斯（Volubilis）、梅克内斯（Meknès）及穆莱·伊德里斯·泽尔洪（Moulay Idriss Zerhoun）："
           "每车⟦exp.volubilis⟧迪拉姆。",
           "볼루빌리스, 메크네스, 물레이 이드리스 제르훈: 차량당 ⟦exp.atlas⟧디르함.",
           "Волюбилис, Мекнес и Мулай-Идрис-Зерхун: ⟦exp.volubilis⟧ MAD за автомобиль."),
        _t("Moyen Atlas, Ifrane et Azrou : ⟦exp.atlas⟧ MAD par véhicule.",
           "Middle Atlas, Ifrane and Azrou: ⟦exp.volubilis⟧ MAD per vehicle.",
           "Atlas Medio, Ifrane y Azrou: ⟦exp.atlas⟧ MAD por vehículo.",
           "Medio Atlante, Ifrane e Azrou: ⟦exp.volubilis⟧ MAD a veicolo.",
           "Mittlerer Atlas, Ifrane und Azrou: ⟦exp.atlas⟧ MAD pro Fahrzeug.",
           "الأطلس المتوسط وإفران وآزرو: ⟦exp.volubilis⟧ درهمًا للمركبة الواحدة.",
           "中阿特拉斯山区、伊夫兰（Ifrane）及阿兹鲁（Azrou）：每车⟦exp.atlas⟧迪拉姆。",
           "미들 아틀라스, 이프란, 아즈루: 차량당 ⟦exp.volubilis⟧디르함.",
           "Средний Атлас, Ифран и Азру: ⟦exp.atlas⟧ MAD за автомобиль."),
        _t("Chefchaouen : ⟦exp.chefchaouen⟧ MAD par véhicule.",
           "Chefchaouen: ⟦exp.chefchaouen⟧ MAD per vehicle.",
           "Chefchaouen: ⟦exp.chefchaouen⟧ MAD por vehículo.",
           "Chefchaouen: ⟦exp.chefchaouen⟧ MAD a veicolo.",
           "Chefchaouen: ⟦exp.chefchaouen⟧ MAD pro Fahrzeug.",
           "شفشاون: ⟦exp.chefchaouen⟧ درهمًا للمركبة الواحدة.",
           "舍夫沙万（Chefchaouen）：每车⟦exp.chefchaouen⟧迪拉姆。",
           "셰프샤우엔: 차량당 ⟦exp.chefchaouen⟧디르함.",
           "Шефшауэн: ⟦exp.chefchaouen⟧ MAD за автомобиль."),
    ]),
    ('p', _t(
        "Le transport aller-retour et le chauffeur sont inclus. Le déjeuner, les billets d'entrée "
        "et les guides locaux ne sont pas inclus. Des adaptations raisonnables peuvent intervenir "
        "selon les conditions de circulation, de météo et d'accès. Annulation gratuite au moins 48 "
        "heures avant, 100 % au-delà.",
        "Round-trip transport and driver are included. Lunch, entry tickets and local guides are "
        "not included. Reasonable adjustments may be made depending on traffic, weather and "
        "access conditions. Free cancellation at least 48 hours before, 100% thereafter.",
        "El transporte de ida y vuelta y el chófer están incluidos. El almuerzo, las entradas y los "
        "guías locales no están incluidos. Pueden realizarse adaptaciones razonables según las "
        "condiciones de circulación, meteorológicas y de acceso. Cancelación gratuita al menos 48 "
        "horas antes, 100 % después.",
        "Il trasporto andata e ritorno e l'autista sono inclusi. Il pranzo, i biglietti d'ingresso e "
        "le guide locali non sono inclusi. Possono essere apportati adeguamenti ragionevoli in base "
        "alle condizioni di traffico, meteo e di accesso. Cancellazione gratuita almeno 48 ore "
        "prima, 100% oltre.",
        "Hin- und Rücktransport sowie Fahrer sind inbegriffen. Mittagessen, Eintrittskarten und "
        "örtliche Führer sind nicht inbegriffen. Angemessene Anpassungen können je nach Verkehr-, "
        "Wetter- und Zugangsbedingungen vorgenommen werden. Kostenlose Stornierung mindestens 48 "
        "Stunden vorher, danach 100 %.",
        "يشمل السعر النقل ذهابًا وإيابًا والسائق. ولا يشمل الغداء وتذاكر الدخول والمرشدين المحليين. "
        "ويمكن إجراء تعديلات معقولة حسب أوضاع المرور والطقس وظروف الولوج. الإلغاء مجاني قبل 48 ساعة "
        "على الأقل، و100% بعد ذلك.",
        "价格包含往返交通及司机服务，不含午餐、门票及当地导游费用。可根据交通、天气及通行状况做出合理调整。"
        "至少提前48小时取消可免费取消，逾期取消须支付全额费用。",
        "왕복 교통편 및 기사 서비스가 포함됩니다. 점심 식사, 입장권 및 현지 가이드는 포함되지 않습니다. "
        "교통, 날씨 및 접근 상황에 따라 합리적인 범위 내에서 조정될 수 있습니다. 최소 48시간 전 취소 시 "
        "무료이며, 그 이후에는 100%가 청구됩니다.",
        "Транспорт туда и обратно, а также водитель включены. Обед, входные билеты и услуги "
        "местных гидов не включены. Возможны разумные корректировки в зависимости от дорожных, "
        "погодных условий и условий доступа. Бесплатная отмена не менее чем за 48 часов, после "
        "этого — 100 %.")),
])

_b(36, _t('Transferts', 'Transfers', 'Traslados', 'Transfer', 'Transfers', 'خدمات النقل',
          '接送服务', '픽업 서비스', 'Трансферы'), [
    ('p', _t(
        "Aéroport de Fès-Saïss : ⟦transfer.airport⟧ MAD par trajet et véhicule. Gare de Fès : ⟦transfer.station⟧ MAD par trajet "
        "et véhicule. Le client fournit les références et horaires de vol ou de train, le nombre de "
        "passagers et les informations nécessaires concernant les bagages.",
        "Fès-Saïss airport: ⟦transfer.airport⟧ MAD per journey and vehicle. Fès train station: ⟦transfer.station⟧ MAD per "
        "journey and vehicle. The guest provides flight or train references and times, the number "
        "of passengers and the necessary luggage information.",
        "Aeropuerto de Fez-Saïss: ⟦transfer.airport⟧ MAD por trayecto y vehículo. Estación de tren de Fez: 100 "
        "MAD por trayecto y vehículo. El cliente facilita las referencias y horarios del vuelo o "
        "tren, el número de pasajeros y la información necesaria sobre el equipaje.",
        "Aeroporto di Fes-Saïss: ⟦transfer.airport⟧ MAD a tragitto e veicolo. Stazione ferroviaria di Fes: ⟦transfer.station⟧ MAD "
        "a tragitto e veicolo. Il cliente fornisce i riferimenti e gli orari del volo o del treno, "
        "il numero di passeggeri e le informazioni necessarie sui bagagli.",
        "Flughafen Fès-Saïss: ⟦transfer.airport⟧ MAD pro Fahrt und Fahrzeug. Bahnhof Fès: ⟦transfer.station⟧ MAD pro Fahrt und "
        "Fahrzeug. Der Gast gibt die Flug- oder Zugdaten und -zeiten, die Anzahl der Passagiere und "
        "die notwendigen Gepäckinformationen an.",
        "مطار فاس-سايس: ⟦transfer.airport⟧ درهم للرحلة والمركبة الواحدة. محطة قطار فاس: ⟦transfer.station⟧ درهم للرحلة والمركبة "
        "الواحدة. ويقدم العميل مراجع وتوقيت الرحلة الجوية أو القطار، وعدد الركاب، والمعلومات اللازمة "
        "بخصوص الأمتعة.",
        "非斯-赛斯机场：每程每车⟦transfer.airport⟧迪拉姆。非斯火车站：每程每车⟦transfer.station⟧迪拉姆。客人须提供航班或列车编号及时间、"
        "乘客人数及必要的行李信息。",
        "페스-사이스 공항: 편도 차량당 ⟦transfer.airport⟧디르함. 페스 기차역: 편도 차량당 ⟦transfer.station⟧디르함. 고객은 항공편 또는 "
        "열차 정보 및 시간, 탑승 인원 수, 수하물 관련 필요 정보를 제공해야 합니다.",
        "Аэропорт Фес-Саисс: ⟦transfer.airport⟧ MAD за поездку и автомобиль. Вокзал Феса: ⟦transfer.station⟧ MAD за поездку и "
        "автомобиль. Клиент предоставляет данные и время рейса или поезда, количество пассажиров и "
        "необходимую информацию о багаже.")),
    ('p', _t(
        "L'annulation des transferts payants est gratuite au moins 24 heures avant, 100 % au-delà. "
        "Les conditions du transfert offert (article 21) restent applicables ; un transfert offert "
        "annulé n'est jamais facturé automatiquement ⟦transfer.airport⟧ MAD.",
        "Cancellation of paid transfers is free at least 24 hours before, 100% thereafter. The "
        "terms of the complimentary transfer (article 21) remain applicable; a cancelled "
        "complimentary transfer is never automatically charged at ⟦transfer.airport⟧ MAD.",
        "La cancelación de los traslados de pago es gratuita al menos 24 horas antes, 100 % "
        "después. Las condiciones del traslado ofrecido (artículo 21) siguen siendo aplicables; un "
        "traslado ofrecido cancelado nunca se factura automáticamente a ⟦transfer.airport⟧ MAD.",
        "La cancellazione dei transfer a pagamento è gratuita almeno 24 ore prima, 100% oltre. Le "
        "condizioni del transfer offerto (articolo 21) restano applicabili; un transfer offerto "
        "cancellato non viene mai fatturato automaticamente a ⟦transfer.airport⟧ MAD.",
        "Die Stornierung kostenpflichtiger Transfers ist mindestens 24 Stunden vorher kostenlos, "
        "danach 100 %. Die Bedingungen des kostenlosen Transfers (Artikel 21) bleiben anwendbar; "
        "ein stornierter kostenloser Transfer wird niemals automatisch mit ⟦transfer.airport⟧ MAD berechnet.",
        "إلغاء خدمات النقل المؤدى عنها مجاني قبل 24 ساعة على الأقل، و100% بعد ذلك. وتبقى شروط النقل "
        "المجاني (المادة 21) سارية؛ ولا يُحتسب مبلغ ⟦transfer.airport⟧ درهم تلقائيًا أبدًا عن نقل مجاني تم إلغاؤه.",
        "付费接送服务取消须至少提前24小时方可免费取消，逾期取消须支付全额费用。赠送接送服务的相关条件"
        "（见第21条）仍然适用；若取消赠送的接送服务，绝不会自动收取⟦transfer.airport⟧迪拉姆费用。",
        "유료 픽업 서비스의 취소는 최소 24시간 전에는 무료이며, 그 이후에는 100%가 청구됩니다. 무료 "
        "픽업 서비스(제21조)의 조건은 계속 적용되며, 무료 픽업 서비스를 취소하더라도 ⟦transfer.airport⟧디르함이 자동으로 "
        "청구되지 않습니다.",
        "Отмена платных трансферов бесплатна не менее чем за 24 часа, после этого — 100 %. "
        "Условия бесплатного трансфера (статья 21) остаются в силе; за отменённый бесплатный "
        "трансфер никогда не взимается автоматически ⟦transfer.airport⟧ MAD.")),
])

# Article 37 — garde-fou cahier §6.5/§37 : reste disponible uniquement dans les sources et la
# prévisualisation tant que le circuit désert n'est pas activé en production (DESERT_CIRCUIT_PUBLISHED
# dans build.py). Rendu conditionnel, pas de rubrique nominative sur l'organisateur.
ARTICLE_37 = (37, _t('Circuit désert Fès–Marrakech', 'Desert circuit Fès–Marrakech',
                      'Circuito desierto Fez–Marrakech', 'Tour del deserto Fes–Marrakech',
                      'Wüstentour Fès–Marrakesch', 'جولة الصحراء فاس — مراكش',
                      '非斯—马拉喀什沙漠之旅', '페스-마라케시 사막 투어', 'Пустынный тур Фес—Марракеш'), [
    ('p', _t(
        "Circuit privé de trois jours et deux nuits, pour deux à six voyageurs, dans les deux sens.",
        "Private three-day, two-night circuit, for two to six travellers, in both directions.",
        "Circuito privado de tres días y dos noches, para dos a seis viajeros, en ambos sentidos.",
        "Tour privato di tre giorni e due notti, per due-sei viaggiatori, in entrambe le direzioni.",
        "Private Drei-Tages-Tour mit zwei Übernachtungen für zwei bis sechs Reisende, in beide "
        "Richtungen.",
        "جولة خاصة لمدة ثلاثة أيام وليلتين، لعدد يتراوح بين مسافرَين وستة مسافرين، في الاتجاهين.",
        "三天两晚私人环线旅行，适合2至6名旅客，可往返两个方向出发。",
        "2박 3일 전용 투어, 2~6인, 양방향 운행.",
        "Частный тур на три дня с двумя ночёвками, для двух-шести путешественников, в обоих "
        "направлениях.")),
    ('ul', [
        _t("Deux voyageurs : ⟦desert.pax2⟧ MAD par personne.", "Two travellers: ⟦desert.pax2⟧ MAD per person.",
           "Dos viajeros: ⟦desert.pax2⟧ MAD por persona.", "Due viaggiatori: ⟦desert.pax2⟧ MAD a persona.",
           "Zwei Reisende: ⟦desert.pax2⟧ MAD pro Person.", "مسافران: ⟦desert.pax2⟧ درهمًا للشخص الواحد.",
           "2人出行：每人⟦desert.pax2⟧迪拉姆。", "2인: 1인당 ⟦desert.pax2⟧디르함.", "Два путешественника: ⟦desert.pax2⟧ MAD с человека."),
        _t("Trois voyageurs : ⟦desert.pax3⟧ MAD par personne.", "Three travellers: ⟦desert.pax3⟧ MAD per person.",
           "Tres viajeros: ⟦desert.pax3⟧ MAD por persona.", "Tre viaggiatori: ⟦desert.pax3⟧ MAD a persona.",
           "Drei Reisende: ⟦desert.pax3⟧ MAD pro Person.", "ثلاثة مسافرين: ⟦desert.pax3⟧ درهمًا للشخص الواحد.",
           "3人出行：每人⟦desert.pax3⟧迪拉姆。", "3인: 1인당 ⟦desert.pax3⟧디르함.", "Три путешественника: ⟦desert.pax3⟧ MAD с человека."),
        _t("Quatre à six voyageurs : ⟦desert.pax4⟧ MAD par personne.",
           "Four to six travellers: ⟦desert.pax4⟧ MAD per person.",
           "Cuatro a seis viajeros: ⟦desert.pax4⟧ MAD por persona.", "Da quattro a sei viaggiatori: ⟦desert.pax4⟧ MAD "
           "a persona.", "Vier bis sechs Reisende: ⟦desert.pax4⟧ MAD pro Person.",
           "من أربعة إلى ستة مسافرين: ⟦desert.pax4⟧ درهمًا للشخص الواحد.",
           "4至6人出行：每人⟦desert.pax4⟧迪拉姆。", "4~6인: 1인당 ⟦desert.pax4⟧디르함.",
           "От четырёх до шести путешественников: ⟦desert.pax4⟧ MAD с человека."),
    ]),
    ('p', _t(
        "Inclus : minivan privé avec chauffeur, carburant et transport, deux nuits, deux "
        "petits-déjeuners, deux dîners, accès au bivouac et une expérience dans les dunes (à dos de "
        "dromadaire ou en 4×4, selon les modalités convenues). Non inclus : déjeuners, billets "
        "d'entrée et guides locaux.",
        "Included: private minivan with driver, fuel and transport, two nights, two breakfasts, "
        "two dinners, access to the bivouac camp and a dune experience (by camel or 4x4, as "
        "agreed). Not included: lunches, entry tickets and local guides.",
        "Incluido: furgoneta privada con chófer, combustible y transporte, dos noches, dos "
        "desayunos, dos cenas, acceso al vivac y una experiencia en las dunas (en camello o en 4x4, "
        "según las modalidades acordadas). No incluido: almuerzos, entradas y guías locales.",
        "Incluso: minivan privato con autista, carburante e trasporto, due notti, due colazioni, "
        "due cene, accesso al bivacco e un'esperienza nelle dune (in cammello o in 4x4, secondo le "
        "modalità concordate). Non incluso: pranzi, biglietti d'ingresso e guide locali.",
        "Inbegriffen: privater Kleinbus mit Fahrer, Kraftstoff und Transport, zwei Übernachtungen, "
        "zwei Frühstücke, zwei Abendessen, Zugang zum Biwak und ein Dünenerlebnis (per Kamel oder "
        "Geländewagen, je nach Vereinbarung). Nicht inbegriffen: Mittagessen, Eintrittskarten und "
        "örtliche Führer.",
        "يشمل: حافلة صغيرة خاصة مع سائق ووقود ونقل، وليلتين، وإفطارين، وعشاءين، وولوج المخيم، "
        "وتجربة في الكثبان الرملية (على ظهر الجمل أو بسيارة 4×4، حسب الصيغة المتفق عليها). ولا "
        "يشمل: وجبات الغداء وتذاكر الدخول والمرشدين المحليين.",
        "包含：配司机的私人小巴、燃油及交通费用、两晚住宿、两次早餐、两次晚餐、营地使用权及沙丘体验（骑乘"
        "骆驼或乘坐四驱车，具体方式另行商定）。不包含：午餐、门票及当地导游费用。",
        "포함 사항: 기사 포함 전용 미니밴, 연료 및 이동, 2박 숙박, 조식 2회, 석식 2회, 비박 캠프 이용 "
        "및 사막 체험(낙타 또는 4WD, 합의된 방식에 따름). 불포함 사항: 점심 식사, 입장권, 현지 가이드.",
        "Включено: частный минивэн с водителем, топливо и транспорт, две ночёвки, два завтрака, "
        "два ужина, доступ к биваку и впечатление от дюн (на верблюде или на внедорожнике — по "
        "согласованию). Не включено: обеды, входные билеты и услуги местных гидов.")),
    ('p', _t(
        "Hébergements de référence : DWO Golden Camp Merzouga ou bivouac de luxe équivalent ; "
        "Auberge Ayouze ou établissement équivalent à Aït Ben Haddou ou dans la région de "
        "Ouarzazate. Les hébergements définitifs sont confirmés à la réservation. Les temps de "
        "conduite indiqués sont indicatifs, hors pauses et visites.",
        "Reference accommodation: DWO Golden Camp Merzouga or an equivalent luxury bivouac camp; "
        "Auberge Ayouze or an equivalent establishment in Aït Ben Haddou or the Ouarzazate region. "
        "Final accommodation is confirmed at booking. Driving times given are indicative, excluding "
        "breaks and visits.",
        "Alojamientos de referencia: DWO Golden Camp Merzouga o vivac de lujo equivalente; Auberge "
        "Ayouze o establecimiento equivalente en Aït Ben Haddou o en la región de Uarzazate. Los "
        "alojamientos definitivos se confirman en el momento de la reserva. Los tiempos de "
        "conducción indicados son orientativos, sin contar las pausas y las visitas.",
        "Alloggi di riferimento: DWO Golden Camp Merzouga o bivacco di lusso equivalente; Auberge "
        "Ayouze o struttura equivalente ad Aït Ben Haddou o nella regione di Ouarzazate. Gli alloggi "
        "definitivi sono confermati alla prenotazione. I tempi di guida indicati sono indicativi, "
        "escluse le pause e le visite.",
        "Referenzunterkünfte: DWO Golden Camp Merzouga oder ein gleichwertiges Luxus-Biwak; Auberge "
        "Ayouze oder eine gleichwertige Unterkunft in Aït Ben Haddou oder in der Region Ouarzazate. "
        "Die endgültigen Unterkünfte werden bei der Buchung bestätigt. Die angegebenen Fahrzeiten "
        "sind Richtwerte, ohne Pausen und Besichtigungen.",
        "أماكن الإقامة المرجعية: DWO Golden Camp بمرزوكة أو مخيم فاخر مماثل؛ Auberge Ayouze أو مؤسسة "
        "مماثلة بآيت بن حدو أو في منطقة ورزازات. وتُؤكَّد أماكن الإقامة النهائية عند الحجز. وتُعتبر "
        "مدد القيادة المذكورة إرشادية، دون احتساب فترات التوقف والزيارات.",
        "参考住宿：梅尔祖卡DWO Golden Camp或同等豪华营地；艾本哈杜（Aït Ben Haddou）或瓦尔扎扎特地区的"
        "Auberge Ayouze或同等住宿。最终住宿安排将在预订时确认。所示车程时间仅供参考，未计入休息及游览"
        "时间。",
        "참고 숙소: 메르주가 DWO Golden Camp 또는 이에 준하는 럭셔리 비박 캠프; 아이트 벤 하두 또는 "
        "와르자자트 지역의 Auberge Ayouze 또는 이에 준하는 숙소. 최종 숙소는 예약 시 확정됩니다. 안내된 "
        "주행 시간은 휴식 및 관광 시간을 제외한 참고용입니다.",
        "Базовое размещение: DWO Golden Camp в Мерзуге или аналогичный люксовый бивак; Auberge "
        "Ayouze или аналогичное заведение в Айт-Бен-Хадду или в регионе Уарзазат. Окончательное "
        "размещение подтверждается при бронировании. Указанное время в пути является "
        "ориентировочным, без учёта остановок и экскурсий.")),
    ('p', _t(
        "Paiement : 50 % à la confirmation, solde avant le départ. Annulation : sans frais à 30 "
        "jours ou plus ; 50 % de 15 jours inclus à moins de 30 jours ; 100 % à moins de 15 jours ; "
        "100 % en cas de non-présentation.",
        "Payment: 50% on confirmation, balance before departure. Cancellation: free of charge 30 "
        "days or more before; 50% from 15 up to (but not including) 30 days before; 100% less than "
        "15 days before; 100% for a no-show.",
        "Pago: 50 % en la confirmación, saldo antes de la salida. Cancelación: sin gastos a 30 días "
        "o más; 50 % desde 15 días inclusive hasta menos de 30 días; 100 % a menos de 15 días; 100 "
        "% en caso de no presentación.",
        "Pagamento: 50% alla conferma, saldo prima della partenza. Cancellazione: senza spese a 30 "
        "giorni o più; 50% da 15 giorni incluso a meno di 30 giorni; 100% a meno di 15 giorni; 100% "
        "in caso di mancata presentazione.",
        "Zahlung: 50 % bei Bestätigung, Restbetrag vor Abreise. Stornierung: kostenlos ab 30 Tagen "
        "oder mehr; 50 % ab 15 bis unter 30 Tagen; 100 % bei weniger als 15 Tagen; 100 % bei "
        "Nichtanreise.",
        "الأداء: 50% عند التأكيد، والباقي قبل المغادرة. الإلغاء: دون مصاريف عند 30 يومًا أو أكثر؛ "
        "50% بين 15 يومًا (ضمنًا) وأقل من 30 يومًا؛ 100% في أقل من 15 يومًا؛ 100% في حال عدم "
        "الحضور.",
        "付款方式：确认时支付50%，余款于出发前结清。取消政策：提前30天及以上取消不收费；提前15天（含）至"
        "不足30天取消收取50%；不足15天取消收取100%；未到场收取100%。",
        "결제: 확정 시 50%, 잔액은 출발 전 결제. 취소: 30일 이상 전 취소 시 무료; 15일(포함)~30일 "
        "미만 전 취소 시 50%; 15일 미만 전 취소 시 100%; 노쇼 시 100%.",
        "Оплата: 50 % при подтверждении, остаток — до отъезда. Отмена: бесплатно за 30 дней и "
        "более; 50 % от 15 (включительно) до менее чем 30 дней; 100 % менее чем за 15 дней; 100 % "
        "при неявке.")),
    ('p', _t(
        "Les modalités particulières nécessaires sont définies avant l'activation commerciale du "
        "circuit.",
        "The specific arrangements required are defined before the circuit's commercial "
        "activation.",
        "Las modalidades particulares necesarias se definen antes de la activación comercial del "
        "circuito.",
        "Le modalità particolari necessarie sono definite prima dell'attivazione commerciale del "
        "tour.",
        "Die erforderlichen besonderen Modalitäten werden vor der kommerziellen Aktivierung der "
        "Tour festgelegt.",
        "تُحدَّد الصيغ الخاصة الضرورية قبل التفعيل التجاري للجولة.",
        "必要的具体安排细节将在该环线旅行正式商用启动前另行确定。",
        "필요한 세부 운영 사항은 해당 투어의 상업적 운영 개시 전에 결정됩니다.",
        "Необходимые особые условия определяются до коммерческого запуска тура.")),
])

_b(38, _t('Offres de séjour', 'Stay packages', 'Ofertas de estancia', 'Offerte di soggiorno',
          'Aufenthaltsangebote', 'عروض الإقامة', '住宿套餐', '스테이 패키지',
          'Пакетные предложения'), [
    ('p', _t(
        "Quatre offres sont proposées : L'Escapade à deux (deux nuits), L'Escapade en famille (deux nuits), L'Âme de Fès (trois nuits) et Fès en Famille (quatre nuits). Elles sont exclusivement accessibles sur réservation directe et devis personnalisé ; aucun prix fixe ou tarif enfant n'est publié pour ces offres.",
        "Four packages are offered: The Getaway for Two (two nights), The Family Getaway (two nights), The Soul of Fès (three nights) and Fès as a Family (four nights). They are available exclusively through direct booking and a tailor-made quote; no fixed price or child rate is published for these packages.",
        "Se proponen cuatro ofertas: La Escapada en pareja (dos noches), La Escapada en familia (dos noches), El Alma de Fez (tres noches) y Fez en Familia (cuatro noches). Son accesibles exclusivamente mediante reserva directa y presupuesto personalizado; no se publica ningún precio fijo ni tarifa infantil para estas ofertas.",
        "Vengono proposte quattro offerte: La Fuga in due (due notti), La Fuga in famiglia (due notti), L'Anima di Fès (tre notti) e Fès in Famiglia (quattro notti). Sono accessibili esclusivamente su prenotazione diretta e preventivo personalizzato; nessun prezzo fisso o tariffa bambino è pubblicato per queste offerte.",
        "Es werden vier Angebote vorgeschlagen: Der Kurzurlaub zu zweit (zwei Nächte), Der Familienkurzurlaub (zwei Nächte), Die Seele von Fès (drei Nächte) und Fès mit der Familie (vier Nächte). Sie sind ausschließlich über Direktbuchung und ein individuelles Angebot zugänglich; für diese Angebote wird kein fester Preis oder Kindertarif veröffentlicht.",
        "تُقترح أربعة عروض: إقامة لشخصين (ليلتان)، إقامة عائلية (ليلتان)، روح فاس (ثلاث ليالٍ)، وفاس بصحبة العائلة (أربع ليالٍ). ولا يمكن الوصول إليها إلا عبر الحجز المباشر وعرض سعر مخصص؛ ولا يُنشر أي سعر ثابت أو تعريفة للأطفال بخصوص هذه العروض.",
        "本店提供四种住宿套餐：双人小憩之旅（两晚）、家庭小憩之旅（两晚）、非斯之魂（三晚）及家庭版非斯之旅（四晚）。上述套餐仅限直接预订并通过个性化报价获取；不对外公布固定价格或儿童价格。",
        "총 4가지 패키지가 제공됩니다: 둘만의 여행(2박), 가족 여행(2박), 페스의 영혼(3박), 가족과 함께하는 페스(4박). 이들 패키지는 직접 예약 및 맞춤 견적을 통해서만 이용 가능하며, 고정 가격이나 아동 요금은 공개되지 않습니다.",
        "Предлагаются четыре пакета: Отдых вдвоём (две ночи), Семейный отдых (две ночи), Душа Феса (три ночи) и Фес всей семьёй (четыре ночи). Они доступны исключительно по прямому бронированию и индивидуальному расчёту; фиксированная цена или детский тариф для этих пакетов не публикуются.")),
    ('p', _t(
        "Les conditions de paiement, de modification et d'annulation sont précisées dans chaque "
        "devis ; les conditions du tarif flexible ne s'appliquent pas automatiquement à l'ensemble "
        "d'une offre. Les Privilèges Alcazar s'appliquent selon les conditions propres à chaque "
        "avantage.",
        "Payment, modification and cancellation terms are specified in each quote; the flexible "
        "rate terms do not automatically apply to an entire package. The Alcazar Privileges apply "
        "according to each benefit's own terms.",
        "Las condiciones de pago, modificación y cancelación se precisan en cada presupuesto; las "
        "condiciones de la tarifa flexible no se aplican automáticamente al conjunto de una oferta. "
        "Los Privilegios Alcazar se aplican según las condiciones propias de cada ventaja.",
        "Le condizioni di pagamento, modifica e cancellazione sono precisate in ciascun preventivo; "
        "le condizioni della tariffa flessibile non si applicano automaticamente all'insieme di "
        "un'offerta. I Privilegi Alcazar si applicano secondo le condizioni proprie di ciascun "
        "vantaggio.",
        "Die Zahlungs-, Änderungs- und Stornobedingungen werden in jedem individuellen Angebot "
        "festgelegt; die Bedingungen des flexiblen Tarifs gelten nicht automatisch für das gesamte "
        "Paket. Die Alcazar-Privilegien gelten gemäß den jeweiligen Bedingungen jedes Vorteils.",
        "تُحدَّد شروط الأداء والتعديل والإلغاء في كل عرض سعر على حدة؛ ولا تُطبَّق شروط التعريفة "
        "المرنة تلقائيًا على مجمل العرض. وتُطبَّق امتيازات Alcazar وفق الشروط الخاصة بكل ميزة.",
        "付款、变更及取消条款将在每份报价单中具体说明；灵活价格的相关条款并不自动适用于整个套餐。Alcazar"
        "尊享礼遇按各项优惠自身的适用条件执行。",
        "결제, 변경 및 취소 조건은 각 견적서에 명시됩니다. 유연 요금제 조건이 패키지 전체에 자동으로 "
        "적용되는 것은 아닙니다. Alcazar 프리빌리지는 각 혜택별 고유 조건에 따라 적용됩니다.",
        "Условия оплаты, изменения и отмены указываются в каждом индивидуальном расчёте; условия "
        "гибкого тарифа не распространяются автоматически на весь пакет целиком. Привилегии "
        "Alcazar применяются согласно условиям, присущим каждому преимуществу.")),
    ('p', _t(
        "Les offres de deux nuits peuvent bénéficier du transfert offert si le séjour est prolongé "
        "à trois nuits ou plus et que la date d'arrivée est éligible.",
        "Two-night packages may benefit from the complimentary transfer if the stay is extended to "
        "three nights or more and the arrival date is eligible.",
        "Las ofertas de dos noches pueden beneficiarse del traslado ofrecido si la estancia se "
        "prolonga a tres noches o más y la fecha de llegada es elegible.",
        "Le offerte di due notti possono beneficiare del transfer offerto se il soggiorno viene "
        "prolungato a tre notti o più e la data di arrivo è idonea.",
        "Zwei-Nächte-Pakete können vom kostenlosen Transfer profitieren, wenn der Aufenthalt auf "
        "drei Nächte oder mehr verlängert wird und das Anreisedatum anspruchsberechtigt ist.",
        "يمكن أن تستفيد عروض الليلتين من النقل المجاني إذا تم تمديد الإقامة إلى ثلاث ليالٍ أو أكثر "
        "وكان تاريخ الوصول مؤهَّلًا لذلك.",
        "若将两晚套餐延长至三晚及以上，且抵达日期符合条件，则可享受赠送的接送服务。",
        "2박 패키지라도 숙박을 3박 이상으로 연장하고 도착일이 해당 조건을 충족하는 경우 무료 픽업 "
        "서비스를 받을 수 있습니다.",
        "Двухночные пакеты могут получить право на бесплатный трансфер, если проживание "
        "продлевается до трёх ночей и более и дата заезда соответствует условиям.")),
])

_b(39, _t('Retards', 'Delays', 'Retrasos', 'Ritardi', 'Verspätungen', 'التأخيرات', '延误',
          '지연', 'Задержки'), [
    ('p', _t(
        "Le client signale les retards prévisibles ; la prestation est adaptée lorsque cela est "
        "possible. Les conséquences d'un retard sont appréciées selon les circonstances et "
        "contraintes réelles.",
        "The guest reports any foreseeable delay; the service is adjusted whenever possible. The "
        "consequences of a delay are assessed according to the actual circumstances and "
        "constraints.",
        "El cliente comunica los retrasos previsibles; la prestación se adapta cuando sea posible. "
        "Las consecuencias de un retraso se evalúan según las circunstancias y las limitaciones "
        "reales.",
        "Il cliente segnala i ritardi prevedibili; la prestazione viene adattata quando possibile. "
        "Le conseguenze di un ritardo sono valutate in base alle circostanze e ai vincoli reali.",
        "Der Gast meldet absehbare Verspätungen; die Leistung wird nach Möglichkeit angepasst. Die "
        "Folgen einer Verspätung werden anhand der tatsächlichen Umstände und Zwänge beurteilt.",
        "يُبلّغ العميل عن أي تأخير متوقَّع؛ وتُكيَّف الخدمة متى أمكن ذلك. وتُقيَّم عواقب التأخير حسب "
        "الظروف والقيود الفعلية.",
        "客人应提前告知可预见的延误情况；服务将在可行范围内相应调整。延误造成的后果将根据实际情况及限制"
        "条件予以评估。",
        "예상되는 지연 사항은 고객이 미리 알려야 하며, 가능한 범위 내에서 서비스가 조정됩니다. 지연으로 "
        "인한 결과는 실제 상황 및 제약 조건에 따라 판단됩니다.",
        "Клиент сообщает о предвидимых задержках; услуга корректируется по мере возможности. "
        "Последствия задержки оцениваются исходя из реальных обстоятельств и ограничений.")),
])

_b(40, _t("Modification ou annulation d'une prestation", 'Modification or cancellation of a service',
          'Modificación o cancelación de una prestación', 'Modifica o cancellazione di una prestazione',
          'Änderung oder Stornierung einer Leistung', 'تعديل أو إلغاء خدمة', '服务变更或取消',
          '서비스 변경 또는 취소', 'Изменение или отмена услуги'), [
    ('p', _t(
        "En cas de météo défavorable, de difficulté d'accès ou de circonstances indépendantes de la "
        "volonté des parties, la solution retenue est, selon le cas : un report, une modification "
        "acceptée, une prestation équivalente, ou le remboursement des services non fournis "
        "lorsque cela est applicable.",
        "In the event of unfavourable weather, access difficulties or circumstances beyond either "
        "party's control, the solution adopted is, as appropriate: postponement, an accepted "
        "change, an equivalent service, or a refund of services not provided where applicable.",
        "En caso de condiciones meteorológicas desfavorables, dificultad de acceso o circunstancias "
        "ajenas a la voluntad de las partes, la solución adoptada es, según el caso: un "
        "aplazamiento, una modificación aceptada, una prestación equivalente, o el reembolso de "
        "los servicios no prestados cuando sea aplicable.",
        "In caso di condizioni meteorologiche sfavorevoli, difficoltà di accesso o circostanze "
        "indipendenti dalla volontà delle parti, la soluzione adottata è, a seconda dei casi: un "
        "rinvio, una modifica accettata, una prestazione equivalente, oppure il rimborso dei "
        "servizi non forniti quando applicabile.",
        "Bei ungünstigem Wetter, Zugangsschwierigkeiten oder Umständen außerhalb des Einflusses der "
        "Parteien wird je nach Fall folgende Lösung gewählt: eine Verschiebung, eine akzeptierte "
        "Änderung, eine gleichwertige Leistung oder, sofern anwendbar, die Erstattung nicht "
        "erbrachter Leistungen.",
        "في حال سوء الأحوال الجوية أو صعوبة الولوج أو ظروف خارجة عن إرادة الطرفين، يُعتمد الحل "
        "المناسب حسب الحالة: إما التأجيل، أو تعديل مقبول، أو خدمة مكافئة، أو استرداد الخدمات غير "
        "المقدَّمة عند الاقتضاء.",
        "如遇恶劣天气、通行困难或双方均无法控制的情形，将根据具体情况采取以下方案之一：延期、经双方同意的"
        "变更、提供同等替代服务，或在适用情况下退还未提供服务的相应费用。",
        "악천후, 접근 곤란 또는 양측이 통제할 수 없는 상황이 발생한 경우, 상황에 따라 일정 연기, 합의된 "
        "변경, 동등한 대체 서비스 제공 또는 해당되는 경우 미제공 서비스에 대한 환불 중 적절한 방안이 "
        "적용됩니다.",
        "В случае неблагоприятной погоды, трудностей с доступом или обстоятельств, не зависящих от "
        "сторон, применяется одно из следующих решений: перенос, согласованное изменение, "
        "равноценная услуга или, при необходимости, возврат средств за непредоставленные "
        "услуги.")),
])

_b(41, _t('Droit de rétractation', 'Right of withdrawal', 'Derecho de desistimiento', 'Diritto di recesso',
          'Widerrufsrecht', 'الحق في العدول', '撤回权', '철회권', 'Право на отказ'), [
    ('p', _t(
        "Conformément aux dispositions applicables aux prestations de transport, de restauration et "
        "de loisirs fournies à une date déterminée, le droit de rétractation ne s'applique pas à "
        "ces prestations.",
        "In accordance with the provisions applicable to transport, dining and leisure services "
        "provided on a set date, the right of withdrawal does not apply to these services.",
        "De conformidad con las disposiciones aplicables a las prestaciones de transporte, "
        "restauración y ocio prestadas en una fecha determinada, el derecho de desistimiento no se "
        "aplica a estas prestaciones.",
        "Conformemente alle disposizioni applicabili alle prestazioni di trasporto, ristorazione e "
        "tempo libero fornite in una data determinata, il diritto di recesso non si applica a tali "
        "prestazioni.",
        "Gemäß den für Transport-, Gastronomie- und Freizeitleistungen zu einem bestimmten Termin "
        "geltenden Bestimmungen findet das Widerrufsrecht auf diese Leistungen keine Anwendung.",
        "طبقًا للأحكام المعمول بها بخصوص خدمات النقل والمطاعم والترفيه المقدَّمة في تاريخ محدد، لا "
        "ينطبق الحق في العدول على هذه الخدمات.",
        "根据适用于特定日期提供的交通、餐饮及休闲服务的相关规定，撤回权不适用于上述服务。",
        "특정 일자에 제공되는 교통, 다이닝 및 레저 서비스에 적용되는 규정에 따라, 철회권은 이러한 "
        "서비스에 적용되지 않습니다.",
        "В соответствии с положениями, применимыми к услугам транспорта, питания и досуга, "
        "предоставляемым в определённую дату, право на отказ к этим услугам не применяется.")),
])

_b(42, _t('Responsabilité et sécurité', 'Liability and safety', 'Responsabilidad y seguridad',
          'Responsabilità e sicurezza', 'Haftung und Sicherheit', 'المسؤولية والسلامة',
          '责任与安全', '책임 및 안전', 'Ответственность и безопасность'), [
    ('p', _t(
        "Les consignes de sécurité doivent être respectées ; les enfants sont surveillés par un "
        "adulte lorsque nécessaire. Les obligations des professionnels et les droits impératifs des "
        "voyageurs restent préservés.",
        "Safety instructions must be followed; children are supervised by an adult when necessary. "
        "The obligations of service providers and travellers' mandatory rights remain unaffected.",
        "Deben respetarse las normas de seguridad; los niños son vigilados por un adulto cuando sea "
        "necesario. Las obligaciones de los profesionales y los derechos imperativos de los "
        "viajeros se mantienen preservados.",
        "Le norme di sicurezza devono essere rispettate; i bambini sono sorvegliati da un adulto "
        "quando necessario. Gli obblighi dei professionisti e i diritti imperativi degli ospiti "
        "restano preservati.",
        "Die Sicherheitsvorschriften sind einzuhalten; Kinder werden bei Bedarf von einem "
        "Erwachsenen beaufsichtigt. Die Pflichten der Leistungserbringer und die zwingenden Rechte "
        "der Reisenden bleiben unberührt.",
        "يجب احترام تعليمات السلامة؛ ويُراقَب الأطفال من قبل شخص بالغ عند الاقتضاء. وتبقى التزامات "
        "المهنيين والحقوق الآمرة للمسافرين محفوظة.",
        "须遵守安全须知；必要时儿童须由成年人看护。服务提供方的义务及旅客的强制性权利均不受影响。",
        "안전 수칙을 준수해야 하며, 필요시 어린이는 성인의 보호를 받아야 합니다. 서비스 제공자의 의무 "
        "및 여행자의 강행 권리는 계속 보장됩니다.",
        "Необходимо соблюдать правила безопасности; дети при необходимости находятся под "
        "присмотром взрослого. Обязательства исполнителей услуг и императивные права "
        "путешественников сохраняются в полном объёме.")),
])

_b(43, _t('Réclamations', 'Complaints', 'Reclamaciones', 'Reclami', 'Beschwerden', 'الشكاوى',
          '投诉', '불만 접수', 'Претензии'), [
    ('p', _t(
        "Les voyageurs sont invités à signaler toute difficulté afin qu'une solution puisse être "
        "recherchée, auprès de la direction dont les coordonnées figurent dans les mentions "
        "légales.",
        "Travellers are invited to report any difficulty so that a solution can be sought, by "
        "contacting management, whose contact details appear in the legal notice.",
        "Se invita a los viajeros a comunicar cualquier dificultad para que pueda buscarse una "
        "solución, ante la dirección cuyos datos de contacto figuran en el aviso legal.",
        "Gli ospiti sono invitati a segnalare qualsiasi difficoltà affinché possa essere ricercata "
        "una soluzione, rivolgendosi alla direzione i cui recapiti figurano nelle note legali.",
        "Die Reisenden werden gebeten, Schwierigkeiten mitzuteilen, damit nach einer Lösung gesucht "
        "werden kann, bei der Geschäftsleitung, deren Kontaktdaten im Impressum zu finden sind.",
        "يُدعى المسافرون إلى الإبلاغ عن أي صعوبة حتى يتسنى البحث عن حل، لدى الإدارة التي ترد بيانات "
        "التواصل معها في الإشعار القانوني.",
        "欢迎旅客及时反映遇到的任何问题，以便寻求解决方案；可联系管理方，相关联系方式载于法律声明页。",
        "문제가 발생한 경우 해결 방안을 모색할 수 있도록 경영진에게 알려 주시기 바라며, 연락처는 법적 "
        "고지에 명시되어 있습니다.",
        "Путешественникам предлагается сообщать о любых трудностях, чтобы можно было найти "
        "решение, обращаясь к руководству, контактные данные которого указаны в юридической "
        "информации.")),
])

_b(44, _t("Droit applicable et acceptation", 'Governing law and acceptance',
          'Derecho aplicable y aceptación', 'Legge applicabile e accettazione',
          'Anwendbares Recht und Annahme', 'القانون المعمول به والقبول',
          '适用法律与条款接受', '준거법 및 약관 동의', 'Применимое право и принятие условий'), [
    ('p', _t(
        "Les présentes conditions sont soumises au droit marocain, sous réserve des dispositions "
        "impératives applicables, et sont communiquées avant tout engagement. La version "
        "applicable est celle acceptée lors de la confirmation. Une résolution amiable est "
        "recherchée avant tout recours aux juridictions compétentes.",
        "These terms are governed by Moroccan law, subject to applicable mandatory provisions, and "
        "are made available before any commitment is made. The applicable version is the one "
        "accepted at the time of confirmation. An amicable resolution is sought before resorting to "
        "the competent courts.",
        "Las presentes condiciones están sujetas al derecho marroquí, sin perjuicio de las "
        "disposiciones imperativas aplicables, y se comunican antes de cualquier compromiso. La "
        "versión aplicable es la aceptada en el momento de la confirmación. Se busca una resolución "
        "amistosa antes de recurrir a las jurisdicciones competentes.",
        "Le presenti condizioni sono soggette alla legge marocchina, fatte salve le disposizioni "
        "imperative applicabili, e sono comunicate prima di qualsiasi impegno. La versione "
        "applicabile è quella accettata al momento della conferma. Si ricerca una risoluzione "
        "amichevole prima di qualsiasi ricorso alle giurisdizioni competenti.",
        "Diese Bedingungen unterliegen marokkanischem Recht, vorbehaltlich geltender zwingender "
        "Bestimmungen, und werden vor jeder Verbindlichkeit mitgeteilt. Maßgeblich ist die bei der "
        "Bestätigung akzeptierte Fassung. Vor jeder Anrufung der zuständigen Gerichte wird eine "
        "gütliche Einigung angestrebt.",
        "تخضع هذه الشروط للقانون المغربي، مع مراعاة الأحكام الآمرة المعمول بها، وتُبلَّغ قبل أي "
        "التزام. والنسخة المعمول بها هي تلك المقبولة عند التأكيد. ويُبحث عن تسوية ودية قبل اللجوء "
        "إلى الجهات القضائية المختصة.",
        "本条款适用摩洛哥法律，但不影响适用强制性规定的效力，并将在任何预订确认之前予以告知。适用版本为"
        "确认预订时所接受的版本。在诉诸有管辖权的司法机关之前，双方应优先寻求友好协商解决。",
        "본 약관은 모로코 법률의 적용을 받으며, 적용 가능한 강행 규정의 효력에는 영향을 미치지 않고, "
        "확정 이전에 안내됩니다. 적용되는 버전은 확정 시 동의한 버전입니다. 관할 법원에 제소하기 전에 "
        "우호적인 해결을 우선적으로 모색합니다.",
        "Настоящие условия регулируются марокканским правом, без ущерба для применимых "
        "императивных норм, и доводятся до сведения до принятия обязательств. Применяется версия, "
        "принятая на момент подтверждения. До обращения в компетентные судебные органы стороны "
        "стремятся к мирному урегулированию.")),
])

ARTICLES_PRESTATIONS_END = True  # sentinel

# ================================================================== §5.3 SYNTHÈSE TARIFAIRE
SYNTH_H = _t('Présentation synthétique des conditions tarifaires',
             'Summary of pricing conditions', 'Presentación sintética de las condiciones tarifarias',
             'Presentazione sintetica delle condizioni tariffarie', 'Zusammenfassung der Tarifbedingungen',
             'عرض مختصر للشروط التسعيرية', '价格条款简要说明', '요금 조건 요약',
             'Краткое изложение тарифных условий')
SYNTH_FLEX_H = _t('Tarif flexible', 'Flexible rate', 'Tarifa flexible', 'Tariffa flessibile',
                   'Flexibler Tarif', 'التعريفة المرنة', '灵活价格', '유연 요금제', 'Гибкий тариф')
SYNTH_FLEX_P = _t(
    "Petit-déjeuner inclus. Annulation gratuite jusqu'à J-7 à 00h00. Aucun acompte ; carte bancaire demandée uniquement en garantie ; règlement du séjour à l'arrivée.",
        "Breakfast included. Free cancellation up to midnight 7 days before arrival. No deposit; a bank card is required only as a guarantee; the stay is paid on arrival.",
        "Desayuno incluido. Cancelación gratuita hasta las 00h00 del día J-7. Sin anticipo; tarjeta bancaria solo como garantía; la estancia se abona a la llegada.",
        "Colazione inclusa. Cancellazione gratuita fino alle ore 00:00 di J-7. Nessun anticipo; carta bancaria solo a titolo di garanzia; soggiorno saldato all'arrivo.",
        "Frühstück inbegriffen. Kostenlose Stornierung bis 00:00 Uhr am Tag J-7. Keine Anzahlung; Bankkarte nur als Garantie; Bezahlung des Aufenthalts bei Anreise.",
        "يشمل الإفطار. الإلغاء مجاني إلى غاية الساعة 00:00 من اليوم السابق بسبعة أيام (J-7). لا دفعة مسبقة؛ بطاقة بنكية كضمان فقط؛ ويُؤدَّى ثمن الإقامة عند الوصول.",
        "含早餐。可在抵达前第7日（J-7）0点前免费取消。无需预付定金；仅需银行卡作担保；住宿费用于抵达时支付。",
        "조식 포함. 도착 7일 전(J-7) 자정까지 무료 취소 가능. 선입금 없음; 카드는 보증 용도로만 요구; 숙박 요금은 도착 시 결제.",
        "Завтрак включён. Бесплатная отмена до 00:00 за 7 дней (J-7) до заезда. Без предоплаты; банковская карта только как гарантия; оплата проживания по прибытии.")
SYNTH_NONREF_H = _t('Tarif non remboursable', 'Non-refundable rate', 'Tarifa no reembolsable',
                     'Tariffa non rimborsabile', 'Nicht erstattungsfähiger Tarif',
                     'التعريفة غير القابلة للاسترداد', '不可退款价格', '환불 불가 요금제',
                     'Невозвратный тариф')
SYNTH_NONREF_P = _t(
    "Petit-déjeuner inclus. Paiement intégral immédiat. Non modifiable et non remboursable.",
    "Breakfast included. Full payment immediately. Non-changeable and non-refundable.",
    "Desayuno incluido. Pago íntegro inmediato. No modificable y no reembolsable.",
    "Colazione inclusa. Pagamento integrale immediato. Non modificabile e non rimborsabile.",
    "Frühstück inbegriffen. Sofortige vollständige Zahlung. Nicht änderbar und nicht "
    "erstattungsfähig.",
    "يشمل الإفطار. أداء فوري وكامل. غير قابل للتعديل أو الاسترداد.",
    "含早餐。需立即全额付款。不可变更、不可退款。",
    "조식 포함. 즉시 전액 결제. 변경 및 환불 불가.",
    "Завтрак включён. Немедленная полная оплата. Не подлежит изменению или возврату.")


# ================================================ Édition de production (circuit désert non publié)
# La version complète (avec l'article du circuit) reste dans ce fichier et dans la prévisualisation. En production,
# aucune clause ne mentionne le circuit, aucun renvoi ne vise un article absent et la numérotation reste continue.
ART26_P1_PROD = _t(
    "La présente partie concerne la restauration, le bien-être, la coiffure, les visites, les ateliers, les "
    "excursions, les transferts et les offres personnalisées.",
    "This part concerns dining, wellness, hairstyling, guided tours, workshops, excursions, transfers and "
    "tailor-made packages.",
    "La presente parte concierne a la restauración, el bienestar, la peluquería, las visitas, los talleres, las "
    "excursiones, los traslados y las ofertas personalizadas.",
    "La presente parte riguarda la ristorazione, il benessere, il parrucchiere, le visite, i laboratori, le "
    "escursioni, i transfer e le offerte personalizzate.",
    "Dieser Teil betrifft Gastronomie, Wellness, Haarstyling, Führungen, Workshops, Ausflüge, Transfers und "
    "maßgeschneiderte Angebote.",
    "يخص هذا الجزء المطعم والعناية والاسترخاء وتصفيف الشعر والجولات والورشات والرحلات وخدمات النقل والعروض المخصصة.",
    "本部分涉及餐饮、康养、美发、游览、工作坊、短途游、接送服务及定制套餐。",
    "본 부문은 다이닝, 웰니스, 헤어 스타일링, 가이드 투어, 워크숍, 당일 투어, 픽업 서비스 및 맞춤형 패키지에 적용됩니다.",
    "Данная часть касается ресторана, велнес-услуг, парикмахерских услуг, экскурсий, мастер-классов, поездок, "
    "трансферов и индивидуальных предложений.")
ART30_PACKAGES_PROD = _t(
    "Les offres de séjour ont leurs propres conditions, précisées à l'article 37.",
    "Stay packages have their own terms, set out in article 37.",
    "Las ofertas de estancia tienen sus propias condiciones, precisadas en el artículo 37.",
    "Le offerte di soggiorno hanno condizioni proprie, precisate all'articolo 37.",
    "Aufenthaltsangebote haben eigene Bedingungen, die in Artikel 37 festgelegt sind.",
    "تخضع عروض الإقامة لشروط خاصة بها، مفصَّلة في المادة 37.",
    "住宿套餐另有专门条款，详见第37条。",
    "스테이 패키지는 제37조에 명시된 별도의 조건이 적용됩니다.",
    "Пакетные предложения имеют собственные условия, указанные в статье 37.")
PART2_H_PROD = _t(
    'Partie 2 — Prestations complémentaires (articles 26 à 43)', 'Part 2 — Complementary services (articles 26 to 43)',
    'Parte 2 — Prestaciones complementarias (artículos 26 a 43)', 'Parte 2 — Prestazioni complementari (articoli 26-43)',
    'Teil 2 — Ergänzende Leistungen (Artikel 26 bis 43)', 'الجزء 2 — الخدمات التكميلية (المواد 26 إلى 43)',
    '第二部分——附加服务（第26至43条）', '제2부 — 부대 서비스(제26조~제43조)', 'Часть 2 — Дополнительные услуги (статьи 26–43)')


def production_edition():
    """Articles de la partie 2 pour la production : (numéro affiché, titre, blocs)."""
    out = []
    for num, title, blocks in ARTICLES_PRESTATIONS:
        new = []
        for i, (kind, payload) in enumerate(blocks):
            if num == 26 and kind == 'p' and 'circuits' in payload['fr']:
                payload = ART26_P1_PROD
            elif num == 30 and kind == 'p' and 'circuit désert' in payload['fr']:
                payload = ART30_PACKAGES_PROD
            new.append((kind, payload))
        out.append((num - 1 if num > ARTICLE_37[0] else num, title, new))
    return out
