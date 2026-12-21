(() => {
  const select = document.querySelector('.desert-travellers-select');
  const link = document.querySelector('.desert-cta-wrap a[data-date]');
  const rates = select.dataset.rates.split(',').map(Number);
  const url = new URL(link.href);
  const greeting = url.searchParams.get('text');
  const money = value => value.toLocaleString(document.documentElement.lang) + ' ' + select.dataset.currency;
  function update() {
    const n = Number(select.value);
    const rate = rates[Math.min(n, 4) - 2];
    document.querySelector('.desert-pp').textContent = money(rate);
    document.querySelector('.desert-total').textContent = money(rate * n);
    const direction = document.querySelector('.desert-dir-select input:checked + label').textContent;
    const travellers = document.querySelector('.desert-calc label').textContent;
    const total = document.querySelector('.desert-total').parentElement.textContent;
    url.searchParams.set('text', [greeting, direction, travellers + ' · ' + n, total, link.dataset.date + ' …'].join('\n'));
    link.href = url.href;
  }
  select.addEventListener('change', update);
  document.querySelector('.desert-dir-select').addEventListener('change', update);
  update();
})();
