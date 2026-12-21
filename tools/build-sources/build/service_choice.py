"""Shared service enquiry dialog. Ordinary links and booking forms remain usable without it."""
from html import escape
from urllib.parse import quote
from commercial import t, WHATSAPP
import experiences_data as ED
import restaurant_data as RD
import native as N

QUESTION = t("Comment souhaitez-vous nous transmettre votre demande ?", "How would you like to send your request?",
    "¿Cómo desea enviarnos su solicitud?", "Come preferisci inviarci la richiesta?", "Wie möchten Sie uns Ihre Anfrage senden?",
    "كيف تودّون إرسال طلبكم إلينا؟", "您希望如何提交请求？", "어떤 방법으로 문의하시겠어요?", "Как вы хотите отправить запрос?")
CHAT = t("Continuer sur WhatsApp", "Continue on WhatsApp", "Continuar en WhatsApp", "Continua su WhatsApp", "Weiter mit WhatsApp",
    "المتابعة عبر واتساب", "通过 WhatsApp 继续", "WhatsApp으로 계속하기", "Продолжить в WhatsApp")
FORM = t("Remplir le formulaire", "Fill in the form", "Rellenar el formulario", "Compila il modulo", "Formular ausfüllen",
    "تعبئة النموذج", "填写表单", "문의 양식 작성", "Заполнить форму")
CLOSE = t("Fermer", "Close", "Cerrar", "Chiudi", "Schließen", "إغلاق", "关闭", "닫기", "Закрыть")
VISIT = t("Réserver ma visite", "Book my tour", "Reservar mi visita", "Prenota la visita", "Führung buchen", "احجز جولتي", "预约导览", "투어 예약", "Заказать экскурсию")
WORKSHOP = t("Réserver mon atelier", "Book my workshop", "Reservar mi taller", "Prenota il laboratorio", "Workshop buchen", "احجز ورشتي", "预约体验课", "워크숍 예약", "Записаться на мастер-класс")
TRIP = t("Réserver mon excursion", "Book my day trip", "Reservar mi excursión", "Prenota l’escursione", "Ausflug buchen", "احجز رحلتي", "预约一日游", "일일 여행 예약", "Забронировать поездку")
REQUEST = t("Bonjour, je souhaiterais connaître les disponibilités pour la prestation suivante.",
    "Hello, could you confirm availability for the following service?",
    "Hola, ¿podrían confirmarme la disponibilidad del siguiente servicio?",
    "Buongiorno, potete confermare la disponibilità del seguente servizio?",
    "Guten Tag, ist das folgende Angebot verfügbar?", "مرحبًا، هل يمكنكم تأكيد توفر الخدمة التالية؟",
    "您好，请问以下服务是否可以预订？", "안녕하세요. 다음 서비스 예약이 가능할까요?", "Здравствуйте! Подскажите, доступна ли следующая услуга?")
PAGES = ('', 'bien-etre', 'experiences', 'restaurant', 'offres-et-sejours', 'circuit-desert')

def activity(l, title):
    if title in (ED.U2_COOKING_TITLE[l], ED.U2_ZELLIGE_TITLE[l]):
        label = WORKSHOP
    elif title in (ED.U3_VOLUBILIS_TITLE[l], ED.U3_ATLAS_TITLE[l], ED.U3_CHEFCHAOUEN_TITLE[l]):
        label = TRIP
    else:
        label = VISIT
    msg = quote(REQUEST[l] + '\n' + title, safe='')
    href = N.path(l, 'contact') + '?cat=experiences&amp;msg=' + msg + '#contact-form'
    return (f'<div class="activity-action"><a class="btn hot" href="{href}" '
            f'aria-label="{escape(label[l])} — {escape(title)}">{escape(label[l])}</a></div>')

CSS = """<style>
.exp-grid .exp-card{display:flex;flex-direction:column;width:100%;min-width:0}
.exp-card .activity-action{margin-top:auto;text-align:center}
.activity-action .btn,.offer-cta .btn,.resto-cta .btn,.menu-footer .btn,.service-choice .btn{white-space:normal;text-align:center;max-width:100%;overflow-wrap:anywhere}
.activity-action .btn{width:100%;padding-inline:10px;letter-spacing:.055em}
.offer-cta .btn[hidden],.resto-cta .btn[hidden]{display:none}
.service-choice{position:fixed;inset:0;margin:auto;width:min(440px,92vw);max-width:92vw;max-height:90vh;padding:0;border:0;border-radius:var(--rad);background:white;color:var(--ink);box-shadow:0 20px 80px #131b3b33;text-align:center;overscroll-behavior:contain}
.service-choice:not([open]){display:none}
.service-choice::backdrop{background:rgba(19,27,59,.58)}
html:has(.service-choice[open]){overflow:hidden}
.service-choice .choice-inner{padding:46px clamp(20px,4vw,36px) 34px;overflow-wrap:anywhere}
.service-choice .choice-close{position:absolute;top:5px;inset-inline-end:6px;width:40px;height:40px;background:transparent;border:0;color:var(--ink);font:26px/1 sans-serif;cursor:pointer}
.service-choice h2{font:500 clamp(26px,4vw,34px)/1.14 var(--fd);margin:0}
.service-choice .choice-name{color:var(--gold-d);font-style:italic;line-height:1.45;margin:10px 0 0}
.service-choice .choice-question{font-size:15px;line-height:1.55;margin:20px auto 12px;color:var(--muted)}
.service-choice .btn{display:flex;width:100%;padding:14px 10px;margin:12px 0 0}
.service-choice :focus-visible{outline:2px solid var(--cobalt);outline-offset:3px}
</style>"""

def decorate(page, l, slug):
    if slug not in PAGES:
        return page
    dialog = f'''<dialog class="service-choice" aria-labelledby="choice-title" aria-describedby="choice-name choice-question"
 data-contact="{N.path(l, 'contact')}" data-chat="{WHATSAPP}" data-request="{escape(REQUEST[l])}"
 data-visit="{escape(VISIT[l])}" data-workshop="{escape(WORKSHOP[l])}" data-table="{escape(RD.CTA_RESERVE[l])}">
<div class="choice-inner">
<button type="button" class="choice-close" aria-label="{escape(CLOSE[l])}">×</button>
<h2 id="choice-title"></h2><p class="choice-name" id="choice-name"></p>
<p class="choice-question" id="choice-question">{escape(QUESTION[l])}</p>
<a class="btn hot" target="_blank" rel="noopener" data-channel="chat">{escape(CHAT[l])}</a>
<a class="btn ghost" data-channel="form">{escape(FORM[l])}</a>
</div></dialog><script defer src="/js/service-choice.js?v=1"></script>'''
    return page.replace('</head>', CSS + '</head>', 1).replace('</body>', dialog + '</body>', 1)
