"""Photos candidates de Sylve depuis iNaturalist : pour chaque arbre, observations de qualité « recherche »
sous licence libre (CC0, CC BY, CC BY-SA, CC BY-NC, CC BY-NC-SA ; jamais « tous droits réservés » ni « ND »),
les plus appréciées d'abord.
  - feuille : annotation « Feuilles vertes » ;
  - hiver   : annotation « Sans feuilles vivantes » (arbres caducs seulement), de décembre à mars.
  - fruit / fleur : annotation « Fruits ou graines » / « Fleurs » ;
  - ecorce        : sans annotation, plusieurs photos par observation (on trie à l'œil).
Usage : python3 sylve/scripts/photos_candidats.py DOSSIER [feuille|hiver|fruit|fleur|ecorce] [id ...]
Écrit DOSSIER/<sorte>/<id>/<n>.jpg (500 px) et DOSSIER/<sorte>/candidats.json (crédits, adresses)."""
import json, os, sys, time, subprocess, urllib.parse

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, '..', 'data')
UA = 'sente-cle/1.0 (projet pedagogique)'
OK = {'cc0': 'CC0', 'cc-by': 'CC BY', 'cc-by-sa': 'CC BY-SA', 'cc-by-nc': 'CC BY-NC', 'cc-by-nc-sa': 'CC BY-NC-SA'}
N = 6


def get(url, binaire=False):
    for essai in range(5):
        r = subprocess.run(['curl', '-sS', '-f', '-L', '--max-time', '60', '-A', UA, url], capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout if binaire else json.loads(r.stdout)
        time.sleep(4 * (essai + 1))
    raise RuntimeError(r.stderr.decode()[:150])


def taxon_id(latin):
    r = get('https://api.inaturalist.org/v1/taxa?q=' + urllib.parse.quote(latin))['results']
    r = [t for t in r if t['name'].lower().replace('× ', '').replace('×', '') == latin.lower()] or r
    return r[0]['id'] if r else None


dossier, sorte = sys.argv[1], sys.argv[2]
E = {e['id']: e for e in json.load(open(os.path.join(DATA, 'especes.json'), encoding='utf-8'))}
ids = sys.argv[3:] or list(E)
if sorte == 'hiver':
    ids = [i for i in ids if str(E[i].get('feuillage', '')).startswith('Caduc')]
os.makedirs(os.path.join(dossier, sorte), exist_ok=True)
fc = os.path.join(dossier, sorte, 'candidats.json')
cand = json.load(open(fc, encoding='utf-8')) if os.path.exists(fc) else {}
for sid in ids:
    if sid in cand: continue
    latin = E[sid]['latin'].replace(' × ', ' ').replace('×', '')
    latin = latin.replace(' kl.', '')
    try:
        tid = taxon_id(latin)
    except Exception as x:
        print('erreur taxon', sid, x, flush=True); continue
    if not tid: print('AUCUN TAXON', sid, flush=True); continue
    q = {'taxon_id': tid, 'quality_grade': 'research', 'photos': 'true', 'per_page': 30, 'order_by': 'votes',
         'photo_license': ','.join(OK)}
    if sorte == 'adulte': q.update(term_id=1, term_value_id=2)
    if sorte in ('empreinte', 'crotte'): q.update(term_id=22, term_value_id=26 if sorte == 'empreinte' else 25)  # « Evidence of Presence » : Track / Scat
    if sorte in ('feuille', 'hiver'): q.update(term_id=36, term_value_id=38 if sorte == 'feuille' else 40)
    if sorte in ('fruit', 'fleur'): q.update(term_id=12, term_value_id=14 if sorte == 'fruit' else 13)
    if sorte == 'hiver': q['month'] = '12,1,2,3'
    nmax, parobs = (12, 4) if sorte == 'ecorce' else (N, 1)
    try:
        obs = get('https://api.inaturalist.org/v1/observations?' + urllib.parse.urlencode(q))['results']
    except Exception as x:
        print('erreur observations', sid, x, flush=True); continue
    liste = []
    for o in obs:
        pris = 0
        for ph in o.get('photos', [])[:6]:
            if ph.get('license_code') not in OK: continue
            liste.append({'photo': ph['id'], 'url': ph['url'].replace('/square.', '/medium.'), 'licence': OK[ph['license_code']],
                          'auteur': (ph.get('attribution_name') or ph.get('attribution') or 'voir iNaturalist')[:100], 'obs': o['id']})
            pris += 1
            if pris >= parobs or len(liste) >= nmax: break
        if len(liste) >= nmax: break
    os.makedirs(os.path.join(dossier, sorte, sid), exist_ok=True)
    for n, c in enumerate(liste):
        try:
            open(os.path.join(dossier, sorte, sid, f'{n}.jpg'), 'wb').write(get(c['url'], binaire=True))
        except Exception as x:
            print('  erreur photo', sid, n, x, flush=True)
        time.sleep(.3)
    cand[sid] = liste
    json.dump(cand, open(fc, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(sorte, sid, len(liste), flush=True)
    time.sleep(1)
