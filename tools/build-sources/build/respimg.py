"""
Génération d'images responsives (bandeaux de page et vignettes de la grille des chambres)
pour corriger le LCP mobile (cf. COMPARATIF-AVANT-APRES.md / NOTE-POUR-AUDITEUR.md — le
préchargement seul (phase 5/N puis correctif du 25/11) ne suffisait pas : le bandeau fait
338 Ko et partage une bande passante mobile simulée (1,6 Mbit/s) avec les 14 vignettes de
la grille qui, elles, se chargent à 900 px de large alors qu'elles s'affichent à ~170-360 px
selon le format. Mesuré par trace réseau réelle (CDP), pas seulement par le score Lighthouse.

Toutes les images sont dérivées des fichiers sources sans jamais modifier ni remplacer les
originaux (pleine résolution conservée en fiche/lightbox, cf. consigne explicite). Les
variantes sont mises en cache sur le disque (régénérées seulement si absentes ou si la
source a changé), pour ne pas ralentir les builds répétés.
"""
import os
import hashlib
from urllib.parse import quote
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
BAND_CACHE_DIR = os.path.join(HERE, '_bandcache')
os.makedirs(BAND_CACHE_DIR, exist_ok=True)


# à incrémenter si les réglages d'encodage changent : les dérivés sont mis en cache un an
ENCODING = b'webp80-bande72-78-logo-sans-perte-1'


def _content_tag(disk_path):
    """Empreinte du contenu et des réglages : noms identiques d'une reconstruction à l'autre."""
    try:
        with open(disk_path, 'rb') as fh:
            return hashlib.md5(fh.read() + ENCODING).hexdigest()[:10]
    except OSError:
        return '0'


USED = set()  # dérivés réellement référencés par ce build (seuls ceux-là sont publiés)
DELIVERY_WIDTHS = (480, 720, 960, 1600)
DELIVERY_QUALITY = 80


def delivery_set(disk_path, widths=DELIVERY_WIDTHS, orig_url=None):
    """Variantes WebP d'affichage, toujours dérivées de l'original (jamais d'un dérivé).
    Retourne [(url, largeur)] en ordre croissant."""
    with Image.open(disk_path) as im:
        full = im.width
    wanted = sorted({min(w, full) for w in widths})
    base = os.path.splitext(os.path.basename(disk_path))[0]
    tag = _content_tag(disk_path)
    out = []
    for w in wanted:
        name = f'{base}-{tag}-{w}.webp'
        out_path = os.path.join(BAND_CACHE_DIR, name)
        make_variant(disk_path, w, DELIVERY_QUALITY, out_path, 'webp')
        if orig_url and w == full and os.path.getsize(out_path) >= os.path.getsize(disk_path):
            # aucun gain en WebP à pleine largeur : le fichier d'origine est servi tel quel
            out.append((quote(orig_url, safe="/%:?=&-_.~"), w))
            continue
        USED.add(name)
        out.append((f'/assets/media/_resp/{name}', w))
    return out


def crop_set(disk_path, aspect, widths=DELIVERY_WIDTHS, tag_suffix=None):
    """Variantes WebP recadrées AU CENTRE au format `aspect` (largeur / hauteur), dérivées de l'original (jamais d'un dérivé).
    Réservé aux sources plus hautes que ce format, affichées dans un cadre de ce format (object-fit: cover, centré) :
    l'image affichée est strictement la même, seuls les octets inutiles (zone recadrée par le navigateur) disparaissent.
    Retourne [(url, largeur)] en ordre croissant."""
    with Image.open(disk_path) as im:
        full_w, full_h = im.size
    crop_h = round(full_w / aspect)
    if crop_h >= full_h:
        return None
    top = (full_h - crop_h) // 2
    wanted = sorted({min(w, full_w) for w in widths})
    base = os.path.splitext(os.path.basename(disk_path))[0]
    tag = _content_tag(disk_path)
    suffix = tag_suffix or f'c{round(aspect * 100)}'
    out = []
    for w in wanted:
        name = f'{base}-{tag}-{suffix}-{w}.webp'
        out_path = os.path.join(BAND_CACHE_DIR, name)
        if not (os.path.isfile(out_path) and os.path.getmtime(out_path) >= os.path.getmtime(disk_path)):
            with Image.open(disk_path) as im:
                im = im.convert('RGB').crop((0, top, full_w, top + crop_h))
                if im.width > w:
                    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                im.save(out_path, 'WEBP', quality=DELIVERY_QUALITY, method=6)
        USED.add(name)
        out.append((f'/assets/media/_resp/{name}', w))
    return out


def srcset(variants):
    return ', '.join(f'{u} {w}w' for u, w in variants)


def lossless_webp(disk_path, width):
    """Copie d'affichage du logo : mêmes tracés et couleurs, encodage sans perte, ramenée à
    `width` px (≥ 3 × la plus grande taille affichée). L'original n'est pas modifié."""
    name = f'{os.path.splitext(os.path.basename(disk_path))[0]}-{_content_tag(disk_path)}-{width}.webp'
    out = os.path.join(BAND_CACHE_DIR, name)
    if not os.path.isfile(out):
        with Image.open(disk_path) as im:
            icc = im.info.get('icc_profile')  # profil colorimétrique conservé : couleurs identiques
            im = im.convert('RGBA')
            if im.width > width:
                im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            im.save(out, 'WEBP', lossless=True, quality=100, method=6, exact=True, icc_profile=icc)
    USED.add(name)
    return f'/assets/media/_resp/{name}'


def make_variant(disk_path, width, quality, out_path, fmt='jpeg'):
    """Écrit (si absent ou source plus récente) une variante redimensionnée/recompressée de
    disk_path à out_path. Retourne (out_path, largeur, hauteur). La variante est régénérée
    seulement si out_path n'existe pas ou est plus ancienne que la source (cache persistant
    sur disque, basé sur les chemins finaux eux-mêmes — pas de dossier séparé)."""
    if os.path.isfile(out_path) and os.path.getmtime(out_path) >= os.path.getmtime(disk_path):
        with Image.open(out_path) as im:
            return out_path, im.width, im.height
    with Image.open(disk_path) as im:
        im = im.convert('RGB')
        if im.width > width:
            new_h = round(im.height * width / im.width)
            im = im.resize((width, new_h), Image.LANCZOS)
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        if fmt == 'webp':
            im.save(out_path, 'WEBP', quality=quality, method=6)
        else:
            im.save(out_path, 'JPEG', quality=quality, optimize=True, progressive=True)
        return out_path, im.width, im.height


def band_variants(disk_path):
    """Pour un bandeau de page (background-image, cover) : variante mobile (≤960px, WebP q72)
    et variante desktop (≤1920px, WebP q78), mises en cache sous build/_bandcache/ (persistant
    entre builds, régénéré seulement si la source a changé). Retourne un dict de chemins."""
    base = os.path.splitext(os.path.basename(disk_path))[0]
    tag = _content_tag(disk_path)
    mobile_out = os.path.join(BAND_CACHE_DIR, f'{base}-{tag}-mobile.webp')
    desktop_out = os.path.join(BAND_CACHE_DIR, f'{base}-{tag}-desktop.webp')
    mobile, mw, mh = make_variant(disk_path, 960, 72, mobile_out, 'webp')
    desktop, dw, dh = make_variant(disk_path, 1920, 78, desktop_out, 'webp')
    USED.update((os.path.basename(mobile_out), os.path.basename(desktop_out)))
    return {'mobile': mobile, 'desktop': desktop}


def card_variants(disk_path, out_dir, base_name):
    """Pour une vignette de la grille des chambres (object-fit:cover, 4:5) : deux largeurs
    (420px pour mobile/2 colonnes, 720px pour desktop/3 colonnes) en JPEG et WebP, écrites
    directement dans out_dir (le dossier build/rooms/<slug>/ de la chambre), aux côtés de
    1-card.jpg — copiées vers la sortie du site par le même mécanisme que ce dernier."""
    out = {}
    for w in (420, 720):
        jpg_out = os.path.join(out_dir, f'{base_name}-{w}.jpg')
        webp_out = os.path.join(out_dir, f'{base_name}-{w}.webp')
        jpg, jw, jh = make_variant(disk_path, w, 72, jpg_out, 'jpeg')
        webp, ww, wh = make_variant(disk_path, w, 70, webp_out, 'webp')
        out[w] = {'jpg': jpg, 'webp': webp, 'w': jw, 'h': jh}
    return out
