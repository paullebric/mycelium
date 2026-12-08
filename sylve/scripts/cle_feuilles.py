# Clé de Sylve « avec feuilles » : écrit sylve/data/cle_feuilles.json et les réponses courtes
# (pastilles de la carte) dans sylve/data/reponses_courtes_feuilles.json.
# Format identique à data/cle.json de mycélium : {id, question, aide?, groupe?, options: [{reponse, suite}]},
# une feuille de l'arbre étant {espece: id}.
import json, os, csv

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, '..', 'data')
COURTES = {}


def Q(id, question, *options, aide=None, groupe=None):
    """options : (réponse longue, réponse courte, suite) ; suite = nœud ou identifiant d'espèce."""
    n = {'id': id, 'question': question}
    if aide: n['aide'] = aide
    if groupe: n['groupe'] = groupe
    n['options'] = [{'reponse': r, 'suite': s if isinstance(s, dict) else {'espece': s}} for r, _, s in options]
    COURTES[id] = [c for _, c, _ in options]
    return n


# ---------- conifères (aiguilles, écailles) ----------
pins_longs = Q('pins-longs', 'Forme du cône et de l\'arbre ?',
  ('Cône conique allongé (10 à 22 cm), brun luisant ; aiguilles très longues et piquantes', 'Grand cône luisant', 'pinus-pinaster'),
  ('Cône de 5 à 8 cm ; écorce gris foncé à noirâtre ; cime conique sombre', 'Écorce noirâtre', 'pinus-nigra'),
  ('Cône globuleux et lourd ; cime étalée en parasol', 'Cime en parasol', 'pinus-pinea'),
  aide='Regardez un cône tombé au pied de l\'arbre et la forme générale de la cime.')
pins2 = Q('pins-2', 'Longueur et aspect des aiguilles ?',
  ('Courtes (3 à 7 cm), bleu-vert, vrillées ; écorce orangée en haut du tronc', 'Courtes, bleutées', 'pinus-sylvestris'),
  ('Fines et souples (6 à 12 cm), vert clair ; région méditerranéenne', 'Fines, vert clair', 'pinus-halepensis'),
  ('Longues et raides (10 à 25 cm)', 'Longues, raides', pins_longs))
pins = Q('pins', 'Combien d\'aiguilles par bouquet ?',
  ('Deux', 'Par 2', pins2),
  ('Cinq, raides ; arbre de haute montagne', 'Par 5', 'pinus-cembra'),
  aide='Détachez un bouquet : les aiguilles sortent ensemble d\'une petite gaine à la base.', groupe='Pins')
ecailles = Q('ecailles', 'Comment sont les rameaux et les cônes ?',
  ('Rameaux partant dans tous les sens ; cônes ronds de 2 à 4 cm ; silhouette en colonne', 'Cônes ronds', 'cupressus-sempervirens'),
  ('Rameaux aplatis en plans ; odeur fruitée au froissement ; petits cônes en urne', 'Rameaux aplatis', 'thuja-plicata'),
  ('Écailles pointues sur des rameaux ronds ; tronc énorme à écorce rousse et spongieuse', 'Écorce rousse épaisse', 'sequoiadendron-giganteum'))
cedres = Q('cedres', 'Silhouette de l\'arbre ?',
  ('Branches montantes, aiguilles courtes souvent bleutées', 'Branches montantes', 'cedrus-atlantica'),
  ('Grandes branches étalées en plateaux horizontaux, cime aplatie', 'Étages horizontaux', 'cedrus-libani'))
touffes = Q('touffes', 'Les aiguilles restent-elles l\'hiver ?',
  ('Non : souples, vert tendre, elles jaunissent et tombent en automne', 'Tombent en hiver', 'larix-decidua'),
  ('Oui : raides et piquantes, persistantes', 'Persistantes', cedres),
  groupe='Cèdres et mélèze')
isolees = Q('isolees', 'Comment sont les aiguilles et les fruits ?',
  ('Plates, vert sombre, sans bandes blanches nettes ; petites baies rouges, pas de cônes', 'Baies rouges', 'taxus-baccata'),
  ('Plates, deux bandes blanches dessous, bout échancré ; cônes dressés qui se défont sur l\'arbre', 'Bandes blanches, cônes dressés', 'abies-alba'),
  ('Plates et souples, odeur fruitée au froissement ; cônes pendants à bractées en trois pointes', 'Cônes à trois pointes', 'pseudotsuga-menziesii'),
  ('Piquantes, à section carrée, sur de petits coussinets ; cônes pendants qui tombent entiers', 'Piquantes, carrées', 'picea-abies'),
  aide='L\'if est mortel : toutes ses parties sauf la chair rouge de la baie. Ne goûtez rien.')
coniferes = Q('coniferes', 'Comment sont les aiguilles ?',
  ('En bouquets de 2 à 5 dans une petite gaine', 'En bouquets', pins),
  ('En rosettes nombreuses sur de courts rameaux', 'En rosettes', touffes),
  ('Isolées, insérées une à une sur le rameau', 'Une à une', isolees),
  ('Minuscules écailles plaquées sur les rameaux', 'Écailles', ecailles),
  groupe='Conifères')

# ---------- feuilles composées ----------
comp_epines = Q('composees-epines', 'Forme de la feuille et des épines ?',
  ('Feuille pennée simple, folioles ovales à bord lisse ; épines par paires à la base des feuilles', 'Épines par paires', 'robinia-pseudoacacia'),
  ('Feuille souvent deux fois divisée, petites folioles ; épines ramifiées sur le tronc ; longues gousses tordues', 'Épines ramifiées', 'gleditsia-triacanthos'))
comp_dentees = Q('composees-dentees', 'Nombre de folioles et fruits ?',
  ('9 à 19 folioles ; petites baies rouge orangé en bouquets', 'Baies rouges', 'sorbus-aucuparia'),
  ('13 à 21 folioles ; fruits en petites poires ou pommes ; écorce en écailles', 'Petites poires', 'sorbus-domestica'),
  ('15 à 23 longues folioles, odeur de noix ; grosse noix ronde dans une enveloppe verte', 'Odeur de noix', 'juglans-nigra'))
comp_lisses = Q('composees-lisses', 'Nombre et forme des folioles ?',
  ('5 à 9 grandes folioles, odeur de noix au froissement ; noix dans une enveloppe verte', 'Odeur de noix', 'juglans-regia'),
  ('13 à 25 folioles avec 1 ou 2 dents à la base, odeur désagréable ; fruits ailés en grappes', 'Odeur désagréable', 'ailanthus-altissima'),
  ('9 à 17 petites folioles pointues ; gousses étranglées en chapelet', 'Gousses en chapelet', 'styphnolobium-japonicum'))
comp_alt = Q('composees-alternes', 'Rameaux et folioles ?',
  ('Rameaux épineux', 'Épineux', comp_epines),
  ('Folioles dentées en scie', 'Folioles dentées', comp_dentees),
  ('Folioles à bord lisse ou presque', 'Bord lisse', comp_lisses))
comp_opp = Q('composees-opposees', 'Nombre de folioles et rameaux ?',
  ('9 à 13 folioles dentées ; gros bourgeons noirs', 'Bourgeons noirs', 'fraxinus-excelsior'),
  ('3 à 7 folioles irrégulières ; jeunes rameaux verts couverts d\'une pruine bleutée', 'Rameaux verts', 'acer-negundo'),
  ('5 à 7 folioles, forte odeur au froissement ; moelle blanche dans les rameaux ; fleurs en larges ombelles', 'Odeur forte, moelle blanche', 'sambucus-nigra'))
composees = Q('composees', 'Comment sont disposées les folioles ?',
  ('En main : 5 à 7 grandes folioles partant d\'un même point', 'En main', 'aesculus-hippocastanum'),
  ('Trois folioles seulement, comme un trèfle', 'Trois folioles', 'laburnum-anagyroides'),
  ('En plume, feuilles opposées sur le rameau', 'En plume, opposées', comp_opp),
  ('En plume, feuilles alternes sur le rameau', 'En plume, alternes', comp_alt),
  aide='Une feuille composée tombe d\'un bloc : à la base de son axe, pas de bourgeon entre chaque foliole, mais un seul à l\'aisselle de la feuille entière.',
  groupe='Feuilles composées')

# ---------- feuilles simples opposées ----------
erables = Q('erables', 'Taille et forme des lobes ?',
  ('3 lobes arrondis, petite feuille coriace (3 à 6 cm) ; Midi', '3 lobes, petite', 'acer-monspessulanum'),
  ('5 lobes arrondis, petite feuille (5 à 10 cm) ; latex blanc dans le pétiole', '5 lobes arrondis', 'acer-campestre'),
  ('5 lobes terminés en longues pointes fines ; latex blanc dans le pétiole', 'Lobes en pointes fines', 'acer-platanoides'),
  ('5 lobes grossièrement dentés, sans pointes fines ; pas de latex', 'Lobes dentés', 'acer-pseudoplatanus'),
  aide='Cassez le pétiole d\'une feuille : un latex blanc perle chez l\'érable plane et l\'érable champêtre.', groupe='Érables')
grandes_coeur = Q('grandes-coeur', 'Disposition et fruits ?',
  ('Feuilles veloutées par deux ; fleurs mauves en panicules dressées ; capsules ovoïdes', 'Velouté, fleurs mauves', 'paulownia-tomentosa'),
  ('Feuilles souvent par trois, odeur désagréable au froissement ; longs fruits en haricot pendants', 'Longs haricots', 'catalpa-bignonioides'))
simples_opp = Q('simples-opposees', 'Forme de la feuille ?',
  ('Lobée en main (3 à 5 lobes) ; fruits à deux ailes', 'Lobée en main', erables),
  ('Très grande (plus de 20 cm), en cœur, à bord entier', 'Très grande, en cœur', grandes_coeur),
  ('Étroite et coriace, vert-gris dessus, argentée dessous', 'Étroite, argentée', 'olea-europaea'))

# ---------- feuilles simples alternes, lobées ----------
chenes = Q('chenes-lobes', 'Pétiole, base de la feuille et glands ?',
  ('Pétiole très court, deux oreillettes à la base ; glands sur une longue queue', 'Oreillettes, glands à queue', 'quercus-robur'),
  ('Pétiole de 1 à 2 cm, base en coin ; glands sans queue', 'Pétiole long', 'quercus-petraea'),
  ('Dessous et jeunes rameaux duveteux ; petites feuilles ; Sud, sols calcaires', 'Duveteux', 'quercus-pubescens'),
  aide='Comparez plusieurs feuilles : chênes pédonculé et sessile s\'hybrident souvent.', groupe='Chênes')
lob_palm = Q('lobees-main', 'Forme de la feuille et fruits ?',
  ('Écorce qui se détache en plaques ; fruits en boules pendantes', 'Écorce en plaques', 'platanus-hispanica'),
  ('En étoile à 5 ou 7 lobes pointus, brillante ; boules épineuses', 'En étoile', 'liquidambar-styraciflua'),
  ('Épaisse et rugueuse, latex blanc ; figues', 'Rugueuse, latex', 'ficus-carica'),
  ('Quatre lobes, sommet coupé net', 'Sommet coupé net', 'liriodendron-tulipifera'))
lob_petits = Q('lobees-petites', 'Taille, dessous et rameaux ?',
  ('Petite feuille à 3 à 7 lobes profonds ; rameaux épineux', 'Épines, petite', 'crataegus-monogyna'),
  ('Lobes triangulaires pointus ; fruits bruns ponctués', 'Lobes triangulaires', 'sorbus-torminalis'),
  ('Dessous blanc cotonneux ; écorce blanche marquée de losanges', 'Dessous blanc', 'populus-alba'),
  ('Luisante, lobée de façon irrégulière ou pas du tout ; mûres', 'Irrégulière, mûres', 'morus-alba'))
lobees = Q('lobees', 'Forme des lobes ?',
  ('Lobes arrondis de chaque côté de la nervure centrale (feuille de chêne)', 'Feuille de chêne', chenes),
  ('Lobes pointus terminés par une soie ; grande feuille, rouge en automne', 'Lobes à soies', 'quercus-rubra'),
  ('Lobes en main, grande feuille', 'Lobes en main', lob_palm),
  ('Petite feuille ou lobes irréguliers', 'Petits lobes', lob_petits))

# ---------- feuilles simples alternes, entières ----------
ent_pers = Q('entieres-persistantes', 'Taille, odeur et dessous ?',
  ('Très grande (15 à 25 cm), dessous roux feutré ; grandes fleurs blanches', 'Très grande, dessous roux', 'magnolia-grandiflora'),
  ('8 à 10 cm, odeur de laurier au froissement, bord ondulé', 'Odeur de laurier', 'laurus-nobilis'),
  ('10 à 20 cm, très luisante, petites glandes à la base ; odeur d\'amande amère', 'Odeur d\'amande', 'prunus-laurocerasus'),
  ('Petite, dessous gris feutré, parfois bordée de piquants', 'Petite, dessous gris', 'quercus-ilex'),
  aide='Laurier-sauce et laurier-cerise se ressemblent : seul le premier se cuisine. Au moindre doute, n\'utilisez pas la feuille.')
ent_cad = Q('entieres-caduques', 'Forme de la feuille ?',
  ('Ovale, bord ondulé et cilié, nervures bien parallèles', 'Bord cilié', 'fagus-sylvatica'),
  ('Ronde, en cœur ; fleurs roses directement sur les branches', 'Ronde', 'cercis-siliquastrum'),
  ('Ovale, dessous gris velouté', 'Dessous velouté', 'salix-caprea'))
entieres = Q('entieres', 'La feuille reste-t-elle l\'hiver ?',
  ('Oui : épaisse, coriace, luisante', 'Persistante', ent_pers),
  ('Non : mince, tombe en automne', 'Caduque', ent_cad))

# ---------- feuilles simples alternes, dentées ----------
etroites = Q('dentees-etroites', 'Taille de la feuille et port ?',
  ('Dessous argenté et soyeux ; rameaux dressés', 'Dessous argenté', 'salix-alba'),
  ('Rameaux très longs pendant jusqu\'au sol', 'Rameaux pendants', 'salix-babylonica'),
  ('Grande (15 à 25 cm), dents en pointes régulières ; bogues épineuses', 'Grande, bogues', 'castanea-sativa'))
peupliers = Q('peupliers', 'Forme de la feuille ?',
  ('Triangulaire, pointue, bord finement crénelé', 'Triangulaire', 'populus-nigra'),
  ('Ronde, grosses dents arrondies', 'Ronde', 'populus-tremula'))
tilleuls = Q('tilleuls', 'Taille et poils du dessous ?',
  ('3 à 8 cm ; touffes de poils roux à l\'aisselle des nervures, dessous bleuté', 'Poils roux', 'tilia-cordata'),
  ('6 à 12 cm ; poils blancs, feuille velue', 'Poils blancs', 'tilia-platyphyllos'),
  groupe='Tilleuls')
bouleaux = Q('bouleaux', 'Rameaux et feuille ?',
  ('Rameaux pendants couverts de petites verrues, feuille lisse à longue pointe', 'Rameaux à verrues', 'betula-pendula'),
  ('Rameaux duveteux, dressés ; feuille duveteuse ; lieux humides', 'Rameaux duveteux', 'betula-pubescens'),
  groupe='Bouleaux')
rondes = Q('dentees-rondes', 'Bout de la feuille et fruits ?',
  ('Bout tronqué ou échancré, feuille collante jeune ; petits cônes noirs', 'Bout échancré', 'alnus-glutinosa'),
  ('Ronde avec une courte pointe, velue et rêche ; noisettes', 'Courte pointe, velue', 'corylus-avellana'))
coeur = Q('dentees-coeur', 'Pétiole et forme ?',
  ('Pétiole aplati sur les côtés : la feuille tremble au vent', 'Pétiole aplati', peupliers),
  ('En cœur à base asymétrique ; touffes de poils dessous', 'Cœur asymétrique', tilleuls),
  ('En losange ou triangle, doublement dentée ; écorce blanche', 'Losange, écorce blanche', bouleaux),
  ('Ronde, bout arrondi ou échancré', 'Ronde', rondes))
asym = Q('dentees-asymetriques', 'Taille, surface et pointe ?',
  ('Petite et lisse (4 à 8 cm)', 'Petite, lisse', 'ulmus-minor'),
  ('Grande et rugueuse, souvent trois pointes au sommet', 'Grande, rugueuse', 'ulmus-glabra'),
  ('Longue pointe effilée, trois nervures partant de la base, rêche', 'Longue pointe', 'celtis-australis'))
ov_pers = Q('ovales-persistantes', 'Bord et écorce ?',
  ('Bord ondulé à grosses épines', 'Épineuse', 'ilex-aquifolium'),
  ('Petite, dessous gris feutré ; écorce en liège épais', 'Écorce en liège', 'quercus-suber'),
  ('Finement dentée, luisante ; fruits rouges ronds et granuleux', 'Fruits granuleux', 'arbutus-unedo'),
  aide='Les baies de houx sont toxiques.')
prunus = Q('prunus', 'Taille de la feuille et fruits ?',
  ('Grande (8 à 15 cm), pendante ; cerises', 'Grande, cerises', 'prunus-avium'),
  ('Petite (4 à 7 cm) ; fleurs blanches très tôt au printemps ; prunes rondes', 'Petite, prunes', 'prunus-cerasifera'))
pomoides = Q('pommes-poires', 'Forme de la feuille, rameaux et fruits ?',
  ('Ovale arrondie, pétiole court ; petites pommes', 'Petites pommes', 'malus-sylvestris'),
  ('Ovale arrondie à long pétiole ; rameaux épineux ; petites poires', 'Petites poires', 'pyrus-pyraster'),
  ('Grande, étroite et velue, bord presque entier ; nèfles', 'Velue, nèfles', 'mespilus-germanica'))
ov_cad = Q('ovales-caduques', 'Nervures, dessous et pétiole ?',
  ('Nervures parallèles très marquées, feuille plissée, dents doubles', 'Plissée', 'carpinus-betulus'),
  ('Dessous blanc feutré', 'Dessous blanc', 'sorbus-aria'),
  ('Deux petites glandes sur le pétiole près du limbe', 'Glandes au pétiole', prunus),
  ('Ni glandes ni duvet blanc ; fruit en pomme ou en poire', 'Pomme ou poire', pomoides))
ovales = Q('dentees-ovales', 'La feuille reste-t-elle l\'hiver ?',
  ('Oui : coriace et luisante', 'Persistante', ov_pers),
  ('Non : tombe en automne', 'Caduque', ov_cad))
dentees = Q('dentees', 'Forme générale de la feuille ?',
  ('Étroite et allongée (au moins trois fois plus longue que large)', 'Étroite', etroites),
  ('En cœur, ronde ou en triangle', 'Cœur, ronde, triangle', coeur),
  ('Ovale, base asymétrique', 'Base asymétrique', asym),
  ('Ovale, base symétrique', 'Ovale', ovales))

simples_alt = Q('simples-alternes', 'Comment est le bord de la feuille ?',
  ('Profondément découpé en lobes', 'Lobé', lobees),
  ('Entier, sans dents ni lobes', 'Entier', entieres),
  ('Denté ou crénelé', 'Denté', dentees),
  aide='Regardez plusieurs feuilles du même arbre : une feuille isolée peut tromper.')
simples = Q('simples', 'Comment sont disposées les feuilles sur le rameau ?',
  ('Opposées : deux par deux, face à face', 'Opposées', simples_opp),
  ('Alternes : une seule par nœud, en quinconce', 'Alternes', simples_alt),
  ('En éventail, nervures en fourche, en bouquets sur de courts rameaux', 'En éventail', 'ginkgo-biloba'),
  groupe='Feuillus')
feuillus = Q('feuillus', 'La feuille est-elle simple ou composée ?',
  ('Simple : un seul limbe, même profondément découpé', 'Simple', simples),
  ('Composée : plusieurs folioles sur un même axe', 'Composée', composees))
racine = Q('racine', 'Aiguilles, écailles ou feuilles larges ?',
  ('Aiguilles ou écailles', 'Aiguilles ou écailles', coniferes),
  ('Feuilles larges', 'Feuilles larges', feuillus),
  aide='Observez un rameau entier, si possible plusieurs, à hauteur d\'yeux.')

# vérification : chaque espèce de la liste apparaît exactement une fois
liste = [l.split('\t')[0] for l in open(os.path.join(DATA, 'liste.tsv'), encoding='utf8') if l.strip() and not l.startswith('#')]
vues = []
def parcours(n):
    if 'espece' in n: vues.append(n['espece']); return
    for o in n['options']: parcours(o['suite'])
parcours(racine)
manque = set(liste) - set(vues); doubles = {v for v in vues if vues.count(v) > 1}; inconnues = set(vues) - set(liste)
assert not manque and not doubles and not inconnues, (manque, doubles, inconnues)
json.dump(racine, open(os.path.join(DATA, 'cle_feuilles.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(COURTES, open(os.path.join(DATA, 'reponses_courtes_feuilles.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(f'clé avec feuilles : {len(vues)} espèces, {len(COURTES)} questions, {max(len(v) for v in COURTES.values())} réponses au plus')
