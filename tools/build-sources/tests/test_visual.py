#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contrôles dans un vrai navigateur, sur un serveur local qui applique le .htaccess (CSP comprise).

    python3 test_visual.py <dossier_build> http://127.0.0.1:8088 [--quick] [--chrome /usr/bin/google-chrome]

Vérifie sur chaque page : absence de débordement horizontal réel (même masqué par overflow-x), lisibilité de
l'en-tête transparent, chargement des polices du site, absence d'erreur JavaScript ou de violation CSP.
--quick : un échantillon de modèles au lieu de toutes les pages. Dépendance : playwright.
"""
import asyncio
import os
import re
import sys

from playwright.async_api import async_playwright

OUT = os.path.abspath(sys.argv[1])
BASE = sys.argv[2].rstrip('/')
QUICK = '--quick' in sys.argv
CHROME = sys.argv[sys.argv.index('--chrome') + 1] if '--chrome' in sys.argv else '/usr/bin/google-chrome'
WIDE = ('de', 'ru', 'zh', 'ar', 'ko')  # langues aux libellés les plus longs ou à césure particulière

urls = []
for root, _dirs, files in os.walk(OUT):
    rel = os.path.relpath(root, OUT).replace(os.sep, '/')
    pre = '/' if rel == '.' else f'/{rel}/'
    for f in files:
        if f in ('index.html', '404.html') and 'http-equiv="refresh"' not in open(os.path.join(root, f), encoding='utf-8').read(600):
            urls.append(pre if f == 'index.html' else pre + f)
urls.sort()
LANG = lambda u: (u.split('/')[1] if u.split('/')[1] in ('en', 'es', 'it', 'de', 'ar', 'zh', 'ko', 'ru') else 'fr')
if QUICK:
    sample = re.compile(r'^(/(en|es|it|de|ar|zh|ko|ru))?/((restaurant|experiences|offres-et-sejours|contact|conditions-generales-de-vente|'
                        r'politique-de-cookies|suites-chambres-1|suites-chambres-1/suite-saphir|bien-etre)/|404\.html)?$')
    urls = [u for u in urls if sample.match(u)]

PROBE = r'''() => {
  const W = document.documentElement.clientWidth, out = [];
  const clipped = el => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      if (['hidden','auto','scroll','clip'].includes(getComputedStyle(p).overflowX)) return true; } return false; };
  for (const e of document.querySelectorAll('body *')) {
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (!r.width || !r.height || s.visibility === 'hidden' || s.position === 'fixed' || e.closest('.sr-only,.hp')) continue;
    if ((r.right > W + 2 || r.left < -2) && !clipped(e)) out.push(`${e.tagName}.${e.className} ${Math.round(r.left)}..${Math.round(r.right)} ${(e.textContent||'').trim().slice(0,30)}`);
  }
  // texte coupé par son propre bloc (titres, boutons, cellules)
  for (const e of document.querySelectorAll('h1,h2,h3,p,a,button,li,td,th,dd,dt,label')) {
    const s = getComputedStyle(e);
    if (s.display === 'inline' || ['auto','scroll'].includes(s.overflowX) || e.closest('.sr-only,.rail,.hp,.drawer,.lang-menu')) continue;
    if (e.clientWidth > 0 && e.scrollWidth > e.clientWidth + 3 && (e.textContent||'').trim() && !e.querySelector('img'))
      out.push(`COUPÉ ${e.tagName}.${e.className} ${e.scrollWidth}>${e.clientWidth} ${e.textContent.trim().slice(0,30)}`);
  }
  const h = document.querySelector('.hdr'), ph = document.querySelector('.pagehead');
  let header = null;
  if (h && ph && !h.classList.contains('solid') && /ph-(b|c)/.test(ph.className)) {
    const link = [...h.querySelectorAll('a,button')].find(a => a.offsetParent && a.textContent.trim());
    if (link) { const c = getComputedStyle(link).color.match(/\d+/g).map(Number);
      const lum = (0.2126*c[0] + 0.7152*c[1] + 0.0722*c[2]) / 255; if (lum > 0.45) header = `texte clair sur bandeau clair (${c})`; }
  }
  const mail = document.querySelector('.newsletter input[type=email]');
  if (mail && mail.getBoundingClientRect().width < 220) out.push(`champ e-mail trop étroit ${Math.round(mail.getBoundingClientRect().width)}px`);
  return { overflow: document.documentElement.scrollWidth > W + 1 ? document.documentElement.scrollWidth : 0, out: out.slice(0, 4), header };
}'''
FONTS = r'''async () => { await document.fonts.ready;
  return [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, '')); }'''


async def main():
    problems, total = [], 0
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=CHROME if os.path.exists(CHROME) else None, args=['--no-sandbox'])
        for width, height, only in ((320, 640, WIDE), (375, 740, ("zh",)), (390, 844, None), (430, 932, ("zh",)),
                                    (1024, 768, None), (1280, 800, None),
                                    (768, 1024, ("de", "ru", "ar")), (1440, 900, ("de", "ru", "ar"))):
            todo = [u for u in urls if only is None or LANG(u) in only]
            ctx = await browser.new_context(viewport={'width': width, 'height': height}, is_mobile=width < 800, has_touch=width < 800)
            await ctx.add_init_script("try{localStorage.setItem('lga_consent_v1',JSON.stringify({ts:Date.now(),categories:{necessary:true}}))}catch(e){}")

            async def only_local(route):
                if route.request.url.startswith(BASE):
                    await route.continue_()
                else:
                    await route.abort()
            await ctx.route('**/*', only_local)
            queue = asyncio.Queue()
            for u in todo:
                queue.put_nowait(u)

            async def worker():
                nonlocal total
                page = await ctx.new_page()
                errors = []
                page.on('pageerror', lambda e: errors.append(f'erreur JS {str(e)[:160]}'))
                page.on('console', lambda m: errors.append(m.text[:200]) if m.type == 'error' and
                        ('Content Security Policy' in m.text or 'violates' in m.text) else None)
                while not queue.empty():
                    u = queue.get_nowait()
                    errors.clear()
                    resp = await page.goto(BASE + u, wait_until='load', timeout=60000)
                    await page.evaluate('document.fonts.ready.then(() => 1)')
                    await page.wait_for_timeout(150)
                    r = await page.evaluate(PROBE)
                    fam = set(await page.evaluate(FONTS))
                    total += 1
                    tag = f'{width}px {u}'
                    if resp.status not in (200,):
                        problems.append(f'{tag} : statut {resp.status}')
                    if r['overflow']:
                        problems.append(f'{tag} : page large de {r["overflow"]}px')
                    problems.extend(f'{tag} : {x}' for x in r['out'])
                    if r['header']:
                        problems.append(f'{tag} : en-tête {r["header"]}')
                    need = {'DM Sans'} if LANG(u) in ('zh', 'ko', 'ar', 'ru') else {'DM Sans', 'Cormorant Garamond'}
                    if LANG(u) not in ('zh', 'ko', 'ar') and not (need & fam):
                        problems.append(f'{tag} : polices du site non chargées ({sorted(fam)})')
                    problems.extend(f'{tag} : {x}' for x in errors)
                await page.close()
            await asyncio.gather(*[worker() for _ in range(4)])
            await ctx.close()
        await browser.close()
    kinds = {}
    for x in problems:
        kinds.setdefault(re.sub(r'^\d+px \S+ : ', '', x)[:60], []).append(x)
    for k, v in sorted(kinds.items(), key=lambda kv: -len(kv[1]))[:30]:
        print(f'  ÉCHEC ×{len(v)} {v[0]}')
    open(os.path.join(os.path.dirname(OUT), 'visual-problems.txt'), 'w', encoding='utf-8').write('\n'.join(sorted(problems)))
    print(f'{total} affichages contrôlés ({len(urls)} pages) — {len(problems)} problème(s)')
    sys.exit(1 if problems else 0)


asyncio.run(main())
