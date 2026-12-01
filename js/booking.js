/* Le Grand Alcazar — fenêtre de demande de prestation (date, créneau, coordonnées).
   Textes : bloc JSON #bk-data de la page. Aucune réservation n'est confirmée par ce formulaire. */
(function(){
'use strict';
var D=document,data=D.getElementById('bk-data');
if(!data)return;
var L=JSON.parse(data.textContent),EMAIL='legrandalcazar@gmail.com';
var SLOTS={meal:[12,13,14,19,20,21,22],day:[9,10,11,12,14,15,16,17]};
var m,dlg,form,cur,sel=null,slot=null,svc=null,trigger=null,busy=false;
function q(s){return m.querySelector(s)}
function p2(n){return n<10?'0'+n:''+n}
function el(tag,attrs,text){var e=D.createElement(tag);for(var k in attrs||{})e.setAttribute(k,attrs[k]);if(text!=null)e.textContent=text;return e}
function field(name,label,type,required,extra){
 var w=el('div',{'class':'fld'}),id='bk-'+name,l=el('label',{'for':id},label);
 if(required)l.appendChild(el('span',{'class':'req','aria-hidden':'true'},' *'));
 var a={type:type,id:id,name:name,'aria-describedby':id+'-e'};for(var k in extra||{})a[k]=extra[k];
 var i=el('input',a);if(required)i.required=true;
 w.appendChild(l);w.appendChild(i);w.appendChild(el('p',{'class':'fld-err',id:id+'-e',hidden:''}));return w;
}
function build(){
 if(m)return;
 m=el('div',{'class':'bkm'});m.hidden=true;
 dlg=el('div',{'class':'bkb',role:'dialog','aria-modal':'true','aria-labelledby':'bk-title','aria-describedby':'bk-sum'});
 var x=el('button',{'class':'bkx',type:'button','aria-label':L.close},'×');x.onclick=close;
 dlg.appendChild(x);dlg.appendChild(el('h3',{id:'bk-title'}));dlg.appendChild(el('p',{'class':'bks',id:'bk-sum'}));
 dlg.appendChild(el('p',{'class':'req-note'},L.requiredNote));
 var fd=el('div',{'class':'bkd',role:'group','aria-labelledby':'bk-dl','aria-describedby':'bk-errd'});
 fd.appendChild(el('p',{'class':'bkl',id:'bk-dl'},L.date+' *'));fd.appendChild(el('div',{'class':'bkc'}));
 fd.appendChild(el('p',{'class':'fld-err',id:'bk-errd',role:'alert',hidden:''}));dlg.appendChild(fd);
 var ft=el('div',{'class':'bktw',role:'group','aria-labelledby':'bk-tl','aria-describedby':'bk-errt'});
 ft.appendChild(el('p',{'class':'bkl',id:'bk-tl'},L.time+' *'));ft.appendChild(el('div',{'class':'bkt'}));
 ft.appendChild(el('p',{'class':'fld-err',id:'bk-errt',role:'alert',hidden:''}));dlg.appendChild(ft);
 form=el('form',{'class':'bkf',novalidate:''});
 form.appendChild(field('prenom',L.name,'text',true,{autocomplete:'name',maxlength:'120'}));
 form.appendChild(field('email',L.email,'email',true,{autocomplete:'email',maxlength:'180',dir:'ltr'}));
 form.appendChild(field('phone',L.phone,'tel',false,{autocomplete:'tel',maxlength:'40',dir:'ltr'}));
 form.appendChild(field('people',L.people,'number',false,{min:'1',max:'30',value:'2',inputmode:'numeric'}));
 form.appendChild(el('input',{name:'website','class':'hp',tabindex:'-1',autocomplete:'off','aria-hidden':'true'}));
 form.appendChild(el('div',{'class':'form-status',role:'status','aria-live':'polite'}));
 form.appendChild(el('button',{'class':'btn',type:'submit'},L.send));
 var mb=el('a',{'class':'btn ghost mailto-fb',href:'mailto:'+EMAIL},L.mailto);mb.hidden=true;form.appendChild(mb);
 var pv=el('p',{'class':'cform-priv'},L.privacy+' ');pv.appendChild(el('a',{href:L.privacyHref},L.privacyLink));pv.appendChild(D.createTextNode('.'));form.appendChild(pv);
 form.addEventListener('submit',submit);
 dlg.appendChild(form);m.appendChild(dlg);D.body.appendChild(m);
 m.addEventListener('click',function(e){if(e.target===m)close()});
 D.addEventListener('keydown',function(e){
  if(m.hidden)return;
  if(e.key==='Escape'){e.preventDefault();close();return}
  if(e.key!=='Tab')return;
  var f=[].filter.call(dlg.querySelectorAll('a[href],button,input,select,textarea'),function(n){return !n.disabled&&!n.hidden&&n.tabIndex!==-1&&n.offsetParent!==null});
  if(!f.length)return;var first=f[0],last=f[f.length-1];
  if(e.shiftKey&&(D.activeElement===first||!dlg.contains(D.activeElement))){e.preventDefault();last.focus()}
  else if(!e.shiftKey&&(D.activeElement===last||!dlg.contains(D.activeElement))){e.preventDefault();first.focus()}
 });
}
function setErr(id,msg){var p=D.getElementById(id);if(!p)return;p.textContent=msg||'';p.hidden=!msg}
function slots(){
 var t=q('.bkt');t.textContent='';slot=null;
 (SLOTS[svc.slots]||SLOTS.day).forEach(function(h){
  var b=el('button',{type:'button','aria-pressed':'false',dir:'ltr'},p2(h)+':00');
  b.onclick=function(){slot=b.textContent;[].forEach.call(t.children,function(y){var on=y===b;y.classList.toggle('on',on);y.setAttribute('aria-pressed',on)});setErr('bk-errt','')};
  t.appendChild(b);
 });
}
function cal(focusDay){
 var c=q('.bkc');c.textContent='';
 var y=cur.getFullYear(),mo=cur.getMonth(),off=(new Date(y,mo,1).getDay()+6)%7,n=new Date(y,mo+1,0).getDate(),today=new Date();today.setHours(0,0,0,0);
 var head=el('div',{'class':'bkh'}),pv=el('button',{type:'button','class':'pv','aria-label':L.prev},'‹'),nx=el('button',{type:'button','class':'nx','aria-label':L.next},'›');
 pv.disabled=new Date(y,mo,1)<=today;
 pv.onclick=function(){cur=new Date(y,mo-1,1);cal();var b=q('.pv');(b.disabled?q('.nx'):b).focus()};nx.onclick=function(){cur=new Date(y,mo+1,1);cal();q('.nx').focus()};
 head.appendChild(pv);head.appendChild(el('b',{'aria-live':'polite'},L.months[mo]+' '+y));head.appendChild(nx);c.appendChild(head);
 var g=el('div',{'class':'bkg'});L.days.forEach(function(d){g.appendChild(el('i',{'aria-hidden':'true'},d))});
 for(var i=0;i<off;i++)g.appendChild(el('span'));
 for(var d=1;d<=n;d++)(function(d){
  var dt=new Date(y,mo,d),on=sel&&+sel===+dt;
  var b=el('button',{type:'button','aria-pressed':on?'true':'false','aria-label':d+' '+L.months[mo]+' '+y},''+d);
  if(dt<today)b.disabled=true;if(on)b.className='on';
  b.onclick=function(){sel=dt;setErr('bk-errd','');cal(d)};g.appendChild(b);
 })(d);
 c.appendChild(g);
 if(focusDay){var f=g.querySelector('button.on');if(f)f.focus()}
}
function check(name,msg){var i=form.elements[name],bad=!!msg;i.setAttribute('aria-invalid',bad);setErr(i.id+'-e',msg);return bad?i:null}
function submit(e){
 e.preventDefault();if(busy)return;
 var f=form.elements,name=f.prenom.value.trim(),mail=f.email.value.trim(),first=null;
 var bad=[check('prenom',name?'':L.required),check('email',!mail?L.required:(/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail)?'':L.emailInvalid))];
 setErr('bk-errd',sel?'':L.errDate);setErr('bk-errt',slot?'':L.errTime);
 if(!sel)first=q('.bkg button:not([disabled])');else if(!slot)first=q('.bkt button');else first=bad[0]||bad[1];
 if(!sel||!slot||bad[0]||bad[1]){if(first)first.focus();return}
 var date=sel.getFullYear()+'-'+p2(sel.getMonth()+1)+'-'+p2(sel.getDate());
 var msg=L.service+' : '+svc.s+' ('+svc.p+(svc.d?', '+svc.d:'')+')\n'+L.date+' : '+date+' '+slot+'\n'+L.people+' : '+f.people.value;
 var body=new FormData();
 body.append('categorie',svc.cat);body.append('prestation',svc.id);body.append('prenom',name);body.append('email',mail);body.append('phone',f.phone.value.trim());
 body.append('date',date);body.append('heure',slot);body.append('people',f.people.value);body.append('lang',L.lang);body.append('website',f.website.value);body.append('message',msg);
 var st=q('.form-status'),btn=form.querySelector('button[type=submit]'),fb=q('.mailto-fb');
 busy=true;btn.disabled=true;btn.textContent=L.sending;fb.hidden=true;st.textContent='';st.className='form-status';
 fetch('/othbel88/LGA/preview-recette-v8/api/contact.php',{method:'POST',body:body}).then(function(r){
  if(!r.ok)throw 0;return r.json().catch(function(){return {}});
 }).then(function(j){
  busy=false;btn.textContent=L.send;st.textContent=L.ok;st.className='form-status ok';
  if(!j.duplicate)D.dispatchEvent(new CustomEvent('lga:request-sent',{detail:{category:svc.cat,item:svc.id}}));
 }).catch(function(){
  busy=false;btn.disabled=false;btn.textContent=L.send;st.textContent=L.err;st.className='form-status err';
  fb.href='mailto:'+EMAIL+'?subject='+encodeURIComponent('['+svc.cat+'] '+svc.s)+'&body='+encodeURIComponent(msg+'\n'+name+'\n'+mail+'\n'+f.phone.value);fb.hidden=false;
 });
}
function open(b){
 build();trigger=b;
 svc={id:b.getAttribute('data-id')||'',cat:b.getAttribute('data-cat')||'autre',slots:b.getAttribute('data-slots')||'day',s:b.getAttribute('data-s')||'',p:b.getAttribute('data-p')||'',d:b.getAttribute('data-d')||''};
 q('#bk-title').textContent=svc.s;
 var s=q('.bks');s.textContent='';var bi=el('bdi',{},svc.p);s.appendChild(bi);s.appendChild(D.createTextNode((svc.d?' · '+svc.d:'')+' — '+L.note));
 sel=null;slot=null;busy=false;cur=new Date();cur.setDate(1);cur.setHours(0,0,0,0);cal();slots();
 ['bk-errd','bk-errt','bk-prenom-e','bk-email-e'].forEach(function(i){setErr(i,'')});
 [].forEach.call(form.querySelectorAll('[aria-invalid]'),function(i){i.removeAttribute('aria-invalid')});
 var st=q('.form-status');st.textContent='';st.className='form-status';q('.mailto-fb').hidden=true;
 var sb=form.querySelector('button[type=submit]');sb.disabled=false;sb.textContent=L.send;
 m.hidden=false;D.documentElement.classList.add('lb-open');q('.bkx').focus();
}
function close(){m.hidden=true;D.documentElement.classList.remove('lb-open');if(trigger&&trigger.focus)trigger.focus()}
D.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('button.bk');if(b)open(b)});
})();
