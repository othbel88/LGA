#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Teste GA4 / consentement / événements SANS rien envoyer à Google : toutes les requêtes vers Google sont interceptées (jamais transmises).

    python3 tests/test_analytics.py <build sans identifiant> <build avec LGA_GA4_ID=G-TEST123456>

Les sites sont servis par un petit serveur local ; les noms d'hôte officiel / recette sont simulés par la résolution de Chrome.
"""
import asyncio, http.server, json, os, socketserver, sys, threading, functools, re
from playwright.async_api import async_playwright

B0, B1 = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
ID = 'G-TEST123456'
ok = bad = 0
def check(name, cond, extra=''):
    global ok, bad
    if cond: ok += 1
    else: bad += 1; print('ÉCHEC :', name, extra)

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def serve(root, port):
    class T(socketserver.ThreadingTCPServer): allow_reuse_address = True; daemon_threads = True
    srv = T(('127.0.0.1', port), functools.partial(H, directory=root))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
S0, S1 = serve(B0, 8093), serve(B1, 8094)

async def scenario(p, port, host, action, label):
    br = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--disable-background-networking', '--disable-sync', f'--host-resolver-rules=MAP {host} 127.0.0.1', '--ignore-certificate-errors'])
    ctx = await br.new_context(viewport={'width': 1280, 'height': 900}, locale='fr-FR')
    page = await ctx.new_page(); google = []
    async def block(route):
        google.append(route.request.url); await route.fulfill(status=200, content_type='application/javascript', body='/* test */')
    await ctx.route(re.compile(r'https://(www\.googletagmanager\.com|[^/]*google-analytics\.com|[^/]*analytics\.google\.com)/.*'), block)
    await page.goto(f'http://{host}:{port}/', wait_until='load')
    await page.wait_for_timeout(400)
    res = await action(page, google)
    await br.close(); return res

async def click(page, text_re):
    await page.get_by_role('button', name=re.compile(text_re, re.I)).first.click(); await page.wait_for_timeout(500)

async def main():
    async with async_playwright() as p:
        # A. build SANS identifiant : jamais de requête Google, même avec « Tout accepter »
        async def a(page, google):
            before = list(google)
            await click(page, r'Tout accepter')
            return before, list(google), await page.evaluate("()=>({ga:!!(window.LGA_ga4&&window.LGA_ga4.enabled), tags:document.querySelectorAll('script[src*=googletagmanager]').length})")
        b, g, st = await scenario(p, 8093, 'www.legrandalcazar.com', a, 'A')
        check('A. sans identifiant : aucune requête Google avant ni après acceptation', not b and not g, g)
        check('A. sans identifiant : GA4 inactif, aucune balise', not st['ga'] and st['tags'] == 0, st)
        # B. build AVEC identifiant, hôte officiel
        async def bf(page, google):
            r = {'initial': list(google)}
            await page.evaluate("()=>localStorage.clear()")
            await page.reload(); await page.wait_for_timeout(400)
            r['after_reload_before_choice'] = list(google)
            await click(page, r'Tout refuser')
            r['after_reject'] = list(google)
            r['stored'] = await page.evaluate("()=>localStorage.getItem('lga_consent_v1')")
            return r
        r = await scenario(p, 8094, 'www.legrandalcazar.com', bf, 'B')
        check('B. avec identifiant : aucune requête Google avant choix', not r['initial'] and not r['after_reload_before_choice'], r)
        check('B. « Tout refuser » : aucune requête Google', not r['after_reject'], r['after_reject'])
        async def bg(page, google):
            r = {}
            await click(page, r'Tout accepter')
            r['requests'] = list(google)
            r['loaded'] = await page.evaluate("()=>window.LGA_ga4.loaded")
            # événement : clic sur un lien HotelRunner (sans quitter la page) puis inspection de la file
            await page.evaluate("()=>{var a=document.createElement('a');a.href='https://reservations.example.hotelrunner.com/bv3/x';a.id='t-hr';a.textContent='x';document.body.appendChild(a);a.addEventListener('click',e=>e.preventDefault())}")
            await page.click('#t-hr')
            r['dl'] = await page.evaluate("()=>JSON.stringify(Array.prototype.slice.call(window.dataLayer).map(x=>Array.prototype.slice.call(x)))")
            # retrait du consentement
            await page.evaluate("()=>window.LGA_consent&&window.LGA_consent.open&&window.LGA_consent.open()")
            r['disabled_flag_before'] = await page.evaluate("(id)=>window['ga-disable-'+id]", ID)
            return r
        r = await scenario(p, 8094, 'www.legrandalcazar.com', bg, 'C')
        check('C. « Tout accepter » : script GA4 demandé avec l\'identifiant', any(f'gtag/js?id={ID}' in u for u in r['requests']), r['requests'])
        check('C. GA4 marqué chargé', r['loaded'] is True)
        check('C. événement hotelrunner_click présent, sans donnée personnelle', 'hotelrunner_click' in r['dl'] and '@' not in r['dl'], r['dl'][:300])
        check('C. config GA4 sans signaux publicitaires', 'allow_google_signals' in r['dl'] and 'false' in r['dl'])
        check('C. aucune requête vers un hôte Google non prévu', all(re.match(r'https://(www\.googletagmanager\.com|[^/]*google-analytics\.com|[^/]*analytics\.google\.com)/', u) for u in r['requests']))
        # D. mêmes réglages, hôte de recette : aucune mesure même après acceptation
        async def d(page, google):
            await click(page, r'Tout accepter')
            return list(google), await page.evaluate("()=>window.LGA_ga4.enabled")
        g, en = await scenario(p, 8094, 'recette.legrandalcazar.com', d, 'D')
        check('D. recette : GA4 désactivé et aucune requête Google même après acceptation', not g and en is False, (g, en))
        # E. personnalisation : statistiques refusées, préférences acceptées
        async def e(page, google):
            await click(page, r'Personnaliser')
            await page.wait_for_timeout(300)
            btn = page.get_by_role('button', name=re.compile(r'Enregistrer|Sauvegarder', re.I)).first
            await btn.click(); await page.wait_for_timeout(500)
            return list(google)
        g = await scenario(p, 8094, 'www.legrandalcazar.com', e, 'E')
        check('E. personnalisation sans cocher les statistiques : aucune requête Google', not g, g)
        # F. événements du build (pages chambre/offres), sans identifiant : file dataLayer propre
        async def f(page, google):
            await page.goto('http://www.legrandalcazar.com:8093/offres-et-sejours/', wait_until='load'); await page.wait_for_timeout(300)
            return await page.evaluate("()=>JSON.stringify(window.dataLayer.filter(x=>x.event))")
        dl = await scenario(p, 8093, 'www.legrandalcazar.com', f, 'F')
        check('F. page offres : événement content_view offers_privileges', 'offers_privileges' in dl, dl)
        async def f2(page, google):
            await page.goto('http://www.legrandalcazar.com:8093/suites-chambres-1/suite-emeraude/', wait_until='load'); await page.wait_for_timeout(300)
            return await page.evaluate("()=>JSON.stringify(window.dataLayer.filter(x=>x.event))")
        dl = await scenario(p, 8093, 'www.legrandalcazar.com', f2, 'F2')
        check('F. fiche chambre : room_view avec identifiant de chambre', 'room_view' in dl and 'suite-emeraude' in dl, dl)
        # G. lien de secours « Envoyer par e-mail » : jamais vers la vraie boîte depuis la recette (échec forcé du serveur)
        async def g(page, google):
            await page.goto(f'http://{page.url.split("/")[2]}/contact/', wait_until='load'); await page.wait_for_timeout(300)
            await page.route('**/api/contact.php', lambda r: r.fulfill(status=503, content_type='application/json', body='{"ok":false}'))
            await page.select_option('#f-categorie', 'general'); await page.fill('#f-prenom', 'Essai'); await page.fill('#f-email', 'essai@example.test'); await page.fill('#f-message', 'Essai')
            await page.click('#contact-form button[type=submit]'); await page.wait_for_timeout(800)
            return await page.evaluate("()=>{var f=document.querySelector('#contact-form .mailto-fb');return f?{hidden:f.hidden,href:f.getAttribute('href')||'',inDom:true}:{hidden:true,href:'',inDom:false}}")
        r = await scenario(p, 8093, 'recette.legrandalcazar.com', g, 'G1')
        check('G. recette : lien de secours masqué et sans adresse professionnelle', r['hidden'] is True and 'gmail' not in r['href'] and not r.get('inDom'), r)
        r = await scenario(p, 8093, 'www.legrandalcazar.com', g, 'G2')
        check('G. production : lien de secours affiché en cas d\'échec', r['hidden'] is False and r['href'].startswith('mailto:'), r)

asyncio.run(main())
print(f'{ok}/{ok+bad} contrôles réussis' if not bad else f'{bad} ÉCHEC(S) sur {ok+bad}')
sys.exit(1 if bad else 0)
