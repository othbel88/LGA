(() => {
  'use strict';
  const box = document.querySelector('dialog.service-choice');
  if (!box || typeof box.showModal !== 'function') return;
  const ui = box.dataset;
  const chat = box.querySelector('[data-channel="chat"]');
  const form = box.querySelector('[data-channel="form"]');
  const title = box.querySelector('#choice-title');
  const name = box.querySelector('#choice-name');
  const text = el => el ? el.textContent.trim() : '';
  const contact = (category, message) => {
    const url = new URL(ui.contact, location.href);
    url.searchParams.set('cat', category);
    url.searchParams.set('msg', message);
    url.hash = 'contact-form';
    return url.href;
  };
  const whatsapp = msg => ui.chat + '?text=' + encodeURIComponent(msg);
  let calendar = null;
  let bypass = null;

  function bind(button, details) {
    button.setAttribute('aria-haspopup', 'dialog');
    button.addEventListener('click', e => {
      if (button === bypass || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
      const request = details();
      title.textContent = text(button);
      name.textContent = request.name || '';
      name.hidden = !name.textContent || name.textContent === title.textContent;
      chat.href = request.chat;
      form.href = request.form;
      calendar = request.calendar || null;
      box.showModal();
      e.preventDefault();
      e.stopPropagation();
    });
  }
  box.querySelector('.choice-close').onclick = () => box.close();
  box.addEventListener('click', e => { if (e.target === box) box.close(); });
  chat.addEventListener('click', () => box.close());
  form.addEventListener('click', e => {
    const button = calendar;
    box.close();
    if (!button || e.ctrlKey || e.metaKey || e.shiftKey) return;
    // Pass the original service, prices and time slots to the existing booking form.
    e.preventDefault();
    bypass = button;
    try { button.click(); } finally { bypass = null; }
  });

  const all = (selector, fn) => document.querySelectorAll('main ' + selector).forEach(fn);
  all('button.bk', b => {
    const data = b.dataset;
    if (data.cat === 'experiences') b.textContent = data.id.startsWith('atelier-') ? ui.workshop : ui.visit;
    if (data.cat === 'restaurant') b.textContent = ui.table;
    bind(b, () => {
      const msg = ui.request + '\n' + data.s;
      return {name:data.s, chat:whatsapp(msg), form:contact(data.cat,msg), calendar:b};
    });
  });
  all('.offer-cta, main .resto-cta', group => {
    const link = group.querySelector('a.hot');
    const fallback = group.querySelector('a.ghost');
    if (!link || !fallback) return;
    const card = group.closest('.offer-card');
    link.textContent = text(fallback);
    fallback.hidden = true;
    bind(link, () => ({name:card && text(card.querySelector('h2')), chat:link.href, form:fallback.href}));
  });
  all('.activity-action a, main .transfer-quote a, main .wb-massage a[href*="cat=bien-etre"]', link => {
    bind(link, () => {
      const url = new URL(link.href);
      const label = text(link.closest('.exp-card,.transfer-quote,.wb-massage').querySelector('h2,h3'));
      const msg = url.searchParams.get('msg') || ui.request + '\n' + text(link);
      if (!url.searchParams.has('msg')) url.searchParams.set('msg', msg);
      return {name:label, chat:whatsapp(msg), form:url.href};
    });
  });
  all('a.btn[href^="https://wa.me/"]', link => {
    const card = link.closest('.menu-card,.wb-hammam,.wb-beauty,.desert-cta-wrap,.exp-sec');
    if (!card || link.closest('.transfer-quote,.offer-cta,.resto-cta')) return;
    const menu = card.matches('.menu-card');
    const desert = card.matches('.desert-cta-wrap');
    const transfer = card.matches('.exp-sec');
    const category = menu ? 'restaurant' : desert ? 'experiences' : transfer ? 'transfert' : 'bien-etre';
    if (menu) link.setAttribute('aria-label', text(link)+' — '+text(card.querySelector('h3')));
    bind(link, () => {
      // Read at click time because dunes.js updates both direction and group size.
      const message = new URL(link.href).searchParams.get('text');
      const label = desert ? text(document.querySelector('.desert-dir-select input:checked + label'))
        : transfer ? '' : text(card.querySelector('h2,h3'));
      return {name:label, chat:link.href, form:contact(category,message)};
    });
  });
})();
