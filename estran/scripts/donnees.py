# Assemble les données de Estran pour l'app : estran/app/assets/donnees/donnees.json
# (la clé avec ses réponses courtes, les fiches, les photos, les schémas et la version).
# Usage : python3 estran/scripts/donnees.py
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
json.dump({'cle': cle, 'especes': especes, 'photos': photos, 'aide': {}, 'version': version, 'packs': {}},
          open(os.path.join(APP, 'donnees', 'donnees.json'), 'w', encoding='utf8'), ensure_ascii=False)
pub = os.path.join(ICI, '..', 'app', 'pubspec.yaml')
texte = re.sub(r'^version: .*$', f"version: {version['version']}.0+{version['versionCode']}", open(pub, encoding='utf8').read(), flags=re.M)
open(pub, 'w', encoding='utf8').write(texte)
print(f'Estran : {len(especes)} espèces, {len(photos)} photos')
