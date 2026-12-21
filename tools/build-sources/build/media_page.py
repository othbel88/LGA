"""Build the press archive from the complete, translated founders section."""
import hashlib
import json
import re
from html import escape
from pathlib import Path

LABELS = {
 'fr': ('Presse & Médias','Découvrir notre revue de presse','Le Grand Alcazar en vidéo','Voir sur YouTube','Nos distinctions'),
 'en': ('Press & Media','Explore our press coverage','Le Grand Alcazar on film','Watch on YouTube','Our awards'),
 'es': ('Prensa y medios','Ver la selección de prensa','Le Grand Alcazar en vídeo','Ver en YouTube','Nuestros premios'),
 'it': ('Stampa e media','Scopri la rassegna stampa','Le Grand Alcazar in video','Guarda su YouTube','I nostri riconoscimenti'),
 'de': ('Presse & Medien','Zum Pressespiegel','Le Grand Alcazar im Film','Auf YouTube ansehen','Unsere Auszeichnungen'),
 'ar': ('الصحافة والإعلام','تصفّح ما نُشر عنّا','لو غراند ألكازار بالفيديو','شاهد على يوتيوب','جوائزنا'),
 'zh': ('新闻与媒体','浏览媒体报道','视频中的 Le Grand Alcazar','在 YouTube 上观看','所获荣誉'),
 'ko': ('언론 및 미디어','언론 보도 보기','영상으로 만나는 르 그랑 알카사르','YouTube에서 보기','수상 내역'),
 'ru': ('Пресса и медиа','Смотреть обзор прессы','Le Grand Alcazar на видео','Смотреть на YouTube','Наши награды')
}
VIDEOS = [
 ('Bohemian Kitchen','2020-11-08','jl8knKa0dfg','lga-petit-dejeuner-patio-fffc658b34'),
 ('Mor Acro','2023-06-08','ROz62KXDpAk','lga-pt-terrasse-panorama-df8ba6c045')
]

def apply(out):
    root = Path(out)
    version = hashlib.sha256((root/'css/style.css').read_bytes()).hexdigest()[:10]
    def save(path, content):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(re.sub(r'/css/style.css\?v=[\w.-]+', '/css/style.css?v='+version, content))
    for file in root.rglob('*.html'):
        if file.relative_to(root).parts[0] in ('tools','assets','.git') or 'presse-medias' in file.parts:
            continue
        body, sep, footer = file.read_text().partition('<footer class="ftr">')
        if not sep or '/presse-medias/' in footer:
            continue
        link = re.search(r'<a href="(/(?:[a-z]{2}/)?)galerie/">.*?</a>', footer)
        prefix = link[1]
        title = escape(LABELS[prefix.strip('/') or 'fr'][0])
        file.write_text(body+sep+footer[:link.end()]+f'<a href="{prefix}presse-medias/">{title}</a>'+footer[link.end():])
    for lang, labels in LABELS.items():
        title, more, films, watch, honors = map(escape,labels)
        prefix = '/' if lang=='fr' else '/'+lang+'/'
        folder = root/prefix.strip('/')
        url = prefix+'presse-medias/'
        history = folder/'notre-histoire/index.html'
        story = history.read_text()
        press = re.search(r'<section class="fd-press".*?</section>', story, re.S)[0]
        if press.count('</li>') != 7:
            raise ValueError('Expected complete press list in '+str(history))
        header, tail = (folder/'galerie/index.html').read_text().split('<main id="main">')
        gallery, footer = tail.split('</main>',1)
        header = header.replace('/galerie/','/presse-medias/').replace('p-galerie','p-press')
        heading = title+' | Le Grand Alcazar'
        desc = ' · '.join([re.search(r'class="eyebrow">(.*?)</p>',press)[1],films,honors])
        header = re.sub('<title>.*?</title>', '<title>'+heading+'</title>',header)
        for key,value in [('title',heading),('description',desc)]:
            header = re.sub(r'((?:name|property)="(?:og:|twitter:)?'+key+r'" content=")[^"]*',lambda m:m[1]+value,header)
        for data in re.findall(r'<script type="application/ld\+json">(.*?)</script>',header,re.S):
            obj=json.loads(data)
            if obj.get('@type')=='BreadcrumbList':
                obj['itemListElement'][-1]['name']=labels[0]
                header=header.replace(data,json.dumps(obj,ensure_ascii=False))
        hero = gallery.split('</header>',1)[0]+'</header>'
        hero = re.sub(r'<p class="kicker">.*?</p><h1>.*?</h1>',f'<p class="kicker">Le Grand Alcazar</p><h1>{title}</h1>',hero)
        hero = re.sub('alt="[^"]*"','alt=""',hero)
        reviews = (folder/'commentaires-et-distinctions/index.html').read_text()
        awards = re.search(r'<div class="award-grid">.*?</div>',reviews,re.S)[0]
        review_link = re.search(r'<a href="'+prefix+r'commentaires-et-distinctions/">.*?</a>',footer)[0].replace('<a ','<a class="btn hot" ')
        archive = re.sub(r'(</?)h([34])\b',lambda m:m[1]+'h'+str(int(m[2])-1),press)
        cards = ''
        for name,date,vid,photo in VIDEOS:
            src = '/assets/media/_resp/'+photo+'-960.webp'
            if not (root/src[1:]).is_file():
                raise FileNotFoundError(src)
            cards += f'<a class="film" href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener noreferrer"><span><img src="{src}" alt="" width="960" height="540" loading="lazy"></span><h3 dir="ltr">{name}</h3><time dir="ltr" datetime="{date}">{date}</time><strong>{watch} ↗</strong></a>'
        main = f'{hero}<div class="press-wrap">{archive}<section class="press-extra"><h2>{films}</h2><div class="films">{cards}</div></section><section class="press-extra"><h2>{honors}</h2><div class="page resto avis-page">{awards}</div>{review_link}</section></div>'
        save(folder/'presse-medias/index.html',header+'<main id="main">'+main+'</main>'+footer)
        short = '</li>'.join(press.split('</li>')[:3])+f'</li></ul><a class="btn hot" href="{url}">{more}</a></section>'
        save(history,story.replace(press,short))
        home = folder/'index.html'
        names = ''.join(re.findall('<bdi>.*?</bdi>',press)[:3])
        label = re.search('id="press-heading">(.*?)</h3>',press)[1]
        band = f'<a class="press-band" href="{url}"><span class="kicker">{label}</span>{names}</a>'
        save(home,home.read_text().replace('</main>',band+'</main>'))
