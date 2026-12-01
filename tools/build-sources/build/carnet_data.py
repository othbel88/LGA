# -*- coding: utf-8 -*-
"""Carnet de Fès : lieux à découvrir (contenu éditorial, sans offre commerciale).

Reprend les photographies et les noms de l'ancienne page « Nos Services » ; les propositions de réservation
ont été retirées (P1-08, P2-09, P2-10). Les excursions vendues sont décrites uniquement sur la page Expériences
(experiences_data.py).
"""
from commercial import t as _t

HEADING = _t('À découvrir', 'Places to discover', 'Para descubrir', 'Da scoprire', 'Entdeckenswert', 'للاكتشاف', '值得探访', '둘러볼 곳',
             'Что посмотреть')
EXPERIENCES_LINK = _t('Voir les excursions proposées par le riad', 'See the excursions offered by the riad',
                      'Ver las excursiones que propone el riad', 'Scoprite le escursioni proposte dal riad',
                      'Die Ausflüge des Riads ansehen', 'اطّلعوا على الرحلات التي يقترحها رياضنا', '查看庭院酒店提供的短途游',
                      '리아드에서 제공하는 투어 보기', 'Экскурсии, которые предлагает риад')

PLACES = [
    ('a0420c_fb78781', _t('Tanneries Chouara', 'Chouara Tannery', 'Curtiduría de Chouara', 'Concerie Chouara', 'Gerberei Chouara',
                          'دباغة الشوارة', '舒瓦拉染坊', '슈아라 무두질 공방', 'Дубильня Шуара'),
     _t('Au cœur de la médina de Fès, un savoir-faire du cuir à découvrir avec un guide accrédité par l’office du tourisme.',
        'In the heart of the Fès medina, a leather craft to discover with a guide accredited by the tourist office.',
        'En el corazón de la medina de Fez, un oficio del cuero para descubrir con un guía acreditado por la oficina de turismo.',
        'Nel cuore della medina di Fès, un’arte del cuoio da scoprire con una guida accreditata dall’ufficio del turismo.',
        'Im Herzen der Medina von Fès: ein Lederhandwerk, das Sie mit einem vom Fremdenverkehrsamt zugelassenen Guide entdecken.',
        'في قلب مدينة فاس العتيقة، حرفة الجلد التي تُكتشف برفقة مرشد معتمد من مكتب السياحة.',
        '位于非斯（Fès）老城中心，可在旅游局认证导游陪同下了解皮革手工艺。',
        '페스(Fès) 메디나 중심부의 가죽 공예를 관광청 공인 가이드와 함께 만나 보세요.',
        'В самом сердце медины Феса — кожевенное ремесло, с которым знакомятся в сопровождении гида, аккредитованного туристическим офисом.')),
    ('a0420c_9877eab', _t('Bab el Mansour, Meknès', 'Bab el Mansour, Meknès', 'Bab el Mansour, Mequinez', 'Bab el Mansour, Meknès',
                          'Bab el Mansour, Meknès', 'باب المنصور، مكناس', '曼苏尔城门（梅克内斯）', '바브 엘 만수르, 메크네스', 'Баб-эль-Мансур, Мекнес'),
     _t('La porte monumentale de Meknès, ville impériale voisine de Fès.', 'The monumental gate of Meknès, an imperial city near Fès.',
        'La puerta monumental de Mequinez, ciudad imperial cercana a Fez.', 'La porta monumentale di Meknès, città imperiale vicina a Fès.',
        'Das monumentale Tor von Meknès, einer Königsstadt unweit von Fès.', 'البوابة الضخمة لمكناس، المدينة الإمبراطورية القريبة من فاس.',
        '梅克内斯的宏伟城门，这座皇城距非斯（Fès）不远。', '페스(Fès) 인근의 황제 도시 메크네스에 있는 웅장한 성문입니다.',
        'Монументальные ворота Мекнеса, имперского города неподалёку от Феса.')),
    ('a0420c_93eae39', _t('Volubilis', 'Volubilis', 'Volubilis', 'Volubilis', 'Volubilis', 'وليلي', '瓦卢比利斯', '볼루빌리스', 'Волюбилис'),
     _t('Le site archéologique antique, près de Moulay Idriss Zerhoun.', 'The ancient archaeological site near Moulay Idriss Zerhoun.',
        'El yacimiento arqueológico antiguo, cerca de Mulay Idrís Zerhún.', 'L’antico sito archeologico vicino a Moulay Idriss Zerhoun.',
        'Die antike Ausgrabungsstätte bei Moulay Idriss Zerhoun.', 'الموقع الأثري العتيق قرب مولاي إدريس زرهون.',
        '靠近穆莱伊德里斯·泽尔胡恩的古代考古遗址。', '물레이 이드리스 제르훈 인근의 고대 유적지입니다.',
        'Античный археологический памятник близ Мулай-Идрис-Зерхуна.')),
    ('a0420c_98f319a', _t('Chefchaouen', 'Chefchaouen', 'Chefchaouen', 'Chefchaouen', 'Chefchaouen', 'شفشاون', '舍夫沙万', '쉐프샤우엔', 'Шефшауэн'),
     _t('La ville bleue, au pied des montagnes du Rif.', 'The blue town at the foot of the Rif mountains.',
        'La ciudad azul, al pie de las montañas del Rif.', 'La città blu ai piedi delle montagne del Rif.',
        'Die blaue Stadt am Fuße des Rifgebirges.', 'المدينة الزرقاء عند سفوح جبال الريف.', '里夫山脚下的蓝色小城。',
        '리프산맥 자락에 자리한 푸른 도시입니다.', 'Голубой город у подножия гор Эр-Риф.')),
    ('a0420c_0aaafe6', _t('Akchour', 'Akchour', 'Akchour', 'Akchour', 'Akchour', 'أقشور', '阿克舒尔', '아크슈르', 'Акшур'),
     _t('Dans la région de Chefchaouen, un site naturel de randonnées et de cascades.',
        'In the Chefchaouen region, a natural setting for hikes and waterfalls.',
        'En la región de Chefchaouen, un paraje natural de senderos y cascadas.',
        'Nella regione di Chefchaouen, un angolo di natura tra sentieri e cascate.',
        'In der Region Chefchaouen: Natur mit Wanderwegen und Wasserfällen.', 'في جهة شفشاون، موقع طبيعي للمشي والشلالات.',
        '舍夫沙万地区的自然景区，适合徒步与观瀑。', '쉐프샤우엔 지역의 트레킹 코스와 폭포가 있는 자연 명소입니다.',
        'Природный уголок в районе Шефшауэна: тропы и водопады.')),
    ('a0420c_aabb1ce', _t('Merzouga', 'Merzouga', 'Merzouga', 'Merzouga', 'Merzouga', 'مرزوكة', '梅尔祖卡', '메르주가', 'Мерзуга'),
     _t('Aux portes du Sahara, les grandes dunes de l’erg Chebbi, dans le sud-est du Maroc.',
        'At the gateway to the Sahara, the great dunes of Erg Chebbi in south-eastern Morocco.',
        'A las puertas del Sáhara, las grandes dunas del Erg Chebbi, en el sureste de Marruecos.',
        'Alle porte del Sahara, le grandi dune dell’Erg Chebbi, nel sud-est del Marocco.',
        'Am Tor zur Sahara: die großen Dünen des Erg Chebbi im Südosten Marokkos.',
        'على أبواب الصحراء، كثبان عرق الشبي الكبرى في جنوب شرق المغرب.', '位于摩洛哥东南部的撒哈拉门户，有舍比沙丘（Erg Chebbi）的壮阔沙海。',
        '모로코 남동부, 사하라의 관문에 펼쳐진 에르그 셰비의 거대한 모래언덕입니다.',
        'У ворот Сахары — высокие дюны эрга Шебби на юго-востоке Марокко.')),
    ('a0420c_486c70d', _t('Escapade en plein air', 'Outdoor getaway', 'Escapada al aire libre', 'Fuga all’aria aperta', 'Ausflug ins Grüne',
                          'نزهة في الهواء الطلق', '户外出游', '야외 나들이', 'Прогулка на природе'),
     _t('L’arrière-pays marocain, à découvrir à cheval ou en quad.', 'The Moroccan countryside, on horseback or by quad bike.',
        'El interior de Marruecos, a caballo o en quad.', 'L’entroterra marocchino, a cavallo o in quad.',
        'Das marokkanische Hinterland zu Pferd oder mit dem Quad.', 'الأرياف المغربية على ظهور الخيل أو بالدراجات الرباعية.',
        '骑马或驾驶全地形车，探访摩洛哥乡野。', '승마나 쿼드바이크로 만나는 모로코의 전원 풍경입니다.',
        'Марокканская глубинка верхом или на квадроцикле.')),
]
