# -*- coding: utf-8 -*-
"""Source unique des valeurs commerciales et des coordonnées du Grand Alcazar.

OÙ MODIFIER UN PRIX, UNE DURÉE, UN HORAIRE OU UNE COORDONNÉE : ici, et nulle part ailleurs.
Les textes des neuf langues contiennent des jetons ⟦clé⟧ remplacés à la génération par la valeur mise au format de la
langue ; aucun montant ne doit être recopié dans une traduction.

CAS DES CGV : les conditions acceptées par un client ne doivent pas changer rétroactivement. Les CGV lisent un
instantané daté (CGV_VERSIONS). Pour répercuter un nouveau tarif : modifier VALUES, puis AJOUTER une nouvelle version
dans CGV_VERSIONS, mettre à jour CGV_VERSION et la date affichée dans cgv_data.py. Les anciennes versions restent.
tests/test_site.py signale toute divergence entre les tarifs courants et la version de CGV publiée.
"""
import re

LANGS = ['fr', 'en', 'es', 'it', 'de', 'ar', 'zh', 'ko', 'ru']

# ------------------------------------------------------------------ montants (MAD), durées, capacités
VALUES = {
    'resto.discovery': 325,      # Menu Découverte, par personne
    'resto.table': 495,          # Table d'hôtes, par personne
    'exp.medina_half': 500,      # visite médina demi-journée, par groupe
    'exp.medina_full': 800,      # visite médina journée complète, par groupe (déjeuner non compris)
    'exp.ramparts': 400,         # tour des remparts, par minivan
    'exp.cooking': 600,          # atelier cuisine, par personne, ingrédients compris
    'exp.zellige': 300,          # atelier zellige, par personne
    'exp.volubilis': 1490,       # excursions, par véhicule privé
    'exp.atlas': 1490,
    'exp.chefchaouen': 2590,
    'well.ritual': 700, 'well.ritual_direct': 630,
    'well.hammam': 300,
    'well.hammam_direct': 270,
    'well.m30': 350,
    'well.m60': 500,
    'well.m30_direct': 315,      # -10 % réservation directe
    'well.m60_direct': 450,
    'well.brushing': 150,
    'transfer.airport': 200,     # par trajet et par véhicule
    'transfer.station': 100,
    'tax.adult': 45,             # taxe touristique par personne (>= 12 ans) et par nuit
    'child.cot': 150,
    'child.extra_child': 250,
    'child.extra_person': 350,
    'stay.smoking_penalty': 2500,
    'desert.pax2': 5990,         # circuit désert (non publié en production)
    'desert.pax3': 4990,
    'desert.pax4': 4490,
}
WELLNESS_DISCOUNT_PERCENT = 10
TAX_MIN_AGE = 12
FREE_TRANSFER_MIN_NIGHTS = 3

# durées en heures (min, max) ou en minutes ; capacités maximales
HOURS = {'exp.medina_half': (2, 3), 'exp.medina_full': (4, 6), 'exp.ramparts': (2, 3),
         'exp.cooking': (3, 4), 'exp.zellige': (2, 2)}
MINUTES = {'well.ritual': 105, 'well.hammam': 45, 'well.m30': 30, 'well.m60': 60}
GROUP = (1, 9)                   # visites guidées de la médina
VEHICLE_MAX = 6                  # remparts, excursions
ZELLIGE_AT_RIAD_MIN = 10
SERVICE_HOURS = {'breakfast': (7, 12), 'lunch_dinner': (12, 24)}
CHECKIN, CHECKOUT = 15, 12

# ------------------------------------------------------------------ établissement et liens
BRAND = 'Le Grand Alcazar'
LEGAL_NAME = 'LE GRAND ALCAZAR S.A.R.L.'
STREET = '15 Derb El Guebbas, Batha'
CITY, POSTAL, COUNTRY_CODE = 'Fès', '30110', 'MA'
ADDRESS = '15 Derb El Guebbas, Batha, Fès, 30110, Maroc'
PHONE_E164 = '+212662460760'
PHONE_DISPLAY = '+212 662 460 760'
EMAIL = 'contact@legrandalcazar.com'
GEO = (34.059989, -4.9799971)
SITE = 'https://www.legrandalcazar.com'
BOOKING_ENGINE = 'https://le-grand-alcazar-riad.hotelrunner.com/bv3/search'
WHATSAPP = 'https://wa.me/212662460760'
# Fiche officielle Booking.com, sans paramètre de suivi ni d'affiliation (P2-12 ; adresse retrouvée dans les
# résultats de recherche le 1er décembre 2026, avec le nom et l'adresse du riad).
BOOKING_COM = 'https://www.booking.com/hotel/ma/le-grand-alcazar.html'
SOCIAL = {
    'tripadvisor': 'https://www.tripadvisor.fr/Hotel_Review-g293733-d16805556-Reviews-Le_Grand_Alcazar-Fes_Fes_Boulemane_Region.html',
    'facebook': 'https://www.facebook.com/legrandalcazar/',
    'instagram': 'https://www.instagram.com/legrandalcazar/',
}
MAP_EMBED = 'https://maps.google.com/maps?q=34.059989,-4.9799971&z=17&output=embed'
MAP_LINK = ('https://www.google.com/maps/place/Le+Grand+Alcazar+-+Riad/@34.0599934,-4.982572,792m/data=!3m2!1e3!4b1!4m9!3m8!'
            '1s0xd9ff556ec859ef1:0xdf5009d5b38fd51e!5m2!4m1!1i2!8m2!3d34.059989!4d-4.9799971!16s%2Fg%2F11fjw0ffhg')

# ------------------------------------------------------------------ formats par langue
_THOUSANDS = {'fr': ' ', 'en': ',', 'es': '', 'it': '.', 'de': '.', 'ar': '', 'zh': '', 'ko': ',', 'ru': ' '}


def num(l, v):
    """Nombre au format de la langue (l'espagnol ne sépare pas les milliers à quatre chiffres)."""
    if v < 1000 or (l == 'es' and v < 10000):
        return str(v)
    sep = _THOUSANDS[l] if l != 'es' else '.'
    return f'{v:,}'.replace(',', sep) if sep else str(v)


MONEY = {'fr': '{n} MAD', 'en': '{n} MAD', 'es': '{n} MAD', 'it': '{n} MAD', 'de': '{n} MAD',
         'ar': '{n} درهم', 'zh': '{n} 迪拉姆', 'ko': '{n} MAD', 'ru': '{n} MAD'}


def money(l, key):
    return MONEY[l].format(n=num(l, VALUES[key])).replace(' ', ' ')


_HOURS_FMT = {'fr': ('{a} à {b} h', '{a} h'), 'en': ('{a}–{b} hours', '{a} hours'),
              'es': ('de {a} a {b} horas', '{a} horas'), 'it': ('{a}-{b} ore', '{a} ore'),
              'de': ('{a}–{b} Stunden', '{a} Stunden'), 'ar': ('من {a} إلى {b} ساعات', '{a2}'),
              'zh': ('{a}–{b}小时', '{a}小时'), 'ko': ('{a}~{b}시간', '{a}시간'), 'ru': ('{a}–{b} ч', '{a} ч')}


def hours(l, key):
    a, b = HOURS[key]
    rng, one = _HOURS_FMT[l]
    if a == b:
        return one.format(a=a, a2='ساعتان' if a == 2 else f'{a} ساعات')
    return rng.format(a=a, b=b)


_MIN_FMT = {'fr': '{m} min', 'en': '{m} min', 'es': '{m} min', 'it': '{m} min', 'de': '{m} Min.',
            'ar': '{m} دقيقة', 'zh': '{m}分钟', 'ko': '{m}분', 'ru': '{m} мин'}
_ONE_HOUR = {'fr': '1 h', 'en': '1 hour', 'es': '1 hora', 'it': '1 ora', 'de': '1 Stunde', 'ar': 'ساعة واحدة',
             'zh': '1小时', 'ko': '1시간', 'ru': '1 час'}


def minutes(l, key):
    m = MINUTES[key]
    return _ONE_HOUR[l] if m == 60 else _MIN_FMT[l].format(m=m)


# ------------------------------------------------------------------ jetons
TOKEN = re.compile(r'⟦([a-z0-9_.]+)⟧')


def fill(s, l, values=VALUES):
    if isinstance(s, (list, tuple)):
        return type(s)(fill(x, l, values) for x in s)
    if not isinstance(s, str):
        return s
    return TOKEN.sub(lambda m: num(l, values[m.group(1)]), s)


def t(*v):
    """Texte en neuf langues (ordre de LANGS), jetons résolus avec les valeurs courantes."""
    return {l: fill(s, l) for l, s in zip(LANGS, v)}


# ------------------------------------------------------------------ versions contractuelles des CGV
CGV_VERSIONS = {
    '2026-12-01': {
        'resto.discovery': 325, 'resto.table': 495,
        'exp.medina_half': 500, 'exp.medina_full': 800, 'exp.ramparts': 400, 'exp.cooking': 600, 'exp.zellige': 300,
        'exp.volubilis': 1490, 'exp.atlas': 1490, 'exp.chefchaouen': 2590,
        'well.hammam': 300, 'well.m30': 350, 'well.m60': 500, 'well.m30_direct': 315, 'well.m60_direct': 450,
        'well.brushing': 150, 'transfer.airport': 200, 'transfer.station': 100, 'tax.adult': 45,
        'child.cot': 150, 'child.extra_child': 250, 'child.extra_person': 350, 'stay.damage_cap': 2500,
        'desert.pax2': 5990, 'desert.pax3': 4990, 'desert.pax4': 4490,
    },
}
CGV_VERSIONS['2026-12-20'] = {**CGV_VERSIONS['2026-12-01'], 'well.hammam_direct': 270}


CGV_VERSION = '2026-12-20-r2'
CGV_VERSIONS[CGV_VERSION] = {**CGV_VERSIONS['2026-12-20'], 'well.ritual': 700, 'well.ritual_direct': 630}

CGV_VERSION = '2026-12-21'
CGV_VERSIONS[CGV_VERSION] = {k: v for k, v in CGV_VERSIONS['2026-12-20-r2'].items() if k != 'stay.damage_cap'}
CGV_VERSIONS[CGV_VERSION]['stay.smoking_penalty'] = 2500

def cgv_t(*v):
    """Comme t(), mais avec l'instantané contractuel de la version de CGV publiée."""
    return {l: fill(s, l, CGV_VERSIONS[CGV_VERSION]) for l, s in zip(LANGS, v)}

# Le calendrier des saisons n'est pas publié : l'équipe confirme l'éligibilité au transfert offert.
TRANSFER_CONFIRM = {
    'fr': 'Notre équipe confirme l’éligibilité selon vos dates.',
    'en': 'Our team confirms eligibility for your dates.',
    'es': 'Nuestro equipo confirma si sus fechas cumplen las condiciones.',
    'it': 'Il nostro team conferma l’idoneità in base alle vostre date.',
    'de': 'Unser Team bestätigt die Berechtigung für Ihre Reisedaten.',
    'ar': 'يؤكد فريقنا استحقاقكم حسب تواريخ إقامتكم.',
    'zh': '我们的团队将根据您的日期确认是否符合条件。',
    'ko': '일정에 따른 적용 여부는 저희 팀이 확인해 드립니다.',
    'ru': 'Наша команда подтвердит право на трансфер с учётом ваших дат.',
}


def with_transfer_confirm(d):
    """Ajoute à un texte multilingue la confirmation d'éligibilité par l'équipe."""
    return {l: v + ('' if l == 'zh' else ' ') + TRANSFER_CONFIRM[l] for l, v in d.items()}
