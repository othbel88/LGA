#!/usr/bin/env python3
"""Génère le site v5 du Riad Le Grand Alcazar à partir de la réplique v4.7.
Usage: build.py <dossier_source_v4.7> <dossier_sortie>
Les textes et médias sont repris tels quels depuis les pages sources ;
seuls l'habillage (en-tête, pied de page, structure, CSS/JS) et la page d'accueil changent."""
import sys, os, re, json, shutil, glob, html as H
from functools import lru_cache
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rooms_data as R
from rooms_data import _t
import privileges_data as PV
import restaurant_data as RD
import wellbeing_data as WB
import experiences_data as ED
import desert_data as DS
import offers_data as OD
import founders_data as FD
import reviews_data as RV
import legal_data as LD
import cgv_data as CD
import privacy_data as PRV
import cookies_data as CKD
import respimg

SRC, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
BUILD = os.path.dirname(os.path.abspath(__file__))
VER = '500'
# build de prévisualisation (recette v6) : LGA_PREVIEW=1 ajoute noindex partout + robots.txt
# bloquant + bandeau visuel « RECETTE » dans l'en-tête — jamais activé pour le build de
# production normal (LGA_PREVIEW absent par défaut).
PREVIEW = os.environ.get('LGA_PREVIEW') == '1'
# Circuit désert (cahier §5) : page + CTA commerciaux visibles en prévisualisation (validation
# éditoriale, LGA_PREVIEW=1) mais exclus d'un build de production tant que ce commutateur n'est
# pas explicitement passé à True par Othmane (validation commerciale distincte de la validation
# éditoriale — noindex/robots.txt ne sont pas un contrôle d'accès, cf. clôture du lot v8). Ne
# JAMAIS activer sans instruction explicite d'Othmane dans ce sens.
DESERT_CIRCUIT_PUBLISHED = False
HOT = 'https://le-grand-alcazar-riad.hotelrunner.com/bv3/search'
WA = 'https://wa.me/212662460760'
LANGS = ['fr', 'en', 'es', 'it', 'de', 'ar', 'zh', 'ko', 'ru']
NATIVE = {'fr': 'Français', 'en': 'English', 'es': 'Español', 'it': 'Italiano', 'de': 'Deutsch',
          'ar': 'العربية', 'zh': '中文', 'ko': '한국어', 'ru': 'Русский'}
FLAG = {'fr': 'FRA', 'en': 'USA', 'es': 'ESP', 'it': 'ITA', 'de': 'DEU', 'ar': 'SAU', 'zh': 'CHN', 'ko': 'KOR', 'ru': 'RUS'}
SLUGS = ['notre-histoire', 'suites-chambres-1', 'restaurant', 'services', 'commentaires-et-distinctions', 'contact',
         'book-online']
# images de bandeau (déjà présentes dans le site) pour les pages principales
BAND = {
    'histoire': '/assets/media/a0420c_d2fc2f46d8ed46af9432c61e78a296ba_mv2.jpg',
    'suites': '/assets/media/a0420c_8151b30e980a4f7799deabba3e7d8624_mv2.jpg',
    'restaurant': '/assets/media/bo-table.jpg',
    'book-online': '/assets/media/bo-tour.jpg',
}
RESP_URL_PREFIX = '/assets/media/_resp/'

def responsive_band(bg_img):
    """Correctif LCP mobile (25/11/2026, cf. NOTE-POUR-AUDITEUR.md) : le bandeau de page
    (--bg, background-image plein format) pesait jusqu'à 338 Ko et se chargeait en même
    temps que les 14 vignettes de la grille des chambres sur mobile, saturant la bande
    passante simulée — même avec fetchpriority=high. On sert désormais une variante bien
    plus légère sur mobile (≤960px, q68) et une variante desktop recompressée (≤1920px,
    q74), chacune préchargée seulement pour la largeur d'écran concernée (media sur le
    <link rel=preload>), avec bascule CSS équivalente via --bg/--bg-m (cf. style.css).
    Retourne (style_attr, preload_links_html). Retombe silencieusement sur le fichier
    d'origine si la source est introuvable (ne casse jamais le build)."""
    disk = os.path.join(SRC, bg_img.lstrip('/'))
    if not os.path.isfile(disk):
        return f' style="--bg:url({bg_img})"', f'<link rel="preload" as="image" href="{bg_img}" fetchpriority="high">'
    v = respimg.band_variants(disk)
    mobile_url = RESP_URL_PREFIX + os.path.basename(v['mobile'])
    desktop_url = RESP_URL_PREFIX + os.path.basename(v['desktop'])
    style = f' style="--bg:url({desktop_url});--bg-m:url({mobile_url})"'
    preload = (f'<link rel="preload" as="image" href="{mobile_url}" fetchpriority="high" media="(max-width:700px)">'
               f'<link rel="preload" as="image" href="{desktop_url}" fetchpriority="high" media="(min-width:701px)">')
    return style, preload
ICON_SVG = {
    'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.5 3.5A11.8 11.8 0 0 0 12 0C5.4 0 .1 5.3.1 11.9c0 2.1.6 4.2 1.6 6L0 24l6.300-1.700a11.900 11.900 0 0 0 5.700 1.500c6.600 0 11.900-5.300 11.900-11.900 0-3.200-1.200-6.200-3.400-8.400zM12 21.800a9.900 9.900 0 0 1-5-1.400l-.4-.2-3.700 1 1-3.600-.2-.4a9.900 9.900 0 0 1-1.500-5.300C2.200 6.400 6.600 2 12 2c2.600 0 5.100 1 6.900 2.900a9.800 9.800 0 0 1 2.900 7c0 5.400-4.400 9.900-9.800 9.900zm5.400-7.400c-.3-.1-1.800-.9-2.100-1s-.5-.1-.7.100-.8 1-1 1.200-.4.200-.7.100a8 8 0 0 1-4-3.500c-.3-.5.300-.5.900-1.600.1-.2 0-.4 0-.5l-1-2.300c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.100-.8.400s-1 1-1 2.500 1.100 2.900 1.200 3.100c.1.200 2.100 3.200 5.100 4.500 1.900.8 2.600.9 3.500.7.600-.1 1.800-.7 2-1.400s.3-1.300.2-1.400-.3-.2-.6-.3z"/></svg>',
    'chev': '<svg viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M1 3l4 4 4-4"/></svg>',
}
ICON_SVG.update(PV.PRIV_ICON_SVG)  # icônes des Privilèges Alcazar (cahier §8)

# ============================================================================
# PRIVILÈGES ALCAZAR — composants centralisés (cahier des charges « LE GRAND
# ALCAZAR — INTÉGRATION DES PRIVILÈGES DE RÉSERVATION DIRECTE », nov. 2026).
# Toutes les fonctions ci-dessous sont appelées depuis home_main(), build_page()
# (catalogue suites), build_room_page(), build_offers_page(), build_extra_page()
# (bien-être) et footer() — un seul point de vérité, jamais de texte dupliqué à
# la main sur les 126 fiches multilingues (cahier §12, §21).
# ============================================================================

def _priv_wa_href(l):
    import urllib.parse
    msg = PV.WA_MESSAGE.get(l, PV.WA_MESSAGE['fr'])
    return f'{WA}?text={urllib.parse.quote(msg)}'

def _priv_ic(key):
    return f'<span class="pv-ic">{ICON_SVG[key]}</span>'

def priv_banner_html(l, U):
    """Cahier §9 — bandeau compact page d'accueil, sous la bannière principale."""
    items = ''.join(f'<div class="pv-b-item">{_priv_ic(it["icon"])}<span>{H.escape(it["text"][l])}</span></div>' for it in PV.BANNER_ITEMS)
    title = H.escape(PV.BANNER_TITLE[l])
    link = H.escape(PV.LINK_DISCOVER_ALL[l])
    return (f'<section class="pv-banner" id="privileges-banner"><div class="in pv-banner-in rv">'
            f'<h2>{title}</h2><div class="pv-b-items">{items}</div>'
            f'<a class="link arrow" href="#alcazar-privileges">{link}</a></div></section>')

def priv_full_section_html(l, U):
    """Cahier §10 (section éditoriale complète) + §6/§17 (conditions, accessibles en un seul
    endroit centralisé plutôt que dupliquées sur chaque page qui mentionne la garantie)."""
    surtitle = H.escape(PV.SURTITLE[l]); title = H.escape(PV.TITLE[l])
    intro_html = ''.join(f'<p>{H.escape(p)}</p>' for p in PV.INTRO[l].split('\n\n'))
    # 30/11/2026 : descriptions raccourcies sur l'accueil uniquement (lisibilité/équilibre de la
    # grille) — le texte complet reste affiché sur Offres & Séjours (priv_offers_block_html, desc).
    cards = ''.join(
        f'<div class="pv-card">{_priv_ic(b["icon"])}<h3>{H.escape(b["title"][l])}</h3><p>{H.escape(b["desc_short"][l])}</p></div>'
        for b in PV.BENEFITS)
    cta1 = H.escape(PV.CTA_PRIMARY[l]); cta2 = H.escape(PV.CTA_SECONDARY[l])
    guarantee_bullets = ''.join(f'<li>{H.escape(x[l])}</li>' for x in PV.GUARANTEE_BULLETS)
    terms_bullets = ''.join(f'<li>{H.escape(x[l])}</li>' for x in PV.TERMS_BULLETS)
    wa_href = _priv_wa_href(l)
    wa_cta = H.escape(PV.WA_CTA[l])
    guarantee = (f'<details class="pv-details" id="alcazar-guarantee"><summary>{H.escape(PV.GUARANTEE_TITLE[l])}</summary>'
                 f'<p>{H.escape(PV.GUARANTEE_INTRO[l])}</p><p>{H.escape(PV.GUARANTEE_LEAD[l])}</p><ul>{guarantee_bullets}</ul>'
                 f'<p>{H.escape(PV.GUARANTEE_EXCLUSIONS[l])}</p><p>{H.escape(PV.GUARANTEE_VERIFICATION[l])}</p>'
                 f'<p>{H.escape(PV.GUARANTEE_NOTE[l])}</p>'
                 f'<p>{H.escape(PV.GUARANTEE_CLOSING[l])}</p>'
                 f'<a class="btn ghost" href="{wa_href}" target="_blank" rel="noopener">{wa_cta}</a></details>')
    terms = (f'<details class="pv-details" id="alcazar-terms"><summary>{H.escape(PV.TERMS_TITLE[l])}</summary>'
             f'<ul>{terms_bullets}</ul></details>')
    return (f'<section class="sec sand" id="alcazar-privileges"><div class="in">'
            f'<div class="sec-head c rv"><i class="orn c"></i><p class="eyebrow">{surtitle}</p><h2>{title}</h2>{intro_html}</div>'
            f'<div class="pv-grid rv">{cards}</div>'
            f'<div class="pv-cta rv"><a class="btn hot" href="{HOT}" target="_blank" rel="noopener">{cta1}</a>'
            f'<a class="link arrow" href="{wa_href}" target="_blank" rel="noopener">{cta2}</a></div>'
            f'<div class="pv-legal rv">{guarantee}{terms}</div>'
            f'</div></section>')

def priv_catalog_banner_html(l, U):
    """Cahier §11 — bandeau discret à proximité du catalogue Suites & Chambres."""
    text = H.escape(PV.CATALOG_TEXT[l]); link = H.escape(PV.LINK_DISCOVER[l])
    return (f'<div class="pv-strip rv">{_priv_ic("pv_pricematch")}<p>{text} '
            f'<a class="link arrow" href="{U("home")}#alcazar-privileges">{link}</a></p></div>')

def priv_room_card_html(l, U):
    """Cahier §12 — bloc compact dans l'encart de réservation des 14 fiches chambres,
    sous les boutons Réserver et WhatsApp. Centralisé ici : une seule fonction, jamais
    de modification manuelle des fiches."""
    keys = ['price_match', 'welcome_tea', 'upgrade']
    by_key = {b['key']: b for b in PV.BENEFITS}
    items = ''.join(f'<li>{H.escape(by_key[k]["title"][l])}</li>' for k in keys)
    items += f'<li>{H.escape(PV.ROOM_CARD_EARLY_LATE[l])}</li>'
    items += f'<li>{H.escape(by_key["massage_discount"]["title"][l])}</li>'
    link1 = H.escape(PV.LINK_DISCOVER_BENEFITS[l]); link2 = H.escape(PV.LINK_BETTER_RATE[l])
    wa_href = _priv_wa_href(l)
    return (f'<div class="pv-room"><h3>{H.escape(PV.NAME[l])}</h3><ul>{items}</ul>'
            f'<div class="pv-room-links"><a class="link arrow" href="{U("home")}#alcazar-privileges">{link1}</a>'
            f'<a class="link arrow" href="{wa_href}" target="_blank" rel="noopener">{link2}</a></div></div>')

def priv_offers_block_html(l, U):
    """Cahier §13 — enrichissement de la page Offres & Séjours."""
    surtitle = H.escape(PV.OFFERS_SURTITLE[l]); title = H.escape(PV.OFFERS_TITLE[l])
    text_html = ''.join(f'<p>{H.escape(p)}</p>' for p in PV.OFFERS_TEXT[l].split('\n\n'))
    cards = ''.join(
        f'<div class="pv-card sm">{_priv_ic(b["icon"])}<h3>{H.escape(b["title"][l])}</h3><p>{H.escape(b["desc"][l])}</p></div>'
        for b in PV.BENEFITS)
    cta1 = H.escape(PV.OFFERS_CTA1[l]); cta2 = H.escape(PV.OFFERS_CTA2[l])
    wa_href = _priv_wa_href(l); wa_cta = H.escape(PV.CTA_SECONDARY[l])
    return (f'<section class="sec sand" id="alcazar-privileges-offres"><div class="in">'
            f'<div class="sec-head c rv"><i class="orn c"></i><p class="eyebrow">{surtitle}</p><h2>{title}</h2>{text_html}</div>'
            f'<div class="pv-grid rv">{cards}</div>'
            f'<div class="pv-cta rv"><a class="btn" href="#offres">{cta1}</a>'
            f'<a class="btn hot" href="{HOT}" target="_blank" rel="noopener">{cta2}</a>'
            f'<a class="link arrow" href="{wa_href}" target="_blank" rel="noopener">{wa_cta}</a></div>'
            f'<p class="rv" style="text-align:center"><a class="link" href="{U("home")}#alcazar-guarantee">{H.escape(PV.GUARANTEE_TITLE[l])} →</a></p>'
            f'</div></section>')

def priv_wellness_block_html(l, U):
    """Cahier §14 — avantage massage -10 % sur la page Bien-être. Tarifs standards
    (350/500 MAD) confirmés dans /home/claude/src/book-online/index.html (cf. docstring
    de privileges_data.py) — réduction calculée une seule fois dans privileges_data.py.
    Ajustement du 30/11/2026 (retour Othmane) : -10 % plus visible (badge), présentation
    centrée et équilibrée, 2 cartes tarifaires (au lieu d'un petit tableau), tarifs
    standards NON barrés (image haut de gamme), bouton vers le parcours /book-online."""
    surtitle = H.escape(PV.WELLNESS_SURTITLE[l]); title = H.escape(PV.WELLNESS_TITLE[l])
    display = H.escape(PV.WELLNESS_DISPLAY[l]); text = H.escape(PV.WELLNESS_TEXT[l])
    std_lbl, priv_lbl = H.escape(PV.RATE_STANDARD_LABEL[l]), H.escape(PV.RATE_PRIVILEGE_LABEL[l])
    cta = H.escape(PV.WELLNESS_CTA[l])
    def card(dur, std, priv):
        return (f'<div class="pv-rate-card"><p class="pv-rate-dur">{H.escape(dur)}</p>'
                f'<p class="pv-rate-std">{std_lbl} : {std}&nbsp;<span class="cur">MAD</span></p>'
                f'<p class="pv-rate-priv">{priv_lbl} : {priv}&nbsp;<span class="cur">MAD</span></p></div>')
    cards = card(PV.DUR_30[l], PV.MASSAGE_30_STD, PV.MASSAGE_30_PRIV) + card(PV.DUR_60[l], PV.MASSAGE_60_STD, PV.MASSAGE_60_PRIV)
    mention = H.escape(PV.WELLNESS_MENTION[l])
    return (f'<div class="pv-wellness rv"><p class="eyebrow">{surtitle}</p><h3>{title}</h3>'
            f'<p class="pv-wellness-badge">{display}</p><p class="pv-wellness-text">{text}</p>'
            f'<div class="pv-rate-cards">{cards}</div>'
            f'<p class="pv-mention">{mention}</p>'
            f'<a class="btn hot" href="{U("book-online")}">{cta}</a></div>')

def _wb_service_card_html(l, surtitle, title, signature, bullets, cta_label, wa_msg, top_html=''):
    """Carte de service bien-être générique (Hammam / Brushing), cahier « LOT CONSOLIDÉ » §3 —
    toujours WhatsApp (jamais HotelRunner), bullets factuels sans aucune invention.
    v8 addendum §1 (01/12/2026) : top_html optionnel (bloc photo(s) en tête de carte, référence
    statique locale directe) — n'altère ni les bullets, ni le CTA, ni le design général de la
    carte."""
    import urllib.parse
    wa_href = f'{WA}?text={urllib.parse.quote(wa_msg.get(l, wa_msg["fr"]))}'
    items = ''.join(f'<li>{H.escape(b[l])}</li>' for b in bullets)
    return (f'<div class="wb-card rv">{top_html}<p class="eyebrow">{H.escape(surtitle[l])}</p><h2>{H.escape(title[l])}</h2>'
            f'<p class="sig">{H.escape(signature[l])}</p><ul class="wb-card-list">{items}</ul>'
            f'<a class="btn hot" href="{wa_href}" target="_blank" rel="noopener">{H.escape(cta_label[l])}</a></div>')

def _wa_href(l, wa_msg):
    import urllib.parse
    return f'{WA}?text={urllib.parse.quote(wa_msg.get(l, wa_msg["fr"]))}'

def _exp_activity_card_html(l, title, sig, desc, price_line, dur_line, extra_html='', img=None, img_alt=''):
    """Carte d'activité Expériences §4 — même composition visuelle que .wb-card, avec une
    ligne tarif + une ligne durée toujours sur la même ligne chacune (pas de prix inventé).
    v8 addendum §1 (01/12/2026) : photo optionnelle en tête de carte — référence statique locale
    directe (img), sans dépendre du mécanisme d'extraction existant (book-online/prestation_groups),
    qui reste intact et inchangé. N'utilise que des photos réellement fournies ; aucune carte
    n'affiche une photo d'un lieu qu'elle ne représente pas réellement (ex. pas de photo Volubilis
    sur la carte Chefchaouen)."""
    sig_html = f'<p class="sig">{H.escape(sig)}</p>' if sig else ''
    img_html = (f'<div class="exp-card-img"><img src="{img}" alt="{H.escape(img_alt)}" loading="lazy" width="400" height="260"></div>'
                if img else '')
    return (f'<div class="wb-card exp-card rv">{img_html}<h3>{H.escape(title)}</h3>{sig_html}'
            f'<p class="exp-desc">{H.escape(desc)}</p>'
            f'<p class="exp-meta"><span class="exp-price">{H.escape(price_line)}</span>'
            f'<span class="exp-dur">{H.escape(dur_line)}</span></p>{extra_html}</div>')

def _exp_stops_html(stops):
    return '<ul class="exp-stops">' + ''.join(f'<li>{H.escape(s)}</li>' for s in stops) + '</ul>'

def _exp_steps_html(steps):
    xs = ''
    for num, verb, detail in steps:
        d = f' <span class="exp-step-detail">({H.escape(detail)})</span>' if detail else ''
        xs += f'<li><span class="exp-step-n">{H.escape(num)}</span> <span class="exp-step-v">{H.escape(verb)}</span>{d}</li>'
    return f'<ol class="exp-steps">{xs}</ol>'

def experiences_full_html(l, U):
    """Lot consolidé §4 — réécriture complète de la page Expériences & Découvertes : cinq
    univers dans l'ordre impératif du cahier, contenu/tarifs/étapes exacts, aucune donnée
    héritée de l'ancien système générique de prestations (book-online)."""
    intro_html = ''.join(f'<p>{H.escape(p)}</p>' for p in ED.PAGE_INTRO[l].split('\n\n'))

    # Univers 1 — Découvrir Fès
    c1 = _exp_activity_card_html(l, ED.U1_MEDINA_HALF_TITLE[l], ED.U1_MEDINA_HALF_SIG[l], ED.U1_MEDINA_HALF_DESC[l],
                                  ED.U_PRICE_GROUP[l].format(p='500'), '2-3h',
                                  img='/assets/media/lga-exp-medina-ruelle.jpg', img_alt=ED.U1_MEDINA_HALF_TITLE[l])
    c2 = _exp_activity_card_html(l, ED.U1_MEDINA_FULL_TITLE[l], '', ED.U1_MEDINA_FULL_DESC[l],
                                  ED.U_PRICE_GROUP[l].format(p='800'), '4-6h',
                                  img='/assets/media/lga-exp-souk-cuivre.jpg', img_alt=ED.U1_MEDINA_FULL_TITLE[l])
    c3 = _exp_activity_card_html(l, ED.U1_RAMPARTS_TITLE[l], ED.U1_RAMPARTS_SIG[l], ED.U1_RAMPARTS_DESC[l],
                                  ED.U_PRICE_VEHICLE[l].format(p='400'), '2-3h',
                                  extra_html=_exp_stops_html(ED.U1_RAMPARTS_STOPS[l]),
                                  img='/assets/media/lga-exp-fes-panorama.jpg', img_alt=ED.U1_RAMPARTS_TITLE[l])
    u1 = (f'<div class="wb-sec exp-sec rv"><h2>{H.escape(ED.U1_TITLE[l])}</h2>'
          f'<div class="exp-grid">{c1}{c2}{c3}</div></div>')

    # Univers 2 — Vivre les traditions
    cook = _exp_activity_card_html(l, ED.U2_COOKING_TITLE[l], ED.U2_COOKING_SIG[l], ED.U2_COOKING_DESC[l],
                                    ED.U_PRICE_PERSON[l].format(p='600'), '3-4h',
                                    extra_html=f'<p class="exp-eyebrow">{H.escape(ED.U2_COOKING_SURTITLE[l])}</p>' + _exp_steps_html(ED.U2_COOKING_STEPS[l]),
                                    img='/assets/media/lga-exp-cuisine-pate.jpg', img_alt=ED.U2_COOKING_TITLE[l])
    zell = _exp_activity_card_html(l, ED.U2_ZELLIGE_TITLE[l], ED.U2_ZELLIGE_SIG[l], ED.U2_ZELLIGE_DESC[l],
                                    ED.U_PRICE_PERSON[l].format(p='300'), '2h',
                                    extra_html=f'<p class="exp-note">{H.escape(ED.U2_ZELLIGE_NOTE[l])}</p>',
                                    img='/assets/media/lga-exp-artisan-geste.jpg', img_alt=ED.U2_ZELLIGE_TITLE[l])
    u2 = (f'<div class="wb-sec exp-sec rv"><h2>{H.escape(ED.U2_TITLE[l])}</h2>'
          f'<div class="exp-grid">{cook}{zell}</div></div>')

    # Univers 3 — Explorer les horizons. v8 addendum §1 : Volubilis dispose de photos réelles du
    # site (volubilis-arc.webp) ; l'Atlas est illustré par un paysage hivernal réel de la région
    # (aucune photo de Chefchaouen n'étant disponible dans le lot fourni, sa carte reste sans
    # photo plutôt que d'en emprunter une à un autre lieu — aucun fait visuel inventé).
    e1 = _exp_activity_card_html(l, ED.U3_VOLUBILIS_TITLE[l], '', ED.U3_VOLUBILIS_DESC[l],
                                  ED.U_PRICE_MINIVAN[l].format(p='1 490'), '',
                                  img='/assets/media/lga-exp-volubilis-arc.jpg', img_alt=ED.U3_VOLUBILIS_TITLE[l])
    e2 = _exp_activity_card_html(l, ED.U3_ATLAS_TITLE[l], '', ED.U3_ATLAS_DESC[l],
                                  ED.U_PRICE_MINIVAN[l].format(p='1 490'), '',
                                  img='/assets/media/lga-exp-paysage-hiver.jpg', img_alt=ED.U3_ATLAS_TITLE[l])
    e3 = _exp_activity_card_html(l, ED.U3_CHEFCHAOUEN_TITLE[l], '', ED.U3_CHEFCHAOUEN_DESC[l],
                                  ED.U_PRICE_MINIVAN[l].format(p='2 590'), '')
    u3 = (f'<div class="wb-sec exp-sec rv"><h2>{H.escape(ED.U3_TITLE[l])}</h2>'
          f'<div class="exp-grid">{e1}{e2}{e3}</div>'
          f'<p class="exp-note exp-note-center">{H.escape(ED.U3_CONDITIONS[l])}</p></div>')

    # Univers 4 — Des dunes aux cités impériales (teaser → page dédiée §5). Page + CTA
    # commerciaux liés au circuit désert : visibles seulement tant que PREVIEW ou
    # DESERT_CIRCUIT_PUBLISHED (cf. définition en tête de fichier) — jamais en production avant
    # validation commerciale explicite d'Othmane. Contenu/design inchangés par ailleurs.
    u4 = ''
    if PREVIEW or DESERT_CIRCUIT_PUBLISHED:
        u4 = (f'<div class="wb-sec exp-sec exp-teaser rv"><h2>{H.escape(ED.U4_TITLE[l])}</h2>'
              f'<p class="exp-desc">{H.escape(ED.U4_TEASER[l])}</p>'
              f'<p class="exp-price exp-price-lg">{H.escape(ED.U4_FROM_PRICE[l].format(p="4 490"))}</p>'
              f'<a class="btn hot" href="{U("circuit-desert")}">{H.escape(ED.U4_CTA[l])}</a></div>')

    # Univers 5 — Voyager en toute sérénité (contenu complet §6, transferts privés)
    wa_transfer = _wa_href(l, ED.WA_MESSAGE_TRANSFER)
    u5 = (f'<div class="wb-sec exp-sec rv"><h2>{H.escape(ED.U5_TITLE[l])}</h2>'
          f'<p class="exp-desc">{H.escape(ED.U5_INTRO[l])}</p>'
          f'<div class="exp-transfer-cards">'
          f'<div class="exp-transfer-card"><p class="exp-transfer-label">{H.escape(ED.U5_AIRPORT_LABEL[l])}</p>'
          f'<p class="exp-price">{H.escape(ED.U5_AIRPORT_PRICE[l])}</p></div>'
          f'<div class="exp-transfer-card"><p class="exp-transfer-label">{H.escape(ED.U5_TRAIN_LABEL[l])}</p>'
          f'<p class="exp-price">{H.escape(ED.U5_TRAIN_PRICE[l])}</p></div></div>'
          f'<div class="pv-wellness"><p class="eyebrow">{H.escape(ED.U5_PRIV_SURTITLE[l])}</p>'
          f'<h3>{H.escape(ED.U5_PRIV_TITLE[l])}</h3><p class="pv-wellness-text">{H.escape(ED.U5_PRIV_TEXT[l])}</p></div>'
          f'<a class="btn hot" href="{wa_transfer}" target="_blank" rel="noopener">{H.escape(ED.U5_CTA[l])}</a></div>')

    access_note = f'<p class="exp-access-note rv">{H.escape(ED.ACCESS_NOTE[l])}</p>'
    return f'<div class="wb-intro rv">{intro_html}</div>{access_note}{u1}{u2}{u3}{u4}{u5}'

def priv_footer_mention_html(l, U):
    """Cahier §15 — mention discrète dans le footer déjà validé (aucune reconstruction)."""
    return f'<p class="ftr-priv"><a class="link arrow" href="{U("home")}#alcazar-privileges">{H.escape(PV.FOOTER_MENTION[l])}</a></p>'

# Libellés des sections (menu, accueil, titres de pages) — mêmes noms dans toutes les langues
SL = ['home', 'notre-histoire', 'suites-chambres-1', 'restaurant', 'services', 'commentaires-et-distinctions', 'contact']
_N = {
 # v6 : nouvelle arborescence éditoriale — La Maison / La Table / Avis & Distinctions /
 # Contact & Conciergerie remplacent les intitulés génériques précédents. 'Nos Services'
 # n'apparaît plus dans le menu principal (contenu repris par les sections Bien-être /
 # Expériences, cf. WELLBEING/EXPERIENCES) mais la page reste en ligne et accessible.
 'fr': ['Accueil', 'La Maison', 'Suites & Chambres', 'La Table', 'Nos Services', 'Avis', 'Contact'],
 'en': ['Home', 'The House', 'Suites & Rooms', 'The Table', 'Our Services', 'Reviews', 'Contact'],
 'es': ['Inicio', 'La Casa', 'Suites y Habitaciones', 'La Mesa', 'Nuestros Servicios', 'Opiniones', 'Contacto'],
 'it': ['Home', 'La Dimora', 'Suite e Camere', 'La Tavola', 'I Nostri Servizi', 'Recensioni', 'Contatti'],
 'de': ['Startseite', 'Das Haus', 'Suiten & Zimmer', 'Die Tafel', 'Unsere Services', 'Bewertungen', 'Kontakt'],
 'ar': ['الرئيسية', 'دارنا', 'الأجنحة والغرف', 'مائدتنا', 'خدماتنا', 'التقييمات', 'التواصل'],
 'zh': ['首页', '宅邸故事', '套房和客房', '餐桌', '我们的服务', '评价', '联系'],
 'ko': ['홈', '저택 이야기', '스위트 & 객실', '다이닝', '저희 서비스', '후기', '문의'],
 'ru': ['Главная', 'Наш дом', 'Люксы и номера', 'Стол', 'Наши услуги', 'Отзывы', 'Контакты'],
}
# Titres de page (H1) plus longs / signatures, distincts des libellés courts du menu ci-dessus —
# utilisés uniquement comme <h1> de la page concernée (via H1KEY), jamais dans le menu.
PAGEH1 = {
 'restaurant': {'fr': 'La Table — Saveurs de Fès', 'en': 'The Table — Flavors of Fez', 'es': 'La Mesa — Sabores de Fez',
                'it': 'La Tavola — Sapori di Fès', 'de': 'Die Tafel — Aromen von Fès', 'ar': 'مائدتنا — نكهات فاس',
                'zh': '餐桌 — 费斯风味', 'ko': '다이닝 — 페스의 맛', 'ru': 'Стол — Вкусы Феса'},
 'avis': {'fr': 'Avis & Distinctions', 'en': 'Reviews & Awards', 'es': 'Opiniones y Distinciones',
          'it': 'Recensioni e Riconoscimenti', 'de': 'Bewertungen & Auszeichnungen', 'ar': 'التقييمات والتكريمات',
          'zh': '评价与荣誉', 'ko': '후기 및 수상 내역', 'ru': 'Отзывы и награды'},
}
# audit SEO (phase 11/N) : méta-descriptions des 2 pages sans paragraphe de contenu long
# (Avis & Distinctions, Nos Services) — simple association titre de page réel + nom + ville,
# aucun fait inventé (pas de note, pas de nombre d'avis, pas de liste de prestations).
EXTRA_DESC = {
 'avis': {'fr': 'Avis clients et distinctions du Riad Le Grand Alcazar, à Fès.',
          'en': 'Guest reviews and awards of Le Grand Alcazar, a Riad in Fez.',
          'es': 'Opiniones de huéspedes y distinciones de Le Grand Alcazar, un Riad en Fez.',
          'it': 'Recensioni degli ospiti e riconoscimenti di Le Grand Alcazar, un Riad a Fès.',
          'de': 'Gästebewertungen und Auszeichnungen von Le Grand Alcazar, einem Riad in Fès.',
          'ar': 'آراء الضيوف وتكريمات لو غران ألكازار، رياض في فاس.',
          'zh': 'Le Grand Alcazar（费斯里亚德）的客户评价与所获荣誉。',
          'ko': '페스의 리아드, Le Grand Alcazar의 고객 후기와 수상 내역.',
          'ru': 'Отзывы гостей и награды Le Grand Alcazar — риада в Фесе.'},
 'services': {'fr': "Services et prestations du Riad Le Grand Alcazar, à Fès : bien-être, expériences et table d'hôtes.",
              'en': 'Services and amenities of Le Grand Alcazar, a Riad in Fez: wellness, experiences and table d’hôtes dining.',
              'es': 'Servicios y prestaciones de Le Grand Alcazar, un Riad en Fez: bienestar, experiencias y mesa compartida.',
              'it': "Servizi e prestazioni di Le Grand Alcazar, un Riad a Fès: benessere, esperienze e table d'hôtes.",
              'de': 'Services und Leistungen von Le Grand Alcazar, einem Riad in Fès: Wellness, Erlebnisse und Table d’hôtes.',
              'ar': 'خدمات لو غران ألكازار، رياض في فاس: الاسترخاء والعناية، والتجارب، والمائدة المشتركة.',
              'zh': 'Le Grand Alcazar（费斯里亚德）的服务项目：养生理疗、特色体验与家庭风味餐桌。',
              'ko': '페스의 리아드, Le Grand Alcazar의 서비스: 웰니스, 체험 프로그램, 가정식 테이블 도트.',
              'ru': 'Услуги Le Grand Alcazar — риада в Фесе: велнес, впечатления и табльдот.'},
}
NAV = {l: dict(zip(SL, v)) for l, v in _N.items()}
# titres d'accueil : bienvenue / découvrir / réserver
HIST = {'fr':'Une maison, notre histoire','en':'A house, our story','es':'Una casa, nuestra historia','it':'Una casa, la nostra storia','de':'Ein Haus, unsere Geschichte','ar':'بيت، وحكايتنا','zh':'一座老宅，我们的故事','ko':'한 채의 집, 우리의 이야기','ru':'Один дом — наша история'}
TXT = {
 'fr': ('Bienvenue au Grand Alcazar', 'Découvrez Le Grand Alcazar', 'Votre parenthèse fassie commence ici'),
 'en': ('Welcome to Le Grand Alcazar', 'Discover Le Grand Alcazar', 'Your Fez retreat begins here'),
 'es': ('Bienvenidos a Le Grand Alcazar', 'Descubra Le Grand Alcazar', 'Su retiro en Fez comienza aquí'),
 'it': ('Benvenuti a Le Grand Alcazar', 'Scopri Le Grand Alcazar', 'Il vostro rifugio a Fès comincia qui'),
 'de': ('Willkommen im Le Grand Alcazar', 'Entdecken Sie Le Grand Alcazar', 'Ihre Auszeit in Fès beginnt hier'),
 'ar': ('مرحبًا بكم في لو غران ألكازار', 'اكتشفوا لو غران ألكازار', 'استراحتكم الفاسية تبدأ هنا'),
 'zh': ('欢迎来到 Le Grand Alcazar', '探索 Le Grand Alcazar', '您的费斯之旅，由此开始'),
 'ko': ('Le Grand Alcazar에 오신 것을 환영합니다', 'Le Grand Alcazar를 만나보세요', '당신의 페스 휴식이 여기서 시작됩니다'),
 'ru': ('Добро пожаловать в Le Grand Alcazar', 'Откройте для себя Le Grand Alcazar', 'Ваш отдых в Фесе начинается здесь'),
}
H1KEY = {'suites': 'suites-chambres-1', 'restaurant': 'restaurant', 'services': 'services', 'avis': 'commentaires-et-distinctions', 'contact': 'contact'}

# --- v6 « L'âme de Fès » : signature de marque + copy du hero (refonte 2026) -------------
# surtitre, titre-signature, chapeau, bouton 1 (découvrir), bouton 2 (réserver)
HERO = {
 'fr': ('UNE ADRESSE CONFIDENTIELLE AU CŒUR DE FÈS', "L’âme de Fès. L’art de recevoir.",
        'Deux demeures historiques. Quatorze chambres et suites singulières. Une hospitalité profondément marocaine.',
        'Découvrir Le Grand Alcazar', 'Réserver votre séjour'),
 'en': ('A CONFIDENTIAL ADDRESS IN THE HEART OF FEZ', 'The soul of Fez. The art of hospitality.',
        'Two historic houses. Fourteen singular rooms and suites. A deeply Moroccan welcome.',
        'Discover Le Grand Alcazar', 'Book your stay'),
 'es': ('UNA DIRECCIÓN CONFIDENCIAL EN EL CORAZÓN DE FEZ', 'El alma de Fez. El arte de recibir.',
        'Dos casas históricas. Catorce habitaciones y suites singulares. Una hospitalidad profundamente marroquí.',
        'Descubrir Le Grand Alcazar', 'Reservar su estancia'),
 'it': ('UN INDIRIZZO RISERVATO NEL CUORE DI FÈS', "L’anima di Fès. L’arte dell’ospitalità.",
        "Due dimore storiche. Quattordici camere e suite uniche. Un’ospitalità profondamente marocchina.",
        'Scoprire Le Grand Alcazar', 'Prenotare il soggiorno'),
 'de': ('EINE DISKRETE ADRESSE IM HERZEN VON FES', 'Die Seele von Fès. Die Kunst der Gastfreundschaft.',
        'Zwei historische Häuser. Vierzehn einzigartige Zimmer und Suiten. Eine zutiefst marokkanische Gastfreundschaft.',
        'Le Grand Alcazar entdecken', 'Aufenthalt buchen'),
 'ar': ('عنوان سري في قلب فاس', 'روح فاس. فن الضيافة.',
        'منزلان تاريخيان. أربع عشرة غرفة وجناحًا فريدًا من نوعه. ضيافة مغربية أصيلة.',
        'اكتشفوا لو غران ألكازار', 'احجزوا إقامتكم'),
 'zh': ('费斯古城深处的私密居所', '费斯之魂，待客之道。',
        '两座历史宅邸，十四间风格各异的客房与套房，尽显摩洛哥待客之道。',
        '探索 Le Grand Alcazar', '预订您的行程'),
 'ko': ('페스 심장부의 은밀한 주소', '페스의 영혼, 환대의 기예.',
        '두 채의 유서 깊은 저택, 저마다 개성 있는 14개의 객실과 스위트, 깊이 있는 모로코식 환대.',
        'Le Grand Alcazar 둘러보기', '숙박 예약하기'),
 'ru': ('ПОТАЙНОЙ АДРЕС В СЕРДЦЕ ФЕСА', 'Душа Феса. Искусство гостеприимства.',
        'Два исторических дома. Четырнадцать неповторимых номеров и люксов. Глубоко марокканское гостеприимство.',
        'Познакомиться с Le Grand Alcazar', 'Забронировать пребывание'),
}

# Nouvelles sections homepage v6 : (titre de section, signature éditoriale, description courte)
# — contenu basé uniquement sur des prestations/équipements réels confirmés (hammam individuel,
# massages, bassin de la terrasse, visites/cours de cuisine déjà vendus sur /book-online).
WELLBEING = {
 'fr': ('Bien-être', 'Le temps de ralentir', "Un hammam individuel, des massages sur mesure et une terrasse avec bassin pour se rafraîchir : une parenthèse de calme au cœur de la médina."),
 'en': ('Wellness', 'Time to slow down', 'A private hammam, tailored massages and a rooftop terrace with a cooling pool — a quiet pause at the heart of the medina.'),
 'es': ('Bienestar', 'Tiempo para desacelerar', 'Un hammam privado, masajes a medida y una pequeña piscina de relax: una pausa de calma en el corazón de la medina.'),
 'it': ('Benessere', 'Il tempo di rallentare', 'Un hammam privato, massaggi su misura e una piccola piscina relax: una pausa di calma nel cuore della medina.'),
 'de': ('Wellness', 'Zeit, innezuhalten', 'Ein privates Hammam, maßgeschneiderte Massagen und ein kleiner Erfrischungspool – eine ruhige Auszeit im Herzen der Medina.'),
 'ar': ('الاسترخاء والعناية', 'وقتٌ للتباطؤ', 'حمّام خاص، وجلسات تدليك مخصصة، وحوض صغير للاسترخاء والانتعاش: استراحة هادئة في قلب المدينة العتيقة.'),
 'zh': ('养生理疗', '放慢脚步的时光', '私人土耳其浴、定制按摩，还有小型休闲泡池——古城深处的静谧时光。'),
 'ko': ('웰니스', '느려지는 시간', '전용 함맘, 맞춤 마사지, 그리고 소형 휴식용 풀—메디나 중심에서 누리는 고요한 휴식.'),
 'ru': ('Велнес', 'Время замедлить шаг', 'Отдельный хаммам, массаж по индивидуальному подходу и небольшой бассейн для отдыха — тихая передышка в сердце медины.'),
}
# v8 §10 (audit externe) : Bien-être n'avait qu'un seul bloc (texte + 1 carte Massage),
# sans jamais nommer le hammam ni la terrasse/bassin pourtant annoncés dans WELLBEING.
# On découpe le même texte, déjà traduit et validé dans WELLBEING ci-dessus, en 3 libellés
# de section (hammam / massage / terrasse) — aucune phrase nouvelle inventée, seulement
# le découpage des clauses existantes.
WB_SECTIONS = {
 'fr': ('Un hammam individuel', 'Des massages sur mesure', 'Une terrasse avec bassin'),
 'en': ('A private hammam', 'Tailored massages', 'A rooftop terrace with a cooling pool'),
 'es': ('Un hammam privado', 'Masajes a medida', 'Una terraza con piscina'),
 'it': ('Un hammam privato', 'Massaggi su misura', 'Una terrazza con piscina'),
 'de': ('Ein privates Hammam', 'Maßgeschneiderte Massagen', 'Eine Dachterrasse mit Erfrischungsbecken'),
 'ar': ('حمّام خاص', 'جلسات تدليك مخصصة', 'تراس بحوض للانتعاش'),
 'zh': ('私人汉马蒸浴', '定制按摩', '带戏水池的露台'),
 'ko': ('전용 함맘', '맞춤 마사지', '시원한 수영장이 있는 테라스'),
 'ru': ('Отдельный хаммам', 'Массаж по индивидуальному подходу', 'Терраса с бассейном для прохлады'),
}
EXPERIENCES = {
 'fr': ('Expériences', 'Vivre Fès autrement', "Cours de cuisine, visites guidées de la médina et des remparts, table d'hôtes : autant de façons de découvrir Fès avec nous."),
 'en': ('Experiences', 'Live Fez differently', "Cooking classes, guided tours of the medina and ramparts, table d'hôtes dinners — so many ways to discover Fez with us."),
 'es': ('Experiencias', 'Vivir Fez de otra manera', 'Clases de cocina, visitas guiadas por la medina y las murallas, mesa compartida: tantas formas de descubrir Fez con nosotros.'),
 'it': ('Esperienze', "Vivere Fès in un altro modo", "Corsi di cucina, visite guidate della medina e delle mura, table d'hôtes: tanti modi per scoprire Fès con noi."),
 'de': ('Erlebnisse', 'Fès anders erleben', "Kochkurse, geführte Touren durch die Medina und die Stadtmauern, Table d'hôtes – so viele Wege, Fès mit uns zu entdecken."),
 'ar': ('التجارب', 'عيشوا فاس بشكل مختلف', 'دروس في الطبخ، وجولات مرشدة في المدينة القديمة وأسوارها، ومائدة مشتركة: طرق عديدة لاكتشاف فاس برفقتنا.'),
 'zh': ('特色体验', '以另一种方式，体验费斯', '烹饪课程、古城与城墙向导之旅、家庭风味餐桌——与我们一同探索费斯的多种方式。'),
 'ko': ('체험 프로그램', '색다르게 만나는 페스', '요리 수업, 메디나와 성벽 가이드 투어, 가정식 테이블 도트—우리와 함께 페스를 만나는 다양한 방법.'),
 'ru': ('Впечатления', 'Открыть Фес по-новому', 'Кулинарные мастер-классы, экскурсии по медине и крепостным стенам, табльдот — множество способов открыть для себя Фес вместе с нами.'),
}
# v8 §11 (audit externe) : Expériences n'avait qu'une seule grille indifférenciée de 4
# prestations. On la scinde en 2 sections thématiques réelles, selon la nature même des
# prestations déjà vendues sur /book-online (aucune catégorie inventée) : les expériences
# vécues au Riad (table d'hôtes, cours de cuisine) et les sorties guidées dans Fès (visite
# de la médina, visite des remparts).
EXP_CULINARY_HEADING = {'fr': 'À table', 'en': 'At the table', 'es': 'En la mesa', 'it': 'A tavola',
                         'de': 'Bei Tisch', 'ar': 'على المائدة', 'zh': '美食时光', 'ko': '식탁에서', 'ru': 'За столом'}
EXP_EXCURSION_HEADING = {'fr': 'Partir à la découverte de Fès', 'en': 'Discovering Fès', 'es': 'Descubrir Fez',
                          'it': 'Scoprire Fès', 'de': 'Fès entdecken', 'ar': 'اكتشاف فاس', 'zh': '探索菲斯',
                          'ko': '페스 탐방', 'ru': 'Знакомство с Фесом'}
EXP_CULINARY_BASES = {"Table d'hôtes de spécialités maison", 'Cours de cuisine by Le Grand Alcazar'}
TERRASSE = {
 'fr': ('Fès à perte de vue', "Notre terrasse panoramique s'étend sur les deux maisons, avec une vue à 360° sur les toits de la médina et les collines de Fès."),
 'en': ('Fez as far as the eye can see', 'Our panoramic terrace spans both houses, with a 360° view over the rooftops of the medina and the hills of Fez.'),
 'es': ('Fez hasta donde alcanza la vista', 'Nuestra terraza panorámica se extiende sobre las dos casas, con una vista de 360° sobre los tejados de la medina y las colinas de Fez.'),
 'it': ("Fès a perdita d'occhio", 'La nostra terrazza panoramica si estende sulle due case, con una vista a 360° sui tetti della medina e sulle colline di Fès.'),
 'de': ('Fès, so weit das Auge reicht', 'Unsere Panoramaterrasse erstreckt sich über beide Häuser und bietet einen 360°-Blick über die Dächer der Medina und die Hügel von Fès.'),
 'ar': ('فاس على مرأى من البصر', 'يمتد تراسنا البانورامي فوق المنزلين، ويطل بزاوية 360 درجة على أسطح المدينة العتيقة وتلال فاس.'),
 'zh': ('极目远眺的费斯', '我们的全景露台横跨两座宅邸，360° 俯瞰古城屋顶与费斯的群山。'),
 'ko': ('시야가 닿는 끝까지, 페스', '두 채의 저택을 가로지르는 파노라마 테라스에서는 메디나의 지붕과 페스 언덕이 360도로 펼쳐집니다.'),
 'ru': ('Фес, насколько хватает взгляд', 'Наша панорамная терраса простирается над обоими домами, открывая обзор на 360° на крыши медины и холмы Феса.'),
}
# lien "Voir tous nos avis" (section avis/distinctions de l'accueil)
SEEALL = {'fr': 'Voir tous nos avis', 'en': 'See all our reviews', 'es': 'Ver todas nuestras opiniones', 'it': 'Vedi tutte le nostre recensioni',
          'de': 'Alle Bewertungen ansehen', 'ar': 'عرض جميع آراء ضيوفنا', 'zh': '查看全部评价', 'ko': '모든 후기 보기', 'ru': 'Смотреть все отзывы'}
# page dédiée Galerie : titre + sous-titre (pas de légendes de photos ici, reprises telles
# quelles des pages sources, cf. build_gallery_page)
GALLERY = {'fr': ('Galerie', 'Le Riad en images'), 'en': ('Gallery', 'Le Grand Alcazar in pictures'),
           'es': ('Galería', 'El Riad en imágenes'), 'it': ('Galleria', 'Il Riad in immagini'),
           'de': ('Galerie', 'Das Riad in Bildern'), 'ar': ('معرض الصور', 'الرياض في صور'),
           'zh': ('画廊', '图片中的里亚德'), 'ko': ('갤러리', '사진으로 보는 리아드'), 'ru': ('Галерея', 'Риад в фотографиях')}
# v8 §12 (audit externe) : la Galerie n'était qu'une juxtaposition de toutes les photos sans
# aucun filtre. On ajoute un filtre réel par 3 catégories qui reflètent la provenance exacte
# des photos déjà réutilisées (La Maison/architecture, Suites & Chambres, La Table) — mêmes
# libellés déjà traduits que les intitulés de menu (NAV), + un libellé "Tout" (nouveau, 9
# langues) pour l'option neutre.
GAL_ALL = {'fr': 'Tout', 'en': 'All', 'es': 'Todo', 'it': 'Tutto', 'de': 'Alle',
           'ar': 'الكل', 'zh': '全部', 'ko': '전체', 'ru': 'Все'}
# signatures éditoriales courtes (sous-titres) des sections existantes de l'accueil, pour une
# voix de marque cohérente d'un bout à l'autre de la page (reprennent des formules du cahier des charges)
SIG_HISTOIRE = {'fr': 'Deux demeures, une même âme', 'en': 'Two houses, one soul', 'es': 'Dos casas, una misma alma',
                 'it': "Due dimore, un'unica anima", 'de': 'Zwei Häuser, eine Seele', 'ar': 'منزلان، وروح واحدة',
                 'zh': '两座宅邸，同一灵魂', 'ko': '두 채의 집, 하나의 영혼', 'ru': 'Два дома, одна душа'}
SIG_SUITES = {'fr': 'Quatorze univers, une même élégance', 'en': 'Fourteen worlds, one elegance', 'es': 'Catorce universos, una misma elegancia',
              'it': "Quattordici universi, un'unica eleganza", 'de': 'Vierzehn Welten, eine Eleganz', 'ar': 'أربعة عشر عالمًا، أناقة واحدة',
              'zh': '十四种风格，同一种优雅', 'ko': '열네 개의 세계, 하나의 우아함', 'ru': 'Четырнадцать миров, одна элегантность'}
SIG_RESTO = {'fr': 'Fès se raconte aussi à table', 'en': 'Fez has its own story to tell at the table', 'es': 'Fez también se cuenta en la mesa',
             'it': 'Fès si racconta anche a tavola', 'de': 'Auch bei Tisch erzählt Fès seine Geschichte', 'ar': 'فاس تُروى أيضًا على المائدة',
             'zh': '费斯的故事，也在餐桌上展开', 'ko': '페스는 식탁에서도 이야기를 들려줍니다', 'ru': 'Фес рассказывает свою историю и за столом'}
# v8 §9 (audit externe) : La Table n'avait qu'un seul bloc indifférencié (texte + 1 photo)
# suivi d'une grille de plats sans aucune légende visible (noms/descriptions présents
# uniquement en attributs data-t/data-d, pour la lightbox). Ces deux titres découpent la
# page en sections distinctes — plats signature (légendes existantes rendues visibles,
# aucun plat/texte inventé) et ambiance (terrasse/patio, déjà dans le texte d'origine).
RESTO_DISH_HEADING = {'fr': 'Quelques plats de la maison', 'en': 'A few house specialities', 'es': 'Algunos platos de la casa',
                       'it': 'Alcuni piatti della casa', 'de': 'Einige Gerichte des Hauses', 'ar': 'بعض أطباق المنزل',
                       'zh': '几道家常菜', 'ko': '하우스 요리 몇 가지', 'ru': 'Несколько блюд от шеф-повара'}
RESTO_AMBIANCE_HEADING = {'fr': 'Terrasse ou patio', 'en': 'Terrace or patio', 'es': 'Terraza o patio',
                          'it': 'Terrazza o patio', 'de': 'Terrasse oder Patio', 'ar': 'التراس أو الفناء',
                          'zh': '露台或庭院', 'ko': '테라스 또는 파티오', 'ru': 'Терраса или патио'}

# v8 §4 (audit externe) : paires surtitre (petit label au-dessus) / grand titre (devient le
# <h1> du bandeau) pour les bandeaux de page — La Maison est traitée directement dans le HTML
# source (cf. .titles par langue) ; ici, les 4 pages qui passent par le mécanisme générique
# H1KEY/PAGEH1 (Suites & Chambres, Restaurant, Avis & Distinctions, Contact & Conciergerie).
# KICKER_* = surtitre, SIG_AVIS/SIG_CONTACT = grand titre (les grands titres de Suites et
# Restaurant réutilisent SIG_SUITES/SIG_RESTO ci-dessus, déjà traduits pour l'accueil).
KICKER_SUITES = {l: NAV[l]['suites-chambres-1'] for l in NAV}
KICKER_RESTO = {'fr': 'Saveurs de Fès', 'en': 'Flavors of Fez', 'es': 'Sabores de Fez', 'it': 'Sapori di Fès',
                 'de': 'Aromen von Fès', 'ar': 'نكهات فاس', 'zh': '费斯风味', 'ko': '페스의 맛', 'ru': 'Вкусы Феса'}
KICKER_AVIS = dict(PAGEH1['avis'])  # l'ancien h1 "Avis & Distinctions" devient le surtitre
KICKER_CONTACT = {'fr': 'Contact & Conciergerie', 'en': 'Contact & Concierge', 'es': 'Contacto y Conserjería',
                   'it': 'Contatti e Concierge', 'de': 'Kontakt & Concierge', 'ar': 'التواصل وخدمة الكونسيرج',
                   'zh': '联系与礼宾服务', 'ko': '문의 및 컨시어지', 'ru': 'Контакты и консьерж-сервис'}
# cahier §3.3 (01/12/2026) : titre figé par la direction — remplace l'ancien "Les mots de nos
# hôtes" (lot commercial précédent) par la formulation exacte du cahier, identique à RV.PAGE_TITLE.
SIG_AVIS = {'fr': 'Les mots de nos voyageurs', 'en': 'The words of our travellers',
            'es': 'Las palabras de nuestros viajeros', 'it': 'Le parole dei nostri viaggiatori',
            'de': 'Die Worte unserer Reisenden', 'ar': 'كلمات مسافرينا',
            'zh': '旅人的心声', 'ko': '여행객들의 이야기', 'ru': 'Слова наших путешественников'}
# v8 §15 (audit externe) : les badges TripAdvisor/Restaurant Guru de .embeds dépendent de
# scripts tiers (jscache.com, awards.infcdn.net) qui peuvent échouer à charger (bloqueurs de
# pub, réseau) et laisser un encart vide. On ajoute un repli statique réel (aucune note ni
# chiffre inventés) : 2 liens déjà utilisés ailleurs sur le site (pied de page pour
# TripAdvisor, encart avis pour Booking.com) vers les pages d'avis authentiques.
AVIS_FALLBACK = {
 'fr': ('Nos avis sont aussi consultables directement sur TripAdvisor et Booking.com.', 'Voir sur TripAdvisor', 'Voir sur Booking.com'),
 'en': ('Our reviews can also be read directly on TripAdvisor and Booking.com.', 'View on TripAdvisor', 'View on Booking.com'),
 'es': ('Nuestras opiniones también pueden consultarse directamente en TripAdvisor y Booking.com.', 'Ver en TripAdvisor', 'Ver en Booking.com'),
 'it': ('Le nostre recensioni sono consultabili anche direttamente su TripAdvisor e Booking.com.', 'Vedi su TripAdvisor', 'Vedi su Booking.com'),
 'de': ('Unsere Bewertungen können auch direkt auf TripAdvisor und Booking.com eingesehen werden.', 'Auf TripAdvisor ansehen', 'Auf Booking.com ansehen'),
 'ar': ('يمكن الاطلاع على تقييماتنا أيضًا مباشرة على TripAdvisor و Booking.com.', 'عرض على TripAdvisor', 'عرض على Booking.com'),
 'zh': ('您也可以直接在 TripAdvisor 和 Booking.com 上查看我们的评价。', '在 TripAdvisor 上查看', '在 Booking.com 上查看'),
 'ko': ('저희 후기는 TripAdvisor와 Booking.com에서도 직접 확인하실 수 있습니다.', 'TripAdvisor에서 보기', 'Booking.com에서 보기'),
 'ru': ('Наши отзывы также можно посмотреть напрямую на TripAdvisor и Booking.com.', 'Смотреть на TripAdvisor', 'Смотреть на Booking.com'),
}
AVIS_TA_URL = 'https://www.tripadvisor.fr/Hotel_Review-g293733-d16805556-Reviews-Le_Grand_Alcazar-Fes_Fes_Boulemane_Region.html'
AVIS_BK_URL = 'https://www.booking.com/reviews/ma/hotel/le-grand-alcazar.html?aid=356980&lang=en-us&order=featuredreviews&page=1&r_lang=fr&rows=75'

def _add_avis_fallback(l, main):
    txt, ta_lbl, bk_lbl = AVIS_FALLBACK.get(l, AVIS_FALLBACK['fr'])
    fallback_html = (f'<div class="avis-fallback rv"><p>{H.escape(txt)}</p>'
                      f'<div class="avis-fallback-lnk"><a class="btn" href="{AVIS_TA_URL}" target="_blank" rel="noopener">{H.escape(ta_lbl)}</a>'
                      f'<a class="btn" href="{AVIS_BK_URL}" target="_blank" rel="noopener">{H.escape(bk_lbl)}</a></div></div>')
    return main.replace('<div class="embeds">', fallback_html + '<div class="embeds">', 1)
SIG_CONTACT = {'fr': 'Au plaisir de vous recevoir', 'en': 'We look forward to welcoming you', 'es': 'Será un placer recibirles',
                'it': 'Sarà un piacere accogliervi', 'de': 'Wir freuen uns, Sie zu empfangen', 'ar': 'يسعدنا استقبالكم',
                'zh': '期待您的光临', 'ko': '여러분을 맞이하게 되어 기쁩니다', 'ru': 'Будем рады принять вас'}
# v8 §16 (audit externe) : le formulaire de contact n'avait aucun moyen de catégoriser la
# demande (le texte de la page évoque pourtant déjà chambre/table/visite/massage). On ajoute
# un <select> réel, dont la valeur devient l'objet du message (cf. main.js, repli mailto) —
# catégories reprises des prestations déjà réelles du site (book-online), aucune inventée.
CONTACT_CATEGORY = {
 'fr': ['Sujet de la demande', 'Réservation (chambre/suite)', 'Table / repas', 'Visite guidée ou excursion', 'Bien-être (massage)', 'Autre demande'],
 'en': ['Subject of your request', 'Room/suite booking', 'Table / meal', 'Guided tour or excursion', 'Wellness (massage)', 'Other request'],
 'es': ['Motivo de su solicitud', 'Reserva de habitación/suite', 'Mesa / comida', 'Visita guiada o excursión', 'Bienestar (masaje)', 'Otra solicitud'],
 'it': ['Oggetto della richiesta', 'Prenotazione camera/suite', 'Tavola / pasto', 'Visita guidata o escursione', 'Benessere (massaggio)', 'Altra richiesta'],
 'de': ['Betreff Ihrer Anfrage', 'Zimmer-/Suitenbuchung', 'Tisch / Essen', 'Geführte Tour oder Ausflug', 'Wellness (Massage)', 'Sonstige Anfrage'],
 'ar': ['موضوع طلبكم', 'حجز غرفة/جناح', 'مائدة / وجبة', 'جولة مرشدة أو رحلة', 'استرخاء وعناية (تدليك)', 'طلب آخر'],
 'zh': ['咨询主题', '客房/套房预订', '餐桌用餐', '导览游览或短途游', '养生理疗（按摩）', '其他咨询'],
 'ko': ['문의 주제', '객실/스위트 예약', '식사', '가이드 투어 또는 여행', '웰니스(마사지)', '기타 문의'],
 'ru': ['Тема обращения', 'Бронирование номера/люкса', 'Стол / трапеза', 'Экскурсия с гидом', 'Велнес (массаж)', 'Другой запрос'],
}
# v8 §16 : repli réel si la carte Google Maps (iframe) ne charge pas — même adresse et même
# lien "Voir sur Google Maps" déjà présents sur la page, répétés sous la carte pour rester
# visibles même si l'iframe reste vide (réseau restreint, bloqueur).
MAP_FALLBACK = {
 'fr': 'La carte ne s’affiche pas ?', 'en': 'Map not displaying?', 'es': '¿No se ve el mapa?',
 'it': 'La mappa non si carica?', 'de': 'Karte wird nicht angezeigt?', 'ar': 'لا تظهر الخريطة؟',
 'zh': '地图无法显示？', 'ko': '지도가 표시되지 않나요?', 'ru': 'Карта не отображается?',
}

# v8 §9.4 : mention de protection des données + lien vers la politique de confidentialité,
# directement sous le formulaire de contact (en plus du lien déjà présent dans le footer).
CONTACT_PRIVACY_NOTE = {
    'fr': 'Vos données sont traitées conformément à notre',
    'en': 'Your data is processed in accordance with our',
    'es': 'Sus datos se tratan conforme a nuestra',
    'it': 'I tuoi dati sono trattati in conformità alla nostra',
    'de': 'Ihre Daten werden gemäß unserer',
    'ar': 'تُعالَج بياناتكم وفقًا',
    'zh': '您的数据将按照我们的',
    'ko': '귀하의 데이터는 저희의',
    'ru': 'Ваши данные обрабатываются в соответствии с нашей',
}
CONTACT_PRIVACY_LINK_LABEL = {
    'fr': 'politique de confidentialité', 'en': 'privacy policy', 'es': 'política de confidencialidad',
    'it': 'politica sulla privacy', 'de': 'Datenschutzrichtlinie', 'ar': 'سياسة الخصوصية',
    'zh': '隐私政策', 'ko': '개인정보 보호정책', 'ru': 'политикой конфиденциальности',
}

def _add_contact_extras(l, main):
    # Ancre pour les CTA de préremplissage externes (Restaurant §2, Transferts §6, devis
    # Offres & Séjours §7) qui pointent vers /contact?...#contact-form.
    main = main.replace('<form class="cform"', '<form class="cform" id="contact-form"', 1)
    opts = list(CONTACT_CATEGORY.get(l, CONTACT_CATEGORY['fr']))
    # Privilèges Alcazar §7 : catégorie dédiée à la demande d'alignement tarifaire, ajoutée
    # au système de catégories existant (aucune refonte du formulaire).
    opts.append(PV.PRICE_MATCH_CATEGORY.get(l, PV.PRICE_MATCH_CATEGORY['fr']))
    select_html = (f'<select name="categorie"><option value="" selected disabled>{H.escape(opts[0])}</option>'
                   + ''.join(f'<option value="{H.escape(o)}">{H.escape(o)}</option>' for o in opts[1:]) + '</select>')
    main = main.replace('<textarea name="message"', select_html + '<textarea name="message"', 1)
    priv_note = (f'<p class="cform-priv">{H.escape(CONTACT_PRIVACY_NOTE.get(l, CONTACT_PRIVACY_NOTE["fr"]))} '
                 f'<a href="{_legal_url(l, "politique-de-confidentialite")}">'
                 f'{H.escape(CONTACT_PRIVACY_LINK_LABEL.get(l, CONTACT_PRIVACY_LINK_LABEL["fr"]))}</a>.</p>')
    main = re.sub(r'(<button type="submit" class="btn">[^<]*</button>)', r'\1' + priv_note, main, count=1)
    fb_txt = MAP_FALLBACK.get(l, MAP_FALLBACK['fr'])
    main = re.sub(r'(<div class="map">.*?</iframe>)', r'\1<p class="map-fallback">' + H.escape(fb_txt) + '</p>', main, count=1, flags=re.S)
    return main
SIG_GALERIE = {'fr': "Instants d'Alcazar", 'en': 'Moments of Alcazar', 'es': 'Instantes de Alcazar', 'it': 'Istanti di Alcazar',
               'de': 'Alcazar-Momente', 'ar': 'لحظات من الألكازار', 'zh': 'Alcazar 的瞬间', 'ko': 'Alcazar의 순간들', 'ru': 'Мгновения Alcazar'}
# v8 §6 (audit externe) : lien "voir la galerie complète" ajouté en bas de la galerie réduite
# de La Maison (cf. build_page, clé 'notre-histoire').
GAL_LINK = {'fr': 'Voir la galerie complète', 'en': 'View the full gallery', 'es': 'Ver la galería completa',
            'it': 'Vedi la galleria completa', 'de': 'Zur vollständigen Galerie', 'ar': 'عرض المعرض الكامل',
            'zh': '查看完整图库', 'ko': '전체 갤러리 보기', 'ru': 'Смотреть всю галерею'}
# v8 §6 : la galerie de La Maison (.gal-sec) a été resserrée aux seules photos
# histoire/architecture/artisanat (11 sur 23) ; les 12 photos de suites qu'elle contenait
# auparavant (hors-sujet sur cette page, déjà visibles sur Suites & Chambres) sont conservées
# ici telles quelles pour que la page Galerie agrégée (build_gallery_page) ne perde aucune
# photo déjà publiée, en attendant sa refonte complète en galerie filtrable (v8 §12).
_legacy_pics_path = os.path.join(BUILD, 'data', 'legacy_histoire_room_pics.json')
LEGACY_HISTOIRE_ROOM_PICS = json.load(open(_legacy_pics_path, encoding='utf8')) if os.path.exists(_legacy_pics_path) else {}
# clé -> (dict surtitre, dict grand titre) ; une clé absente d'ici garde son bandeau inchangé
# (filet de sécurité, ex. 'services' qui n'est pas dans la liste du §4).
BAND_SIG = {
    'suites': (KICKER_SUITES, SIG_SUITES),
    'restaurant': (KICKER_RESTO, SIG_RESTO),
    'avis': (KICKER_AVIS, SIG_AVIS),
    'contact': (KICKER_CONTACT, SIG_CONTACT),
}

# page dédiée Offres & Séjours — lot consolidé §7 : 4 offres fixes, exclusivement sur devis.
# Contenu intégral dans offers_data.py (OD). OFFERS/NAV_LABEL conservés comme alias de
# compatibilité pour le nav (OD.NAV_LABEL) utilisé plus bas dans ce fichier.
OFFERS_NAV = OD.NAV_LABEL
# page dédiée Carnet de Fès : reprend telles quelles les excursions réelles déjà vendues et
# décrites sur l'ancienne page /services (titres + descriptions + photos originales), sans
# ajouter aucun contenu nouveau — simple mise en avant éditoriale de ce qui existe déjà.
CARNET = {
 'fr': ('Carnet de Fès', 'Au-delà du Riad'), 'en': ('The Fez Journal', 'Beyond the Riad'),
 'es': ('Cuaderno de Fez', 'Más allá del Riad'), 'it': ('Taccuino di Fès', 'Oltre il Riad'),
 'de': ('Fès-Notizbuch', 'Jenseits des Riads'), 'ar': ('دفتر فاس', 'ما وراء الرياض'),
 'zh': ('费斯札记', '里亚德之外'), 'ko': ('페스 노트', '리아드 너머'), 'ru': ('Блокнот Феса', 'За пределами риада'),
}
# v8 §14 (audit externe) : le Carnet de Fès ne distinguait pas les excursions réservables
# (contenu existant de /services) des articles éditoriaux. On ajoute 2 intitulés de section
# (nouveaux, 9 langues) et un premier article complet — sur un sujet déjà présent sur le
# site (l'excursion "Tanneries Chouara") mais traité ici en profondeur, avec des faits
# généraux sur Fès largement établis (classement UNESCO 1981, méthodes artisanales) plutôt
# que des informations propres au Riad.
CARNET_EXCURSIONS_H = {'fr': 'Excursions', 'en': 'Excursions', 'es': 'Excursiones', 'it': 'Escursioni',
                       'de': 'Ausflüge', 'ar': 'الرحلات', 'zh': '短途游览', 'ko': '투어', 'ru': 'Экскурсии'}
CARNET_ARTICLES_H = {'fr': 'Articles', 'en': 'Articles', 'es': 'Artículos', 'it': 'Articoli',
                     'de': 'Artikel', 'ar': 'مقالات', 'zh': '文章', 'ko': '아티클', 'ru': 'Статьи'}
CARNET_ARTICLE = {
 'fr': ('La tannerie Chouara, mille ans de savoir-faire à ciel ouvert',
        "À quelques pas de la médina, les cuves colorées de Chouara racontent l'un des plus vieux métiers de Fès.",
        ["Nichée au cœur de Fès el-Bali, la tannerie Chouara est l'une des trois tanneries historiques de la ville et l'une des plus anciennes au monde encore en activité. Les peaux y sont travaillées selon des méthodes restées pour l'essentiel inchangées depuis le Moyen Âge.",
         "Les cuves de pierre, remplies tour à tour de chaux, de fiente de pigeon puis de teintures naturelles (safran, indigo, grenade, henné), forment la mosaïque de couleurs que l'on observe depuis les terrasses environnantes — le meilleur point de vue pour comprendre ce savoir-faire sans gêner le travail des artisans, dans un quartier qui en vit encore aujourd'hui, transmis de génération en génération.",
         "La visite se fait toujours accompagnée d'un guide agréé, qui replace la tannerie dans l'histoire plus large de la médina de Fès, classée au patrimoine mondial de l'UNESCO depuis 1981."]),
 'en': ('The Chouara Tannery, a thousand years of open-air craftsmanship',
        "A few steps from the medina, Chouara's colourful vats tell the story of one of Fez's oldest trades.",
        ["Nestled in the heart of Fès el-Bali, the Chouara Tannery is one of the city's three historic tanneries and among the oldest still in operation in the world. Hides are still treated using methods that have remained largely unchanged since the Middle Ages.",
         "Stone vats, filled in turn with lime, pigeon droppings and then natural dyes (saffron, indigo, pomegranate, henna), form the mosaic of colours seen from the surrounding terraces — the best vantage point to take in the craft without disturbing the tanners, in a quarter still shaped by know-how passed down through generations.",
         "Visits are always guided by an accredited guide, who places the tannery within the wider history of the Medina of Fez, a UNESCO World Heritage Site since 1981."]),
 'es': ('La curtiduría de Chouara, mil años de artesanía al aire libre',
        'A pocos pasos de la medina, las tinas de colores de Chouara narran uno de los oficios más antiguos de Fez.',
        ["En el corazón de Fez el-Bali, la curtiduría de Chouara es una de las tres curtidurías históricas de la ciudad y una de las más antiguas del mundo aún en funcionamiento. Las pieles se siguen tratando con métodos que apenas han cambiado desde la Edad Media.",
         "Las tinas de piedra, llenadas sucesivamente de cal, excremento de paloma y luego tintes naturales (azafrán, índigo, granada, henna), forman el mosaico de colores que se observa desde las terrazas circundantes — el mejor mirador para apreciar el oficio sin molestar a los artesanos, en un barrio que aún vive de este saber hacer transmitido de generación en generación.",
         "La visita se realiza siempre con un guía acreditado, que sitúa la curtiduría en la historia más amplia de la medina de Fez, Patrimonio de la Humanidad por la UNESCO desde 1981."]),
 'it': ("La conceria Chouara, mille anni di maestria a cielo aperto",
        'A pochi passi dalla medina, le vasche colorate di Chouara raccontano uno dei mestieri più antichi di Fès.',
        ["Nel cuore di Fès el-Bali, la conceria Chouara è una delle tre concerie storiche della città e una delle più antiche al mondo ancora in attività. Le pelli vengono lavorate con metodi rimasti pressoché invariati dal Medioevo.",
         "Le vasche di pietra, riempite a turno di calce, guano di piccione e poi tinture naturali (zafferano, indaco, melograno, henné), formano il mosaico di colori che si osserva dalle terrazze circostanti — il punto di vista migliore per ammirare il mestiere senza disturbare gli artigiani, in un quartiere che vive ancora di questo sapere tramandato di generazione in generazione.",
         "La visita avviene sempre accompagnati da una guida accreditata, che inserisce la conceria nella storia più ampia della medina di Fès, Patrimonio dell'Umanità UNESCO dal 1981."]),
 'de': ('Die Gerberei Chouara – tausend Jahre Handwerk unter freiem Himmel',
        'Nur wenige Schritte von der Medina entfernt erzählen die bunten Becken von Chouara von einem der ältesten Gewerbe von Fès.',
        ["Im Herzen von Fès el-Bali gelegen, ist die Gerberei Chouara eine der drei historischen Gerbereien der Stadt und eine der ältesten noch aktiven Gerbereien der Welt. Die Häute werden dort mit Methoden bearbeitet, die sich seit dem Mittelalter kaum verändert haben.",
         "Die Steinbecken, abwechselnd gefüllt mit Kalk, Taubenkot und anschließend natürlichen Farbstoffen (Safran, Indigo, Granatapfel, Henna), bilden das Farbenmosaik, das man von den umliegenden Terrassen aus beobachten kann – der beste Aussichtspunkt, um das Handwerk zu erleben, ohne die Gerber bei der Arbeit zu stören, in einem Viertel, das noch immer von diesem über Generationen weitergegebenen Wissen lebt.",
         "Der Besuch erfolgt stets in Begleitung eines zugelassenen Reiseführers, der die Gerberei in die größere Geschichte der Medina von Fès einordnet, die seit 1981 zum UNESCO-Weltkulturerbe zählt."]),
 'ar': ('دباغة الشوارة... ألف عام من الحرفة تحت السماء المفتوحة',
        'على بعد خطوات من المدينة العتيقة، تروي أحواض الشوارة الملوّنة قصة واحدة من أقدم حرف فاس.',
        ["تقع دباغة الشوارة في قلب فاس البالي، وهي إحدى الدباغات التاريخية الثلاث بالمدينة، ومن أقدم الدباغات في العالم التي لا تزال تعمل حتى اليوم. وتُعالَج الجلود فيها وفق أساليب لم تتغيّر كثيرًا منذ العصور الوسطى.",
         "تُملأ الأحواض الحجرية بالتناوب بالجير وفضلات الحمام ثم بالأصباغ الطبيعية (الزعفران والنيلة والرمان والحناء)، لتشكّل تلك الفسيفساء الملوّنة التي تُشاهَد من الشرفات المحيطة — وهي أفضل موقع لمتابعة هذه الحرفة دون إزعاج الدبّاغين، في حيّ لا يزال يعيش على هذا الموروث المتناقَل من جيل إلى جيل.",
         "وتتم الزيارة دائمًا برفقة مرشد معتمد، يضع الدباغة في سياق تاريخ مدينة فاس الأوسع، المصنّفة تراثًا عالميًا لدى اليونسكو منذ عام 1981."]),
 'zh': ('舒瓦拉皮革染坊：千年露天手艺',
        '距古城仅几步之遥，舒瓦拉五彩斑斓的染池诉说着费斯最古老的手艺之一。',
        ["舒瓦拉染坊坐落于费斯古城（Fès el-Bali）中心，是城中三大历史染坊之一，也是世界上仍在运作的最古老染坊之一。这里处理皮革的方法，自中世纪以来几乎未曾改变。",
         "石制染池依次盛放石灰、鸽粪，再注入天然染料（藏红花、靛蓝、石榴、散沫花），形成从周围露台望去的斑斓色彩——这是欣赏这门手艺又不打扰匠人工作的最佳位置，这里的街区至今仍依靠代代相传的技艺维系。",
         "参观总是由持证导游陪同，他们会将染坊置于费斯古城更宏大的历史脉络中介绍——这座古城自1981年起被联合国教科文组织列为世界遗产。"]),
 'ko': ('슈아라 무두질 공방, 노천에서 이어지는 천 년의 기술',
        '메디나에서 몇 걸음 떨어진 곳, 슈아라의 색색 염색통은 페스에서 가장 오래된 수공예 중 하나를 들려줍니다.',
        ["페스 엘-발리 중심부에 자리한 슈아라 무두질 공방은 도시의 세 역사적 무두질 공방 중 하나이며, 세계에서 지금도 운영 중인 가장 오래된 곳 중 하나입니다. 이곳에서는 중세 이후 거의 변하지 않은 방식으로 가죽을 다듬습니다.",
         "돌로 만든 통에는 차례로 석회, 비둘기 배설물, 그리고 천연 염료(사프란, 인디고, 석류, 헤나)가 채워져 주변 테라스에서 바라보는 색색의 모자이크를 이룹니다 — 장인들의 작업을 방해하지 않으면서 이 기술을 감상할 수 있는 최적의 장소이며, 이 동네는 여전히 대대로 전해지는 이 기술로 살아갑니다.",
         "방문은 항상 공인 가이드와 동행하며, 가이드는 이 무두질 공방을 1981년부터 유네스코 세계유산으로 등재된 페스 메디나의 더 큰 역사 속에 자리매김해 줍니다."]),
 'ru': ('Дубильня Шуара: тысяча лет ремесла под открытым небом',
        'В нескольких шагах от медины разноцветные чаны Шуары рассказывают об одном из старейших ремёсел Феса.',
        ["Дубильня Шуара расположена в самом сердце Фес-эль-Бали и является одной из трёх исторических дубилен города, а также одной из старейших в мире, действующих и поныне. Кожу здесь обрабатывают способами, почти не менявшимися со времён Средневековья.",
         "Каменные чаны поочерёдно заполняют известью, голубиным помётом, а затем натуральными красителями (шафраном, индиго, гранатом, хной) — так рождается мозаика цветов, которую можно увидеть с окрестных террас: лучшая точка обзора, позволяющая наблюдать за ремеслом, не мешая мастерам, в квартале, который до сих пор живёт этим мастерством, передаваемым из поколения в поколение.",
         "Посещение всегда проходит в сопровождении аккредитованного гида, который рассказывает о дубильне в контексте истории медины Феса — объекта Всемирного наследия ЮНЕСКО с 1981 года."]),
}

# ---------------------------------------------------------------- lecture des sources
def lang_dir(l): return SRC if l == 'fr' else os.path.join(SRC, l)
def page_path(l, slug=None):
    p = lang_dir(l) if slug is None else os.path.join(lang_dir(l), slug)
    return os.path.join(p, 'index.html')
def read(l, slug=None):
    p = page_path(l, slug)
    return open(p, encoding='utf8').read() if os.path.exists(p) else None
_soup = {}
def soup(l, slug=None):
    k = (l, slug)
    if k not in _soup:
        t = read(l, slug)
        _soup[k] = BeautifulSoup(t, 'html.parser') if t else None
    return _soup[k]
def inner(el): return ''.join(str(c) for c in el.contents) if el else ''
def text(el): return el.get_text(' ', strip=True) if el else ''

def split_page(h):
    """Découpe une page source en morceaux réutilisables."""
    d = {}
    m = re.search(r'<html lang="([^"]+)" dir="([^"]+)">', h); d['lang'], d['dir'] = m.group(1), m.group(2)
    m = re.search(r'<head>(.*?)</head>', h, re.S); head = m.group(1)
    d['title'] = re.search(r'<title>.*?</title>', head).group(0)
    d['desc'] = (re.search(r'<meta name="description"[^>]*>', head) or [''])[0] if re.search(r'<meta name="description"[^>]*>', head) else ''
    d['links'] = ''.join(re.findall(r'<link rel="(?:canonical|alternate)"[^>]*>', head))
    d['body'] = re.search(r'<body class="([^"]*)"', h).group(1)
    d['logo'] = re.search(r'<a class="logo" href="([^"]*)">', h).group(1)
    nav = re.search(r'<nav class="nav">(.*?)</nav>', h, re.S).group(1)
    d['nav'] = [(m[0], H.unescape(m[2])) for m in re.findall(r'<a href="([^"]*)"( class="active" aria-current="page")?>(.*?)</a>', nav)]
    def _slug(h):
        x = h.rstrip('/').split('/')[-1]
        return 'home' if x in ('', d['lang']) else x
    d['nav'] = [(h, NAV[d['lang']].get(_slug(h), t)) for h, t in d['nav']]
    d['flags'] = re.findall(r'<a href="([^"]*)" class="flag( on)?" title="[^"]*" hreflang="([^"]*)"', h)
    m = re.search(r'<a class="book" href="[^"]*"[^>]*>(.*?)</a>', h, re.S); d['book'] = m.group(1)
    d['main'] = re.search(r'<main>(.*?)</main>', h, re.S).group(1)
    f = re.search(r'<footer class="ftr">(.*?)</footer>', h, re.S).group(1)
    d['f_addr'] = re.search(r'<div class="ftr-col addr">(.*?)</div>', f, re.S).group(1)
    news = re.search(r'<div class="ftr-col news">(.*?)</div>', f, re.S).group(1)
    d['f_news_t'] = re.search(r'<p>(.*?)</p>', news).group(1)
    d['f_ph'] = FTR_NEWS_PLACEHOLDER.get(d['lang'], re.search(r'placeholder="([^"]*)"', news).group(1))
    d['f_btn'] = re.search(r'<button type="submit">(.*?)</button>', news).group(1)
    d['f_ok'] = re.search(r'<p class="ok" hidden>(.*?)</p>', news).group(1)
    d['f_ctc'] = re.search(r'<a class="ctc" href="([^"]*)">(.*?)</a>', f)
    d['f_ctc'] = (d['f_ctc'].group(1), d['f_ctc'].group(2))
    d['f_copy'] = re.search(r'<p class="copy">(.*?)</p>', f).group(1).replace('2020', '2026')
    d['f_social'] = re.findall(r'<a href="(https://(?:www\.tripadvisor|www\.facebook|www\.instagram)[^"]*)"[^>]*><img src="([^"]*)" alt="([^"]*)"', f)
    d['tail'] = h.split('</footer>')[1]
    return d

# ---------------------------------------------------------------- composants
def flag_url(l): return f'/assets/flags/{FLAG[l]}.png'

def header(d, solid, active_href):
    cur = d['lang']
    # v6 : « Nos Services » sort du menu principal, remplacé par Bien-être / Expériences,
    # qui pointent vers leurs pages dédiées (plus des ancres d'accueil).
    core = [(h, t) for h, t in d['nav'] if not re.search(r'/(covid-19|f.s-gourmet|services)$', h)]
    pre = '' if cur == 'fr' else f'/{cur}'
    home_href = pre if pre else '/'
    extra = [(pre + '/bien-etre', WELLBEING[cur][0]), (pre + '/experiences', EXPERIENCES[cur][0])]
    i = next((n for n, (h, t) in enumerate(core) if h.rstrip('/').endswith('suites-chambres-1')), len(core) - 1) + 1
    core = core[:i] + extra + core[i:]
    nav = ''.join(f'<a href="{h}"{" class=active aria-current=page" if h == active_href else ""}>{H.escape(t)}</a>'.replace('class=active aria-current=page', 'class="active" aria-current="page"') for h, t in core)
    langs = {hl: (href, on) for href, on, hl in d['flags']}
    items, chips = '', ''
    for l in LANGS:
        href, on = langs[l]
        cls = ' class="on"' if on else ''
        items += f'<a href="{href}" hreflang="{l}" lang="{l}"{cls}><img src="{flag_url(l)}" alt="" width="24" height="24"><span>{NATIVE[l]}</span></a>'
        chips += f'<a href="{href}" hreflang="{l}" lang="{l}"{cls}><img src="{flag_url(l)}" alt="" width="20" height="20">{NATIVE[l]}</a>'
    langbtn = f'<button class="lang-b" type="button" aria-haspopup="true" aria-expanded="false" aria-label="{NATIVE[cur]}"><img src="{flag_url(cur)}" alt="" width="20" height="20"><span>{cur.upper()}</span>{ICON_SVG["chev"]}</button>'
    return f'''<a class="skip" href="#main">⇩</a>
<header class="hdr{" solid" if solid else ""}"><div class="hdr-in">
<a class="logo" href="{d['logo']}" aria-label="Le Grand Alcazar"><img src="/assets/media/a0420c_011a87d4883b44b4bb8ab301d964b423_mv2.png" alt="Logo Le Grand Alcazar" width="1600" height="1302"></a>
<nav class="nav" aria-label="Menu">{nav}</nav>
<div class="tools">
<div class="lang">{langbtn}<div class="lang-m" role="menu">{items}</div></div>
<a class="book" href="{HOT}" target="_blank" rel="noopener">{d['book']}</a>
</div>
<button class="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>
<div class="mnav" id="mnav">{''.join(f'<a href="{h}"{" class=active" if h == active_href else ""}>{H.escape(t)}</a>' for h, t in core).replace('class=active', 'class="active"')}<a class="btn hot" href="{HOT}" target="_blank" rel="noopener">{d['book']}</a><div class="mlang">{chips}</div></div>'''

# v8 §17 (audit externe) : le footer ne comportait aucun lien de navigation (mandatory).
# On ajoute 2 colonnes de liens réels vers les pages existantes (en-têtes traduits, 9
# langues) — sans la page Offres & Séjours, volontairement non publiée (cf. §13).
FTR_NAV_H = {
 'fr': ('Découvrir', 'Votre séjour'), 'en': ('Explore', 'Your stay'),
 'es': ('Descubrir', 'Su estancia'), 'it': ('Scoprire', 'Il vostro soggiorno'),
 'de': ('Entdecken', 'Ihr Aufenthalt'), 'ar': ('استكشف', 'إقامتكم'),
 'zh': ('探索', '您的住宿'), 'ko': ('둘러보기', '당신의 숙박'), 'ru': ('Исследовать', 'Ваше пребывание'),
}
# v8 §4 (finalisation) : intitulés spécifiques au footer uniquement (le menu principal
# garde "La Table" / "Avis" tels quels — portée volontairement limitée au footer).
FTR_SAVEURS = {
 'fr': 'Saveurs de Fès', 'en': 'Flavours of Fez', 'es': 'Sabores de Fez', 'it': 'Sapori di Fes',
 'de': 'Aromen von Fès', 'ar': 'نكهات فاس', 'zh': '非斯风味', 'ko': '페스의 맛', 'ru': 'Вкусы Феса',
}
FTR_AVIS = {
 'fr': 'Avis & Distinctions', 'en': 'Reviews & Awards', 'es': 'Opiniones y Distinciones',
 'it': 'Recensioni e Riconoscimenti', 'de': 'Bewertungen & Auszeichnungen', 'ar': 'التقييمات والتكريمات',
 'zh': '评价与荣誉', 'ko': '후기 & 수상', 'ru': 'Отзывы и награды',
}
FTR_RESERVER = {
 'fr': 'Réserver', 'en': 'Book now', 'es': 'Reservar', 'it': 'Prenota',
 'de': 'Jetzt buchen', 'ar': 'احجزوا الآن', 'zh': '立即预订', 'ko': '지금 예약', 'ru': 'Забронировать',
}
FTR_NEWS_TAGLINE = {
 'fr': "Nos invitations, nos offres privilégiées et nos carnets d'inspiration pour découvrir Fès autrement.",
 'en': "Exclusive invitations, special offers, and inspiration for discovering Fez in a whole new way.",
 'es': "Nuestras invitaciones, nuestras ofertas exclusivas y nuestros cuadernos de inspiración para descubrir Fez de otra manera.",
 'it': "I nostri inviti, le nostre offerte esclusive e i nostri quaderni d'ispirazione per scoprire Fes in modo diverso.",
 'de': "Unsere Einladungen, unsere exklusiven Angebote und unsere Inspirationshefte, um Fès auf andere Weise zu entdecken.",
 'ar': "دعواتنا وعروضنا الحصرية ودفاتر إلهامنا لاكتشاف فاس بطريقة مختلفة.",
 'zh': "我们的邀请、专属优惠以及灵感手记，带您以不同方式探索非斯。",
 'ko': "페스를 색다르게 발견할 수 있는 초대, 특별 혜택, 그리고 영감 노트를 보내드립니다.",
 'ru': "Наши приглашения, эксклюзивные предложения и записные книжки вдохновения, чтобы открыть Фес по-новому.",
}
# Ajustement du 30/11/2026 (retour Othmane) : le placeholder d'origine ("Saisissez votre
# adresse e-mail*") était trop long et se faisait tronquer dans le champ newsletter.
# Remplacé par une version courte, centralisée ici plutôt que ré-écrite dans les pages
# sources de chaque langue. Texte éditorial inchangé par ailleurs (titre, tagline, bouton).
FTR_NEWS_PLACEHOLDER = {
 'fr': "Votre adresse e-mail", 'en': "Your email address", 'es': "Su dirección de correo",
 'it': "Il vostro indirizzo e-mail", 'de': "Ihre E-Mail-Adresse", 'ar': "بريدكم الإلكتروني",
 'zh': "您的电子邮箱", 'ko': "이메일 주소", 'ru': "Ваш адрес эл. почты",
}

def footer(d):
    l = d['lang']
    sub = ''
    soc = ''.join(f'<a class="s" href="{u}" target="_blank" rel="noopener" aria-label="{a}"><img src="{i}" alt="" width="22" height="22"></a>' for u, i, a in d['f_social'])
    ps = re.findall(r'<p>(.*?)</p>', d['f_addr'], re.S)
    addr = re.sub(r'^.*?<br\s*/?>', '', ps[0], flags=re.S).strip()
    tel = re.search(r'<a [^>]*>.*?</a>', ps[1], re.S).group(0)
    mail = re.search(r'<a [^>]*>.*?</a>', ps[2], re.S).group(0)
    ic = lambda p: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
    I_PIN = ic('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>')
    I_TEL = ic('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A15 15 0 0 1 3 6a2 2 0 0 1 2-2z"/>')
    I_MAIL = ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>')
    pre = '' if l == 'fr' else f'/{l}'
    U = lambda slug: (pre if pre else '/') if slug == 'home' else f'{pre}/{slug}'
    nav_by_slug = {}
    for h, t in d['nav']:
        x = h.rstrip('/').split('/')[-1]
        sl = 'home' if x in ('', l) else x
        nav_by_slug[sl] = (h, t)
    def flink(slug, label=None, href=None):
        hh, tt = nav_by_slug.get(slug, (None, None))
        hh = href or hh or U(slug)
        tt = label or tt or slug
        return f'<a href="{hh}">{H.escape(tt)}</a>'
    col1_h, col2_h = FTR_NAV_H.get(l, FTR_NAV_H['fr'])
    nav1 = ''.join([
        flink('notre-histoire'),
        flink('suites-chambres-1'),
        flink('bien-etre', WELLBEING[l][0], U('bien-etre')),
        flink('experiences', EXPERIENCES[l][0], U('experiences')),
        flink('restaurant', FTR_SAVEURS.get(l, FTR_SAVEURS['fr'])),
        flink('galerie', GALLERY[l][0], U('galerie')),
        flink('offres-et-sejours', OFFERS_NAV[l], U('offres-et-sejours')),
    ])
    nav2 = ''.join([
        flink('commentaires-et-distinctions', FTR_AVIS.get(l, FTR_AVIS['fr'])),
        flink('carnet-de-fes', CARNET[l][0], U('carnet-de-fes')),
        flink('contact'),
        f'<a href="{HOT}" target="_blank" rel="noopener">{H.escape(FTR_RESERVER.get(l, FTR_RESERVER["fr"]))}</a>',
        flink('home'),
    ])
    ftr_nav = f'<div class="ftr-col ftrnav"><p class="ftrh">{H.escape(col1_h)}</p><nav>{nav1}</nav></div><div class="ftr-col ftrnav"><p class="ftrh">{H.escape(col2_h)}</p><nav>{nav2}</nav></div>'
    priv_mention = priv_footer_mention_html(l, U)
    # cahier v8 §4/§5/§7/§8 : rangée de liens légaux (mentions légales, CGV, confidentialité,
    # cookies + ouverture du gestionnaire de préférences) — nouvelle, absente de l'ancien site.
    legal_links = (
        f'<a href="{U("mentions-legales")}">{H.escape(LD.FOOTER_LEGAL_MENTIONS[l])}</a>'
        f'<a href="{U("conditions-generales-de-vente")}">{H.escape(LD.FOOTER_LEGAL_CGV[l])}</a>'
        f'<a href="{U("politique-de-confidentialite")}">{H.escape(LD.FOOTER_LEGAL_CONFIDENTIALITE[l])}</a>'
        f'<a href="{U("politique-de-cookies")}">{H.escape(LD.FOOTER_LEGAL_COOKIES[l])}</a>'
        f'<button type="button" class="link cookie-manage" data-cookie-manage>{H.escape(LD.FOOTER_LEGAL_MANAGE_COOKIES[l])}</button>'
    )
    ftr_legal = f'<div class="ftr-legal"><p class="ftrh">{H.escape(LD.FOOTER_LEGAL_H[l])}</p><nav>{legal_links}</nav></div>'
    return f'''<footer class="ftr"><div class="ftr-in">
<div class="ftr-col"><a class="flogo" href="{d['logo']}" aria-label="Le Grand Alcazar"><img src="/assets/media/a0420c_011a87d4883b44b4bb8ab301d964b423_mv2.png" alt="" width="1600" height="1302" loading="lazy"></a></div>
{ftr_nav}
<div class="ftr-col news"><p>{d['f_news_t']}</p><p class="ftr-news-tag">{H.escape(FTR_NEWS_TAGLINE.get(l, FTR_NEWS_TAGLINE["fr"]))}</p>
<form class="newsletter" action="/api/subscribe.php" method="post"><input type="email" name="email" placeholder="{d['f_ph']}" required aria-label="{d['f_ph']}"><button type="submit">{d['f_btn']}</button><input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true"></form>
<p class="ok" hidden>{d['f_ok']}</p></div>
<div class="ftr-col"><div class="soc">{soc}</div></div>
<div class="ftr-info"><address><span class="it">{I_PIN}<span>{addr}</span></span><span class="it">{I_TEL}{tel}</span><span class="it">{I_MAIL}{mail}</span></address><a class="ctc" href="{d['f_ctc'][0]}">{d['f_ctc'][1]}</a></div>
{priv_mention}
{ftr_legal}
<div class="ftr-sub"><p class="copy">{d['f_copy']}</p></div>
</div></footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICON_SVG['wa']}</a>
<div class="stick"><a class="btn hot" href="{HOT}" target="_blank" rel="noopener">{d['book']}</a><a class="w" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICON_SVG['wa']}</a></div>'''

def head(d, page_key, active_url, page_image=None):
    desc = d['desc']
    title_txt = re.sub(r'</?title>', '', d['title'])
    # SEO v7 §20 : Open Graph complet par page (au lieu d'un og:title/og:image génériques
    # partagés par toutes les pages) — og:description et og:url repris des valeurs déjà
    # calculées pour cette page (aucun texte nouveau), og:image la vraie photo de la page
    # quand elle existe (repli sur l'image générique sinon), og:locale dérivé de la langue
    # réelle de la page (codes ISO standards, pas une donnée propre à l'établissement).
    desc_m = re.search(r'content="([^"]*)"', desc)
    og_desc = H.escape(H.unescape(desc_m.group(1))) if desc_m else ''
    can_m = re.search(r'<link rel="canonical" href="([^"]*)">', d['links'])
    og_url = can_m.group(1) if can_m else ''
    if page_image:
        og_image = page_image if page_image.startswith('http') else f'https://www.legrandalcazar.com{page_image}'
    else:
        og_image = 'https://www.legrandalcazar.com/assets/img/og.jpg'
    OG_LOCALE = {'fr': 'fr_FR', 'en': 'en_US', 'es': 'es_ES', 'it': 'it_IT', 'de': 'de_DE',
                 'ar': 'ar_MA', 'zh': 'zh_CN', 'ko': 'ko_KR', 'ru': 'ru_RU'}
    locale = OG_LOCALE.get(d['lang'], 'fr_FR')
    locale_alt = ''.join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[x]}">' for x in LANGS if x != d['lang'])
    og_title = H.escape(H.unescape(title_txt))
    og = (f'<meta property="og:type" content="website"><meta property="og:site_name" content="Le Grand Alcazar">'
          f'<meta property="og:locale" content="{locale}">{locale_alt}'
          f'<meta property="og:title" content="{og_title}">'
          + (f'<meta property="og:description" content="{og_desc}">' if og_desc else '')
          + (f'<meta property="og:url" content="{og_url}">' if og_url else '')
          + f'<meta property="og:image" content="{og_image}">'
          + '<meta name="twitter:card" content="summary_large_image">'
          + f'<meta name="twitter:title" content="{og_title}">'
          + (f'<meta name="twitter:description" content="{og_desc}">' if og_desc else ''))
    # audit SEO (phase 8/N) : x-default absent de toutes les pages réelles d'origine (Wix) —
    # on l'ajoute systématiquement, dérivé de la version FR déjà présente, sans rien inventer.
    if 'hreflang="x-default"' not in d['links']:
        m = re.search(r'<link rel="alternate" hreflang="fr" href="([^"]*)">', d['links'])
        if m:
            d['links'] += f'<link rel="alternate" hreflang="x-default" href="{m.group(1)}">'
    ld = ''
    if page_key == 'home':
        ld = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"Hotel","name":"Le Grand Alcazar - Riad","url":"https://www.legrandalcazar.com/","image":"https://www.legrandalcazar.com/assets/img/og.jpg","telephone":"+212662460760","email":"legrandalcazar@gmail.com","address":{"@type":"PostalAddress","streetAddress":"15, Derb El Guebbas, Batha","addressLocality":"Fès","postalCode":"30110","addressCountry":"MA"},"geo":{"@type":"GeoCoordinates","latitude":34.059989,"longitude":-4.9799971},"sameAs":["https://www.facebook.com/legrandalcazar/","https://www.instagram.com/legrandalcazar/"],"checkinTime":"14:00","petsAllowed":false}</script>'''
        ld = ld.replace(',"checkinTime":"14:00","petsAllowed":false', '')  # on n'invente pas d'horaires
    return f'''<!DOCTYPE html>
<html lang="{d['lang']}" dir="{d['dir']}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1,viewport-fit=cover">
{d['title']}{d['desc']}
{'<meta name="robots" content="noindex, nofollow, noarchive">' if PREVIEW else ''}
<meta name="theme-color" content="#131B3B">
{d['links']}
{og}
<link rel="icon" type="image/png" sizes="48x48" href="/assets/img/favicon-48.png"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=DM+Sans:wght@400;500;600;700&family=Noto+Sans+Arabic:wght@300;400;500;600;700&display=swap" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=DM+Sans:wght@400;500;600;700&family=Noto+Sans+Arabic:wght@300;400;500;600;700&display=swap"></noscript>
<script>document.documentElement.classList.add('js')</script>
<link rel="stylesheet" href="/css/style.css?v={VER}">{ld}</head>
<body class="{d['body']}{' preview' if PREVIEW else ''}">
{'<div class="preview-banner">APERÇU DE TRAVAIL — PAS LA VERSION EN LIGNE — NE PAS INDEXER</div>' if PREVIEW else ''}
'''

# v7 (audit externe §5, direction artistique) : famille de bandeau par page, pour sortir
# de la formule répétée « photo + filtre bleu + titre centré » sur toutes les pages
# intérieures. 'a' = Immersif, 'b'/'b-r' = Éditorial (b-r : photo à droite, pour alterner
# d'une page à l'autre), 'c' = Photographique. Toute clé absente garde l'ancien ph-img
# (filet de sécurité — comportement inchangé, zéro régression pour les pages non listées).
BAND_FAMILY = {
    'histoire': 'a',
    'suites': 'c',
    'restaurant': 'b',
}
# Les pages construites par leurs propres fonctions (bien-être, expériences, galerie,
# offres-et-séjours, carnet de Fès) appliquent directement les mêmes classes CSS plus bas
# dans ce fichier (build_extra_page, build_gallery_page, build_offers_page, build_carnet_page) —
# elles ne passent pas par page_head_band().

def breadcrumb_ld(l, label, url):
    """SEO v7 §20 : BreadcrumbList pour les pages construites par leurs fonctions dédiées
    (Bien-être, Expériences, Galerie, Offres & Séjours, Carnet de Fès), qui ne passent pas
    par build_page(). Mêmes règles que pour les autres pages : aucune URL/texte inventé."""
    pre = '' if l == 'fr' else f'/{l}'
    home_item = f'https://www.legrandalcazar.com{pre}/'
    crumb_ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': NAV[l].get('home', 'Accueil'), 'item': home_item},
        {'@type': 'ListItem', 'position': 2, 'name': label, 'item': url},
    ]}
    return f'<script type="application/ld+json">{json.dumps(crumb_ld, ensure_ascii=False)}</script>'

def _band_photo_html(img, alt=''):
    st, pre = responsive_band(img)
    # pour les familles b/c, la photo est un vrai <img> (pas un ::before CSS) : meilleure
    # légibilité du HTML, et le preload existant continue de cibler le bon fichier.
    m = re.search(r"--bg:url\(([^)]*)\)", st)
    desktop = m.group(1) if m else img
    return f'<div class="ph-photo"><img src="{desktop}" alt="{H.escape(alt)}" fetchpriority="high"></div>', pre

def page_head_band(key, main):
    """Sort le(s) titre(s) de la section pour en faire un bandeau de page.
    Retourne (bandeau, main_sans_titre, preload_html, img) — preload_html contient les deux
    <link rel=preload> (mobile/desktop) de l'image de bandeau, cf. responsive_band() ; img est
    le chemin de la photo réelle du bandeau (ou None), réutilisé pour l'Open Graph (§20 v7)."""
    fam = BAND_FAMILY.get(key)
    m = re.search(r'<div class="serv-hero">(.*?)</div>', main, re.S)
    if m:  # services : le titre + l'image existante deviennent le bandeau
        h1 = re.search(r'<h1>(.*?)</h1>', m.group(1)).group(1)
        img = re.search(r'<img src="([^"]*)"', m.group(1)).group(1)
        main = main.replace(m.group(0), '')
        st, pre = responsive_band(img)
        return f'<header class="pagehead ph-img"{st}><i class="orn c"></i><h1>{h1}</h1></header>', main, pre, img
    m = re.search(r'<div class="titles">(.*?)</div>', main, re.S)
    if m:  # histoire : RIAD / HOTEL-BOUTIQUE / RESTAURANT — Type A (Immersif)
        main = main.replace(m.group(0), '')
        img = BAND['histoire']
        st, pre = responsive_band(img)
        return f'<header class="pagehead ph-a"{st}><div class="ph-in"><i class="orn c"></i><div class="titles">{m.group(1)}</div></div></header>', main, pre, img
    # v8 §4 : signature éditoriale — un <p class="kicker"> optionnel, injecté juste avant le
    # <h1> (cf. H1KEY/PAGEH1/KICKER plus bas), est capturé avec lui et reporté dans le bandeau.
    m = re.search(r'(?:<p class="kicker">(.*?)</p>\s*)?<h1>(.*?)</h1>', main)
    if not m: return '', main, '', None
    kick_html = f'<p class="kicker">{m.group(1)}</p>' if m.group(1) else ''
    h1_html = m.group(2)
    main = main.replace(m.group(0), '', 1)
    img = BAND.get(key)
    if fam in ('b', 'b-r') and img:
        photo_html, pre = _band_photo_html(img, re.sub('<[^>]+>', '', h1_html))
        rcls = ' ph-b-r' if fam == 'b-r' else ''
        band = (f'<header class="pagehead ph-b{rcls}"><div class="ph-grid">'
                f'<div class="ph-txt"><i class="orn c"></i>{kick_html}<h1>{h1_html}</h1></div>{photo_html}</div></header>')
        return band, main, pre, img
    if fam == 'c' and img:
        photo_html, pre = _band_photo_html(img, re.sub('<[^>]+>', '', h1_html))
        band = f'<header class="pagehead ph-c"><i class="orn c"></i>{kick_html}<h1>{h1_html}</h1>{photo_html}</header>'
        return band, main, pre, img
    cls = 'pagehead ph-img' if img else 'pagehead'
    st, pre = (responsive_band(img) if img else ('', ''))
    return f'<header class="{cls}"{st}><i class="orn c"></i>{kick_html}<h1>{h1_html}</h1></header>', main, pre, img

# Photos réelles existantes (scrapées de l'ancienne page « Nos Services », déjà en ligne), dont
# les légendes d'origine (data-t/data-d) correspondent authentiquement aux plats du nouveau
# contenu §2 — aucune photo nouvelle, aucun recadrage de légende inventé. Cahier §9.
_RESTO_CURATED_PHOTOS = [
    ('/assets/media/lga-table-hotes.jpg',
     _t('Table dressée pour le dîner, dans une alcôve du riad.', 'The table set for dinner, in one of the riad’s alcoves.',
        'Mesa dispuesta para la cena, en una alcoba del riad.', 'Tavola apparecchiata per la cena, in un’alcova del riad.',
        'Der zum Abendessen gedeckte Tisch in einer Alkoven-Nische des Riads.', 'طاولة العشاء المُعدّة في إحدى غرف الرياض.',
        '为晚餐布置的餐桌，位于里亚德的一处凹室。', '리아드의 알코브 공간에 차려진 저녁 식사 테이블.',
        'Накрытый к ужину стол в одной из ниш риада.')),
    ('/assets/media/lga-table-salon.jpg',
     _t('Service à table, entre zellige et mobilier traditionnel.', 'Table service amid zellige tilework and traditional furniture.',
        'Servicio de mesa entre zellige y mobiliario tradicional.', 'Servizio al tavolo tra zellige e mobili tradizionali.',
        'Tischservice inmitten von Zellige-Fliesen und traditionellem Mobiliar.', 'خدمة المائدة وسط الزليج والأثاث التقليدي.',
        '瓷砖拼花与传统家具映衬下的餐桌服务。', '젤리지 타일과 전통 가구 속에서 펼쳐지는 테이블 서비스.',
        'Сервировка стола среди зеллиджа и традиционной мебели.')),
    ('/assets/media/lga-petit-dejeuner-patio.jpg',
     _t('Petit-déjeuner au bord du bassin du patio.', 'Breakfast by the patio pool.',
        'Desayuno junto al estanque del patio.', 'Colazione accanto alla vasca del patio.',
        'Frühstück am Wasserbecken des Patios.', 'فطور بجانب بركة الصحن.',
        '庭院水池畔的早餐时光。', '파티오 연못 곁에서 즐기는 아침 식사.',
        'Завтрак у бассейна патио.')),
    ('/assets/media/a0420c_068dca474c824e65a9acac7b3c64701b_mv2.jpg',
     _t("Assortiment d'entrées marocaines préparées avec passion.",
        "An assortment of Moroccan starters, prepared with passion.",
        "Un surtido de entrantes marroquíes, preparados con pasión.",
        "Un assortimento di antipasti marocchini, preparati con passione.",
        "Eine Auswahl marokkanischer Vorspeisen, mit Leidenschaft zubereitet.",
        "تشكيلة من المقبلات المغربية المُعدّة بشغف.", "一系列用心烹制的摩洛哥前菜。",
        "정성스럽게 준비한 모로코 전채 요리 모음.", "Ассорти марокканских закусок, приготовленных с любовью.")),
    ('/assets/media/lga-salade.jpg',
     _t('Salade colorée, parmi la diversité des entrées marocaines.', 'A colourful salad, among the variety of Moroccan starters.',
        'Ensalada colorida, entre la diversidad de entrantes marroquíes.', 'Insalata colorata, tra la varietà degli antipasti marocchini.',
        'Bunter Salat, inmitten der Vielfalt marokkanischer Vorspeisen.', 'سلطة ملونة من بين تنوع المقبلات المغربية.',
        '色彩缤纷的沙拉，摩洛哥多样前菜之一。', '다채로운 모로코 전채 요리 중 하나인 색감 가득한 샐러드.',
        'Яркий салат среди разнообразия марокканских закусок.')),
    ('/assets/media/a0420c_0044bfbf11c24fc0bd8ffbe1ccf9c221_mv2.jpg',
     _t('Boulettes de viande (kefta) à la sauce tomate.', 'Meatballs (kefta) in tomato sauce.',
        'Albóndigas (kefta) en salsa de tomate.', 'Polpette (kefta) in salsa di pomodoro.',
        'Hackfleischbällchen (Kefta) in Tomatensauce.', 'كفتة باللحم بصلصة الطماطم.',
        '番茄酱肉丸（Kefta）。', '토마토 소스 미트볼(케프타).', 'Фрикадельки (кефта) в томатном соусе.')),
    ('/assets/media/a0420c_c80e9efa578c4df9b666e792db03f09a_mv2.jpg',
     _t('Tajine d’agneau aux pruneaux.', 'Lamb tagine with prunes.', 'Tajín de cordero con ciruelas pasas.',
        'Tajine di agnello alle prugne.', 'Lamm-Tajine mit Pflaumen.', 'طاجين الحمل بالبرقوق.',
        '李子炖羊肉塔吉锅。', '자두를 곁들인 양고기 타진.', 'Тажин из баранины с черносливом.')),
    ('/assets/media/lga-tajine-pruneaux.jpg',
     _t('Tajine mijoté, servi dans sa vaisselle traditionnelle.', 'A slow-cooked tajine, served in its traditional dish.',
        'Tajín cocinado a fuego lento, servido en su vajilla tradicional.', 'Tajine cotto lentamente, servito nel suo piatto tradizionale.',
        'Langsam geschmorte Tajine, serviert im traditionellen Tongeschirr.', 'طاجين مطهو ببطء، يُقدَّم في إنائه التقليدي.',
        '慢炖塔吉锅菜肴，盛放于传统器皿中。', '전통 그릇에 담겨 나오는 은근히 졸인 타진.',
        'Тажин долгого томления, поданный в традиционной посуде.')),
    ('/assets/media/lga-tajine-tomate.jpg',
     _t('Tajine mijoté à la tomate, à la façon marocaine.', 'A tomato-based tajine, cooked the Moroccan way.',
        'Tajín de tomate, cocinado a la manera marroquí.', 'Tajine al pomodoro, cotto alla maniera marocchina.',
        'Tomaten-Tajine nach marokkanischer Art.', 'طاجين بالطماطم على الطريقة المغربية.',
        '摩洛哥风味番茄塔吉锅。', '모로코식으로 조리한 토마토 타진.',
        'Тажин с томатами, приготовленный по-марокkански.')),
    ('/assets/media/a0420c_07c2111253d04245b53d9efc4213e497_mv2.jpg',
     _t('Jawhara — la pastilla au lait, dessert fassi par excellence.',
        'Jawhara — milk pastilla, the quintessential Fassi dessert.',
        'Jawhara — la pastilla de leche, el postre fasí por excelencia.',
        'Jawhara — la pastilla al latte, il dessert fassi per eccellenza.',
        'Jawhara — die Milch-Pastilla, das typische Dessert aus Fès.',
        'جوهرة — بسطيلة الحليب، الحلوى الفاسية بامتياز.', 'Jawhara——牛奶帕斯提拉，非斯最具代表性的甜点。',
        'Jawhara — 밀크 파스티야, 페즈를 대표하는 디저트.', 'Джухара — молочная пастилья, фирменный десерт Феса.')),
    ('/assets/media/lga-pastilla.jpg',
     _t('Pastilla, délicatement poudrée de sucre et de cannelle.', 'Pastilla, delicately dusted with sugar and cinnamon.',
        'Pastilla, delicadamente espolvoreada con azúcar y canela.', 'Pastilla, delicatamente spolverata di zucchero e cannella.',
        'Pastilla, zart mit Zucker und Zimt bestäubt.', 'بسطيلة مرشوشة برفق بالسكر والقرفة.',
        '轻撒糖霜与肉桂粉的帕斯提拉。', '설탕과 계피가 사뿐히 뿌려진 파스티야.',
        'Пастилья, слегка присыпанная сахаром и корицей.')),
    ('/assets/media/lga-service-the.jpg',
     _t('Le geste du service du thé à la menthe.', 'The gesture of pouring mint tea.',
        'El gesto de servir el té a la menta.', 'Il gesto del servizio del tè alla menta.',
        'Die Geste des Minztee-Ausschanks.', 'لحظة تقديم الشاي بالنعناع.',
        '斟倒薄荷茶的动人瞬间。', '민트 티를 따르는 손길.',
        'Момент подачи мятного чая.')),
    ('/assets/media/lga-the-gateaux.jpg',
     _t('Thé et pâtisseries, pour un moment de partage.', 'Tea and pastries, for a moment to share.',
        'Té y pastelería, para un momento para compartir.', 'Tè e pasticcini, per un momento di condivisione.',
        'Tee und Gebäck, für einen gemeinsamen Moment.', 'شاي وحلويات، للحظة مشتركة.',
        '茶与点心，共享温馨时刻。', '함께 나누는 티타임, 차와 디저트.',
        'Чай и выпечка — для момента, проведённого вместе.')),
]

# Réserve — v8 addendum §1 (01/12/2026) : photos examinées individuellement et volontairement
# écartées de la galerie publiée pour éviter la redondance avec une vue déjà retenue
# (même cadrage/plat déjà représenté ailleurs dans la sélection ci-dessus). Jamais supprimées :
# conservées ici pour traçabilité et réintégration éventuelle — cf. rapport comparatif dans
# FINAL_V8_SPECIFICATIONS.md / FINAL_V8_PROGRESS.md.
_RESTO_RETIRED_PHOTOS = [
    ('/assets/media/lga-table-detail.jpg',
     _t('Table garnie, dans les couleurs et le décor du riad.', 'A table set with the riad’s own colours and décor.',
        'Mesa dispuesta con los colores y la decoración del riad.', 'Tavola apparecchiata nei colori e nell’arredamento del riad.',
        'Gedeckter Tisch in den Farben und im Dekor des Riads.', 'طاولة مُزينة بألوان الرياض وديكوره.',
        '依照里亚德的色调与装饰布置的餐桌。', '리아드만의 색감과 장식이 어우러진 테이블.',
        'Сервированный стол в цветах и декоре риада.')),
    ('/assets/media/lga-petit-dejeuner.jpg',
     _t('Petit-déjeuner servi avec soin, entre lumière et vaisselle traditionnelle.',
        'Breakfast served with care, amid soft light and traditional tableware.',
        'Desayuno servido con esmero, entre luz suave y vajilla tradicional.',
        'Colazione servita con cura, tra luce soffusa e vasellame tradizionale.',
        'Mit Sorgfalt serviertes Frühstück, im weichen Licht und auf traditionellem Geschirr.',
        'فطور يُقدَّم بعناية، وسط إضاءة هادئة وأواني تقليدية.',
        '精心呈现的早餐，光影与传统器皿相映成趣。', '은은한 빛과 전통 식기가 어우러진 정성스러운 아침 식사.',
        'Заботливо сервированный завтрak среди мягкого света и традиционной посуды.')),
    ('/assets/media/lga-petit-dejeuner-assortiment.jpg',
     _t('Un généreux assortiment pour le petit-déjeuner.', 'A generous spread for breakfast.',
        'Un generoso surtido para el desayuno.', 'Un ricco assortimento per la colazione.',
        'Ein großzügiges Frühstücksangebot.', 'تشكيلة وفيرة لوجبة الفطور.',
        '丰盛多样的早餐组合。', '푸짐하게 차려진 아침 식사 구성.',
        'Щедрый ассортимент блюд на завтрак.')),
    ('/assets/media/lga-table-vue-dessus.jpg',
     _t('Plats et accompagnements, vus de dessus.', 'Dishes and sides, seen from above.',
        'Platos y acompañamientos, vistos desde arriba.', 'Piatti e contorni, visti dall’alto.',
        'Gerichte und Beilagen aus der Vogelperspektive.', 'أطباق ومرافقات من الأعلى.',
        '俯瞰视角下的菜肴与配菜。', '위에서 내려다본 요리와 곁들임 음식.',
        'Блюда и гарниры, снятые сверху.')),
    ('/assets/media/lga-assortiment-marocain.jpg',
     _t('Assortiment marocain, présentation soignée vue de dessus.', 'A Moroccan assortment, carefully presented, seen from above.',
        'Surtido marroquí, con una presentación cuidada vista desde arriba.', 'Assortimento marocchino, presentazione curata vista dall’alto.',
        'Marokkanisches Sortiment, sorgfältig präsentiert, von oben gesehen.', 'تشكيلة مغربية بعرض أنيق من الأعلى.',
        '精心摆盘的摩洛哥什锦小食，俯视呈现。', '위에서 바라본, 정성껏 담아낸 모로코식 모둠 요리.',
        'Марокканское ассорти, аккуратно поданное, вид сверху.')),
    ('/assets/media/lga-tajine.jpg',
     _t('Tajine servi dans sa vaisselle traditionnelle en terre cuite.', 'A tajine served in its traditional terracotta dish.',
        'Tajín servido en su vajilla tradicional de barro.', 'Tajine servito nel tradizionale piatto in terracotta.',
        'Tajine, serviert im traditionellen Tongefäß.', 'طاجين يُقدَّم في إنائه الفخاري التقليدي.',
        '盛放于传统陶制塔吉锅中的菜肴。', '전통 토기에 담아낸 타진.',
        'Тажин в традиционной глиняной посуде.')),
    ('/assets/media/lga-dessert.jpg',
     _t('Pâtisserie feuilletée maison, en fin de repas.', 'A house-made flaky pastry, to end the meal.',
        'Hojaldre casero, para terminar la comida.', 'Pasticcino sfogliato fatto in casa, a fine pasto.',
        'Hausgemachtes Blätterteiggebäck zum Ausklang des Essens.', 'حلوى مورقة مُعدّة في الرياض، في ختام الوجبة.',
        '餐后自制酥皮甜点。', '식사 마무리를 장식하는 리아드 수제 페이스트리.',
        'Домашняя слоёная выпечка в завершение трапезы.')),
]

_RESTO_REAL_PHOTOS = _RESTO_CURATED_PHOTOS

def _resto_menu_card_html(l, name, price, sections, extra_html=''):
    """sections : liste de (label, contenu_html) pour une carte menu (cahier §2)."""
    rows = ''.join(f'<div class="menu-sec"><p class="menu-sec-label">{H.escape(lbl)}</p>{body}</div>' for lbl, body in sections)
    return (f'<div class="menu-card"><div class="menu-card-head"><h3>{H.escape(name)}</h3>'
            f'<p class="menu-price">{H.escape(price)} <span class="menu-pp">{H.escape(RD.PRICE_PER_PERSON[l])}</span></p></div>'
            f'{rows}{extra_html}</div>')

def _resto_dish_list_html(items, l):
    return '<ul class="menu-dishes">' + ''.join(f'<li>{H.escape(it[l])}</li>' for it in items) + '</ul>'

def reviews_ratings_html(l, compact=False):
    """Bloc des 4 notes officielles (cahier §3.1) — réutilisé en compact sur l'accueil et en
    plein sur la page Avis & Distinctions. Aucune note globale recalculée (cahier : « ne pas
    calculer une note globale artificielle »)."""
    cards = ''
    for name, score, count, url in RV.OFFICIAL_RATINGS:
        inner = f'<span class="rt-score">{H.escape(score)}</span><span class="rt-name">{H.escape(name)}</span><span class="rt-count">{count} {H.escape(RV.REVIEWS_COUNT_LABEL[l])}</span>'
        cards += f'<a class="rt-card" href="{url}" target="_blank" rel="noopener">{inner}</a>' if url else f'<div class="rt-card">{inner}</div>'
    cls = 'rt-grid compact' if compact else 'rt-grid'
    return f'<div class="{cls}">{cards}</div>'

def reviews_awards_html(l):
    """3 distinctions 2026 (cahier §3.2) — logos/certificats officiels réels, agrandissables
    (lightbox générique js/gallery.js, même mécanisme que les autres galeries du site)."""
    cards = ''.join(
        f'<a class="award-card gi" href="{img}" data-g="awards" data-t="{H.escape(name[l])}">'
        f'<img src="{img}" alt="{H.escape(name[l])}" loading="lazy">'
        f'<span class="award-name">{H.escape(name[l])}</span><span class="award-desc">{H.escape(desc[l])}</span></a>'
        for img, name, desc in RV.AWARDS)
    return f'<div class="award-grid">{cards}</div>'

def reviews_home_snippet_html(l, U):
    """Bloc compact accueil (cahier §3.5) : 4 notes + lien vers la page complète. Les
    témoignages sur l'accueil ne sont pas affichés (cf. reviews_data.py : présélection §3.4
    non intégrée, clause de repli du cahier). Mêmes classes que l'ancien bloc (sec-head c)
    pour conserver l'habillage visuel existant de la section."""
    href = U('commentaires-et-distinctions')
    ratings = reviews_ratings_html(l, compact=True)
    return (f'<div class="sec-head c rv"><i class="orn c"></i><div class="eyebrow">{H.escape(RV.SURTITLE[l])}</div>'
            f'<h2>{H.escape(RV.PAGE_TITLE[l])}</h2></div>{ratings}'
            f'<div style="text-align:center" class="rv"><a class="btn ghost" href="{href}">{H.escape(RV.HOME_SNIPPET_CTA[l])}</a></div>')

def reviews_full_html(l):
    """Cahier §3 — refonte complète de la page Avis & Distinctions : notes officielles (§3.1),
    3 distinctions 2026 (§3.2), texte éditorial (§3.3). Remplace entièrement l'ancien widget
    d'avis intégré (scripts tiers jscache.com/awards.infcdn.net, cf. _add_avis_fallback) —
    §3.4 (témoignages) non intégré, clause de repli du cahier (notes + liens plateformes
    suffisent, cf. reviews_data.py)."""
    intro_html = ''.join(f'<p>{H.escape(p[l])}</p>' for p in RV.INTRO_PARAGRAPHS)
    ratings = reviews_ratings_html(l)
    rated_meta = f'<p class="rt-meta">{H.escape(RV.RATED_ON[l])} <time datetime="{RV.RATED_DATE_ISO}">{H.escape(RV.RATED_DATE_DISPLAY[l])}</time></p>'
    awards = reviews_awards_html(l)
    links = (f'<div class="avis-fallback-lnk"><a class="btn" href="{AVIS_TA_URL}" target="_blank" rel="noopener">{H.escape(RV.SEE_ON_TA[l])}</a>'
             f'<a class="btn" href="{AVIS_BK_URL}" target="_blank" rel="noopener">{H.escape(RV.SEE_ON_BK[l])}</a></div>')
    return f'''<section class="page resto avis-page">
<div class="txt rv"><i class="orn"></i><p class="eyebrow">{H.escape(RV.SURTITLE[l])}</p><h1>{H.escape(RV.PAGE_TITLE[l])}</h1>
<p class="sig">{H.escape(RV.SIGNATURE[l])}</p>{intro_html}</div>
<div class="resto-section rv"><h2 class="sr-only">{H.escape(RV.SECTION_RECOGNISED_H[l])}</h2>{ratings}{rated_meta}<p class="rt-claim">{H.escape(RV.MARKETING_CLAIM[l])}</p></div>
<div class="resto-section rv"><h2>{H.escape(RV.SECTION_RECOGNISED_H[l])}</h2><p>{H.escape(RV.SECTION_RECOGNISED_P[l])}</p>{awards}</div>
<div class="resto-section rv"><h2>{H.escape(RV.SECTION_LIVED_H[l])}</h2><p>{H.escape(RV.SECTION_LIVED_P[l])}</p>{links}</div>
<div class="resto-section rv"><h2>{H.escape(RV.SECTION_CTA_H[l])}</h2>{links}</div>
</section>'''

def restaurant_full_html(l):
    """Cahier « LOT CONSOLIDÉ » §2 — refonte complète de la page Restaurant : identité, horaires,
    2 menus réels (325 MAD Découverte / 495 MAD Table d'Hôtes, qui remplace l'ancien tarif
    480 MAD), 6 sections éditoriales, CTA WhatsApp + formulaire de contact (jamais HotelRunner).
    Remplace entièrement _restructure_restaurant() : contenu scrapé de Wix insuffisant (pas de
    menus structurés) pour ce nouveau cahier — on repart des données réelles centralisées dans
    restaurant_data.py, en ne réutilisant du HTML scrapé que les photos authentiques (cahier §9)."""
    h = RD.SECTION_HEADINGS
    intro_html = ''.join(f'<p>{H.escape(p)}</p>' for p in RD.INTRO[l].split('\n\n'))
    hours_html = '<ul class="resto-hours">' + ''.join(f'<li>{H.escape(b[l])}</li>' for b in RD.HOURS_BULLETS) + '</ul>'

    decouverte = _resto_menu_card_html(l, RD.MENU_DECOUVERTE_NAME[l], '325 MAD', [
        (RD.LABEL_STARTER[l], f'<p>{H.escape(RD.STARTER_DECOUVERTE[l])}</p>'),
        (RD.LABEL_MAIN[l], _resto_dish_list_html(RD.MAINS_DECOUVERTE, l)),
        (RD.LABEL_DESSERT[l], _resto_dish_list_html(RD.DESSERTS, l)),
        (RD.LABEL_DRINKS[l], _resto_dish_list_html(RD.DRINKS_DECOUVERTE, l)),
    ], extra_html=f'<p class="menu-note">{H.escape(RD.NOTE_NO_SODA_COFFEE[l])}</p>')
    tablehotes = _resto_menu_card_html(l, RD.MENU_TABLEHOTES_NAME[l], '495 MAD', [
        (RD.LABEL_STARTERS[l], f'<p>{H.escape(RD.STARTERS_TABLEHOTES[l])}</p>'),
        (RD.LABEL_MAIN[l], _resto_dish_list_html(RD.MAINS_TABLEHOTES, l)),
        (RD.LABEL_DESSERT[l], _resto_dish_list_html(RD.DESSERTS, l)),
        (RD.LABEL_DRINKS[l], _resto_dish_list_html(RD.DRINKS_TABLEHOTES, l)),
    ])

    gallery = '<div class="pgrid resto-gallery">' + ''.join(
        f'<figure class="pcard dish"><div class="pimg"><img src="{src}" alt="{H.escape(cap[l])}" loading="lazy"></div>'
        f'<figcaption class="pb"><p class="pm">{H.escape(cap[l])}</p></figcaption></figure>'
        for src, cap in _RESTO_REAL_PHOTOS) + '</div>'

    import urllib.parse
    wa_href = f'{WA}?text={urllib.parse.quote(RD.WA_MESSAGE.get(l, RD.WA_MESSAGE["fr"]))}'
    cat = RD.CONTACT_CATEGORY_LABEL.get(l, RD.CONTACT_CATEGORY_LABEL['fr'])
    msg = RD.CONTACT_PREFILL_MSG.get(l, RD.CONTACT_PREFILL_MSG['fr'])
    pre = '' if l == 'fr' else f'/{l}'
    contact_href = f'{pre}/contact?cat={urllib.parse.quote(cat)}&msg={urllib.parse.quote(msg)}#contact-form'
    cta = (f'<div class="resto-cta"><a class="btn hot" href="{wa_href}" target="_blank" rel="noopener">{H.escape(RD.CTA_RESERVE[l])} (WhatsApp)</a>'
           f'<a class="btn ghost" href="{contact_href}">{H.escape(RD.CTA_RESERVE[l])}</a></div>')

    return f'''<section class="page resto">
<div class="txt rv"><i class="orn"></i><p class="eyebrow">{H.escape(RD.SURTITLE[l])}</p><h1>{H.escape(RD.TITLE[l])}</h1>
<p class="sig">{H.escape(RD.SIGNATURE[l])}</p>
<h2 class="sr-only">{H.escape(h[0][l])}</h2>{intro_html}</div>
<div class="pics"><img src="/assets/media/a0420c_55d6faadf1344b8eb89c8d731c32ea56_mv2.jpg" alt="{H.escape(RD.TITLE[l])}" loading="lazy"></div>
<div class="resto-section rv"><h2>{H.escape(h[1][l])}</h2><p>{H.escape(RD.BREAKFAST_TEXT[l])}</p></div>
<div class="resto-section rv"><h2>{H.escape(h[2][l])}</h2><p>{H.escape(RD.LUNCHDINNER_TEXT[l])}</p>{hours_html}</div>
<div class="resto-section resto-menus rv"><h2>{H.escape(h[3][l])}</h2><p class="sig">{H.escape(RD.MENUS_SIGNATURE[l])}</p>
<div class="menu-grid">{decouverte}{tablehotes}</div>
{gallery}
</div>
<div class="resto-section rv"><h2>{H.escape(h[4][l])}</h2><p>{H.escape(RD.OPEN_TO_ALL_TEXT[l])}</p></div>
<div class="resto-section rv"><h2>{H.escape(h[5][l])}</h2>{cta}</div>
</section>'''

_WIX_DESC = 'first category luxury Riad'
def auto_desc(main_html):
    """Audit SEO (phase 11/N) : plusieurs pages (La Maison, Suites & Chambres, La Table,
    Avis, Contact, Services) n'avaient qu'une méta-description Wix générique en anglais,
    identique sur les 9 langues. On en extrait une vraie à partir du premier paragraphe
    de contenu réel déjà présent sur la page (aucun texte inventé), tronqué proprement."""
    try:
        s = BeautifulSoup(main_html, 'html.parser')
    except Exception:
        return ''
    for p in s.find_all('p'):
        t = re.sub(r'\s+', ' ', p.get_text(' ', strip=True)).strip()
        if len(t) >= 50:
            if len(t) > 155:
                cut = t[:155].rsplit(' ', 1)[0]
                t = cut + '…'
            return t
    return ''

def tune_main(main):
    main = main.replace('<a class="btn" href="https://le-grand-alcazar-riad.hotelrunner', '<a class="btn hot" href="https://le-grand-alcazar-riad.hotelrunner')
    main = main.replace('<button class="btn bk"', '<button class="btn hot bk"')
    main = main.replace('<form class="cform"', '<form class="cform"')
    # a11y : champ honeypot (anti-robot) du formulaire de contact — même correctif que celui du
    # footer (cf. footer()) : masqué visuellement par CSS mais pas du DOM, Lighthouse le signale
    # comme élément focusable caché sans aria-hidden. N'affecte pas la détection anti-spam (le
    # champ reste soumis normalement, seul son statut d'accessibilité change).
    main = re.sub(r'(<input type="text" name="website" class="hp" tabindex="-1" autocomplete="off")(?!\s+aria-hidden)', r'\1 aria-hidden="true"', main)
    return main

# ---------------------------------------------------------------- accueil (composé à partir des pages existantes)
def home_main(l, d):
    fr_nav = {u.split('/')[-1]: t for u, t in d['nav']}
    label = lambda slug: fr_nav.get(slug, '')
    S = lambda slug: soup(l, slug) or soup('fr', slug)
    hist, suites, resto, serv, boo = S('notre-histoire'), S('suites-chambres-1'), S('restaurant'), S('services'), S('book-online')
    avis = S('commentaires-et-distinctions')
    home = soup(l)
    pre = '' if l == 'fr' else f'/{l}'
    U = lambda slug: f'{pre}/{slug}'
    tour_h2 = text(home.select_one('.tour h2'))
    _, h_video, h_close = TXT[l]
    kick, h_hero, h_desc, btn_discover, btn_book = HERO[l]
    tour_btn = home.select_one('.tour a.btn')
    slides = json.load(open(os.path.join(SRC, 'js/slides.json')))
    first = slides[0]
    # 1. carrousel d'images — signature de marque « L'âme de Fès. L'art de recevoir. »
    hero = f'''<section class="hero" id="hero"><div class="hero-slides" data-slides="/js/slides.json"><img src="{first}" class="on" alt="" fetchpriority="high" decoding="async"></div>
<div class="hero-in"><span class="kicker">{H.escape(kick)}</span><h1>{H.escape(h_hero)}</h1><p class="hero-desc">{H.escape(h_desc)}</p>
<div class="hero-cta"><a class="btn light" href="{U('notre-histoire')}">{H.escape(btn_discover)}</a><a class="btn hot" href="{HOT}" target="_blank" rel="noopener">{H.escape(btn_book)}</a></div></div>
<div class="hero-meta"><span class="hero-dots"><i class="on"></i></span></div><span class="scrollcue" aria-hidden="true"></span></section>'''
    # 2. Notre histoire
    paras = hist.select('.txt p')
    pics = [i['src'] for i in hist.select('.pics img')]
    intro = f'''<section class="sec" id="histoire"><div class="in intro">
<div class="arches rv"><img src="{pics[0]}" alt="" loading="lazy" width="1000" height="1470"><img src="{pics[1]}" alt="" loading="lazy" width="1000" height="1200"></div>
<div class="intro-txt rv"><i class="orn"></i><h2>{H.escape(HIST[l])}</h2><div class="eyebrow">{H.escape(SIG_HISTOIRE[l])}</div>{paras[0]}{paras[-1]}
<div style="display:flex;gap:20px;flex-wrap:wrap;align-items:center"><a class="link arrow" href="{U('notre-histoire')}">{H.escape(label('notre-histoire'))}</a><a class="link arrow" href="{U('galerie')}">{H.escape(GALLERY[l][0])}</a><a class="link arrow" href="{U('carnet-de-fes')}">{H.escape(CARNET[l][0])}</a></div></div></div></section>'''
    # 3. Vidéo
    vid = f'''<section class="sec sand tour" id="visite"><div class="in"><h2 class="rv">{H.escape(h_video)}</h2>
<div class="vid rv"><video src="/assets/video/tour.mp4" poster="/assets/img/tour-poster.jpg" controls muted playsinline preload="metadata"></video><span class="play-badge" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span></div>
<a class="btn" href="{U('suites-chambres-1')}">{inner(tour_btn)}</a></div></section>'''
    # 4. Nos Suites & Chambres
    sp = suites.select('.suites > p')
    cards = ''
    # v8 §6 : la galerie de La Maison (hist, .gal-sec) a été resserrée aux seules photos
    # histoire/architecture/artisanat — les sélections ci-dessous (rail Suites, photos
    # Terrasse) ne doivent plus en dépendre. On reconstitue l'ensemble complet d'origine
    # (23 photos) en fusionnant ce qui reste dans .gal-sec avec les photos retirées,
    # conservées telles quelles dans LEGACY_HISTOIRE_ROOM_PICS — rendu de l'accueil inchangé.
    _legacy_html = LEGACY_HISTOIRE_ROOM_PICS.get(l) or LEGACY_HISTOIRE_ROOM_PICS.get('fr', '')
    _legacy_soup = BeautifulSoup(_legacy_html, 'html.parser')
    for a in _legacy_soup.select('a.gi[data-g="h1"]')[:6]:
        cards += f'<a class="card" href="{U("suites-chambres-1")}"><div class="ph"><img src="{a["href"]}" alt="{H.escape(a.get("data-t",""))}" loading="lazy" width="900" height="1200"></div><h3>{H.escape(a.get("data-t",""))}</h3><p>{H.escape(a.get("data-d",""))}</p></a>'
    su_btn = suites.select_one('a.btn')
    st = f'''<section class="sec dark" id="suites"><div class="in"><div class="sec-top"><div class="sec-head rv"><i class="orn"></i><h2>{H.escape(label('suites-chambres-1'))}</h2><div class="eyebrow">{H.escape(SIG_SUITES[l])}</div><p>{inner(sp[0])}</p></div></div>
<div class="rail-wrap rv"><div class="rail" tabindex="0">{cards}</div><div class="rail-nav"><button class="rp" type="button" aria-label="‹">‹</button><button class="rn" type="button" aria-label="›">›</button></div></div>
<div class="rv" style="display:flex;gap:14px;flex-wrap:wrap;margin-top:24px"><a class="btn hot" style="margin-top:0" href="{HOT}" target="_blank" rel="noopener">{inner(su_btn)}</a><a class="btn light" style="margin-top:0" href="{U('suites-chambres-1')}">{H.escape(label('suites-chambres-1'))}</a><a class="link arrow" style="margin-top:14px" href="{U('offres-et-sejours')}">{H.escape(OFFERS_NAV[l])}</a></div></div></section>'''
    # 5. Notre Restaurant
    rp = resto.select('.txt p'); rbtn = resto.select_one('.txt a.btn')
    rmain = resto.select_one('.pics img')['src']
    rg = [a['href'] for a in resto.select('.resgal a.gi')][:3]
    rs = f'''<section class="sec" id="restaurant"><div class="in resto-h">
<div class="photos rv"><img src="{rmain}" alt="" loading="lazy" width="1200" height="750"><img src="{rg[0]}" alt="" loading="lazy" width="600" height="600"><img src="{rg[2]}" alt="" loading="lazy" width="600" height="600"></div>
<div class="rv"><i class="orn"></i><div class="eyebrow">{H.escape(KICKER_RESTO[l])}</div><h2>{H.escape(label('restaurant'))}</h2>{rp[0]}{rp[1]}<a class="btn" href="{rbtn['href']}">{inner(rbtn)}</a></div></div></section>'''
    # 6. Nos Services = les prestations réservables (page book-online)
    FROM = {'fr': 'À partir de {p} MAD', 'en': 'From {p} MAD', 'es': 'Desde {p} MAD', 'it': 'Da {p} MAD', 'de': 'Ab {p} MAD',
            'ar': 'ابتداءً من {p} MAD', 'zh': '{p} MAD 起', 'ko': '{p} MAD부터', 'ru': 'от {p} MAD'}
    def base(t):
        if ' - ' in t: return t.split(' - ')[0].strip()
        return re.sub(r'\s+(30 min|1 h)$', '', t).strip()
    items = []
    for art in boo.select('article.bo'):
        btn = art.select_one('button.bk')
        meta = text(art.select_one('.meta'))
        parts = [x.strip() for x in meta.split('·')]
        t = text(art.select_one('h2'))
        items.append(dict(img=art.select_one('img')['src'], t=t, base=base(t), price=int(btn['data-p']), dur=btn['data-d'],
                          where=' · '.join(parts[2:]) if len(parts) > 2 else '', btn=btn, pr=text(art.select_one('.meta b'))))
    groups = []
    for it in items:
        if groups and groups[-1][0]['base'] == it['base']: groups[-1].append(it)
        else: groups.append([it])
    # classement structurel (confirmé sur la source FR) : le dernier groupe = les 2 formules de
    # massage → section Bien-être ; tous les groupes précédents (visites, cours de cuisine,
    # table d'hôtes) → section Expériences. L'ordre des prestations est identique dans les 9 langues.
    wellbeing_groups = groups[-1:] if groups else []
    experience_groups = groups[:-1]
    def render_cards(gs):
        xs = ''
        for g in gs:
            f = g[0]
            if len(g) == 1:
                btn = f['btn']; btn['class'] = ['btn', 'hot', 'bk']
                pr, title, meta = f['pr'], f['t'], ' · '.join(x for x in [f['dur'], f['where']] if x)
                action = str(btn)
            else:  # plusieurs formules : un seul encart, le choix se fait sur la page /book-online
                pr = FROM[l].format(p=min(x['price'] for x in g)); title = f['base']
                meta = ' · '.join(x for x in [' / '.join(x['dur'] for x in g), f['where']] if x)
                blabel = inner(f['btn'])
                action = f'<a class="btn hot" href="{U("book-online")}">{blabel}</a>'
            xs += f'<article class="pcard rv"><div class="pimg"><img src="{f["img"]}" alt="" loading="lazy" width="800" height="600"><span class="pr">{H.escape(pr)}</span></div><div class="pb"><h3>{H.escape(title)}</h3><p class="pm">{H.escape(meta)}</p>{action}</div></article>'
        return xs
    serv_btn = serv.select_one('a.btn')
    # 6. Bien-être (hammam individuel + massages — équipements confirmés sur la page Services)
    wb_title, wb_tag, wb_desc = WELLBEING[l]
    wb = f'''<section class="sec sand" id="bien-etre"><div class="in"><div class="sec-head c rv"><i class="orn c"></i><h2><a href="{U('bien-etre')}">{H.escape(wb_title)}</a></h2><p class="eyebrow">{H.escape(wb_tag)}</p><p>{H.escape(wb_desc)}</p></div><div class="pgrid">{render_cards(wellbeing_groups)}</div>
<div style="text-align:center" class="rv"><a class="btn ghost" href="{U('book-online')}">{inner(serv_btn)}</a></div></div></section>'''
    # 7. Expériences (visites guidées, cours de cuisine, table d'hôtes)
    xp_title, xp_tag, xp_desc = EXPERIENCES[l]
    xp = f'''<section class="sec" id="experiences"><div class="in"><div class="sec-head c rv"><i class="orn c"></i><h2><a href="{U('experiences')}">{H.escape(xp_title)}</a></h2><p class="eyebrow">{H.escape(xp_tag)}</p><p>{H.escape(xp_desc)}</p></div><div class="pgrid">{render_cards(experience_groups)}</div>
<div style="text-align:center" class="rv"><a class="btn ghost" href="{U('book-online')}">{inner(serv_btn)}</a></div></div></section>'''
    # 8. Terrasse panoramique (photos réelles de la page Notre Histoire)
    terr_title, terr_desc = TERRASSE[l]
    # v8 §6 : une des 2 photos ("La terrasse") a été retirée de .gal-sec (hors-sujet
    # histoire/architecture/artisanat) — on la retrouve dans LEGACY_HISTOIRE_ROOM_PICS pour
    # que cette section de l'accueil garde ses 2 photos d'origine.
    _terr_legacy_html = LEGACY_HISTOIRE_ROOM_PICS.get(l) or LEGACY_HISTOIRE_ROOM_PICS.get('fr', '')
    _terr_full = BeautifulSoup(str(hist.select_one('.gal-sec') or '') + _terr_legacy_html, 'html.parser')
    terr_pics = [a['href'] for a in _terr_full.select('a.gi[data-g="h3"]') if 'errass' in a.get('data-t', '')][:2]
    # v8 §18 (audit externe) : secours déclenché seulement si 0 correspondance (bug) —
    # une correspondance partielle (1 sur 2, ex. après traduction d'une seule des deux
    # sources) perdait silencieusement la 2e photo. On sécurise avec un vrai secours à 2.
    if len(terr_pics) < 2: terr_pics = [a['href'] for a in _terr_full.select('a.gi[data-g="h3"]')][:2]
    terr = f'''<section class="sec dark" id="terrasse"><div class="in intro"><div class="arches rv">{''.join(f'<img src="{p}" alt="" loading="lazy" width="1000" height="1300">' for p in terr_pics)}</div>
<div class="intro-txt rv"><i class="orn"></i><h2>{H.escape(terr_title)}</h2><p>{H.escape(terr_desc)}</p></div></div></section>'''
    # 9. Avis & distinctions — cahier §3.5 : bloc compact des 4 notes officielles + lien vers
    # la page complète (remplace l'ancien bloc à base de badges scrapés de l'ancien widget Wix,
    # devenus incohérents avec les notes réelles §3.1 désormais centralisées dans reviews_data.py).
    av = f'<section class="sec sand" id="avis"><div class="in">{reviews_home_snippet_html(l, U)}</div></section>'
    # clôture
    closing = f'''<section class="closing"><img class="bg" src="{slides[3]}" alt="" loading="lazy"><h2 class="rv">{H.escape(h_close)}</h2>
<a class="btn hot rv" href="{HOT}" target="_blank" rel="noopener">{d['book']}</a><a class="tel rv" href="tel:+212662460760">+212 (0) 6 62 460 760</a></section>'''
    pre = '' if l == 'fr' else f'/{l}'
    home_U = lambda slug: (pre if pre else '/') if slug == 'home' else f'{pre}/{slug}'
    priv_banner = priv_banner_html(l, home_U)
    priv_full = priv_full_section_html(l, home_U)
    return hero + priv_banner + intro + vid + st + priv_full + rs + wb + xp + terr + av + closing

# ------------------------------------------------- pages dédiées Bien-être / Expériences
# Réutilisent les prestations réelles de /book-online (mêmes données que les sections
# homepage WELLBEING/EXPERIENCES) — aucun contenu inventé.
FROM_PRICE = {'fr': 'À partir de {p} MAD', 'en': 'From {p} MAD', 'es': 'Desde {p} MAD', 'it': 'Da {p} MAD', 'de': 'Ab {p} MAD',
              'ar': 'ابتداءً من {p} MAD', 'zh': '{p} MAD 起', 'ko': '{p} MAD부터', 'ru': 'от {p} MAD'}

def prestation_groups(l):
    boo = soup(l, 'book-online') or soup('fr', 'book-online')
    def base(t):
        if ' - ' in t: return t.split(' - ')[0].strip()
        return re.sub(r'\s+(30 min|1 h)$', '', t).strip()
    items = []
    for art in boo.select('article.bo'):
        btn = art.select_one('button.bk')
        meta = text(art.select_one('.meta'))
        parts = [x.strip() for x in meta.split('·')]
        t = text(art.select_one('h2'))
        items.append(dict(img=art.select_one('img')['src'], t=t, base=base(t), price=int(btn['data-p']), dur=btn['data-d'],
                          where=' · '.join(parts[2:]) if len(parts) > 2 else '', btn=btn, pr=text(art.select_one('.meta b'))))
    groups = []
    for it in items:
        if groups and groups[-1][0]['base'] == it['base']: groups[-1].append(it)
        else: groups.append([it])
    return groups[-1:], groups[:-1]  # wellbeing_groups, experience_groups

def render_prestation_cards(l, gs, U):
    xs = ''
    for g in gs:
        f = g[0]
        if len(g) == 1:
            btn = f['btn']; btn['class'] = ['btn', 'hot', 'bk']
            pr, title, meta = f['pr'], f['t'], ' · '.join(x for x in [f['dur'], f['where']] if x)
            action = str(btn)
        else:
            pr = FROM_PRICE[l].format(p=min(x['price'] for x in g)); title = f['base']
            meta = ' · '.join(x for x in [' / '.join(x['dur'] for x in g), f['where']] if x)
            blabel = inner(f['btn'])
            action = f'<a class="btn hot" href="{U("book-online")}">{blabel}</a>'
        xs += f'<article class="pcard rv"><div class="pimg"><img src="{f["img"]}" alt="" loading="lazy" width="800" height="600"><span class="pr">{H.escape(pr)}</span></div><div class="pb"><h3>{H.escape(title)}</h3><p class="pm">{H.escape(meta)}</p>{action}</div></article>'
    return xs

def build_extra_page(l, kind):
    """kind : 'bien-etre' ou 'experiences'. Page dédiée construite sur le gabarit (nav/pied
    de page) de /book-online, avec les prestations réelles regroupées en cartes."""
    h = read(l, 'book-online') or read('fr', 'book-online')
    d = split_page(h)
    pre = '' if l == 'fr' else f'/{l}'
    U = lambda slug: f'{pre}/{slug}'
    url = f'{pre}/{kind}'
    wellbeing_groups, experience_groups = prestation_groups(l)
    if kind == 'bien-etre':
        title, tag, desc = WELLBEING[l]
        # Lot consolidé §3 : identité éditoriale de la page dédiée remplacée par le cahier
        # (surtitre/titre/signature propres), le court libellé WELLBEING[l][0] restant utilisé
        # tel quel pour le footer/l'accueil (cf. commentaires plus bas sur ces usages).
        title, tag = WB.PAGE_SURTITLE[l], WB.PAGE_TITLE[l]
        # v8 §10 (audit externe) : le bandeau reprenait la même photo que la carte « Massage »
        # juste en dessous (répétition visible au premier scroll). On y met plutôt une vraie
        # photo de la terrasse (déjà confirmée et utilisée pour la section Terrasse de l'accueil),
        # pour représenter aussi le hammam/bassin évoqués dans le texte, sans en inventer de photo.
        groups, bg_img = wellbeing_groups, '/assets/media/a0420c_cac7a68441a54dfc9f9255a7eb2a7677_mv2.jpg'
    else:
        title, tag, desc = EXPERIENCES[l]
        groups = experience_groups
        bg_img = experience_groups[0][0]['img'] if experience_groups and experience_groups[0] else '/assets/media/bo-tour.jpg'
        if kind == 'experiences':
            # Lot consolidé §4 : identité éditoriale remplacée par le cahier (surtitre/titre/
            # signature propres), même convention que Bien-être (WB) ci-dessus ; EXPERIENCES[l]
            # reste utilisé tel quel pour le libellé court nav/footer/meta-description (desc).
            title, tag = ED.PAGE_SURTITLE[l], ED.PAGE_TITLE[l]
            bg_img = '/assets/media/bo-tour.jpg'
    d['title'] = f'<title>{H.escape(title)} | Le Grand Alcazar</title>'
    d['desc'] = f'<meta name="description" content="{H.escape(desc)}">'
    can = f'https://www.legrandalcazar.com{url}'
    alts = ''
    for x in LANGS:
        xpre = '' if x == 'fr' else f'/{x}'
        alts += f'<link rel="alternate" hreflang="{x}" href="https://www.legrandalcazar.com{xpre}/{kind}">'
    alts += f'<link rel="alternate" hreflang="x-default" href="https://www.legrandalcazar.com/{kind}">'
    d['links'] = f'<link rel="canonical" href="{can}">' + alts + breadcrumb_ld(l, title, can)
    d['body'] = f'p-{kind.replace("-", "")} l-{l}'
    d['flags'] = [((('' if x == 'fr' else f'/{x}') + f'/{kind}'), ' on' if x == l else '', x) for x in LANGS]
    photo_html, _band_pre = _band_photo_html(bg_img, title)
    d['links'] += _band_pre
    # Type B (Éditorial, v7 §5) : photo à droite pour Bien-être, à gauche pour Expériences —
    # alternance volontaire pour ne pas répéter la même composition d'une page à l'autre.
    rcls = ' ph-b-r' if kind == 'bien-etre' else ''
    # v8 §4 : surtitre (ex-titre, "Bien-être"/"Expériences") + grand titre (ex-tag, la
    # signature éditoriale) — mêmes libellés déjà traduits dans WELLBEING/EXPERIENCES,
    # seuls les rôles visuels sont inversés (surtitre petit au-dessus, grand titre en h1).
    band = (f'<header class="pagehead ph-b{rcls}"><div class="ph-grid">'
            f'<div class="ph-txt"><i class="orn c"></i><p class="kicker">{H.escape(title)}</p><h1>{H.escape(tag)}</h1></div>{photo_html}</div></header>')
    cards = render_prestation_cards(l, groups, U)
    if kind == 'bien-etre':
        # v8 §10 : 3 sections éditoriales réelles (hammam / massage / terrasse-bassin) —
        # aucune photo ni texte inventés. Le bassin dispose d'une photo professionnelle dédiée
        # (lot final, sans réserve de confirmation dans le manifeste), qui remplace l'ancienne
        # photo scrapée de Wix et répond à l'incertitude documentée dans le lot commercial
        # précédent (COMMERCIAL_UPDATE_PROGRESS.md : « à confirmer... »).
        # v8 addendum §1 (01/12/2026) : les 2 photos hammam, envoyées à Othmane pour
        # identification (manifeste : « confirmer installation actuelle »), sont confirmées —
        # attribution reçue le 01/12/2026 : la photo aux deux douchettes + grande banquette en
        # marbre est l'image principale, l'autre complémentaire. Affichées en tête de la carte
        # Hammam (référence statique locale directe), sans modifier le design de la carte.
        bassin_img = '/assets/media/lga-bassin-couverture.jpg'
        bassin_photo, bassin_pre = _band_photo_html(bassin_img, WB.BASSIN_NAME.get(l, WB.BASSIN_NAME['fr']))
        d['links'] += bassin_pre
        priv_wb = priv_wellness_block_html(l, U)  # cahier §14/§8 — avantage massage -10 %, MAD non cassable
        intro_html = ''.join(f'<p>{H.escape(p)}</p>' for p in WB.PAGE_INTRO[l].split('\n\n'))
        hammam_title_txt = WB.HAMMAM_TITLE[l]
        hammam_top_html = (
            '<div class="wb-hammam-photos">'
            f'<img src="/assets/media/lga-hammam-principal.jpg" alt="{H.escape(hammam_title_txt)}" loading="lazy" width="400" height="300">'
            f'<img src="/assets/media/lga-hammam-complement.jpg" alt="{H.escape(hammam_title_txt)}" loading="lazy" width="200" height="300">'
            '</div>')
        hammam_card = _wb_service_card_html(l, WB.HAMMAM_SURTITLE, WB.HAMMAM_TITLE, WB.HAMMAM_SIGNATURE,
                                             WB.HAMMAM_BULLETS, WB.HAMMAM_CTA, WB.WA_MESSAGE_HAMMAM,
                                             top_html=hammam_top_html)
        brushing_card = _wb_service_card_html(l, WB.BEAUTY_SURTITLE, WB.BEAUTY_TITLE, WB.BEAUTY_SIGNATURE,
                                               WB.BEAUTY_BULLETS, WB.BEAUTY_CTA, WB.WA_MESSAGE_BRUSHING)
        main = f'''<main id="main">{band}<section class="page suites wb-page"><div class="in" style="max-width:1120px;margin:0 auto">
<div class="wb-intro rv">{intro_html}</div>
<div class="wb-sec wb-hammam">{hammam_card}</div>
<div class="wb-sec wb-massage rv"><p class="eyebrow">{H.escape(WB.MASSAGE_SURTITLE[l])}</p><h2>{H.escape(WB.MASSAGE_TITLE[l])}</h2><p class="sig">{H.escape(WB.MASSAGE_SIGNATURE[l])}</p><div class="pgrid">{cards}</div>{priv_wb}<p class="wb-note">{H.escape(WB.MASSAGE_NOTE[l])}</p></div>
<div class="wb-sec wb-terrasse rv"><div class="wb-terrasse-grid"><div class="wb-terrasse-txt"><p class="eyebrow">{H.escape(WB.BASSIN_SURTITLE[l])}</p><h2>{H.escape(WB.BASSIN_NAME.get(l, WB.BASSIN_NAME['fr']))}</h2><p class="sig">{H.escape(WB.BASSIN_SIGNATURE[l])}</p>{''.join(f'<p class="pm">{H.escape(p)}</p>' for p in WB.BASSIN_TEXT[l].split(chr(10)+chr(10)))}</div><div class="wb-terrasse-img">{bassin_photo}</div></div></div>
<div class="wb-sec wb-beauty">{brushing_card}</div>
</div></section></main>'''
    elif kind == 'experiences':
        # Lot consolidé §4 : réécriture complète — cinq univers dans l'ordre impératif du
        # cahier, contenu/tarifs/étapes exacts (aucune donnée héritée de l'ancien système
        # générique de prestations book-online, incompatible avec les tarifs par groupe/
        # véhicule et les étapes imposées).
        main = f'''<main id="main">{band}<section class="page suites wb-page"><div class="in" style="max-width:1120px;margin:0 auto">
{experiences_full_html(l, U)}
</div></section></main>'''
    else:
        main = f'''<main id="main">{band}<section class="page suites"><div class="in" style="max-width:1120px;margin:0 auto">
<p>{H.escape(desc)}</p>
<div class="pgrid" style="margin-top:32px">{cards}</div>
</div></section></main>'''
    out = head(d, kind, url, page_image=bg_img) + header(d, solid=False, active_href=url) + '\n' + main + '\n' + footer(d)
    out += d['tail'].replace('?v=451', f'?v={VER}').replace('<script src="/js/account.js"></script>', '') + '<script defer src="/js/cookie-consent.js"></script>'
    bk = re.search(r'<script>window\.__bkL=.*?</script>', h, re.S).group(0)
    out = out.replace('<script src="/js/gallery.js', bk + f'<script src="/js/booking.js?v={VER}"></script><script src="/js/gallery.js', 1)
    dest = os.path.join(OUT, '' if l == 'fr' else l, kind, 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf8').write(out)
    return dest

def build_gallery_page(l):
    """Page dédiée Galerie : réutilise telles quelles les photos (et légendes) déjà présentes
    sur La Maison (3 collages) et La Table (6 photos du restaurant) — aucune image ni légende
    nouvelle, juste une vue d'ensemble en un seul endroit."""
    h = read(l, 'book-online') or read('fr', 'book-online')
    d = split_page(h)
    pre = '' if l == 'fr' else f'/{l}'
    url = f'{pre}/galerie'
    title, tag = GALLERY[l]
    hist = soup(l, 'notre-histoire') or soup('fr', 'notre-histoire')
    resto = soup(l, 'restaurant') or soup('fr', 'restaurant')
    gal_sec = hist.select_one('.gal-sec')
    bg_img = [img['src'] for img in hist.select('.pics img')][:1]
    bg_img = bg_img[0] if bg_img else '/assets/media/bo-tour.jpg'
    resto_pics = resto.select('.resgal a.gi')
    for a in resto_pics: a['data-cat'] = 'table'
    resto_collage = ''.join(str(a) for a in resto_pics)
    legacy_room_pics = LEGACY_HISTOIRE_ROOM_PICS.get(l) or LEGACY_HISTOIRE_ROOM_PICS.get('fr', '')
    _legacy_soup = BeautifulSoup(legacy_room_pics, 'html.parser')
    for a in _legacy_soup.select('a.gi'): a['data-cat'] = 'suites'
    legacy_room_pics = str(_legacy_soup)
    d['title'] = f'<title>{H.escape(title)} | Le Grand Alcazar</title>'
    d['desc'] = f'<meta name="description" content="{H.escape(tag)}">'
    can = f'https://www.legrandalcazar.com{url}'
    alts = ''
    for x in LANGS:
        xpre = '' if x == 'fr' else f'/{x}'
        alts += f'<link rel="alternate" hreflang="{x}" href="https://www.legrandalcazar.com{xpre}/galerie">'
    alts += f'<link rel="alternate" hreflang="x-default" href="https://www.legrandalcazar.com/galerie">'
    d['links'] = f'<link rel="canonical" href="{can}">' + alts + breadcrumb_ld(l, title, can)
    d['body'] = f'p-galerie l-{l}'
    d['flags'] = [((('' if x == 'fr' else f'/{x}') + '/galerie'), ' on' if x == l else '', x) for x in LANGS]
    photo_html, _band_pre = _band_photo_html(bg_img, title)
    d['links'] += _band_pre
    # Type C (Photographique, v7 §5/§13) : fond clair, pas de filtre bleu — la galerie
    # elle-même est l'identité visuelle de cette page.
    # v8 §4 : surtitre "Galerie" (GALLERY[l][0]) + grand titre éditorial SIG_GALERIE — le
    # 2e élément de GALLERY reste utilisé tel quel pour la méta-description (desc ci-dessus).
    band = f'<header class="pagehead ph-c"><i class="orn c"></i><p class="kicker">{H.escape(title)}</p><h1>{H.escape(SIG_GALERIE[l])}</h1>{photo_html}</header>'
    gal_inner = gal_sec.decode_contents() if gal_sec else ''
    _gi_soup = BeautifulSoup(gal_inner, 'html.parser')
    for a in _gi_soup.select('a.gi'): a['data-cat'] = 'maison'
    gal_inner = str(_gi_soup)
    # v8 §12 : filtre réel (Tout / La Maison / Suites & Chambres / La Table) — mêmes libellés
    # déjà traduits que le menu principal (NAV), + GAL_ALL pour l'option "Tout".
    cats = [('', GAL_ALL[l]), ('maison', NAV[l]['notre-histoire']),
            ('suites', NAV[l]['suites-chambres-1']), ('table', NAV[l]['restaurant'])]
    filter_html = '<div class="gal-filter">' + ''.join(
        f'<button type="button" class="{"on" if c == "" else ""}" data-cat="{c}">{H.escape(lbl)}</button>'
        for c, lbl in cats) + '</div>'
    main = f'<main id="main">{band}<section class="page">{filter_html}<div class="gal-sec" style="margin-top:0">{gal_inner}<div class="collage">{legacy_room_pics}{resto_collage}</div></div></section></main>'
    out = head(d, 'galerie', url, page_image=bg_img) + header(d, solid=False, active_href=url) + '\n' + main + '\n' + footer(d)
    out += d['tail'].replace('?v=451', f'?v={VER}').replace('<script src="/js/account.js"></script>', '') + '<script defer src="/js/cookie-consent.js"></script>'
    dest = os.path.join(OUT, '' if l == 'fr' else l, 'galerie', 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf8').write(out)
    return dest

def _offer_card_html(l, pre, photo, surt, title, sig, duration, desc, inclus, cta_label, extra_note=''):
    import urllib.parse
    wa_msg = OD.WA_MESSAGE.get(l, OD.WA_MESSAGE['fr']).format(offer=title)
    wa_href = f'{WA}?text={urllib.parse.quote(wa_msg)}'
    cat = OD.CONTACT_CATEGORY_LABEL.get(l, OD.CONTACT_CATEGORY_LABEL['fr'])
    msg = OD.CONTACT_PREFILL_MSG.get(l, OD.CONTACT_PREFILL_MSG['fr']).format(offer=title)
    contact_href = f'{pre}/contact?cat={urllib.parse.quote(cat)}&msg={urllib.parse.quote(msg)}#contact-form'
    inclus_html = ''.join(f'<li>{H.escape(x)}</li>' for x in inclus)
    note_html = f'<p class="offer-note">{H.escape(extra_note)}</p>' if extra_note else ''
    return (f'<div class="offer-card rv"><div class="offer-img"><img src="{photo}" alt="" loading="lazy" width="800" height="600"></div>'
            f'<div class="offer-body"><p class="offer-eyebrow">{H.escape(surt)}</p><h2>{H.escape(title)}</h2>'
            f'<p class="sig">{H.escape(sig)}</p><p class="offer-duration">{H.escape(duration)}</p>'
            f'<p class="offer-desc">{H.escape(desc)}</p><ul class="offer-inclus">{inclus_html}</ul>{note_html}'
            f'<div class="offer-cta"><a class="btn hot" href="{wa_href}" target="_blank" rel="noopener">{H.escape(cta_label)} (WhatsApp)</a>'
            f'<a class="btn ghost" href="{contact_href}">{H.escape(cta_label)}</a></div></div></div>')

def build_offers_page(l):
    """Lot consolidé §7 — Offres & Séjours (réécriture complète). Suppression de l'ancien
    forfait « Parenthèse de Sérénité » (les prestations bien-être restent sur leur page dédiée).
    4 offres fixes dans l'ordre impératif du cahier, grille 2×2, exclusivement sur devis — aucun
    prix fixe, « à partir de » ou tarif enfant inventé. Source exclusive : offers_data.py (OD)."""
    h = read(l, 'book-online') or read('fr', 'book-online')
    d = split_page(h)
    nav_map = {u.split('/')[-1]: t for u, t in d['nav']}
    pre = '' if l == 'fr' else f'/{l}'
    # fix (pré-existant, repéré lors de la vérification finale §10) : priv_offers_block_html()
    # appelle U("home") pour renvoyer vers le bloc Privilèges Alcazar de l'accueil — l'accueil
    # est servi à la racine (pre + '/'), jamais à pre + '/home' (même convention que U ailleurs
    # dans ce fichier, ex. build_page/build_room_page).
    U = lambda slug: (pre if pre else '/') if slug == 'home' else f'{pre}/{slug}'
    url = f'{pre}/offres-et-sejours'
    title, tag, desc = OD.NAV_LABEL[l], OD.PAGE_TITLE[l], OD.PAGE_SEO_DESC[l]
    surt_page, sig_page = OD.PAGE_SURTITLE[l], OD.PAGE_SIGNATURE[l]
    d['title'] = f'<title>{H.escape(title)} | Le Grand Alcazar</title>'
    d['desc'] = f'<meta name="description" content="{H.escape(desc)}">'
    can = f'https://www.legrandalcazar.com{url}'
    alts = ''
    for x in LANGS:
        xpre = '' if x == 'fr' else f'/{x}'
        alts += f'<link rel="alternate" hreflang="{x}" href="https://www.legrandalcazar.com{xpre}/offres-et-sejours">'
    alts += '<link rel="alternate" hreflang="x-default" href="https://www.legrandalcazar.com/offres-et-sejours">'
    d['links'] = f'<link rel="canonical" href="{can}">' + alts + breadcrumb_ld(l, title, can)
    d['body'] = f'p-offres l-{l}'
    d['flags'] = [((('' if x == 'fr' else f'/{x}') + '/offres-et-sejours'), ' on' if x == l else '', x) for x in LANGS]
    photo_html, _band_pre = _band_photo_html('/assets/media/bo-tour.jpg', surt_page)
    d['links'] += _band_pre
    band = (f'<header class="pagehead ph-b ph-b-r"><div class="ph-grid">'
            f'<div class="ph-txt"><i class="orn c"></i><p class="kicker">{H.escape(surt_page)}</p><h1>{H.escape(tag)}</h1></div>{photo_html}</div></header>')

    intro_html = ''.join(f'<p>{H.escape(p)}</p>' for p in OD.PAGE_INTRO[l].split('\n\n'))

    # §7 : ordre impératif — Escapade à deux, Escapade en famille, L'Âme de Fès, Fès en Famille.
    cards_html = ''
    for i, (surt, ttl, sig, dur, dsc, inclus, cta) in enumerate(OD.OFFERS):
        extra = ''
        if i == 1:  # L'Escapade en famille — chambres communicantes si pertinent (cahier §7)
            extra = OD.CONNECTING_ROOMS_NOTE[l]
        elif i == 3:  # Fès en Famille — rappel des 2 excursions au choix (une seule incluse)
            extra = f"{OD.O4_EXCURSION_A[l]} — {OD.O4_EXCURSION_B[l]}. " + OD.CONNECTING_ROOMS_NOTE[l]
        cards_html += _offer_card_html(l, pre, OD.OFFER_PHOTOS[i], surt[l], ttl[l], sig[l], dur[l],
                                        dsc[l], inclus[l], cta[l], extra)

    tariff = (f'<div class="offer-tariff rv"><h2>{H.escape(OD.TARIFF_POLICY_TITLE[l])}</h2>'
              f'<p>{H.escape(OD.TARIFF_POLICY_TEXT[l])}</p>'
              f'<p>{H.escape(OD.TARIFF_ELIGIBILITY_NOTE[l])}</p>'
              f'<p>{H.escape(OD.CTA_BOOK_HINT[l])}</p></div>')

    priv_offers = priv_offers_block_html(l, U)  # cahier §13 — Privilèges Alcazar
    main = f'''<main id="main">{band}<section class="page suites wb-page" id="offres"><div class="in" style="max-width:1120px;margin:0 auto">
<div class="wb-intro rv"><p class="sig">{H.escape(sig_page)}</p>{intro_html}</div>
<div class="offer-grid">{cards_html}</div>
{tariff}
</div></section>{priv_offers}</main>'''
    out = head(d, 'offres-et-sejours', url, page_image='/assets/media/bo-tour.jpg') + header(d, solid=False, active_href=url) + '\n' + main + '\n' + footer(d)
    out += d['tail'].replace('?v=451', f'?v={VER}').replace('<script src="/js/account.js"></script>', '') + '<script defer src="/js/cookie-consent.js"></script>'
    dest = os.path.join(OUT, '' if l == 'fr' else l, 'offres-et-sejours', 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf8').write(out)
    return dest

def _desert_itin_html(l, itin, cls):
    days = ''
    for i in range(0, len(itin), 2):
        n = i // 2 + 1
        title, desc = itin[i][l], itin[i + 1][l]
        day_label = DS.DAY_LABEL[l].format(n=n)
        days += (f'<div class="desert-day"><span class="desert-day-n">{H.escape(day_label)}</span>'
                 f'<h3>{H.escape(title)}</h3><p>{H.escape(desc)}</p></div>')
    return f'<div class="desert-itin {cls}">{days}</div>'

def build_desert_page(l):
    """Lot consolidé §5 — Circuit privé Fès-Marrakech via le désert (nouvelle page individuelle,
    liée depuis Expériences, cf. experiences_full_html()). Source exclusive : desert_data.py
    (lui-même fidèle à COMMERCIAL_SPECIFICATIONS.md §5). Build en LGA_PREVIEW=1 → noindex
    global (cf. head()) : page en prévisualisation, sans mise en vente publique, conformément
    au cahier. Aucun agrément/garantie juridique non confirmé affirmé sur cette page."""
    h = read(l, 'book-online') or read('fr', 'book-online')
    d = split_page(h)
    pre = '' if l == 'fr' else f'/{l}'
    U = lambda slug: f'{pre}/{slug}'
    url = f'{pre}/circuit-desert'
    title, tag = DS.SURTITLE[l], DS.TITLE[l]
    desc = DS.SEO_LABEL[l]
    d['title'] = f'<title>{H.escape(title)} — {H.escape(DS.TITLE[l])} | Le Grand Alcazar</title>'
    d['desc'] = f'<meta name="description" content="{H.escape(desc)}">'
    can = f'https://www.legrandalcazar.com{url}'
    alts = ''
    for x in LANGS:
        xpre = '' if x == 'fr' else f'/{x}'
        alts += f'<link rel="alternate" hreflang="{x}" href="https://www.legrandalcazar.com{xpre}/circuit-desert">'
    alts += '<link rel="alternate" hreflang="x-default" href="https://www.legrandalcazar.com/circuit-desert">'
    d['links'] = f'<link rel="canonical" href="{can}">' + alts + breadcrumb_ld(l, title, can)
    d['body'] = f'p-circuitdesert l-{l}'
    d['flags'] = [((('' if x == 'fr' else f'/{x}') + '/circuit-desert'), ' on' if x == l else '', x) for x in LANGS]
    bg_img = '/assets/media/bo-tour.jpg'
    photo_html, _band_pre = _band_photo_html(bg_img, title)
    d['links'] += _band_pre
    band = (f'<header class="pagehead ph-b ph-b-r"><div class="ph-grid">'
            f'<div class="ph-txt"><i class="orn c"></i><p class="kicker">{H.escape(title)}</p><h1>{H.escape(tag)}</h1></div>{photo_html}</div></header>')

    intro_html = ''.join(f'<p>{H.escape(p)}</p>' for p in DS.INTRO[l].split('\n\n'))
    carac_html = f'<p class="desert-carac rv">{H.escape(DS.CARACTERISTIQUES[l])}</p>'

    itin_a = _desert_itin_html(l, DS.ITIN_A, 'desert-itin-a')
    itin_b = _desert_itin_html(l, DS.ITIN_B, 'desert-itin-b')
    dir_select = (f'<div class="desert-dir-select rv">'
                  f'<input type="radio" name="desert-dir-{l}" id="desert-dir-a-{l}" checked>'
                  f'<label for="desert-dir-a-{l}">{H.escape(DS.DIRECTION_A[l])}</label>'
                  f'<input type="radio" name="desert-dir-{l}" id="desert-dir-b-{l}">'
                  f'<label for="desert-dir-b-{l}">{H.escape(DS.DIRECTION_B[l])}</label>'
                  f'{itin_a}{itin_b}</div>')
    dir_css_scope = (f'<style>#desert-dir-a-{l}:checked ~ .desert-itin-a{{display:block}}'
                      f'#desert-dir-b-{l}:checked ~ .desert-itin-b{{display:block}}</style>')

    mandatory_note = (f'<div class="desert-note rv"><h3>{H.escape(DS.MANDATORY_NOTE_TITLE[l])}</h3>'
                       f'<p>{H.escape(DS.MANDATORY_NOTE[l])}</p></div>')

    heberg = (f'<div class="desert-heberg rv"><h2>{H.escape(DS.HEBERGEMENTS_TITLE[l])}</h2>'
              f'<ul class="exp-stops"><li>{H.escape(DS.HEBERGEMENT_MERZOUGA[l])}</li>'
              f'<li>{H.escape(DS.HEBERGEMENT_AIT[l])}</li></ul>'
              f'<p class="exp-note">{H.escape(DS.HEBERGEMENT_NOTE[l])}</p></div>')

    rows_html = ''.join(
        f'<div class="desert-tarif-row"><span>{H.escape(lbl[l])}</span>'
        f'<span class="desert-tarif-p">{H.escape(p)}&nbsp;<span class="cur">{H.escape(DS.TARIFS_UNIT[l].split("/")[0])}</span>/{H.escape(DS.TARIFS_UNIT[l].split("/")[1])}</span></div>'
        for lbl, p in DS.TARIFS_ROWS)
    tarifs = (f'<div class="desert-tarifs rv"><h2>{H.escape(DS.TARIFS_TITLE[l])}</h2>'
              f'<p class="exp-note">{H.escape(DS.TARIFS_NOTE[l])}</p>'
              f'<div class="desert-tarif-rows">{rows_html}</div>'
              f'<p class="exp-price exp-price-lg">{H.escape(DS.DISPLAY_FROM_PRICE[l])}</p></div>')

    _desert_cur = DS.TARIFS_UNIT[l].split('/')[0].strip()
    calc = f'''<div class="desert-calc rv"><h2>{H.escape(DS.CALC_TITLE[l])}</h2>
<label for="desert-travelers-{l}">{H.escape(DS.CALC_TRAVELERS_LABEL[l])}</label>
<select id="desert-travelers-{l}" class="desert-travelers-select">
<option value="2">2</option><option value="3">3</option><option value="4">4</option>
<option value="5">5</option><option value="6">6</option>
</select>
<div class="desert-calc-result">
<p>{H.escape(DS.CALC_PER_PERSON_LABEL[l])} : <span class="desert-pp" id="desert-pp-{l}"></span></p>
<p>{H.escape(DS.CALC_TOTAL_LABEL[l])} : <span class="desert-total" id="desert-total-{l}"></span></p>
</div></div>
<script>(function(){{
var rates={{2:5990,3:4990,4:4490,5:4490,6:4490}};
var sel=document.getElementById('desert-travelers-{l}'),pp=document.getElementById('desert-pp-{l}'),tot=document.getElementById('desert-total-{l}');
function upd(){{var n=parseInt(sel.value,10),r=rates[n];if(!r){{pp.textContent='—';tot.textContent='—';return}}
pp.textContent=r.toLocaleString('fr-FR')+' {_desert_cur}';tot.textContent=(r*n).toLocaleString('fr-FR')+' {_desert_cur}'}}
sel.addEventListener('change',upd);upd();}})();</script>'''

    inclus = (f'<div class="desert-inclus-grid rv">'
              f'<div><h3>{H.escape(DS.INCLUS_TITLE[l])}</h3><ul class="exp-stops">'
              + ''.join(f'<li>{H.escape(x)}</li>' for x in DS.INCLUS_ITEMS[l]) + '</ul></div>'
              f'<div><h3>{H.escape(DS.NON_INCLUS_TITLE[l])}</h3><ul class="exp-stops">'
              + ''.join(f'<li>{H.escape(x)}</li>' for x in DS.NON_INCLUS_ITEMS[l]) + '</ul></div></div>')

    legal = f'<p class="desert-legal rv">{H.escape(DS.LEGAL_MENTION[l])}</p>'

    import urllib.parse
    wa_href = f'{WA}?text={urllib.parse.quote(DS.WA_MESSAGE.get(l, DS.WA_MESSAGE["fr"]))}'
    cta = f'<a class="btn hot" href="{wa_href}" target="_blank" rel="noopener">{H.escape(DS.CTA[l])}</a>'

    main = f'''<main id="main">{band}<section class="page suites wb-page"><div class="in" style="max-width:1120px;margin:0 auto">
<div class="wb-intro rv">{intro_html}</div>
{carac_html}
{dir_css_scope}{dir_select}
{mandatory_note}
{heberg}
{tarifs}
{calc}
{inclus}
<div class="desert-cta-wrap rv">{cta}</div>
{legal}
</div></section></main>'''
    out = head(d, 'circuit-desert', url, page_image=bg_img) + header(d, solid=False, active_href=url) + '\n' + main + '\n' + footer(d)
    out += d['tail'].replace('?v=451', f'?v={VER}').replace('<script src="/js/account.js"></script>', '') + '<script defer src="/js/cookie-consent.js"></script>'
    dest = os.path.join(OUT, '' if l == 'fr' else l, 'circuit-desert', 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf8').write(out)
    return dest

def build_carnet_page(l):
    """Page dédiée Carnet de Fès : reprend telles quelles les excursions réelles déjà décrites
    sur l'ancienne page /services (titres + descriptions + photos originales, data-t/data-d),
    à l'exclusion du Restaurant et des Cours de cuisine déjà mis en avant ailleurs — aucun
    contenu nouveau, simple mise en avant éditoriale de l'existant. v8 §14 : distingue
    désormais ces excursions réservables d'un premier article éditorial complet (sur un sujet
    déjà présent sur le site, cf. CARNET_ARTICLE)."""
    h = read(l, 'book-online') or read('fr', 'book-online')
    d = split_page(h)
    pre = '' if l == 'fr' else f'/{l}'
    url = f'{pre}/carnet-de-fes'
    title, tag = CARNET[l]
    serv = soup(l, 'services') or soup('fr', 'services')
    items = serv.select('.grid3 a.gi')[2:]  # on laisse de côté Restaurant / Cours de cuisine
    bg_img = items[0]['href'] if items else '/assets/media/bo-tour.jpg'
    cards = ''
    for a in items:
        img, t, desc = a.select_one('img')['src'], a.get('data-t', ''), a.get('data-d', '').split('\n')[0]
        cards += f'<article class="pcard rv"><div class="pimg"><img src="{img}" alt="{H.escape(t)}" loading="lazy" width="800" height="600"></div><div class="pb"><h3>{H.escape(t)}</h3><p class="pm">{H.escape(desc)}</p></div></article>'
    # v8 §14 : le premier article s'appuie sur la photo réelle "Tanneries Chouara" déjà
    # présente sur /services (aucune nouvelle photo).
    tannerie_a = next((a for a in items if a.get('data-t', '') == 'Tanneries Chouara'), None)
    art_img = tannerie_a.select_one('img')['src'] if tannerie_a else bg_img
    art_title, art_chapo, art_paras = CARNET_ARTICLE.get(l, CARNET_ARTICLE['fr'])
    article_html = (f'<article class="carnet-art"><div class="pimg"><img src="{art_img}" alt="{H.escape(art_title)}" loading="lazy" width="1000" height="750"></div>'
                     f'<div class="carnet-art-txt"><h3>{H.escape(art_title)}</h3><p class="chapo">{H.escape(art_chapo)}</p>'
                     + ''.join(f'<p>{H.escape(p)}</p>' for p in art_paras) + '</div></article>')
    d['title'] = f'<title>{H.escape(title)} | Le Grand Alcazar</title>'
    d['desc'] = f'<meta name="description" content="{H.escape(tag)}">'
    can = f'https://www.legrandalcazar.com{url}'
    alts = ''
    for x in LANGS:
        xpre = '' if x == 'fr' else f'/{x}'
        alts += f'<link rel="alternate" hreflang="{x}" href="https://www.legrandalcazar.com{xpre}/carnet-de-fes">'
    alts += '<link rel="alternate" hreflang="x-default" href="https://www.legrandalcazar.com/carnet-de-fes">'
    # SEO v7 §20 : schéma Article (mise en avant éditoriale des excursions réelles du riad) —
    # pas de date de publication : aucune date réelle n'étant disponible, on n'en invente pas.
    article_ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': title, 'description': tag,
                  'publisher': {'@type': 'Organization', 'name': 'Le Grand Alcazar - Riad'}}
    if items:
        article_ld['image'] = f"https://www.legrandalcazar.com{items[0]['href']}"
    d['links'] = (f'<link rel="canonical" href="{can}">' + alts + breadcrumb_ld(l, title, can)
                  + f'<script type="application/ld+json">{json.dumps(article_ld, ensure_ascii=False)}</script>')
    d['body'] = f'p-carnet l-{l}'
    d['flags'] = [((('' if x == 'fr' else f'/{x}') + '/carnet-de-fes'), ' on' if x == l else '', x) for x in LANGS]
    photo_html, _band_pre = _band_photo_html(bg_img, title)
    d['links'] += _band_pre
    # Type B (Éditorial, v7 §5/§15), photo à gauche — alterne avec Offres & Séjours (à droite).
    # v8 §4 : même convention surtitre/grand-titre que Bien-être/Expériences/Galerie/Offres.
    band = (f'<header class="pagehead ph-b"><div class="ph-grid">'
            f'<div class="ph-txt"><i class="orn c"></i><p class="kicker">{H.escape(title)}</p><h1>{H.escape(tag)}</h1></div>{photo_html}</div></header>')
    main = f'''<main id="main">{band}<section class="page suites"><div class="in" style="max-width:1120px;margin:0 auto">
<div class="wb-sec wb-massage"><h2>{H.escape(CARNET_EXCURSIONS_H[l])}</h2><div class="pgrid" style="margin-top:0">{cards}</div></div>
<div class="wb-sec carnet-articles"><h2>{H.escape(CARNET_ARTICLES_H[l])}</h2>{article_html}</div>
</div></section></main>'''
    out = head(d, 'carnet-de-fes', url, page_image=bg_img) + header(d, solid=False, active_href=url) + '\n' + main + '\n' + footer(d)
    out += d['tail'].replace('?v=451', f'?v={VER}').replace('<script src="/js/account.js"></script>', '') + '<script defer src="/js/cookie-consent.js"></script>'
    dest = os.path.join(OUT, '' if l == 'fr' else l, 'carnet-de-fes', 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf8').write(out)
    return dest

# ------------------------------------------------------------- pages légales (cahier v8 §4/§5/§7/§8)
# Scaffold générique partagé par toutes les pages légales (mentions légales, CGV, confidentialité,
# cookies) — même principe que build_carnet_page (reprise de la structure header/footer via le
# gabarit 'book-online', bandeau Type B éditorial), mais contenu 100% généré depuis des dict/listes
# fournies par l'appelant plutôt que par scraping, puisqu'il n'existe aucune page Wix équivalente.
LEGAL_PAGES = []  # rempli plus bas : (slug, surtitre_dict, titre_dict, tag_dict)

def _legal_row(label, value):
    return f'<div class="legal-row"><dt>{H.escape(label)}</dt><dd>{H.escape(value)}</dd></div>'

def _legal_dl(rows):
    return f'<div class="legal-dl">{"".join(_legal_row(a, b) for a, b in rows)}</div>'

def build_legal_page(l, slug, surtitre, title_d, tag_d, body_html, bg_img='/assets/media/bo-tour.jpg'):
    """Construit une page légale générique (même échafaudage que build_carnet_page) : bandeau
    éditorial Type B, corps fourni par l'appelant (déjà en HTML, texte déjà échappé), footer/header
    inchangés. Pas de contenu nouveau au-delà de celui préparé par l'appelant depuis le cahier."""
    h = read(l, 'book-online') or read('fr', 'book-online')
    d = split_page(h)
    pre = '' if l == 'fr' else f'/{l}'
    url = f'{pre}/{slug}'
    title, tag = title_d[l], tag_d[l]
    d['title'] = f'<title>{H.escape(title)} | Le Grand Alcazar</title>'
    d['desc'] = f'<meta name="description" content="{H.escape(tag)}">'
    can = f'https://www.legrandalcazar.com{url}'
    alts = ''
    for x in LANGS:
        xpre = '' if x == 'fr' else f'/{x}'
        alts += f'<link rel="alternate" hreflang="{x}" href="https://www.legrandalcazar.com{xpre}/{slug}">'
    alts += f'<link rel="alternate" hreflang="x-default" href="https://www.legrandalcazar.com/{slug}">'
    d['links'] = (f'<link rel="canonical" href="{can}">' + alts + breadcrumb_ld(l, title, can)
                  + '<meta name="robots" content="noindex, follow">')
    d['body'] = f'p-legal l-{l}'
    d['flags'] = [((('' if x == 'fr' else f'/{x}') + f'/{slug}'), ' on' if x == l else '', x) for x in LANGS]
    photo_html, _band_pre = _band_photo_html(bg_img, title)
    d['links'] += _band_pre
    band = (f'<header class="pagehead ph-b"><div class="ph-grid">'
            f'<div class="ph-txt"><i class="orn c"></i><p class="kicker">{H.escape(surtitre[l])}</p>'
            f'<h1>{H.escape(title)}</h1></div>{photo_html}</div></header>')
    main = f'''<main id="main">{band}<section class="page suites legal-page"><div class="in" style="max-width:860px;margin:0 auto">
{body_html}
</div></section></main>'''
    out = head(d, slug, url, page_image=None) + header(d, solid=False, active_href=url) + '\n' + main + '\n' + footer(d)
    out += d['tail'].replace('?v=451', f'?v={VER}').replace('<script src="/js/account.js"></script>', '') + '<script defer src="/js/cookie-consent.js"></script>'
    dest = os.path.join(OUT, '' if l == 'fr' else l, slug, 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf8').write(out)
    return dest

def mentions_legales_body_html(l):
    """Cahier §4 — Mentions légales : identité de l'éditeur, classement, autorisation,
    direction de la publication, hébergement, autres dispositions. Contenu intégralement repris
    de legal_data.py (aucune donnée inventée)."""
    rows41 = [(LD.L4_1_LABELS[k][l], LD.L4_1_VALUES[k]) for k in LD.L4_1_ORDER]
    s41 = (f'<div class="legal-sec"><h2>{H.escape(LD.L4_1_H[l])}</h2>'
           f'<p>{H.escape(LD.L4_1_COMPANY_TYPE[l])}</p>{_legal_dl(rows41)}</div>')
    rows42 = [(LD.L4_2_LABELS['type'][l], '')]
    # le type (maison d'hôtes 1ère catégorie) est un intitulé, pas une paire libellé/valeur —
    # traité à part en <p>, puis les 3 vraies paires libellé/valeur.
    rows42 = [(LD.L4_2_LABELS['decision'][l], LD.L4_2_VALUES['decision']),
              (LD.L4_2_LABELS['date'][l], LD.L4_2_VALUES['date']),
              (LD.L4_2_LABELS['autorite'][l], LD.L4_2_VALUES['autorite'])]
    s42 = (f'<div class="legal-sec"><h2>{H.escape(LD.L4_2_H[l])}</h2>'
           f'<p>{H.escape(LD.L4_2_LABELS["type"][l])}</p>{_legal_dl(rows42)}</div>')
    rows43 = [(LD.L4_3_LABELS['num'][l], LD.L4_3_VALUES['num']),
              (LD.L4_3_LABELS['date'][l], LD.L4_3_VALUES['date']),
              (LD.L4_3_LABELS['autorite'][l], LD.L4_3_VALUES['autorite'])]
    s43 = f'<div class="legal-sec"><h2>{H.escape(LD.L4_3_H[l])}</h2>{_legal_dl(rows43)}</div>'
    s44 = f'<div class="legal-sec"><h2>{H.escape(LD.L4_4_H[l])}</h2><p>{H.escape(LD.L4_4_P[l])}</p></div>'
    rows45 = [(LD.L4_5_LABELS['nom'][l], LD.L4_5_VALUES['nom']),
              (LD.L4_1_LABELS['capital'][l], LD.L4_5_VALUES['capital']),
              (LD.L4_5_LABELS['rc'][l], LD.L4_5_VALUES['rc']),
              (LD.L4_5_LABELS['adresse'][l], LD.L4_5_VALUES['adresse']),
              (LD.L4_5_LABELS['site'][l], LD.L4_5_VALUES['site']),
              (LD.L4_5_LABELS['contact'][l], LD.L4_5_VALUES['contact']),
              (LD.L4_5_LABELS['retenu'][l], LD.L4_5_VALUES['retenu'])]
    s45 = (f'<div class="legal-sec"><h2>{H.escape(LD.L4_5_H[l])}</h2>'
           f'<p>{H.escape(LD.L4_5_INTRO[l])}</p>'
           f'<p>{H.escape(LD.L4_5_LABELS["type"][l])}</p>{_legal_dl(rows45)}'
           f'<p class="legal-note">{H.escape(LD.L4_5_NOTE[l])}</p></div>')
    sub46 = (
        f'<h3>{H.escape(LD.L4_6_PI_H[l])}</h3>' + ''.join(f'<p>{H.escape(p[l])}</p>' for p in LD.L4_6_PI_P)
        + f'<h3>{H.escape(LD.L4_6_INFO_H[l])}</h3>' + ''.join(f'<p>{H.escape(p[l])}</p>' for p in LD.L4_6_INFO_P)
        + f'<h3>{H.escape(LD.L4_6_EXT_H[l])}</h3><p>{H.escape(LD.L4_6_EXT_P[l])}</p>'
        + f'<h3>{H.escape(LD.L4_6_RGPD_H[l])}</h3><p>{H.escape(LD.L4_6_RGPD_P[l])} '
        f'<a class="link arrow" href="{_legal_url(l, "politique-de-confidentialite")}">{H.escape(LD.L4_6_RGPD_LINK[l])}</a></p>'
        + f'<h3>{H.escape(LD.L4_6_COOKIES_H[l])}</h3><p><a class="link arrow" href="{_legal_url(l, "politique-de-cookies")}">{H.escape(LD.L4_6_COOKIES_LINK[l])}</a></p>'
        + f'<h3>{H.escape(LD.L4_6_CGV_H[l])}</h3><p><a class="link arrow" href="{_legal_url(l, "conditions-generales-de-vente")}">{H.escape(LD.L4_6_CGV_LINK[l])}</a></p>'
        + f'<h3>{H.escape(LD.L4_6_LAW_H[l])}</h3><p>{H.escape(LD.L4_6_LAW_P[l])}</p>'
        + f'<h3>{H.escape(LD.L4_6_CONTACT_H[l])}</h3><p>{H.escape(LD.L4_6_CONTACT_P[l])}</p>')
    s46 = f'<div class="legal-sec"><h2>{H.escape(LD.L4_6_H[l])}</h2>{sub46}</div>'
    return s41 + s42 + s43 + s44 + s45 + s46

def _legal_url(l, slug):
    pre = '' if l == 'fr' else f'/{l}'
    return f'{pre}/{slug}'

def build_mentions_legales(l):
    return build_legal_page(l, 'mentions-legales', LD.LEGAL_SURTITRE, LD.LEGAL_TITLE, LD.LEGAL_TAG,
                             mentions_legales_body_html(l))

# ------------------------------------------------------------- CGV (cahier v8 §5)
def _cgv_article_html(num, title, blocks, l):
    body = ''
    for kind, payload in blocks:
        if kind == 'p':
            body += f'<p>{H.escape(payload[l])}</p>'
        elif kind == 'ul':
            body += '<ul>' + ''.join(f'<li>{H.escape(item[l])}</li>' for item in payload) + '</ul>'
        elif kind == 'table':
            rows = ''.join(f'<tr><td>{H.escape(a[l])}</td><td>{H.escape(b[l])}</td></tr>' for a, b in payload)
            body += f'<table class="legal-table"><tbody>{rows}</tbody></table>'
    anchor = f'art-{num}'
    return (f'<div class="legal-art" id="{anchor}"><h3>{H.escape(CD.ART[l])} {num} — '
            f'{H.escape(title[l])}</h3>{body}</div>')

def _cgv_sommaire_html(articles_with_nums, l):
    items = ''.join(f'<li><a href="#art-{num}">{H.escape(CD.ART[l])} {num} — {H.escape(title[l])}</a></li>'
                     for num, title in articles_with_nums)
    return f'<nav class="legal-sommaire" aria-label="{H.escape(CD.CGV_SOMMAIRE_H[l])}"><ol>{items}</ol></nav>'

def cgv_body_html(l):
    """Cahier v8 §5 — CGV hébergement (1-25) + prestations complémentaires (26-44) + synthèse
    tarifaire (§5.3). L'article 37 (circuit désert) respecte le garde-fou DESERT_CIRCUIT_PUBLISHED :
    visible uniquement en prévisualisation ou une fois le circuit activé en production (cf. §6.5)."""
    prest = list(CD.ARTICLES_PRESTATIONS)
    if PREVIEW or DESERT_CIRCUIT_PUBLISHED:
        prest = sorted(prest + [CD.ARTICLE_37], key=lambda a: a[0])
    sommaire1 = _cgv_sommaire_html([(n, t) for n, t, _ in CD.ARTICLES_HEBERGEMENT], l)
    sommaire2 = _cgv_sommaire_html([(n, t) for n, t, _ in prest], l)
    arts1 = ''.join(_cgv_article_html(n, t, b, l) for n, t, b in CD.ARTICLES_HEBERGEMENT)
    arts2 = ''.join(_cgv_article_html(n, t, b, l) for n, t, b in prest)
    synth = (f'<div class="legal-sec"><h2>{H.escape(CD.SYNTH_H[l])}</h2>'
             f'<h3>{H.escape(CD.SYNTH_FLEX_H[l])}</h3><p>{H.escape(CD.SYNTH_FLEX_P[l])}</p>'
             f'<h3>{H.escape(CD.SYNTH_NONREF_H[l])}</h3><p>{H.escape(CD.SYNTH_NONREF_P[l])}</p></div>')
    version = (f'<p class="legal-note">{H.escape(CD.CGV_VERSION_LABEL[l])} : '
               f'{H.escape(CD.CGV_VERSION_DATE_DISPLAY[l])}</p>')
    return (f'<div class="legal-sec"><p>{H.escape(CD.CGV_INTRO[l])}</p>{version}'
            f'<h2 class="legal-sommaire-h">{H.escape(CD.CGV_SOMMAIRE_H[l])}</h2>'
            f'<h3>{H.escape(CD.CGV_PART1_H[l])}</h3>{sommaire1}'
            f'<h3>{H.escape(CD.CGV_PART2_H[l])}</h3>{sommaire2}</div>'
            f'<div class="legal-sec"><h2>{H.escape(CD.CGV_PART1_H[l])}</h2>{arts1}</div>'
            f'<div class="legal-sec"><h2>{H.escape(CD.CGV_PART2_H[l])}</h2>{arts2}</div>'
            + synth)

def build_cgv(l):
    return build_legal_page(l, 'conditions-generales-de-vente', CD.CGV_SURTITRE, CD.CGV_TITLE, CD.CGV_TAG,
                             cgv_body_html(l))

# ------------------------------------------------------- Politique de confidentialité (cahier v8 §7)
def confidentialite_body_html(l):
    """Cahier v8 §7 — Politique de confidentialité : responsable du traitement, cadre général,
    données collectées, finalités, prestataires (actifs vs prévus), HotelRunner, newsletter,
    destinataires/sécurité, enfants, conservation (durées indicatives, non encore appliquées),
    droits et contact. Contenu intégralement repris de privacy_data.py (aucune donnée inventée)."""
    updated = (f'<p class="legal-note">{H.escape(PRV.PRIV_UPDATED_LABEL[l])} : '
               f'{H.escape(PRV.PRIV_UPDATED_DATE[l])}</p>')
    s1 = f'<div class="legal-sec"><h2>{H.escape(PRV.P1_H[l])}</h2><p>{H.escape(PRV.P1_P[l])}</p></div>'
    s2 = f'<div class="legal-sec"><h2>{H.escape(PRV.P2_H[l])}</h2><p>{H.escape(PRV.P2_P[l])}</p></div>'
    s3 = (f'<div class="legal-sec"><h2>{H.escape(PRV.P3_H[l])}</h2><p>{H.escape(PRV.P3_INTRO[l])}</p>'
          f'<ul>' + ''.join(f'<li>{H.escape(it[l])}</li>' for it in PRV.P3_ITEMS) + '</ul>'
          f'<p class="legal-note">{H.escape(PRV.P3_NOTE[l])}</p></div>')
    s4 = (f'<div class="legal-sec"><h2>{H.escape(PRV.P4_H[l])}</h2><p>{H.escape(PRV.P4_INTRO[l])}</p>'
          f'<ul>' + ''.join(f'<li>{H.escape(it[l])}</li>' for it in PRV.P4_ITEMS) + '</ul></div>')
    rows5 = ''.join(
        f'<tr><td>{H.escape(name[l])}</td><td>{H.escape((PRV.P5_ACTIVE_LABEL if status == "active" else PRV.P5_PLANNED_LABEL)[l])}</td><td>{H.escape(role[l])}</td></tr>'
        for status, name, role in PRV.P5_ITEMS)
    s5 = (f'<div class="legal-sec"><h2>{H.escape(PRV.P5_H[l])}</h2><p>{H.escape(PRV.P5_INTRO[l])}</p>'
          f'<table class="legal-table"><tbody>{rows5}</tbody></table></div>')
    s6 = (f'<div class="legal-sec"><h2>{H.escape(PRV.P6_H[l])}</h2>'
          + ''.join(f'<p>{H.escape(p[l])}</p>' for p in PRV.P6_P) + '</div>')
    s7 = (f'<div class="legal-sec"><h2>{H.escape(PRV.P7_H[l])}</h2>'
          + ''.join(f'<p>{H.escape(p[l])}</p>' for p in PRV.P7_P) + '</div>')
    s8 = (f'<div class="legal-sec"><h2>{H.escape(PRV.P8_H[l])}</h2>'
          + ''.join(f'<p>{H.escape(p[l])}</p>' for p in PRV.P8_P) + '</div>')
    s9 = (f'<div class="legal-sec"><h2>{H.escape(PRV.P9_H[l])}</h2>'
          + ''.join(f'<p>{H.escape(p[l])}</p>' for p in PRV.P9_P) + '</div>')
    s10 = (f'<div class="legal-sec"><h2>{H.escape(PRV.P10_H[l])}</h2><p>{H.escape(PRV.P10_INTRO[l])}</p>'
           f'<ul>' + ''.join(f'<li>{H.escape(it[l])}</li>' for it in PRV.P10_ITEMS) + '</ul></div>')
    s11 = (f'<div class="legal-sec"><h2>{H.escape(PRV.P11_H[l])}</h2>'
           + ''.join(f'<p>{H.escape(p[l])}</p>' for p in PRV.P11_P)
           + f'<p><a class="link arrow" href="{_legal_url(l, "politique-de-cookies")}">'
           f'{H.escape(PRV.P11_COOKIES_LINK[l])}</a></p></div>')
    return updated + s1 + s2 + s3 + s4 + s5 + s6 + s7 + s8 + s9 + s10 + s11

def build_confidentialite(l):
    return build_legal_page(l, 'politique-de-confidentialite', PRV.PRIV_SURTITRE, PRV.PRIV_TITLE,
                             PRV.PRIV_TAG, confidentialite_body_html(l))

# ------------------------------------------------------- Politique de cookies (cahier v8 §8.1)
def politique_de_cookies_body_html(l):
    """Cahier v8 §8.1 — Politique de cookies : cookies/technologies similaires, catégories
    (nécessaires/préférences/statistiques/publicité), services externes, gestion et retrait du
    consentement, durée de conservation des choix (6 mois), paramètres du navigateur, contact.
    Contenu intégralement repris de cookies_data.py — aucun nom de cookie ni durée propre à un
    service non encore configuré n'est inventé (cahier §8.1)."""
    secs = [
        (CKD.C1_H, CKD.C1_P), (CKD.C2_H, CKD.C2_P), (CKD.C3_H, CKD.C3_P), (CKD.C4_H, CKD.C4_P),
        (CKD.C5_H, CKD.C5_P), (CKD.C6_H, CKD.C6_P), (CKD.C7_H, CKD.C7_P), (CKD.C8_H, CKD.C8_P),
        (CKD.C9_H, CKD.C9_P), (CKD.C10_H, CKD.C10_P),
    ]
    return ''.join(
        f'<div class="legal-sec"><h2>{H.escape(h[l])}</h2><p>{H.escape(p[l])}</p></div>'
        for h, p in secs)

def build_cookies(l):
    return build_legal_page(l, 'politique-de-cookies', CKD.COOKIES_SURTITRE, CKD.COOKIES_TITLE,
                             CKD.COOKIES_TAG, politique_de_cookies_body_html(l))

def build_cookie_consent_js():
    """Génère /js/cookie-consent.js à partir du gabarit cookie_consent.js.tmpl : un seul
    fichier, identique pour toutes les pages/langues, avec les chaînes des 9 langues du bandeau
    de consentement et du gestionnaire de préférences (cookies_data.py) injectées en JSON. La
    langue active est déterminée côté client via l'attribut lang de <html> (cf. le gabarit)."""
    i18n = {}
    for l in LANGS:
        i18n[l] = {
            'title': CKD.BANNER_TITLE[l], 'text1': CKD.BANNER_TEXT_1[l], 'text2': CKD.BANNER_TEXT_2[l],
            'accept': CKD.BTN_ACCEPT_ALL[l], 'reject': CKD.BTN_REJECT_ALL[l], 'customize': CKD.BTN_CUSTOMIZE[l],
            'catNecessary': CKD.CAT_NECESSARY_LABEL[l], 'catNecessaryDesc': CKD.CAT_NECESSARY_DESC[l],
            'catPreferences': CKD.CAT_PREFERENCES_LABEL[l], 'catPreferencesDesc': CKD.CAT_PREFERENCES_DESC[l],
            'catStatistics': CKD.CAT_STATS_LABEL[l], 'catStatisticsDesc': CKD.CAT_STATS_DESC[l],
            'catAdvertising': CKD.CAT_ADS_LABEL[l], 'catAdvertisingDesc': CKD.CAT_ADS_DESC[l],
            'managerTitle': CKD.MANAGER_TITLE[l], 'alwaysOn': CKD.MANAGER_ALWAYS_ON[l],
            'save': CKD.MANAGER_SAVE[l], 'close': CKD.MANAGER_CLOSE[l], 'policyLink': CKD.MANAGER_POLICY_LINK[l],
        }
    tmpl = open(os.path.join(BUILD, 'cookie_consent.js.tmpl'), encoding='utf8').read()
    out = tmpl.replace('__LGA_COOKIE_I18N__', json.dumps(i18n, ensure_ascii=False))
    dest = os.path.join(OUT, 'js', 'cookie-consent.js')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf8').write(out)
    return dest

# ---------------------------------------------------------------- construction
_PT_TITLE = _t('Patios, galeries & terrasses', 'Patios, galleries & terraces', 'Patios, galerías y terrazas',
               'Patii, gallerie e terrazze', 'Patios, Galerien & Terrassen', 'الصحن والأروقة والسطوح',
               '庭院、回廊与露台', '파티오, 회랑 그리고 테라스', 'Дворики, галереи и террасы')
_PT_INTRO = _t("Un aperçu complémentaire de l'architecture du riad — zelliges, bois sculpté, "
               "ferronnerie — et de ses terrasses.",
               "A further glimpse of the riad's architecture — zellige, carved wood, wrought iron — and its terraces.",
               "Una mirada complementaria a la arquitectura del riad — zellige, madera tallada, "
               "forja — y sus terrazas.",
               "Uno sguardo complementare sull'architettura del riad — zellige, legno intagliato, "
               "ferro battuto — e le sue terrazze.",
               "Ein weiterer Einblick in die Architektur des Riads — Zellije, geschnitztes Holz, "
               "Schmiedeeisen — und seine Terrassen.",
               "لمحة إضافية عن عمارة الرياض — الزليج والخشب المنحوت والحديد المطروق — وسطوحه.",
               "里亚德建筑的更多风貌——瓷砖拼花、雕花木作、锻铁工艺——及其露台。",
               "리아드 건축의 또 다른 모습 — 젤리지 타일, 조각 목공, 단조 철공 — 그리고 테라스.",
               "Ещё один взгляд на архитектуру риада — зеллидж, резное дерево, кованое железо — и его террасы.")

# v8 addendum §1 (01/12/2026) : (fichier, légende FR brève, alt) — références statiques locales
# directes vers des photos déjà optimisées (converties/copiées dans assets/media), sans dépendre
# du mécanisme d'extraction existant (soup()/.gal-sec), qui reste intact et inchangé ailleurs.
_PT_PHOTOS = [
    ('lga-pt-patio-bleu.jpg', _t('Le patio central, entre zelliges et galeries.', "The central patio, amid zellige tilework and galleries.", 'El patio central, entre zellige y galerías.', 'Il patio centrale, tra zellige e gallerie.', 'Der zentrale Patio, zwischen Zellije und Galerien.', 'الصحن المركزي بين الزليج والأروقة.', '庭院中央，瓷砖拼花与回廊相映。', '젤리지 타일과 회랑으로 둘러싸인 중앙 파티오.', 'Центральный дворик среди зеллиджа и галерей.')),
    ('lga-pt-patio-historique.jpg', _t('Une autre perspective sur le patio historique.', 'Another view of the historic patio.', 'Otra perspectiva del patio histórico.', "Un'altra prospettiva sul patio storico.", 'Eine weitere Perspektive auf den historischen Patio.', 'منظور آخر للصحن التاريخي.', '历史庭院的另一视角。', '역사적인 파티오의 또 다른 시점.', 'Другой ракурс исторического дворика.')),
    ('lga-pt-galerie-etage.jpg', _t("La galerie de l'étage, ouverte sur le patio.", 'The upper gallery, open onto the patio.', 'La galería del piso superior, abierta al patio.', 'La galleria del piano superiore, aperta sul patio.', 'Die Galerie im Obergeschoss, zum Patio hin offen.', 'الرواق العلوي المطل على الصحن.', '面向庭院的楼上回廊。', '파티오로 열린 위층 회랑.', 'Галерея верхнего этажа, выходящая во дворик.')),
    ('lga-pt-luminaire.jpg', _t('Un luminaire traditionnel en verre coloré.', 'A traditional coloured-glass lamp.', 'Una lámpara tradicional de vidrio de color.', 'Una lampada tradizionale in vetro colorato.', 'Eine traditionelle Lampe aus buntem Glas.', 'مصباح تقليدي من الزجاج الملون.', '彩色玻璃制成的传统灯饰。', '전통 색유리 조명.', 'Традиционный светильник из цветного стекла.')),
    ('lga-pt-platre-sculpte.jpg', _t('Détail de plâtre sculpté, savoir-faire des artisans fassis.', "Detail of carved plasterwork, the craft of Fès's artisans.", 'Detalle de yeso tallado, saber hacer de los artesanos fasíes.', 'Dettaglio di gesso scolpito, il saper fare degli artigiani fassi.', 'Detail geschnitzten Stucks, Handwerkskunst der Fès-Handwerker.', 'تفصيل من الجبس المنحوت، من حرفية الصناع الفاسيين.', '雕花灰泥细节，展现非斯工匠的技艺。', '페스 장인의 솜씨가 담긴 조각 회반죽 디테일.', 'Деталь резной лепнины — мастерство фесских ремесленников.')),
    ('lga-pt-salon-rose.jpg', _t('Un salon traditionnel, aux couleurs chaleureuses.', 'A traditional sitting room, in warm colours.', 'Un salón tradicional, de colores cálidos.', 'Un salotto tradizionale, dai colori caldi.', 'Ein traditionelles Wohnzimmer in warmen Farben.', 'صالون تقليدي بألوان دافئة.', '色调温暖的传统客厅。', '따뜻한 색감의 전통 응접실.', 'Традиционная гостиная в тёплых тонах.')),
    ('lga-pt-passage-bois.jpg', _t('Un passage boisé, entre portes et miroirs anciens.', 'A wood-panelled passage, between old doors and mirrors.', 'Un pasillo de madera, entre puertas y espejos antiguos.', 'Un passaggio in legno, tra porte e specchi antichi.', 'Ein holzvertäfelter Durchgang zwischen alten Türen und Spiegeln.', 'ممر خشبي بين أبواب ومرايا قديمة.', '古老门窗与镜子之间的木饰通道。', '오래된 문과 거울 사이로 이어지는 목재 통로.', 'Деревянный проход среди старинных дверей и зеркал.')),
    ('lga-pt-verriere.jpg', _t('La verrière qui laisse entrer la lumière du jour.', 'The skylight that lets the daylight in.', 'El tragaluz que deja entrar la luz del día.', 'Il lucernario che lascia entrare la luce del giorno.', 'Das Oberlicht, durch das Tageslicht einfällt.', 'السقف الزجاجي الذي يسمح بدخول ضوء النهار.', '引入日光的玻璃天棚。', '햇빛이 스며드는 채광창.', 'Стеклянная крыша, пропускающая дневной свет.')),
    ('lga-pt-terrasse-panorama.jpg', _t('Vue panoramique depuis la terrasse.', 'A panoramic view from the terrace.', 'Vista panorámica desde la terraza.', 'Vista panoramica dalla terrazza.', 'Panoramablick von der Terrasse.', 'إطلالة بانورامية من السطح.', '露台上的全景视野。', '테라스에서 바라본 파노라마 전망.', 'Панорамный вид с террасы.')),
    ('lga-pt-terrasse-detail.jpg', _t('Un coin de la terrasse, prêt pour un moment au calme.', 'A corner of the terrace, ready for a quiet moment.', 'Un rincón de la terraza, listo para un momento de calma.', 'Un angolo della terrazza, pronto per un momento di tranquillità.', 'Eine Ecke der Terrasse, bereit für einen ruhigen Moment.', 'ركن من السطح، جاهز للحظة هادئة.', '露台一角，静待片刻闲适时光。', '고요한 한때를 위한 테라스의 한편.', 'Уголок террасы, готовый для спокойного момента.')),
]

def founders_press_html(l):
    """Cahier §2 — enrichissement éditorial de la page Histoire : portrait + texte des
    fondateurs (photo/texte côte à côte desktop, empilés mobile — réutilise .wb-terrasse-grid,
    déjà responsive), pensée des fondateurs (§2.3, formulations figées), frise chronologique
    (ajout additif, cf. appel ci-dessous) et section discrète presse « Ils parlent de nous »
    (§2.5). Purement additive, ajoutée après la section fondateurs/presse existante de la page,
    sans toucher au mécanisme de scraping existant (soup()/.gal-sec)."""
    secs_html = ''.join(
        f'<h3>{H.escape(h[l])}</h3>' + ''.join(f'<p>{H.escape(p[l])}</p>' for p in paras)
        for h, paras in FD.FOUNDERS_SECTIONS)
    word_html = (f'<div class="fd-word rv"><blockquote>{H.escape(FD.FOUNDERS_QUOTE[l])}</blockquote>'
                 + ''.join(f'<p>{H.escape(p[l])}</p>' for p in FD.FOUNDERS_WORD_PARAGRAPHS)
                 + f'<p class="fd-signoff">{H.escape(FD.FOUNDERS_WORD_SIGNOFF[l])}<br>'
                 f'<span class="fd-role">{H.escape(FD.FOUNDERS_WORD_ROLE[l])}</span></p>'
                 f'<p class="fd-tagline">{H.escape(HERO[l][1])}</p></div>')
    press_html = (f'<div class="fd-press rv"><h3>{H.escape(FD.PRESS_HEADING[l])}</h3>'
                  f'<p class="fd-press-meta">{H.escape(FD.PRESS_OUTLET)} '
                  f'<time datetime="{FD.PRESS_DATE_ISO}">{H.escape(FD.PRESS_DATE_DISPLAY[l])}</time> '
                  f'— {H.escape(FD.PRESS_TITLE[l])}</p>'
                  f'<p>{H.escape(FD.PRESS_SUMMARY[l])}</p></div>')
    return (f'<div class="gal-sec fd-sec rv"><p class="eyebrow">{H.escape(FD.FOUNDERS_SURTITLE[l])}</p>'
            f'<h2>{H.escape(FD.FOUNDERS_TITLE[l])}</h2><p class="sig">{H.escape(FD.FOUNDERS_SIGNATURE[l])}</p>'
            f'<div class="wb-terrasse-grid fd-grid"><div class="wb-terrasse-txt fd-txt">{secs_html}</div>'
            f'<div class="wb-terrasse-img"><div class="ph-photo"><img src="{FD.FOUNDERS_PHOTO}" '
            f'alt="{H.escape(FD.FOUNDERS_CAPTION[l])}" loading="lazy" width="1400" height="1027"></div>'
            f'<p class="fd-caption">{H.escape(FD.FOUNDERS_CAPTION[l])}</p></div></div>'
            f'{word_html}{press_html}</div>')

def patios_terrasses_section_html(l):
    """v8 addendum §1 (01/12/2026) : section additive « Patios, galeries & terrasses ».
    Purement additive — ajoutée APRÈS .gal-sec (cf. site d'appel dans build_page) et ne modifie
    ni ne lit aucune donnée issue de soup()/scraping existant. Réutilise le mécanisme de lightbox
    générique déjà présent (js/gallery.js, classe a.gi + data-g), avec son propre groupe
    data-g="patios" indépendant des galeries chambres/collage existantes — préserve intégralement
    design et fonctionnalités actuelles (pas de refonte)."""
    cards = ''.join(
        f'<a class="gi" href="/assets/media/{fn}" data-g="patios" data-t="{H.escape(cap[l])}">'
        f'<img src="/assets/media/{fn}" alt="{H.escape(cap[l])}" loading="lazy" width="400" height="300"></a>'
        for fn, cap in _PT_PHOTOS)
    return (f'<div class="gal-sec pt-sec rv"><h2>{H.escape(_PT_TITLE[l])}</h2>'
            f'<p class="pt-intro">{H.escape(_PT_INTRO[l])}</p>'
            f'<div class="collage pt-collage">{cards}</div></div>')

def build_page(l, slug):
    h = read(l, slug)
    if h is None: return
    d = split_page(h)
    key = (d['body'].split()[0].replace('p-', ''))
    is_home = key == 'home'
    active = None
    for hr, t in d['nav']:
        pass
    m = re.search(r'<a href="([^"]*)" class="active" aria-current="page">', re.search(r'<nav class="nav">(.*?)</nav>', h, re.S).group(1))
    active = m.group(1) if m else None
    if is_home:
        main = home_main(l, d)
        band = ''
        band_img = None
    else:
        main = tune_main(d['main'])
        if key in H1KEY:
            if key in BAND_SIG:
                # v8 §4 : surtitre + grand titre — le grand titre devient le <h1> du bandeau,
                # le surtitre est injecté juste devant (cf. page_head_band, qui le recapture).
                kick_d, sig_d = BAND_SIG[key]
                kick_txt = kick_d.get(l) or NAV[l][H1KEY[key]]
                h1_txt = sig_d.get(l) or NAV[l][H1KEY[key]]
                repl = '<p class="kicker">' + H.escape(kick_txt) + '</p><h1>' + H.escape(h1_txt) + '</h1>'
            else:
                h1_txt = PAGEH1.get(key, {}).get(l) or NAV[l][H1KEY[key]]
                repl = '<h1>' + H.escape(h1_txt) + '</h1>'
            main = re.sub(r'<h1>.*?</h1>', repl, main, count=1, flags=re.S)
        band, main, band_preload, band_img = page_head_band(key, main)
        # performance (audit, régression LCP mobile relevée sur "Suites & Chambres" : l'image de
        # bandeau n'est posée qu'en arrière-plan CSS d'un ::before, invisible au preload scanner
        # du navigateur, donc découverte très tardivement sur mobile) : on la précharge
        # explicitement dès le <head>, pour toutes les pages à bandeau image — avec, depuis le
        # 25/11/2026, une variante mobile nettement plus légère (cf. responsive_band()) pour
        # résoudre réellement le LCP (et non plus seulement le découvrir plus tôt).
        d['links'] += band_preload
        if key == 'suites':
            # a11y : un <h2> (masqué visuellement) précède la grille, pour ne pas sauter
            # de h1 à h3 (noms de chambres) — cf. priorité accessibilité de l'état des lieux.
            heading = f'<h2 class="sr-only">{H.escape(R.UI["rooms_heading"][l])}</h2>'
            suites_pre = '' if l == 'fr' else f'/{l}'
            suites_U = lambda slug2: (suites_pre if suites_pre else '/') if slug2 == 'home' else f'{suites_pre}/{slug2}'
            priv_strip = priv_catalog_banner_html(l, suites_U)  # cahier §11 — aucune modif. de la grille/filtres
            main = re.sub(r'<div class="car">.*?</div></div>(?=\s*<a class="btn)', lambda m: heading + rooms_grid(l) + priv_strip, main, count=1, flags=re.S)
        if key == 'contact':
            main = re.sub(r'(<section class="page contact">)\s*<h2>.*?</h2>', r'\1', main, count=1, flags=re.S)
            main = _add_contact_extras(l, main)
        if key == 'restaurant': main = restaurant_full_html(l)  # refonte complète, cahier « LOT CONSOLIDÉ » §2
        if key == 'avis': main = reviews_full_html(l)  # cahier §3 — refonte complète
        if key == 'histoire':
            # v8 §6 (audit externe) : la galerie du bas a été resserrée en amont (source HTML,
            # 9 langues) aux seules photos histoire/architecture/artisanat ; on y ajoute ici un
            # lien vers la page Galerie complète, comme demandé. Le lien est placé APRÈS la
            # fermeture de .gal-sec (et non dedans) pour ne pas être repris par
            # build_gallery_page(), qui réutilise .gal-sec tel quel.
            gal_pre = '' if l == 'fr' else f'/{l}'
            gal_link = f'<a class="btn" href="{gal_pre}/galerie" style="margin-top:20px">{H.escape(GAL_LINK[l])}</a>'
            # v8 addendum §1 (01/12/2026) : section "Patios, galeries & terrasses" ajoutée ici,
            # APRÈS gal_link — purement additive, aucune lecture/modification de .gal-sec existant.
            pt_section = patios_terrasses_section_html(l)
            # cahier §2.4 : 3 étapes manquantes insérées dans la frise <ul class="chrono">
            # existante (1943-1944/2006/2018/2022 déjà présents par langue), au même balisage
            # <li><b>année</b>texte</li> — jamais de doublon des 4 étapes déjà présentes.
            _tl_by_anchor = {}
            for after_year, year_t, text_t in FD.TIMELINE_NEW:
                _tl_by_anchor.setdefault(after_year, []).append(f'<li><b>{H.escape(year_t[l])}</b>{H.escape(text_t[l])}</li>')
            for after_year, lis in _tl_by_anchor.items():
                added = ''.join(lis)
                main = re.sub(r'(<li><b>' + re.escape(after_year) + r'[^<]*</b>.*?</li>)',
                               lambda m: m.group(1) + added, main, count=1, flags=re.S)
            # cahier §2 : portrait + texte des fondateurs, pensée et presse — section additive,
            # ajoutée ici, après la section Patios/Terrasses (elle-même déjà additive).
            fd_section = founders_press_html(l)
            main = re.sub(r'(<div class="gal-sec"><div class="collage">.*?</div></div>)',
                           lambda m: m.group(1) + gal_link + pt_section + fd_section, main, count=1, flags=re.S)
    if _WIX_DESC in d['desc'] or not d['desc']:
        real_desc = HERO[l][2] if is_home else (auto_desc(band + main) or EXTRA_DESC.get(key, {}).get(l))
        if real_desc:
            d['desc'] = f'<meta name="description" content="{H.escape(real_desc)}">'
    # SEO v7 §20 : BreadcrumbList sur toutes les pages intérieures (2 niveaux : Accueil > page),
    # à partir de l'URL canonique déjà présente (aucune URL inventée) et du libellé de nav réel.
    if not is_home:
        pre = '' if l == 'fr' else f'/{l}'
        home_item = f'https://www.legrandalcazar.com{pre}/'
        can_m = re.search(r'<link rel="canonical" href="([^"]*)">', d['links'])
        page_item = can_m.group(1) if can_m else f'{home_item}{slug}'
        crumb_label = next((t for hr, t in d['nav'] if hr == active), NAV[l].get(key, d.get('title', '')))
        home_label = NAV[l].get('home', 'Accueil')
        crumb_ld = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': home_label, 'item': home_item},
            {'@type': 'ListItem', 'position': 2, 'name': crumb_label, 'item': page_item},
        ]}
        d['links'] += f'<script type="application/ld+json">{json.dumps(crumb_ld, ensure_ascii=False)}</script>'
    # SEO v7 §20 : schéma Restaurant sur la page La Table — faits déjà publiés uniquement
    # (nom, type de cuisine, adresse de l'établissement) ; pas d'horaires ni de gamme de prix
    # inventés, aucune donnée de ce type n'existant ailleurs sur le site.
    if key == 'restaurant':
        resto_img_m = re.search(r'<div class="pics"><img src="([^"]*)"', main)
        resto_ld = {'@context': 'https://schema.org', '@type': 'Restaurant', 'name': 'Le Grand Alcazar - Riad',
                    'servesCuisine': 'Moroccan', 'priceRange': '325-495 MAD',
                    'address': {'@type': 'PostalAddress', 'streetAddress': '15, Derb El Guebbas, Batha',
                                'addressLocality': 'Fès', 'postalCode': '30110', 'addressCountry': 'MA'},
                    'telephone': '+212662460760', 'url': (can_m.group(1) if can_m else ''),
                    # Horaires réels confirmés (cahier « LOT CONSOLIDÉ » §2) : petit-déjeuner 7h-12h,
                    # déjeuner/dîner en service continu 12h-minuit, 7j/7.
                    'openingHoursSpecification': [
                        {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
                         'opens': '07:00', 'closes': '00:00'}],
                    'hasMenu': {'@type': 'Menu', 'hasMenuSection': [
                        {'@type': 'MenuSection', 'name': 'Menu Découverte',
                         'hasMenuItem': [{'@type': 'MenuItem', 'name': n['fr']} for n in RD.MAINS_DECOUVERTE],
                         'offers': {'@type': 'Offer', 'price': '325', 'priceCurrency': 'MAD'}},
                        {'@type': 'MenuSection', 'name': "Menu Table d'Hôtes",
                         'hasMenuItem': [{'@type': 'MenuItem', 'name': n['fr']} for n in RD.MAINS_TABLEHOTES],
                         'offers': {'@type': 'Offer', 'price': '495', 'priceCurrency': 'MAD'}},
                    ]}}
        if resto_img_m: resto_ld['image'] = f'https://www.legrandalcazar.com{resto_img_m.group(1)}'
        d['links'] += f'<script type="application/ld+json">{json.dumps(resto_ld, ensure_ascii=False)}</script>'
    out = head(d, 'home' if is_home else key, active, page_image=band_img) + header(d, solid=not (is_home or band), active_href=active)
    out += f'\n<main id="main">{band}{main}</main>\n' + footer(d)
    tail = d['tail'].replace('?v=451', f'?v={VER}').replace('<script src="/js/account.js"></script>', '') + '<script defer src="/js/cookie-consent.js"></script>'
    if is_home:
        bo = read(l, 'book-online') or read('fr', 'book-online')
        bk = re.search(r'<script>window\.__bkL=.*?</script>', bo, re.S).group(0)
        tail = tail.replace('<script src="/js/gallery.js', bk + f'<script src="/js/booking.js?v={VER}"></script><script src="/js/gallery.js', 1)
    out += tail
    out = out.replace(' | <a href="mailto:', ' <span class="sep">|</span> <a href="mailto:')
    out = out.replace('+212 (0) 662 460 760', '<bdi dir="ltr">+212 (0) 662 460 760</bdi>')
    out = out.replace('output=embed" loading="lazy"', 'output=embed" loading="eager"')
    out = out.replace('<div class="map"><iframe src="https://maps.google.com/maps?q=34.059989,-4.9799971&amp;', '<div class="map"><div class="mapf"><iframe src="https://maps.google.com/maps?q=34.059989,-4.9799971&amp;ll=34.059989,-4.9799971&amp;')
    out = out.replace('</iframe><a class="btn" href="https://www.google.com/maps/place', '</iframe><i class="mpin" aria-hidden="true"></i></div><a class="btn" href="https://www.google.com/maps/place')
    out = out.replace('Réserver votre table', 'Réservez votre table').replace('Réserver nos prestations', 'Réservez nos prestations').replace('Découvrir nos suites', 'Découvrez nos suites')
    dest = os.path.join(OUT, '' if l == 'fr' else l, slug or '', 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf8').write(out)
    return dest


# ---------------------------------------------------------------- suites & chambres (pages détail + grille)
def room_photos(slug):
    """Photos déposées dans build/rooms/<slug>/ (1.jpg, 2.jpg…), triées numériquement.
    v8 (dernières corrections) : exclut les vignettes générées (1-card.jpg, 1-card-420.jpg,
    1-card-720.jpg — cf. room_card_photo/room_card_responsive), qui n'étaient pas filtrées
    ici et se glissaient dans la galerie de la fiche comme autant de quasi-doublons de la
    photo n°1 (plusieurs fois, en plus de la répétition bandeau/galerie déjà corrigée)."""
    fs = glob.glob(os.path.join(BUILD, 'rooms', slug, '*.jpg'))
    fs = [f for f in fs if '-card' not in os.path.basename(f)]
    fs.sort(key=lambda f: int(re.sub(r'\D', '', os.path.basename(f)) or 0))
    return [f'/assets/media/rooms/{slug}/{os.path.basename(f)}' for f in fs]

@lru_cache(maxsize=None)
def room_card_photo(slug):
    """Vignette compressée (900px de large max) de la 1re photo, pour la grille liste
    uniquement — perf (LCP mobile) ; la photo pleine résolution reste utilisée en lightbox
    et sur la fiche détaillée. Retombe sur l'originale si la vignette n'existe pas."""
    thumb_fs = os.path.join(BUILD, 'rooms', slug, '1-card.jpg')
    if os.path.isfile(thumb_fs):
        try:
            from PIL import Image
            with Image.open(thumb_fs) as im:
                w, h = im.size
            return f'/assets/media/rooms/{slug}/1-card.jpg', w, h
        except Exception:
            pass
    ph = room_photos(slug)
    return (ph[0], 900, 1100) if ph else (None, 900, 1100)

@lru_cache(maxsize=None)
def room_card_responsive(slug):
    """Correctif LCP mobile (25/11/2026) : la vignette 900px (ci-dessus) reste bien plus
    large que sa taille d'affichage réelle (~170-360px selon le nombre de colonnes de la
    grille), et les 14 vignettes se chargent toutes en même temps au premier affichage —
    ce qui sature la bande passante mobile simulée et retarde même les ressources
    préchargées en priorité haute (mesuré par trace réseau réelle, cf. NOTE-POUR-AUDITEUR.md
    / TODO.md). On génère donc deux largeurs (420/720) en JPEG et WebP, servies via <picture>
    avec srcset+sizes, sans jamais toucher à la photo pleine résolution (fiche/lightbox).
    Retourne None si la vignette source est absente."""
    thumb_fs = os.path.join(BUILD, 'rooms', slug, '1-card.jpg')
    if not os.path.isfile(thumb_fs):
        return None
    out_dir = os.path.join(BUILD, 'rooms', slug)
    variants = respimg.card_variants(thumb_fs, out_dir, '1-card')
    base_url = f'/assets/media/rooms/{slug}/'
    return {
        w: {'jpg': base_url + os.path.basename(v['jpg']),
            'webp': base_url + os.path.basename(v['webp']),
            'w': v['w'], 'h': v['h']}
        for w, v in variants.items()
    }

def room_ready(slug): return bool(room_photos(slug)) and bool(R.ROOMS[slug].get('desc'))
def room_url(l, slug): return ('' if l == 'fr' else f'/{l}') + '/suites-chambres-1/' + R.ROOMS[slug]['path']

def room_facts(l, r):
    T = lambda k: R.UI[k][l]
    out = []
    if r.get('people'): out.append((T('cap'), T('p1') if r['people'] == 1 else T('pN').format(n=r['people'])))
    if r.get('size'): out.append((T('size'), f"\u2066{r['size']} m²\u2069"))
    if r.get('beds'):
        # v8 (dernières corrections, lot 2) : lits doubles/queen/king présentés avant les lits
        # individuels, pluriel grammaticalement correct au-delà de 1 (ex. "2 single bed" ->
        # "2 single beds"), et mention de la configuration alternative modulable uniquement
        # quand elle est confirmée (cf. beds_alt). L'annotation est accolée au lit réellement
        # modulable (king/queen, jamais aux lits 1 place déjà existants par ailleurs dans la
        # même chambre) : plusieurs chambres ont à la fois des lits 1 place ET un king/queen
        # modulable (ex. Diamant, Grenat...), donc on ne peut plus se contenter de l'ajouter
        # en fin de chaîne — cela l'aurait accolée à tort aux lits 1 place déjà présents.
        ordered = sorted(r['beds'], key=lambda nt: 1 if nt[1] == 'single' else 0)
        parts = []
        for n, t in ordered:
            txt = (R.BED_PLURAL[t][l] if n != 1 and t in R.BED_PLURAL else R.BED[t][l]).format(n=n)
            if r.get('beds_alt') and t != 'single':
                txt += R.BED_ALT_TWIN[l]
            parts.append(txt)
        out.append((T('beds'), ' · '.join(parts)))
    if r.get('floor'): out.append((T('floor'), R.FLOOR[r['floor']][l]))
    return out

# v8 addendum §1 (01/12/2026) : point de focalisation (object-position) pour les couvertures de
# chambres dont le cadrage par défaut (centre, 50% 50%) de la carte .rph (box 4:5, identique
# desktop/mobile) coupait un élément important de la photo — jamais un recadrage physique du
# fichier (qui reste intact, même image que la galerie/lightbox), juste un décalage du point de
# recadrage CSS. Vérifié par simulation : suite-grenat (le lit n'apparaissait que par une fine
# bande à droite) et suite-rubis (le lit à baldaquin, élément distinctif de cette suite, était
# quasiment hors cadre). Les 12 autres couvertures restent au centre par défaut (vérifiées une à
# une, cadrage déjà satisfaisant).
ROOM_COVER_FOCAL = {
    'suite-grenat': '72% 50%',
    'suite-rubis': '68% 50%',
}

def room_card(l, slug, eager=False):
    r = R.ROOMS[slug]; ph = room_photos(slug); T = lambda k: R.UI[k][l]
    ready = room_ready(slug)
    tag = R.TAG[r['tag']][l] if r.get('tag') else ''
    meta = ''
    if r.get('people'): meta = T('p1') if r['people'] == 1 else T('pN').format(n=r['people'])
    if r.get('size'): meta += (' · ' if meta else '') + f"\u2066{r['size']} m²\u2069"
    href = room_url(l, slug) + '/'
    if ph:
        src, w, h = room_card_photo(slug)
        # perf (LCP mobile, 25/11/2026) : les premières cartes visibles restent en chargement
        # eager (pas de lazy loading pour du contenu déjà dans le viewport), mais SANS
        # fetchpriority=high — l'hypothèse que plusieurs images "haute priorité" en parallèle
        # du vrai bandeau LCP ralentissaient ce dernier a été testée (Lighthouse avant/après
        # ce retrait : 83 → 82, LCP simulé 4.7s → 4.8s) : aucun effet mesurable. Laissé sans
        # fetchpriority malgré tout, par principe (ne pas marquer "haute priorité" une image
        # qui n'est pas la ressource LCP), mais ce n'est pas ce qui explique le score restant.
        ld = '' if eager else ' loading="lazy"'
        fp = ''
        focal = ROOM_COVER_FOCAL.get(slug)
        style_attr = f' style="object-position:{focal}"' if focal else ''
        resp = room_card_responsive(slug)
        img_tag = f'<img src="{src}" alt="{H.escape(r["name"])}"{ld}{fp}{style_attr} width="{w}" height="{h}">'
        if resp:
            # 2 colonnes (mobile/tablette, <=980px) : cartes ~45vw ; 3 colonnes (desktop) : ~33vw
            # plafonnées à la largeur réelle de la grille (conteneur max 1120px, 3 colonnes).
            sizes = '(max-width:980px) 46vw, 360px'
            webp_srcset = ', '.join(f"{v['webp']} {w_}w" for w_, v in resp.items())
            jpg_srcset = ', '.join(f"{v['jpg']} {w_}w" for w_, v in resp.items())
            img_tag = (f'<picture>'
                       f'<source type="image/webp" srcset="{webp_srcset}" sizes="{sizes}">'
                       f'<img src="{src}" srcset="{jpg_srcset}" sizes="{sizes}" '
                       f'alt="{H.escape(r["name"])}"{ld}{fp}{style_attr} width="{w}" height="{h}">'
                       f'</picture>')
        img = f'<div class="rph">{img_tag}</div>'
    else:
        img = '<div class="rph soon"><i class="orn c"></i></div>'
    if ready:
        cls = 'rcard'
        sub = (f'<p class="rt">{H.escape(tag)}</p>' if tag else '') + (f'<p class="rm">{H.escape(meta)}</p>' if meta else '')
    else:
        cls, sub = 'rcard is-soon', f'<p class="rt">{H.escape(T("soon"))}</p>'
    return f'<a class="{cls} rv" href="{href}">{img}<div class="rb"><h3>{H.escape(r["name"])}</h3>{sub}<span class="go">{H.escape(T("view"))}</span></div></a>'

def rooms_grid(l):
    return '<div class="rgrid">' + ''.join(room_card(l, s, eager=(i < 3)) for i, s in enumerate(R.ORDER)) + '</div>'

def build_room_page(l, slug, base):
    """base = split_page de la page 'suites-chambres-1' de la langue l."""
    r = R.ROOMS[slug]; T = lambda k: R.UI[k][l]
    ph = room_photos(slug); ready = room_ready(slug)
    d = dict(base)
    pre = '' if l == 'fr' else f'/{l}'
    list_url = f'{pre}/suites-chambres-1'
    kind = T('kind_' + r['kind'])
    tag = R.TAG[r['tag']][l] if r.get('tag') else ''
    facts = room_facts(l, r)
    title = f'{r["name"]} | Le Grand Alcazar'
    d['title'] = f'<title>{H.escape(title)}</title>'
    dsc = f'{r["name"]}' + (f' – {tag}' if tag else '') + ('. ' + ' · '.join(v for k, v in facts[:2]) if facts else '') + '. Le Grand Alcazar, Riad, Fès.'
    d['desc'] = f'<meta name="description" content="{H.escape(dsc)}">'
    can = 'https://www.legrandalcazar.com' + room_url(l, slug)
    alts = ''.join(f'<link rel="alternate" hreflang="{x}" href="https://www.legrandalcazar.com{room_url(x, slug)}">' for x in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="https://www.legrandalcazar.com{room_url("fr", slug)}">'
    d['links'] = f'<link rel="canonical" href="{can}">' + alts + ('' if ready else '<meta name="robots" content="noindex,follow">')
    if ready:
        d['links'] += breadcrumb_ld(l, r['name'], can)
    d['body'] = f'p-room l-{l}'
    d['flags'] = [(room_url(x, slug) + '/', ' on' if x == l else '', x) for x in LANGS]
    active = next((h for h, t in d['nav'] if h.rstrip('/').split('/')[-1] == 'suites-chambres-1'), list_url)
    # --- bandeau (v8 §8, audit externe) : famille C (Photographique), comme le catalogue
    # Suites & Chambres et la Galerie — remplace l'ancien bandeau photo plein format + filtre
    # bleu (ph-img), repris telle quelle sur les 14 fiches (y compris Émeraude et Diamant,
    # encore à l'ancien style). photo_html/preload via _band_photo_html, même mécanisme que
    # page_head_band pour les autres pages de famille C.
    sub = tag or kind
    if ph:
        photo_html, _band_pre = _band_photo_html(ph[0], r['name'])
        d['links'] += _band_pre
    else:
        photo_html = ''
    band = (f'<header class="pagehead ph-c"><i class="orn c"></i><h1>{H.escape(r["name"])}</h1>'
            + (f'<h2>{H.escape(sub)}</h2>' if sub else '') + photo_html + '</header>')
    crumb = f'<a class="back" href="{list_url}/">{H.escape(T("back"))}</a>'
    if ph:
        # v8 (dernières corrections) : la 1re photo sert déjà de bandeau plein format
        # au-dessus (ph[0], cf. photo_html) — on évite de la répéter comme vignette
        # principale de la galerie juste en dessous ; fichiers sources conservés tels quels.
        gal_photos = ph[1:] if len(ph) > 1 else ph
        num_offset = 2 if len(ph) > 1 else 1
        thumbs = ''
        for i, p in enumerate(gal_photos):
            thumbs += f'<a class="gi rgal-{"m" if i == 0 else "s"}" href="{p}" data-g="room" data-t="{H.escape(r["name"])}"><img src="{p}" alt="{H.escape(r["name"])} – {i+num_offset}" loading="{"eager" if i == 0 else "lazy"}" width="1200" height="900"></a>'
        gal = f'<div class="rgal">{thumbs}</div>'
        fl = ''.join(f'<div><dt>{H.escape(k)}</dt><dd>{H.escape(v)}</dd></div>' for k, v in facts)
        am = ''.join(f'<li>{H.escape(R.AMEN[a][l])}</li>' for a in r.get('amen', []))
        room_U = lambda slug2: (pre if pre else '/') if slug2 == 'home' else f'{pre}/{slug2}'
        card = (f'<aside class="rside"><dl class="rfacts">{fl}</dl><p class="rincl">{H.escape(T("incl"))}</p>'
                f'<a class="btn hot" href="{HOT}" target="_blank" rel="noopener">{d["book"]}</a>'
                f'<a class="rwa" href="{WA}" target="_blank" rel="noopener">{ICON_SVG["wa"]}<span>{H.escape(T("wa"))}</span></a>'
                f'<p class="rtimes">{H.escape(T("ci"))}<br>{H.escape(T("co"))}</p>'
                f'{priv_room_card_html(l, room_U)}</aside>')
        if ready:
            # v8 (finalisation, demande explicite d'Othmane) : desc + encart combo Grenat/Grenadine
            # réellement traduits dans les 9 langues (rooms_data.py), plus de lang="fr" forcé —
            # chaque langue affiche désormais son propre texte éditorial.
            combo_html = ''
            if r.get('link_room'):
                other = R.ROOMS[r['link_room']]
                link_txt = T('communicating').format(n=other['name'])
                # v8 (dernières corrections) : encart éditorial distinct (fond teinté, filet or),
                # au lieu d'un simple paragraphe enchaîné dans le flux du texte — même contenu
                # (47 m², 6 personnes, 2 salles de bain, balcon, literie modulable), lien
                # réciproque et condition de disponibilité simultanée conservés à l'identique.
                # v8 (lot final) : photo d'illustration des chambres communicantes Grenat/Grenadine
                # — réservée à cette combinaison (jamais aux galeries individuelles des deux
                # chambres), cf. manifeste photographique fourni par Othmane.
                combo_img = ('<img class="rcombo-img" src="/assets/media/rooms/_shared/grenat-grenadine-communicantes.jpg" '
                              f'alt="{H.escape(r["name"] + chr(32) + "/" + chr(32) + other["name"])}" '
                              'loading="lazy" width="1350" height="1800">')
                combo_html = (f'<aside class="rcombo-box"><i class="orn"></i>{combo_img}'
                               f'<p class="rlink"><a href="{room_url(l, r["link_room"])}">{H.escape(link_txt)} →</a></p>'
                               f'<p class="rcombo">{H.escape(R.COMBO_GRENAT_GRENADINE[l])}</p></aside>')
            body = (f'<div class="rtop">{gal}{card}</div><div class="rtxt"><p class="dc">{H.escape(r["desc"][l])}</p>{combo_html}</div>'
                    f'<div class="ramen"><h3>{H.escape(T("amen"))}</h3><ul>{am}</ul></div>')
            # SEO v7 §20 : schéma HotelRoom — uniquement sur les fiches complètes, à partir des
            # seuls faits déjà présents dans rooms_data.py (aucun prix inventé : les tarifs réels,
            # variables, vivent uniquement sur le moteur de réservation). description dans la
            # langue de la page depuis la traduction complète des 14 fiches (v8 finalisation).
            room_ld = {
                '@context': 'https://schema.org', '@type': 'HotelRoom', 'name': r['name'],
                'description': re.sub(r'\s+', ' ', r['desc'][l]).strip(),
            }
            if ph: room_ld['image'] = f'https://www.legrandalcazar.com{ph[0]}'
            if r.get('people'): room_ld['occupancy'] = {'@type': 'QuantitativeValue', 'maxValue': r['people']}
            if r.get('size'): room_ld['floorSize'] = {'@type': 'QuantitativeValue', 'value': r['size'], 'unitCode': 'MTK'}
            if r.get('amen'):
                room_ld['amenityFeature'] = [{'@type': 'LocationFeatureSpecification', 'name': R.AMEN[a]['en']} for a in r['amen']]
            d['links'] += f'<script type="application/ld+json">{json.dumps(room_ld, ensure_ascii=False)}</script>'
        else:
            body = (f'<div class="rtop">{gal}{card}</div><div class="rsoon rsoon-s"><p>{H.escape(T("soon"))}</p></div>')
    else:
        body = f'<div class="rsoon"><i class="orn c"></i><p>{H.escape(T("soon"))}</p><a class="btn hot" href="{HOT}" target="_blank" rel="noopener">{d["book"]}</a></div>'
    others = [s for s in R.ORDER if s != slug and room_photos(s)]
    i0 = R.ORDER.index(slug)
    others.sort(key=lambda s: (R.ORDER.index(s) - i0) % len(R.ORDER))
    more = ''
    if others and ph:
        more = f'<section class="rmore"><h3>{H.escape(T("more"))}</h3><div class="rgrid r3">' + ''.join(room_card(l, s) for s in others[:3]) + '</div></section>'
    main = f'<main id="main">{band}<section class="page room">{crumb}{body}{more}</section></main>'
    # v8 (dernières corrections) : header solid=True — le bandeau de titre (pagehead ph-c)
    # n'est pas une photo plein format sous le header (elle arrive plus bas, après le H1),
    # donc le header transparent/blanc (conçu pour un hero sombre) n'était pas lisible sur
    # fond ivoire ; header(solid=True) applique la variante lisible déjà utilisée sur les
    # autres pages sans hero plein format (cf. build_page, l. ~1358).
    out = head(d, 'room', active, page_image=(ph[0] if ph else None)) + header(d, solid=True, active_href=active) + '\n' + main + '\n' + footer(d)
    out += d['tail'].replace('?v=451', f'?v={VER}').replace('<script src="/js/account.js"></script>', '') + '<script defer src="/js/cookie-consent.js"></script>'
    dest = os.path.join(OUT, '' if l == 'fr' else l, 'suites-chambres-1', *r['path'].split('/'), 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf8').write(out)
    if '/' in r['path']:  # dossier intermédiaire /chambre/ : renvoie vers la liste
        mid = os.path.join(os.path.dirname(os.path.dirname(dest)), 'index.html')
        if not os.path.exists(mid):
            open(mid, 'w', encoding='utf8').write(f'<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={list_url}/"><link rel="canonical" href="https://www.legrandalcazar.com{list_url}"></head><body><a href="{list_url}/">{list_url}/</a></body></html>')
    return dest, ready

def build_rooms():
    for slug in R.ORDER:
        room_card_responsive(slug)  # génère 1-card-{420,720}.{jpg,webp} avant la copie ci-dessous
        for p in (glob.glob(os.path.join(BUILD, 'rooms', slug, '*.jpg'))
                  + glob.glob(os.path.join(BUILD, 'rooms', slug, '*.webp'))):
            t = os.path.join(OUT, 'assets/media/rooms', slug); os.makedirs(t, exist_ok=True); shutil.copy2(p, t)
    # v8 (lot final) : build/rooms/_shared/ — visuels partagés entre fiches chambres (ex. photo
    # des chambres communicantes Grenat/Grenadine), copiés à part car hors des dossiers par slug.
    shared_src = os.path.join(BUILD, 'rooms', '_shared')
    if os.path.isdir(shared_src):
        t = os.path.join(OUT, 'assets/media/rooms/_shared'); os.makedirs(t, exist_ok=True)
        for p in glob.glob(os.path.join(shared_src, '*')):
            shutil.copy2(p, t)
    n, urls = 0, []
    for l in LANGS:
        base = split_page(read(l, 'suites-chambres-1'))
        for slug in R.ORDER:
            dest, ready = build_room_page(l, slug, base); n += 1
            if ready: urls.append('https://www.legrandalcazar.com' + room_url(l, slug))
    sm = os.path.join(OUT, 'sitemap.xml')
    if os.path.exists(sm) and urls:
        x = open(sm, encoding='utf-8').read()
        x = x.replace('</urlset>', ''.join(f'<url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>')
        open(sm, 'w', encoding='utf-8').write(x)
    print('pages suites/chambres :', n, '- publiées :', len(urls), 'URL')


def harden_csp():
    """Remplace 'unsafe-inline' par les empreintes sha256 des scripts intégrés (CSP, défense en profondeur)."""
    import hashlib, base64
    hashes = set()
    for f in glob.glob(os.path.join(OUT, '**', 'index.html'), recursive=True):
        html = open(f, encoding='utf-8').read()
        for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', html, re.S):
            code = m.group(1)
            if code.strip() == '':
                continue
            # v7 §20 (ajout des schémas JSON-LD supplémentaires) : un <script type="application/
            # ld+json"> n'est pas exécuté comme script par le navigateur (type MIME non JS) — il
            # n'a donc pas besoin d'empreinte CSP script-src, et chacun étant unique par page/langue
            # (URL, libellés), les compter ferait gonfler .htaccess sans aucun bénéfice de sécurité.
            tag_open = html[m.start():m.start() + html[m.start():].index('>') + 1]
            if 'application/ld+json' in tag_open:
                continue
            h = base64.b64encode(hashlib.sha256(code.encode('utf-8')).digest()).decode('ascii')
            hashes.add("'sha256-%s'" % h)
    ht = os.path.join(OUT, '.htaccess')
    if not hashes or not os.path.exists(ht):
        return
    c = open(ht, encoding='utf-8').read()
    src_list = "'self' " + ' '.join(sorted(hashes))
    c2 = re.sub(r"script-src 'self' 'unsafe-inline'", "script-src " + src_list, c, count=1)
    if c2 != c:
        open(ht, 'w', encoding='utf-8').write(c2)
        print('CSP durcie :', len(hashes), 'empreintes de scripts intégrés')

def generate_sitemap():
    """Regénère sitemap.xml à partir des pages réellement construites (plus fiable que l'ancien
    fichier statique, qui datait du site Wix et ne listait ni les fiches chambres, ni les
    nouvelles pages v6 bien-etre/experiences/galerie/offres-et-sejours/carnet-de-fes). Exclut
    les pages marquées noindex (chambres sans descriptif validé) et book-online (page
    transactionnelle, déjà exclue du sitemap sur l'ancien site). Un seul <url> par version
    linguistique, avec les alternates hreflang complets (dont x-default) sur chacune."""
    base = 'https://www.legrandalcazar.com'
    exclude = {'book-online'}
    skip_dirs = {'assets', 'api', 'private', 'js', 'css', 'embeds', 'tools'}
    clusters = {}
    for root, dirs, files in os.walk(OUT):
        if 'index.html' not in files:
            continue
        rel = os.path.relpath(root, OUT)
        parts = [] if rel == '.' else rel.split(os.sep)
        if parts and parts[0] in skip_dirs:
            continue
        if parts and parts[0] in LANGS and parts[0] != 'fr':
            lang, rest = parts[0], parts[1:]
        else:
            lang, rest = 'fr', parts
        if rest and rest[0] in exclude:
            continue
        html = open(os.path.join(root, 'index.html'), encoding='utf-8').read()
        if 'noindex' in html:
            continue
        pre = '' if lang == 'fr' else f'/{lang}'
        url = base + (('/' if lang == 'fr' else pre) if not rest else pre + '/' + '/'.join(rest))
        cluster = '/'.join(rest) or 'home'
        clusters.setdefault(cluster, {})[lang] = url
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for cluster, by_lang in sorted(clusters.items()):
        default_url = by_lang.get('fr') or sorted(by_lang.values())[0]
        for lang, url in sorted(by_lang.items()):
            out.append('<url>')
            out.append(f'<loc>{H.escape(url)}</loc>')
            for xl, xurl in sorted(by_lang.items()):
                out.append(f'<xhtml:link rel="alternate" hreflang="{xl}" href="{H.escape(xurl)}"/>')
            out.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{H.escape(default_url)}"/>')
            out.append('</url>')
    out.append('</urlset>')
    open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(out))
    n_urls = sum(len(v) for v in clusters.values())
    print('sitemap régénéré :', len(clusters), 'pages ×', 'langues —', n_urls, 'URL au total')

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    # fichiers repris tels quels
    for item in ['assets', 'api', 'embeds', 'tools', 'private', 'js', 'robots.txt', 'sitemap.xml', '.htaccess']:
        s = os.path.join(SRC, item); t = os.path.join(OUT, item)
        if os.path.isdir(s): shutil.copytree(s, t)
        elif os.path.exists(s): shutil.copy2(s, t)
    if PREVIEW:
        # recette v6 : interdiction d'indexation totale (en plus du noindex par page) + pas de
        # sitemap pour une version qui ne doit jamais apparaître dans un moteur de recherche.
        open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8').write('User-agent: *\nDisallow: /\n')
        sm_path = os.path.join(OUT, 'sitemap.xml')
        if os.path.exists(sm_path): os.remove(sm_path)
    sm = os.path.join(OUT, 'sitemap.xml')
    if os.path.exists(sm):
        x = open(sm, encoding='utf-8').read()
        x = re.sub(r'\s*<url>(?:(?!</url>).)*?(?:covid|g(?:ou|%C3%B3|o)urmet|f(?:%C3%A8|è|e)s-gourmet|compte)(?:(?!</url>).)*?</url>', '', x, flags=re.S | re.I)
        open(sm, 'w', encoding='utf-8').write(x)
    bk = os.path.join(OUT, 'js', 'booking.js')
    if os.path.exists(bk):
        j = open(bk, encoding='utf-8').read()
        old = "m.querySelector('.bks').textContent=svc.p+' MAD · '+svc.d+' — '+L.note;"
        new = "var bs=m.querySelector('.bks');bs.textContent='';var bi=document.createElement('bdi');bi.dir='ltr';bi.textContent=svc.p+' MAD · '+svc.d;bs.appendChild(bi);bs.appendChild(document.createTextNode(' — '+L.note));"
        if old in j: open(bk, 'w', encoding='utf-8').write(j.replace(old, new))
    for f in ('auth.php','oauth.php'):
        p=os.path.join(OUT,'api',f)
        if os.path.exists(p): os.remove(p)
    # nouveaux assets
    os.makedirs(os.path.join(OUT, 'assets/img'), exist_ok=True)
    for f in glob.glob(os.path.join(BUILD, 'img/*')): shutil.copy2(f, os.path.join(OUT, 'assets/img'))
    shutil.copy2(os.path.join(BUILD, 'poster.jpg'), os.path.join(OUT, 'assets/img/tour-poster.jpg'))
    os.makedirs(os.path.join(OUT, 'css'), exist_ok=True)
    shutil.copy2(os.path.join(BUILD, 'style.css'), os.path.join(OUT, 'css/style.css'))
    shutil.copy2(os.path.join(BUILD, 'main.js'), os.path.join(OUT, 'js/main.js'))
    build_cookie_consent_js()
    n = 0
    for l in LANGS:
        for slug in [None] + SLUGS:
            if build_page(l, slug): n += 1
        for kind in ('bien-etre', 'experiences'):
            build_extra_page(l, kind); n += 1
        build_gallery_page(l); n += 1
        build_offers_page(l); n += 1
        build_carnet_page(l); n += 1
        build_mentions_legales(l); n += 1
        build_cgv(l); n += 1
        build_confidentialite(l); n += 1
        build_cookies(l); n += 1
        if PREVIEW or DESERT_CIRCUIT_PUBLISHED:
            build_desert_page(l); n += 1
    build_rooms()
    # perf (25/11/2026) : variantes mobile/desktop des images de bandeau (cf. responsive_band()),
    # générées pendant build_page()/build_extra_page()/etc. ci-dessus, mises en cache sous
    # build/_bandcache/ entre deux builds — copiées vers la sortie une fois toutes générées.
    if os.path.isdir(respimg.BAND_CACHE_DIR):
        resp_out = os.path.join(OUT, 'assets', 'media', '_resp')
        os.makedirs(resp_out, exist_ok=True)
        for f in glob.glob(os.path.join(respimg.BAND_CACHE_DIR, '*')):
            shutil.copy2(f, resp_out)
    harden_csp()
    if not PREVIEW:
        generate_sitemap()
    print('pages générées :', n)

if __name__ == '__main__':
    main()
