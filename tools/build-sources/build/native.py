# -*- coding: utf-8 -*-
"""Gabarits natifs : enveloppe de page, accueil (cartes et carrousel), Suites, Contact, page 404.

Remplacent les éléments hérités des pages Wix (menus, pied de page, formulaires, cartes de prestations, page de
réservation). Les valeurs viennent de commercial.py, les textes de ui_data.py, les titres de seo_data.py.
"""
import services_data as SD
import transport_data as T
import html as H
import json

import commercial as C
import ui_data as U
import seo_data as SEO
import rooms_data as R
import experiences_data as ED
import restaurant_data as RD
import wellbeing_data as WB
import privileges_data as PV
import legal_data as LD

LANGS = C.LANGS
LOGO = '/assets/media/a0420c_011a87d4883b44b4bb8ab301d964b423_mv2.png'
SOCIAL_ICONS = [('tripadvisor', 'Tripadvisor', '/assets/media/d5b5304c4f2949b18972977f80094421.png'),
                ('facebook', 'Facebook', '/assets/media/aebe5b6fd55f471a936c72ff2c8289d7.png'),
                ('instagram', 'Instagram', '/assets/media/40898a93cfff4578b1779073137eb1b4.png')]
NAV_SLUGS = ['home', 'notre-histoire', 'suites-chambres-1', 'restaurant', 'commentaires-et-distinctions', 'contact']


def esc(s):
    return H.escape(s, quote=True)


def path(l, slug=''):
    """Adresse publique d'une page : toujours avec barre oblique finale."""
    pre = '' if l == 'fr' else f'/{l}'
    return f'{pre}/{slug}/' if slug and slug != 'home' else f'{pre}/'


def json_block(ident, data):
    payload = json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')
    return f'<script type="application/json" id="{ident}">{payload}</script>'


def booking_labels(l):
    return {'choose': U.M_CHOOSE[l], 'time': U.M_TIME[l], 'send': U.F_SEND[l], 'sending': U.F_SENDING[l], 'ok': U.F_OK[l],
              'err': U.F_FAIL[l], 'mailto': U.F_MAILTO[l], 'errDate': U.M_ERR_DATE[l], 'errTime': U.M_ERR_TIME[l],
              'required': U.F_ERR_REQUIRED[l], 'emailInvalid': U.EMAIL_INVALID[l], 'note': U.M_NOTE[l], 'service': U.M_SERVICE[l],
              'date': U.M_DATE[l], 'name': U.F_NAME[l], 'email': U.F_EMAIL[l], 'phone': U.F_PHONE[l], 'people': U.F_PEOPLE[l],
              'close': U.LIGHTBOX['close'][l], 'prev': U.M_PREV[l], 'next': U.M_NEXT[l], 'months': U.MONTHS[l].split(','),
              'days': U.WEEKDAYS[l].split(','), 'privacy': U.F_PRIVACY[l], 'privacyLink': U.F_PRIVACY_LINK[l],
              'privacyHref': path(l, 'politique-de-confidentialite'), 'requiredNote': U.F_REQUIRED_NOTE[l], 'lang': l}

def ui_scripts(l, ver, booking=False):
    lb = {k: v[l] for k, v in U.LIGHTBOX.items()}
    lb['rtl'] = l == 'ar'
    lb['pause'], lb['play'] = U.PAUSE[l], U.PLAY[l]
    out = json_block('lb-data', lb)
    if booking:
        bk = booking_labels(l)
        out += json_block('bk-data', bk) + f'<script defer src="/js/booking.js?v={ver}"></script>'
    out += (f'<script defer src="/js/gallery.js?v={ver}"></script><script defer src="/js/main.js?v={ver}"></script>'
            f'<script defer src="/js/cookie-consent.js?v={ver}"></script></body></html>')
    return out


def base_page(l, slug, body, nav_labels, ver, title=None, desc=None, booking=False, noindex=False):
    """Dictionnaire de page utilisé par head(), header() et footer()."""
    key = slug or 'home'
    if key in SEO.PAGES:
        title = title or SEO.PAGES[key][0][l]
        desc = desc or SEO.PAGES[key][1][l]
    elif key in SEO.LEGAL_DESC:
        desc = desc or SEO.LEGAL_DESC[key][l]
    full_title = title if 'Le Grand Alcazar' in title else title + SEO.SUFFIX
    can = C.SITE + path(l, slug)
    links = f'<link rel="canonical" href="{can}">'
    links += ''.join(f'<link rel="alternate" hreflang="{x}" href="{C.SITE + path(x, slug)}">' for x in LANGS)
    links += f'<link rel="alternate" hreflang="x-default" href="{C.SITE + path("fr", slug)}">'
    if noindex:
        links = '<meta name="robots" content="noindex,follow">'
    return {
        'lang': l, 'dir': 'rtl' if l == 'ar' else 'ltr',
        'title': f'<title>{H.escape(full_title, quote=False)}</title>',
        'desc': f'<meta name="description" content="{esc(desc or "")}">',
        'links': links, 'body': f'{body} l-{l}', 'logo': path(l),
        'nav': [(path(l, '' if s == 'home' else s), nav_labels[l][s]) for s in NAV_SLUGS],
        'flags': [(path(x, slug), ' on' if x == l else '', x) for x in LANGS],
        'book': U.BOOK[l], 'tail': ui_scripts(l, ver, booking),
    }


def footer_news(l):
    return (f'<div class="ftr-col news"><p>{esc(U.NEWS_TITLE[l])}</p>')


def newsletter_form(l, placeholder):
    return (f'<form class="newsletter" action="/api/subscribe.php" method="post" novalidate data-ok="{esc(U.NEWS_PENDING[l])}" '
            f'data-soon="{esc(U.NEWS_SOON[l])}" data-err="{esc(U.F_FAIL[l])}" data-invalid="{esc(U.EMAIL_INVALID[l])}">'
            f'<input type="email" name="email" placeholder="{esc(placeholder)}" required aria-label="{esc(placeholder)}" autocomplete="email">'
            f'<button type="submit">{esc(U.NEWS_BUTTON[l])}</button>'
            f'<input type="hidden" name="lang" value="{l}">'
            f'<input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'
            f'<p class="news-msg" role="status" aria-live="polite"></p></form>')


def social_links():
    return ''.join(f'<a class="s" href="{C.SOCIAL[k]}" target="_blank" rel="noopener" aria-label="{n}">'
                   f'<img src="{i}" alt="" width="22" height="22" loading="lazy"></a>' for k, n, i in SOCIAL_ICONS)


# ------------------------------------------------------------------ chambres
ROOM_NAME_FMT = {
    'chambre': {'fr': 'Chambre {n}', 'en': '{n} Room', 'es': 'Habitación {n}', 'it': 'Camera {n}', 'de': 'Zimmer {n}',
                'ar': 'غرفة {n}', 'zh': '{n}客房', 'ko': '{n} 객실', 'ru': 'Номер {n}'},
    'suite': {'fr': 'Suite {n}', 'en': 'Suite {n}', 'es': 'Suite {n}', 'it': 'Suite {n}', 'de': 'Suite {n}',
              'ar': 'جناح {n}', 'zh': '{n}套房', 'ko': '{n} 스위트', 'ru': 'Люкс {n}'},
    'junior': {'fr': 'Suite junior {n}', 'en': 'Junior Suite {n}', 'es': 'Suite junior {n}', 'it': 'Junior suite {n}',
               'de': 'Junior-Suite {n}', 'ar': 'جناح جونيور {n}', 'zh': '{n}小套房', 'ko': '{n} 주니어 스위트', 'ru': 'Полулюкс {n}'},
}


def room_name(l, slug):
    """Catégorie traduite, nom propre inchangé."""
    name = R.ROOMS[slug]['name']
    for prefix, kind in (('Suite junior ', 'junior'), ('Chambre ', 'chambre'), ('Suite ', 'suite')):
        if name.startswith(prefix):
            return ROOM_NAME_FMT[kind][l].format(n=name[len(prefix):])
    return name


def suites_intro(l):
    suites = [r for r in R.ROOMS.values() if r['kind'] == 'suite']
    rooms = [r for r in R.ROOMS.values() if r['kind'] == 'chambre']
    values = dict(suites=len(suites), rooms=len(rooms), smin=min(r['people'] for r in suites), smax=max(r['people'] for r in suites),
                  rmin=min(r['people'] for r in rooms), rmax=max(r['people'] for r in rooms))
    return f'<p>{U.SUITES_INTRO[l].format(**values)}</p><p>{U.SUITES_COMFORT[l]}</p>'


# ------------------------------------------------------------------ prestations réservables
def medina_photo(l, visit):
    name, descriptions = {
        'half': ('cour', ED.U1_MEDINA_HALF_ALT),
        'full': ('tanneries', ED.U1_MEDINA_FULL_ALT),
    }[visit]
    path = f'/assets/media/lga-exp-fes-{name}'
    return dict(img=f'{path}.webp', img_alt=descriptions[l],
                img_attrs=f'width="900" height="576" srcset="{path}-450.webp 450w, {path}.webp 900w" sizes="(max-width: 760px) 90vw, 400px"')


def services(l):
    """Cartes de prestations : même contenu, même nombre et même ordre dans les neuf langues."""
    money = lambda k: C.money(l, k)
    group = U.PER_GROUP[l].replace('{a}', str(C.GROUP[0])).replace('{b}', str(C.GROUP[1]))
    vehicle = U.PER_VEHICLE[l].replace('{n}', str(C.VEHICLE_MAX))
    person = U.PER_PERSON[l]
    wb = [
        dict(id='hammam', cat='bien-etre', name=WB.HAMMAM_TITLE[l], price=person.format(p=money('well.hammam')),
             meta=[C.minutes(l, 'well.hammam'), U.RESIDENTS[l]], img='/assets/media/hammam-linge-complement-1086.jpg', slots='day'),
        dict(id='massage-30', cat='bien-etre', name=U.SERVICE_MASSAGE['well.m30'][l], price=person.format(p=money('well.m30')),
             meta=[C.minutes(l, 'well.m30'), U.RESIDENTS[l]], img='/assets/media/lga-massage-30.jpg', slots='day'),
        dict(id='massage-60', cat='bien-etre', name=U.SERVICE_MASSAGE['well.m60'][l], price=person.format(p=money('well.m60')),
             meta=[C.minutes(l, 'well.m60'), U.RESIDENTS[l]], img='/assets/media/bo-massage.jpg', slots='day'),
        dict(id='rituel-alcazar', cat='bien-etre', name=WB.RITUAL_NAME[l],
             price=person.format(p=money('well.ritual')),
             meta=[WB.RITUAL_DURATION[l], U.RESIDENTS[l]], img='/assets/media/lga-rituel.jpg', slots='day',
             badge=WB.RITUAL_BADGE[l], detail=WB.RITUAL_DESC[l],
             direct=WB.RITUAL_DIRECT[l]+' · '+money('well.ritual_direct')),
    ]
    xp = [
        dict(id='medina-demi-journee', cat='experiences', name=ED.U1_MEDINA_HALF_TITLE[l], price=group.replace('{p}', money('exp.medina_half')),
             meta=[C.hours(l, 'exp.medina_half')], **medina_photo(l, 'half'), slots='day'),
        dict(id='medina-journee', cat='experiences', name=ED.U1_MEDINA_FULL_TITLE[l], price=group.replace('{p}', money('exp.medina_full')),
             meta=[C.hours(l, 'exp.medina_full')], **medina_photo(l, 'full'), slots='day'),
        dict(id='remparts', cat='experiences', name=ED.U1_RAMPARTS_TITLE[l], price=vehicle.replace('{p}', money('exp.ramparts')),
             meta=[C.hours(l, 'exp.ramparts'), T.PARTNER[l]], img='/assets/media/lga-exp-fes-panorama.jpg', slots='day'),
        dict(id='atelier-cuisine', cat='experiences', name=ED.U2_COOKING_TITLE[l], price=person.format(p=money('exp.cooking')),
             meta=[C.hours(l, 'exp.cooking')], img='/assets/media/lga-exp-cuisine-pate.jpg', slots='day'),
        dict(id='atelier-zellige', cat='experiences', name=ED.U2_ZELLIGE_TITLE[l], price=person.format(p=money('exp.zellige')),
             meta=[C.hours(l, 'exp.zellige')], img='/assets/media/lga-exp-artisan-geste.jpg', slots='day'),
        dict(id='table-hotes', cat='restaurant', name=RD.MENU_TABLEHOTES_NAME[l], price=person.format(p=money('resto.table')),
             meta=[U.AT_RIAD[l]], img='/assets/media/bo-table.jpg', slots='meal'),
    ]
    return wb, xp


MASSAGE_LABELS = {
    'fr': ('Massage relaxant', 'Choisissez votre durée', 'min'),
    'en': ('Relaxing massage', 'Choose your duration', 'min'),
    'es': ('Masaje relajante', 'Elige la duración', 'min'),
    'it': ('Massaggio rilassante', 'Scegli la durata', 'min'),
    'de': ('Entspannungsmassage', 'Dauer wählen', 'Min.'),
    'ar': ('تدليك للاسترخاء', 'اختر المدة', 'دقيقة'),
    'zh': ('舒缓按摩', '选择时长', '分钟'),
    'ko': ('릴랙싱 마사지', '시간 선택', '분'),
    'ru': ('Расслабляющий массаж', 'Выберите длительность', 'мин'),
}

MASSAGE_STYLE = """<style>
.pcard.svc.massage .pb{align-items:center;text-align:center}
.massage .duration{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:auto auto auto 1fr auto;justify-items:center;gap:10px;flex:1;width:100%;margin-top:4px;position:relative}
.massage .duration>:is(p,div,button){grid-column:1/-1}
.massage .duration label[for="massage-30"]{justify-self:end}
.massage .duration label[for="massage-60"]{justify-self:start}
.massage .duration .duration-title{width:100%;font-size:14px;margin:0}
.massage .duration input{position:absolute;opacity:0;width:1px;height:1px}
.massage .duration label{display:grid;place-items:center;min-height:44px;padding:5px 6px;width:min(100%,96px);border:1px solid var(--gold-d);border-radius:var(--r);color:var(--gold-d);font-weight:600;font-size:15px;cursor:pointer}
.massage .duration input:checked+label{background:var(--gold-d);color:white}
.massage .duration input:focus-visible+label{outline:2px solid var(--cobalt);outline-offset:3px}
.massage .duration .prices{width:100%}
.massage .duration .rate,.massage .pb .bk{display:none}
.massage .duration .rate{width:100%;margin-top:4px}
.massage .rate .ritual-direct{margin-top:5px}
#massage-30:checked~.prices .rate-30,#massage-60:checked~.prices .rate-60{display:block}
#massage-30:checked~[data-id="massage-30"],#massage-60:checked~[data-id="massage-60"]{display:inline-flex}
.massage .duration .pm{width:100%}
.massage .duration .btn{align-self:end}
.massage .btn{max-width:100%;white-space:normal}
@media(min-width:901px){.wb-massage .pgrid .pcard{flex-basis:calc((100% - 22px)/2);max-width:410px}}
</style>"""


def massage_summary(l):
    rows = []
    for m, duration in [('30', PV.DUR_30[l]), ('60', PV.DUR_60[l])]:
        key = 'well.m' + m
        rows.append(f'<p class="pv-rate-dur">{esc(PV.MASSAGE_LABEL[l])} · {esc(duration)}</p>'
                    f'<p class="pv-rate-std">{esc(PV.RATE_STANDARD_LABEL[l])} : <span class="cur">{C.money(l,key)}</span></p>'
                    f'<p class="pv-rate-priv">{esc(PV.RATE_PRIVILEGE_LABEL[l])} : <span class="cur">{C.money(l,key+"_direct")}</span></p>')
    return '<div class="pv-rate-card">' + '<div style="margin-top:12px"></div>'.join(rows) + '</div>'


def massage_card(l, options, heading):
    title, prompt, unit = MASSAGE_LABELS[l]
    choices, rates, buttons = [], [], []
    for item in options:
        key = item['id']
        minutes = key.split('-')[1]
        direct = WB.RITUAL_DIRECT[l] + ' · ' + C.money(l, 'well.m' + minutes + '_direct')
        checked = ' checked' if minutes == '60' else ''
        choices.append(f'<input type="radio" name="massage-duration" id="{key}" value="{minutes}"{checked}>'
                       f'<label for="{key}">{minutes} {unit}</label>')
        rates.append(f'<div class="rate rate-{minutes}"><p class="pp">{esc(item["price"])}</p>'
                     f'<p class="ritual-direct">{esc(direct)}</p></div>')
        buttons.append(request_button(l, item, ' · '.join(item['meta'] + [direct])))
    return (f'<article class="pcard svc rv massage" data-service="massage"><div class="pimg">'
            f'<img src="{options[1]["img"]}" alt="" loading="lazy" width="1000" height="750"></div>'
            f'<div class="pb"><{heading}>{esc(title)}</{heading}>'
            f'<div class="duration" role="group" aria-labelledby="duration-title">'
            f'<p class="duration-title" id="duration-title">{esc(prompt)}</p>{"".join(choices)}'
            f'<div class="prices" aria-live="polite">{"".join(rates)}</div>'
            f'<p class="pm">{esc(U.RESIDENTS[l])}</p>{"".join(buttons)}</div></div></article>')


def request_button(l, s, request_meta):
    return (f'<button type="button" class="btn hot bk" data-id="{s["id"]}" data-cat="{s["cat"]}" data-slots="{s["slots"]}" '
            f'data-s="{esc(s["name"])}" data-p="{esc(s["price"])}" data-d="{esc(request_meta)}">{esc(U.REQUEST[l])}</button>')


def service_cards(l, items, heading='h3'):
    out = ''
    massages = {s['id']: s for s in items if s['id'] in ('massage-30', 'massage-60')}
    for s in items:
        if len(massages) == 2 and s['id'] in massages:
            if s['id'] == 'massage-60':
                out += massage_card(l, [massages['massage-30'], s], heading)
            continue
        meta = ' · '.join(s['meta'])
        badge = f'<span class="ritual-tag">{esc(s["badge"])}</span>' if s.get('badge') else ''
        detail = f'<p class="ritual-detail">{esc(s["detail"])}</p>' if s.get('detail') else ''
        direct = f'<p class="ritual-direct">{esc(s["direct"])}</p>' if s.get('direct') else ''
        request_meta = meta + (' · '+s['direct'] if direct else '')
        alt = esc(s.get('img_alt', ''))
        img_attrs = s.get('img_attrs', 'width="800" height="600"')
        out += (f'<article class="pcard svc rv" data-service="{s["id"]}"><div class="pimg"><img src="{s["img"]}" alt="{alt}" loading="lazy" '
                f'{img_attrs}>{badge}</div><div class="pb"><{heading}>{esc(s["name"])}</{heading}>'
                f'{detail}<p class="pp">{esc(s["price"])}</p>{direct}<p class="pm">{esc(meta)}</p>'
                f'{request_button(l, s, request_meta)}</div></article>')
    return out


# ------------------------------------------------------------------ contact
def contact_main(l):
    options = f'<option value="" selected disabled>{esc(U.F_CHOOSE[l])}</option>' + ''.join(
        f'<option value="{cid}">{esc(lbl[l])}</option>' for cid, lbl in U.CATEGORIES)

    def field(name, label, control, required=False, cls=''):
        star = ' <span class="req" aria-hidden="true">*</span>' if required else ''
        return (f'<div class="fld {cls}"><label for="f-{name}">{esc(label)}{star}</label>{control}'
                f'<p class="fld-err" id="e-{name}" hidden></p></div>')

    def attrs(name, required=False):
        return f'id="f-{name}" name="{name}" aria-describedby="e-{name}"' + (' required' if required else '')

    form = (
        f'<form class="cform" id="contact-form" action="/api/contact.php" method="post" novalidate '
        f'data-required="{esc(U.F_ERR_REQUIRED[l])}" data-invalid="{esc(U.EMAIL_INVALID[l])}" data-summary="{esc(U.F_ERR_SUMMARY[l])}" '
        f'data-date="{esc(U.F_DATE[l])}" data-date-in="{esc(U.F_DATE_IN[l])}" data-dates="{esc(U.F_ERR_DATES[l])}" '
        f'data-ok="{esc(U.F_OK[l])}" data-err="{esc(U.F_FAIL[l])}" data-sending="{esc(U.F_SENDING[l])}">'
        f'<h2>{esc(U.F_TITLE[l])}</h2><p class="req-note">{esc(U.F_REQUIRED_NOTE[l])}</p>'
        + field('categorie', U.F_CATEGORY[l], f'<select {attrs("categorie", True)}>{options}</select>', True, 'full')
        + field('prenom', U.F_NAME[l], f'<input type="text" {attrs("prenom", True)} autocomplete="name" maxlength="120">', True)
        + field('email', U.F_EMAIL[l], f'<input type="email" {attrs("email", True)} autocomplete="email" maxlength="180" dir="ltr">', True)
        + field('phone', U.F_PHONE[l], f'<input type="tel" {attrs("phone")} autocomplete="tel" maxlength="40" dir="ltr">', False, 'full')
        + field('date', U.F_DATE[l], f'<input type="date" {attrs("date")}>')
        + field('date_fin', U.F_DATE_OUT[l], f'<input type="date" {attrs("date_fin")}>')
        + field('people', U.F_PEOPLE[l], f'<input type="number" {attrs("people")} min="1" max="30" inputmode="numeric">')
        + field('message', U.F_MESSAGE[l], f'<textarea {attrs("message", True)} rows="6" maxlength="5000"></textarea>', True, 'full')
        + f'<input type="hidden" name="lang" value="{l}">'
        + '<input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'
        + T.contact_note(l)
        + f'<div class="form-status full" role="status" aria-live="polite"></div>'
        + f'<button type="submit" class="btn">{esc(U.F_SEND[l])}</button>'
        + f'<a class="btn ghost mailto-fb" href="mailto:{C.EMAIL}" hidden>{esc(U.F_MAILTO[l])}</a>'
        + f'<p class="cform-priv full">{esc(U.F_PRIVACY[l])} <a href="{path(l, "politique-de-confidentialite")}">{esc(U.F_PRIVACY_LINK[l])}</a>.</p>'
        + '</form>')
    coords = (f'<p class="coords">{C.BRAND}<br>{esc(U.ADDRESS[l])}<br><a href="tel:{C.PHONE_E164}"><bdi dir="ltr">{C.PHONE_DISPLAY}</bdi></a>'
              f' <span class="sep">|</span> <a href="mailto:{C.EMAIL}"><bdi dir="ltr">{C.EMAIL}</bdi></a></p>')
    mapbox = (f'<div class="map"><div class="mapf" data-src="{esc(C.MAP_EMBED + "&hl=" + l)}">'
              '<div class="map-local"><img src="/assets/media/plan-batha.svg" width="1200" height="500" alt="Le Grand Alcazar · 15 Derb El Guebbas · Batha · Fès"><a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener noreferrer" dir="ltr">© OpenStreetMap contributors</a></div></div>'
              f'<a class="btn" href="{esc(C.MAP_LINK)}" target="_blank" rel="noopener">{esc(U.MAP_LINK[l])}</a></div>')
    return (f'<section class="page contact"><p>{U.C_LEAD[l]}</p><p>{esc(U.C_HOW[l])}</p>{coords}'
            f'<p class="access">{U.C_ACCESS[l]}</p>{SD.services_block(l, esc)}{mapbox}{form}</section>')


# ------------------------------------------------------------------ page introuvable
def not_found_main(l, nav_labels, wellbeing_label, experiences_label):
    links = [(path(l), U.E404_HOME[l]), (path(l, 'suites-chambres-1'), nav_labels[l]['suites-chambres-1']),
             (path(l, 'restaurant'), nav_labels[l]['restaurant']), (path(l, 'experiences'), experiences_label),
             (path(l, 'contact'), nav_labels[l]['contact'])]
    items = ''.join(f'<a class="btn ghost" href="{h}">{esc(t)}</a>' for h, t in links)
    return (f'<main id="main"><header class="pagehead ph-c"><i class="orn c"></i><p class="kicker">404</p><h1>{esc(U.E404_TITLE[l])}</h1></header>'
            f'<section class="page e404"><p>{esc(U.E404_TEXT[l])}</p><nav class="e404-links">{items}</nav></section></main>')
