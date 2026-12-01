#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comportements clavier et accessibilité, dans un vrai navigateur, sur un serveur local (CSP comprise).

    python3 test_a11y.py http://127.0.0.1:8088 [--chrome /usr/bin/google-chrome]

Couvre : gestionnaire de cookies, formulaire de contact, newsletter, fenêtre de demande de prestation,
visionneuse photo, diaporamas, certificats. Aucun envoi réel : /api/ est intercepté. Dépendance : playwright.
"""
import asyncio
import json
import os
import sys
import urllib.parse

from playwright.async_api import async_playwright

BASE = sys.argv[1].rstrip('/')
CHROME = sys.argv[sys.argv.index('--chrome') + 1] if '--chrome' in sys.argv else '/usr/bin/google-chrome'
results = []


def check(name, ok, detail=''):
    results.append(bool(ok))
    print(('OK    ' if ok else 'ÉCHEC ') + name + ('' if ok or not detail else f' — {detail}'))


CONSENT = "try{return JSON.parse(localStorage.getItem('lga_consent_v1'))}catch(e){return null}"
ACTIVE = "(()=>{const a=document.activeElement;return a?(a.tagName+'.'+a.className+' '+(a.getAttribute('data-cat')||a.getAttribute('name')||'')):''})()"
HIDDEN_FOCUS = """() => { const bad = [];
  for (const e of document.querySelectorAll('a[href],button,input,select,textarea,[tabindex]')) {
    if (e.tabIndex < 0 || e.disabled || e.closest('.hp,[hidden]')) continue;
    const box = e.closest('.ck-banner,.ck-manager,.lb,.bkm'); if (!box) continue;
    e.focus(); if (document.activeElement === e) bad.push(box.className + ' ' + e.className); }
  return bad; }"""


async def consent(page):
    return await page.evaluate('() => {' + CONSENT + '}')


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None, args=['--no-sandbox'])
        errors, posts, bodies, external, api = [], [], [], [], {'status': 200, 'body': {'status': 'not_configured'}}

        async def route(r):
            u = r.request.url
            if '/api/' in u:
                posts.append(u)
                bodies.append(r.request.post_data or '')
                await asyncio.sleep(api.get('delay', 0))
                await r.fulfill(status=api['status'], content_type='application/json', body=json.dumps(api['body']))
            elif u.startswith(BASE):
                await r.continue_()
            else:
                external.append(u)
                await r.abort()

        async def new(width=1280, height=800, accepted=False, **kw):
            ctx = await browser.new_context(viewport={'width': width, 'height': height}, **kw)
            if accepted:
                await ctx.add_init_script("try{localStorage.setItem('lga_consent_v1',JSON.stringify({ts:Date.now(),categories:{necessary:true}}))}catch(e){}")
            await ctx.route('**/*', route)
            pg = await ctx.new_page()
            pg.on('pageerror', lambda e: errors.append(str(e)))
            return ctx, pg

        # ------------------------------------------------------------ cookies
        for width, height in ((390, 740), (1280, 800)):
            tag = f'[{width}px] cookies : '
            ctx, pg = await new(width, height)
            await pg.goto(BASE + '/')
            await pg.wait_for_selector('.ck-banner.show')
            check(tag + 'bandeau au premier passage, aucun choix enregistré', await consent(pg) is None)
            order = []
            for _ in range(5):
                await pg.keyboard.press('Tab')
                order.append(await pg.evaluate(ACTIVE))
            check(tag + 'bandeau atteint dès les premières tabulations', any('ck-' in x for x in order), order)
            await pg.click('.ck-customize')
            check(tag + 'focus initial dans la fenêtre', 'ck-close' in await pg.evaluate(ACTIVE), await pg.evaluate(ACTIVE))
            names = await pg.evaluate("""() => [...document.querySelectorAll('.ck-manager input')].map(i =>
                (document.getElementById(i.getAttribute('aria-labelledby'))||{}).textContent || '')""")
            check(tag + 'chaque case a un nom accessible', len(names) == 4 and all(n.strip() for n in names), names)
            check(tag + 'facultatif décoché par défaut', await pg.evaluate(
                "() => [...document.querySelectorAll('.ck-manager input:not([disabled])')].every(i => !i.checked)"))
            inside = True
            for key in ['Tab'] * 9 + ['Shift+Tab'] * 9:
                await pg.keyboard.press(key)
                inside = inside and await pg.evaluate("() => !!document.activeElement.closest('.ck-manager')")
            check(tag + 'tabulation maintenue dans la fenêtre', inside)
            await pg.keyboard.press('Escape')
            await pg.wait_for_timeout(400)
            check(tag + 'Échap ferme sans enregistrer et le bandeau revient',
                  await consent(pg) is None and await pg.is_visible('.ck-banner') and not await pg.is_visible('.ck-manager'))
            await pg.click('.ck-customize')
            await pg.click('.ck-close')
            check(tag + 'fermer (×) n’accepte rien', await consent(pg) is None)
            await pg.click('.ck-reject')
            c = await consent(pg)
            check(tag + 'refus global', c and not any(c['categories'][k] for k in ('preferences', 'statistics', 'advertising')), c)
            await pg.wait_for_timeout(500)
            hidden = await pg.evaluate(HIDDEN_FOCUS)
            check(tag + 'rien de focalisable une fois fermé', not hidden, hidden[:4])
            await pg.focus('[data-cookie-manage]')
            await pg.keyboard.press('Enter')
            await pg.wait_for_timeout(400)
            await pg.focus('input[data-cat="statistics"]')
            await pg.keyboard.press('Space')
            await pg.click('.ck-save')
            c = await consent(pg)
            check(tag + 'personnalisation au clavier', c and c['categories']['statistics'] and not c['categories']['advertising'], c)
            check(tag + 'retour du focus au déclencheur', 'cookie-manage' in await pg.evaluate(ACTIVE), await pg.evaluate(ACTIVE))
            await pg.goto(BASE + '/de/contact/')
            await pg.wait_for_timeout(500)
            check(tag + 'choix conservé après changement de langue', not await pg.is_visible('.ck-banner'))
            await pg.click('[data-cookie-manage]')
            await pg.wait_for_timeout(300)
            check(tag + 'choix relu dans la fenêtre', await pg.is_checked('input[data-cat="statistics"]'))
            await pg.click('label.ck-switch:has(input[data-cat="statistics"])')
            await pg.click('.ck-save')
            check(tag + 'retrait du consentement', not (await consent(pg))['categories']['statistics'])
            box = await pg.evaluate("() => {const l=document.querySelector('.ck-close');return [l.offsetWidth,l.offsetHeight]}")
            check(tag + 'bouton de fermeture d’au moins 44 px', min(box) >= 44, box)
            await pg.evaluate('() => localStorage.clear()')
            await pg.reload()
            await pg.wait_for_selector('.ck-banner.show')
            await pg.click('.ck-accept')
            c = await consent(pg)
            check(tag + 'acceptation globale', c and all(c['categories'].values()), c)
            await ctx.close()

        # ------------------------------------------------------------ formulaire de contact et newsletter
        for lang in ('', '/ar'):
            tag = f'{lang or "/fr"} contact : '
            ctx, pg = await new(accepted=True)
            await pg.goto(BASE + lang + '/contact/')
            before = len(posts)
            await pg.click('form.cform button[type=submit]')
            state = await pg.evaluate("""() => { const f=document.querySelector('form.cform');
                return {focus: document.activeElement.name, invalid: f.querySelectorAll('[aria-invalid=true]').length,
                  errs: [...f.querySelectorAll('.fld-err:not([hidden])')].map(e=>e.textContent.trim()),
                  status: f.querySelector('.form-status').textContent.trim(), live: f.querySelector('.form-status').getAttribute('role'),
                  unlabelled: [...f.querySelectorAll('input:not([type=hidden]):not(.hp),select,textarea')].filter(i=>!i.closest('.hp') && i.name!=='website' && !(i.labels&&i.labels.length)).map(i=>i.name)} }""")
            check(tag + 'tous les champs ont un libellé', not state['unlabelled'], state['unlabelled'])
            check(tag + 'envoi vide : erreurs écrites et annoncées', state['invalid'] >= 3 and len(state['errs']) >= 3 and state['status'] and state['live'] in ('status', 'alert'), state)
            check(tag + 'focus sur le premier champ en erreur', state['focus'] in ('categorie', 'prenom'), state['focus'])
            check(tag + 'rien n’est envoyé si le formulaire est incomplet', len(posts) == before)
            await pg.fill('form.newsletter input[type=email]', 'faux')
            await pg.press('form.newsletter input[type=email]', 'Enter')
            n = await pg.evaluate("""() => {const f=document.querySelector('form.newsletter');return [f.elements.email.getAttribute('aria-invalid'), f.querySelector('.news-msg').textContent.trim(), f.querySelector('.news-msg').getAttribute('role')||f.querySelector('.news-msg').getAttribute('aria-live')]}""")
            check(tag + 'newsletter : adresse invalide signalée', n[0] == 'true' and n[1] and n[2], n)
            await pg.fill('form.newsletter input[type=email]', 'test@example.com')
            await pg.press('form.newsletter input[type=email]', 'Enter')
            await pg.wait_for_timeout(400)
            msg = await pg.inner_text('form.newsletter .news-msg')
            soon = await pg.get_attribute('form.newsletter', 'data-soon')
            check(tag + 'newsletter non configurée : aucun faux succès', msg.strip() == soon.strip(), msg)
            await ctx.close()

        # ------------------------------------------------------------ fenêtre de demande de prestation
        ctx, pg = await new(390, 740, accepted=True)
        await pg.goto(BASE + '/bien-etre/')
        await pg.focus('button.bk')
        await pg.keyboard.press('Enter')
        check('demande de prestation : focus dans la fenêtre', 'bkx' in await pg.evaluate(ACTIVE))
        await pg.click('.bkf button[type=submit]')
        err = await pg.evaluate("() => [document.getElementById('bk-errd').textContent, document.getElementById('bk-errt').textContent, !!document.activeElement.closest('.bkg')]")
        check('demande de prestation : date manquante expliquée en toutes lettres', err[0].strip() and err[1].strip() and err[2], err)
        inside = True
        for _ in range(60):
            await pg.keyboard.press('Tab')
            inside = inside and await pg.evaluate("() => !!document.activeElement.closest('.bkb')")
        check('demande de prestation : tabulation maintenue', inside)
        await pg.keyboard.press('Escape')
        check('demande de prestation : Échap et retour du focus', 'bk' in await pg.evaluate(ACTIVE) and not await pg.is_visible('.bkm'))
        hidden = await pg.evaluate(HIDDEN_FOCUS)
        check('demande de prestation : rien de focalisable une fois fermée', not hidden, hidden[:4])
        await ctx.close()

        # ------------------------------------------------------------ envois, événements préparés, carte (API simulée)
        EVENTS = "() => (window.dataLayer||[]).map(e => e.event).filter(e => e && !e.startsWith('consent'))"
        ctx, pg = await new(accepted=True)
        external.clear()
        await pg.goto(BASE + '/contact/')
        await pg.wait_for_timeout(600)
        check('carte : aucun appel à Google avant la demande', not any('google.' in u and 'maps' in u for u in external) and await pg.locator('.mapf iframe').count() == 0, external[:3])
        shown = "() => ['date','date_fin','people'].map(n => !document.querySelector('form.cform').elements[n].closest('.fld').hidden)"
        seen = {}
        for cat in ('general', 'partenariat', 'restaurant', 'transfert', 'reservation', 'offre', 'tarif'):
            await pg.select_option('#f-categorie', cat)
            seen[cat] = await pg.evaluate(shown)
        check('contact : champs selon le sujet', seen['general'] == seen['partenariat'] == [False] * 3 and seen['restaurant'] == seen['transfert'] == [True, False, True]
              and seen['reservation'] == seen['offre'] == seen['tarif'] == [True] * 3, seen)
        await pg.select_option('#f-categorie', 'reservation')
        await pg.fill('#f-prenom', 'Essai Local')
        await pg.fill('#f-email', 'essai@example.test')
        await pg.fill('#f-message', 'Contrôle')
        await pg.fill('#f-date', '2027-03-10')
        await pg.fill('#f-date_fin', '2027-03-08')
        before = len(posts)
        await pg.click('form.cform button[type=submit]')
        check('contact : départ avant arrivée signalé, rien envoyé', len(posts) == before and (await pg.inner_text('#e-date_fin')).strip())
        await pg.fill('#f-date_fin', '2027-03-12')
        api.update(status=500, body={'ok': False})
        await pg.click('form.cform button[type=submit]')
        await pg.wait_for_selector('.mailto-fb:not([hidden])')
        href = urllib.parse.unquote(await pg.get_attribute('form.cform .mailto-fb', 'href'))
        check('contact : échec — saisie conservée, message complet proposé par e-mail',
              await pg.input_value('#f-prenom') == 'Essai Local' and all(t in href for t in ('Essai Local', 'essai@example.test', '2027-03-10', '2027-03-12', 'Contrôle')), href)
        check('contact : aucun événement de succès après un échec', 'booking_request' not in await pg.evaluate(EVENTS))
        api.update(status=200, body={'ok': True}, delay=0.6)
        before = len(posts)
        await pg.click('form.cform button[type=submit]')
        check('contact : bouton désactivé pendant l’envoi', await pg.is_disabled('form.cform button[type=submit]'))
        await pg.evaluate("() => document.querySelector('form.cform').requestSubmit()")
        await pg.wait_for_selector('form.cform .form-status.ok')
        api.update(delay=0)
        events = await pg.evaluate(EVENTS)
        check('contact : un seul envoi, un événement après succès', len(posts) == before + 1 and events.count('booking_request') == 1 and await pg.input_value('#f-prenom') == '', events)
        await pg.select_option('#f-categorie', 'reservation')
        await pg.fill('#f-prenom', 'Essai Local')
        await pg.fill('#f-email', 'essai@example.test')
        await pg.fill('#f-message', 'Contrôle')
        api.update(body={'ok': True, 'duplicate': True})
        await pg.click('form.cform button[type=submit]')
        await pg.wait_for_selector('form.cform .form-status.ok')
        check('contact : envoi répété non compté deux fois', (await pg.evaluate(EVENTS)).count('booking_request') == 1)
        await pg.evaluate("""() => { document.addEventListener('click', e => e.preventDefault());
            for (const h of ['https://wa.me/212000000000', 'tel:+212000000000', 'mailto:a@example.test', 'https://exemple.hotelrunner.com/bv3/search']) {
              const a = document.createElement('a'); a.href = h; a.textContent = 'x'; document.body.appendChild(a); a.click(); a.remove(); } }""")
        events = await pg.evaluate(EVENTS)
        check('événements distincts : WhatsApp, téléphone, e-mail, moteur', events[-4:] == ['whatsapp_click', 'phone_click', 'email_click', 'hotelrunner_click'], events)
        layer = await pg.evaluate('() => JSON.stringify(window.dataLayer)')
        check('événements : aucune donnée personnelle', 'example.test' not in layer and 'Essai' not in layer and '212000' not in layer, layer[:200])
        api.update(status=503, body={'status': 'not_configured'})
        await pg.goto(BASE + '/?newsletter=confirmed&x=1')
        await pg.wait_for_timeout(300)
        check('newsletter confirmée : un événement, paramètre retiré', (await pg.evaluate(EVENTS)).count('newsletter_confirmed') == 1 and pg.url == BASE + '/?x=1', pg.url)
        await pg.goto(BASE + '/bien-etre/')
        api.update(status=200, body={'ok': True})
        await pg.click('button.bk')
        await pg.locator('.bkg button:not([disabled])').last.click()
        await pg.locator('.bkt button').first.click()
        await pg.fill('#bk-prenom', 'Essai Local')
        await pg.fill('#bk-email', 'essai@example.test')
        before = len(posts)
        await pg.click('.bkf button[type=submit]')
        await pg.wait_for_selector('.bkf .form-status.ok')
        check('demande de prestation : envoi, événement, bouton bloqué ensuite',
              len(posts) == before + 1 and 'bien-etre' in bodies[-1] and (await pg.evaluate(EVENTS)).count('wellbeing_request') == 1 and await pg.is_disabled('.bkf button[type=submit]'))
        api.update(status=200, body={'status': 'not_configured'})
        await ctx.close()

        # ------------------------------------------------------------ visionneuse, diaporamas, certificats
        ctx, pg = await new(accepted=True)
        await pg.goto(BASE + '/galerie/')
        unnamed = await pg.evaluate("""() => [...document.querySelectorAll('a.gi')].filter(a => !(a.getAttribute('aria-label')||a.textContent.trim()||[...a.querySelectorAll('img')].some(i=>i.alt.trim()))).length""")
        check('galerie : chaque lien photo a un nom', unnamed == 0, unnamed)
        await pg.focus('a.gi')
        await pg.keyboard.press('Enter')
        check('visionneuse : focus sur Fermer', 'lb-x' in await pg.evaluate(ACTIVE))
        first = await pg.inner_text('.lb-c')
        await pg.keyboard.press('ArrowRight')
        check('visionneuse : navigation au clavier', await pg.inner_text('.lb-c') != first)
        inside = True
        for _ in range(7):
            await pg.keyboard.press('Tab')
            inside = inside and await pg.evaluate("() => !!document.activeElement.closest('.lb')")
        check('visionneuse : tabulation maintenue', inside)
        await pg.keyboard.press('Escape')
        check('visionneuse : Échap et retour du focus', 'gi' in await pg.evaluate(ACTIVE) and not await pg.is_visible('.lb'))
        await pg.goto(BASE + '/')
        await pg.wait_for_selector('.hero-pause')
        label = await pg.get_attribute('.hero-pause', 'aria-label')
        await pg.click('.hero-pause')
        check('accueil : diaporama avec bouton pause', label and await pg.get_attribute('.hero-pause', 'aria-label') != label)
        await pg.goto(BASE + '/commentaires-et-distinctions/')
        await pg.evaluate('() => document.querySelectorAll("img[loading=lazy]").forEach(i => i.loading = "eager")')
        await pg.wait_for_timeout(800)
        certs = await pg.evaluate("""() => [...document.querySelectorAll('a.gi img')].map(i => {const s=getComputedStyle(i), r=i.getBoundingClientRect();
            return {src:i.getAttribute('src').split('/').pop(), fit:s.objectFit, shown:r.width/r.height, real:i.naturalWidth/i.naturalHeight, w:r.width}})""")
        cut = [c for c in certs if c['fit'] != 'contain' and abs(c['shown'] - c['real']) > 0.03]
        check('distinctions : certificats entiers (non recadrés)', certs and not cut, cut[:3])
        if certs:
            await pg.click('a.gi')
            await pg.wait_for_function("() => {const i=document.querySelector('.lb img'); return i && i.complete && i.naturalWidth > 0}", timeout=5000)
            check('distinctions : agrandissement', await pg.is_visible('.lb img'))
        empty = await pg.evaluate("""() => [...document.querySelectorAll('main h2, main h3')].filter(h => {const s=h.closest('.resto-section')||h.parentElement; return s.textContent.trim()===h.textContent.trim() && !s.querySelector('img')}).map(h=>h.textContent)""")
        check('distinctions : aucun titre sans contenu', not empty, empty)
        await ctx.close()

        ctx, pg = await new(accepted=True, reduced_motion='reduce')
        await pg.goto(BASE + '/')
        await pg.wait_for_selector('.hero-pause')
        src = await pg.evaluate("() => document.querySelector('.hero-slides img.on, .hero-slides img').src")
        await pg.wait_for_timeout(6500)
        check('mouvement réduit : le diaporama ne démarre pas',
              src == await pg.evaluate("() => document.querySelector('.hero-slides img.on, .hero-slides img').src"))
        await ctx.close()
        check('aucune erreur JavaScript', not errors, errors[:3])
        await browser.close()
    print(f'\n{sum(results)}/{len(results)} contrôles réussis')
    sys.exit(0 if all(results) else 1)


asyncio.run(main())
