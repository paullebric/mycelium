# Assemble les données de Sente pour l'app : sente/app/assets/donnees/donnees.json
# (la clé avec ses réponses courtes, les fiches, les photos, les schémas et la version).
# Usage : python3 sente/scripts/donnees.py
import json, os, re, shutil

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, '..', 'data')
APP = os.path.join(ICI, '..', 'app', 'assets')
lire = lambda f: json.load(open(os.path.join(DATA, f), encoding='utf8'))


def avec_courtes(n, courtes):
    if 'espece' in n: return n
    c = courtes.get(n['id'], [])
    for i, o in enumerate(n['options']):
        if i < len(c): o['court'] = c[i]
        avec_courtes(o['suite'], courtes)
    return n


cle = avec_courtes(lire('cle.json'), lire('reponses_courtes.json'))
# trois clés : l'animal, ses empreintes, ses crottes (sente/scripts/cle.py et cle_traces.py)
cles = {'animal': cle, **{n: avec_courtes(lire(f'cle_{n}.json'), lire(f'reponses_courtes_{n}.json')) for n in ('empreintes', 'crottes')}}
especes = lire('especes.json')
credits = lire('photos.json') if os.path.exists(os.path.join(DATA, 'photos.json')) else {}
version = lire('version.json') if os.path.exists(os.path.join(DATA, 'version.json')) else {'version': '0.1', 'versionCode': 1}
for d in ('donnees', 'photos', 'photos-hd', 'schemas'):
    shutil.rmtree(os.path.join(APP, d), ignore_errors=True)
    os.makedirs(os.path.join(APP, d))
    open(os.path.join(APP, d, '.garder'), 'w').close()
for nom in os.listdir(os.path.join(DATA, 'schemas')):
    if nom.endswith('.svg'): shutil.copyfile(os.path.join(DATA, 'schemas', nom), os.path.join(APP, 'schemas', nom))
photos = {}
for c, p in credits.items():
    f = os.path.join(DATA, 'photos', c + '.jpg')
    if not os.path.exists(f): continue
    shutil.copyfile(f, os.path.join(APP, 'photos', c + '.jpg'))
    photos[c] = {k: p[k] for k in ('auteur', 'licence', 'url', 'fichier')}
    h = os.path.join(DATA, 'photos-hd', c + '.webp')
    if os.path.exists(h):
        shutil.copyfile(h, os.path.join(APP, 'photos-hd', c + '.webp'))
        photos[c]['hd'] = c + '.webp'
# photo de carte selon le mode (l'animal, son empreinte, sa crotte) et galerie de la fiche
for e in especes:
    sid = e['id']
    if sid not in photos: continue
    emp, cro = sid + '--empreinte', sid + '--crotte'
    e['photoCarte'] = {'animal': sid, 'empreintes': emp if emp in photos else sid, 'crottes': cro if cro in photos else sid}
    gal = [[sid, 'Animal']] + ([[emp, 'Empreinte']] if emp in photos else []) + ([[cro, 'Crotte']] if cro in photos else [])
    if len(gal) > 1: e['galerie'] = gal
json.dump({'cles': cles, 'especes': especes, 'photos': photos, 'aide': {}, 'version': version, 'packs': {}},
          open(os.path.join(APP, 'donnees', 'donnees.json'), 'w', encoding='utf8'), ensure_ascii=False)
pub = os.path.join(ICI, '..', 'app', 'pubspec.yaml')
texte = re.sub(r'^version: .*$', f"version: {version['version']}.0+{version['versionCode']}", open(pub, encoding='utf8').read(), flags=re.M)
open(pub, 'w', encoding='utf8').write(texte)
print(f'Sente : {len(especes)} espèces, {len(photos)} photos')
