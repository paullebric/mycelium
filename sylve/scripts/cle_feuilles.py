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
pins_courts = Q('pins-courts', 'Couleur des aiguilles, écorce et cônes ?',
  ('Bleu-vert, vrillées ; écorce orangée en haut du tronc', 'Écorce orangée', 'pinus-sylvestris'),
  ('Vert sombre, serrées ; écorce grise ; écailles du cône en crochet ; haute montagne', 'Cônes à crochets', 'pinus-uncinata'))
pins2 = Q('pins-2', 'Longueur et aspect des aiguilles ?',
  ('Courtes (3 à 7 cm), raides', 'Courtes', pins_courts),
  ('Fines et souples (6 à 12 cm), vert clair ; région méditerranéenne', 'Fines, vert clair', 'pinus-halepensis'),
  ('Longues et raides (10 à 25 cm)', 'Longues, raides', pins_longs))
pins5 = Q('pins-5', 'Aiguilles et cônes ?',
  ('Raides et denses ; cônes dressés qui tombent sans s\'ouvrir ; haute montagne', 'Raides, montagne', 'pinus-cembra'),
  ('Fines et très souples, bleu-vert ; longs cônes pendants (10 à 20 cm) ; parcs, plantations', 'Souples, longs cônes', 'pinus-strobus'))
pins = Q('pins', 'Combien d\'aiguilles par bouquet ?',
  ('Deux', 'Par 2', pins2),
  ('Cinq', 'Par 5', pins5),
  aide='Détachez un bouquet : les aiguilles sortent ensemble d\'une petite gaine à la base.', groupe='Pins')
ecailles_plans = Q('ecailles-plans', 'Dessous des rameaux, odeur et cônes ?',
  ('Dessous marqué de taches blanches ; odeur fruitée d\'ananas ; petits cônes en urne', 'Odeur d\'ananas', 'thuja-plicata'),
  ('Dessous vert-jaune sans taches nettes ; odeur de pomme ; petits cônes ovoïdes', 'Dessous vert-jaune', 'thuja-occidentalis'),
  ('Dessous marqué de X blancs ; pointe de l\'arbre qui retombe ; petits cônes ronds (8 mm)', 'X blancs, pointe penchée', 'chamaecyparis-lawsoniana'),
  ('Plans irréguliers, vert sombre, sans odeur marquée ; croissance très rapide (haies)', 'Haie, plans irréguliers', 'cupressus-x-leylandii'),
  aide='Retournez un rameau : le dessin du dessous et l\'odeur au froissement font la différence.')
cypres = Q('cypres', 'Couleur, cônes et silhouette ?',
  ('Vert foncé ; cônes ronds de 2 à 4 cm ; silhouette en colonne', 'Colonne, vert foncé', 'cupressus-sempervirens'),
  ('Bleu-gris ; cônes ronds de 2 à 3 cm ; écorce rouge qui s\'écaille', 'Bleu-gris', 'cupressus-arizonica'),
  ('Petites baies bleu-noir pruineuses ; montagnes sèches du Midi', 'Baies bleu-noir', 'juniperus-thurifera'))
alenes = Q('alenes', 'Tronc et cônes ?',
  ('Tronc énorme à écorce rousse spongieuse ; cônes ovoïdes de 5 à 8 cm', 'Écorce spongieuse', 'sequoiadendron-giganteum'),
  ('Aiguilles en alène courbées vers l\'avant ; écorce rousse en lanières ; petits cônes ronds hérissés', 'Aiguilles courbées', 'cryptomeria-japonica'))
ecailles = Q('ecailles', 'Comment sont les rameaux ?',
  ('Aplatis en plans, comme des éventails', 'Aplatis en plans', ecailles_plans),
  ('Ronds, partant dans tous les sens', 'Ronds', cypres),
  ('Couverts d\'écailles pointues en alène', 'Écailles en alène', alenes),
  ('Couverts de grandes écailles triangulaires, raides et très piquantes ; branches en candélabre', 'Grandes écailles piquantes', 'araucaria-araucana'))
cedres = Q('cedres', 'Silhouette de l\'arbre ?',
  ('Branches montantes, aiguilles courtes souvent bleutées', 'Branches montantes', 'cedrus-atlantica'),
  ('Grandes branches étalées en plateaux horizontaux, cime aplatie', 'Étages horizontaux', 'cedrus-libani'),
  ('Rameaux et pointe de l\'arbre qui retombent ; aiguilles longues (3 à 5 cm)', 'Pointe qui retombe', 'cedrus-deodara'))
melezes = Q('melezes', 'Rameaux et cônes ?',
  ('Rameaux jaunâtres ; cônes ovoïdes à écailles droites', 'Écailles droites', 'larix-decidua'),
  ('Rameaux rougeâtres ; aiguilles bleu-vert ; cônes en petite rose à écailles recourbées', 'Cônes en rose', 'larix-kaempferi'))
touffes = Q('touffes', 'Les aiguilles restent-elles l\'hiver ?',
  ('Non : souples, vert tendre, elles jaunissent et tombent en automne', 'Tombent en hiver', melezes),
  ('Oui : raides et piquantes, persistantes', 'Persistantes', cedres),
  groupe='Cèdres et mélèzes')
caduques_plates = Q('aiguilles-caduques', 'Disposition des aiguilles et des rameaux ?',
  ('Opposées deux à deux sur des rameaux opposés', 'Opposées', 'metasequoia-glyptostroboides'),
  ('Alternes ; souvent au bord de l\'eau, avec des « genoux » de bois qui sortent du sol', 'Alternes, bord de l\'eau', 'taxodium-distichum'),
  aide='Ces deux conifères perdent leurs aiguilles en automne, avec les petits rameaux qui les portent.')
epiceas = Q('epiceas', 'Aiguilles et cônes ?',
  ('Vert foncé, peu piquantes ; cônes de 10 à 16 cm', 'Grands cônes', 'picea-abies'),
  ('Très piquantes, dessous bleu-blanc ; cônes de 6 à 10 cm à écailles fines comme du papier', 'Très piquantes, bleutées', 'picea-sitchensis'),
  groupe='Épicéas')
sapins = Q('sapins', 'Longueur, disposition et odeur des aiguilles ?',
  ('2 à 3 cm, bout échancré, en peigne un peu irrégulier', 'Peigne irrégulier', 'abies-alba'),
  ('Denses, vert très foncé luisant, couvrant le dessus du rameau ; sapin de Noël', 'Denses, luisantes', 'abies-nordmanniana'),
  ('Longues (2 à 6 cm), en peigne très plat ; odeur d\'orange au froissement', 'Odeur d\'orange', 'abies-grandis'),
  groupe='Sapins')
isolees_autres = Q('isolees-autres', 'Comment sont les aiguilles et les fruits ?',
  ('Plates, vert sombre, sans bandes blanches nettes ; petites baies rouges, pas de cônes', 'Baies rouges', 'taxus-baccata'),
  ('Plates et souples, odeur fruitée au froissement ; cônes pendants à bractées en trois pointes', 'Cônes à trois pointes', 'pseudotsuga-menziesii'),
  ('Plates, de deux longueurs, deux bandes blanches dessous ; petits cônes ronds ; écorce rousse fibreuse', 'Écorce rousse fibreuse', 'sequoia-sempervirens'),
  ('Piquantes, par trois, deux bandes blanches dessus ; baies rouge-brun ; garrigue', 'Par trois, garrigue', 'juniperus-oxycedrus'),
  aide='L\'if est mortel : toutes ses parties sauf la chair rouge de la baie. Ne goûtez rien.')
isolees = Q('isolees', 'Comment sont les aiguilles ?',
  ('Souples, elles tombent en automne avec leurs petits rameaux', 'Tombent en hiver', caduques_plates),
  ('Piquantes, à section carrée, sur de petits coussinets', 'Piquantes, carrées', epiceas),
  ('Plates, deux bandes blanches dessous ; cônes dressés qui se défont sur l\'arbre', 'Cônes dressés', sapins),
  ('Autres : cônes pendants, petites baies…', 'Autres', isolees_autres))
coniferes = Q('coniferes', 'Comment sont les aiguilles ?',
  ('En bouquets de 2 à 5 dans une petite gaine', 'En bouquets', pins),
  ('En rosettes nombreuses sur de courts rameaux', 'En rosettes', touffes),
  ('Isolées, insérées une à une (ou par trois) sur le rameau', 'Une à une', isolees),
  ('Minuscules écailles plaquées sur les rameaux', 'Écailles', ecailles),
  groupe='Conifères')

# ---------- palmiers ----------
palmiers = Q('palmiers', 'Forme des palmes ?',
  ('En éventail ; tronc couvert de fibres brunes', 'En éventail', 'trachycarpus-fortunei'),
  ('En plume, très longues ; gros tronc marqué de cicatrices en losanges', 'En plume', 'phoenix-canariensis'),
  groupe='Palmiers')

# ---------- feuilles composées ----------
comp_epines = Q('composees-epines', 'Forme de la feuille et des épines ?',
  ('Feuille pennée simple, folioles ovales à bord lisse ; épines par paires à la base des feuilles', 'Épines par paires', 'robinia-pseudoacacia'),
  ('Feuille souvent deux fois divisée, petites folioles ; épines ramifiées sur le tronc ; longues gousses tordues', 'Épines ramifiées', 'gleditsia-triacanthos'))
sorbiers = Q('sorbiers-composes', 'Nombre de folioles et fruits ?',
  ('9 à 19 folioles ; petites baies rouge orangé en bouquets', 'Baies rouges', 'sorbus-aucuparia'),
  ('13 à 21 folioles ; fruits en petites poires ou pommes ; écorce en écailles', 'Petites poires', 'sorbus-domestica'))
comp_dentees = Q('composees-dentees', 'Folioles, odeur et fruits ?',
  ('Fruits en baies ou en petites poires', 'Baies, petites poires', sorbiers),
  ('15 à 23 longues folioles, odeur de noix ; grosse noix ronde dans une enveloppe verte', 'Odeur de noix', 'juglans-nigra'),
  ('Très longue feuille (jusqu\'à 50 cm) ; fruits ailés en longues grappes pendantes', 'Longues grappes ailées', 'pterocarya-fraxinifolia'),
  ('Folioles grossièrement dentées ou découpées ; fruits en lanternes de papier', 'Lanternes', 'koelreuteria-paniculata'))
comp_odeur = Q('composees-odeur', 'Odeur au froissement et fruits ?',
  ('Odeur de noix ; 5 à 9 grandes folioles ; noix dans une enveloppe verte', 'Odeur de noix', 'juglans-regia'),
  ('Odeur désagréable ; 13 à 25 folioles avec 1 ou 2 dents à la base ; fruits ailés en grappes', 'Odeur désagréable', 'ailanthus-altissima'),
  ('Odeur de résine (térébenthine) ; 5 à 11 folioles ; petits fruits rouges puis bruns ; Midi', 'Odeur de résine', 'pistacia-terebinthus'))
comp_gousses = Q('composees-gousses', 'Gousses et feuillage ?',
  ('Gousses étranglées en chapelet ; 9 à 17 petites folioles pointues ; caduc', 'Gousses en chapelet', 'styphnolobium-japonicum'),
  ('Grandes gousses brunes ; folioles rondes, coriaces et persistantes ; Midi', 'Folioles coriaces', 'ceratonia-siliqua'))
comp_lisses = Q('composees-lisses', 'Qu\'est-ce qui la distingue ?',
  ('Une odeur nette au froissement', 'Odeur', comp_odeur),
  ('Des fruits en gousses', 'Gousses', comp_gousses))
bipennees = Q('bipennees', 'Feuillage et fleurs ?',
  ('Persistant, gris-bleu argenté ; fleurs en petites boules jaunes en plein hiver', 'Boules jaunes', 'acacia-dealbata'),
  ('Caduc, vert ; fleurs en pompons roses soyeux en été', 'Pompons roses', 'albizia-julibrissin'))
comp_alt = Q('composees-alternes', 'Rameaux et folioles ?',
  ('Deux fois divisée : une fine plume de petites folioles, sans épines', 'Plume fine', bipennees),
  ('Rameaux épineux', 'Épineux', comp_epines),
  ('Folioles dentées en scie', 'Folioles dentées', comp_dentees),
  ('Folioles à bord lisse ou presque', 'Bord lisse', comp_lisses))
comp_opp = Q('composees-opposees', 'Nombre de folioles et rameaux ?',
  ('9 à 13 folioles dentées ; gros bourgeons noirs', 'Bourgeons noirs', 'fraxinus-excelsior'),
  ('5 à 9 folioles à petite queue ; bourgeons gris ; fleurs blanches plumeuses en mai', 'Bourgeons gris, fleurs', 'fraxinus-ornus'),
  ('3 à 7 folioles irrégulières ; jeunes rameaux verts couverts d\'une pruine bleutée', 'Rameaux verts', 'acer-negundo'),
  ('5 à 7 folioles, forte odeur au froissement ; moelle blanche dans les rameaux ; fleurs en larges ombelles', 'Odeur forte, moelle blanche', 'sambucus-nigra'))
marronniers = Q('marronniers', 'Folioles et fleurs ?',
  ('5 à 7 grandes folioles sans queue ; fleurs blanches ; bogue épineuse', 'Fleurs blanches', 'aesculus-hippocastanum'),
  ('5 folioles plus sombres et gaufrées ; fleurs rose-rouge ; bogue presque lisse', 'Fleurs rouges', 'aesculus-x-carnea'),
  groupe='Marronniers')
composees = Q('composees', 'Comment sont disposées les folioles ?',
  ('En main : 5 à 7 grandes folioles partant d\'un même point', 'En main', marronniers),
  ('Trois folioles seulement, comme un trèfle', 'Trois folioles', 'laburnum-anagyroides'),
  ('En plume, feuilles opposées sur le rameau', 'En plume, opposées', comp_opp),
  ('En plume, feuilles alternes sur le rameau', 'En plume, alternes', comp_alt),
  aide='Une feuille composée tombe d\'un bloc : à la base de son axe, pas de bourgeon entre chaque foliole, mais un seul à l\'aisselle de la feuille entière.',
  groupe='Feuilles composées')

# ---------- feuilles simples opposées ----------
erables_petits = Q('erables-petits', 'Nombre de lobes et région ?',
  ('3 lobes arrondis, petite feuille coriace (3 à 6 cm) ; Midi', '3 lobes, petite', 'acer-monspessulanum'),
  ('5 lobes arrondis, petite feuille (5 à 10 cm) ; latex blanc dans le pétiole', '5 lobes arrondis', 'acer-campestre'),
  ('3 à 5 lobes peu profonds et obtus, feuille large (6 à 12 cm) ; montagnes du Sud', 'Lobes peu profonds', 'acer-opalus'))
erables_grands = Q('erables-grands', 'Forme des lobes ?',
  ('5 lobes terminés en longues pointes fines ; latex blanc dans le pétiole', 'Lobes en pointes fines', 'acer-platanoides'),
  ('5 lobes grossièrement dentés, sans pointes fines ; pas de latex', 'Lobes dentés', 'acer-pseudoplatanus'),
  ('5 lobes très profonds et découpés ; dessous blanc argenté', 'Très découpée, argentée', 'acer-saccharinum'))
erables = Q('erables', 'Taille de la feuille et forme des lobes ?',
  ('Petite ou moyenne, lobes arrondis ou obtus', 'Lobes arrondis', erables_petits),
  ('Grande (10 à 20 cm), lobes pointus ou dentés', 'Lobes pointus', erables_grands),
  aide='Cassez le pétiole d\'une feuille : un latex blanc perle chez l\'érable plane et l\'érable champêtre.', groupe='Érables')
grandes_coeur = Q('grandes-coeur', 'Disposition et fruits ?',
  ('Feuilles veloutées par deux ; fleurs mauves en panicules dressées ; capsules ovoïdes', 'Velouté, fleurs mauves', 'paulownia-tomentosa'),
  ('Feuilles souvent par trois, odeur désagréable au froissement ; longs fruits en haricot pendants', 'Longs haricots', 'catalpa-bignonioides'))
opp_pers = Q('opposees-persistantes', 'Forme de la feuille ?',
  ('Étroite, vert-gris dessus, argentée dessous ; olives', 'Étroite, argentée', 'olea-europaea'),
  ('Ovale, vert sombre luisant, souvent finement dentée ; petits fruits noirs', 'Ovale, luisante', 'phillyrea-latifolia'))
opp_ovales = Q('opposees-ovales', 'Feuille, écorce et fruits ?',
  ('Nervures courbées vers la pointe ; fleurs jaunes dès février ; fruits rouges allongés', 'Nervures courbes', 'cornus-mas'),
  ('Petite, presque sans pétiole ; écorce lisse qui pèle ; fleurs froissées roses en été', 'Écorce qui pèle', 'lagerstroemia-indica'),
  ('Étroite et luisante ; rameaux un peu épineux ; grenades', 'Grenades', 'punica-granatum'))
simples_opp = Q('simples-opposees', 'Forme de la feuille ?',
  ('Lobée en main (3 à 5 lobes) ; fruits à deux ailes', 'Lobée en main', erables),
  ('Très grande (plus de 20 cm), en cœur, à bord entier', 'Très grande, en cœur', grandes_coeur),
  ('Épaisse et coriace, persistante', 'Persistante', opp_pers),
  ('Ovale ou étroite, mince, caduque', 'Ovale, caduque', opp_ovales))

# ---------- feuilles simples alternes, lobées ----------
chenes_velus = Q('chenes-velus', 'Lobes et région ?',
  ('Lobes peu profonds ; petites feuilles ; Sud, sols calcaires', 'Lobes peu profonds', 'quercus-pubescens'),
  ('Lobes profonds et étroits ; dessous très velouté ; Ouest et Sud-Ouest, sols sableux', 'Lobes profonds, velouté', 'quercus-pyrenaica'))
chenes = Q('chenes-lobes', 'Pétiole, poils et glands ?',
  ('Pétiole très court, deux oreillettes à la base ; glands sur une longue queue', 'Oreillettes, glands à queue', 'quercus-robur'),
  ('Pétiole de 1 à 2 cm, base en coin ; glands sans queue', 'Pétiole long', 'quercus-petraea'),
  ('Dessous et jeunes rameaux duveteux', 'Duveteux', chenes_velus),
  ('Lobes irréguliers un peu pointus ; longs filaments autour des bourgeons ; cupule chevelue', 'Cupule chevelue', 'quercus-cerris'),
  aide='Comparez plusieurs feuilles : chênes pédonculé et sessile s\'hybrident souvent.', groupe='Chênes')
chenes_am = Q('chenes-americains', 'Profondeur des lobes ?',
  ('Lobes peu profonds (jusqu\'au tiers) ; grande feuille', 'Peu profonds', 'quercus-rubra'),
  ('Lobes profonds, creux en U ; feuille moyenne ; branches basses retombantes', 'Creux en U', 'quercus-palustris'),
  ('Lobes très profonds, creux arrondis en C ; rouge écarlate en automne', 'Creux en C', 'quercus-coccinea'),
  groupe='Chênes d\'Amérique')
lob_palm = Q('lobees-main', 'Forme de la feuille et fruits ?',
  ('Écorce qui se détache en plaques ; fruits en boules pendantes', 'Écorce en plaques', 'platanus-hispanica'),
  ('En étoile à 5 ou 7 lobes pointus, brillante ; boules épineuses', 'En étoile', 'liquidambar-styraciflua'),
  ('Épaisse et rugueuse, latex blanc ; figues', 'Rugueuse, latex', 'ficus-carica'),
  ('Quatre lobes, sommet coupé net', 'Sommet coupé net', 'liriodendron-tulipifera'))
dessous_blanc = Q('lobees-dessous-blanc', 'Lobes et écorce ?',
  ('Lobes en main ; écorce blanche marquée de losanges', 'Écorce blanche', 'populus-alba'),
  ('Lobes courts et triangulaires tout autour ; dessous gris ; fruits orangés', 'Lobes courts', 'sorbus-latifolia'),
  ('Lobes plus marqués vers la base ; dessous gris-jaune ; fruits rouges', 'Lobes à la base', 'sorbus-intermedia'))
muriers = Q('muriers', 'Surface de la feuille et fruits ?',
  ('Luisante et lisse ; mûres blanches, roses ou noires', 'Lisse, luisante', 'morus-alba'),
  ('Rêche dessus, velue dessous ; grosses mûres noires très juteuses', 'Rêche', 'morus-nigra'),
  groupe='Mûriers')
lob_petits = Q('lobees-petites', 'Taille, dessous et rameaux ?',
  ('Petite feuille à 3 à 7 lobes profonds ; rameaux épineux', 'Épines, petite', 'crataegus-monogyna'),
  ('Lobes triangulaires pointus, dessous vert ; fruits bruns ponctués', 'Lobes triangulaires', 'sorbus-torminalis'),
  ('Dessous blanc ou gris feutré', 'Dessous blanc', dessous_blanc),
  ('Lobée de façon irrégulière ou pas du tout ; mûres', 'Irrégulière, mûres', muriers))
lobees = Q('lobees', 'Forme des lobes ?',
  ('Lobes arrondis de chaque côté de la nervure centrale (feuille de chêne)', 'Feuille de chêne', chenes),
  ('Lobes pointus terminés par une soie', 'Lobes à soies', chenes_am),
  ('Lobes en main, grande feuille', 'Lobes en main', lob_palm),
  ('Petite feuille ou lobes irréguliers', 'Petits lobes', lob_petits))

# ---------- feuilles simples alternes, entières ----------
odeurs = Q('persistantes-odeur', 'Quelle odeur ?',
  ('De laurier ; 8 à 10 cm, bord ondulé', 'Laurier', 'laurus-nobilis'),
  ('D\'amande amère ; 10 à 20 cm, très luisante, petites glandes à la base', 'Amande amère', 'prunus-laurocerasus'),
  ('D\'eucalyptus ; longue feuille en faux, pendante, gris-vert', 'Eucalyptus', 'eucalyptus-globulus'),
  aide='Laurier-sauce et laurier-cerise se ressemblent : seul le premier se cuisine. Au moindre doute, n\'utilisez pas la feuille.')
ent_pers = Q('entieres-persistantes', 'Taille, odeur et dessous ?',
  ('Forte odeur quand on la froisse', 'Odeur forte', odeurs),
  ('Très grande (15 à 25 cm), dessous roux feutré ; grandes fleurs blanches', 'Très grande, dessous roux', 'magnolia-grandiflora'),
  ('Petite, dessous gris feutré, parfois bordée de piquants', 'Petite, dessous gris', 'quercus-ilex'))
cad_bord = Q('entieres-bord', 'Bord et base de la feuille ?',
  ('Bord cilié, nervures bien parallèles, base symétrique', 'Bord cilié', 'fagus-sylvatica'),
  ('Bord ondulé seulement vers le sommet, base asymétrique ; écorce en plaques', 'Ondulée au sommet', 'parrotia-persica'))
cad_rondes = Q('entieres-rondes', 'Forme et fleurs ?',
  ('En cœur ; fleurs roses directement sur les branches ; gousses', 'En cœur, fleurs roses', 'cercis-siliquastrum'),
  ('Ovale-ronde à long pétiole ; fleurs en panaches plumeux comme une perruque', 'Panaches plumeux', 'cotinus-coggygria'))
cad_luisantes = Q('entieres-luisantes', 'Taille et fruits ?',
  ('Grande (10 à 18 cm), coriace ; kakis orange', 'Kakis', 'diospyros-kaki'),
  ('Moyenne (5 à 12 cm), groupée au bout des rameaux ; rouge vif en automne ; lieux humides', 'Rouge vif en automne', 'nyssa-sylvatica'))
cad_mates = Q('entieres-mates', 'Taille et fleurs ?',
  ('Ovale, dessous gris velouté ; chatons argentés au printemps', 'Dessous velouté', 'salix-caprea'),
  ('Grande (10 à 20 cm), plus large au sommet ; grosses fleurs roses en tulipe avant les feuilles', 'Fleurs en tulipe', 'magnolia-x-soulangeana'))
ent_cad = Q('entieres-caduques', 'Forme de la feuille ?',
  ('Bord cilié ou ondulé', 'Bord cilié ou ondulé', cad_bord),
  ('Ronde ou en cœur', 'Ronde', cad_rondes),
  ('Ovale, épaisse et luisante', 'Luisante', cad_luisantes),
  ('Ovale, mate', 'Mate', cad_mates))
entieres = Q('entieres', 'La feuille reste-t-elle l\'hiver ?',
  ('Oui : épaisse, coriace, luisante', 'Persistante', ent_pers),
  ('Non : mince, tombe en automne', 'Caduque', ent_cad))

# ---------- feuilles simples alternes, dentées ----------
etroites = Q('dentees-etroites', 'Taille de la feuille et port ?',
  ('Dessous argenté et soyeux ; rameaux dressés', 'Dessous argenté', 'salix-alba'),
  ('Rameaux très longs pendant jusqu\'au sol', 'Rameaux pendants', 'salix-babylonica'),
  ('Grande (15 à 25 cm), dents en pointes régulières ; bogues épineuses', 'Grande, bogues', 'castanea-sativa'))
peupliers = Q('peupliers', 'Forme de la feuille et silhouette ?',
  ('Triangulaire, pointue ; arbre étalé, tronc à grosses bosses', 'Triangulaire, étalé', 'populus-nigra'),
  ('En losange, plus large que longue ; silhouette en colonne étroite', 'Silhouette en colonne', 'populus-nigra-italica'),
  ('Triangulaire large, bord cilié ; deux glandes en haut du pétiole ; plantations en lignes', 'Plantations en lignes', 'populus-x-canadensis'),
  ('Ronde, grosses dents arrondies', 'Ronde', 'populus-tremula'),
  groupe='Peupliers')
tilleuls = Q('tilleuls', 'Taille et dessous de la feuille ?',
  ('3 à 8 cm ; touffes de poils roux à l\'aisselle des nervures, dessous bleuté', 'Poils roux', 'tilia-cordata'),
  ('6 à 12 cm ; poils blancs, feuille velue', 'Feuille velue', 'tilia-platyphyllos'),
  ('6 à 10 cm, lisse ; petites touffes de poils clairs dessous ; arbre de rue', 'Lisse, arbre de rue', 'tilia-x-europaea'),
  ('Dessous blanc argenté feutré', 'Dessous argenté', 'tilia-tomentosa'),
  groupe='Tilleuls')
en_coeur = Q('dentees-en-coeur', 'Base et dents de la feuille ?',
  ('Base asymétrique, dents fines ; touffes de poils dessous', 'Base asymétrique', tilleuls),
  ('Base symétrique, grosses dents pointues ; grandes bractées blanches au printemps', 'Bractées blanches', 'davidia-involucrata'))
bouleaux = Q('bouleaux', 'Rameaux et feuille ?',
  ('Rameaux pendants couverts de petites verrues, feuille lisse à longue pointe', 'Rameaux à verrues', 'betula-pendula'),
  ('Rameaux duveteux, dressés ; feuille duveteuse ; lieux humides', 'Rameaux duveteux', 'betula-pubescens'),
  groupe='Bouleaux')
aulnes = Q('aulnes', 'Forme et dessous de la feuille ?',
  ('Bout tronqué ou échancré, feuille collante jeune', 'Bout échancré', 'alnus-glutinosa'),
  ('En cœur, luisante, finement dentée ; cônes plus gros (2 à 3 cm)', 'En cœur, luisante', 'alnus-cordata'),
  ('Ovale pointue, dessous gris velu, doublement dentée ; montagne', 'Dessous gris', 'alnus-incana'),
  groupe='Aulnes')
noisetiers = Q('noisetiers', 'Port de l\'arbre ?',
  ('Arbuste en touffe de nombreuses tiges ; noisettes dans un étui court', 'En touffe', 'corylus-avellana'),
  ('Grand arbre à tronc unique, écorce liégeuse ; noisettes dans un étui frangé', 'Grand arbre', 'corylus-colurna'))
rondes = Q('dentees-rondes', 'Quels fruits ?',
  ('Petits cônes noirs', 'Petits cônes', aulnes),
  ('Noisettes', 'Noisettes', noisetiers))
coeur = Q('dentees-coeur', 'Pétiole et forme ?',
  ('Pétiole aplati sur les côtés : la feuille tremble au vent', 'Pétiole aplati', peupliers),
  ('En cœur, pointue', 'En cœur', en_coeur),
  ('En losange ou triangle, doublement dentée ; écorce blanche', 'Losange, écorce blanche', bouleaux),
  ('Ronde à ovale large ; petits cônes ou noisettes', 'Ronde', rondes))
ormes = Q('ormes', 'Taille, surface et fruits ?',
  ('Petite et lisse (4 à 8 cm), base asymétrique', 'Petite, lisse', 'ulmus-minor'),
  ('Grande et rugueuse, souvent trois pointes au sommet', 'Grande, rugueuse', 'ulmus-glabra'),
  ('Base très asymétrique ; fruits ciliés sur de longues queues', 'Fruits à longue queue', 'ulmus-laevis'),
  ('Très petite (2 à 6 cm), presque symétrique, dents simples', 'Très petite', 'ulmus-pumila'),
  groupe='Ormes')
micocouliers = Q('micocouliers', 'Pointe, dents et surface ?',
  ('Longue pointe effilée, dentée jusqu\'à la base, rêche', 'Longue pointe', 'celtis-australis'),
  ('Plus large, pointe courte, dents surtout dans le haut, lisse', 'Pointe courte', 'celtis-occidentalis'),
  groupe='Micocouliers')
asym = Q('dentees-asymetriques', 'Nervures et dents ?',
  ('Nombreuses nervures parallèles, dents doubles', 'Dents doubles', ormes),
  ('Trois nervures partant de la base', 'Trois nervures', micocouliers),
  ('Dents simples, régulières, en pointes arrondies ; écorce qui s\'écaille en plaques orangées', 'Dents régulières', 'zelkova-serrata'))
epineuses_pers = Q('persistantes-epineuses', 'Taille de la feuille et port ?',
  ('5 à 10 cm, luisante ; baies rouges', 'Grande, baies rouges', 'ilex-aquifolium'),
  ('2 à 4 cm, raide, verte des deux côtés ; buisson de garrigue à glands', 'Petite, garrigue', 'quercus-coccifera'),
  aide='Les baies de houx sont toxiques.')
grandes_pers = Q('persistantes-grandes', 'Surface, dessous et pétiole ?',
  ('Très grande (15 à 30 cm), gaufrée, dessous roux feutré ; fleurs en hiver', 'Gaufrée, dessous roux', 'eriobotrya-japonica'),
  ('10 à 15 cm, lisse et luisante, pétiole rouge ; fleurs blanches en longues grappes', 'Pétiole rouge', 'prunus-lusitanica'))
ov_pers = Q('ovales-persistantes', 'Bord et écorce ?',
  ('Bord ondulé à épines', 'Épineuse', epineuses_pers),
  ('Petite, dessous gris feutré ; écorce en liège épais', 'Écorce en liège', 'quercus-suber'),
  ('Moyenne, finement dentée, luisante ; fruits rouges ronds et granuleux', 'Fruits granuleux', 'arbutus-unedo'),
  ('Grande (10 cm et plus)', 'Grande', grandes_pers))
cerisiers_grands = Q('prunus-grands', 'Fleurs et fruits ?',
  ('Pendante ; fleurs blanches simples ; cerises', 'Cerises', 'prunus-avium'),
  ('Longue pointe, dents en arêtes ; fleurs roses doubles ; arbre de rue ou de jardin', 'Fleurs roses doubles', 'prunus-serrulata'),
  ('Fleurs blanches en grappes pendantes ; petits fruits noirs amers', 'Grappes pendantes', 'prunus-padus'))
cerisiers_petits = Q('prunus-petits', 'Forme de la feuille et fruits ?',
  ('Ovale, mate ; fleurs blanches très tôt au printemps ; prunes rondes', 'Prunes', 'prunus-cerasifera'),
  ('Étroite et luisante, poils roux le long de la nervure dessous ; fruits noirs en grappes', 'Poils roux dessous', 'prunus-serotina'),
  ('Presque ronde, petite et luisante ; odeur de foin coupé ; Midi', 'Presque ronde', 'prunus-mahaleb'))
prunus = Q('prunus', 'Taille de la feuille ?',
  ('Grande (8 à 15 cm)', 'Grande', cerisiers_grands),
  ('Petite à moyenne (3 à 8 cm)', 'Petite', cerisiers_petits),
  groupe='Cerisiers et pruniers')
pommiers = Q('pommiers', 'Dessous de la feuille et fruits ?',
  ('Feuille glabre ; rameaux parfois épineux ; petites pommes acides', 'Petites pommes', 'malus-sylvestris'),
  ('Dessous duveteux ; grosses pommes', 'Grosses pommes', 'malus-domestica'))
poiriers = Q('poiriers', 'Rameaux et fruits ?',
  ('Rameaux épineux ; petites poires âpres', 'Épineux', 'pyrus-pyraster'),
  ('Pas d\'épines ; grosses poires', 'Grosses poires', 'pyrus-communis'))
pomoides = Q('pommes-poires', 'Quels fruits ?',
  ('Des pommes', 'Pommes', pommiers),
  ('Des poires ; feuille ronde à long pétiole', 'Poires', poiriers),
  ('Des nèfles ; feuille grande, étroite et velue, bord presque entier', 'Nèfles', 'mespilus-germanica'))
charmes = Q('charmes', 'Écorce et fruits ?',
  ('Écorce grise lisse, tronc cannelé ; fruits à trois ailes', 'Écorce lisse', 'carpinus-betulus'),
  ('Écorce brune qui s\'écaille en lanières ; fruits en cônes de houblon', 'Cônes de houblon', 'ostrya-carpinifolia'))
ov_cad = Q('ovales-caduques', 'Nervures, dessous et pétiole ?',
  ('Nervures parallèles très marquées, feuille plissée, dents doubles', 'Plissée', charmes),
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
  ('Palmes géantes au sommet d\'un tronc sans branches', 'Palmier', palmiers),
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
