"""Variante de fetch_wiki.py par la page brute (action=raw), quand l'API REST répond 429 : suit une redirection."""
import json, os, re, sys, time, subprocess, urllib.parse
ROOT = '/home/user/carte-champignons'; out = os.path.join(ROOT, 'cache', 'wiki')
UA = 'CarteChampignonsHorsLigne/0.1 (projet pedagogique)'
def raw(t):
    for essai in range(4):
        r = subprocess.run(['curl', '-sS', '-L', '--max-time', '40', '-A', UA, '-w', '\n%{http_code}', 'https://fr.wikipedia.org/w/index.php?action=raw&title=' + urllib.parse.quote(t.replace(' ', '_'))], capture_output=True)
        txt, code = r.stdout.decode('utf-8', 'replace').rsplit('\n', 1)
        if code == '200': return txt
        if code == '404': return None
        time.sleep(8 * (essai + 1))
    return None
for line in open(sys.argv[1], encoding='utf-8'):
    sid, latin = line.rstrip('\n').split('\t'); f = os.path.join(out, sid + '.json')
    if os.path.exists(f): continue
    E = {e['id']: e for e in json.load(open(os.path.join(ROOT, 'data', 'especes.json'), encoding='utf-8'))}
    ok = False
    for titre in [latin] + E[sid].get('autres_noms', []) + [E[sid]['nom']]:
        t = raw(titre)
        m = re.match(r'#REDIRECT(?:ION)?\s*\[\[([^\]|#]+)', t or '', re.I)
        if m: titre = m.group(1).strip(); t = raw(titre)
        if t and len(t) > 300 and latin.split()[0].lower() in t.lower():
            json.dump({'summary': {'extract': '', 'titles': {'canonical': titre.replace(' ', '_')}}, 'wikitext': t}, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
            print('OK', sid, '->', titre, flush=True); ok = True; break
        time.sleep(1)
    if not ok: print('ERREUR', sid, 'aucune page trouvée', flush=True)
    time.sleep(1)
