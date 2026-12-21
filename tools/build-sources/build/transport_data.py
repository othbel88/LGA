"""Transferts et partenaires, dans l’ordre des langues du site."""
from html import escape
from urllib.parse import quote
from commercial import t

TITLE = t("Votre arrivée, offerte", "Your arrival, on us", "Su llegada, de cortesía",
    "Arrivo in omaggio", "Kostenloser Anreiseservice", "استقبال مجاني عند الوصول",
    "免费接机", "무료 공항 픽업", "Бесплатная встреча")

SHORT = t(
    "Transfert offert depuis l’aéroport de Fès-Saïss uniquement, pour toute réservation directe d’au moins 3 nuits avec arrivée en basse ou moyenne saison.",
    "Free pick-up from Fès–Saïss Airport only for direct bookings of 3 or more nights with arrival in low or mid season.",
    "Recogida gratuita solo en el aeropuerto de Fez-Saïss para reservas directas de 3 noches o más con llegada en temporada baja o media.",
    "Trasferimento gratuito solo dall’aeroporto di Fès-Saïss per prenotazioni dirette di almeno 3 notti con arrivo in bassa o media stagione.",
    "Kostenlose Abholung nur am Flughafen Fès-Saïss bei Direktbuchung ab 3 Nächten und Anreise in der Neben- oder Zwischensaison.",
    "استقبال مجاني من مطار فاس سايس فقط عند الحجز المباشر لمدة 3 ليالٍ على الأقل والوصول في الموسم المنخفض أو المتوسط.",
    "直接预订至少3晚且于淡季或平季抵达，可享免费接机，仅限菲斯–赛斯机场。",
    "3박 이상 직접 예약하고 비수기 또는 준성수기에 도착하시면 페스 사이스 공항에서만 무료 픽업을 제공합니다.",
    "Бесплатная встреча только в аэропорту Фес-Саис при прямом бронировании от 3 ночей с заездом в низкий или средний сезон.")

LIMIT = t(
    "Un seul trajet vers le riad par réservation. Le retour n’est pas inclus.",
    "One transfer to the riad per booking. Return transfer not included.",
    "Un solo trayecto al riad por reserva. No incluye el regreso.",
    "Un solo viaggio verso il riad per prenotazione. Ritorno escluso.",
    "Eine Fahrt zum Riad pro Buchung. Die Rückfahrt ist nicht inbegriffen.",
    "رحلة واحدة إلى الرياض لكل حجز، ولا تشمل رحلة العودة.",
    "每笔订单仅含一次前往庭院旅馆的单程接机，不含送机。",
    "예약당 리아드까지 편도 1회만 제공되며 공항으로 돌아가는 차량은 제외됩니다.",
    "Одна поездка до риада на бронирование. Обратный трансфер не включён.")
DETAIL = {l: SHORT[l] + ' ' + LIMIT[l] for l in SHORT}
COMBINE = t("Cumulable avec les autres Privilèges Alcazar.", "Can be combined with other Alcazar Privileges.",
    "Compatible con los demás Privilegios Alcazar.", "Cumulabile con gli altri Privilegi Alcazar.",
    "Mit den anderen Alcazar-Privilegien kombinierbar.", "يمكن الجمع بينه وبين امتيازات ألكازار الأخرى.",
    "可与其他 Alcazar 礼遇同时享用。", "다른 알카사르 특전과 중복 적용됩니다.", "Сочетается с другими привилегиями Alcazar.")
FULL = {l: DETAIL[l] + ' ' + COMBINE[l] for l in SHORT}
EXTEND = t("Les offres de 2 nuits sont éligibles si le séjour est prolongé à 3 nuits ou plus dans ces conditions.",
    "Two-night packages qualify if extended to at least 3 nights under these conditions.",
    "Las ofertas de 2 noches cumplen estos requisitos si se amplían a 3 noches o más en estas condiciones.",
    "Le offerte di 2 notti sono ammesse se prolungate ad almeno 3 notti alle stesse condizioni.",
    "Angebote mit 2 Nächten gelten unter diesen Bedingungen bei Verlängerung auf mindestens 3 Nächte.",
    "تشمل الميزة عروض الليلتين عند تمديد الإقامة إلى 3 ليالٍ على الأقل وفق هذه الشروط.",
    "两晚套餐须按上述条件延长至至少3晚方可享受。", "2박 상품도 위 조건에 따라 3박 이상으로 연장하면 혜택이 적용됩니다.",
    "Предложения на 2 ночи дают право на трансфер при продлении до 3 ночей и более на этих условиях.")
OFFERS = {l: DETAIL[l] + ' ' + EXTEND[l] for l in SHORT}

CUSTOM = t("Un transfert sur mesure", "Tailor-made transfers", "Un traslado a medida", "Un trasferimento su misura",
    "Individueller Transfer", "خدمة نقل حسب الطلب", "定制接送", "맞춤형 이동 서비스", "Трансфер по вашему маршруту")
INTRO = t(
    "Vous arrivez depuis un autre aéroport ou une autre ville du Maroc ?",
    "Arriving from another airport or city in Morocco?",
    "¿Llega desde otro aeropuerto u otra ciudad de Marruecos?",
    "Arrivate da un altro aeroporto o da un’altra città del Marocco?",
    "Reisen Sie von einem anderen Flughafen oder einer anderen Stadt in Marokko an?",
    "هل تصلون من مطار آخر أو مدينة أخرى في المغرب؟", "您从摩洛哥其他机场或城市出发吗？",
    "모로코의 다른 공항이나 도시에서 오시나요?", "Приезжаете из другого города или аэропорта Марокко?")
CUSTOM_TEXT = t(
    "Notre équipe organise également vos transferts privés au départ ou à destination d’autres villes et aéroports du Royaume. Communiquez-nous votre itinéraire afin de recevoir un devis personnalisé.",
    "We also arrange private transfers to and from other cities and airports in Morocco. Send us your itinerary for a personalised quote.",
    "También organizamos traslados privados desde y hacia otras ciudades y aeropuertos de Marruecos. Envíenos su itinerario para recibir un presupuesto personalizado.",
    "Organizziamo anche trasferimenti privati da e verso altre città e aeroporti del Marocco. Inviateci il vostro itinerario per un preventivo personalizzato.",
    "Wir organisieren auch private Transfers von und zu anderen Städten und Flughäfen in Marokko. Teilen Sie uns Ihre Reiseroute für ein individuelles Angebot mit.",
    "ننسّق أيضاً رحلات نقل خاصة من وإلى مدن ومطارات أخرى بالمملكة. أرسلوا لنا مسار رحلتكم للحصول على عرض سعر خاص بكم.",
    "我们也可安排往返摩洛哥其他城市及机场的私人接送。请告知行程，以便我们为您报价。",
    "모로코의 다른 도시와 공항을 오가는 전용 차량도 예약해 드립니다. 여정을 알려 주시면 맞춤 견적을 보내 드립니다.",
    "Мы также организуем частные трансферы в другие города и аэропорты Марокко и обратно. Сообщите нам маршрут, и мы подготовим индивидуальное предложение.")
CTA = t("Demander un devis", "Request a quote", "Solicitar presupuesto", "Richiedi un preventivo",
    "Angebot anfragen", "طلب عرض سعر", "获取报价", "견적 요청", "Запросить стоимость")
MSG = t("Devis pour un transfert privé\nDépart : \nDestination : \nDate et heure : \nNombre de passagers : ",
    "Private transfer quote\nFrom: \nTo: \nDate and time: \nPassengers: ",
    "Presupuesto de traslado privado\nOrigen: \nDestino: \nFecha y hora: \nPasajeros: ",
    "Preventivo per trasferimento privato\nPartenza: \nDestinazione: \nData e ora: \nPasseggeri: ",
    "Angebot für einen privaten Transfer\nVon: \nNach: \nDatum und Uhrzeit: \nFahrgäste: ",
    "عرض سعر لنقل خاص\nالمغادرة: \nالوجهة: \nالتاريخ والوقت: \nعدد الركاب: ",
    "私人接送报价\n出发地：\n目的地：\n日期和时间：\n乘客人数：",
    "전용 차량 견적\n출발지: \n목적지: \n날짜 및 시간: \n인원: ",
    "Расчёт стоимости трансфера\nОткуда: \nКуда: \nДата и время: \nЧисло пассажиров: ")

PARTNER = t(
    "Le transport est assuré par un prestataire partenaire du Grand Alcazar.",
    "Transport is provided by a partner of Le Grand Alcazar.",
    "El transporte corre a cargo de una empresa colaboradora de Le Grand Alcazar.",
    "Il trasporto è effettuato da un partner del Grand Alcazar.",
    "Die Beförderung übernimmt ein Partnerunternehmen des Grand Alcazar.",
    "يتولى النقل أحد شركاء لو غراند ألكازار المتخصصين في النقل.",
    "交通服务由 Le Grand Alcazar 的合作伙伴提供。", "차량 운행은 르 그랑 알카자르의 제휴 운송업체가 담당합니다.",
    "Перевозку осуществляет партнёр Le Grand Alcazar.")
PRO = t(
    "Nos transferts et excursions sont assurés par des professionnels du transport touristique partenaires du Grand Alcazar.",
    "Our transfers and excursions are provided by Le Grand Alcazar’s professional tourist transport partners.",
    "Nuestros traslados y excursiones están a cargo de profesionales del transporte turístico que colaboran con Le Grand Alcazar.",
    "I trasferimenti e le escursioni sono effettuati da professionisti del trasporto turistico partner del Grand Alcazar.",
    "Unsere Transfers und Ausflüge werden von professionellen Partnern des Grand Alcazar im Bereich der touristischen Personenbeförderung durchgeführt.",
    "يتولى خدمات النقل والرحلات شركاء لو غراند ألكازار من المهنيين المتخصصين في النقل السياحي.",
    "接送和游览由 Le Grand Alcazar 的专业旅游客运合作伙伴提供。",
    "픽업 및 투어는 르 그랑 알카자르와 제휴한 전문 관광 운송업체가 담당합니다.",
    "Трансферы и экскурсии проводят партнёры Le Grand Alcazar, специализирующиеся на туристических перевозках.")
LEGAL = t(
    "Le Grand Alcazar ne possède aucun véhicule de transport touristique. Les prestations de transport proposées dans le cadre des transferts, excursions, circuits et offres de séjour sont assurées par des prestataires partenaires indépendants. Le Grand Alcazar intervient dans la coordination et l’organisation de ces prestations auprès de ses partenaires.",
    "Le Grand Alcazar owns no tourist transport vehicles. Independent partners provide transport for transfers, excursions, tours and stay packages. Le Grand Alcazar coordinates and arranges these services with its partners.",
    "Le Grand Alcazar no posee vehículos de transporte turístico. El transporte incluido en traslados, excursiones, circuitos y ofertas de estancia corre a cargo de empresas colaboradoras independientes. Le Grand Alcazar coordina y organiza estos servicios con ellas.",
    "Le Grand Alcazar non possiede veicoli per il trasporto turistico. Il trasporto per trasferimenti, escursioni, tour e offerte di soggiorno è effettuato da operatori partner indipendenti. Le Grand Alcazar coordina e organizza questi servizi con i propri partner.",
    "Le Grand Alcazar besitzt keine Fahrzeuge für touristische Personenbeförderung. Unabhängige Partnerunternehmen übernehmen die Beförderung bei Transfers, Ausflügen, Rundreisen und Aufenthaltsangeboten. Le Grand Alcazar koordiniert und organisiert diese Leistungen mit seinen Partnern.",
    "لا يملك لو غراند ألكازار أي مركبة للنقل السياحي. يتولى شركاء مستقلون تقديم خدمات النقل ضمن التنقلات والرحلات والجولات السياحية وعروض الإقامة. وينسّق لو غراند ألكازار هذه الخدمات وينظّمها مع شركائه.",
    "Le Grand Alcazar 不拥有任何旅游客运车辆。接送、短途游、环线游及住宿套餐中的交通服务均由独立的合作服务商提供。Le Grand Alcazar 与合作伙伴协调并安排这些服务。",
    "르 그랑 알카자르는 관광 운송 차량을 소유하지 않습니다. 픽업, 당일 여행, 순회 여행 및 숙박 패키지의 운송 서비스는 독립 제휴업체가 제공합니다. 르 그랑 알카자르는 제휴업체와 함께 이 서비스를 조율하고 준비합니다.",
    "Le Grand Alcazar не владеет транспортными средствами для туристических перевозок. Перевозки в рамках трансферов, экскурсий, туров и предложений по проживанию выполняют независимые партнёры. Le Grand Alcazar координирует и организует эти услуги совместно с партнёрами.")

def quote_block(l, contact):
    href = contact + '?cat=transfert&amp;msg=' + quote(MSG[l]) + '#contact-form'
    return (f'<div class="transfer-quote" style="max-width:620px;margin:2.5cm auto 32px;text-align:center">'
            f'<h3>{escape(CUSTOM[l])}</h3><p class="exp-desc" style="margin-top:14px">{escape(INTRO[l])}</p>'
            f'<p class="exp-desc">{escape(CUSTOM_TEXT[l])}</p>'
            f'<p class="exp-note" style="margin-bottom:12px">{escape(PRO[l])}</p>'
            f'<a class="link arrow" href="{href}">{escape(CTA[l])}</a></div>')

def note(l, css='exp-note exp-note-center'):
    return f'<p class="{css}">{escape(PARTNER[l])}</p>'

def clause(l):
    return f'<p>{escape(LEGAL[l])}</p>'

CONTACT_STYLE = """<style>
@supports selector(form:has(option:checked)){
.cform:not(:has(:is(option[value="transfert"],option[value="experiences"],option[value="offre"]):checked)) .transport-note{display:none}
}
</style>"""

SUBJECT = t("Transfert privé (aéroport, gare ou autre ville)", "Private transfer (airport, station or another city)",
    "Traslado privado (aeropuerto, estación u otra ciudad)", "Trasferimento privato (aeroporto, stazione o altra città)",
    "Privater Transfer (Flughafen, Bahnhof oder andere Stadt)", "نقل خاص (مطار أو محطة أو مدينة أخرى)",
    "私人接送（机场、车站或其他城市）", "전용 차량 (공항, 기차역 또는 다른 도시)", "Частный трансфер (аэропорт, вокзал или другой город)")

def contact_note(l):
    return f'<p class="cform-priv full transport-note">{escape(PRO[l])}</p>'
