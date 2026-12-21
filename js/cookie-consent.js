/* Le Grand Alcazar — v8 §8 : bandeau de consentement cookies + gestionnaire de préférences.
   Fichier unique, identique sur toutes les pages/langues (les chaînes des 9 langues sont
   injectées ci-dessous par build.py au moment du build, à partir de cookies_data.py) — la
   langue active est déterminée côté client via l'attribut lang de <html>.

   Catégories : necessary (toujours activée, non désactivable), maps, statistics,
   advertising. Consentement stocké 6 mois dans localStorage (clé lga_consent_v1). Aucun
   consentement implicite par poursuite de navigation : le bandeau reste affiché tant qu'aucun
   choix n'a été fait. Le retrait du consentement déclenche l'événement lga:consent-change et
   supprime les cookies/stockage associés aux catégories refusées, lorsque cela est possible.

   Google Consent Mode v2 (mode Basic, cahier §8.3) : valeurs par défaut toutes refusées,
   préparées ici (dataLayer/gtag stub) pour une future activation de Google Analytics/Ads —
   aucun identifiant GA4/Ads n'est chargé ni inventé. Meta Pixel (cahier §8.4) : aucun Pixel ID
   n'est chargé ni inventé ; seul le mécanisme de déblocage conditionnel est préparé via
   window.LGA_consent.isGranted() et l'attribut data-consent-category sur les balises <script
   type="text/plain"> destinées à être activées une fois les outils réellement configurés. */
(function(){
'use strict';
var I18N = {"fr": {"title": "Votre vie privée, notre attention.", "text1": "Nous utilisons des cookies nécessaires au fonctionnement de notre site. Avec votre accord, nous utilisons également des cookies pour mesurer notre audience et améliorer nos communications publicitaires. Avec votre accord, nous affichons aussi Google Maps sur la page Contact.", "text2": "Vous restez libre de choisir vos préférences à tout moment.", "accept": "Tout accepter", "reject": "Tout refuser", "customize": "Personnaliser mes choix", "catNecessary": "Strictement nécessaires", "catNecessaryDesc": "Toujours actifs — indispensables au fonctionnement du site (réservation, formulaires, mémorisation de vos choix).", "catPreferences": "Google Maps", "catPreferencesDesc": "Afficher la carte interactive de Google Maps sur la page Contact. Google reçoit votre adresse IP et peut déposer des cookies. Sans votre accord, un plan local reste visible.", "catStatistics": "Statistiques", "catStatisticsDesc": "Mesure d'audience (Google Analytics 4 prévu). Pas encore configuré ni actif.", "catAdvertising": "Publicité", "catAdvertisingDesc": "Mesure et personnalisation publicitaires (Google Ads, Meta Pixel prévus). Pas encore configuré ni actif.", "managerTitle": "Gérer mes cookies", "alwaysOn": "Toujours actif", "save": "Enregistrer mes choix", "close": "Fermer", "policyLink": "Consulter la politique de cookies"}, "en": {"title": "Your privacy, our attention.", "text1": "We use cookies necessary for our site to function. With your agreement, we also use cookies to measure our audience and improve our advertising communications. With your consent, we also display Google Maps on the Contact page.", "text2": "You remain free to choose your preferences at any time.", "accept": "Accept all", "reject": "Reject all", "customize": "Customise my choices", "catNecessary": "Strictly necessary", "catNecessaryDesc": "Always active — essential for the site to function (booking, forms, remembering your choices).", "catPreferences": "Google Maps", "catPreferencesDesc": "Show the interactive Google Maps map on the Contact page. Google receives your IP address and may set cookies. Without consent, a locally hosted map remains visible.", "catStatistics": "Statistics", "catStatisticsDesc": "Audience measurement (Google Analytics 4 planned). Not yet configured or active.", "catAdvertising": "Advertising", "catAdvertisingDesc": "Advertising measurement and personalisation (Google Ads, Meta Pixel planned). Not yet configured or active.", "managerTitle": "Manage my cookies", "alwaysOn": "Always active", "save": "Save my choices", "close": "Close", "policyLink": "View the cookie policy"}, "es": {"title": "Su privacidad, nuestra atención.", "text1": "Utilizamos cookies necesarias para el funcionamiento de nuestro sitio. Con su acuerdo, también utilizamos cookies para medir nuestra audiencia y mejorar nuestras comunicaciones publicitarias. Con tu permiso, también mostramos Google Maps en la página de contacto.", "text2": "Usted sigue siendo libre de elegir sus preferencias en cualquier momento.", "accept": "Aceptar todo", "reject": "Rechazar todo", "customize": "Personalizar mis opciones", "catNecessary": "Estrictamente necesarias", "catNecessaryDesc": "Siempre activas — indispensables para el funcionamiento del sitio (reserva, formularios, memorización de sus elecciones).", "catPreferences": "Google Maps", "catPreferencesDesc": "Mostrar Google Maps en la página de contacto. Google recibe tu dirección IP y puede instalar cookies. Sin tu permiso se muestra un plano local.", "catStatistics": "Estadísticas", "catStatisticsDesc": "Medición de audiencia (Google Analytics 4 previsto). Aún no configurado ni activo.", "catAdvertising": "Publicidad", "catAdvertisingDesc": "Medición y personalización publicitarias (Google Ads, Meta Pixel previstos). Aún no configurado ni activo.", "managerTitle": "Gestionar mis cookies", "alwaysOn": "Siempre activas", "save": "Guardar mis opciones", "close": "Cerrar", "policyLink": "Consultar la política de cookies"}, "it": {"title": "La vostra privacy, la nostra attenzione.", "text1": "Utilizziamo cookie necessari al funzionamento del nostro sito. Con il vostro accordo, utilizziamo anche cookie per misurare la nostra audience e migliorare le nostre comunicazioni pubblicitarie. Con il tuo consenso mostriamo anche Google Maps nella pagina Contatti.", "text2": "Siete liberi di scegliere le vostre preferenze in qualsiasi momento.", "accept": "Accetta tutto", "reject": "Rifiuta tutto", "customize": "Personalizza le mie scelte", "catNecessary": "Strettamente necessari", "catNecessaryDesc": "Sempre attivi — indispensabili al funzionamento del sito (prenotazione, moduli, memorizzazione delle scelte).", "catPreferences": "Google Maps", "catPreferencesDesc": "Mostrare Google Maps nella pagina Contatti. Google riceve il tuo indirizzo IP e può impostare cookie. Senza consenso resta visibile una mappa locale.", "catStatistics": "Statistiche", "catStatisticsDesc": "Misurazione dell'audience (Google Analytics 4 previsto). Non ancora configurato né attivo.", "catAdvertising": "Pubblicità", "catAdvertisingDesc": "Misurazione e personalizzazione pubblicitaria (Google Ads, Meta Pixel previsti). Non ancora configurato né attivo.", "managerTitle": "Gestisci i miei cookie", "alwaysOn": "Sempre attivo", "save": "Salva le mie scelte", "close": "Chiudi", "policyLink": "Consultare la politica sui cookie"}, "de": {"title": "Ihre Privatsphäre, unsere Aufmerksamkeit.", "text1": "Wir verwenden Cookies, die für den Betrieb unserer Website erforderlich sind. Mit Ihrer Zustimmung verwenden wir außerdem Cookies, um unsere Reichweite zu messen und unsere Werbekommunikation zu verbessern. Mit Ihrer Zustimmung zeigen wir auf der Kontaktseite auch Google Maps an.", "text2": "Sie können Ihre Einstellungen jederzeit frei wählen.", "accept": "Alle akzeptieren", "reject": "Alle ablehnen", "customize": "Meine Auswahl anpassen", "catNecessary": "Unbedingt erforderlich", "catNecessaryDesc": "Immer aktiv — für den Betrieb der Website unerlässlich (Buchung, Formulare, Speicherung Ihrer Entscheidungen).", "catPreferences": "Google Maps", "catPreferencesDesc": "Google Maps auf der Kontaktseite anzeigen. Google erhält Ihre IP-Adresse und kann Cookies setzen. Ohne Zustimmung bleibt ein lokal gespeicherter Stadtplan sichtbar.", "catStatistics": "Statistiken", "catStatisticsDesc": "Reichweitenmessung (Google Analytics 4 geplant). Noch nicht konfiguriert oder aktiv.", "catAdvertising": "Werbung", "catAdvertisingDesc": "Werbemessung und -personalisierung (Google Ads, Meta Pixel geplant). Noch nicht konfiguriert oder aktiv.", "managerTitle": "Meine Cookies verwalten", "alwaysOn": "Immer aktiv", "save": "Meine Auswahl speichern", "close": "Schließen", "policyLink": "Cookie-Richtlinie ansehen"}, "ar": {"title": "خصوصيتكم تحظى باهتمامنا.", "text1": "نستخدم ملفات تعريف ارتباط ضرورية لتشغيل موقعنا. وبموافقتكم، نستخدم أيضًا ملفات تعريف ارتباط لقياس جمهورنا وتحسين اتصالاتنا الإعلانية. بموافقتك نعرض أيضًا خرائط Google على صفحة الاتصال.", "text2": "تظلون أحرارًا في اختيار تفضيلاتكم في أي وقت.", "accept": "قبول الكل", "reject": "رفض الكل", "customize": "تخصيص خياراتي", "catNecessary": "ضرورية للغاية", "catNecessaryDesc": "نشطة دائمًا — لا غنى عنها لتشغيل الموقع (الحجز، الاستمارات، حفظ خياراتكم).", "catPreferences": "Google Maps", "catPreferencesDesc": "عرض خريطة Google التفاعلية في صفحة الاتصال. تتلقى Google عنوان IP الخاص بك وقد تضع ملفات تعريف الارتباط. من دون موافقتك، تبقى خريطة محلية ظاهرة.", "catStatistics": "الإحصاءات", "catStatisticsDesc": "قياس الجمهور (Google Analytics 4 مُزمَع). غير مُهيَّأ ولا نشط حتى تاريخه.", "catAdvertising": "الإعلانات", "catAdvertisingDesc": "قياس وتخصيص الإعلانات (Google Ads وMeta Pixel مُزمَعان). غير مُهيَّأين ولا نشطين حتى تاريخه.", "managerTitle": "إدارة ملفات تعريف الارتباط الخاصة بي", "alwaysOn": "نشط دائمًا", "save": "حفظ خياراتي", "close": "إغلاق", "policyLink": "الاطلاع على سياسة ملفات تعريف الارتباط"}, "zh": {"title": "您的隐私，我们的关注。", "text1": "我们使用网站运行所必需的Cookie。在您同意的情况下，我们还会使用Cookie来衡量受众情况并改善我们的广告传播效果。 经您同意，我们也会在联系页面显示 Google 地图。", "text2": "您随时可以自由选择您的偏好设置。", "accept": "全部接受", "reject": "全部拒绝", "customize": "自定义我的选择", "catNecessary": "严格必要", "catNecessaryDesc": "始终启用 — 网站运行（预订、表单、记住您的选择）所必需。", "catPreferences": "Google Maps", "catPreferencesDesc": "在联系页面显示 Google 地图。Google 会收到您的 IP 地址，并可能设置 Cookie。未经同意，仅显示本站托管的静态地图。", "catStatistics": "统计分析", "catStatisticsDesc": "受众统计分析（计划接入Google Analytics 4）。目前尚未配置或启用。", "catAdvertising": "广告", "catAdvertisingDesc": "广告效果评估与个性化投放（计划接入Google Ads、Meta Pixel）。目前尚未配置或启用。", "managerTitle": "管理我的Cookie", "alwaysOn": "始终启用", "save": "保存我的选择", "close": "关闭", "policyLink": "查看Cookie政策"}, "ko": {"title": "고객님의 프라이버시, 저희의 관심사입니다.", "text1": "저희는 웹사이트 운영에 필요한 쿠키를 사용합니다. 고객님의 동의하에 방문자 통계 측정 및 광고 커뮤니케이션 개선을 위한 쿠키도 사용합니다. 동의하시면 연락처 페이지에 Google 지도도 표시됩니다.", "text2": "언제든지 자유롭게 환경설정을 선택하실 수 있습니다.", "accept": "모두 수락", "reject": "모두 거부", "customize": "선택 사항 맞춤 설정", "catNecessary": "엄격히 필요함", "catNecessaryDesc": "항상 활성화됨 — 예약, 양식, 선택 사항 기억 등 사이트 운영에 필수적입니다.", "catPreferences": "Google Maps", "catPreferencesDesc": "연락처 페이지에 Google 지도를 표시합니다. Google은 IP 주소를 수신하고 쿠키를 설정할 수 있습니다. 동의하지 않으면 자체 서버에 저장된 지도가 표시됩니다.", "catStatistics": "통계", "catStatisticsDesc": "방문자 통계 측정(Google Analytics 4 도입 예정). 아직 구성되거나 작동하지 않습니다.", "catAdvertising": "광고", "catAdvertisingDesc": "광고 측정 및 맞춤화(Google Ads, Meta Pixel 도입 예정). 아직 구성되거나 작동하지 않습니다.", "managerTitle": "쿠키 관리", "alwaysOn": "항상 활성화됨", "save": "선택 사항 저장", "close": "닫기", "policyLink": "쿠키 정책 보기"}, "ru": {"title": "Ваша конфиденциальность — наше внимание.", "text1": "Мы используем файлы cookie, необходимые для работы нашего сайта. С вашего согласия мы также используем файлы cookie для измерения нашей аудитории и улучшения наших рекламных коммуникаций. С вашего согласия на странице контактов также отображаются Google Карты.", "text2": "Вы в любой момент можете свободно выбрать свои настройки.", "accept": "Принять всё", "reject": "Отклонить всё", "customize": "Настроить мой выбор", "catNecessary": "Строго необходимые", "catNecessaryDesc": "Всегда активны — необходимы для работы сайта (бронирование, формы, запоминание вашего выбора).", "catPreferences": "Google Maps", "catPreferencesDesc": "Показывать Google Карты на странице контактов. Google получает ваш IP-адрес и может устанавливать файлы cookie. Без согласия отображается статичная карта с нашего сайта.", "catStatistics": "Статистика", "catStatisticsDesc": "Измерение посещаемости (планируется Google Analytics 4). Пока не настроено и не активно.", "catAdvertising": "Реклама", "catAdvertisingDesc": "Измерение и персонализация рекламы (планируются Google Ads, Meta Pixel). Пока не настроено и не активно.", "managerTitle": "Управление моими файлами cookie", "alwaysOn": "Всегда активно", "save": "Сохранить мой выбор", "close": "Закрыть", "policyLink": "Ознакомиться с политикой cookie"}};
var STORE_KEY = 'lga_consent_v1';
var SIX_MONTHS_MS = 1000 * 60 * 60 * 24 * 182;
var D = document, H = D.documentElement;
var lang = (H.getAttribute('lang') || 'fr').toLowerCase();
var STR = I18N[lang] || I18N.fr;

/* --- Google Consent Mode v2 : mode Basic, préparation uniquement (cahier §8.3) --- */
window.dataLayer = window.dataLayer || [];
function gtag(){ window.dataLayer.push(arguments); }
window.gtag = window.gtag || gtag;
gtag('consent', 'default', {
  'analytics_storage': 'denied',
  'ad_storage': 'denied',
  'ad_user_data': 'denied',
  'ad_personalization': 'denied',
  'wait_for_update': 500
});

/* --- Google Analytics 4 : chargement conditionnel (aucun identifiant inventé) ---
   Le repère de remplacement ci-dessous est remplacé au build par l'identifiant de mesure (variable LGA_GA4_ID) ; vide = aucun outil, aucune requête.
   Le script Google n'est jamais chargé avant le consentement « statistiques », jamais sur un autre hôte que le site officiel
   (la préproduction ne mesure donc rien, même si le visiteur accepte), et la collecte est coupée au retrait du consentement. */
var GA4_ID = '';
var PROD_HOSTS = ['www.legrandalcazar.com', 'legrandalcazar.com'];
function ga4Allowed(){ return /^G-[A-Z0-9]{6,14}$/.test(GA4_ID) && PROD_HOSTS.indexOf(location.hostname) > -1; }
window.LGA_ga4 = { enabled: ga4Allowed(), loaded: false };
function loadGA4(){
  if (!ga4Allowed() || window.LGA_ga4.loaded) return;
  window.LGA_ga4.loaded = true;
  window['ga-disable-' + GA4_ID] = false;
  var s = D.createElement('script'); s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA4_ID);
  D.head.appendChild(s);
  gtag('js', new Date());
  gtag('config', GA4_ID, { allow_google_signals: false, allow_ad_personalization_signals: false, language_site: lang });
}
function stopGA4(){ if (/^G-[A-Z0-9]{6,14}$/.test(GA4_ID)) window['ga-disable-' + GA4_ID] = true; }

function readConsent(){
  try{
    var raw = localStorage.getItem(STORE_KEY);
    if (!raw) return null;
    var v = JSON.parse(raw);
    if (!v || !v.ts || (Date.now() - v.ts) > SIX_MONTHS_MS) return null;
    return v;
  }catch(e){ return null; }
}
function writeConsent(cats){
  var v = { ts: Date.now(), categories: cats };
  try{ localStorage.setItem(STORE_KEY, JSON.stringify(v)); }catch(e){}
  return v;
}
function applyConsent(cats){
  gtag('consent', 'update', {
    'analytics_storage': cats.statistics ? 'granted' : 'denied',
    'ad_storage': cats.advertising ? 'granted' : 'denied',
    'ad_user_data': cats.advertising ? 'granted' : 'denied',
    'ad_personalization': cats.advertising ? 'granted' : 'denied'
  });
  if (cats.statistics) loadGA4(); else stopGA4();
  /* mécanisme générique de déblocage : <script type="text/plain"
     data-consent-category="statistics" data-src="..."> n'est activé que si la catégorie
     correspondante est accordée. Préparé pour une future intégration GA4/Google Ads/Meta
     Pixel — aucune balise de ce type n'existe encore dans le site tant que ces outils ne sont
     pas réellement configurés (cahier §8.3/§8.4 : ne rien inventer). */
  var pending = D.querySelectorAll('script[type="text/plain"][data-consent-category]');
  for (var i = 0; i < pending.length; i++){
    var el = pending[i], cat = el.getAttribute('data-consent-category');
    if (cats[cat]){
      var s = D.createElement('script');
      if (el.getAttribute('data-src')) s.src = el.getAttribute('data-src');
      else s.textContent = el.textContent;
      el.parentNode.replaceChild(s, el);
    }
  }
  if (!cats.statistics || !cats.advertising){
    /* suppression des cookies de mesure/publicité accessibles, lorsque cela est possible —
       aucun cookie de ce type n'est actuellement déposé (outils non activés), ceci couvre une
       future activation. */
    document.cookie.split(';').forEach(function(c){
      var name = c.split('=')[0].trim();
      if (/^(_ga|_gid|_gcl|_fbp|_fbc)/.test(name)){
        D.cookie = name + '=; Max-Age=0; path=/';
      }
    });
  }
  window.LGA_consent = {
    categories: cats,
    isGranted: function(cat){ return cat === 'necessary' || !!cats[cat]; }
  };
  D.dispatchEvent(new CustomEvent('lga:consent-change', { detail: cats }));
}

var CATS = ['maps', 'statistics', 'advertising'];

function el(tag, attrs, html){
  var e = D.createElement(tag);
  if (attrs) for (var k in attrs) e.setAttribute(k, attrs[k]);
  if (html != null) e.innerHTML = html;
  return e;
}

function buildCategoryRow(id, label, desc, checked, locked){
  var row = el('div', { 'class': 'ck-cat' });
  var top = el('div', { 'class': 'ck-cat-top' });
  var lbl = el('label', { 'class': 'ck-switch' });
  var input = el('input', { type: 'checkbox', 'data-cat': id, id: 'ck-' + id,
    'aria-labelledby': 'ck-' + id + '-label', 'aria-describedby': 'ck-' + id + '-desc' });
  input.checked = checked;
  if (locked){ input.disabled = true; }
  lbl.appendChild(input);
  lbl.appendChild(el('span', { 'class': 'ck-switch-track' }));
  top.appendChild(el('p', { 'class': 'ck-cat-label', id: 'ck-' + id + '-label' }, label + (locked ? ' <span class="ck-always">— ' + STR.alwaysOn + '</span>' : '')));
  top.appendChild(lbl);
  row.appendChild(top);
  row.appendChild(el('p', { 'class': 'ck-cat-desc', id: 'ck-' + id + '-desc' }, desc));
  return row;
}

var banner, manager, backdrop, opener;

function currentCatsFromManager(){
  var cats = { necessary: true };
  CATS.forEach(function(c){
    var input = manager.querySelector('input[data-cat="' + c + '"]');
    cats[c] = !!(input && input.checked);
  });
  return cats;
}

function closeAll(){
  if (banner) banner.classList.remove('show');
  if (manager) manager.classList.remove('show');
  if (backdrop) backdrop.classList.remove('show');
}

/* Ferme le gestionnaire et rend le focus à l'élément qui l'a ouvert. */
function closeManager(){
  var back = opener; opener = null;
  /* fermer sans choisir n'enregistre rien : tant qu'aucun choix n'existe, le bandeau revient */
  closeAll();
  if (!readConsent()) banner.classList.add('show');
  if (back && back.focus && D.contains(back)) back.focus();
}

function openManager(e){
  opener = (e && e.currentTarget) || D.activeElement;
  banner.classList.remove('show');
  var saved = readConsent();
  var cats = (saved && saved.categories) || { necessary: true, maps: false, statistics: false, advertising: false };
  CATS.forEach(function(c){
    var input = manager.querySelector('input[data-cat="' + c + '"]');
    if (input) input.checked = !!cats[c];
  });
  manager.classList.add('show');
  backdrop.classList.add('show');
  manager.querySelector('.ck-close').focus();
}

/* Clavier : Échap ferme, Tab reste dans la fenêtre tant qu'elle est ouverte. */
function onKeys(e){
  if (!manager.classList.contains('show')) return;
  if (e.key === 'Escape'){ e.preventDefault(); closeManager(); return; }
  if (e.key !== 'Tab') return;
  var f = manager.querySelectorAll('button, a[href], input:not([disabled])');
  var first = f[0], last = f[f.length - 1];
  if (!manager.contains(D.activeElement)){ e.preventDefault(); first.focus(); }
  else if (e.shiftKey && D.activeElement === first){ e.preventDefault(); last.focus(); }
  else if (!e.shiftKey && D.activeElement === last){ e.preventDefault(); first.focus(); }
}

function buildUI(){
  backdrop = el('div', { 'class': 'ck-backdrop', 'data-ck-backdrop': '' });
  D.body.appendChild(backdrop);

  banner = el('div', { 'class': 'ck-banner', role: 'region', 'aria-label': STR.title });
  banner.innerHTML =
    '<div class="ck-banner-in">' +
      '<p class="ck-title">' + STR.title + '</p>' +
      '<p class="ck-text">' + STR.text1 + ' ' + STR.text2 + '</p>' +
      '<div class="ck-actions">' +
        '<button type="button" class="btn ghost ck-reject">' + STR.reject + '</button>' +
        '<button type="button" class="link ck-customize">' + STR.customize + '</button>' +
        '<button type="button" class="btn ck-accept">' + STR.accept + '</button>' +
      '</div>' +
    '</div>';
  /* placé juste après le lien d'évitement : atteint dès les premières tabulations */
  var skip = D.querySelector('.skip');
  D.body.insertBefore(banner, skip ? skip.nextSibling : D.body.firstChild);

  manager = el('div', { 'class': 'ck-manager', role: 'dialog', 'aria-modal': 'true', 'aria-label': STR.managerTitle });
  var head = el('div', { 'class': 'ck-manager-head' });
  head.appendChild(el('p', { 'class': 'ck-title' }, STR.managerTitle));
  var closeBtn = el('button', { type: 'button', 'class': 'ck-close', 'aria-label': STR.close }, '&times;');
  head.appendChild(closeBtn);
  manager.appendChild(head);
  var body = el('div', { 'class': 'ck-manager-body' });
  body.appendChild(buildCategoryRow('necessary', STR.catNecessary, STR.catNecessaryDesc, true, true));
  body.appendChild(buildCategoryRow('maps', STR.catPreferences, STR.catPreferencesDesc, false, false));
  body.appendChild(buildCategoryRow('statistics', STR.catStatistics, STR.catStatisticsDesc, false, false));
  body.appendChild(buildCategoryRow('advertising', STR.catAdvertising, STR.catAdvertisingDesc, false, false));
  manager.appendChild(body);
  var foot = el('div', { 'class': 'ck-manager-foot' });
  /* le lien de la politique de cookies déjà présent dans le footer (rangée ftr-legal) porte
     le bon chemin absolu, y compris le préfixe de base en préview (réécrit par
     tools/prev.py) : on le réutilise tel quel plutôt que de reconstruire un chemin qui
     serait faux en préview. */
  var existingCookiesLink = D.querySelector('.ftr-legal a[href*="politique-de-cookies"]');
  var policyHref = existingCookiesLink ? existingCookiesLink.getAttribute('href') : '/politique-de-cookies';
  foot.appendChild(el('a', { 'class': 'link', href: policyHref }, STR.policyLink));
  var saveBtn = el('button', { type: 'button', 'class': 'btn ck-save' }, STR.save);
  foot.appendChild(saveBtn);
  manager.appendChild(foot);
  D.body.appendChild(manager);

  banner.querySelector('.ck-accept').addEventListener('click', function(){
    var cats = { necessary: true, maps: true, statistics: true, advertising: true };
    writeConsent(cats); applyConsent(cats); closeAll();
  });
  banner.querySelector('.ck-reject').addEventListener('click', function(){
    var cats = { necessary: true, maps: false, statistics: false, advertising: false };
    writeConsent(cats); applyConsent(cats); closeAll();
  });
  banner.querySelector('.ck-customize').addEventListener('click', openManager);
  closeBtn.addEventListener('click', closeManager);
  backdrop.addEventListener('click', closeManager);
  saveBtn.addEventListener('click', function(){
    var cats = currentCatsFromManager();
    writeConsent(cats); applyConsent(cats); closeManager();
  });
  D.addEventListener('keydown', onKeys);

  var manageTrigger = D.querySelectorAll('[data-cookie-manage]');
  for (var i = 0; i < manageTrigger.length; i++){
    manageTrigger[i].addEventListener('click', openManager);
  }
}

function init(){
  buildUI();
  var saved = readConsent();
  if (saved){
    applyConsent(saved.categories);
  } else {
    banner.classList.add('show');
  }
}

if (D.readyState === 'loading'){
  D.addEventListener('DOMContentLoaded', init);
} else {
  init();
}
})();
