#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contrôles de non-régression à exécuter après chaque build.

    python3 test_site.py <dossier_build>              # build de production
    python3 test_site.py <dossier_build> --preview    # build de prévisualisation (LGA_PREVIEW=1)

Code de sortie 0 si tout passe. Dépendance : beautifulsoup4. Les valeurs attendues sont lues dans les sources
uniques (commercial.py, rooms_data.py) : modifier un tarif là suffit, les tests suivent.
"""
import collections
import json
import os
import re
import sys
from urllib.parse import unquote, urlparse, parse_qs

from bs4 import BeautifulSoup
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'build'))
import commercial as C  # noqa: E402
import rooms_data as R  # noqa: E402
import native as N  # noqa: E402
import ui_data as U  # noqa: E402

OUT = os.path.abspath(sys.argv[1])
PREVIEW = '--preview' in sys.argv
LANGS = C.LANGS
results = []


def check(name, problems):
    problems = list(problems)
    results.append((name, problems))


def read(p):
    return open(p, encoding='utf-8').read()


# ------------------------------------------------------------------ inventaire
pages = {}  # adresse publique -> (fichier, texte, soupe)
for root, _, files in os.walk(OUT):
    if 'index.html' not in files:
        continue
    rel = os.path.relpath(root, OUT).replace(os.sep, '/')
    url = '/' if rel == '.' else f'/{rel}/'
    text = read(os.path.join(root, 'index.html'))
    pages[url] = (os.path.join(root, 'index.html'), text, BeautifulSoup(text, 'html.parser'))
stubs = {u for u, (_, t, _s) in pages.items() if 'http-equiv="refresh"' in t}
real = {u: v for u, v in pages.items() if u not in stubs}


def lang_of(url):
    seg = url.split('/')[1]
    return seg if seg in LANGS and seg != 'fr' else 'fr'


def indexable(soup):
    return not soup.find('meta', attrs={'name': 'robots', 'content': re.compile('noindex')})


def visible_text(soup):
    s = BeautifulSoup(str(soup.body), 'html.parser')
    for x in s(['script', 'style']):
        x.decompose()
    return re.sub(r'[\s ⁦⁩]+', ' ', s.get_text(' '))


# Référentiel validé (cahier lot HotelRunner 10/12/2026) : slug -> (surface, capacité, bidet, salle de bains, (qualificatif FR, EN))
REF = {
 'suite-moulay-driss': (40, 4, True, 'tub', ('Suite royale', 'Royal Suite')),
 'suite-lalla-meriem': (35, 4, True, 'tub', ('Suite présidentielle', 'Presidential Suite')),
 'suite-diamant': (35, 4, False, 'shower', ('Suite de luxe', 'Luxury Suite')),
 'suite-saphir': (35, 4, True, 'tub', ('Suite Premium', 'Premium Suite')),
 'suite-turquoise': (40, 3, True, 'tub', ('Suite Signature', 'Signature Suite')),
 'suite-rubis': (35, 4, True, 'tub', ('Suite Lune de miel', 'Honeymoon Suite')),
 'suite-emeraude': (35, 4, True, 'tub', ('Suite majestueuse', 'Grand Suite')),
 'suite-ambre': (35, 3, True, 'tub', ('Suite Supérieure', 'Superior Suite')),
 'suite-grenat': (25, 4, False, 'tub', ('Suite panoramique avec balcon privatif', 'Panoramic Suite with Private Balcony')),
 'suite-dahlia': (25, 4, False, 'tub', ('Suite romantique', 'Romantic Suite')),
 'suite-junior-violette': (19, 2, False, 'shower', ('Junior Suite', 'Junior Suite')),
 'chambre-grenadine': (12, 2, False, 'tub', ('Chambre double Deluxe', 'Deluxe Double Room')),
 'chambre-lotus': (9, 2, False, 'shower', ('Chambre double Standard', 'Standard Double Room')),
 'chambre-lilas': (8, 1, False, 'shower', ('Chambre individuelle Standard', 'Standard Single Room')),
}
# Validation exhaustive du propriétaire (16/12/2026), écrite ici indépendamment des données
ALL14 = {'climheat', 'vent', 'wifi', 'safe', 'kettle', 'toiletries', 'towels', 'hair', 'linen', 'windows', 'smoke', 'nosmoke'}
CEIL = {'suite-ambre': 6, 'suite-emeraude': 6, 'suite-rubis': 6, 'suite-turquoise': 6, 'suite-moulay-driss': 6, 'suite-lalla-meriem': 6,
        'suite-diamant': 6, 'suite-saphir': 4, 'suite-dahlia': 4, 'suite-grenat': 4, 'chambre-grenadine': 4,
        'suite-junior-violette': 2.5, 'chambre-lilas': 2.5, 'chambre-lotus': 2.5}
CEIL_FR = {6: 'auteur sous plafond de six mètres', 4: 'auteur sous plafond de quatre mètres', 2.5: 'auteur sous plafond de 2,5 mètres'}
NO_PATIO = {'suite-saphir', 'suite-dahlia', 'suite-grenat', 'chambre-grenadine'}
NO_DESK = {'suite-junior-violette', 'chambre-grenadine', 'chambre-lotus', 'chambre-lilas'}
SMALL = {'chambre-grenadine', 'chambre-lotus', 'chambre-lilas'}
PATIO = {'fr': 'patio', 'en': 'patio', 'es': 'patio', 'it': 'patio', 'de': 'patio', 'ar': 'الباحة', 'zh': '庭院', 'ko': '중정', 'ru': 'патио'}
FORBIDDEN = re.compile(r'canapé[- ]?lit|sofa[- ]?bed|sofá[- ]?cama|divano[- ]?letto|schlafsofa|bettsofa|أريكة سرير|سرير أريكة|沙发床|소파 ?베드|диван-кроват|раскладн'
                       r'|réveil\b|alarm clock|despertador|\bsveglia\b|wecker|منبه|闹钟|알람|будильник|\bradio\b|راديو|收音机|라디오|радио\b', re.I)
assert sum(v[0] for v in REF.values()) == 388 and sum(v[1] for v in REF.values()) == 45

texts = {u: visible_text(v[2]) for u, v in real.items()}

# ------------------------------------------------------------------ 1. chambres
probs = []
for l in LANGS:
    for slug in R.ORDER:
        r = R.ROOMS[slug]
        url = ('' if l == 'fr' else f'/{l}') + f"/suites-chambres-1/{r['path']}/"
        if url not in real:
            probs.append(f'page absente {url}')
            continue
        soup = real[url][2]
        h1 = soup.h1.get_text(strip=True) if soup.h1 else ''
        if h1 != N.room_name(l, slug):
            probs.append(f'{url} : h1 « {h1} » ≠ « {N.room_name(l, slug)} »')
        facts = ' '.join(x.get_text(' ', strip=True) for x in soup.select('.rfacts dd')).replace('⁦', '').replace('⁩', '')
        cap = R.UI['p1'][l] if r['people'] == 1 else R.UI['pN'][l].format(n=r['people'])
        if cap not in facts:
            probs.append(f'{url} : capacité « {cap} » absente')
        if not r.get('size'):
            probs.append(f'{slug} : superficie manquante dans les données')
        elif f"{r['size']} m²" not in facts:
            probs.append(f'{url} : superficie {r["size"]} m² absente')
        ld = [json.loads(s.string) for s in soup.find_all('script', type='application/ld+json')]
        room = next((x for x in ld if x.get('@type') == 'HotelRoom'), None)
        if not room:
            probs.append(f'{url} : données structurées HotelRoom absentes')
        elif room.get('floorSize', {}).get('value') != r.get('size') or room.get('occupancy', {}).get('maxValue') != r.get('people'):
            probs.append(f'{url} : HotelRoom incohérent')
        # équipements affichés = données
        shown = [x.get_text(strip=True) for x in soup.select('.ramen li')]
        if shown != [R.AMEN[k][l] for k in r.get('amen', [])]:
            probs.append(f'{url} : équipements affichés ≠ données')
        # lot HotelRunner 10/12/2026 — référentiel validé (cahier §3, §4, §8, §9) vérifié sur le HTML généré
        EXP = REF[slug]
        if (r['size'], r['people']) != EXP[:2]:
            probs.append(f'{slug} : surface/capacité {r["size"]}/{r["people"]} ≠ référentiel {EXP[:2]}')
        am = set(r['amen'])
        if ('bidet' in am) != EXP[2]:
            probs.append(f'{slug} : bidet {"présent" if "bidet" in am else "absent"} ≠ référentiel')
        if (('bath' in am) or ('bath_small' in am)) != (EXP[3] != 'shower') or (('shower' in am) == (EXP[3] != 'shower')):
            probs.append(f'{slug} : baignoire/douche ≠ référentiel')
        if ('bathrobe' in am) != (slug == 'suite-moulay-driss'):
            probs.append(f'{slug} : peignoirs (exclusivement Moulay Driss)')
        want = ALL14 | {'tv32' if slug in ('chambre-lotus', 'chambre-lilas') else 'tv'}
        if not want <= am:
            probs.append(f'{slug} : équipements communs manquants {sorted(want - am)}')
        for key, ok in (('mosquito', slug in NO_PATIO), ('bathwin', slug != 'chambre-lilas'), ('bkspace', slug not in SMALL),
                        ('luggage', slug not in SMALL), ('fridge', slug not in NO_DESK), ('desk', slug not in NO_DESK), ('balcony', slug == 'suite-grenat')):
            if (key in am) != ok:
                probs.append(f'{slug} : {key} ≠ validation du propriétaire')
        dsc = R.ROOMS[slug]['desc'][l]
        if dsc not in soup.get_text(' ', strip=True):
            probs.append(f'{url} : description affichée ≠ données')
        if (PATIO[l] in dsc.lower()) != (slug not in NO_PATIO):
            probs.append(f'{url} : vue sur le patio ≠ validation du propriétaire')
        if r['ceiling'] != CEIL[slug] or CEIL_FR[CEIL[slug]] not in R.ROOMS[slug]['desc']['fr']:
            probs.append(f'{slug} : hauteur sous plafond')
        if not re.search({6: r'six|seis|\bsei\b|sechs|ستة|六|6m|шесть', 4: r'four|quatre|cuatro|quattro|vier|أربعة|四米|4m|четыре метра', 2.5: r'2[.,]5'}[CEIL[slug]], dsc):
            probs.append(f'{url} : hauteur sous plafond absente')
        if room and ([x['name'] for x in room.get('amenityFeature', [])] != shown or room.get('description') != dsc):
            probs.append(f'{url} : JSON-LD (équipements ou description) ≠ page')
        m = FORBIDDEN.search(' '.join(shown) + ' ' + dsc)
        if m:
            probs.append(f'{url} : équipement inexistant mentionné « {m.group(0)} »')
        if 'minibar' in am or 'minibar' in R.AMEN:
            probs.append('minibar présent dans les données')
        # lot du 10/12/2026 (décisions définitives) : téléphone supprimé, serviettes + non-fumeur partout, clim/chauffage groupés
        if 'phone' in am or 'phone' in R.AMEN:
            probs.append(f'{slug} : téléphone présent dans les données')
        if not {'towels', 'nosmoke', 'safe', 'climheat'} <= am or 'ac' in am or 'heat' in am:
            probs.append(f'{slug} : serviettes / non-fumeur / coffre-fort / clim+chauffage groupés incohérents')
        if slug in ('suite-junior-violette', 'chambre-grenadine') and am & {'desk', 'fridge'}:
            probs.append(f'{slug} : bureau ou mini-réfrigérateur présent (déclarés absents)')
        if re.search(r'téléphon|telephone|teléfono|telefono|telefon\b|هاتف|电话|전화|телефон', (' '.join(shown) + ' ' + R.ROOMS[slug]['desc'][l]).lower()):
            probs.append(f'{url} : téléphone mentionné comme équipement')
        if re.search(r'réversible|reversible|reversibile|عكسي|冷暖两用|겸용|реверсив|chauffage inclus|heating included', (' '.join(shown) + ' ' + R.ROOMS[slug]['desc'][l]), re.I):
            probs.append(f'{url} : ancienne formulation clim réversible / chauffage')
        if any(w in (' '.join(shown)).lower() for w in ('emporter', 'cadeau', 'gift', 'take away')):
            probs.append(f'{url} : formulation laissant entendre un cadeau')
        if slug in ('chambre-lotus', 'chambre-lilas') and 'safe' not in am:
            probs.append(f'{slug} : coffre-fort manquant')
        if (R.TAG[r['tag']]['fr'], R.TAG[r['tag']]['en']) != EXP[4]:
            probs.append(f'{slug} : qualificatif commercial ≠ référentiel')
        if R.TAG[r['tag']][l] not in soup.get_text(' ', strip=True):
            probs.append(f'{url} : qualificatif absent de la page')
        hay = ' '.join(shown) + ' ' + re.sub(r'\s+', ' ', soup.find('meta', attrs={'name': 'description'}).get('content', '')) + ' ' + json.dumps(ld, ensure_ascii=False)
        body_txt = soup.get_text(' ', strip=True).lower()
        if not EXP[2] and any(b.lower() in (' '.join(shown) + ' ' + R.ROOMS[slug]['desc'][l]).lower() for b in {R.AMEN['bidet'][l], 'bidet'}):
            probs.append(f'{url} : bidet mentionné alors qu\'absent')
        if slug != 'suite-moulay-driss' and any(w in (' '.join(shown) + ' ' + R.ROOMS[slug]['desc'][l]).lower() for w in ('peignoir', 'bathrobe', 'albornoz', 'accappatoi', 'bademant', 'bademäntel', 'أرواب', '浴袍', '가운', 'халат')):
            probs.append(f'{url} : peignoirs mentionnés hors Moulay Driss')
        if re.search(r'mini-?bar|ميني بار|迷你吧|미니바|мини-бар', hay + body_txt, re.I):
            probs.append(f'{url} : minibar mentionné')
        if slug in ('chambre-lotus', 'chambre-lilas'):
            if soup.select_one('.rside a[href*="hotelrunner"], .rside a.btn.hot[target]'):
                probs.append(f'{url} : CTA de réservation directe sur une chambre sur demande')
            cta = soup.select_one('.rside a.cta-contact')
            if not cta or cta.get_text(strip=True) != R.UI['contact'][l] or 'msg=' not in cta['href']:
                probs.append(f'{url} : CTA « Nous contacter » absent')
            if R.UI['onreq'][l] not in soup.get_text(' ', strip=True):
                probs.append(f'{url} : mention « sur demande » absente')
            if room and (room.get('offers') or 'Offer' in json.dumps(room)):
                probs.append(f'{url} : Offer dans les données structurées')
        else:
            if not soup.select_one('.rside a.btn.hot[target]'):
                probs.append(f'{url} : bouton de réservation absent')
        if slug in ('suite-grenat', 'chambre-grenadine'):
            if '37' not in R.COMBO_GRENAT_GRENADINE[l] or '47' in R.COMBO_GRENAT_GRENADINE[l]:
                probs.append(f'{url} : combo ≠ 37 m²')
            box = soup.select_one('.rcombo-box .rcombo')
            if not box or '37' not in box.get_text():
                probs.append(f'{url} : encart combiné 37 m² absent')
        if slug == 'suite-moulay-driss' and 'La plus spacieuse des suites du Grand Alcazar' not in R.ROOMS[slug]['desc']['fr']:
            probs.append('Moulay Driss : mention « la plus spacieuse » absente')
        if re.search(r'\b(47|45) ?m', R.ROOMS[slug]['desc'][l]):
            probs.append(f'{url} : surface obsolète dans la description')
    grid = ('' if l == 'fr' else f'/{l}') + '/suites-chambres-1/'
    n = len(real[grid][2].select('.rgrid .rcard')) if grid in real else 0
    if n != len(R.ORDER):
        probs.append(f'{grid} : {n} cartes au lieu de {len(R.ORDER)}')
check('14 chambres × 9 langues : pages, noms, capacités, superficies', probs)

# ------------------------------------------------------------------ 2. liens et ressources
probs, slashless = [], []


def target_exists(path):
    path = unquote(path)
    f = os.path.join(OUT, path.lstrip('/'))
    if path.endswith('/'):
        return os.path.isfile(os.path.join(f, 'index.html'))
    return os.path.isfile(f)


for url, (_, text, soup) in pages.items():
    refs = []
    for tag in soup.find_all(True):
        for a in ('href', 'src', 'poster', 'data-slides', 'data-src', 'data-lg', 'action'):
            if tag.get(a):
                refs.append((a, tag[a]))
        for a in ('srcset', 'imagesrcset'):
            if tag.get(a):
                refs += [(a, p.strip().split()[0]) for p in tag[a].split(',') if p.strip()]
    refs += [('css', m) for m in re.findall(r"url\(['\"]?(/[^)'\"]+)", text)]
    for a, v in refs:
        p = urlparse(v)
        if p.netloc and p.netloc != 'www.legrandalcazar.com' or p.scheme in ('mailto', 'tel', 'data') or not p.path:
            continue
        if not p.path.startswith('/') or p.path.startswith('/api/'):
            continue
        if not target_exists(p.path):
            if target_exists(p.path + '/'):
                slashless.append(f'{url} → {v}')
            else:
                probs.append(f'{url} → {v}')
for f in ('css/style.css',):
    for m in re.findall(r"url\(['\"]?(?!data:)([^)'\"]+)", read(os.path.join(OUT, f))):
        p = os.path.normpath(os.path.join(OUT, 'css', m.split('?')[0])) if not m.startswith('/') else os.path.join(OUT, m.lstrip('/'))
        if not os.path.isfile(p):
            probs.append(f'{f} → {m}')
check('liens internes et ressources existants', probs)
check('adresses internes avec barre oblique finale', slashless)

# ------------------------------------------------------------------ 3. canonical / hreflang / titres
probs, alt_probs, meta_probs = [], [], []
titles = collections.defaultdict(list)
for url, (_, text, soup) in real.items():
    can = soup.find('link', rel='canonical')
    if not indexable(soup) and not can:
        continue
    if not can or can['href'] != C.SITE + url:
        probs.append(f'{url} : canonical {can and can["href"]}')
    alts = {x['hreflang']: x['href'] for x in soup.find_all('link', rel='alternate') if x.get('hreflang')}
    if set(alts) != set(LANGS) | {'x-default'}:
        alt_probs.append(f'{url} : alternates {sorted(alts)}')
    for h, href in alts.items():
        t = href.replace(C.SITE, '')
        if t not in real:
            alt_probs.append(f'{url} : alternate {h} vers page absente {t}')
            continue
        back = {x['href'] for x in real[t][2].find_all('link', rel='alternate')}
        if C.SITE + url not in back:
            alt_probs.append(f'{url} : pas de réciprocité depuis {t}')
    h1 = soup.find_all('h1')
    if len(h1) != 1:
        meta_probs.append(f'{url} : {len(h1)} h1')
    d = soup.find('meta', attrs={'name': 'description'})
    if not d or len(d.get('content', '')) < (12 if lang_of(url) in ('zh', 'ko') else 30):
        meta_probs.append(f'{url} : méta-description absente')
    if indexable(soup):
        titles[(lang_of(url), soup.title.get_text())].append(url)
meta_probs += [f'titre en double « {k[1]} » : {v}' for k, v in titles.items() if len(v) > 1]
check('canonical', probs)
check('hreflang réciproques + x-default', alt_probs)
check('un seul h1, titre unique, description', meta_probs)

# ------------------------------------------------------------------ 4. données structurées
probs = []
for url, (_, text, soup) in real.items():
    for s in soup.find_all('script', type='application/ld+json'):
        try:
            json.loads(s.string)
        except Exception as e:  # noqa: BLE001
            probs.append(f'{url} : JSON-LD invalide ({e})')
for l in LANGS:
    home, resto = N.path(l), N.path(l, 'restaurant')
    for url, typ in ((home, 'Hotel'), (resto, 'Restaurant')):
        types = [json.loads(s.string).get('@type') for s in real[url][2].find_all('script', type='application/ld+json')]
        if typ not in types:
            probs.append(f'{url} : {typ} absent')
    ld = {json.loads(s.string).get('@type'): json.loads(s.string) for s in real[home][2].find_all('script', type='application/ld+json')}
    h = ld.get('Hotel', {})
    if (h.get('numberOfRooms'), h.get('checkinTime'), h.get('checkoutTime'), h.get('url')) != (len(R.ORDER), f'{C.CHECKIN:02d}:00', f'{C.CHECKOUT:02d}:00', C.SITE + home):
        probs.append(f'{home} : Hotel incohérent')
for url, (_, text, soup) in real.items():
    for s in soup.find_all('script', type='application/ld+json'):
        if re.search(r'"(aggregateRating|starRating|review)"', s.string) or ('HotelRoom' in s.string and '"offers"' in s.string):
            probs.append(f'{url} : balisage non confirmé (notes, étoiles ou prix de chambre)')
        if 'BreadcrumbList' in s.string and re.search(r'/suites-chambres-1/[^/]+', url) and len(json.loads(s.string)['itemListElement']) != 3:
            probs.append(f'{url} : fil d’Ariane des fiches incomplet')
check('données structurées', probs)

# ------------------------------------------------------------------ 5. pages obsolètes, désert, résidus
OLD = re.compile(r'/(book-online|services|compte|covid-19|suites-chambres|f(è|e)s-gourmet|service-page)(/|$)')
probs = [u for u in pages if OLD.search(u)]
probs += [f'{u} : lien obsolète' for u, (_, t, _s) in pages.items()
          if re.search(r'href="[^"]*/(book-online|services|compte)(/|"|\?)', t)]
for token in ('⟦', '__bkL', '__lbL', 'fonts.googleapis', 'fonts.gstatic', 'aid=356980'):
    probs += [f'{u} : « {token} »' for u, (_, t, _s) in pages.items() if token in t]
check('anciennes pages, anciens scripts et jetons absents', probs)

probs = []
desert_pages = [u for u in pages if 'circuit-desert' in u]
SHOW_DESERT = PREVIEW or os.getenv('LGA_RECETTE_DUNES') == '1'
if SHOW_DESERT:
    if len(desert_pages) != len(LANGS):
        probs.append(f'prévisualisation : {len(desert_pages)} pages circuit au lieu de {len(LANGS)}')
else:
    probs += [f'page publiée : {u}' for u in desert_pages]
    probs += [f'{u} : lien vers le circuit' for u, (_, t, _s) in pages.items() if 'circuit-desert' in t]
    price = {k: C.VALUES[k] for k in C.VALUES if k.startswith('desert.')}
    other = {v for k, v in C.VALUES.items() if not k.startswith('desert.')}
    words = (r'circuit désert|circuit du désert|desert circuit|desert tour|circuito del desierto|circuito desierto|tour del deserto|'
             r'Wüstentour|جولة الصحراء|沙漠之旅|사막 투어|[Пп]устынн\w+ тур')
    for u, t in texts.items():
        for m in re.finditer(words, t, re.I):
            probs.append(f'{u} : proposition commerciale « {m.group(0)} »')
        for v in set(price.values()) - other:
            if re.search(r'(?<!\d)%d(?!\d)' % v, re.sub(r'(\d)[ ., ](?=\d{3})', r'\1', t)):
                probs.append(f'{u} : tarif du circuit {v}')
check('circuit désert ' + ('présent en recette' if SHOW_DESERT else 'absent de la production'), probs)

# ------------------------------------------------------------------ 6. CGV : renvois et numérotation
probs = []
REF = {'fr': r'articles?\s+(\d+)(?:\s+(?:et|à)\s+(\d+))?', 'en': r'[Aa]rticles?\s+(\d+)(?:\s+(?:and|to)\s+(\d+))?',
       'es': r'artículos?\s+(\d+)(?:\s+(?:y|a)\s+(\d+))?', 'it': r'articol[oi]\s+(\d+)(?:\s*(?:e|-)\s*(\d+))?',
       'de': r'Artikeln?\s+(\d+)(?:\s+(?:und|bis)\s+(\d+))?', 'ar': r'(?:المادة|المادتين|المواد)\s+(\d+)(?:\s*(?:و|إلى)\s*(\d+))?',
       'zh': r'第\s*(\d+)\s*(?:条)?(?:(?:及第|至)\s*(\d+))?\s*条?', 'ko': r'제\s*(\d+)\s*조(?:\s*(?:및|~)\s*제?\s*(\d+)\s*조)?',
       'ru': r'стать[ьяеи]х?\s+(\d+)(?:\s*(?:и|–)\s*(\d+))?'}
for l in LANGS:
    url = N.path(l, 'conditions-generales-de-vente')
    soup = real[url][2]
    nums = []
    for h in soup.select('.legal-art h3'):
        m = re.search(r'\d+', h.get_text())
        if m:
            nums.append(int(m.group()))
    if nums != list(range(1, len(nums) + 1)):
        probs.append(f'{url} : numérotation discontinue {nums}')
    expected = 44 if SHOW_DESERT else 43
    if len(nums) != expected:
        probs.append(f'{url} : {len(nums)} articles au lieu de {expected}')
    for m in re.finditer(REF[l], texts[url]):
        for g in m.groups():
            if g and int(g) not in nums:
                probs.append(f'{url} : renvoi à l’article absent {g} ({m.group(0)})')
check('CGV : numérotation continue, aucun renvoi vers un article absent', probs)

# ------------------------------------------------------------------ 7. prix
SEP = r'(?:\d{1,3}(?:[ .,  ]\d{3})+|\d+)'
CUR = r'(?:MAD|DH|درهم|迪拉姆)'
allowed = set(C.VALUES.values())
probs = []
for u, t in texts.items():
    if u.endswith('/mentions-legales/'):
        continue  # capital social des sociétés éditrice et hébergeuse : mentions légales, pas des tarifs
    for m in re.finditer(rf'(?<![\d])({SEP})\s*{CUR}|{CUR}\s*({SEP})', t):
        v = int(re.sub(r'\D', '', m.group(1) or m.group(2)))
        if v not in allowed:
            probs.append(f'{u} : montant inconnu {v} (« {t[max(0, m.start() - 40):m.end() + 10]} »)')
check('tous les montants en dirhams proviennent de commercial.py', probs)

probs = []
digits = lambda s: re.sub(r'(\d)[ .,  ](?=\d{3}(?!\d))', r'\1', s)
EXPECT = {
    'restaurant': ['resto.discovery', 'resto.table'],
    'experiences': ['exp.medina_half', 'exp.medina_full', 'exp.ramparts', 'exp.cooking', 'exp.zellige', 'exp.volubilis', 'exp.atlas', 'exp.chefchaouen'],
    'bien-etre': ['well.ritual', 'well.ritual_direct', 'well.hammam', 'well.m30', 'well.m60', 'well.m30_direct', 'well.m60_direct', 'well.hammam_direct', 'well.brushing'],
    '': ['well.ritual', 'well.ritual_direct', 'well.hammam', 'well.m30', 'well.m60', 'exp.medina_half', 'exp.medina_full', 'exp.ramparts', 'exp.cooking', 'exp.zellige', 'resto.table'],
}
for l in LANGS:
    for slug, keys in EXPECT.items():
        url = N.path(l, slug)
        t = digits(texts[url])
        for k in keys:
            if not re.search(r'(?<!\d)%d(?!\d)' % C.VALUES[k], t):
                probs.append(f'{url} : prix {k} = {C.VALUES[k]} absent')
check('prix attendus présents (accueil, restaurant, bien-être, expériences)', probs)

probs = [f'{k} : tarif courant {C.VALUES[k]} ≠ CGV {C.CGV_VERSION} ({v}) — ajouter une version dans CGV_VERSIONS'
         for k, v in C.CGV_VERSIONS[C.CGV_VERSION].items() if C.VALUES.get(k) != v]
check('tarifs courants conformes à la version de CGV publiée', probs)

# ------------------------------------------------------------------ 8. durées et horaires
probs = []
for l in LANGS:
    for slug, items in (('', ('exp.medina_half', 'exp.medina_full', 'exp.ramparts', 'exp.cooking', 'exp.zellige')),
                        ('experiences', ('exp.medina_half', 'exp.medina_full', 'exp.ramparts', 'exp.cooking', 'exp.zellige'))):
        url = N.path(l, slug)
        for k in items:
            if C.hours(l, k) not in real[url][2].get_text() and re.sub(r'\s+', ' ', C.hours(l, k).replace(' ', ' ')) not in texts[url]:
                probs.append(f'{url} : durée « {C.hours(l, k)} » absente')
    url = N.path(l, 'suites-chambres-1') + R.ROOMS[R.ORDER[0]]['path'] + '/'
    times = ' '.join(x.get_text(' ') for x in real[url][2].select('.rtimes'))
    for h in (C.CHECKIN, C.CHECKOUT):
        if f'{h}:00' not in times and f'{h}h' not in times and f'{(h - 1) % 12 + 1}:00' not in times:
            probs.append(f'{url} : heure {h} absente des horaires d’arrivée/départ')
    ld = next(json.loads(s.string) for s in real[N.path(l, 'restaurant')][2].find_all('script', type='application/ld+json')
              if '"Restaurant"' in s.string)
    spec = ld['openingHoursSpecification'][0]
    if (spec['opens'], spec['closes']) != ('07:00', '00:00'):
        probs.append(f'{l} : horaires restaurant {spec}')
check('durées et horaires', probs)

# ------------------------------------------------------------------ 9. offres, privilèges, formulaires
probs = []
for l in LANGS:
    off = N.path(l, 'offres-et-sejours')
    n = len(real[off][2].select('.offer-card'))
    if n != 4:
        probs.append(f'{off} : {n} offres')
    for a in real[off][2].select('.offer-cta a.ghost'):
        q = parse_qs(urlparse(a['href']).query)
        if q.get('cat') != ['offre']:
            probs.append(f'{off} : bouton sans catégorie « offre »')
    home = N.path(l)
    n = len(real[home][2].select('.pv-grid .pv-card'))
    if n != 9:
        probs.append(f'{home} : {n} privilèges au lieu de 9')
    svc = [x['data-id'] for x in real[home][2].select('button.bk')]
    ref = [x['id'] for grp in N.services('fr') for x in grp]
    if svc != ref:
        probs.append(f'{home} : cartes de prestations {svc}')
    ct = N.path(l, 'contact')
    values = [o.get('value') for o in real[ct][2].select('select[name=categorie] option') if o.get('value')]
    if values != [c for c, _ in U.CATEGORIES]:
        probs.append(f'{ct} : catégories {values}')
    for f in real[ct][2].select('form.cform input:not([type=hidden]):not(.hp), form.cform select, form.cform textarea'):
        if not real[ct][2].find('label', attrs={'for': f.get('id')}):
            probs.append(f'{ct} : champ sans libellé {f.get("name")}')
    if real[ct][2].find('iframe'):
        probs.append(f'{ct} : carte chargée sans action du visiteur')
php = read(os.path.join(OUT, 'api', 'contact.php'))
probs += [f'catégorie « {c} » inconnue de contact.php' for c, _ in U.CATEGORIES if f"'{c}' =>" not in php]
check('4 offres, 9 privilèges, prestations, catégories et libellés', probs)

# ------------------------------------------------------------------ 10. traductions résiduelles ciblées
probs = []
FRENCH = ['Vérifier les disponibilités', 'Réserver votre', 'Réservez votre', 'À partir de', 'Voir la galerie', 'Nos Services',
          'Envoyer', 'Saisissez', 'Nous contacter', 'Chambres et suites']
for u, t in texts.items():
    l = lang_of(u)
    if l == 'fr':
        continue
    for w in FRENCH:
        if w in t:
            probs.append(f'{u} : français « {w} »')
BAD = {'zh': ['费斯'], 'ko': ['페즈'], 'ru': ['побег'], 'ar': ['هروب']}
for u, t in texts.items():
    for w in BAD.get(lang_of(u), []):
        if w in t:
            probs.append(f'{u} : terme à corriger « {w} » ×{t.count(w)}')
KEEP_FES = r'Saveurs de Fès|Batha, Fès|Fès, 30110|Tourisme à Fès|Fès – Médina|Fès-Saïs'
for u, t in texts.items():
    if lang_of(u) in ('en', 'es'):
        for m in re.finditer(r'.{0,30}\bFès\b.{0,20}', re.sub(KEEP_FES, '', t)):
            probs.append(f'{u} : « Fez » attendu : {m.group(0)}')
for w in ('لو غران', '勒格朗', '르 그랑', 'Ле Гран'):
    probs += [f'{u} : marque translittérée « {w} »' for u, t in texts.items() if w in t]
captions = {l: [(x.get('data-t', ''), x.get('data-d', '')) for x in real[N.path(l, 'galerie')][2].select('a.gi[data-cat=suites]')] for l in LANGS}
en_desc = {d for _, d in captions['en'] if d}
for l in LANGS:
    if not captions[l]:
        probs.append(f'galerie {l} : aucune légende')
    if l != 'en':
        probs += [f'galerie {l} : légende restée en anglais « {d} »' for _, d in captions[l] if d in en_desc]
    probs += [f'galerie {l} : catégorie inexistante « {t} »' for t, _ in captions[l] if 'Premium' in t]
check('traductions résiduelles ciblées et marque', probs)

# ------------------------------------------------------------------ 10 bis. services généraux (référentiel §4 V9)
probs = []
import json as _json
for u, v in real.items():
    l = lang_of(u)
    if u.rstrip('/').endswith('/contact') or u in ('/contact/', '/contact'):
        if len(v[2].select('section.cserv p')) != 7:
            probs.append(f'{u} : bloc « services et informations pratiques » incomplet')
        if re.search(r'mobilité réduite|reduced mobility|movilidad reducida|mobilità ridotta|eingeschränkter Mobilität|محدودي الحركة|行动不便|거동이 불편|ограниченной подвижностью', v[1]):
            probs.append(f'{u} : accessibilité PMR présentée comme générale')
    if l == 'zh' and '土耳其' in v[1]:
        probs.append(f'{u} : hammam présenté comme turc')
    for blk in v[2].find_all('script', type='application/ld+json'):
        try:
            d = _json.loads(blk.string or '')
        except ValueError:
            continue
        for x in (d if isinstance(d, list) else [d]):
            if x.get('@type') == 'Hotel':
                if x.get('petsAllowed') is not False:
                    probs.append(f'{u} : Hotel sans petsAllowed=false')
                for a in x.get('amenityFeature', []):
                    if re.search(r'24|piscine|swimming|parking|bar\\b|ascenseur|elevator', a['name'], re.I):
                        probs.append(f'{u} : amenityFeature non confirmé « {a["name"]} »')
check('services généraux : bloc Contact (7 rubriques × 9 langues), PMR non générale, hammam marocain, JSON-LD Hotel', probs)

# ------------------------------------------------------------------ 10 ter. recherche de disponibilités (moteur HotelRunner BV3)
probs = []
import avail_data as _AV
for l in LANGS:
    base = os.path.join(OUT, '' if l == 'fr' else l)
    loc = _AV.ENGINE_LOCALE[l]
    pages = {'home': 'index.html', 'suites': 'suites-chambres-1/index.html', 'room': 'suites-chambres-1/suite-grenat/index.html',
             'lotus': 'suites-chambres-1/chambre/lotus/index.html', 'lilas': 'suites-chambres-1/chambre/lilas/index.html'}
    for k, rel in pages.items():
        f = os.path.join(base, rel)
        if not os.path.exists(f):
            if k in ('lotus', 'lilas'): continue
            probs.append(f'{l}/{k} : page absente'); continue
        h = read(f)
        n = h.count('class="avail-band')
        if h.count('id="av-modal"') != 1: probs.append(f'{l}/{k} : fenêtre de réservation absente ou en double')
        if k in ('lotus', 'lilas'):
            if n: probs.append(f'{l}/{k} : formulaire intégré présent sur une chambre « sur demande »')
            continue
        if n != 1: probs.append(f'{l}/{k} : {n} formulaire(s) intégré(s) au lieu de 1')
        if f'data-locale="{loc}"' not in h: probs.append(f'{l}/{k} : code de langue moteur incorrect')
        if 'form action' in h.split('data-avail', 1)[-1][:3000].lower(): probs.append(f'{l}/{k} : action de formulaire inter-domaine')
    h = read(os.path.join(base, 'index.html'))
    for m in re.findall(r'href="(https://le-grand-alcazar-riad\.hotelrunner\.com/bv3/search[^"]*)"', h):
        if f'?locale={loc}' not in m: probs.append(f'{l} : lien moteur sans locale ({m})')
check('recherche de disponibilités : formulaire (accueil, Suites, fiches réservables, pas Lotus/Lilas), locale moteur sur les 9 langues', probs)

# ------------------------------------------------------------------ 11. sitemap, robots, données serveur
probs = []
sm = os.path.join(OUT, 'sitemap.xml')
robots = read(os.path.join(OUT, 'robots.txt'))
if PREVIEW:
    if os.path.exists(sm):
        probs.append('sitemap présent en prévisualisation')
    if 'Disallow: /' not in robots:
        probs.append('robots.txt de prévisualisation non bloquant')
    probs += [f'{u} : indexable en prévisualisation' for u, v in real.items() if indexable(v[2])]
else:
    locs = re.findall(r'<loc>([^<]+)</loc>', read(sm))
    expected = {C.SITE + u for u, v in real.items() if indexable(v[2])}
    probs += [f'absent du sitemap : {u}' for u in sorted(expected - set(locs))]
    probs += [f'en trop dans le sitemap : {u}' for u in sorted(set(locs) - expected)]
    if f'Sitemap: {C.SITE}/sitemap.xml' not in robots:
        probs.append('robots.txt sans ligne Sitemap')
for root, _, files in os.walk(OUT):
    probs += [f'données ou secret dans le dossier public : {os.path.relpath(os.path.join(root, f), OUT)}'
              for f in files if f.endswith(('.csv', '.env', '.sql', '.sqlite')) or f == 'lga-config.php']
check('sitemap, robots et dossier public', probs)

# ------------------------------------------------------------------ 12. images
probs, sizes = [], {}


def img_size(path):
    if path not in sizes:
        f = os.path.join(OUT, unquote(urlparse(path).path).lstrip('/'))
        try:
            with Image.open(f) as im:
                sizes[path] = im.size
        except Exception:
            sizes[path] = None
    return sizes[path]


for url, (_, _t, soup) in real.items():
    for img in soup.find_all('img', src=True):
        src = img['src']
        if not src.startswith('/') or src.endswith('.svg'):
            continue
        real_size = img_size(src)
        if not img.get('width') or not img.get('height'):
            probs.append(f'{url} : dimensions absentes {src}')
        elif real_size and abs(real_size[0] / real_size[1] - int(img['width']) / int(img['height'])) > 0.02 * real_size[0] / real_size[1]:
            probs.append(f'{url} : proportions déclarées fausses {src}')
        if img.get('fetchpriority') == 'high' and img.get('loading') == 'lazy':
            probs.append(f'{url} : image prioritaire en chargement différé {src}')
    for d in ('chambre-grenadine', 'suite-diamant', 'suite-emeraude', 'suite-moulay-driss'):
        if f'rooms/{d}/3.' in _t:
            probs.append(f'{url} : photo en double encore affichée ({d}/3.jpg)')
check('images : dimensions réelles, priorités et doublons', probs)

# ------------------------------------------------------------------ bilan
failed = 0
for name, probs in results:
    print(('OK    ' if not probs else 'ÉCHEC ') + name + ('' if not probs else f' ({len(probs)})'))
    for p in probs[:int(os.environ.get('LGA_TEST_MAX', '8'))]:
        print('      -', p)
    failed += bool(probs)
print(f'\n{len(results) - failed}/{len(results)} contrôles réussis — {len(real)} pages ({"prévisualisation" if PREVIEW else "production"})')
sys.exit(1 if failed else 0)
