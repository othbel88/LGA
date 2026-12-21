/* Le Grand Alcazar — v5 : interactions du site */
(function(){
 var D=document,H=D.documentElement;
 function q(s,r){return (r||D).querySelector(s)}
 function qa(s,r){return [].slice.call((r||D).querySelectorAll(s))}

 /* --- en-tête : transparent sur le bandeau d'accueil, plein ensuite ---
    v8 (dernières corrections) : les fiches chambre (p-room) ont un bandeau de titre
    (pagehead ph-c) sur fond ivoire, sans photo plein format derrière le header — donc
    pas de bascule dynamique au scroll ici : le header doit rester "solid" en permanence,
    tel que rendu côté serveur (cf. build_room_page, header(..., solid=True, ...)), sinon
    ce onScroll() initial (y=0 au chargement) retirait aussitôt la classe "solid" et
    rendait le logo/menu blancs illisibles sur fond clair. */
 var hdr=q('.hdr'),home=D.body.classList.contains('p-home'),room=D.body.classList.contains('p-room'),dyn=!room&&(home||!!q('.pagehead')),stick=q('.stick');
 function onScroll(){
  var y=window.pageYOffset||H.scrollTop;
  if(hdr&&dyn)hdr.classList.toggle('solid',y>40||H.classList.contains('menu-open'));
  if(stick)stick.classList.toggle('show',y>(home?window.innerHeight*.7:320));
 }
 window.addEventListener('scroll',onScroll,{passive:true});onScroll();


 /* --- logo : devient blanc quand il passe sur un fond foncé --- */
 var lgo=q('.hdr .logo'),dkT=0;
 function lum(c){var m=c.match(/[\d.]+/g);if(!m)return null;var a=m.length>3?+m[3]:1;if(a<.5)return null;return (.299*m[0]+.587*m[1]+.114*m[2])/255}
 /* luminance réelle d'une photo/vidéo au point (x,y) — corrige l'ancienne
    hypothèse « toute image = fond sombre », fausse dès qu'une photo claire
    (zellige blanc, mur ivoire...) passe sous l'en-tête : le logo/menu
    passaient alors en blanc sur un fond en réalité clair, donc invisibles. */
 var _lc=null;
 function imgLum(el,x,y){
  try{
   var r=el.getBoundingClientRect();
   var iw=el.tagName==='VIDEO'?el.videoWidth:el.naturalWidth,ih=el.tagName==='VIDEO'?el.videoHeight:el.naturalHeight;
   if(!iw||!ih||!r.width||!r.height)return null;
   var fit=getComputedStyle(el).objectFit||'fill',nx,ny;
   if(fit==='cover'||fit==='contain'){
    var sc=fit==='cover'?Math.max(r.width/iw,r.height/ih):Math.min(r.width/iw,r.height/ih);
    nx=(x-r.left-(r.width-iw*sc)/2)/sc;ny=(y-r.top-(r.height-ih*sc)/2)/sc;
   }else{nx=(x-r.left)/r.width*iw;ny=(y-r.top)/r.height*ih}
   nx=Math.max(0,Math.min(iw-1,nx));ny=Math.max(0,Math.min(ih-1,ny));
   if(!_lc){_lc=D.createElement('canvas');_lc.width=3;_lc.height=3}
   var ctx=_lc.getContext('2d',{willReadFrequently:true});
   ctx.clearRect(0,0,3,3);
   ctx.drawImage(el,nx-4,ny-4,8,8,0,0,3,3);
   var d=ctx.getImageData(0,0,3,3).data,sum=0,n=0;
   for(var i=0;i<d.length;i+=4){if(d[i+3]>10){sum+=(.299*d[i]+.587*d[i+1]+.114*d[i+2])/255;n++}}
   return n?sum/n:null;
  }catch(e){return null}
 }
 function darkAt(x,y){
  var els=D.elementsFromPoint(x,y);
  for(var i=0;i<els.length;i++){var e=els[i];if(e.closest('.hdr')||e.closest('.wa')||e.closest('.stick'))continue;
   for(;e&&e!==D.documentElement;e=e.parentElement){
    if(e.tagName==='IMG'||e.tagName==='VIDEO'){var il=imgLum(e,x,y);return il===null?true:il<.45}
    var cs=getComputedStyle(e),l=lum(cs.backgroundColor);
    if(l!==null)return l<.45;
    if(cs.backgroundImage!=='none')return true;
   }
   return false}
  return false}
 var nv=q('.nav'),lgb=q('.lang-b');
 /* v8 : l'en-tête « solid » a désormais un fond plein uniforme sur tous les
    formats (voir style.css), donc une seule bascule dk pour tout l'en-tête —
    on échantillonne large (logo + centre du menu + bouton langue) plutôt que
    le seul point du logo, pour refléter correctement un fond composite. */
 function logoTone(){dkT=0;if(!hdr)return;
  var pts=[],n=0;
  [[lgo,[.5]],[nv,[.12,.3,.5,.7,.88]],[lgb,[.5]]].forEach(function(t){
   if(!t[0]||!hdr.classList.contains('solid'))return;
   var r=t[0].getBoundingClientRect(),y=r.top+r.height/2;
   t[1].forEach(function(p){pts.push(darkAt(r.left+r.width*p,y));n++})
  });
  var dark=0;pts.forEach(function(d){if(d)dark++});
  hdr.classList.toggle('dk', n>0 && dark*2>n)}
 window.addEventListener('scroll',function(){if(!dkT)dkT=requestAnimationFrame(logoTone)},{passive:true});
 window.addEventListener('resize',logoTone);setTimeout(logoTone,300);

 /* --- menu mobile --- */
 var b=q('.burger');
 /* hauteur de la bannière de consentement : menu et fenêtre de réservation s'arrêtent au-dessus d'elle tant qu'elle est affichée */
 var ckT=null,modal=null;
 function ckSync(){var k=q('.ck-banner.show'),h=k&&k.getClientRects().length&&getComputedStyle(k).visibility!=='hidden'?k.offsetHeight:0;H.style.setProperty('--ckh',h+'px')}
 function ckUpdate(){if(H.classList.contains('menu-open')||(modal&&!modal.hidden)){ckSync();if(!ckT)ckT=setInterval(ckSync,250)}else{clearInterval(ckT);ckT=null;H.style.setProperty('--ckh','0px')}}
 function menu(open){H.classList.toggle('menu-open',open);if(b){b.setAttribute('aria-expanded',open)}onScroll();ckUpdate()}
 if(b)b.addEventListener('click',function(){menu(!H.classList.contains('menu-open'))});
 qa('.mnav a').forEach(function(a){a.addEventListener('click',function(){menu(false)})});

 /* --- sélecteur de langue --- */
 var lg=q('.lang');
 if(lg){var lb=q('.lang-b',lg);
  lb.addEventListener('click',function(e){e.stopPropagation();var o=lg.classList.toggle('open');lb.setAttribute('aria-expanded',o)});
  D.addEventListener('click',function(e){if(!lg.contains(e.target)){lg.classList.remove('open');lb.setAttribute('aria-expanded','false')}});
 }
 D.addEventListener('keydown',function(e){if(e.key!=='Escape')return;
  if(H.classList.contains('menu-open')){menu(false);if(b)b.focus()}
  if(lg&&lg.classList.contains('open')){lg.classList.remove('open');var t=q('.lang-b',lg);t.setAttribute('aria-expanded','false');t.focus()}});

 /* --- bandeau d'accueil : diaporama (la 1re image est déjà dans la page) ---
    chargement réellement paresseux : une seule image supplémentaire est
    créée à la fois, juste avant d'être montrée (jamais la liste entière
    d'un coup), et l'image précédente est retirée du DOM une fois le fondu
    terminé — pour ne pas alourdir le chargement initial de l'accueil. */
 var s=q('.hero-slides');
 var calm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 var lbD=D.getElementById('lb-data'),LB=lbD?JSON.parse(lbD.textContent):{pause:'Pause',play:'Play'};
 if(s){
  var stopped=calm,pb=D.createElement('button'),meta=q('.hero-meta');
  pb.type='button';pb.className='hero-pause';
  function paint(){pb.setAttribute('aria-label',stopped?LB.play:LB.pause);pb.textContent=stopped?'▶':'❚❚'}
  function run(){clearInterval(timer);if(!stopped&&urls.length>1)timer=setInterval(function(){go(slideIndex+1)},5500)}
  pb.onclick=function(){stopped=!stopped;paint();run()};paint();
  var dots=q('.hero-dots'),cur=qa('img',s)[0],urls=[],timer;
  let slideIndex=0;
  fetch(s.dataset.slides).then(function(r){return r.json()}).then(function(l){
   if(!l||!l.length)return;
   urls=l;
   if(dots){dots.innerHTML='';urls.forEach(function(){dots.appendChild(D.createElement('i'))});var d=qa('i',dots);if(d[0])d[0].classList.add('on')}
   if(urls.length>1&&meta)meta.appendChild(pb);
   run();
  }).catch(function(){});
  function go(n){
   if(!urls.length||!cur)return;
   var next=(n+urls.length)%urls.length;
   if(next===slideIndex)return;
   var im=new Image();im.alt='';im.decoding='async';
   im.onload=function(){
    s.appendChild(im);
    void im.offsetWidth; // force le rendu avant la transition d'opacité
    im.classList.add('on');
    var old=cur;
    old.classList.remove('on');
    setTimeout(function(){if(old.parentNode)old.parentNode.removeChild(old)},1900);
    cur=im;slideIndex=next;
    if(dots){var d=qa('i',dots);d.forEach(function(x){x.classList.remove('on')});void dots.offsetWidth;if(d[slideIndex])d[slideIndex].classList.add('on')}
   };
   var it=urls[next],o=typeof it==='string'?{s:it}:it;
   if(o.ss){im.sizes=s.getAttribute('data-sizes')||'100vw';im.srcset=o.ss}
   im.src=o.s; // onerror ignoré : le tour suivant retentera simplement
  }
  D.addEventListener('visibilitychange',function(){if(D.hidden){clearInterval(timer)}else run()});
 }

 /* --- vidéo de visite : le badge "lecture" couvre toute la zone, et
    disparaît dès que la vidéo démarre --- */
 qa('.vid').forEach(function(v){
  var vi=q('video',v);if(!vi)return;
  v.addEventListener('click',function(e){if(e.target===vi)return;vi.play()});
  ['play','playing'].forEach(function(ev){vi.addEventListener(ev,function(){v.classList.add('playing')})});
  ['pause','ended'].forEach(function(ev){vi.addEventListener(ev,function(){v.classList.remove('playing')})});
 });

 /* --- rail des suites --- */
 qa('.rail-wrap').forEach(function(w){
  var r=q('.rail',w),p=q('.rp',w),n=q('.rn',w);if(!r)return;
  var step=function(){var c=q('.card',r);return c?c.getBoundingClientRect().width+22:300};
  var rtl=getComputedStyle(r).direction==='rtl';
  if(p)p.addEventListener('click',function(){r.scrollBy({left:(rtl?1:-1)*step(),behavior:calm?'auto':'smooth'})});
  if(n)n.addEventListener('click',function(){r.scrollBy({left:(rtl?-1:1)*step(),behavior:calm?'auto':'smooth'})});
 });

 /* --- apparition douce au scroll --- */
 var targets=qa('.rv');
 if(!home){qa('.page .txt, .page .pics, .collage a.gi, .bo, .grid3 a.gi, .resgal a.gi, .serv .list, .car, .cform, .coords, .map, .embeds iframe, .avis-pics>*').forEach(function(e,i){if(!e.classList.contains('rv')){e.classList.add('rv');e.style.setProperty('--d',((i%4)*70)+'ms');targets.push(e)}})}
 if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.06});
  targets.forEach(function(e){io.observe(e)});
 }else targets.forEach(function(e){e.classList.add('in')});

 /* --- événements marketing préparés (dataLayer), sans outil actif ---
    Identification par destination du lien ou identifiant stable, jamais par le texte traduit.
    Aucune donnée personnelle. Un clic vers le moteur de réservation n'est pas une réservation ;
    les événements *_request ne sont émis qu'après une réponse réussie du serveur. */
 function track(name,params){window.dataLayer=window.dataLayer||[];window.dataLayer.push(Object.assign({event:name},params||{}));if(window.LGA_ga4&&window.LGA_ga4.enabled&&window.gtag)window.gtag('event',name,params||{})}
 if(room){var rm=location.pathname.match(/suites-chambres-1\/(.+?)\/?$/);track('room_view',{room_id:rm?rm[1].replace(/\//g,'-'):null})}
 var CT={'p-offres':'offers_privileges','p-restaurant':'restaurant','p-bienetre':'wellbeing','p-experiences':'experiences','p-contact':'contact'};
 for(let pageClass in CT){if(D.body.classList.contains(pageClass)){track('content_view',{content_type:CT[pageClass]});break}}
 D.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href');
  if(/hotelrunner\.com/.test(h)){if(!a.closest('#av-modal'))track('hotelrunner_click')}
  else if(/^https:\/\/(wa\.me|api\.whatsapp\.com)\//.test(h))track('whatsapp_click');
  else if(/^tel:/.test(h))track('phone_click');
  else if(/^mailto:/.test(h))track('email_click');
 },true);
 var EV={reservation:'booking_request',restaurant:'restaurant_request','bien-etre':'wellbeing_request',experiences:'experience_request',transfert:'transfer_request',offre:'quote_request'};
 function sent(cat,item){track(EV[cat]||'contact_request',{category:cat,item:item||null})}
 D.addEventListener('lga:request-sent',function(e){sent(e.detail.category,e.detail.item)});
 /* inscription confirmée : uniquement au retour du lien de double confirmation (adresse de redirection Brevo) */
 if(/[?&]newsletter=confirmed(&|$)/.test(location.search)){
  track('newsletter_confirmed');
  try{var u=new URL(location.href);u.searchParams.delete('newsletter');history.replaceState(null,'',u.pathname+u.search+u.hash)}catch(e){}
 }

 /* --- formulaire de contact --- */
 var EMAIL='contact@legrandalcazar.com',MAILRE=/^[^\s@]+@[^\s@]+\.[^\s@]+$/;
 var cf=q('form.cform');
 if(cf){
  var busy=false,cat=cf.elements.categorie,st=q('.form-status',cf),btn=q('button[type=submit]',cf),fb=q('.mailto-fb',cf),label=btn.textContent;if(/^recette\./i.test(location.hostname)&&fb){fb.remove();fb=document.createElement('a');fb.hidden=true}
  var DATED=['reservation','restaurant','bien-etre','experiences','transfert','offre','tarif'];
  var STAY=['reservation','offre','tarif'],dIn=cf.elements.date,dOut=cf.elements.date_fin,dLabel=q('label[for="f-date"]',cf);
  var extra=['date','people'].map(function(n){return cf.elements[n].closest('.fld')}),outBox=dOut.closest('.fld');
  function toggle(){
   var on=DATED.indexOf(cat.value)>-1,stay=STAY.indexOf(cat.value)>-1;extra.forEach(function(x){x.hidden=!on});
   outBox.hidden=!stay;dLabel.textContent=stay?cf.dataset.dateIn:cf.dataset.date;
   if(!stay){var p=q('#e-date_fin',cf);p.hidden=true;dOut.removeAttribute('aria-invalid')}
  }
  cat.addEventListener('change',toggle);
  try{var qs=new URLSearchParams(location.search),c=qs.get('cat'),msg=qs.get('msg')||qs.get('service');
   if(c&&[].some.call(cat.options,function(o){return o.value===c}))cat.value=c;
   if(msg&&!cf.elements.message.value)cf.elements.message.value=msg}catch(e){}
  toggle();
  function check(f){
   var v=f.value.trim(),msg='';
   if(f.required&&!v)msg=cf.dataset.required;else if(f.type==='email'&&v&&!MAILRE.test(v))msg=cf.dataset.invalid;
   else if(f===dOut&&!outBox.hidden&&v&&dIn.value&&v<=dIn.value)msg=cf.dataset.dates;
   var p=q('#e-'+f.name,cf);if(p){p.textContent=msg;p.hidden=!msg}
   if(msg)f.setAttribute('aria-invalid','true');else f.removeAttribute('aria-invalid');
   return !msg;
  }
  var checked=['categorie','prenom','email','date_fin','message'];
  checked.forEach(function(n){var f=cf.elements[n];f.addEventListener('input',function(){if(f.hasAttribute('aria-invalid'))check(f)});f.addEventListener('change',function(){if(f.hasAttribute('aria-invalid'))check(f)})});
  cf.addEventListener('submit',function(e){
   e.preventDefault();if(busy)return;
   var bad=checked.map(function(n){return cf.elements[n]}).filter(function(f){return !check(f)});
   fb.hidden=true;
   if(bad.length){st.textContent=cf.dataset.summary;st.className='form-status full err';bad[0].focus();return}
   var data=new FormData(cf);
   if(extra[0].hidden){data.delete('date');data.delete('people')}
   if(outBox.hidden)data.delete('date_fin');
   busy=true;btn.disabled=true;btn.textContent=cf.dataset.sending;st.textContent='';st.className='form-status full';
   fetch(cf.action,{method:'POST',body:data}).then(function(r){
    if(!r.ok)throw 0;return r.json().catch(function(){return {}});
   }).then(function(j){
    var c=cat.value;cf.reset();toggle();st.textContent=cf.dataset.ok;st.className='form-status full ok';if(!j.duplicate)sent(c);
   }).catch(function(){
    st.textContent=cf.dataset.err;st.className='form-status full err';
    var lines=[];data.forEach(function(v,k){if(v&&k!=='website'&&k!=='lang')lines.push((q('label[for="f-'+k+'"]',cf)||{textContent:k}).textContent.replace('*','').trim()+' : '+(k==='categorie'?cat.options[cat.selectedIndex].text:v))});
    if(!/^recette\./i.test(location.hostname)){fb.href='mailto:'+EMAIL+'?subject='+encodeURIComponent('['+cat.value+'] Le Grand Alcazar')+'&body='+encodeURIComponent(lines.join('\n'));fb.hidden=false;}/* préproduction : aucun lien vers la vraie boîte de l'établissement */
   }).then(function(){busy=false;btn.disabled=false;btn.textContent=label});
  });
 }

 /* --- newsletter : un message de succès n'apparaît que si le serveur confirme réellement --- */
 qa('form.newsletter').forEach(function(f){
  var busy=false,input=f.elements.email,out=q('.news-msg',f),btn=q('button',f);
  function say(t,ok){out.textContent=t;out.className='news-msg'+(ok?' ok':'')}
  f.addEventListener('submit',function(e){
   e.preventDefault();if(busy)return;
   if(!MAILRE.test(input.value.trim())){input.setAttribute('aria-invalid','true');say(f.dataset.invalid);input.focus();return}
   input.removeAttribute('aria-invalid');busy=true;btn.disabled=true;say('');
   fetch(f.action,{method:'POST',body:new FormData(f),headers:{'Accept':'application/json'}}).then(function(r){
    return r.json().then(function(j){
     if(r.ok&&j.status==='pending_confirmation'){say(f.dataset.ok,true);f.elements.email.value=''}
     else if(j.status==='not_configured')say(f.dataset.soon);
     else throw 0;
    });
   }).catch(function(){say(f.dataset.err)}).then(function(){busy=false;btn.disabled=false});
  });
 });

 /* Google Maps: keep the local plan until explicit consent. */
 qa('.mapf[data-src]').forEach(function(box){
  var plan=q('.map-local',box),frame,pin;
  if(!plan)return;
  function render(cats){
   if(!cats || cats.maps!==true){
    plan.hidden=false;
    if(frame){frame.remove();pin.remove();frame=pin=null}
    return;
   }
   if(frame)return;
   var i=D.createElement('iframe');
   frame=i;
   i.title='Google Maps — Le Grand Alcazar';
   i.referrerPolicy='strict-origin-when-cross-origin';
   i.onload=function(){
    if(frame!==i)return;
    plan.hidden=true; i.hidden=false; pin.hidden=false;
   };
   i.hidden=true;
   pin=D.createElement('i');pin.className='mpin';pin.hidden=true;pin.setAttribute('aria-hidden','true');
   i.src=box.getAttribute('data-src');
   box.appendChild(pin);box.appendChild(i);
  }
  D.addEventListener('lga:consent-change',function(e){render(e.detail)});
  render(window.LGA_consent && window.LGA_consent.categories);
 });

 /* --- v8 §12 : filtre de la Galerie (Tout / La Maison / Suites & Chambres / La Table) --- */
 var galF=q('.gal-filter');
 if(galF){
  var items=qa('.collage a.gi',q('.gal-sec'));
  var btns=qa('button',galF);
  btns.forEach(function(b){
   b.setAttribute('aria-pressed',b.classList.contains('on'));
   b.addEventListener('click',function(){
    btns.forEach(function(x){x.classList.remove('on');x.setAttribute('aria-pressed','false')});
    b.classList.add('on');b.setAttribute('aria-pressed','true');
    var cat=b.getAttribute('data-cat');
    items.forEach(function(a){
     var show=!cat||a.getAttribute('data-cat')===cat;
     a.style.display=show?'':'none';
    });
   });
  });
 }
 /* --- recherche de disponibilités : critères transmis au moteur public HotelRunner BV3 ---
    Paramètres vérifiés : ?locale=<code moteur> et ?search=<JSON> (dates, adultes, enfants + âges, chambres + répartition).
    Aucune réservation ici : le moteur reste seul responsable des disponibilités, tarifs et conditions.
    Pas de <form action> vers un autre domaine (CSP form-action 'self') : ouverture par lien. Aucune donnée personnelle. */
 qa('[data-avail]').forEach(function(box){
  var f=q('form',box),i18n={};try{i18n=JSON.parse(q('.av-i18n',box).textContent)}catch(e){}
  var inD=q('[name=in]',f),outD=q('[name=out]',f),nr=q('[name=rooms]',f),gw=q('.av-guests',f),err=q('.av-err',f),
      maxK=+box.getAttribute('data-max-children')||6,
      tA=gw.getAttribute('data-tpl-adults'),tK=gw.getAttribute('data-tpl-kids'),
      uid=(inD.id||'av').replace('av-in-','');
  function pad(n){return (n<10?'0':'')+n}
  function iso(d){return d.getFullYear()+'-'+pad(d.getMonth()+1)+'-'+pad(d.getDate())}
  function plus1(s){var p=s.split('-'),d=new Date(+p[0],+p[1]-1,+p[2]+1);return iso(d)}
  function nights(a,b){var x=a.split('-'),y=b.split('-');return Math.round((Date.UTC(+y[0],+y[1]-1,+y[2])-Date.UTC(+x[0],+x[1]-1,+x[2]))/864e5)}
  var today=iso(new Date());inD.min=today;outD.min=plus1(today);
  function say(m){err.textContent=m||'';err.hidden=!m}
  inD.addEventListener('change',function(){
   if(inD.value){outD.min=plus1(inD.value);if(!outD.value||outD.value<=inD.value)outD.value=plus1(inD.value)}
   say('')});
  outD.addEventListener('change',function(){say('')});
  function ageSel(r,k){
   var lab=i18n.ageof.replace('{n}',k+1),s='<label class="af av-age"><span>'+lab+'</span><select name="age-'+r+'-'+k+'" aria-label="'+lab+(gw.classList.contains('multi')?' ('+i18n.room+' '+(r+1)+')':'')+'" required><option value="">'+i18n.agepick+'</option>';
   for(var a=0;a<=11;a++)s+='<option value="'+a+'">'+a+'</option>';return s+'</select></label>'}
  function row(r,multi){
   var d=D.createElement('div');d.className='av-room';
   d.innerHTML=(multi?'<b class="av-rt">'+i18n.room+' '+(r+1)+'</b>':'')+
    '<label class="af"><span>'+i18n.adults+'</span><select name="ad-'+r+'">'+tA+'</select></label>'+
    '<label class="af"><span>'+i18n.children+'</span><select name="ch-'+r+'">'+tK+'</select></label><span class="av-ages" hidden></span>';
   var ch=q('[name=ch-'+r+']',d),ag=q('.av-ages',d);
   ch.addEventListener('change',function(){
    var n=+ch.value,h='';for(var k=0;k<n;k++)h+=ageSel(r,k);
    ag.innerHTML=h;ag.hidden=!n;say('');
    if(n&&!q('.av-hint',box)){var p=D.createElement('p');p.className='av-hint';p.textContent=i18n.agehint;gw.appendChild(p)}
    if(!n&&!qa('[name^=ch-]',f).some(function(s){return +s.value>0})){var h2=q('.av-hint',box);if(h2)h2.parentNode.removeChild(h2)}
   });
   return d}
  function rooms(){
   var n=+nr.value,old=qa('.av-room',gw).length;
   if(n===old)return;
   var hint=q('.av-hint',gw);
   if(n>old){for(var r=old;r<n;r++)gw.insertBefore(row(r,true),hint||null)}
   else{qa('.av-room',gw).slice(n).forEach(function(e){e.parentNode.removeChild(e)})}
   var multi=n>1;qa('.av-room',gw).forEach(function(e,idx){var t=q('.av-rt',e);
    if(multi&&!t){var b=D.createElement('b');b.className='av-rt';b.textContent=i18n.room+' '+(idx+1);e.insertBefore(b,e.firstChild)}
    if(!multi&&t)e.removeChild(t)});
   gw.classList.toggle('multi',multi)}
  gw.appendChild(row(0,false));
  nr.addEventListener('change',rooms);
  /* critères conservés pendant la navigation (sessionStorage : dates et voyageurs uniquement, aucune donnée personnelle) */
  function state(){var g=[];qa('.av-room',gw).forEach(function(e,i){var ages=qa('[name^=age-'+i+'-]',e).map(function(s){return s.value});
   g.push({a:q('[name=ad-'+i+']',e).value,c:q('[name=ch-'+i+']',e).value,g:ages})});return{i:inD.value,o:outD.value,r:nr.value,g:g}}
  function save(){try{sessionStorage.setItem('lga_avail',JSON.stringify(state()))}catch(e){}}
  function restore(){var st;try{st=JSON.parse(sessionStorage.getItem('lga_avail')||'null')}catch(e){}
   if(!st||!st.g)return;
   if(st.i&&st.i>=today){inD.value=st.i;outD.min=plus1(st.i);if(st.o&&st.o>st.i)outD.value=st.o}
   var n=Math.min(+st.r||1,+box.getAttribute('data-max-rooms')||5);nr.value=n;rooms();
   qa('.av-room',gw).forEach(function(e,i){var x=st.g[i];if(!x)return;
    q('[name=ad-'+i+']',e).value=x.a;var ch=q('[name=ch-'+i+']',e);ch.value=x.c;ch.dispatchEvent(new Event('change'));
    (x.g||[]).forEach(function(v,k){var s=q('[name=age-'+i+'-'+k+']',e);if(s)s.value=v})})}
  f.addEventListener('change',save);
  box.__av={restore:restore};restore();
  function validate(){
   var a=inD.value,b=outD.value;
   if(!a||!b)return{m:i18n.e_dates,f:a?outD:inD};
   if(a<today)return{m:i18n.e_past,f:inD};
   if(b<=a)return{m:i18n.e_order,f:outD};
   var n=+nr.value,list=[],ta=0,tc=0;
   for(var r=0;r<n;r++){
    var ad=+q('[name=ad-'+r+']',f).value,k=+q('[name=ch-'+r+']',f).value,ages=[];
    for(var j=0;j<k;j++){var s=q('[name=age-'+r+'-'+j+']',f);if(!s||s.value==='')return{m:i18n.e_age,f:s};ages.push(+s.value)}
    list.push({adult_count:ad,guest_count:ad+k,child_count:k,child_ages:ages});ta+=ad;tc+=k}
   var gr={};list.forEach(function(x,i){gr[i]=x});
   return{crit:{checkin_date:a,checkout_date:b,day_count:nights(a,b),room_count:n,total_adult:ta,total_child:tc,rooms:list,guest_rooms:gr},n:n,ta:ta,tc:tc}}
  /* le message d'erreur suit l'état du formulaire : il disparaît dès que les critères concernés sont valides */
  function live(){if(err.hidden)return;var v=validate();say(v.m||'')}
  f.addEventListener('change',live);f.addEventListener('input',live);
  f.addEventListener('submit',function(e){
   e.preventDefault();
   var v=validate();if(v.m){say(v.m);if(v.f)v.f.focus();return}
   var crit=v.crit,n=v.n,ta=v.ta,tc=v.tc;say('');
   var url=box.getAttribute('data-engine')+'?locale='+encodeURIComponent(box.getAttribute('data-locale'))+'&search='+encodeURIComponent(JSON.stringify(crit));
   track('availability_search',{page_type:box.getAttribute('data-ctx')||null,language:box.getAttribute('data-lang'),nights:crit.day_count,rooms:n,adults:ta,children:tc});
   save();
   var l=D.createElement('a');l.href=url;l.target='_blank';l.rel='noopener';l.click();
   if(box.closest&&box.closest('#av-modal'))closeModal();
  });
 });

 /* --- fenêtre de réservation : tous les boutons « Réserver » d'hébergement ouvrent d'abord le formulaire du site ---
    Le lien d'origine (moteur HotelRunner) reste dans le HTML comme solution de secours sans JavaScript. */
 modal=D.getElementById('av-modal');var lastFocus=null;
 function openModal(t){
  if(!modal)return;lastFocus=t||D.activeElement;modal.hidden=false;H.classList.add('av-lock');ckUpdate();
  var b=q('[data-avail]',modal);if(b&&b.__av)b.__av.restore();
  var t=q('#av-mt',modal);if(t)t.focus()}
 function closeModal(){
  if(!modal||modal.hidden)return;modal.hidden=true;H.classList.remove('av-lock');ckUpdate();
  if(lastFocus&&lastFocus.focus&&D.contains(lastFocus))lastFocus.focus();lastFocus=null}
 if(modal){
  q('.av-x',modal).addEventListener('click',closeModal);
  modal.addEventListener('mousedown',function(e){if(e.target===modal)closeModal()});
  D.addEventListener('keydown',function(e){
   if(modal.hidden)return;
   if(e.key==='Escape'||e.key==='Esc'){if(!q('.ck-banner:focus-within,.ck-manager.show')){e.preventDefault();closeModal()}return}
   if(e.key==='Tab'&&modal.contains(D.activeElement)){
    var fs=qa('a[href],button:not([disabled]),input:not([disabled]),select:not([disabled])',modal).filter(function(x){return x.offsetParent!==null});
    if(!fs.length)return;var a=fs[0],z=fs[fs.length-1];
    if(e.shiftKey&&D.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&D.activeElement===z){e.preventDefault();a.focus()}}
  });
  D.addEventListener('click',function(e){
   if(e.defaultPrevented||e.button||e.ctrlKey||e.metaKey||e.shiftKey)return;
   var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.classList.contains('av-direct')||modal.contains(a))return;
   if(!/^https:\/\/[^/]*hotelrunner\.com\/bv3\/search/.test(a.href))return;
   e.preventDefault();openModal(a);
  });
 }
})();
