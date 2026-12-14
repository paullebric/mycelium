"""Importe les photos choisies parmi les candidates (photos_candidats.py) :
estran/data/photos/<id>.jpg (240 px, carré), estran/data/photos-hd/<id>.webp (800 px) et les crédits dans
estran/data/photos.json. La photo d'hiver d'un arbre est enregistrée sous <id>--hiver.
Usage : python3 estran/scripts/photos_importer.py DOSSIER_CANDIDATS CHOIX.json
CHOIX.json : {"feuille": {"<id>": n, ...}, "hiver": {"<id>": n, ...}} (n : numéro de la candidate, -1 : aucune)."""
import io, json, os, subprocess, sys, time
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, '..', 'data')
P, PHD, META = (os.path.join(DATA, x) for x in ('photos', 'photos-hd', 'photos.json'))
os.makedirs(P, exist_ok=True); os.makedirs(PHD, exist_ok=True)
UA = 'estran-cle/1.0 (projet pedagogique)'
dossier, choix = sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8'))
meta = json.load(open(META, encoding='utf-8')) if os.path.exists(META) else {}


def get(url):
    for essai in range(5):
        r = subprocess.run(['curl', '-sS', '-f', '-L', '--max-time', '90', '-A', UA, url], capture_output=True)
        if r.returncode == 0 and r.stdout: return r.stdout
        time.sleep(4 * (essai + 1))
    raise RuntimeError(r.stderr.decode()[:150])


def taches():
    """Deux formats : {sorte: {id: n}} (photo principale et photo d'hiver), ou une liste
    [{dossier, id, n, cle}] pour les photos de la galerie (cle : <id>--fruit, <id>--ecorce…)."""
    if isinstance(choix, list):
        for t in choix: yield t['dossier'], t['id'], t['n'], t['cle']
    else:
        for sorte, ch in choix.items():
            for sid, n in ch.items(): yield sorte, sid, n, sid if sorte in ('feuille', 'adulte', 'photo') else sid + '--hiver'


caches = {}
for sorte, sid, n, cle in taches():
        if n < 0: continue
        if sorte not in caches: caches[sorte] = json.load(open(os.path.join(dossier, sorte, 'candidats.json'), encoding='utf-8'))
        c = caches[sorte][sid][n]
        im = Image.open(io.BytesIO(get(c['url'].replace('/medium.', '/large.')))).convert('RGB')
        hd = im.copy(); hd.thumbnail((800, 800), Image.LANCZOS); hd.save(os.path.join(PHD, cle + '.webp'), 'WEBP', quality=78, method=6)
        w, h = im.size; m = min(w, h); top = max(0, int((h - m) * 0.4)); left = (w - m) // 2
        im.crop((left, top, left + m, top + m)).resize((240, 240), Image.LANCZOS).save(os.path.join(P, cle + '.jpg'), 'JPEG', quality=62, optimize=True, progressive=True)
        meta[cle] = {'fichier': 'iNaturalist photo %d' % c['photo'], 'auteur': c['auteur'], 'licence': c['licence'],
                     'url': 'https://www.inaturalist.org/photos/%d' % c['photo']}
        json.dump(meta, open(META, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('OK', cle, c['licence'], flush=True)
        time.sleep(.8)
