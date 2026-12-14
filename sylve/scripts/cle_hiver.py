# Clé de Sylve « hiver » : écrit sylve/data/cle_hiver.json et sylve/data/reponses_courtes_hiver.json.
# Les arbres à feuillage persistant (conifères sauf le mélèze, feuillus persistants) gardent les questions
# de la clé avec feuilles ; les arbres nus se reconnaissent aux bourgeons, à l'écorce, aux épines et
# aux fruits restés sur l'arbre. Les nœuds propres à l'hiver ont un identifiant en « h- ».
import json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import cle_feuilles as F  # noqa: E402  (construit aussi la clé avec feuilles)

Q, DATA = F.Q, F.DATA

# ---------- encore vert : conifères (sans les mélèzes, le métaséquoia et le cyprès chauve) ----------
cedres = Q('h-cedres', 'Silhouette de l\'arbre ?',
  ('Branches montantes, aiguilles courtes souvent bleutées', 'Branches montantes', 'cedrus-atlantica'),
  ('Grandes branches étalées en plateaux horizontaux, cime aplatie', 'Étages horizontaux', 'cedrus-libani'),
  ('Rameaux et pointe de l\'arbre qui retombent ; aiguilles longues (3 à 5 cm)', 'Pointe qui retombe', 'cedrus-deodara'),
  groupe='Cèdres')
isolees = Q('h-isolees', 'Comment sont les aiguilles ?',
  ('Piquantes, à section carrée, sur de petits coussinets', 'Piquantes, carrées', F.epiceas),
  ('Plates, deux bandes blanches dessous ; cônes dressés qui se défont sur l\'arbre', 'Cônes dressés', F.sapins),
  ('Autres : cônes pendants, petites baies…', 'Autres', F.isolees_autres))
coniferes = Q('h-coniferes', 'Comment sont les aiguilles ?',
  ('En bouquets de 2 à 5 dans une petite gaine', 'En bouquets', F.pins),
  ('En rosettes nombreuses sur de courts rameaux', 'En rosettes', cedres),
  ('Isolées, insérées une à une (ou par trois) sur le rameau', 'Une à une', isolees),
  ('Minuscules écailles plaquées sur les rameaux', 'Écailles', F.ecailles),
  groupe='Conifères')

# ---------- encore vert : feuillus persistants ----------
chenes_pers = Q('h-chenes-persistants', 'Écorce du tronc ?',
  ('Gris foncé, finement crevassée', 'Écorce grise', 'quercus-ilex'),
  ('Liège épais, crevassé, élastique sous le doigt', 'Écorce en liège', 'quercus-suber'),
  groupe='Chênes verts')
tres_grandes = Q('h-persistantes-tres-grandes', 'Bord et surface ?',
  ('Bord lisse, très luisante, dessous roux feutré', 'Bord lisse', 'magnolia-grandiflora'),
  ('Dentée, gaufrée, dessous roux feutré ; fleurs blanches en plein hiver', 'Gaufrée, fleurs en hiver', 'eriobotrya-japonica'))
dentees_pers = Q('h-persistantes-dentees', 'Fruits et pétiole ?',
  ('Fruits rouges granuleux et fleurs en clochettes en même temps', 'Fruits granuleux', 'arbutus-unedo'),
  ('Pétiole rouge ; grappes de petits fruits pourpres', 'Pétiole rouge', 'prunus-lusitanica'))
pers_alternes = Q('h-persistantes-alternes', 'Taille et odeur de la feuille ?',
  ('Petite (3 à 7 cm), dessous gris feutré', 'Petite, dessous gris', chenes_pers),
  ('Forte odeur au froissement (laurier, amande amère, eucalyptus)', 'Odeur forte', F.odeurs),
  ('Très grande (15 cm et plus)', 'Très grande', tres_grandes),
  ('Moyenne, finement dentée, luisante', 'Finement dentée', dentees_pers))
comp_pers = Q('h-composees-persistantes', 'Forme des folioles et fleurs ?',
  ('Folioles rondes et coriaces ; grandes gousses brunes', 'Gousses brunes', 'ceratonia-siliqua'),
  ('Fine plume gris-bleu ; boules jaunes parfumées en février', 'Boules jaunes', 'acacia-dealbata'))
epineuses = Q('h-persistantes-epineuses', 'Taille de la feuille et port ?',
  ('5 à 10 cm, luisante ; baies rouges', 'Grande, baies rouges', 'ilex-aquifolium'),
  ('2 à 4 cm, raide ; buisson de garrigue', 'Petite, garrigue', 'quercus-coccifera'),
  aide='Les baies de houx sont toxiques.')
opp_pers = Q('h-opposees-persistantes', 'Forme de la feuille ?',
  ('Étroite, vert-gris dessus, argentée dessous', 'Étroite, argentée', 'olea-europaea'),
  ('Ovale, vert sombre luisant', 'Ovale, luisante', 'phillyrea-latifolia'))
persistants = Q('h-persistants', 'Forme de la feuille ?',
  ('Composée de folioles ou de fines plumes', 'Composée', comp_pers),
  ('Bordée d\'épines', 'Épineuse', epineuses),
  ('Simple, opposée deux à deux', 'Opposée', opp_pers),
  ('Simple, alterne, sans épines', 'Alterne', pers_alternes),
  groupe='Feuillus persistants')

# ---------- branches nues : bourgeons opposés ----------
moelle = Q('h-moelle', 'Rameaux et fruits ?',
  ('Écorce couverte de petites bosses liégeuses ; moelle blanche ; bourgeons violacés', 'Moelle blanche', 'sambucus-nigra'),
  ('Rameaux creux ; boutons floraux bruns et veloutés déjà formés ; capsules ovoïdes', 'Boutons veloutés', 'paulownia-tomentosa'),
  ('Cicatrices rondes souvent par trois ; longs fruits en haricot pendants', 'Longs haricots', 'catalpa-bignonioides'))
erables_vr = Q('h-erables-gros', 'Couleur des bourgeons et écorce ?',
  ('Gros bourgeons verts aux écailles bordées de brun', 'Bourgeons verts', 'acer-pseudoplatanus'),
  ('Bourgeons rouge-brun, le terminal gros et arrondi ; rameaux brun luisant', 'Bourgeons rouges', 'acer-platanoides'),
  ('Bourgeons rouges en bouquets, fleurs rouges dès février ; écorce gris argenté qui s\'écaille en bandes', 'Fleurs en février', 'acer-saccharinum'))
erables_br = Q('h-erables-petits', 'Rameaux et région ?',
  ('Rameaux souvent à ailes de liège ; bourgeons duveteux', 'Ailes de liège', 'acer-campestre'),
  ('Arbre tortueux du Midi ; fruits ailés restés sur l\'arbre', 'Midi, tortueux', 'acer-monspessulanum'),
  ('Bourgeons bruns pointus, glabres ; écorce gris-rose qui s\'écaille ; montagnes du Sud', 'Montagnes du Sud', 'acer-opalus'))
erables = Q('h-erables', 'Taille et couleur des bourgeons ?',
  ('Gros, verts ou rouges', 'Gros', erables_vr),
  ('Petits, bruns', 'Petits, bruns', erables_br),
  groupe='Érables')
marronniers = Q('h-marronniers', 'Bourgeons ?',
  ('Très collants, brun-rouge luisant', 'Très collants', 'aesculus-hippocastanum'),
  ('Peu collants, plus petits, rouge sombre', 'Peu collants', 'aesculus-x-carnea'),
  groupe='Marronniers')
frenes = Q('h-frenes', 'Couleur des bourgeons ?',
  ('Noirs, mats, comme du velours', 'Noirs', 'fraxinus-excelsior'),
  ('Gris, poudrés ; grappes de fruits ailés étroits', 'Gris', 'fraxinus-ornus'),
  groupe='Frênes')
opp_bourgeons = Q('h-opposes-bourgeons', 'Taille et couleur des bourgeons ?',
  ('Très gros (plus de 1 cm), avec de grandes cicatrices en fer à cheval', 'Très gros', marronniers),
  ('Mats, noirs ou gris, comme du velours', 'Noirs ou gris', frenes),
  ('Verts, rouges ou bruns, écailles bien visibles ; fruits à deux ailes', 'Écailles visibles', erables))
opp_petits = Q('h-opposes-petits', 'Écorce, fleurs et fruits ?',
  ('Boutons floraux ronds sur de courts pieds ; fleurs jaunes dès février', 'Fleurs jaunes en février', 'cornus-mas'),
  ('Écorce lisse qui pèle en plaques ; capsules rondes au bout des rameaux', 'Écorce qui pèle', 'lagerstroemia-indica'),
  ('Rameaux fins un peu épineux ; grenades sèches restées sur l\'arbre', 'Grenades', 'punica-granatum'))
opposes = Q('h-opposes', 'Comment sont les rameaux ?',
  ('Gros et mous, à moelle large ou creuse', 'Gros, à moelle', moelle),
  ('Verts ou violacés, couverts d\'une pruine bleutée', 'Pruine bleutée', 'acer-negundo'),
  ('Ordinaires, bourgeons bien visibles', 'Bourgeons visibles', opp_bourgeons),
  ('Fins, petits bourgeons ; petit arbre souvent buissonnant', 'Petit arbre', opp_petits))

# ---------- branches nues : bourgeons alternes ----------
epines = Q('h-epines', 'Où sont les épines ?',
  ('Par paires, de part et d\'autre de chaque bourgeon', 'Par paires', 'robinia-pseudoacacia'),
  ('Grandes épines ramifiées sur le tronc ; longues gousses tordues', 'Ramifiées sur le tronc', 'gleditsia-triacanthos'),
  ('Courtes et fines sur les rameaux ; petits fruits rouges secs', 'Petits fruits rouges', 'crataegus-monogyna'),
  ('Bout des rameaux transformé en épine ; petites poires au sol', 'Rameaux piquants', 'pyrus-pyraster'))
bouleaux = Q('h-bouleaux', 'Rameaux ?',
  ('Pendants, couverts de petites verrues', 'Pendants, verruqueux', 'betula-pendula'),
  ('Dressés, duveteux ; lieux humides', 'Dressés, duveteux', 'betula-pubescens'),
  groupe='Bouleaux')
peupliers_clairs = Q('h-peupliers-clairs', 'Bourgeons et rameaux ?',
  ('Rameaux et bourgeons couverts d\'un duvet blanc cotonneux', 'Duvet blanc', 'populus-alba'),
  ('Bourgeons brun luisant, pointus, un peu collants', 'Bourgeons luisants', 'populus-tremula'))
plaques = Q('h-plaques', 'Port et fruits ?',
  ('Grand arbre ; puzzle vert, beige et gris ; fruits en boules pendantes', 'Boules pendantes', 'platanus-hispanica'),
  ('Petit arbre souvent à plusieurs troncs ; bourgeons noirs velus', 'Bourgeons noirs velus', 'parrotia-persica'),
  ('Plaques orangées ; rameaux fins en zigzag, petits bourgeons pointus', 'Plaques orangées', 'zelkova-serrata'))
cerisiers_ec = Q('h-cerisiers-ecorce', 'Port et bourgeons ?',
  ('Grand arbre droit ; bourgeons ovoïdes groupés au bout des rameaux', 'Grand arbre', 'prunus-avium'),
  ('Arbre de rue ou de jardin, port en vase ; gros bourgeons à fleurs sur de courts rameaux', 'Port en vase', 'prunus-serrulata'))
ecorces = Q('h-ecorces', 'Comment est l\'écorce ?',
  ('Se détache en plaques colorées', 'En plaques', plaques),
  ('Blanche, se détache en fines bandes', 'Blanche', bouleaux),
  ('Gris-blanc à vert pâle, lisse, marquée de losanges sombres', 'Losanges sombres', peupliers_clairs),
  ('Brun-rouge brillant, cerclée de bandes horizontales', 'Brun-rouge cerclée', cerisiers_ec))
gousses = Q('h-gousses', 'Gousses et rameaux ?',
  ('Gousses étranglées en chapelet ; rameaux verts', 'En chapelet', 'styphnolobium-japonicum'),
  ('Gousses velues ; bourgeons argentés et soyeux', 'Bourgeons argentés', 'laburnum-anagyroides'),
  ('Nombreuses gousses plates rouge violacé ; rameaux en zigzag', 'Gousses violacées', 'cercis-siliquastrum'),
  ('Gousses plates et minces, beiges ; bourgeons minuscules ; port en parasol', 'Port en parasol', 'albizia-julibrissin'),
  aide='Les graines de cytise sont mortelles : ne les touchez pas avec des enfants.')
aulnes = Q('h-aulnes', 'Bourgeons et écorce ?',
  ('Bourgeons violets sur un petit pied ; lieux humides', 'Bourgeons violets', 'alnus-glutinosa'),
  ('Cônes plus gros (2 à 3 cm) ; arbre de rue au port pyramidal', 'Gros cônes', 'alnus-cordata'),
  ('Bourgeons gris velus ; écorce gris clair lisse ; montagne', 'Bourgeons gris', 'alnus-incana'),
  groupe='Aulnes')
grappes = Q('h-grappes', 'Quels fruits en grappes ?',
  ('Fruits ailés torsadés ; rameaux très épais', 'Ailés torsadés', 'ailanthus-altissima'),
  ('Lanternes de papier brunes', 'Lanternes', 'koelreuteria-paniculata'))
fruits_secs = Q('h-fruits-secs', 'Quels fruits ?',
  ('Grappes pendantes de fruits ailés ou de lanternes', 'Grappes', grappes),
  ('Cônes dressés de fruits ailés, comme une tulipe sèche ; bourgeons en bec de canard', 'Tulipes sèches', 'liriodendron-tulipifera'),
  ('Boules épineuses pendantes ; rameaux à ailes de liège', 'Boules épineuses', 'liquidambar-styraciflua'))
fruits_ronds = Q('h-fruits-ronds', 'Couleur et forme des fruits ?',
  ('Kakis orange vif sur l\'arbre nu', 'Kakis orange', 'diospyros-kaki'),
  ('Fruits ronds, verts à violacés, pendants au bout d\'une longue queue', 'Fruits pendants', 'davidia-involucrata'))
fruits = Q('h-fruits', 'Quels fruits restent sur l\'arbre ?',
  ('Des gousses', 'Gousses', gousses),
  ('Des petits cônes noirs ligneux', 'Petits cônes noirs', aulnes),
  ('D\'autres fruits secs : ailés, en boules, en lanternes', 'Autres fruits secs', fruits_secs),
  ('De gros fruits ronds', 'Gros fruits ronds', fruits_ronds))
chenes_glabres = Q('h-chenes-glabres', 'Forme des bourgeons ?',
  ('Ovoïdes arrondis, bruns', 'Arrondis', 'quercus-robur'),
  ('Plus gros et pointus, nombreuses écailles', 'Gros, pointus', 'quercus-petraea'))
chenes_duvet = Q('h-chenes-duveteux', 'Région et sol ?',
  ('Sud, sols calcaires ; bourgeons gris duveteux', 'Sud, calcaire', 'quercus-pubescens'),
  ('Ouest et Sud-Ouest, sols sableux ; rameaux très feutrés', 'Ouest, sable', 'quercus-pyrenaica'))
chenes_am = Q('h-chenes-americains', 'Bourgeons et branches ?',
  ('Bourgeons rougeâtres pointus ; glands à cupule plate', 'Cupule plate', 'quercus-rubra'),
  ('Nombreuses petites branches basses qui retombent ; petits bourgeons pointus', 'Branches retombantes', 'quercus-palustris'),
  ('Bourgeons pointus, blanchâtres et velus au sommet ; glands cerclés', 'Bourgeons blanchâtres', 'quercus-coccinea'),
  groupe='Chênes d\'Amérique')
chenes = Q('h-chenes', 'Bourgeons et rameaux ?',
  ('Bourgeons bruns, glabres', 'Glabres', chenes_glabres),
  ('Bourgeons et jeunes rameaux duveteux', 'Duveteux', chenes_duvet),
  ('Bourgeons entourés de longs filaments tordus', 'Filaments', 'quercus-cerris'),
  ('Écorce grise lisse ; bourgeons pointus', 'Écorce lisse', chenes_am),
  aide='Les chênes gardent souvent leurs feuilles mortes et laissent des glands au pied.', groupe='Chênes')
charmes = Q('h-charmes', 'Bourgeons et écorce ?',
  ('Plaqués contre un rameau en zigzag ; écorce grise lisse, tronc cannelé', 'Écorce lisse', 'carpinus-betulus'),
  ('Un peu écartés ; écorce brune qui s\'écaille en lanières', 'Écorce en lanières', 'ostrya-carpinifolia'))
peupliers_baume = Q('h-peupliers-baume', 'Silhouette et tronc ?',
  ('Arbre étalé ; écorce noirâtre crevassée, tronc à grosses bosses', 'Tronc à bosses', 'populus-nigra'),
  ('Silhouette en colonne étroite', 'En colonne', 'populus-nigra-italica'),
  ('Tronc droit ; arbres plantés en lignes ; rameaux anguleux', 'Plantations en lignes', 'populus-x-canadensis'),
  groupe='Peupliers')
fuseau = Q('h-fuseau', 'Taille, position et odeur des bourgeons ?',
  ('Très longs (2 cm), brun clair, écartés du rameau', 'Très longs', 'fagus-sylvatica'),
  ('Plus petits, verdâtres à bruns ; arbre à écorce grise ou brune', 'Plus petits', charmes),
  ('Collants et odorants (baume)', 'Collants, odorants', peupliers_baume))
saules = Q('h-saules', 'Rameaux et bourgeons ?',
  ('Rameaux dressés, souples, jaunes à orangés', 'Rameaux dressés', 'salix-alba'),
  ('Rameaux très longs pendant jusqu\'au sol', 'Rameaux pendants', 'salix-babylonica'),
  ('Gros bourgeons rouges brillants ; chatons argentés à la fin de l\'hiver', 'Chatons argentés', 'salix-caprea'),
  groupe='Saules')
capuchon = Q('h-capuchon', 'Taille des bourgeons ?',
  ('Petits, plaqués sur de longs rameaux souples', 'Petits', saules),
  ('Très gros (2 cm), gris argenté et velus ; magnolia', 'Très gros, velus', 'magnolia-x-soulangeana'))
tilleuls = Q('h-tilleuls', 'Bourgeons et rameaux ?',
  ('Petits bourgeons rouges, deux écailles ; rameaux glabres', 'Petits, glabres', 'tilia-cordata'),
  ('Bourgeons rouges plus gros ; rameaux duveteux', 'Rameaux duveteux', 'tilia-platyphyllos'),
  ('Gros bourgeons rouges luisants ; rejets et bosses au pied du tronc ; arbre de rue', 'Bosses au pied', 'tilia-x-europaea'),
  ('Rameaux et bourgeons feutrés de gris', 'Rameaux feutrés', 'tilia-tomentosa'),
  groupe='Tilleuls')
merisiers_odeur = Q('h-prunus-odeur', 'Odeur de l\'écorce grattée et bourgeons ?',
  ('Odeur forte et désagréable ; bourgeons longs et très pointus', 'Odeur désagréable', 'prunus-padus'),
  ('Odeur d\'amande amère ; bourgeons plus petits ; invasif en forêt', 'Amande amère', 'prunus-serotina'),
  ('Odeur de foin coupé ; petits bourgeons ronds ; Midi, sols calcaires', 'Foin coupé', 'prunus-mahaleb'))
rouges = Q('h-bourgeons-rouges', 'Bourgeons et rameaux ?',
  ('Bourgeons arrondis à deux écailles visibles', 'Deux écailles', tilleuls),
  ('Bourgeons rouge-brun globuleux ; rameaux anguleux ; bogues au pied', 'Bogues au pied', 'castanea-sativa'),
  ('Petits bourgeons brun-rouge ; rameaux lisses vert-rouge ; fleurs blanches dès février', 'Fleurs en février', 'prunus-cerasifera'),
  ('L\'écorce grattée d\'un rameau sent fort', 'Écorce odorante', merisiers_odeur))
noyers = Q('h-noyers', 'Bourgeons et écorce ?',
  ('Bourgeons noirs ; écorce grise lisse', 'Écorce grise', 'juglans-regia'),
  ('Bourgeons gris velus ; écorce noire profondément crevassée', 'Écorce noire', 'juglans-nigra'),
  ('Bourgeons nus sans écailles, bruns et velus, sur un petit pied', 'Bourgeons nus', 'pterocarya-fraxinifolia'))
ormes = Q('h-ormes', 'Bourgeons et rameaux ?',
  ('Petits bourgeons noirâtres ; rameaux parfois à ailes de liège', 'Ailes de liège', 'ulmus-minor'),
  ('Gros bourgeons noirs à poils roux ; rameaux épais', 'Poils roux', 'ulmus-glabra'),
  ('Bourgeons pointus brun clair, en fuseau ; lieux humides', 'Brun clair, pointus', 'ulmus-laevis'),
  ('Petits bourgeons ronds noirs ; rameaux très fins', 'Ronds, rameaux fins', 'ulmus-pumila'),
  groupe='Ormes')
noirs = Q('h-bourgeons-noirs', 'Rameaux ?',
  ('Épais, moelle coupée en cloisons', 'Moelle cloisonnée', noyers),
  ('Fins, en zigzag', 'En zigzag', ormes))
alisiers = Q('h-alisiers-blancs', 'Feuilles mortes au pied ?',
  ('Ovales, dentées, sans lobes, dessous blanc', 'Sans lobes', 'sorbus-aria'),
  ('Lobes courts et triangulaires tout autour, dessous gris', 'Lobes courts', 'sorbus-latifolia'),
  ('Lobes plus marqués vers la base, dessous gris-jaune', 'Lobes à la base', 'sorbus-intermedia'),
  aide='En hiver, ces trois alisiers se ressemblent : cherchez une feuille morte sous l\'arbre.')
verts = Q('h-bourgeons-verts', 'Bourgeons et écorce ?',
  ('Bourgeon terminal en cône pointu ; rameaux très épais, gris et lisses', 'Cône pointu', 'ficus-carica'),
  ('Bourgeons verts luisants et collants ; écorce en petites écailles', 'Collants', 'sorbus-domestica'),
  ('Bourgeons verts à pointe velue blanche', 'Pointe blanche', alisiers),
  ('Bourgeons verts globuleux et luisants ; fruits bruns ponctués', 'Globuleux', 'sorbus-torminalis'))
noisetiers = Q('h-noisetiers', 'Port de l\'arbre ?',
  ('Arbuste en touffe de nombreuses tiges', 'En touffe', 'corylus-avellana'),
  ('Grand arbre à tronc unique, écorce liégeuse en écailles', 'Grand arbre', 'corylus-colurna'))
micocouliers = Q('h-micocouliers', 'Écorce ?',
  ('Grise et lisse comme celle du hêtre', 'Lisse', 'celtis-australis'),
  ('Grise, couverte de crêtes liégeuses', 'Crêtes liégeuses', 'celtis-occidentalis'),
  groupe='Micocouliers')
pomoides = Q('h-pommiers-poiriers', 'Bourgeons et écorce ?',
  ('Petits bourgeons ; écorce en écailles ; rameaux parfois épineux', 'Pommier sauvage', 'malus-sylvestris'),
  ('Bourgeons velus ; rameaux épais', 'Bourgeons velus', 'malus-domestica'),
  ('Bourgeons pointus, glabres, écartés ; écorce en petites plaques carrées', 'Plaques carrées', 'pyrus-communis'))
muriers = Q('h-muriers', 'Rameaux et écorce ?',
  ('Écorce orangée ; rameaux fins', 'Écorce orangée', 'morus-alba'),
  ('Rameaux épais et rugueux ; bourgeons plus gros', 'Rameaux épais', 'morus-nigra'),
  groupe='Mûriers')
divers = Q('h-bruns-divers', 'Odeur et port ?',
  ('Gros bourgeons ronds rouge-brun ; odeur de résine ; Midi', 'Résine, Midi', 'pistacia-terebinthus'),
  ('Rameaux à odeur résineuse ; petit arbre touffu', 'Petit arbre touffu', 'cotinus-coggygria'),
  ('Petits rameaux à angle droit ; lieux humides', 'Rameaux à angle droit', 'nyssa-sylvatica'))
bruns_petits = Q('h-bruns-petits', 'Rameaux et fruits ?',
  ('Rameaux velus ; nèfles brunes restées sur l\'arbre', 'Nèfles', 'mespilus-germanica'),
  ('Rameaux courts et trapus ; arbre fruitier', 'Pommier ou poirier', pomoides),
  ('Sève laiteuse si l\'on casse un rameau', 'Sève laiteuse', muriers),
  ('Autre : odeur de résine, rameaux à angle droit', 'Autre', divers))
bruns = Q('h-bourgeons-bruns', 'Bourgeons et rameaux ?',
  ('Chatons pendants déjà formés', 'Chatons', noisetiers),
  ('Gros bourgeons violet-noir velus de gris', 'Violet-noir velus', 'sorbus-aucuparia'),
  ('Petits bourgeons plaqués ; écorce grise', 'Écorce grise', micocouliers),
  ('Petits bourgeons ; rameaux velus, trapus ou à sève laiteuse', 'Petits', bruns_petits))
autres = Q('h-bourgeons-autres', 'Couleur des bourgeons ?',
  ('Rouges ou rouge-brun luisants', 'Rouges', rouges),
  ('Noirs ou foncés', 'Noirs', noirs),
  ('Verts', 'Verts', verts),
  ('Bruns, duveteux ou velus', 'Bruns', bruns))
bourgeons = Q('h-bourgeons', 'Forme des bourgeons ?',
  ('Groupés en bouquet au bout du rameau', 'En bouquet', chenes),
  ('Longs, très pointus, en fuseau', 'En fuseau', fuseau),
  ('Couverts d\'une seule écaille en capuchon', 'En capuchon', capuchon),
  ('Autre forme', 'Autre', autres),
  aide='Regardez le bourgeon au bout d\'un rameau de l\'année, à la loupe si possible.')
alternes = Q('h-alternes', 'Qu\'est-ce qui frappe en premier ?',
  ('Des épines sur les rameaux ou le tronc', 'Épines', epines),
  ('L\'écorce, très reconnaissable', 'Écorce', ecorces),
  ('Des fruits restés sur l\'arbre', 'Fruits restés', fruits),
  ('Rien de tout ça : il faut regarder les bourgeons', 'Bourgeons', bourgeons))
melezes = Q('h-melezes', 'Rameaux et cônes ?',
  ('Rameaux jaunâtres ; cônes ovoïdes à écailles droites', 'Écailles droites', 'larix-decidua'),
  ('Rameaux rougeâtres ; cônes en petite rose à écailles recourbées', 'Cônes en rose', 'larix-kaempferi'),
  groupe='Mélèzes')
moignons = Q('h-moignons', 'Que porte l\'arbre ?',
  ('Petits cônes restés sur les branches ; l\'arbre ressemble à un conifère mort', 'Petits cônes', melezes),
  ('Rien : bourgeons en dôme au sommet des moignons ; écorce grise', 'Bourgeons en dôme', 'ginkgo-biloba'))
con_nus = Q('h-coniferes-nus', 'Bourgeons et lieu ?',
  ('Bourgeons opposés ; tronc creusé de cannelures à la base', 'Bourgeons opposés', 'metasequoia-glyptostroboides'),
  ('Bourgeons alternes ; au bord de l\'eau, des « genoux » de bois sortent du sol', 'Genoux de bois', 'taxodium-distichum'))
nus = Q('h-nus', 'Comment sont disposés les bourgeons ?',
  ('Opposés : deux par deux, face à face', 'Opposés', opposes),
  ('Alternes : un seul par nœud', 'Alternes', alternes),
  ('Rameaux hérissés de courts moignons, bourgeons au bout', 'Courts moignons', moignons),
  ('Silhouette de conifère en cône, écorce rousse fibreuse, aiguilles tombées au pied', 'Conifère nu', con_nus),
  aide='Les feuilles mortes au pied de l\'arbre aident aussi : comparez-les avec la clé avec feuilles.', groupe='Branches nues')

racine = Q('h-racine', 'L\'arbre porte-t-il encore des feuilles vertes ?',
  ('Oui, des aiguilles ou des écailles', 'Aiguilles, écailles', coniferes),
  ('Oui, des feuilles larges qui restent l\'hiver', 'Feuilles persistantes', persistants),
  ('Non, les branches sont nues', 'Branches nues', nus),
  ('Oui, des palmes au sommet d\'un tronc sans branches', 'Palmier', F.palmiers),
  aide='Chênes, hêtre et charme gardent souvent des feuilles mortes, sèches et brunes, tout l\'hiver : ce sont des branches nues.')

liste = [l.split('\t')[0] for l in open(os.path.join(DATA, 'liste.tsv'), encoding='utf8') if l.strip() and not l.startswith('#')]
vues, ids = [], []
def parcours(n):
    if 'espece' in n: vues.append(n['espece']); return
    ids.append(n['id'])
    for o in n['options']: parcours(o['suite'])
parcours(racine)
manque = set(liste) - set(vues); doubles = {v for v in vues if vues.count(v) > 1}; inconnues = set(vues) - set(liste)
assert not manque and not doubles and not inconnues, (manque, doubles, inconnues)
assert len(ids) == len(set(ids))
json.dump(racine, open(os.path.join(DATA, 'cle_hiver.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump({i: F.COURTES[i] for i in ids}, open(os.path.join(DATA, 'reponses_courtes_hiver.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(f'clé d\'hiver : {len(vues)} espèces, {len(ids)} questions, {max(len(F.COURTES[i]) for i in ids)} réponses au plus')
