(() => {
  'use strict';
  const box = document.querySelector('dialog.service-choice');
  if (!box || typeof box.showModal !== 'function') return;
  const ui = box.dataset;
  const L = JSON.parse(document.getElementById('request-data').textContent);
  const q = selector => box.querySelector(selector);
  const chat = q('[data-channel="chat"]'), email = q('[data-channel="form"]');
  const question = q('#choice-question');
  const text = el => el ? el.textContent.trim() : '';
  const all = selector => Array.from(document.querySelectorAll('main ' + selector));
  const make = (tag, props = {}) => Object.assign(document.createElement(tag), props);
  const hint = content => make('p', {className:'hint wide',textContent:content});
  const form = make('form', {method:'dialog'});
  question.before(form);
  email.after(hint(L.confirm));
  const day = (date, offset = 0) => {
    const d = new Date(date);
    d.setDate(d.getDate() + offset);
    return [d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');
  };
  const asDate = value => new Date(value + 'T12:00:00');
  const readable = value => asDate(value).toLocaleDateString(L.lang,{dateStyle:'long'});
  const slots = hours => hours.map(h => String(h).padStart(2,'0') + ':00');
  let request, fields, details, busy = false;

  function field(key, type='text', options={}, wide=false, required=true) {
    const label = make('label',{className:wide?'wide':''});
    const caption = L[key];
    label.textContent = caption + (required?' *':'');
    const select = Array.isArray(type);
    const input = make(select?'select':type==='textarea'?'textarea':'input',{name:key==='children'?'childCount':key,required});
    if (select) {
      for (const value of ['', ...type]) input.append(make('option',{value,textContent:value || '—'}));
    } else if (type !== 'textarea') input.type = type;
    if (type === 'text') {
      input.maxLength = 100;
      if (required) input.pattern = '.*\\S.*';
    }
    Object.assign(input,options);
    label.append(input);
    form.append(label);
    fields[key] = input;
    return input;
  }
  function describe(r) {
    const {kind, index} = r;
    const stay = kind === 'stay', transfer = kind === 'transfer' || kind === 'quote';
    const tour = kind === 'tour', meal = kind === 'meal';
    if (r.price) form.append(hint(r.price));
    if (kind === 'care' && r.choices) field('service',r.choices,{},true);
    if (meal && r.choices) field('menu',r.choices,{},true);
    if (transfer) {
      if (kind === 'quote') {
        field('from'); field('to');
      } else {
        field('from',[L.airport,L.station,'Le Grand Alcazar'],{},true);
        field('to',[L.airport,L.station,'Le Grand Alcazar'],{},true);
        fields.from.onchange = () => {
          const outgoing = fields.from.value === 'Le Grand Alcazar';
          fields.to.value = outgoing ? '' : 'Le Grand Alcazar';
          for (const option of fields.to.options) {
            option.disabled = !!option.value && (option.value === 'Le Grand Alcazar') === outgoing;
          }
        };
        fields.from.onchange();
      }
    }
    if (kind === 'desert') form.append(make('p',{className:'wide summary',textContent:r.route}));
    const date = field(stay?'arrival':'date','date',{min:day(new Date())},['trip','workshop','desert'].includes(kind));
    if (stay) {
      const end = field('departure','date',{disabled:true});
      date.oninput = () => {
        end.disabled = !date.value;
        end.min = end.value = date.value ? day(asDate(date.value),r.nights) : '';
      };
      const adults = field('adults','number',{min:1,max:30,value:2});
      const children = field('children','number',{min:0,max:29,value:0});
      const ages = make('div',{className:'wide'});
      form.append(ages);
      const family = () => {
        const count = Number(children.value);
        children.setCustomValidity(count+Number(adults.value)>30 ? L.limit : '');
        while (ages.children.length > count && ages.lastChild) ages.lastChild.remove();
        while (ages.children.length < count && Number.isInteger(count) && count <= 29) {
          const label = make('label',{textContent:L.ages+' · '+(ages.children.length+1)+' *'});
          label.append(make('input',{type:'number',min:0,max:17,required:true}));
          ages.append(label);
        }
      };
      children.oninput = adults.oninput = family;
      r.ages = ages;
      field('room','text',{},true,false);
      if (index === 3) field('trip',['Ifrane · Azrou','Meknès · Volubilis · Moulay Idriss'],{},true);
    } else {
      if (transfer) field('pickup','time');
      if (meal) field('time',slots([12,13,14,19,20,21,22]));
      if (kind === 'care') field('time',slots([9,10,11,12,14,15,16,17]));
      if (tour) {
        field('time','time',{value:'10:00'});
        const tip = hint(L.guide);
        tip.className += ' guide-tip';
        form.append(tip);
        field('language','text',{},true);
      }
      if (kind !== 'desert') field('people','number',{min:1,max:r.max || 30,value:2},!transfer);
      if (transfer) {
        field('bags','number',{min:0,max:99});
        field('flight','text',{},true,false);
      }
      if (meal || r.id === 'atelier-cuisine') field('diet','text',{},true,false);
    }
    field('note','textarea',{maxLength:350,rows:2},true,false);
    form.append(hint(L.requiredNote));
  }

  function compose() {
    const r = request, f = fields;
    const values = Object.fromEntries(Object.entries(f).map(([k,el])=>[k,el.value.trim()]));
    const quote = r.kind === 'stay' || r.kind === 'quote';
    const lines = [quote ? L.quote : r.kind === 'meal' ? L.table : L.intro];
    if (!r.choices) lines.push(r.name);
    lines.push('');
    if (r.route) lines.push(r.route);
    for (const [key,value] of Object.entries(values)) {
      if (!value) continue;
      lines.push(L[key]+' : '+(f[key].type === 'date' ? readable(value) : value));
      if (key === 'departure') lines.push(L.nights+' : '+Math.round((asDate(value)-asDate(values.arrival))/86400000));
      if (key === 'children' && +value) lines.push(L.ages+' : '+Array.from(r.ages.querySelectorAll('input'),a=>a.value).join(', '));
    }
    if (['workshop','trip'].includes(r.kind)) lines.push(L.start);
    if (!quote) lines.push('',L.thanks);
    return {
      categorie:r.category,prestation:r.id || '',date:values.date || values.arrival,
      date_fin:values.departure || '',heure:values.time || values.pickup || '',
      people:r.count || values.people || String(+values.adults + +values.children),
      lang:L.lang,message:lines.join('\n')
    };
  }
  function validate() {
    (fields.date || fields.arrival).min = day(new Date());
    return form.reportValidity();
  }
  chat.onclick = () => {
    if (!validate()) return;
    window.open(ui.chat+'?text='+encodeURIComponent(compose().message),'_blank','noopener,noreferrer');
  };
  email.onclick = () => {
    if (!validate()) return;
    details = make('div',{className:'wide'});
    for (const child of form.children) child.hidden = true;
    question.hidden = chat.hidden = email.hidden = true;
    const summary = make('p',{className:'summary',textContent:compose().message});
    const back = make('button',{type:'button',className:'btn ghost',textContent:'← '+L.edit});
    back.onclick = () => {
      details.remove();
      for (const child of form.children) child.hidden = false;
      question.hidden = chat.hidden = email.hidden = false;
      email.focus();
    };
    details.append(summary,back);
    form.append(details);
    const contact = {};
    for (const [key,type,autocomplete,maxLength] of [['name','text','name',120],['email','email','email',180],['phone','tel','tel',40]]) {
      const input = field(key,type,{autocomplete,maxLength},true,key!=='phone');
      details.append(input.parentElement);
      delete fields[key];
      contact[key] = input;
    }
    const trap = make('input',{name:'website',className:'hp',tabIndex:-1,autocomplete:'off'});
    trap.setAttribute('aria-hidden','true');
    const privacy = hint(L.privacy+' ');
    privacy.append(make('a',{href:L.privacyHref,textContent:L.privacyLink,target:'_blank',rel:'noopener'}));
    const status = hint('');
    status.setAttribute('role','status');
    const send = make('button',{className:'btn hot',type:'submit',textContent:L.send});
    details.append(trap,privacy,status,send);
    contact.name.focus();
    form.onsubmit = async e => {
      e.preventDefault();
      if (busy || !details.isConnected) return;
      const payload = compose();
      const body = new FormData();
      Object.entries({...payload,prenom:contact.name.value.trim(),email:contact.email.value.trim(),
        phone:contact.phone.value.trim(),website:trap.value}).forEach(([key,v])=>body.set(key,v));
      busy = back.disabled = send.disabled = true;
      send.textContent = L.sending;
      status.textContent = '';
      try {
        const res = await fetch('/api/contact.php',{method:'POST',body});
        if (!res.ok) throw Error();
        const result = await res.json();
        if (!result.ok) throw Error();
        details.replaceChildren(hint(L.ok));
        box.scrollTop = 0;
        if (!result.duplicate) document.dispatchEvent(new CustomEvent('lga:request-sent',{detail:{category:payload.categorie,item:payload.prestation}}));
      } catch {
        status.textContent = L.err;
        send.textContent = L.send;
        back.disabled = send.disabled = false;
      } finally { busy = false; }
    };
  };
  q('.choice-close').onclick = () => box.close();
  box.addEventListener('click',e=>{if (e.target === box) box.close();});

  function bind(button, getRequest) {
    button.setAttribute('aria-haspopup','dialog');
    button.addEventListener('click', e => {
      e.preventDefault();
      e.stopPropagation();
      if (!busy) {
        request = getRequest();
        fields = {};
        form.replaceChildren();
        form.onsubmit = event => event.preventDefault();
        question.hidden = chat.hidden = email.hidden = false;
        q('#choice-title').textContent = text(button);
        const name = q('#choice-name');
        name.textContent = request.name;
        name.hidden = name.textContent === text(button);
        describe(request);
      }
      box.showModal();
      box.scrollTop = 0;
    });
  }
  const activity = index => ({
    category:'experiences',name:L.activities[index],
    id:['medina-demi-journee','medina-journee','remparts','atelier-cuisine','atelier-zellige','volubilis','atlas','chefchaouen'][index],
    kind:index<3?'tour':index<5?'workshop':'trip',max:index<2?9:index===2 || index>=5?6:30
  });
  all('button.bk').forEach(b => {
    const {cat:category,id,s:name,p:price} = b.dataset;
    if (category === 'experiences') {
      const index = L.activities.indexOf(name);
      if (index < 0) return;
      b.textContent = index>=3 ? ui.workshop : ui.visit;
      bind(b,()=>activity(index));
    } else {
      if (category === 'restaurant') b.textContent = ui.table;
      bind(b,()=>({category,id,name,price,kind:category==='restaurant'?'meal':'care'}));
    }
  });
  all('.activity-action a').forEach(a=>{
    const i = L.activities.indexOf(text(a.closest('.exp-card').querySelector('h3')));
    if (i >= 0) bind(a,()=>activity(i));
  });
  all('.offer-cta, main .resto-cta').forEach((group,index)=>{
    const a = group.querySelector('a.hot'), fallback = group.querySelector('a.ghost');
    if (!a || !fallback) return;
    a.textContent = text(fallback);
    fallback.hidden = true;
    const card = group.closest('.offer-card');
    bind(a,()=>card ? {kind:'stay',category:'offre',index,nights:[2,2,3,4][index],name:text(card.querySelector('h2'))}
      : {kind:'meal',category:'restaurant',name:'Saveurs de Fès',choices:[
          ...all('.menu-card').map(menu=>text(menu.querySelector('h3'))+' — '+text(menu.querySelector('.menu-price'))),
          group.dataset.carte
        ].filter(Boolean)});
  });
  all('.transfer-quote a').forEach(a=>bind(a,()=>({kind:'quote',category:'transfert',name:text(a.closest('.transfer-quote').querySelector('h2,h3'))})));
  all('.wb-massage a[href*="cat=bien-etre"]').forEach(a=>bind(a,()=>({
    kind:'care',category:'bien-etre',name:text(a),choices:[text(document.querySelector('.wb-hammam h2')),...all('button.bk').map(b=>b.dataset.s)]
  })));
  all('a.btn[href^="https://wa.me/"]').forEach(a=>{
    const card = a.closest('.menu-card,.wb-hammam,.wb-beauty,.desert-cta-wrap,.exp-sec');
    if (!card || a.closest('.transfer-quote,.offer-cta,.resto-cta')) return;
    const name = text(card.querySelector('h2,h3'));
    if (card.matches('.menu-card')) {
      a.setAttribute('aria-label',text(a)+' — '+name);
      bind(a,()=>({kind:'meal',category:'restaurant',name}));
    } else if (card.matches('.desert-cta-wrap')) {
      bind(a,()=>{
        const count = document.querySelector('.desert-travellers-select').value;
        const route = [text(document.querySelector('.desert-dir-select input:checked + label')),L.people+' : '+count,
          ...['.desert-pp','.desert-total'].map(s=>text(document.querySelector(s).parentElement))].join('\n');
        return {kind:'desert',category:'experiences',name:text(document.querySelector('main h1')),route,count};
      });
    } else if (card.matches('.exp-sec')) bind(a,()=>({kind:'transfer',category:'transfert',name:text(a)}));
    else bind(a,()=>({kind:'care',category:'bien-etre',name}));
  });
})();
