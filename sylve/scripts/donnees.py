# Assemble les données de Sylve pour l'app : sylve/app/assets/donnees/donnees.json
# (les deux clés avec leurs réponses courtes, les fiches, les photos et la version).
# Tant que les fiches ne sont pas écrites, une fiche minimale est tirée de liste.tsv.
# Usage : python3 sylve/scripts/donnees.py
import json, os, shutil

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


cles = {nom: avec_courtes(lire(f'cle_{nom}.json'), lire(f'reponses_courtes_{nom}.json')) for nom in ('feuilles', 'hiver')}
if os.path.exists(os.path.join(DATA, 'especes.json')):
    especes = lire('especes.json')
else:
    especes = []
    for l in open(os.path.join(DATA, 'liste.tsv'), encoding='utf8'):
        if not l.strip() or l.startswith('#'): continue
        c = l.rstrip('\n').split('\t')
        especes.append({'id': c[0], 'latin': c[1], 'nom': c[2], 'statut': c[3], 'rang': 'principal', 'criteres': [], 'confusions': [], 'mois': []})
credits = lire('photos.json') if os.path.exists(os.path.join(DATA, 'photos.json')) else {}
version = lire('version.json') if os.path.exists(os.path.join(DATA, 'version.json')) else {'version': '0.1', 'versionCode': 1}
for d in ('donnees', 'photos', 'photos-hd', 'schemas'):
    shutil.rmtree(os.path.join(APP, d), ignore_errors=True)
    os.makedirs(os.path.join(APP, d))
    open(os.path.join(APP, d, '.garder'), 'w').close()
# schémas dessinés (scripts/schemas.py)
dossier_sch = os.path.join(DATA, 'schemas')
if os.path.isdir(dossier_sch):
    for nom in os.listdir(dossier_sch):
        if nom.endswith('.svg'): shutil.copyfile(os.path.join(dossier_sch, nom), os.path.join(APP, 'schemas', nom))
# photos : miniature 240 px et HD (webp) dans l'app, crédits dans les données
photos = {}
for cle, p in credits.items():
    f = os.path.join(DATA, 'photos', cle + '.jpg')
    if not os.path.exists(f): continue
    shutil.copyfile(f, os.path.join(APP, 'photos', cle + '.jpg'))
    photos[cle] = {k: p[k] for k in ('auteur', 'licence', 'url', 'fichier')}
    h = os.path.join(DATA, 'photos-hd', cle + '.webp')
    if os.path.exists(h):
        shutil.copyfile(h, os.path.join(APP, 'photos-hd', cle + '.webp'))
        photos[cle]['hd'] = cle + '.webp'
# galerie : photos étiquetées de chaque arbre et photo de la carte selon la clé (data/galerie.py)
import sys
sys.path.insert(0, DATA)
import galerie as G
for e in especes:
    sid = e['id']
    dispo = {}
    if sid in photos: dispo[G.BASE.get(sid, 'feuille')] = sid
    for _, i, _, et in G.NOUVELLES:
        if i == sid and sid + '--' + et in photos: dispo[et] = sid + '--' + et
    if sid + '--hiver' in photos: dispo['hiver'] = sid + '--hiver'
    def choisir(et):
        for x in [et] + G.REPLI[et] + G.ORDRE:
            if x in dispo: return dispo[x]
    if not dispo: continue
    e['galerie'] = [[dispo[x], G.NOMS[x]] for x in G.ORDRE if x in dispo]
    f, h = G.CARTE.get(sid, (G.BASE.get(sid, 'feuille'), 'hiver'))
    e['photoCarte'] = {'feuilles': choisir(f), 'hiver': choisir(h)}
json.dump({'cles': cles, 'especes': especes, 'photos': photos, 'aide': {}, 'version': version, 'packs': {}},
          open(os.path.join(APP, 'donnees', 'donnees.json'), 'w', encoding='utf8'), ensure_ascii=False)
pub = os.path.join(ICI, '..', 'app', 'pubspec.yaml')
import re
texte = re.sub(r'^version: .*$', f"version: {version['version']}.0+{version['versionCode']}", open(pub, encoding='utf8').read(), flags=re.M)
open(pub, 'w', encoding='utf8').write(texte)
print(f'Sylve : {len(especes)} espèces, clés {", ".join(cles)}, {len(photos)} photos')
