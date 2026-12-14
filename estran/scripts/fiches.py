# Assemble les fiches de Estran (estran/data/fiches/lot*.py) avec la liste (nom, latin, statut) :
# écrit estran/data/especes.json. Les espèces pas encore rédigés gardent une fiche minimale.
import glob, importlib.util, json, os

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, '..', 'data')
MAREE = {1: 'Haut de plage, toujours', 2: 'Mi-marée, coef < 70', 3: 'Bas d\'estran, coef 70 à 95', 4: 'Grandes marées, coef > 95'}
liste = {}
for l in open(os.path.join(DATA, 'liste.tsv'), encoding='utf8'):
    if not l.strip() or l.startswith('#'): continue
    c = l.rstrip('\n').split('\t')
    liste[c[0]] = {'id': c[0], 'latin': c[1], 'nom': c[2], 'statut': c[3], 'groupe': c[4], 'zone': int(c[5]), 'maree': MAREE[int(c[5])],
                 'taille_min': c[6] or ('Voir arrêtés locaux' if c[3] == 'comestible' else None)}
fiches = {}
for f in sorted(glob.glob(os.path.join(DATA, 'fiches', 'lot*.py'))):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for k, v in m.F.items():
        assert k in liste, f'{f} : {k} absent de la liste'
        assert k not in fiches, f'{k} rédigé deux fois'
        fiches[k] = v
OBLIG = ['taille', 'habitat', 'region', 'criteres', 'mois', 'usages', 'confusions', 'distinguer']
especes, erreurs = [], []
for id, base in liste.items():
    e = {**base, 'rang': 'principal', 'precaution': None, 'toxicite': None, 'autres_noms': [], 'criteres': [], 'confusions': [], 'mois': []}
    f = fiches.get(id)
    if f:
        e.update(f)
        for k in OBLIG:
            if k not in f: erreurs.append(f'{id} : {k} manquant')
        for c in f.get('confusions', []):
            if c not in liste: erreurs.append(f'{id} : confusion inconnue {c}')
            if c not in f.get('distinguer', {}): erreurs.append(f'{id} : pas de « distinguer » pour {c}')
        for m in f.get('floraison', []) + f.get('mois', []):
            if not 1 <= m <= 12: erreurs.append(f'{id} : mois {m}')
        pass
        if len(f.get('criteres', [])) < 3: erreurs.append(f'{id} : trop peu de critères')
    especes.append(e)
assert not erreurs, '\n'.join(erreurs)
json.dump(especes, open(os.path.join(DATA, 'especes.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(f'fiches : {len(fiches)} rédigées sur {len(liste)}')
