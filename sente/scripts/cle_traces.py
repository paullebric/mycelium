# Clés « Traces » de Sente : empreintes et crottes. Écrit sente/data/cle_empreintes.json, cle_crottes.json
# et leurs réponses courtes. Une trace ne permet pas toujours d'aller jusqu'à l'espèce : quand plusieurs espèces
# laissent la même trace (petits rongeurs, martre et fouine…), la branche mène à l'espèce la plus courante et la
# réponse le dit. Chaque espèce apparaît au plus une fois par clé.
import json, os

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, '..', 'data')


def fabrique(prefixe):
    courtes = {}

    def Q(id, question, *options, aide=None, groupe=None):
        n = {'id': prefixe + id, 'question': question}
        if aide: n['aide'] = aide
        if groupe: n['groupe'] = groupe
        n['options'] = [{'reponse': r, 'suite': s if isinstance(s, dict) else {'espece': s}} for r, _, s in options]
        courtes[prefixe + id] = [c for _, c, _ in options]
        return n
    return Q, courtes


# ======================= Empreintes =======================
Q, COURTES_E = fabrique('e-')

montagne = Q('montagne', 'Taille et forme ?',
  ('5 à 6 cm, deux doigts très écartés en V', 'Écartés en V', 'rupicapra-rupicapra'),
  ('7 à 8 cm, presque carrée, bords nets', 'Grande, carrée', 'capra-ibex'),
  aide='Isard (Pyrénées) et chamois (Alpes, Jura) laissent la même empreinte que le chamois.')
sabots = Q('sabots', 'Forme et taille des sabots ?',
  ('Deux gardes (ergots) marquées en arrière, plus écartées que le sabot, bout arrondi', 'Gardes marquées', 'sus-scrofa'),
  ('Grande (8 à 9 cm), pointes arrondies', 'Grande', 'cervus-elaphus'),
  ('Moyenne (6 à 7 cm), étroite et pointue', 'Moyenne', 'dama-dama'),
  ('Petite (4 à 5 cm), très pointue', 'Petite', 'capreolus-capreolus'),
  ('En montagne, sur la roche ou la neige', 'En montagne', montagne),
  aide='Dans la boue ou la neige profonde, les gardes du cerf et du chevreuil peuvent aussi marquer : regardez d\'abord la taille.',
  groupe='Ongulés')
canides = Q('canides', 'Taille et forme ?',
  ('Petite (5 cm), ovale étroit ; on peut tracer un X entre les coussinets', 'Ovale, en X', 'vulpes-vulpes'),
  ('Grande (8 à 11 cm), trace en ligne droite sur des kilomètres', 'Grande', 'canis-lupus'),
  ('Petite et ronde, doigts écartés ; près de l\'eau', 'Ronde, écartée', 'nyctereutes-procyonoides'),
  aide='Une empreinte de chien est souvent plus large, avec des doigts écartés et une piste qui zigzague.')
felins = Q('felins', 'Taille ?',
  ('Grande (7 à 9 cm), ronde', 'Grande', 'lynx-lynx'),
  ('Petite (4 cm), ronde', 'Petite', 'felis-silvestris'),
  ('Toute petite (3 cm), ronde, coussinets serrés', 'Toute petite', 'genetta-genetta'),
  aide='Un chat domestique laisse la même empreinte que le chat forestier.')
quatre = Q('quatre-doigts', 'Griffes et forme ?',
  ('Griffes marquées, forme ovale', 'Griffes, ovale', canides),
  ('Pas de griffes, forme ronde', 'Ronde, sans griffes', felins),
  ('Traces groupées par quatre en Y, sans coussinet net (pattes poilues)', 'Groupées en Y', 'lepus-europaeus'),
  aide='Le lièvre et le lapin laissent les mêmes groupes en Y ; le lapin fait des bonds plus courts, près des terriers.')
eau = Q('palmees', 'Taille et forme ?',
  ('Ronde (6 à 7 cm), cinq doigts palmés, au bord de l\'eau', 'Ronde', 'lutra-lutra'),
  ('Très grande patte arrière (15 cm), palmée ; bois rongé tout près', 'Très grande', 'castor-fiber'),
  ('Grande patte arrière (12 cm), quatre doigts palmés sur cinq', 'Grande', 'myocastor-coypus'),
  ('Petite (3 cm), doigts frangés de poils', 'Petite', 'ondatra-zibethicus'))
mustelides = Q('mustelides', 'Taille ?',
  ('4 à 5 cm, griffes fines ; forêt ou village', 'Moyenne', 'martes-foina'),
  ('3 à 4 cm, près des fermes ou de l\'eau', 'Plus petite', 'mustela-putorius'),
  ('Toute petite (1 à 2 cm), bonds par paires', 'Toute petite', 'mustela-nivalis'),
  aide='Martre et fouine laissent la même empreinte : la martre plutôt en forêt, la fouine près des maisons. Belette et hermine aussi.')
cinq = Q('cinq-doigts', 'Forme ?',
  ('Très grande (plus de 15 cm), griffes', 'Très grande', 'ursus-arctos'),
  ('Large, griffes très longues à l\'avant', 'Griffes longues', 'meles-meles'),
  ('Comme une petite main humaine, doigts longs et écartés', 'Petite main', 'procyon-lotor'),
  ('Doigts reliés par une palmure', 'Palmée', eau),
  ('Petite (2 à 5 cm), griffes, coussinets en arc', 'Petite, griffes', mustelides),
  ('Petite main (2,5 cm), doigts fins ; jardin', 'Petite main', 'erinaceus-europaeus'))
minuscules = Q('minuscules', 'Forme ?',
  ('4 doigts à l\'avant, 5 à l\'arrière, longs ; pistes d\'arbre en arbre', 'D\'arbre en arbre', 'sciurus-vulgaris'),
  ('4 doigts à l\'avant, 5 à l\'arrière ; 5 à 6 cm, en montagne', 'Montagne', 'marmota-marmota'),
  ('2 à 3 cm, avec une trace de queue', 'Avec la queue', 'rattus-norvegicus'),
  ('1 à 2 cm, par petits bonds', 'Petits bonds', 'apodemus-sylvaticus'),
  ('Minuscule, 5 doigts, pas pressés', 'Minuscule', 'crocidura-russula'),
  aide='Mulots, souris et campagnols laissent des traces presque identiques : on ne peut pas aller jusqu\'à l\'espèce.')
racine_e = Q('racine', 'Comment est l\'empreinte ?',
  ('Deux sabots (doigts en pointe)', 'Sabots', sabots),
  ('Coussinets avec 4 doigts', '4 doigts', quatre),
  ('Coussinets avec 5 doigts', '5 doigts', cinq),
  ('Toute petite (moins de 3 cm) ou de rongeur', 'Toute petite', minuscules),
  aide='Cherchez les empreintes dans la boue, le sable ou la neige fraîche, et comptez les doigts sur plusieurs traces.')

# ======================= Crottes =======================
Q, COURTES_C = fabrique('c-')

billes = Q('billes', 'Taille et forme ?',
  ('Grosses billes (2 cm), une pointe et un creux', 'Grosses billes', 'cervus-elaphus'),
  ('Petites billes (1 cm), en grappe', 'Petites billes', 'capreolus-capreolus'),
  ('Petites billes en tas, sur des rochers de montagne', 'En montagne', 'rupicapra-rupicapra'),
  ('Billes rondes et sèches de fibres, en tas (latrines)', 'Fibres, en tas', 'oryctolagus-cuniculus'),
  ('Billes plus grosses et plates, dispersées', 'Plates, dispersées', 'lepus-europaeus'),
  aide='Les billes des ongulés sont lisses ; celles du lapin et du lièvre sont faites de fibres végétales.')
cordons = Q('cordons', 'Où et à quoi ressemblent-elles ?',
  ('Bout en pointe torsadée, poils et os, posée en évidence sur une pierre ou une touffe', 'Pointe torsadée', 'vulpes-vulpes'),
  ('Très grosse (3 cm de diamètre), pleine de poils et d\'os', 'Très grosse', 'canis-lupus'),
  ('Fine et torsadée, souvent avec des noyaux de fruits, sur un muret ou dans un grenier', 'Fine, noyaux', 'martes-foina'),
  ('Molles, dans de petits trous creusés exprès (latrines)', 'Dans des trous', 'meles-meles'),
  ('Sur un rocher au bord de l\'eau, pleines d\'arêtes et d\'écailles, odeur de miel', 'Arêtes, bord de l\'eau', 'lutra-lutra'),
  ('Noires et luisantes, pleines de morceaux brillants d\'insectes', 'Insectes brillants', 'erinaceus-europaeus'),
  groupe='Carnivores')
rongeurs = Q('rongeurs-crottes', 'Taille et lieu ?',
  ('Grosses (5 cm), striées, au bord de l\'eau', 'Grosses, striées', 'myocastor-coypus'),
  ('2 cm, en fuseau, le long des murs', 'En fuseau', 'rattus-norvegicus'),
  ('Petits grains (5 mm) dans un placard ou un grenier', 'Petits grains', 'mus-musculus'),
  ('En tas dans des latrines, en montagne', 'Latrines, montagne', 'marmota-marmota'),
  aide='Les crottes de rat et de souris peuvent transmettre des maladies : ne les touchez pas, nettoyez avec des gants.')
racine_c = Q('racine', 'À quoi ressemblent les crottes ?',
  ('Billes ou petites crottes en tas', 'Billes', billes),
  ('Gros boudins en tronçons, souvent dans la boue', 'Gros boudins', 'sus-scrofa'),
  ('Cordons torsadés, avec poils, os ou plumes', 'Cordons torsadés', cordons),
  ('Petits grains allongés, comme du riz', 'Grains de riz', rongeurs),
  ('Grains noirs qui s\'effritent en paillettes brillantes, sous un toit ou un pont', 'S\'effritent', 'pipistrellus-pipistrellus'),
  aide='Ne touchez jamais une crotte à mains nues : regardez-la avec un bâton.')


def verifier(racine, nom):
    liste = {l.split('\t')[0] for l in open(os.path.join(DATA, 'liste.tsv'), encoding='utf8') if l.strip() and not l.startswith('#')}
    vues, ids = [], []
    def parcours(n):
        if 'espece' in n: vues.append(n['espece']); return
        ids.append(n['id'])
        for o in n['options']: parcours(o['suite'])
    parcours(racine)
    doubles = {v for v in vues if vues.count(v) > 1}; inconnues = set(vues) - liste
    assert not doubles and not inconnues, (nom, doubles, inconnues)
    assert len(ids) == len(set(ids))
    return len(vues), len(ids)


for nom, racine, courtes in (('empreintes', racine_e, COURTES_E), ('crottes', racine_c, COURTES_C)):
    n, q = verifier(racine, nom)
    json.dump(racine, open(os.path.join(DATA, f'cle_{nom}.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    json.dump(courtes, open(os.path.join(DATA, f'reponses_courtes_{nom}.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f'clé {nom} : {n} espèces, {q} questions')
