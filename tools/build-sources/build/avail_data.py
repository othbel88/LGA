# -*- coding: utf-8 -*-
"""Recherche de disponibilités : textes en neuf langues et correspondance des codes de langue du moteur HotelRunner BV3.
Le site ne gère ni disponibilités ni tarifs : les critères sont transmis au moteur public (paramètres vérifiés le 16/12/2026,
voir tools/RECHERCHE_DISPONIBILITES.md). Aucune donnée personnelle ni bancaire n'est collectée.
Traductions non relues par des locuteurs natifs."""
from commercial import t as _t

# Codes de langue acceptés par le moteur (paramètre ?locale=) — différents de ceux du site pour ko, ru, ar, zh.
ENGINE_LOCALE = {'fr': 'fr-FR', 'en': 'en-US', 'es': 'es-ES', 'it': 'it-IT', 'de': 'de-DE', 'ar': 'ar-SA', 'zh': 'zh-CN', 'ko': 'ko', 'ru': 'ru'}

S = {
 'label': _t('Rechercher une disponibilité', 'Check availability', 'Consultar disponibilidad', 'Verifica disponibilità', 'Verfügbarkeit prüfen',
             'البحث عن التوفر', '查询空房', '객실 현황 조회', 'Проверить наличие номеров'),
 'in': _t('Arrivée', 'Check-in', 'Llegada', 'Arrivo', 'Anreise', 'الوصول', '入住日期', '체크인', 'Заезд'),
 'out': _t('Départ', 'Check-out', 'Salida', 'Partenza', 'Abreise', 'المغادرة', '退房日期', '체크아웃', 'Выезд'),
 'rooms': _t('Chambres', 'Rooms', 'Habitaciones', 'Camere', 'Zimmer', 'الغرف', '房间数', '객실 수', 'Номера'),
 'room': _t('Chambre', 'Room', 'Habitación', 'Camera', 'Zimmer', 'الغرفة', '房间', '객실', 'Номер'),
 'adults': _t('Adultes', 'Adults', 'Adultos', 'Adulti', 'Erwachsene', 'البالغون', '成人', '성인', 'Взрослые'),
 'children': _t('Enfants', 'Children', 'Niños', 'Bambini', 'Kinder', 'الأطفال', '儿童', '어린이', 'Дети'),
 'age': _t("Âge de l'enfant", 'Age of child', 'Edad del niño', 'Età del bambino', 'Alter des Kindes', 'عمر الطفل', '儿童年龄', '어린이 나이', 'Возраст ребёнка'),
 'ageof': _t("Âge de l'enfant {n}", 'Age of child {n}', 'Edad del niño {n}', 'Età del bambino {n}', 'Alter von Kind {n}', 'عمر الطفل {n}', '儿童{n}年龄', '어린이 {n} 나이', 'Возраст ребёнка {n}'),
 'agepick': _t('Âge', 'Age', 'Edad', 'Età', 'Alter', 'العمر', '年龄', '나이', 'Возраст'),
 'agehint': _t('Enfants de 0 à 11 ans ; à partir de 12 ans, indiquez un adulte.', 'Children aged 0 to 11; from age 12, please count an adult.',
               'Niños de 0 a 11 años; a partir de 12 años, indique un adulto.', 'Bambini da 0 a 11 anni; dai 12 anni, indicare un adulto.',
               'Kinder von 0 bis 11 Jahren; ab 12 Jahren bitte als Erwachsenen angeben.', 'الأطفال من 0 إلى 11 سنة؛ ابتداءً من 12 سنة يُرجى احتسابه بالغًا.',
               '儿童年龄为0至11岁；满12岁请按成人填写。', '어린이는 0~11세이며, 12세부터는 성인으로 입력해 주세요.', 'Дети от 0 до 11 лет; с 12 лет указывайте как взрослого.'),
 'close': _t('Fermer', 'Close', 'Cerrar', 'Chiudi', 'Schließen', 'إغلاق', '关闭', '닫기', 'Закрыть'),
 'cta': _t('Vérifier les disponibilités', 'Check availability', 'Consultar disponibilidad', 'Verifica disponibilità', 'Verfügbarkeit prüfen',
           'تحقق من التوفر', '查询空房', '객실 현황 확인', 'Проверить наличие'),
 'note': _t('Disponibilités et tarifs en temps réel sur notre moteur de réservation sécurisé HotelRunner, qui s\'ouvre dans un nouvel onglet.',
            'Live availability and rates on our secure HotelRunner booking engine, which opens in a new tab.',
            'Disponibilidad y tarifas en tiempo real en nuestro motor de reservas seguro HotelRunner, que se abre en una pestaña nueva.',
            'Disponibilità e tariffe in tempo reale sul nostro motore di prenotazione sicuro HotelRunner, che si apre in una nuova scheda.',
            'Verfügbarkeit und Preise in Echtzeit in unserer sicheren HotelRunner-Buchungsmaschine, die sich in einem neuen Tab öffnet.',
            'التوفر والأسعار الفورية على محرك الحجز الآمن HotelRunner، ويُفتح في علامة تبويب جديدة.',
            '实时空房与价格将在安全的 HotelRunner 预订系统中显示，并在新标签页打开。',
            '실시간 객실 현황과 요금은 보안이 적용된 HotelRunner 예약 시스템에서 새 탭으로 열립니다.',
            'Актуальные наличие и цены — в защищённой системе бронирования HotelRunner, которая откроется в новой вкладке.'),
 'direct': _t('Accéder directement au moteur de réservation', 'Go straight to the booking engine', 'Ir directamente al motor de reservas',
              'Vai direttamente al motore di prenotazione', 'Direkt zur Buchungsmaschine', 'الانتقال مباشرة إلى محرك الحجز', '直接进入预订系统',
              '예약 시스템으로 바로 이동', 'Перейти прямо в систему бронирования'),
 'e_dates': _t("Choisissez vos dates d'arrivée et de départ.", 'Please choose your check-in and check-out dates.', 'Elija las fechas de llegada y salida.',
               'Scegliete le date di arrivo e di partenza.', 'Bitte wählen Sie An- und Abreisedatum.', 'يُرجى اختيار تاريخي الوصول والمغادرة.',
               '请选择入住和退房日期。', '체크인과 체크아웃 날짜를 선택해 주세요.', 'Выберите даты заезда и выезда.'),
 'e_past': _t("La date d'arrivée ne peut pas être passée.", 'The check-in date cannot be in the past.', 'La fecha de llegada no puede ser pasada.',
              "La data di arrivo non può essere passata.", 'Das Anreisedatum darf nicht in der Vergangenheit liegen.', 'لا يمكن أن يكون تاريخ الوصول في الماضي.',
              '入住日期不能早于今天。', '체크인 날짜는 과거일 수 없습니다.', 'Дата заезда не может быть в прошлом.'),
 'e_order': _t("La date de départ doit être postérieure à la date d'arrivée.", 'The check-out date must be after the check-in date.',
               'La fecha de salida debe ser posterior a la de llegada.', 'La data di partenza deve essere successiva a quella di arrivo.',
               'Das Abreisedatum muss nach dem Anreisedatum liegen.', 'يجب أن يكون تاريخ المغادرة بعد تاريخ الوصول.',
               '退房日期必须晚于入住日期。', '체크아웃 날짜는 체크인 날짜 이후여야 합니다.', 'Дата выезда должна быть позже даты заезда.'),
 'e_age': _t("Indiquez l'âge de chaque enfant.", 'Please enter the age of each child.', 'Indique la edad de cada niño.', "Indicate l'età di ogni bambino.",
             'Bitte geben Sie das Alter jedes Kindes an.', 'يُرجى تحديد عمر كل طفل.', '请填写每位儿童的年龄。', '어린이별 나이를 선택해 주세요.', 'Укажите возраст каждого ребёнка.'),
}
# options de nombre de chambres, adultes (par chambre), enfants (par chambre) : limites du moteur (adultes ≤ 10, enfants ≤ 6, âges 0–11)
MAX_ROOMS, MAX_ADULTS, MAX_CHILDREN = 5, 10, 6


def form_html(l, esc, engine, ctx=''):
    """Barre compacte de recherche. Rendue complète côté serveur ; le comportement est dans js/avail.js (liens, pas de soumission de formulaire :
    la politique de sécurité du site n'autorise pas l'envoi vers un autre domaine)."""
    g = lambda k: esc(S[k][l])
    loc = ENGINE_LOCALE[l]
    adults = ''.join(f'<option value="{i}"{" selected" if i == 2 else ""}>{i}</option>' for i in range(1, MAX_ADULTS + 1))
    kids = ''.join(f'<option value="{i}">{i}</option>' for i in range(0, MAX_CHILDREN + 1))
    rooms = ''.join(f'<option value="{i}">{i}</option>' for i in range(1, MAX_ROOMS + 1))
    return (f'<section class="avail" aria-label="{g("label")}" data-avail data-engine="{esc(engine)}" data-locale="{loc}" data-ctx="{esc(ctx)}" '
            f'data-max-rooms="{MAX_ROOMS}" data-max-children="{MAX_CHILDREN}" data-lang="{l}">'
            f'<form class="avail-f" novalidate>'
            f'<div class="avail-row"><div class="af"><label for="av-in-{ctx or "x"}">{g("in")}</label><input type="date" id="av-in-{ctx or "x"}" name="in" lang="{l}" required></div>'
            f'<div class="af"><label for="av-out-{ctx or "x"}">{g("out")}</label><input type="date" id="av-out-{ctx or "x"}" name="out" lang="{l}" required></div>'
            f'<div class="af af-r"><label for="av-rooms-{ctx or "x"}">{g("rooms")}</label><select id="av-rooms-{ctx or "x"}" name="rooms">{rooms}</select></div>'
            f'</div>'
            f'<div class="av-guests" data-tpl-adults="{esc(adults)}" data-tpl-kids="{esc(kids)}"></div>'
            f'<button type="submit" class="btn hot av-go">{g("cta")}</button>'
            f'<p class="av-err" role="alert" hidden></p>'
            f'<p class="av-note">{g("note")} <a class="av-direct" href="{esc(engine)}?locale={loc}" target="_blank" rel="noopener">{g("direct")}</a></p>'
            f'</form><script type="application/json" class="av-i18n">'
            + __import__('json').dumps({k: S[k][l] for k in ('room', 'adults', 'children', 'age', 'ageof', 'agepick', 'agehint', 'e_dates', 'e_past', 'e_order', 'e_age')}, ensure_ascii=False)
            + '</script></section>')


def modal_html(l, esc, engine):
    """Fenêtre de réservation : même formulaire que les formulaires intégrés (un seul système), affichée par main.js.
    En-tête (titre + croix) fixe pendant le défilement."""
    return (f'<div class="av-modal" id="av-modal" role="dialog" aria-modal="true" aria-labelledby="av-mt" hidden>'
            f'<div class="av-mbox"><div class="av-mhead"><h2 id="av-mt" tabindex="-1">{esc(S["label"][l])}</h2>'
            f'<button type="button" class="av-x" aria-label="{esc(S["close"][l])}"><span aria-hidden="true">&times;</span></button></div>'
            f'{form_html(l, esc, engine, "modal")}</div></div>')
