# -*- coding: utf-8 -*-
"""Correspondance des anciennes adresses Wix : source unique des règles Apache, du tableau de migration
et des contrôles automatiques. Aucune règle n'est active tant que ces fichiers ne sont pas servis par
le futur hébergement : le site Wix actuel n'est pas concerné.

target : adresse de destination sans préfixe de langue ('' = accueil de la même langue) ; None = 410 (supprimé).
"""
import re

import commercial as C

LANGS = C.LANGS
PREFIXES = [l for l in LANGS if l != 'fr']
ALIAS = {'zh-cn': 'zh'}  # ancien préfixe Wix observé

# (ancien chemin sans préfixe, destination, type, commentaire)
LEGACY = [
    ('suites-chambres', 'suites-chambres-1', 'page renommée', 'Liste des chambres'),
    ('services', 'experiences', 'page retirée', 'Ancienne page Services : prestations réservables présentées dans Expériences (Bien-être et Restaurant ont leur page)'),
    ('book-online', 'experiences', 'page retirée', 'Ancienne réservation de prestations Wix'),
    ('fès-gourmet', 'restaurant', 'page retirée', 'Offre gastronomique reprise sur la page Restaurant'),
    ('fes-gourmet', 'restaurant', 'variante sans accent', 'Même contenu'),
    ('service-page/massage-1-h', 'bien-etre', 'fiche prestation Wix', 'Massage 60 min'),
    ('service-page/massage-30-min', 'bien-etre', 'fiche prestation Wix', 'Massage 30 min'),
    ('service-page/massage', 'bien-etre', 'fiche prestation Wix', 'Massages'),
    ('service-page/table-d-hôtes-de-spécialités-maison', 'restaurant', 'fiche prestation Wix', "Table d'hôtes"),
    ('service-page/visite-guidée-médina-demi-journée', 'experiences', 'fiche prestation Wix', 'Médina, demi-journée'),
    ('service-page/visite-guidée-médina-journée-complète', 'experiences', 'fiche prestation Wix', 'Médina, journée'),
    ('service-page/visite-guidée-de-la-médina', 'experiences', 'fiche prestation Wix', 'Visite de la médina'),
    ('service-page/visite-des-remparts-de-la-médina', 'experiences', 'fiche prestation Wix', 'Remparts'),
    ('service-page/cours-de-cuisine-by-le-grand-alcazar', 'experiences', 'fiche prestation Wix', 'Atelier cuisine'),
    # pages de réservation Wix « booking-calendar » (noindex chez Google) : même destination que la fiche prestation
    ('booking-calendar/massage-1-h', 'bien-etre', 'réservation Wix (noindex)', 'Massage 60 min'),
    ('booking-calendar/massage-30-min', 'bien-etre', 'réservation Wix (noindex)', 'Massage 30 min'),
    ('booking-calendar/table-d-hôtes-de-spécialités-maison', 'restaurant', 'réservation Wix (noindex)', "Table d'hôtes"),
    ('booking-calendar/visite-guidée-médina-demi-journée', 'experiences', 'réservation Wix (noindex)', 'Médina, demi-journée'),
    ('booking-calendar/visite-guidée-médina-journée-complète', 'experiences', 'réservation Wix (noindex)', 'Médina, journée'),
    ('booking-calendar/visite-des-remparts-de-la-médina', 'experiences', 'réservation Wix (noindex)', 'Remparts'),
    ('booking-calendar/cours-de-cuisine-by-le-grand-alcazar', 'experiences', 'réservation Wix (noindex)', 'Atelier cuisine'),
    ('accueil', '', 'alias de l’accueil', 'Accueil de la même langue'),
    ('covid-19', None, 'contenu obsolète', 'Supprimé sans équivalent (410)'),
    ('post/covid-19', None, 'contenu obsolète', 'Supprimé sans équivalent (410)'),
    ('compte', None, 'fonction supprimée', 'Comptes visiteurs Wix non repris (410)'),
]
# adresses uniques (sans déclinaison par langue)
SINGLE = [
    ('zh-cn/suites/rubis-suite-honeymoon-suite', '/zh/suites-chambres-1/suite-rubis/', 'ancienne fiche chambre', 'Suite Rubis, chinois'),
    ('pages-sitemap.xml', '/sitemap.xml', 'plan de site Wix', 'Nouveau plan de site'),
    ('booking-services-sitemap.xml', '/sitemap.xml', 'plan de site Wix', 'Nouveau plan de site'),
    ('en-gb', '/en/', 'variante régionale', '404 chez Google : anglais'),
    ('es-es', '/es/', 'variante régionale', '404 chez Google : espagnol'),
    ('llms.txt', None, 'fichier généré par Wix', 'Non recréé (410)'),
]


# Inventaire de l'audit du 1er décembre 2026 : 174 entrées dont une en double (« /it/suites-chambres »),
# soit 173 adresses distinctes. Non exhaustif : à compléter avec Search Console.
_INV_PAGES = ('', 'notre-histoire', 'suites-chambres-1', 'suites-chambres', 'services', 'commentaires-et-distinctions',
              'book-online', 'contact', 'restaurant', 'covid-19', 'fès-gourmet')
_INV_SERVICES = ('massage-1-h', 'massage-30-min', 'visite-guidée-médina-demi-journée', 'table-d-hôtes-de-spécialités-maison',
                 'cours-de-cuisine-by-le-grand-alcazar', 'visite-guidée-médina-journée-complète', 'visite-des-remparts-de-la-médina')
_INV_OTHER = ('/service-page/massage', '/service-page/visite-guidée-de-la-médina', '/en/accueil', '/en/service-page/massage',
              '/zh-cn/suites/rubis-suite-honeymoon-suite', '/it/suites-chambres', '/compte', '/post/covid-19', '/llms.txt',
              '/pages-sitemap.xml', '/booking-services-sitemap.xml', '/fr')


def inventory():
    out = []
    for l in LANGS:
        out += [f'{prefix(l)}/{x}' if x else (prefix(l) or '/') for x in _INV_PAGES]
        out += [f'{prefix(l)}/service-page/{x}' for x in _INV_SERVICES]
    return list(dict.fromkeys(out + list(_INV_OTHER)))


def prefix(l):
    return '' if l == 'fr' else f'/{l}'


def destination(l, target):
    if target is None:
        return None
    return f'{prefix(l)}/{target}/' if target else f'{prefix(l)}/'


def mapping():
    """Toutes les anciennes adresses connues : (ancienne, nouvelle ou None, langue, type, commentaire)."""
    rows = []
    for old, target, kind, note in LEGACY:
        for l in LANGS:
            rows.append((f'{prefix(l)}/{old}', destination(l, target), l, kind, note))
    for old, new, kind, note in SINGLE:
        rows.append((f'/{old}', new, old.split('/')[0] if old.startswith('zh-cn') else (old[:2] if old in ('en-gb', 'es-es') else 'fr'), kind, note))
    rows.append(('/fr', '/', 'fr', 'préfixe linguistique', 'Le français est à la racine'))
    rows.append(('/zh-cn', '/zh/', 'zh', 'préfixe linguistique', 'Ancien préfixe chinois'))
    return rows


def _re(s):
    # « - » et « . » : seul le point doit être échappé dans un motif Apache
    return s.replace('.', r'\.')


def apache_rules():
    out = ['# --- Anciennes adresses Wix (généré par redirects.py — ne pas modifier à la main) ---',
           '# Destination en un seul saut ; sur le domaine officiel, directement en https://www.']
    base = '%{ENV:LGA_BASE}'
    group = '|'.join(PREFIXES)
    for old, new, _kind, _note in SINGLE:
        if new is None:
            out.append(f'RewriteRule ^{_re(old)}/?$ - [NC,G,L]')
        else:
            out.append(f'RewriteRule ^{_re(old)}/?$ {base}{new} [NC,R=301,L]')
    for old, target, _kind, _note in LEGACY:
        pat = _re(old)
        if target is None:
            out.append(f'RewriteRule ^(?:(?:fr|zh-cn|{group})/)?{pat}/?$ - [NC,G,L]')
            continue
        tail = f'{target}/' if target else ''
        out.append(f'RewriteRule ^(?:fr/)?{pat}/?$ {base}/{tail} [NC,R=301,L]')
        out.append(f'RewriteRule ^({group})/{pat}/?$ {base}/$1/{tail} [NC,R=301,L]')
        for a, l in ALIAS.items():
            out.append(f'RewriteRule ^{a}/{pat}/?$ {base}/{l}/{tail} [NC,R=301,L]')
    out += ['# anciens préfixes de langue : uniquement vers une page qui existe',
            f'RewriteRule ^fr/?$ {base}/ [R=301,L]',
            'RewriteCond %{DOCUMENT_ROOT}/$1/index.html -f',
            f'RewriteRule ^fr/(.+?)/?$ {base}/$1/ [R=301,L]']
    for a, l in ALIAS.items():
        out += [f'RewriteRule ^{a}/?$ {base}/{l}/ [R=301,L]',
                f'RewriteCond %{{DOCUMENT_ROOT}}/{l}/$1/index.html -f',
                f'RewriteRule ^{a}/(.+?)/?$ {base}/{l}/$1/ [R=301,L]']
    return '\n'.join(out)


SUBDOMAINS = ['fr'] + PREFIXES + ['he']  # sous-domaines de langue observés dans la zone DNS Wix (he = langue masquée)
WWW = 'https://www.legrandalcazar.com'


def subdomain_rules():
    """Anciens sous-domaines de langue (fr., en., …, he.) : redirection directe vers le même contenu sous www.
    he. : 302 temporaire vers l'accueil anglais (langue masquée, retour possible) ; à passer en 301 vers /he/ si elle est publiée.
    Aucun contenu hébreu n'est créé. Une seule règle par ancienne adresse : pas de chaîne."""
    out = ['# --- Anciens sous-domaines de langue Wix (host-dépendant ; inactif tant que ces noms ne pointent pas ici) ---']
    for sub in SUBDOMAINS:
        host = f'RewriteCond %{{HTTP_HOST}} ^{sub}\\.legrandalcazar\\.com\\.?(:\\d+)?$ [NC]'
        code = 'R=302' if sub == 'he' else 'R=301'
        lang = 'en' if sub == 'he' else sub
        pre = '' if lang == 'fr' else f'/{lang}'
        for old, target, _k, _n in LEGACY:
            pat = _re(old)
            if target is None:
                out += [host, f'RewriteRule ^{pat}/?$ - [NC,G,L]']
            else:
                tail = f'/{target}/' if target else '/'
                out += [host, f'RewriteRule ^{pat}/?$ {WWW}{pre}{tail} [NC,{code},L]']
        out += [host, f'RewriteRule ^/?$ {WWW}{pre or ""}/ [{code},L]',
                host, f'RewriteCond %{{DOCUMENT_ROOT}}{pre}/$1/index.html -f',
                f'RewriteRule ^(.+?)/?$ {WWW}{pre}/$1/ [{code},L]',
                host, f'RewriteRule ^ {WWW}{pre}/ [{code},L]']
    return '\n'.join(out)


def error_documents():
    out = ['# --- Pages d’erreur dans la langue du chemin demandé (statut 404/410 conservé) ---',
           'ErrorDocument 404 /404.html', 'ErrorDocument 410 /404.html']
    for l in PREFIXES:
        extra = '|zh-cn' if l == 'zh' else ''
        out += [f'<If "%{{REQUEST_URI}} =~ m#^/({l}{extra})(/|$)#">',
                f'  ErrorDocument 404 /{l}/404.html', f'  ErrorDocument 410 /{l}/404.html', '</If>']
    return '\n'.join(out)
