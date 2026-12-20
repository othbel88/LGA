# -*- coding: utf-8 -*-
"""Données centralisées des « Privilèges Alcazar » (programme de réservation directe), 9 langues.
Source : cahier des charges « LE GRAND ALCAZAR — INTÉGRATION DES PRIVILÈGES DE RÉSERVATION
DIRECTE » validé par Othmane (nov. 2026). Les 8 avantages listés ci-dessous sont définitifs
pour cette phase — ne pas en ajouter sans autorisation d'Othmane (cahier §3).

Les tarifs de massage standard (350 MAD / 30 min, 500 MAD / 1 h) sont repris tels quels de
/home/claude/src/book-online/index.html (source réelle déjà vendue sur le site, confirmée
identique au cahier des charges §14) — tarifs privilège = -10 %, calculés ici une seule fois.
"""

import commercial as C
from commercial import with_transfer_confirm
from rooms_data import LANGS, _t

# ---------------------------------------------------------------------------
# Identité commerciale (cahier §2)
# ---------------------------------------------------------------------------

NAME = _t('Les Privilèges Alcazar', 'The Alcazar Privileges', 'Los Privilegios Alcazar',
          'I Privilegi Alcazar', 'Die Alcazar-Privilegien', 'امتيازات Alcazar',
          'Alcazar尊享礼遇', 'Alcazar 특전', 'Привилегии Alcazar')

TAGLINE = _t('Réservez en direct. Vivez davantage.', 'Book direct. Experience more.',
             'Reserve en directo. Viva más.', 'Prenotate direttamente. Vivete di più.',
             'Buchen Sie direkt. Erleben Sie mehr.', 'احجزوا مباشرة. عيشوا أكثر.',
             '直订尊享，体验更多。', '다이렉트 예약, 더 특별한 경험.',
             'Бронируйте напрямую. Получайте больше впечатлений.')

REASSURANCE = _t('Sans intermédiaire. En toute confiance.',
                  'No intermediaries. Complete peace of mind.',
                  'Sin intermediarios. Con toda confianza.',
                  'Senza intermediari. In tutta fiducia.',
                  'Ohne Vermittler. Mit vollem Vertrauen.',
                  'بلا وسيط. بكل ثقة.',
                  '无中间商，安心无忧。',
                  '중개 없이, 믿고 예약하세요.',
                  'Без посредников. С полным доверием.')

# ---------------------------------------------------------------------------
# Section éditoriale (cahier §5)
# ---------------------------------------------------------------------------

SURTITLE = _t('L’EXCLUSIVITÉ DE LA RÉSERVATION DIRECTE', 'THE EXCLUSIVITY OF BOOKING DIRECT',
              'LA EXCLUSIVIDAD DE RESERVAR EN DIRECTO', 'L’ESCLUSIVITÀ DELLA PRENOTAZIONE DIRETTA',
              'DIE EXKLUSIVITÄT DER DIREKTBUCHUNG', 'حصرية الحجز المباشر',
              '直订专享', '다이렉트 예약의 특권', 'ЭКСКЛЮЗИВНОСТЬ ПРЯМОГО БРОНИРОВАНИЯ')

TITLE = NAME  # « Les Privilèges Alcazar » (titre de section = nom officiel)

INTRO = _t(
 "Parce que les plus beaux séjours commencent par une relation privilégiée, Le Grand Alcazar réserve des attentions exclusives aux voyageurs qui choisissent de réserver directement auprès de notre maison.\n\nProfitez d’avantages exclusifs, d’une garantie d’alignement tarifaire et d’un accompagnement personnalisé pour vivre Fès autrement.",
 "Because the finest stays begin with a privileged relationship, Le Grand Alcazar reserves exclusive attentions for travellers who choose to book directly with our house.\n\nEnjoy exclusive benefits, a Price Match Guarantee and personalised support to experience Fez differently.",
 "Porque las estancias más hermosas comienzan con una relación privilegiada, Le Grand Alcazar reserva atenciones exclusivas a los viajeros que eligen reservar directamente con nuestra casa.\n\nDisfrute de ventajas exclusivas, de una garantía de alineación tarifaria y de un acompañamiento personalizado para vivir Fez de otra manera.",
 "Perché i soggiorni più belli nascono da una relazione privilegiata, Le Grand Alcazar riserva attenzioni esclusive ai viaggiatori che scelgono di prenotare direttamente con la nostra maison.\n\nApprofittate di vantaggi esclusivi, di una garanzia di allineamento tariffario e di un accompagnamento personalizzato per vivere Fès in modo diverso.",
 "Weil die schönsten Aufenthalte mit einer privilegierten Beziehung beginnen, hält Le Grand Alcazar exklusive Aufmerksamkeiten für Reisende bereit, die sich für eine Direktbuchung bei unserem Haus entscheiden.\n\nGenießen Sie exklusive Vorteile, eine Preisanpassungsgarantie und eine persönliche Betreuung, um Fès auf andere Weise zu erleben.",
 "لأن أجمل الإقامات تبدأ بعلاقة مميزة، يخصّ Le Grand Alcazar المسافرين الذين يختارون الحجز المباشر لدى دارنا باهتمامات حصرية.\n\nاستفيدوا من مزايا حصرية، وضمان مطابقة السعر، ومرافقة شخصية لعيش فاس بشكل مختلف.",
 "因为最美好的旅程始于一段特殊的关系，Le Grand Alcazar为选择直接向我们预订的旅客保留专属礼遇。\n\n尽享专属优惠、价格匹配保证及个性化的贴心服务，以不同方式体验非斯。",
 "가장 아름다운 체류는 특별한 관계에서 시작되기에, Le Grand Alcazar는 직접 예약을 선택한 여행객을 위해 특별한 배려를 마련합니다.\n\n독점 혜택, 가격 매칭 보장, 그리고 맞춤형 지원을 통해 페스를 또 다른 방식으로 경험해 보세요.",
 "Потому что самые прекрасные путешествия начинаются с особых отношений, Le Grand Alcazar предусматривает эксклюзивное внимание для путешественников, выбирающих прямое бронирование у нас.\n\nВоспользуйтесь эксклюзивными преимуществами, гарантией соответствия цены и персональным сопровождением, чтобы открыть Фес по-новому.")

# Les 8 avantages officiels — ordre et libellés définitifs (cahier §3 et §5). Clé interne
# stable utilisée pour réutiliser les mêmes libellés courts dans les bandeaux/encarts compacts.
BENEFITS = [
 dict(key='price_match', icon='pv_pricematch',
   title=_t('Garantie d’alignement tarifaire', 'Price Match Guarantee', 'Garantía de alineación tarifaria',
             'Garanzia di allineamento tariffario', 'Preisanpassungsgarantie', 'ضمان مطابقة السعر',
             '价格匹配保证', '가격 매칭 보장', 'Гарантия соответствия цены'),
   desc=_t(
     "Vous avez trouvé un meilleur tarif ailleurs ? Contactez-nous avant de réserver. Nous nous engageons à nous aligner sur toute offre publique comparable et éligible, tout en vous faisant bénéficier des Privilèges Alcazar.",
     "Found a better rate elsewhere? Contact us before you book. We commit to matching any comparable, eligible public offer — while you still enjoy the Alcazar Privileges.",
     "¿Ha encontrado una tarifa mejor en otro lugar? Contáctenos antes de reservar. Nos comprometemos a igualar cualquier oferta pública comparable y elegible, sin dejar de disfrutar de los Privilegios Alcazar.",
     "Avete trovato una tariffa migliore altrove? Contattateci prima di prenotare. Ci impegniamo ad allinearci a qualsiasi offerta pubblica comparabile e ammissibile, continuando a beneficiare dei Privilegi Alcazar.",
     "Haben Sie anderswo einen besseren Preis gefunden? Kontaktieren Sie uns vor Ihrer Buchung. Wir verpflichten uns, jedes vergleichbare und zulässige öffentliche Angebot anzugleichen — und Sie genießen weiterhin die Alcazar-Privilegien.",
     "هل وجدتم سعرًا أفضل في مكان آخر؟ تواصلوا معنا قبل الحجز. نلتزم بمطابقة أي عرض عام مماثل ومؤهل، مع تمتعكم في الوقت نفسه بامتيازات Alcazar.",
     "在其他平台发现更优惠的价格？请在预订前联系我们。我们承诺对任何可比且符合条件的公开报价进行价格匹配，同时您仍可享受Alcazar尊享礼遇。",
     "다른 곳에서 더 나은 요금을 찾으셨나요? 예약 전에 저희에게 연락해 주세요. 비교 가능하고 조건에 맞는 공개 요금에 맞춰드리며, Alcazar 특전도 그대로 누리실 수 있습니다.",
     "Нашли более выгодную цену на другой площадке? Свяжитесь с нами перед бронированием. Мы обязуемся предложить аналогичную цену по любому сопоставимому и подходящему публичному предложению — при этом вы по-прежнему пользуетесь привилегиями Alcazar."),
   # Version courte (30/11/2026) : utilisée uniquement sur la page d'accueil (priv_full_section_html)
   # pour équilibrer la grille des 8 cartes ; la version complète ci-dessus reste affichée sur
   # Offres & Séjours (priv_offers_block_html). Même information essentielle, juste plus concise.
   desc_short=_t(
     "Trouvé moins cher ailleurs ? Contactez-nous avant de réserver : nous alignons toute offre publique comparable et éligible.",
     "Found it cheaper elsewhere? Contact us before booking — we match any comparable, eligible public offer.",
     "¿Lo encontró más barato en otro lugar? Contáctenos antes de reservar: igualamos cualquier oferta pública comparable y elegible.",
     "L'avete trovato a un prezzo migliore altrove? Contattateci prima di prenotare: ci allineiamo a qualsiasi offerta pubblica comparabile e ammissibile.",
     "Anderswo günstiger gesehen? Kontaktieren Sie uns vor der Buchung — wir gleichen jedes vergleichbare, zulässige öffentliche Angebot an.",
     "وجدتم سعرًا أقل في مكان آخر؟ تواصلوا معنا قبل الحجز، ونلتزم بمطابقة أي عرض عام مماثل ومؤهل.",
     "在别处看到更低的价格？预订前请联系我们，我们将对任何可比且符合条件的公开报价进行匹配。",
     "다른 곳에서 더 저렴한 요금을 보셨나요? 예약 전 저희에게 연락 주시면 비교 가능한 공개 요금에 맞춰드립니다.",
     "Нашли дешевле в другом месте? Свяжитесь с нами перед бронированием — мы предложим цену по любому сопоставимому предложению.")),
 dict(key='welcome_tea', icon='pv_tea',
   title=_t('Thé de bienvenue', 'Welcome Tea', 'Té de bienvenida', 'Tè di benvenuto', 'Willkommenstee',
             'شاي الترحيب', '欢迎茶', '환영 차', 'Приветственный чай'),
   desc=_t(
     "Laissez-vous accueillir selon la tradition marocaine, autour d’un thé offert à votre arrivée.",
     "Be welcomed in the Moroccan tradition, with a complimentary tea on arrival.",
     "Déjese recibir según la tradición marroquí, con un té de cortesía a su llegada.",
     "Lasciatevi accogliere secondo la tradizione marocchina, con un tè offerto al vostro arrivo.",
     "Lassen Sie sich nach marokkanischer Tradition empfangen – mit einem Begrüßungstee bei Ihrer Ankunft.",
     "استقبال وفق التقليد المغربي الأصيل، مع شاي يُقدَّم لكم عند وصولكم.",
     "依循摩洛哥传统礼仪，在您抵达时奉上一杯欢迎茶。",
     "모로코 전통 방식으로 맞이하며, 도착 시 무료로 제공되는 차를 즐기실 수 있습니다.",
     "Встреча по марокканской традиции — с чаем, который подают по вашему прибытию."),
   desc_short=_t(
     "Un accueil selon la tradition marocaine, avec un thé offert à votre arrivée.",
     "A Moroccan-style welcome, with a complimentary tea on arrival.",
     "Una bienvenida según la tradición marroquí, con un té de cortesía a su llegada.",
     "Un'accoglienza secondo la tradizione marocchina, con un tè offerto all'arrivo.",
     "Ein Empfang nach marokkanischer Tradition, mit einem Begrüßungstee bei Ankunft.",
     "استقبال بالتقليد المغربي، مع شاي يُقدَّم لكم عند الوصول.",
     "依循摩洛哥传统礼仪迎接您，抵达时奉上欢迎茶。",
     "모로코 전통 방식으로 맞이하며 도착 시 웰컴 티를 제공합니다.",
     "Встреча по марокканской традиции — с приветственным чаем по прибытии.")),
 dict(key='upgrade', icon='pv_upgrade',
   title=_t('Surclassement selon disponibilité', 'Upgrade, Subject to Availability', 'Mejora de categoría según disponibilidad',
             'Upgrade in base alla disponibilità', 'Upgrade je nach Verfügbarkeit', 'ترقية حسب التوفر', '视情况升级', '여유 객실에 따른 업그레이드',
             'Повышение категории по наличию номеров'),
   desc=_t(
     "Profitez, selon les disponibilités, de la possibilité d’être accueilli dans une catégorie de chambre supérieure.",
     "Subject to availability, enjoy the possibility of being welcomed into a higher room category.",
     "Según disponibilidad, disfrute de la posibilidad de ser recibido en una categoría de habitación superior.",
     "In base alla disponibilità, potrete beneficiare della possibilità di essere accolti in una categoria di camera superiore.",
     "Genießen Sie je nach Verfügbarkeit die Möglichkeit, in einer höheren Zimmerkategorie empfangen zu werden.",
     "استفيدوا، حسب التوفر، من إمكانية الإقامة في فئة غرفة أعلى.",
     "视客房情况而定，您有机会入住更高等级的客房。",
     "객실 여유에 따라 더 상위 등급의 객실로 안내받으실 수 있습니다.",
     "В зависимости от наличия номеров у вас есть возможность получить номер более высокой категории."),
   desc_short=_t(
     "Selon disponibilité, bénéficiez d'un surclassement dans une catégorie supérieure.",
     "Subject to availability, enjoy an upgrade to a higher room category.",
     "Según disponibilidad, disfrute de una mejora a una categoría superior.",
     "In base alla disponibilità, beneficiate di un upgrade a una categoria superiore.",
     "Je nach Verfügbarkeit genießen Sie ein Upgrade in eine höhere Kategorie.",
     "حسب التوفر، استفيدوا من ترقية إلى فئة غرفة أعلى.",
     "视客房情况而定，您可升级至更高等级的客房。",
     "객실 여유에 따라 상위 등급으로 업그레이드해 드립니다.",
     "В зависимости от наличия — повышение категории номера.")),
 dict(key='early_checkin', icon='pv_earlyin',
   title=_t('Arrivée anticipée', 'Early Check-In', 'Entrada anticipada', 'Check-in anticipato', 'Früher Check-in',
             'تسجيل وصول مبكر', '提前入住', '얼리 체크인', 'Ранний заезд'),
   desc=_t(
     "Commencez votre séjour plus tôt et accédez à votre chambre avant l’heure habituelle d’arrivée, selon disponibilité.",
     "Start your stay earlier and access your room ahead of the usual check-in time, subject to availability.",
     "Comience su estancia antes y acceda a su habitación antes de la hora habitual de entrada, según disponibilidad.",
     "Iniziate il vostro soggiorno prima e accedete alla camera prima del consueto orario di arrivo, in base alla disponibilità.",
     "Beginnen Sie Ihren Aufenthalt früher und beziehen Sie Ihr Zimmer vor der üblichen Ankunftszeit, je nach Verfügbarkeit.",
     "ابدأوا إقامتكم مبكرًا وادخلوا غرفتكم قبل موعد الوصول المعتاد، حسب التوفر.",
     "视客房情况而定，您可提前于常规入住时间办理入住，更早开启旅程。",
     "객실 상황에 따라 일반 체크인 시간보다 일찍 객실을 이용하실 수 있습니다.",
     "В зависимости от наличия номеров вы можете заселиться раньше обычного времени заезда."),
   desc_short=_t(
     "Accédez à votre chambre avant l'heure habituelle, selon disponibilité.",
     "Access your room ahead of the usual time, subject to availability.",
     "Acceda a su habitación antes de la hora habitual, según disponibilidad.",
     "Accedete alla camera prima dell'orario consueto, in base alla disponibilità.",
     "Beziehen Sie Ihr Zimmer vor der üblichen Zeit, je nach Verfügbarkeit.",
     "ادخلوا غرفتكم قبل الموعد المعتاد، حسب التوفر.",
     "视情况而定，您可提前于常规时间入住。",
     "객실 상황에 따라 일반 체크인보다 일찍 입실하실 수 있습니다.",
     "Заселение раньше обычного времени, в зависимости от наличия номеров.")),
 dict(key='late_checkout', icon='pv_latecheckout',
   title=_t('Départ tardif', 'Late Check-Out', 'Salida tardía', 'Check-out posticipato', 'Später Check-out',
             'تسجيل مغادرة متأخر', '延迟退房', '레이트 체크아웃', 'Поздний выезд'),
   desc=_t(
     "Prolongez le plaisir de votre séjour en conservant votre chambre au-delà de l’heure habituelle de départ, selon disponibilité.",
     "Extend the pleasure of your stay by keeping your room beyond the usual check-out time, subject to availability.",
     "Prolongue el placer de su estancia conservando su habitación más allá de la hora habitual de salida, según disponibilidad.",
     "Prolungate il piacere del vostro soggiorno mantenendo la camera oltre il consueto orario di partenza, in base alla disponibilità.",
     "Verlängern Sie Ihren Aufenthalt, indem Sie Ihr Zimmer über die übliche Abreisezeit hinaus behalten, je nach Verfügbarkeit.",
     "أطيلوا متعة إقامتكم بالاحتفاظ بغرفتكم إلى ما بعد موعد المغادرة المعتاد، حسب التوفر.",
     "视客房情况而定，您可在常规退房时间之后继续保留客房，延长美好时光。",
     "객실 상황에 따라 일반 체크아웃 시간 이후에도 객실을 이용하며 여유를 즐기실 수 있습니다.",
     "Продлите удовольствие от отдыха, сохранив номер дольше обычного времени выезда."),
   desc_short=_t(
     "Conservez votre chambre au-delà de l'heure habituelle, selon disponibilité.",
     "Keep your room beyond the usual time, subject to availability.",
     "Conserve su habitación más allá de la hora habitual, según disponibilidad.",
     "Mantenete la camera oltre l'orario consueto, in base alla disponibilità.",
     "Behalten Sie Ihr Zimmer über die übliche Zeit hinaus, je nach Verfügbarkeit.",
     "احتفظوا بغرفتكم إلى ما بعد الموعد المعتاد، حسب التوفر.",
     "视情况而定，您可延迟退房。",
     "객실 상황에 따라 일반 체크아웃보다 늦게 퇴실하실 수 있습니다.",
     "Сохраните номер дольше обычного времени выезда, по наличию.")),
 dict(key='massage_discount', icon='pv_massage',
   title=_t(
    '10\xa0% de réduction sur les massages et le hammam',
    '10% off massages and hammam',
    '10\xa0% de descuento en masajes y hammam',
    '10% di sconto su massaggi e hammam',
    '10\xa0% Rabatt auf Massagen und Hamam',
    'خصم 10% على التدليك والحمام المغربي',
    '按摩及摩洛哥蒸汽浴享9折优惠',
    '마사지 및 하맘 10% 할인',
    'Скидка 10% на массаж и хаммам'),
   desc=_t(
    'En réservant votre séjour directement auprès du Grand Alcazar, profitez de 10\xa0% de réduction sur les massages et le hammam privatif. Les 10\xa0% s’appliquent aussi au Rituel Alcazar.',
    'Book your stay directly with Le Grand Alcazar and enjoy 10% off massages and the private hammam. The 10% discount also applies to the Alcazar Ritual.',
    'Reserve su estancia directamente con Le Grand Alcazar y disfrute de un 10\xa0% de descuento en masajes y en el hammam privado. El 10\xa0% de descuento también se aplica al Ritual Alcazar.',
    'Prenotate il soggiorno direttamente presso Le Grand Alcazar per ottenere il 10% di sconto sui massaggi e sull’hammam privato. Lo sconto del 10% vale anche per il Rituale Alcazar.',
    'Bei Direktbuchung Ihres Aufenthalts im Le Grand Alcazar erhalten Sie 10\xa0% Rabatt auf Massagen und das private Hamam. Der Rabatt von 10\xa0% gilt auch für das Alcazar-Ritual.',
    'عند حجز إقامتكم مباشرة لدى لو غراند ألكازار، تستفيدون من خصم 10% على التدليك والحمام المغربي الخاص. يشمل خصم 10% طقوس ألكازار أيضًا.',
    '直接向 Le Grand Alcazar 预订住宿，按摩与私人摩洛哥蒸汽浴均可享受9折优惠。 Alcazar 尊享仪式同样享受9折优惠。',
    'Le Grand Alcazar에 숙박을 직접 예약하시면 마사지와 프라이빗 하맘을 10% 할인해 드립니다. 알카사르 리추얼에도 10% 할인이 적용됩니다.',
    'При прямом бронировании проживания в Le Grand Alcazar вы получаете скидку 10% на массаж и индивидуальный хаммам. Скидка 10% действует и на ритуал «Алькасар».'),
   desc_short=_t(
    'Profitez de ce tarif privilégié en réservant votre séjour en direct.',
    'Book your stay directly to enjoy this special rate.',
    'Reserve su estancia directamente para disfrutar de esta tarifa especial.',
    'Prenotate direttamente il soggiorno per usufruire di questa tariffa speciale.',
    'Buchen Sie Ihren Aufenthalt direkt und genießen Sie diesen Vorzugspreis.',
    'احجزوا إقامتكم مباشرة للاستفادة من هذا السعر الخاص.',
    '直接预订住宿，即可享受专属优惠。',
    '숙박을 직접 예약하시면 특별 요금이 적용됩니다.',
    'Забронируйте проживание напрямую, чтобы воспользоваться специальным тарифом.')),
 dict(key='exclusive_offers', icon='pv_star',
   title=_t('Offres exclusives', 'Exclusive Offers', 'Ofertas exclusivas', 'Offerte esclusive', 'Exklusive Angebote',
             'عروض حصرية', '专属优惠', '독점 혜택', 'Эксклюзивные предложения'),
   desc=_t(
     "Accédez à des offres et attentions spécialement réservées aux voyageurs qui choisissent de réserver directement.",
     "Gain access to offers and attentions reserved specially for travellers who choose to book direct.",
     "Acceda a ofertas y atenciones reservadas especialmente para los viajeros que eligen reservar en directo.",
     "Accedete a offerte e attenzioni riservate in modo speciale ai viaggiatori che scelgono di prenotare direttamente.",
     "Erhalten Sie Zugang zu Angeboten und Aufmerksamkeiten, die speziell für Reisende reserviert sind, die sich für die Direktbuchung entscheiden.",
     "استفيدوا من عروض واهتمامات مخصصة للمسافرين الذين يختارون الحجز المباشر.",
     "尊享专为选择直接预订的旅客精心准备的优惠与礼遇。",
     "다이렉트 예약을 선택한 여행객만을 위한 특별한 혜택과 세심한 배려를 누리실 수 있습니다.",
     "Получите доступ к предложениям и знакам внимания, предназначенным специально для гостей, выбравших прямое бронирование."),
   desc_short=_t(
     "Des offres et attentions réservées aux voyageurs qui réservent en direct.",
     "Offers and attentions reserved for travellers who book direct.",
     "Ofertas y atenciones reservadas a quienes reservan en directo.",
     "Offerte e attenzioni riservate a chi prenota direttamente.",
     "Angebote und Aufmerksamkeiten für Gäste, die direkt buchen.",
     "عروض واهتمامات مخصصة للمسافرين الذين يحجزون مباشرة.",
     "专为直接预订的旅客呈献的优惠与礼遇。",
     "다이렉트 예약 고객만을 위한 혜택과 세심한 배려.",
     "Предложения и внимание, предназначенные для гостей с прямым бронированием.")),
 dict(key='concierge', icon='pv_concierge',
   title=_t('Conciergerie personnalisée', 'Personalised Concierge', 'Conserjería personalizada',
             'Concierge personalizzato', 'Persönlicher Concierge-Service', 'خدمة كونسيرج شخصية',
             '专属礼宾礼遇', '맞춤형 컨시어지', 'Персональный консьерж'),
   desc=_t(
     "Avant même votre arrivée, notre équipe vous accompagne dans l’organisation de votre séjour, de vos découvertes et de vos expériences à Fès.",
     "Even before your arrival, our team assists you in organizing your stay, your discoveries and your experiences in Fez.",
     "Incluso antes de su llegada, nuestro equipo le acompaña en la organización de su estancia, sus descubrimientos y sus experiencias en Fez.",
     "Ancor prima del vostro arrivo, il nostro team vi accompagna nell’organizzazione del soggiorno, delle vostre scoperte e delle vostre esperienze a Fès.",
     "Schon vor Ihrer Ankunft unterstützt Sie unser Team bei der Organisation Ihres Aufenthalts, Ihrer Entdeckungen und Ihrer Erlebnisse in Fès.",
     "حتى قبل وصولكم، يرافقكم فريقنا في تنظيم إقامتكم واكتشافاتكم وتجاربكم في فاس.",
     "早在您抵达之前，我们的团队便会协助您安排行程、探索发现与非斯的独特体验。",
     "도착 전부터 저희 팀이 체류 일정과 페스에서의 발견, 경험을 세심하게 함께 준비해 드립니다.",
     "Еще до вашего приезда наша команда поможет организовать ваше пребывание, открытия и впечатления в Фесе."),
   desc_short=_t(
     "Notre équipe vous accompagne dès avant votre arrivée pour organiser votre séjour.",
     "Our team assists you from before your arrival to organise your stay.",
     "Nuestro equipo le acompaña desde antes de su llegada para organizar su estancia.",
     "Il nostro team vi accompagna già prima del vostro arrivo per organizzare il soggiorno.",
     "Unser Team unterstützt Sie schon vor Ihrer Ankunft bei der Organisation.",
     "يرافقكم فريقنا قبل وصولكم لتنظيم إقامتكم.",
     "我们的团队在您抵达前即为您安排行程。",
     "저희 팀이 도착 전부터 체류 일정을 준비해 드립니다.",
     "Наша команда поможет организовать ваше пребывание еще до приезда.")),
 # 9e avantage — ajouté par le cahier « LOT CONSOLIDÉ DE FINALISATION COMMERCIALE » §1 (30/11/2026).
 # NOTE DE PRODUCTION : le cahier demande d'utiliser les dates saisonnières réelles déjà
 # communiquées dans le projet et interdit explicitement d'en inventer. Seule donnée trouvée à ce
 # stade : « haute saison dès le 15/03/2027 » dans un contrat agences 2027 — insuffisant pour fixer
 # un calendrier complet basse/moyenne/haute saison. En attendant la confirmation d'Othmane, la
 # condition est formulée ici de façon qualitative (« hors haute saison ») plutôt qu'avec des dates
 # chiffrées inventées. Point signalé dans les points bloquants de la livraison finale.
 dict(key='airport_transfer', icon='pv_transfer',
   title=_t('Transfert aéroport offert', 'Complimentary Airport Transfer', 'Traslado al aeropuerto de cortesía',
             'Transfer aeroportuale in omaggio', 'Kostenloser Flughafentransfer', 'نقل مجاني من/إلى المطار',
             '免费机场接送', '공항 셔틀 무료 제공', 'Бесплатный трансфер из аэропорта'),
   desc=with_transfer_confirm(_t(
     "Pour tout séjour de 3 nuits ou plus réservé en direct, avec une date d’arrivée en dehors de la haute saison, bénéficiez d’un transfert aéroport offert (trajet aller uniquement, un transfert par réservation). Cumulable avec les autres Privilèges Alcazar.",
     "For any stay of 3 nights or more booked directly, with an arrival date outside high season, enjoy a complimentary airport transfer (one-way only, one transfer per booking). Can be combined with the other Alcazar Privileges.",
     "Para toda estancia de 3 noches o más reservada en directo, con una fecha de llegada fuera de temporada alta, disfrute de un traslado al aeropuerto de cortesía (solo trayecto de ida, un traslado por reserva). Acumulable con los demás Privilegios Alcazar.",
     "Per qualsiasi soggiorno di 3 notti o più prenotato direttamente, con data di arrivo al di fuori dell’alta stagione, beneficiate di un transfer aeroportuale in omaggio (solo andata, un transfer per prenotazione). Cumulabile con gli altri Privilegi Alcazar.",
     "Für jeden direkt gebuchten Aufenthalt ab 3 Nächten mit einem Ankunftsdatum außerhalb der Hochsaison erhalten Sie einen kostenlosen Flughafentransfer (nur Hinfahrt, ein Transfer pro Buchung). Kombinierbar mit den anderen Alcazar-Privilegien.",
     "لكل إقامة من 3 ليالٍ فأكثر محجوزة مباشرة، وبتاريخ وصول خارج موسم الذروة، استفيدوا من نقل مجاني من المطار (اتجاه واحد فقط، نقل واحد لكل حجز). يمكن الجمع بينه وبين باقي امتيازات Alcazar.",
     "凡直接预订3晚及以上、抵达日期不在旺季的住宿，均可享受免费机场接送服务（仅限单程，每笔预订限一次）。可与其他Alcazar尊享礼遇叠加使用。",
     "다이렉트로 3박 이상 예약하시고 도착일이 성수기가 아닌 경우, 공항 셔틀을 무료로 제공해 드립니다(편도 1회, 예약당 1회 한정). 다른 Alcazar 특전과 함께 이용하실 수 있습니다.",
     "При прямом бронировании проживания на 3 ночи и более с датой заезда вне высокого сезона вы получаете бесплатный трансфер из аэропорта (только в одну сторону, один трансфер на одно бронирование). Можно сочетать с другими привилегиями Alcazar.")),
   desc_short=_t(
     "Dès 3 nuits réservées en direct, hors haute saison : transfert aéroport offert (aller, 1 par réservation).",
     "From 3 nights booked direct, outside high season: complimentary airport transfer (one-way, 1 per booking).",
     "Desde 3 noches reservadas en directo, fuera de temporada alta: traslado al aeropuerto de cortesía (ida, 1 por reserva).",
     "Da 3 notti prenotate direttamente, fuori alta stagione: transfer aeroportuale in omaggio (andata, 1 per prenotazione).",
     "Ab 3 direkt gebuchten Nächten, außerhalb der Hochsaison: kostenloser Flughafentransfer (Hinfahrt, 1 pro Buchung).",
     "ابتداءً من 3 ليالٍ محجوزة مباشرة، خارج موسم الذروة: نقل مجاني من المطار (اتجاه واحد، نقل واحد لكل حجز).",
     "直接预订3晚起，非旺季期间：免费机场接送（单程，每笔预订1次）。",
     "다이렉트 3박 이상, 비성수기: 공항 셔틀 무료 제공(편도, 예약당 1회).",
     "От 3 ночей при прямом бронировании, вне высокого сезона: бесплатный трансфер из аэропорта (в одну сторону, 1 на бронирование).")),
]

CTA_PRIMARY = _t('Réserver mon séjour', 'Book My Stay', 'Reservar mi estancia', 'Prenotare il mio soggiorno',
                  'Meinen Aufenthalt buchen', 'احجز إقامتي', '预订我的行程', '내 숙박 예약하기',
                  'Забронировать мое проживание')

CTA_SECONDARY = _t('Vous avez trouvé un meilleur tarif ? Contactez-nous.', 'Found a better rate? Contact us.',
                    '¿Ha encontrado una tarifa mejor? Contáctenos.', 'Avete trovato una tariffa migliore? Contattateci.',
                    'Einen besseren Preis gefunden? Kontaktieren Sie uns.', 'هل وجدتم سعرًا أفضل؟ تواصلوا معنا.',
                    '发现更优惠的价格？请联系我们。', '더 나은 요금을 찾으셨나요? 저희에게 연락해 주세요.',
                    'Нашли более выгодную цену? Свяжитесь с нами.')

# ---------------------------------------------------------------------------
# Conditions de la garantie d'alignement tarifaire (cahier §6)
# ---------------------------------------------------------------------------

GUARANTEE_TITLE = _t('Notre garantie d’alignement tarifaire', 'Our Price Match Guarantee',
                      'Nuestra garantía de alineación tarifaria', 'La nostra garanzia di allineamento tariffario',
                      'Unsere Preisanpassungsgarantie', 'ضمان مطابقة السعر لدينا', '我们的价格匹配保证',
                      '저희의 가격 매칭 보장', 'Наша гарантия соответствия цены')

GUARANTEE_INTRO = _t(
 "Si vous trouvez un tarif public inférieur sur une autre plateforme de réservation, contactez notre équipe avant de confirmer votre séjour.",
 "If you find a lower public rate on another booking platform, contact our team before confirming your stay.",
 "Si encuentra una tarifa pública inferior en otra plataforma de reservas, contacte con nuestro equipo antes de confirmar su estancia.",
 "Se trovate una tariffa pubblica inferiore su un’altra piattaforma di prenotazione, contattate il nostro team prima di confermare il soggiorno.",
 "Wenn Sie auf einer anderen Buchungsplattform einen niedrigeren öffentlichen Preis finden, kontaktieren Sie unser Team, bevor Sie Ihren Aufenthalt bestätigen.",
 "إذا وجدتم سعرًا عامًا أقل على منصة حجز أخرى، تواصلوا مع فريقنا قبل تأكيد إقامتكم.",
 "若您在其他预订平台发现更低的公开价格，请在确认入住前联系我们的团队。",
 "다른 예약 플랫폼에서 더 낮은 공개 요금을 발견하신 경우, 숙박을 확정하기 전에 저희 팀으로 연락해 주세요.",
 "Если вы нашли более низкую публичную цену на другой платформе бронирования, свяжитесь с нашей командой до подтверждения проживания.")

GUARANTEE_LEAD = _t(
 "Notre garantie s’applique aux offres disponibles et vérifiables portant sur :",
 "Our guarantee applies to available and verifiable offers for:",
 "Nuestra garantía se aplica a las ofertas disponibles y verificables relativas a:",
 "La nostra garanzia si applica alle offerte disponibili e verificabili relative a:",
 "Unsere Garantie gilt für verfügbare und nachprüfbare Angebote mit:",
 "يسري ضماننا على العروض المتاحة والقابلة للتحقق والمتعلقة بـ:",
 "我们的保证适用于以下条件均可核实的有效报价：",
 "본 보장은 다음 조건이 모두 확인 가능한 유효한 공개 요금에 적용됩니다:",
 "Наша гарантия распространяется на доступные и проверяемые предложения, совпадающие по:")

GUARANTEE_BULLETS = [
 _t('Le même type de chambre ou de suite.', 'The same room or suite type.', 'El mismo tipo de habitación o suite.',
    'Lo stesso tipo di camera o suite.', 'Demselben Zimmer- oder Suitentyp.', 'نفس نوع الغرفة أو الجناح.',
    '相同的客房或套房类型。', '동일한 객실 또는 스위트 유형.', 'Тому же типу номера или люкса.'),
 _t('Les mêmes dates de séjour.', 'The same stay dates.', 'Las mismas fechas de estancia.',
    'Le stesse date di soggiorno.', 'Denselben Aufenthaltsdaten.', 'نفس تواريخ الإقامة.',
    '相同的入住日期。', '동일한 숙박 날짜.', 'Тем же датам проживания.'),
 _t('Le même nombre de voyageurs.', 'The same number of travellers.', 'El mismo número de viajeros.',
    'Lo stesso numero di viaggiatori.', 'Derselben Anzahl an Reisenden.', 'نفس عدد المسافرين.',
    '相同的旅客人数。', '동일한 투숙객 수.', 'Тому же количеству гостей.'),
 _t('Les mêmes prestations incluses.', 'The same included services.', 'Los mismos servicios incluidos.',
    'Gli stessi servizi inclusi.', 'Denselben inkludierten Leistungen.', 'نفس الخدمات المشمولة.',
    '相同的附加服务内容。', '동일하게 포함된 서비스.', 'Тем же включённым услугам.'),
 _t('Les mêmes conditions de paiement et d’annulation.', 'The same payment and cancellation conditions.',
    'Las mismas condiciones de pago y cancelación.', 'Le stesse condizioni di pagamento e cancellazione.',
    'Denselben Zahlungs- und Stornierungsbedingungen.', 'نفس شروط الدفع والإلغاء.',
    '相同的付款与取消条款。', '동일한 결제 및 취소 조건.', 'Тем же условиям оплаты и отмены.'),
 _t('Un prix total comparable, taxes et frais compris.', 'A comparable total price, taxes and fees included.',
    'Un precio total comparable, impuestos y tasas incluidos.', 'Un prezzo totale comparabile, tasse e spese incluse.',
    'Einem vergleichbaren Gesamtpreis, Steuern und Gebühren inbegriffen.', 'سعر إجمالي مماثل، شاملاً الضرائب والرسوم.',
    '总价（含税费）相当。', '세금 및 수수료를 포함한 비교 가능한 총 금액.', 'Сопоставимой итоговой цене, включая налоги и сборы.'),
]

GUARANTEE_EXCLUSIONS = _t(
 "Les tarifs privés, les offres réservées aux membres, les codes promotionnels personnels, les programmes de fidélité et les offres incluses dans des forfaits ne sont pas couverts par cette garantie.",
 "Private rates, member-only offers, personal promotional codes, loyalty programs and package-included offers are not covered by this guarantee.",
 "Las tarifas privadas, las ofertas reservadas a miembros, los códigos promocionales personales, los programas de fidelidad y las ofertas incluidas en paquetes no están cubiertos por esta garantía.",
 "Le tariffe private, le offerte riservate ai membri, i codici promozionali personali, i programmi fedeltà e le offerte incluse nei pacchetti non sono coperti da questa garanzia.",
 "Private Tarife, Angebote nur für Mitglieder, persönliche Rabattcodes, Treueprogramme und in Pauschalangeboten enthaltene Angebote sind von dieser Garantie ausgeschlossen.",
 "لا يشمل هذا الضمان الأسعار الخاصة، والعروض المخصصة للأعضاء، وأكواد الخصم الشخصية، وبرامج الولاء، والعروض المدرجة ضمن باقات.",
 "私人协议价、会员专属优惠、个人促销码、忠诚度计划及套餐内含的优惠不在本保证范围内。",
 "비공개 요금, 회원 전용 혜택, 개인 프로모션 코드, 로열티 프로그램 및 패키지에 포함된 요금은 본 보장 대상에서 제외됩니다.",
 "Частные тарифы, предложения только для участников программ, персональные промокоды, программы лояльности и предложения, включённые в пакеты, не покрываются данной гарантией.")

GUARANTEE_VERIFICATION = _t(
 "Toute demande est soumise à vérification et à confirmation par notre équipe de réservation.",
 "Every request is subject to verification and confirmation by our reservations team.",
 "Toda solicitud está sujeta a verificación y confirmación por parte de nuestro equipo de reservas.",
 "Ogni richiesta è soggetta a verifica e conferma da parte del nostro team prenotazioni.",
 "Jede Anfrage unterliegt der Prüfung und Bestätigung durch unser Reservierungsteam.",
 "يخضع كل طلب للتحقق والتأكيد من قبل فريق الحجوزات لدينا.",
 "所有申请均需经我们预订团队核实并确认。",
 "모든 요청은 저희 예약팀의 확인 및 승인을 거칩니다.",
 "Каждый запрос подлежит проверке и подтверждению нашей командой по бронированию.")

GUARANTEE_CLOSING = _t(
 "En réservant directement, vous bénéficiez également des Privilèges Alcazar.",
 "By booking directly, you also enjoy the Alcazar Privileges.",
 "Al reservar directamente, también disfruta de los Privilegios Alcazar.",
 "Prenotando direttamente, beneficiate anche dei Privilegi Alcazar.",
 "Bei einer Direktbuchung profitieren Sie zudem von den Alcazar-Privilegien.",
 "بالحجز المباشر، تستفيدون أيضًا من امتيازات Alcazar.",
 "直接预订的同时，您仍可享受Alcazar尊享礼遇。",
 "다이렉트로 예약하시면 Alcazar 특전도 함께 누리실 수 있습니다.",
 "Бронируя напрямую, вы также пользуетесь привилегиями Alcazar.")

# Ajout cahier « LOT CONSOLIDÉ » §1 : précision sur le caractère non automatique de la garantie
# et sur la possibilité d'une dérogation exceptionnelle de l'équipe sur une offre par ailleurs exclue.
GUARANTEE_NOTE = _t(
 "À titre exceptionnel, notre équipe peut accorder un alignement sur une offre par ailleurs exclue de cette garantie. Cette garantie ne donne lieu à aucune comparaison ni remboursement automatique.",
 "On an exceptional basis, our team may grant a price match on an offer otherwise excluded from this guarantee. This guarantee does not result in any automatic comparison or refund.",
 "De manera excepcional, nuestro equipo puede conceder una alineación sobre una oferta por lo demás excluida de esta garantía. Esta garantía no da lugar a ninguna comparación ni reembolso automático.",
 "In via eccezionale, il nostro team può concedere un allineamento su un'offerta altrimenti esclusa da questa garanzia. Questa garanzia non comporta alcun confronto o rimborso automatico.",
 "Ausnahmsweise kann unser Team eine Preisanpassung für ein ansonsten von dieser Garantie ausgeschlossenes Angebot gewähren. Diese Garantie führt zu keinem automatischen Vergleich oder keiner automatischen Rückerstattung.",
 "بصفة استثنائية، يمكن لفريقنا منح مطابقة سعرية على عرض مستبعد أصلاً من هذا الضمان. لا يترتب عن هذا الضمان أي مقارنة أو استرداد تلقائي.",
 "在特殊情况下，我们的团队可对原本不在本保证范围内的报价给予价格匹配。本保证不涉及任何自动比价或自动退款。",
 "예외적으로 저희 팀은 본 보장에서 제외된 요금에 대해서도 가격 매칭을 허용할 수 있습니다. 본 보장은 자동 비교나 자동 환불을 수반하지 않습니다.",
 "В исключительных случаях наша команда может предоставить соответствие цены по предложению, которое в иных случаях исключено из этой гарантии. Данная гарантия не предполагает автоматического сравнения или автоматического возврата средств.")

# ---------------------------------------------------------------------------
# Parcours de demande d'alignement tarifaire (cahier §7)
# ---------------------------------------------------------------------------

WA_CTA = _t('Demander un alignement tarifaire', 'Request a Price Match', 'Solicitar una alineación tarifaria',
            'Richiedere un allineamento tariffario', 'Preisanpassung anfragen', 'طلب مطابقة السعر',
            '申请价格匹配', '가격 매칭 요청하기', 'Запросить соответствие цены')

WA_MESSAGE = _t(
 "Bonjour, je souhaite réserver directement au Grand Alcazar et j’ai trouvé un tarif plus avantageux sur une autre plateforme. Pourriez-vous vérifier si je peux bénéficier de votre garantie d’alignement tarifaire ?",
 "Hello, I would like to book directly with Le Grand Alcazar and I found a better rate on another platform. Could you please check whether I can benefit from your Price Match Guarantee?",
 "Hola, deseo reservar directamente con Le Grand Alcazar y he encontrado una tarifa más ventajosa en otra plataforma. ¿Podrían verificar si puedo beneficiarme de su garantía de alineación tarifaria?",
 "Buongiorno, desidero prenotare direttamente con Le Grand Alcazar e ho trovato una tariffa più vantaggiosa su un’altra piattaforma. Potreste verificare se posso beneficiare della vostra garanzia di allineamento tariffario?",
 "Guten Tag, ich möchte direkt bei Le Grand Alcazar buchen und habe auf einer anderen Plattform einen günstigeren Preis gefunden. Könnten Sie bitte prüfen, ob ich von Ihrer Preisanpassungsgarantie profitieren kann?",
 "مرحبًا، أرغب في الحجز مباشرة لدى Le Grand Alcazar، وقد وجدت سعرًا أفضل على منصة أخرى. هل يمكنكم التحقق مما إذا كان بإمكاني الاستفادة من ضمان مطابقة السعر لديكم؟",
 "您好，我想直接向Le Grand Alcazar预订，但在另一平台上发现了更优惠的价格。请问能否帮我核实是否可以享受贵方的价格匹配保证？",
 "안녕하세요, Le Grand Alcazar에 다이렉트로 예약하고 싶은데 다른 플랫폼에서 더 나은 요금을 발견했습니다. 가격 매칭 보장을 받을 수 있는지 확인해 주실 수 있을까요?",
 "Здравствуйте, я хотел(а) бы забронировать номер напрямую в Le Grand Alcazar, но нашёл(нашла) более выгодную цену на другой платформе. Не могли бы вы проверить, могу ли я воспользоваться вашей гарантией соответствия цены?")

PRICE_MATCH_CATEGORY = _t('Demande d’alignement tarifaire', 'Price match request', 'Solicitud de alineación tarifaria',
                       'Richiesta di allineamento tariffario', 'Anfrage zur Preisanpassung', 'طلب مطابقة السعر',
                       '价格匹配申请', '가격 매칭 요청', 'Запрос на соответствие цены')

# ---------------------------------------------------------------------------
# Bandeau compact page d'accueil (cahier §9) — 4 avantages (libellés propres au bandeau)
# ---------------------------------------------------------------------------

BANNER_TITLE = _t('Réservez en direct, profitez de nos privilèges.', 'Book direct, enjoy our privileges.',
                   'Reserve en directo y disfrute de nuestros privilegios.', 'Prenotate direttamente e godetevi i nostri privilegi.',
                   'Buchen Sie direkt und genießen Sie unsere Privilegien.', 'احجزوا مباشرة واستمتعوا بامتيازاتنا.',
                   '直接预订，尊享我们的专属礼遇。', '다이렉트로 예약하고 저희의 특전을 누려보세요.',
                   'Бронируйте напрямую и получайте наши привилегии.')

BANNER_ITEMS = [
 dict(icon='pv_pricematch', text=_t('Garantie d’alignement tarifaire.', 'Price Match Guarantee.',
      'Garantía de alineación tarifaria.', 'Garanzia di allineamento tariffario.', 'Preisanpassungsgarantie.',
      'ضمان مطابقة السعر.', '价格匹配保证。', '가격 매칭 보장.', 'Гарантия соответствия цены.')),
 dict(icon='pv_transfer', text=_t('Transfert aéroport offert dès 3 nuits, sous conditions.',
      'Complimentary airport transfer from 3 nights, conditions apply.',
      'Traslado al aeropuerto de cortesía desde 3 noches, bajo condiciones.',
      'Transfer aeroportuale in omaggio da 3 notti, con condizioni.',
      'Kostenloser Flughafentransfer ab 3 Nächten, unter bestimmten Bedingungen.',
      'نقل مجاني من المطار ابتداءً من 3 ليالٍ، وفق شروط.', '住满3晚起可享受免费机场接送（附条件）。',
      '3박 이상 시 조건부로 공항 셔틀 무료 제공.', 'Бесплатный трансфер из аэропорта от 3 ночей, при соблюдении условий.')),
 dict(icon='pv_earlyin', text=_t('Arrivée anticipée et départ tardif selon disponibilité.',
      'Early check-in and late check-out, subject to availability.',
      'Entrada anticipada y salida tardía según disponibilidad.',
      'Check-in anticipato e check-out posticipato in base alla disponibilità.',
      'Früher Check-in und später Check-out je nach Verfügbarkeit.',
      'تسجيل وصول مبكر ومغادرة متأخرة حسب التوفر.', '视情况提前入住及延迟退房。',
      '객실 상황에 따른 얼리 체크인 및 레이트 체크아웃.', 'Ранний заезд и поздний выезд при наличии номеров.')),
 dict(icon='pv_massage', text=_t(
    '10\xa0% de réduction sur les massages et le hammam.',
    '10% off massages and hammam.',
    '10\xa0% de descuento en masajes y hammam.',
    '10% di sconto su massaggi e hammam.',
    '10\xa0% Rabatt auf Massagen und Hamam.',
    'خصم 10% على التدليك والحمام المغربي.',
    '按摩及摩洛哥蒸汽浴享9折优惠。',
    '마사지 및 하맘 10% 할인.',
    'Скидка 10% на массаж и хаммам.')),
]

LINK_DISCOVER_ALL = _t('Découvrir tous nos privilèges', 'Discover all our privileges',
                        'Descubra todos nuestros privilegios', 'Scoprite tutti i nostri privilegi',
                        'Entdecken Sie alle unsere Privilegien', 'اكتشفوا جميع امتيازاتنا',
                        '探索我们所有的尊享礼遇', '모든 특전 살펴보기', 'Откройте для себя все наши привилегии')

# ---------------------------------------------------------------------------
# Bandeau catalogue Suites & Chambres (cahier §11)
# ---------------------------------------------------------------------------

CATALOG_TEXT = _t(
 "Réservez directement auprès de notre maison et profitez de notre garantie d’alignement tarifaire ainsi que des Privilèges Alcazar.",
 "Book directly with our house and enjoy our Price Match Guarantee as well as the Alcazar Privileges.",
 "Reserve directamente con nuestra casa y disfrute de nuestra garantía de alineación tarifaria, además de los Privilegios Alcazar.",
 "Prenotate direttamente con la nostra maison e beneficiate della nostra garanzia di allineamento tariffario oltre che dei Privilegi Alcazar.",
 "Buchen Sie direkt bei uns und genießen Sie unsere Preisanpassungsgarantie sowie die Alcazar-Privilegien.",
 "احجزوا مباشرة لدى دارنا واستفيدوا من ضمان مطابقة السعر لدينا وكذلك من امتيازات Alcazar.",
 "直接向我们预订，即可享受我们的价格匹配保证及Alcazar尊享礼遇。",
 "저희 리아드에 다이렉트로 예약하시고 가격 매칭 보장은 물론 Alcazar 특전까지 누려보세요.",
 "Бронируйте напрямую у нас и пользуйтесь нашей гарантией соответствия цены, а также привилегиями Alcazar.")

LINK_DISCOVER = _t('Découvrir nos privilèges', 'Discover our privileges', 'Descubra nuestros privilegios',
                    'Scoprite i nostri privilegi', 'Entdecken Sie unsere Privilegien', 'اكتشفوا امتيازاتنا',
                    '探索我们的尊享礼遇', '특전 살펴보기', 'Откройте для себя наши привилегии')

# ---------------------------------------------------------------------------
# Encart compact des 14 fiches chambres (cahier §12) — 5 avantages, liens dédiés
# ---------------------------------------------------------------------------

ROOM_CARD_ITEMS = ['price_match', 'welcome_tea', 'upgrade', None, 'massage_discount']  # None -> early+late combinés
ROOM_CARD_EARLY_LATE = BANNER_ITEMS[2]['text']  # réutilise le libellé combiné du bandeau d'accueil

LINK_DISCOVER_BENEFITS = _t('Découvrir tous nos avantages', 'Discover all our benefits',
                             'Descubra todas nuestras ventajas', 'Scoprite tutti i nostri vantaggi',
                             'Entdecken Sie alle unsere Vorteile', 'اكتشفوا جميع مزايانا',
                             '探索我们所有的专属礼遇', '모든 혜택 살펴보기', 'Откройте для себя все наши преимущества')

LINK_BETTER_RATE = _t('Vous avez trouvé un meilleur tarif ?', 'Found a better rate?',
                       '¿Ha encontrado una tarifa mejor?', 'Avete trovato una tariffa migliore?',
                       'Einen besseren Preis gefunden?', 'هل وجدتم سعرًا أفضل؟',
                       '发现更优惠的价格？', '더 나은 요금을 찾으셨나요?', 'Нашли более выгодную цену?')

# ---------------------------------------------------------------------------
# Page Offres & Séjours (cahier §13)
# ---------------------------------------------------------------------------

OFFERS_SURTITLE = _t('DES ATTENTIONS QUI FONT LA DIFFÉRENCE', 'ATTENTIONS THAT MAKE THE DIFFERENCE',
                      'ATENCIONES QUE MARCAN LA DIFERENCIA', 'ATTENZIONI CHE FANNO LA DIFFERENZA',
                      'AUFMERKSAMKEITEN, DIE DEN UNTERSCHIED MACHEN', 'اهتمامات تصنع الفرق',
                      '成就非凡体验的用心细节', '차이를 만드는 세심한 배려', 'ВНИМАНИЕ К ДЕТАЛЯМ, КОТОРОЕ ИМЕЕТ ЗНАЧЕНИЕ')

OFFERS_TITLE = _t('Votre séjour, autrement.', 'Your stay, reimagined.', 'Su estancia, de otra manera.',
                   'Il vostro soggiorno, in un altro modo.', 'Ihr Aufenthalt, anders erlebt.',
                   'إقامتكم، بأسلوب مختلف.', '换种方式，体验您的旅程。', '다르게 경험하는 당신의 체류.',
                   'Ваше пребывание, по-новому.')

OFFERS_TEXT = _t(
    'Chaque voyage est unique. Au Grand Alcazar, nous croyons qu’un séjour se compose au gré de vos envies, entre découvertes culturelles, plaisirs gastronomiques et instants de bien-être.\n\nEn réservant directement auprès de notre maison, vous bénéficiez des Privilèges Alcazar\xa0: un ensemble d’avantages exclusifs, pensés pour rendre votre expérience encore plus personnelle.\n\nProfitez de notre garantie d’alignement tarifaire, d’un accueil autour d’un thé marocain, de 10\xa0% de réduction sur nos massages et le hammam et d’attentions privilégiées tout au long de votre séjour.\n\nSelon les disponibilités, nous serons également heureux de vous proposer un surclassement, une arrivée anticipée ou un départ tardif.\n\nNotre équipe reste à votre disposition pour imaginer avec vous une escapade à deux, un séjour en famille ou une immersion dans les traditions fassies.',
    'Every journey is unique. At Le Grand Alcazar, we believe a stay should be composed to your own desires — cultural discoveries, culinary pleasures and moments of wellness.\n\nBy booking directly with our house, you enjoy the Alcazar Privileges: a set of exclusive benefits designed to make your experience even more personal.\n\nEnjoy our Price Match Guarantee, a welcome with Moroccan tea, 10% off our massages and hammam, and privileged attention throughout your stay.\n\nSubject to availability, we will also be delighted to offer you an upgrade, an early check-in or a late check-out.\n\nOur team remains at your disposal to imagine, together with you, a romantic escape, a family stay or an immersion in Fassi traditions.',
    'Cada viaje es único. En Le Grand Alcazar, creemos que una estancia debe componerse según sus deseos, entre descubrimientos culturales, placeres gastronómicos e instantes de bienestar.\n\nAl reservar directamente con nuestra casa, disfruta de los Privilegios Alcazar: un conjunto de ventajas exclusivas pensadas para hacer su experiencia aún más personal.\n\nDisfrute de nuestra garantía de alineación tarifaria, de una bienvenida con té marroquí, de un 10\xa0% de descuento en nuestros masajes y en el hammam y de atenciones privilegiadas durante toda su estancia.\n\nSegún disponibilidad, también tendremos el placer de ofrecerle una mejora de categoría, una entrada anticipada o una salida tardía.\n\nNuestro equipo permanece a su disposición para imaginar junto a usted una escapada en pareja, una estancia en familia o una inmersión en las tradiciones fasíes.',
    'Ogni viaggio è unico. A Le Grand Alcazar crediamo che un soggiorno debba comporsi secondo i vostri desideri, tra scoperte culturali, piaceri gastronomici e momenti di benessere.\n\nPrenotando direttamente con la nostra maison, beneficiate dei Privilegi Alcazar: un insieme di vantaggi esclusivi pensati per rendere la vostra esperienza ancora più personale.\n\nApprofittate della nostra garanzia di allineamento tariffario, di un’accoglienza con tè marocchino, del 10% di sconto sui nostri massaggi e sull’hammam e di attenzioni privilegiate per tutto il soggiorno.\n\nIn base alla disponibilità, saremo inoltre lieti di proporvi un upgrade, un check-in anticipato o un check-out posticipato.\n\nIl nostro team resta a vostra disposizione per immaginare insieme una fuga romantica, un soggiorno in famiglia o un’immersione nelle tradizioni fassi.',
    'Jede Reise ist einzigartig. Im Le Grand Alcazar glauben wir, dass sich ein Aufenthalt nach Ihren eigenen Wünschen gestalten sollte – zwischen kulturellen Entdeckungen, kulinarischen Genüssen und Momenten des Wohlbefindens.\n\nIndem Sie direkt bei unserem Haus buchen, genießen Sie die Alcazar-Privilegien: eine Reihe exklusiver Vorteile, die Ihr Erlebnis noch persönlicher machen sollen.\n\nGenießen Sie unsere Preisanpassungsgarantie, einen Empfang mit marokkanischem Tee, 10\xa0% Rabatt auf unsere Massagen und das Hamam und bevorzugte Aufmerksamkeit während Ihres gesamten Aufenthalts.\n\nJe nach Verfügbarkeit bieten wir Ihnen gerne auch ein Upgrade, einen frühen Check-in oder einen späten Check-out an.\n\nUnser Team steht Ihnen gerne zur Verfügung, um gemeinsam mit Ihnen einen romantischen Kurzurlaub, einen Familienaufenthalt oder ein Eintauchen in die fassischen Traditionen zu gestalten.',
    'كل رحلة فريدة من نوعها. في Le Grand Alcazar، نؤمن بأن الإقامة ينبغي أن تُصاغ وفق رغباتكم، بين الاكتشافات الثقافية والمتع الفنية في الطهي ولحظات الاسترخاء.\n\nبالحجز المباشر لدى دارنا، تستفيدون من امتيازات Alcazar: مجموعة من المزايا الحصرية المصممة لجعل تجربتكم أكثر خصوصية.\n\nاستفيدوا من ضمان مطابقة السعر لدينا، واستقبال بشاي مغربي، وخصم 10% على جلسات المساج والحمام المغربي، واهتمام مميز طوال إقامتكم.\n\nحسب التوفر، يسعدنا أيضًا أن نقترح عليكم ترقية، أو تسجيل وصول مبكر، أو مغادرة متأخرة.\n\nيبقى فريقنا في خدمتكم لتصميم إقامة رومانسية ثنائية، أو إقامة عائلية، أو غمرة في التقاليد الفاسية.',
    '每一次旅程都独一无二。在Le Grand Alcazar，我们相信旅居生活应依您的心意而定——文化探索、美食乐趣与养生时光交相辉映。\n\n直接向我们预订，您即可尊享Alcazar礼遇：一系列专属礼遇，让您的体验更添私人韵味。\n\n尽享我们的价格匹配保证、摩洛哥茶式迎宾礼、按摩及摩洛哥蒸汽浴9折优惠，以及贯穿整个旅程的尊贵关怀。\n\n视客房情况而定，我们也乐于为您提供升级、提前入住或延迟退房的安排。\n\n我们的团队随时为您悉心策划浪漫双人之旅、家庭假期，或深入非斯传统文化的沉浸体验。',
    '모든 여정은 특별합니다. Le Grand Alcazar는 문화적 발견, 미식의 즐거움, 그리고 웰니스의 순간들 속에서 당신만의 바람대로 체류가 구성되어야 한다고 믿습니다.\n\n저희 리아드에 다이렉트로 예약하시면 Alcazar 특전을 누리실 수 있습니다. 보다 특별한 경험을 선사하기 위해 마련된 독점 혜택들입니다.\n\n가격 매칭 보장, 모로코식 차로 맞이하는 환영, 마사지 및 하맘 10% 할인, 그리고 체류 내내 이어지는 세심한 배려를 누려보세요.\n\n객실 상황에 따라 업그레이드, 얼리 체크인 또는 레이트 체크아웃도 기꺼이 제안해 드립니다.\n\n저희 팀은 로맨틱한 둘만의 여행, 가족 여행, 또는 페스 전통 속으로의 몰입을 함께 그려드리기 위해 항상 준비되어 있습니다.',
    'Каждое путешествие уникально. В Le Grand Alcazar мы считаем, что отдых должен складываться по вашему собственному желанию — из культурных открытий, гастрономических удовольствий и моментов умиротворения.\n\nБронируя напрямую у нас, вы пользуетесь привилегиями Alcazar: набором эксклюзивных преимуществ, призванных сделать ваш опыт еще более личным.\n\nВоспользуйтесь нашей гарантией соответствия цены, встречей с марокканским чаем, скидкой 10% на массаж и хаммам и особым вниманием на протяжении всего пребывания.\n\nВ зависимости от наличия номеров мы будем также рады предложить вам повышение категории, ранний заезд или поздний выезд.\n\nНаша команда всегда готова помочь вам спланировать романтическое путешествие вдвоем, семейный отдых или погружение в фесские традиции.')

OFFERS_CTA1 = _t('Composer mon séjour.', 'Compose My Stay.', 'Componer mi estancia.', 'Comporre il mio soggiorno.',
                  'Meinen Aufenthalt gestalten.', 'تصميم إقامتي.', '定制我的行程。', '내 체류 구성하기.',
                  'Составить мое пребывание.')

OFFERS_CTA2 = _t('Réserver en direct.', 'Book Direct.', 'Reservar en directo.', 'Prenotate direttamente.', 'Direkt buchen.',
                  'الحجز المباشر.', '直接预订。', '다이렉트 예약.', 'Забронировать напрямую.')

# ---------------------------------------------------------------------------
# Page Bien-être — avantage massages et hammam -10 % (cahier §14)
# ---------------------------------------------------------------------------

WELLNESS_SURTITLE = _t('PRIVILÈGE RÉSERVATION DIRECTE', 'DIRECT BOOKING PRIVILEGE', 'PRIVILEGIO DE RESERVA DIRECTA',
                        'PRIVILEGIO DI PRENOTAZIONE DIRETTA', 'PRIVILEG DER DIREKTBUCHUNG', 'امتياز الحجز المباشر',
                        '直订专属礼遇', '다이렉트 예약 특전', 'ПРИВИЛЕГИЯ ПРЯМОГО БРОНИРОВАНИЯ')

WELLNESS_TITLE = _t('Le privilège de prendre soin de soi.', 'The privilege of taking care of yourself.',
                     'El privilegio de cuidarse.', 'Il privilegio di prendersi cura di sé.',
                     'Das Privileg, sich um sich selbst zu kümmern.', 'امتياز الاعتناء بالذات.',
                     '悉心呵护自己的尊享礼遇。', '스스로를 돌보는 특별한 시간.', 'Привилегия заботы о себе.')

WELLNESS_DISPLAY = _t(
    '10\xa0% de réduction sur les massages et le hammam',
    '10% off massages and hammam',
    '10\xa0% de descuento en masajes y hammam',
    '10% di sconto su massaggi e hammam',
    '10\xa0% Rabatt auf Massagen und Hamam',
    'خصم 10% على التدليك والحمام المغربي',
    '按摩及摩洛哥蒸汽浴享9折优惠',
    '마사지 및 하맘 10% 할인',
    'Скидка 10% на массаж и хаммам')

WELLNESS_TEXT = _t(
    'En réservant votre séjour directement auprès du Grand Alcazar, profitez de 10\xa0% de réduction sur les massages et le hammam privatif. Les 10\xa0% s’appliquent aussi au Rituel Alcazar.',
    'Book your stay directly with Le Grand Alcazar and enjoy 10% off massages and the private hammam. The 10% discount also applies to the Alcazar Ritual.',
    'Reserve su estancia directamente con Le Grand Alcazar y disfrute de un 10\xa0% de descuento en masajes y en el hammam privado. El 10\xa0% de descuento también se aplica al Ritual Alcazar.',
    'Prenotate il soggiorno direttamente presso Le Grand Alcazar per ottenere il 10% di sconto sui massaggi e sull’hammam privato. Lo sconto del 10% vale anche per il Rituale Alcazar.',
    'Bei Direktbuchung Ihres Aufenthalts im Le Grand Alcazar erhalten Sie 10\xa0% Rabatt auf Massagen und das private Hamam. Der Rabatt von 10\xa0% gilt auch für das Alcazar-Ritual.',
    'عند حجز إقامتكم مباشرة لدى لو غراند ألكازار، تستفيدون من خصم 10% على التدليك والحمام المغربي الخاص. يشمل خصم 10% طقوس ألكازار أيضًا.',
    '直接向 Le Grand Alcazar 预订住宿，按摩与私人摩洛哥蒸汽浴均可享受9折优惠。 Alcazar 尊享仪式同样享受9折优惠。',
    'Le Grand Alcazar에 숙박을 직접 예약하시면 마사지와 프라이빗 하맘을 10% 할인해 드립니다. 알카사르 리추얼에도 10% 할인이 적용됩니다.',
    'При прямом бронировании проживания в Le Grand Alcazar вы получаете скидку 10% на массаж и индивидуальный хаммам. Скидка 10% действует и на ритуал «Алькасар».')

RATE_STANDARD_LABEL = _t('Tarif standard', 'Standard rate', 'Tarifa estándar', 'Tariffa standard', 'Standardpreis',
                          'السعر العادي', '标准价', '일반 요금', 'Стандартная цена')

RATE_PRIVILEGE_LABEL = _t('Tarif privilège', 'Privilege rate', 'Tarifa privilegio', 'Tariffa privilegio', 'Privilegpreis',
                           'سعر الامتياز', '专属价', '특전 요금', 'Цена по привилегии')

DUR_30 = _t('30 minutes', '30 minutes', '30 minutos', '30 minuti', '30 Minuten', '30 دقيقة', '30分钟', '30분', '30 минут')
DUR_60 = _t('1 heure', '1 hour', '1 hora', '1 ora', '1 Stunde', 'ساعة واحدة', '1小时', '1시간', '1 час')

# Tarifs : source unique commercial.py
MASSAGE_30_STD, MASSAGE_30_PRIV = C.VALUES['well.m30'], C.VALUES['well.m30_direct']
MASSAGE_60_STD, MASSAGE_60_PRIV = C.VALUES['well.m60'], C.VALUES['well.m60_direct']

WELLNESS_MENTION = _t(
 "Avantage réservé aux clients ayant réservé leur hébergement directement auprès du Grand Alcazar.",
 "Benefit reserved for guests who have booked their accommodation directly with Le Grand Alcazar.",
 "Ventaja reservada a los clientes que hayan reservado su alojamiento directamente con Le Grand Alcazar.",
 "Vantaggio riservato ai clienti che hanno prenotato il proprio soggiorno direttamente con Le Grand Alcazar.",
 "Vorteil vorbehalten Gästen, die ihre Unterkunft direkt bei Le Grand Alcazar gebucht haben.",
 "ميزة مخصصة للنزلاء الذين حجزوا إقامتهم مباشرة لدى Le Grand Alcazar.",
 "此优惠仅限直接向Le Grand Alcazar预订住宿的客人享有。",
 "이 혜택은 Le Grand Alcazar에 다이렉트로 숙박을 예약한 고객에게만 제공됩니다.",
 "Преимущество предоставляется гостям, забронировавшим проживание напрямую в Le Grand Alcazar.")

# Ajustement final (30/11/2026) : bouton reliant le bloc massage au parcours de
# réservation des soins déjà existant (/book-online), demandé par Othmane.
WELLNESS_CTA = _t(
    'Réserver un soin',
    'Book a treatment',
    'Reservar un tratamiento',
    'Prenotare un trattamento',
    'Behandlung buchen',
    'احجزوا جلسة',
    '预约护理',
    '트리트먼트 예약하기',
    'Забронировать процедуру')

# ---------------------------------------------------------------------------
# Footer (cahier §15)
# ---------------------------------------------------------------------------

FOOTER_MENTION = _t('Réservez en direct et bénéficiez des Privilèges Alcazar.', 'Book direct and enjoy the Alcazar Privileges.',
                     'Reserve en directo y disfrute de los Privilegios Alcazar.', 'Prenotate direttamente e approfittate dei Privilegi Alcazar.',
                     'Buchen Sie direkt und genießen Sie die Alcazar-Privilegien.', 'احجزوا مباشرة واستفيدوا من امتيازات Alcazar.',
                     '直接预订，尊享Alcazar礼遇。', '다이렉트로 예약하고 Alcazar 특전을 누리세요.',
                     'Бронируйте напрямую и получайте привилегии Alcazar.')

# ---------------------------------------------------------------------------
# Conditions générales des Privilèges Alcazar (cahier §17) — bullets 1-6 publiques.
# (Le point complémentaire du §17 sur le cumul des offres / gratuité, non encore validé,
#  n'est volontairement PAS publié ici — voir TODO.md, décisions en attente d'Othmane.)
# ---------------------------------------------------------------------------

TERMS_TITLE = _t('Conditions générales des Privilèges Alcazar', 'Alcazar Privileges — General Terms',
                  'Condiciones generales de los Privilegios Alcazar', 'Condizioni generali dei Privilegi Alcazar',
                  'Allgemeine Bedingungen der Alcazar-Privilegien', 'الشروط العامة لامتيازات Alcazar',
                  'Alcazar礼遇一般条款', 'Alcazar 특전 일반 약관', 'Общие условия привилегий Alcazar')

TERMS_BULLETS = [
 _t("Les Privilèges Alcazar sont réservés aux voyageurs ayant effectué leur réservation d’hébergement directement auprès du Grand Alcazar, via son site officiel ou son équipe de réservation, sans intermédiaire.",
    "The Alcazar Privileges are reserved for travellers who have booked their accommodation directly with Le Grand Alcazar, through its official website or its reservations team, without an intermediary.",
    "Los Privilegios Alcazar están reservados a los viajeros que hayan realizado su reserva de alojamiento directamente con Le Grand Alcazar, a través de su sitio web oficial o de su equipo de reservas, sin intermediarios.",
    "I Privilegi Alcazar sono riservati ai viaggiatori che hanno effettuato la prenotazione del proprio soggiorno direttamente con Le Grand Alcazar, tramite il sito ufficiale o il team prenotazioni, senza intermediari.",
    "Die Alcazar-Privilegien sind Reisenden vorbehalten, die ihre Unterkunft direkt bei Le Grand Alcazar gebucht haben – über die offizielle Website oder das Reservierungsteam, ohne Vermittler.",
    "امتيازات Alcazar مخصصة للمسافرين الذين أتمّوا حجز إقامتهم مباشرة لدى Le Grand Alcazar، عبر موقعه الرسمي أو فريق الحجوزات، دون وسيط.",
    "Alcazar礼遇仅适用于通过官方网站或预订团队、无中间商直接向Le Grand Alcazar预订住宿的旅客。",
    "Alcazar 특전은 공식 웹사이트 또는 예약팀을 통해 중개 없이 직접 Le Grand Alcazar에 숙박을 예약한 여행객에게만 제공됩니다.",
    "Привилегии Alcazar предоставляются путешественникам, забронировавшим проживание напрямую в Le Grand Alcazar — через официальный сайт или команду бронирования, без посредников."),
 _t("Le surclassement, l’arrivée anticipée et le départ tardif sont soumis aux disponibilités et à la confirmation de notre équipe.",
    "Upgrades, early check-in and late check-out are subject to availability and confirmation by our team.",
    "La mejora de categoría, la entrada anticipada y la salida tardía están sujetas a disponibilidad y a la confirmación de nuestro equipo.",
    "L’upgrade, il check-in anticipato e il check-out posticipato sono soggetti a disponibilità e a conferma da parte del nostro team.",
    "Upgrade, früher Check-in und später Check-out unterliegen der Verfügbarkeit und der Bestätigung durch unser Team.",
    "تخضع الترقية وتسجيل الوصول المبكر والمغادرة المتأخرة للتوفر ولتأكيد فريقنا.",
    "升级、提前入住及延迟退房须视客房情况而定，并经我们团队确认。",
    "업그레이드, 얼리 체크인 및 레이트 체크아웃은 객실 상황 및 저희 팀의 확인에 따라 제공됩니다.",
    "Повышение категории, ранний заезд и поздний выезд предоставляются в зависимости от наличия номеров и подтверждения нашей командой."),
 _t(
    'Pendant leur séjour, les clients éligibles bénéficient de 10\xa0% de réduction sur les massages et le hammam. Le brushing est exclu. La remise ne se cumule pas avec une autre promotion sur le même soin. Les 10\xa0% s’appliquent aussi au Rituel Alcazar.',
    'Eligible guests receive 10% off massages and hammam sessions during their stay. Blow-dries are excluded. This discount cannot be combined with another offer on the same treatment. The 10% discount also applies to the Alcazar Ritual.',
    'Durante su estancia, los clientes que cumplan los requisitos disfrutan de un 10\xa0% de descuento en masajes y hammam. Se excluye el peinado. No acumulable con otras promociones para el mismo tratamiento. El 10\xa0% de descuento también se aplica al Ritual Alcazar.',
    'Durante il soggiorno gli ospiti aventi diritto ricevono il 10% di sconto su massaggi e hammam. La piega è esclusa. Lo sconto non è cumulabile con altre promozioni sullo stesso trattamento. Lo sconto del 10% vale anche per il Rituale Alcazar.',
    'Berechtigte Gäste erhalten während ihres Aufenthalts 10\xa0% Rabatt auf Massagen und Hamam. Föhnen ist ausgenommen. Der Rabatt ist nicht mit anderen Angeboten für dieselbe Behandlung kombinierbar. Der Rabatt von 10\xa0% gilt auch für das Alcazar-Ritual.',
    'يستفيد النزلاء المؤهلون خلال إقامتهم من خصم 10% على التدليك والحمام المغربي. لا يشمل الخصم تصفيف الشعر ولا يُجمع مع عرض آخر على الخدمة نفسها. يشمل خصم 10% طقوس ألكازار أيضًا.',
    '符合条件的住客在入住期间享受按摩和摩洛哥蒸汽浴9折优惠。吹风造型不参与优惠。本优惠不可与同一项目的其他优惠叠加使用。 Alcazar 尊享仪式同样享受9折优惠。',
    '해당 조건을 충족하는 투숙객은 숙박 기간 중 마사지와 하맘을 10% 할인받으실 수 있습니다. 헤어 드라이는 제외되며 동일한 서비스의 다른 할인과 중복 적용되지 않습니다. 알카사르 리추얼에도 10% 할인이 적용됩니다.',
    'Гости, отвечающие условиям программы, получают скидку 10% на массаж и хаммам во время проживания. Укладка феном исключена. Скидка не суммируется с другими акциями на ту же процедуру. Скидка 10% действует и на ритуал «Алькасар».'),
 _t("Le transfert aéroport offert s’applique uniquement au trajet aller, à raison d’un transfert par réservation, pour un séjour de 3 nuits ou plus dont la date d’arrivée se situe en dehors de la haute saison ; il n’inclut pas le trajet retour.",
    "The complimentary airport transfer applies to the outbound journey only, limited to one transfer per booking, for a stay of 3 nights or more with an arrival date outside high season; it does not include the return journey.",
    "El traslado al aeropuerto de cortesía se aplica únicamente al trayecto de ida, a razón de un traslado por reserva, para una estancia de 3 noches o más con una fecha de llegada fuera de temporada alta; no incluye el trayecto de vuelta.",
    "Il transfer aeroportuale in omaggio si applica solo al tragitto di andata, nella misura di un transfer per prenotazione, per un soggiorno di 3 notti o più con data di arrivo al di fuori dell'alta stagione; non include il tragitto di ritorno.",
    "Der kostenlose Flughafentransfer gilt nur für die Hinfahrt, begrenzt auf einen Transfer pro Buchung, für einen Aufenthalt ab 3 Nächten mit Ankunftsdatum außerhalb der Hochsaison; die Rückfahrt ist nicht inbegriffen.",
    "ينطبق النقل المجاني من المطار على اتجاه الذهاب فقط، بمعدل نقل واحد لكل حجز، لإقامة من 3 ليالٍ فأكثر بتاريخ وصول خارج موسم الذروة؛ ولا يشمل رحلة العودة.",
    "免费机场接送仅适用于单程（抵达），每笔预订限一次，须为3晚及以上、抵达日期不在旺季的住宿；不包含返程接送。",
    "공항 셔틀 무료 제공은 도착 편도에만 적용되며 예약당 1회로 제한되고, 3박 이상 및 도착일이 성수기가 아닌 경우에 한해 제공됩니다. 출발(귀국) 편은 포함되지 않습니다.",
    "Бесплатный трансфер из аэропорта предоставляется только в одну сторону (при прибытии), не более одного трансфера на бронирование, при проживании от 3 ночей с датой заезда вне высокого сезона; обратный трансфер не включён."),
 _t("Les offres exclusives sont soumises à leurs conditions spécifiques et aux disponibilités.",
    "Exclusive offers are subject to their own specific conditions and availability.",
    "Las ofertas exclusivas están sujetas a sus propias condiciones específicas y a la disponibilidad.",
    "Le offerte esclusive sono soggette alle proprie condizioni specifiche e alla disponibilità.",
    "Exklusive Angebote unterliegen ihren eigenen spezifischen Bedingungen und der Verfügbarkeit.",
    "تخضع العروض الحصرية لشروطها الخاصة وللتوفر.",
    "专属优惠须遵守各自特定条款并视供应情况而定。",
    "독점 혜택은 각기 별도의 조건 및 이용 가능 여부에 따릅니다.",
    "Эксклюзивные предложения регулируются собственными условиями и зависят от наличия."),
 _t("Les privilèges ne modifient pas les conditions de réservation, de paiement ou d’annulation initialement acceptées.",
    "The privileges do not alter the booking, payment or cancellation conditions originally accepted.",
    "Los privilegios no modifican las condiciones de reserva, pago o cancelación inicialmente aceptadas.",
    "I privilegi non modificano le condizioni di prenotazione, pagamento o cancellazione inizialmente accettate.",
    "Die Privilegien ändern nicht die ursprünglich akzeptierten Buchungs-, Zahlungs- oder Stornierungsbedingungen.",
    "لا تُغيّر الامتيازات شروط الحجز أو الدفع أو الإلغاء المقبولة أصلًا.",
    "本礼遇不改变最初接受的预订、付款或取消条款。",
    "본 특전은 최초 수락된 예약, 결제 또는 취소 조건을 변경하지 않습니다.",
    "Привилегии не изменяют первоначально принятые условия бронирования, оплаты или отмены."),
 _t("La garantie d’alignement tarifaire est soumise à ses propres conditions, détaillées séparément.",
    "The Price Match Guarantee is subject to its own conditions, detailed separately.",
    "La garantía de alineación tarifaria está sujeta a sus propias condiciones, detalladas por separado.",
    "La garanzia di allineamento tariffario è soggetta alle proprie condizioni, dettagliate separatamente.",
    "Die Preisanpassungsgarantie unterliegt ihren eigenen, separat aufgeführten Bedingungen.",
    "يخضع ضمان مطابقة السعر لشروطه الخاصة، المفصّلة بشكل منفصل.",
    "价格匹配保证须遵守其自身条款，详情另行说明。",
    "가격 매칭 보장은 별도로 안내된 자체 조건의 적용을 받습니다.",
    "Гарантия соответствия цены регулируется собственными условиями, изложенными отдельно."),
]

# ---------------------------------------------------------------------------
# Icônes vectorielles fines (cahier §8) — ajout à ICON_SVG de build.py.
# Style cohérent avec l'icône 'chev' existante (stroke=currentColor, sans remplissage).
# ---------------------------------------------------------------------------

PRIV_ICON_SVG = {
 'pv_transfer': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 13.5 10 11l2.4-6.2c.3-.8 1.5-.8 1.8 0L17 11l5 2.5-5 1-2 5.5c-.3.8-1.4.8-1.7 0l-2-5.5-5-1Z"/><path d="M4 20h16"/></svg>',
 'pv_pricematch': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11.5 11.5 3H19a2 2 0 0 1 2 2v7.5L12.5 21 3 11.5Z"/><circle cx="14.5" cy="8.5" r="1.4"/></svg>',
 'pv_tea': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5V9Z"/><path d="M17 10h1.5a2.5 2.5 0 0 1 0 5H17"/><path d="M8 3.5c.6.8.6 1.4 0 2.2M12 3.5c.6.8.6 1.4 0 2.2"/></svg>',
 'pv_upgrade': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 16V8M8 11l4-4 4 4"/></svg>',
 'pv_earlyin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="14" r="4.2"/><path d="M12 2.5v2.3M5.6 6.1l1.5 1.5M18.4 6.1l-1.5 1.5M3 14h2.3M18.7 14H21"/></svg>',
 'pv_latecheckout': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 13.5A8 8 0 1 1 10.5 4a6.3 6.3 0 0 0 9.5 9.5Z"/></svg>',
 'pv_massage': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21c-4.5-2.2-7-5.6-7-9.3C5 8 7.2 5.5 10 5.5c.9 0 1.7.3 2 .9.3-.6 1.1-.9 2-.9 2.8 0 5 2.5 5 6.2 0 3.7-2.5 7.1-7 9.3Z"/></svg>',
 'pv_star': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true"><path d="M12 3.5l2.4 5.1 5.5.6-4.1 3.8 1.1 5.5L12 15.8l-4.9 2.7 1.1-5.5-4.1-3.8 5.5-.6L12 3.5Z"/></svg>',
 'pv_concierge': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 16a8 8 0 0 1 16 0"/><path d="M3 16h18M11 16V9.5a1 1 0 0 1 2 0V16"/><path d="M9.5 20h5"/></svg>',
}

MASSAGE_LABEL = _t(
    'Massage',
    'Massage',
    'Masaje',
    'Massaggio',
    'Massage',
    'تدليك',
    '按摩',
    '마사지',
    'Массаж')
HAMMAM_LABEL = _t(
    'Hammam privatif',
    'Private hammam',
    'Hammam privado',
    'Hammam privato',
    'Privates Hamam',
    'حمام مغربي خاص',
    '私人摩洛哥蒸汽浴',
    '프라이빗 하맘',
    'Индивидуальный хаммам')
