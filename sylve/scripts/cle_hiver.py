# Clé de Sylve « hiver » : écrit sylve/data/cle_hiver.json et sylve/data/reponses_courtes_hiver.json.
# Les arbres à feuillage persistant (conifères sauf le mélèze, feuillus persistants) gardent les questions
# de la clé avec feuilles ; les arbres nus se reconnaissent aux bourgeons, à l'écorce, aux épines et
# aux fruits restés sur l'arbre. Les nœuds propres à l'hiver ont un identifiant en « h- ».
import json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import cle_feuilles as F  # noqa: E402  (construit aussi la clé avec feuilles)

Q, DATA = F.Q, F.DATA

# ---------- encore vert : conifères (sans le mélèze) ----------
cedres = Q('h-cedres', 'Silhouette de l\'arbre ?',
  ('Branches montantes, aiguilles courtes souvent bleutées', 'Branches montantes', 'cedrus-atlantica'),
  ('Grandes branches étalées en plateaux horizontaux, cime aplatie', 'Étages horizontaux', 'cedrus-libani'),
  groupe='Cèdres')
coniferes = Q('h-coniferes', 'Comment sont les aiguilles ?',
  ('En bouquets de 2 à 5 dans une petite gaine', 'En bouquets', F.pins),
  ('En rosettes nombreuses sur de courts rameaux', 'En rosettes', cedres),
  ('Isolées, insérées une à une sur le rameau', 'Une à une', F.isolees),
  ('Minuscules écailles plaquées sur les rameaux', 'Écailles', F.ecailles),
  groupe='Conifères')

# ---------- encore vert : feuillus persistants ----------
chenes_pers = Q('h-chenes-persistants', 'Écorce du tronc ?',
  ('Gris foncé, finement crevassée', 'Écorce grise', 'quercus-ilex'),
  ('Liège épais, crevassé, élastique sous le doigt', 'Écorce en liège', 'quercus-suber'),
  groupe='Chênes verts')
pers_luisantes = Q('h-persistantes-luisantes', 'Taille, odeur et fruits ?',
  ('Très grande (15 à 25 cm), dessous roux feutré', 'Très grande, dessous roux', 'magnolia-grandiflora'),
  ('8 à 10 cm, odeur de laurier au froissement, bord ondulé', 'Odeur de laurier', 'laurus-nobilis'),
  ('10 à 20 cm, très luisante, odeur d\'amande amère', 'Odeur d\'amande', 'prunus-laurocerasus'),
  ('Finement dentée ; fruits rouges granuleux et fleurs en clochettes en même temps', 'Fruits granuleux', 'arbutus-unedo'),
  aide='Laurier-sauce et laurier-cerise se ressemblent : seul le premier se cuisine. Au moindre doute, n\'utilisez pas la feuille.')
persistants = Q('h-persistants', 'Forme de la feuille ?',
  ('Bordée de grosses épines, ondulée', 'Épineuse', 'ilex-aquifolium'),
  ('Étroite, vert-gris dessus, argentée dessous ; feuilles opposées', 'Étroite, argentée', 'olea-europaea'),
  ('Petite (3 à 7 cm), dessous gris feutré', 'Petite, dessous gris', chenes_pers),
  ('Moyenne à grande, épaisse et luisante', 'Grande, luisante', pers_luisantes),
  groupe='Feuillus persistants')

# ---------- branches nues : bourgeons opposés ----------
moelle = Q('h-moelle', 'Rameaux et fruits ?',
  ('Écorce couverte de petites bosses liégeuses ; moelle blanche ; bourgeons violacés', 'Moelle blanche', 'sambucus-nigra'),
  ('Rameaux creux ; boutons floraux bruns et veloutés déjà formés ; capsules ovoïdes', 'Boutons veloutés', 'paulownia-tomentosa'),
  ('Cicatrices rondes souvent par trois ; longs fruits en haricot pendants', 'Longs haricots', 'catalpa-bignonioides'))
erables = Q('h-erables', 'Bourgeons et rameaux ?',
  ('Gros bourgeons verts aux écailles bordées de brun', 'Bourgeons verts', 'acer-pseudoplatanus'),
  ('Bourgeons rouge-brun, le terminal gros et arrondi ; rameaux brun luisant', 'Bourgeons rouges', 'acer-platanoides'),
  ('Petits bourgeons bruns duveteux ; rameaux souvent à ailes de liège', 'Ailes de liège', 'acer-campestre'),
  ('Petits bourgeons bruns ; arbre tortueux du Midi ; fruits ailés restés sur l\'arbre', 'Midi, tortueux', 'acer-monspessulanum'),
  groupe='Érables')
opp_bourgeons = Q('h-opposes-bourgeons', 'Taille et couleur des bourgeons ?',
  ('Très gros, collants, brun-rouge ; grandes cicatrices en fer à cheval', 'Gros et collants', 'aesculus-hippocastanum'),
  ('Noirs, mats, comme du velours', 'Noirs', 'fraxinus-excelsior'),
  ('Verts ou bruns, écailles bien visibles ; fruits à deux ailes', 'Verts ou bruns', erables))
opposes = Q('h-opposes', 'Comment sont les rameaux ?',
  ('Gros et mous, à moelle large ou creuse', 'Gros, à moelle', moelle),
  ('Verts ou violacés, couverts d\'une pruine bleutée', 'Pruine bleutée', 'acer-negundo'),
  ('Ordinaires, bourgeons bien visibles', 'Bourgeons visibles', opp_bourgeons))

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
ecorces = Q('h-ecorces', 'Comment est l\'écorce ?',
  ('Se détache en plaques : puzzle vert, beige et gris', 'En plaques', 'platanus-hispanica'),
  ('Blanche, se détache en fines bandes', 'Blanche', bouleaux),
  ('Gris-blanc à vert pâle, lisse, marquée de losanges sombres', 'Losanges sombres', peupliers_clairs),
  ('Brun-rouge brillant, cerclée de bandes horizontales qui se déchirent', 'Brun-rouge cerclée', 'prunus-avium'))
gousses = Q('h-gousses', 'Gousses et rameaux ?',
  ('Gousses étranglées en chapelet ; rameaux verts', 'En chapelet', 'styphnolobium-japonicum'),
  ('Gousses velues ; bourgeons argentés et soyeux', 'Bourgeons argentés', 'laburnum-anagyroides'),
  ('Nombreuses gousses plates rouge violacé ; rameaux en zigzag', 'Gousses violacées', 'cercis-siliquastrum'),
  aide='Les graines de cytise sont mortelles : ne les touchez pas avec des enfants.')
fruits_secs = Q('h-fruits-secs', 'Quels fruits ?',
  ('Grappes de fruits ailés torsadés ; rameaux très épais', 'Fruits ailés torsadés', 'ailanthus-altissima'),
  ('Cônes dressés de fruits ailés, comme une tulipe sèche ; bourgeons en bec de canard', 'Tulipes sèches', 'liriodendron-tulipifera'),
  ('Boules épineuses pendantes ; rameaux à ailes de liège', 'Boules épineuses', 'liquidambar-styraciflua'),
  ('Petits cônes noirs ligneux ; chatons violacés ; bourgeons violets sur un petit pied', 'Petits cônes noirs', 'alnus-glutinosa'))
fruits = Q('h-fruits', 'Quels fruits restent sur l\'arbre ?',
  ('Des gousses', 'Gousses', gousses),
  ('D\'autres fruits secs : ailés, en boules, en cônes', 'Autres fruits secs', fruits_secs))
chenes = Q('h-chenes', 'Bourgeons et rameaux ?',
  ('Bourgeons ovoïdes arrondis, bruns, glabres', 'Arrondis, glabres', 'quercus-robur'),
  ('Bourgeons plus gros et pointus, nombreuses écailles', 'Gros, pointus', 'quercus-petraea'),
  ('Bourgeons et jeunes rameaux gris duveteux', 'Duveteux', 'quercus-pubescens'),
  ('Bourgeons rougeâtres pointus ; écorce grise lisse ; glands à cupule plate', 'Écorce lisse', 'quercus-rubra'),
  aide='Les chênes gardent souvent leurs feuilles mortes et laissent des glands au pied.', groupe='Chênes')
fuseau = Q('h-fuseau', 'Taille et position des bourgeons ?',
  ('Très longs (2 cm), brun clair, écartés du rameau', 'Très longs', 'fagus-sylvatica'),
  ('Plus petits, plaqués contre un rameau en zigzag', 'Plaqués, zigzag', 'carpinus-betulus'),
  ('Collants et odorants (baume) ; écorce noirâtre crevassée, tronc à grosses bosses', 'Collants, odorants', 'populus-nigra'))
saules = Q('h-saules', 'Rameaux et bourgeons ?',
  ('Rameaux dressés, souples, jaunes à orangés', 'Rameaux dressés', 'salix-alba'),
  ('Rameaux très longs pendant jusqu\'au sol', 'Rameaux pendants', 'salix-babylonica'),
  ('Gros bourgeons rouges brillants ; chatons argentés à la fin de l\'hiver', 'Chatons argentés', 'salix-caprea'),
  groupe='Saules')
rouges = Q('h-bourgeons-rouges', 'Bourgeons et rameaux ?',
  ('Petits bourgeons rouges, deux écailles ; rameaux glabres', 'Petits, glabres', 'tilia-cordata'),
  ('Bourgeons rouges plus gros ; rameaux duveteux', 'Rameaux duveteux', 'tilia-platyphyllos'),
  ('Bourgeons rouge-brun globuleux ; rameaux anguleux ; bogues au pied', 'Bogues au pied', 'castanea-sativa'),
  ('Petits bourgeons brun-rouge ; rameaux lisses vert-rouge ; fleurs blanches dès février', 'Fleurs en février', 'prunus-cerasifera'))
noirs = Q('h-bourgeons-noirs', 'Rameaux et écorce ?',
  ('Rameaux épais, moelle en cloisons ; écorce grise lisse', 'Moelle cloisonnée', 'juglans-regia'),
  ('Bourgeons gris velus ; écorce noire profondément crevassée', 'Écorce noire', 'juglans-nigra'),
  ('Petits bourgeons noirâtres en zigzag ; rameaux parfois à ailes de liège', 'Petits, zigzag', 'ulmus-minor'),
  ('Gros bourgeons noirs à poils roux ; rameaux épais', 'Poils roux', 'ulmus-glabra'))
verts = Q('h-bourgeons-verts', 'Bourgeons et écorce ?',
  ('Bourgeon terminal en cône pointu ; rameaux très épais, gris et lisses', 'Cône pointu', 'ficus-carica'),
  ('Bourgeons verts luisants et collants ; écorce en petites écailles', 'Collants', 'sorbus-domestica'),
  ('Bourgeons verts à pointe velue blanche', 'Pointe blanche', 'sorbus-aria'),
  ('Bourgeons verts globuleux et luisants ; fruits bruns ponctués', 'Globuleux', 'sorbus-torminalis'))
bruns_petits = Q('h-bruns-petits', 'Rameaux et écorce ?',
  ('Rameaux velus ; nèfles brunes restées sur l\'arbre', 'Nèfles', 'mespilus-germanica'),
  ('Rameaux courts et trapus ; écorce en écailles', 'Rameaux trapus', 'malus-sylvestris'),
  ('Écorce orangée ; sève laiteuse si l\'on casse un rameau', 'Sève laiteuse', 'morus-alba'))
bruns = Q('h-bourgeons-bruns', 'Bourgeons et rameaux ?',
  ('Chatons pendants déjà formés', 'Chatons', 'corylus-avellana'),
  ('Gros bourgeons violet-noir velus de gris', 'Violet-noir velus', 'sorbus-aucuparia'),
  ('Petits bourgeons plaqués ; écorce grise lisse comme celle du hêtre', 'Écorce lisse', 'celtis-australis'),
  ('Petits bourgeons ; rameaux velus ou écorce orangée', 'Petits', bruns_petits))
autres = Q('h-bourgeons-autres', 'Couleur des bourgeons ?',
  ('Rouges ou rouge-brun luisants', 'Rouges', rouges),
  ('Noirs ou gris foncé', 'Noirs', noirs),
  ('Verts', 'Verts', verts),
  ('Bruns, duveteux ou velus', 'Bruns', bruns))
bourgeons = Q('h-bourgeons', 'Forme des bourgeons ?',
  ('Groupés en bouquet au bout du rameau', 'En bouquet', chenes),
  ('Longs, très pointus, en fuseau', 'En fuseau', fuseau),
  ('Couverts d\'une seule écaille en capuchon', 'En capuchon', saules),
  ('Autre forme', 'Autre', autres),
  aide='Regardez le bourgeon au bout d\'un rameau de l\'année, à la loupe si possible.')
alternes = Q('h-alternes', 'Qu\'est-ce qui frappe en premier ?',
  ('Des épines sur les rameaux ou le tronc', 'Épines', epines),
  ('L\'écorce, très reconnaissable', 'Écorce', ecorces),
  ('Des fruits restés sur l\'arbre', 'Fruits restés', fruits),
  ('Rien de tout ça : il faut regarder les bourgeons', 'Bourgeons', bourgeons))
moignons = Q('h-moignons', 'Que porte l\'arbre ?',
  ('Petits cônes restés sur les branches ; l\'arbre ressemble à un conifère mort', 'Petits cônes', 'larix-decidua'),
  ('Rien : bourgeons en dôme au sommet des moignons ; écorce grise', 'Bourgeons en dôme', 'ginkgo-biloba'))
nus = Q('h-nus', 'Comment sont disposés les bourgeons ?',
  ('Opposés : deux par deux, face à face', 'Opposés', opposes),
  ('Alternes : un seul par nœud', 'Alternes', alternes),
  ('Rameaux hérissés de courts moignons, bourgeons au bout', 'Courts moignons', moignons),
  aide='Les feuilles mortes au pied de l\'arbre aident aussi : comparez-les avec la clé avec feuilles.', groupe='Branches nues')

racine = Q('h-racine', 'L\'arbre porte-t-il encore des feuilles vertes ?',
  ('Oui, des aiguilles ou des écailles', 'Aiguilles, écailles', coniferes),
  ('Oui, des feuilles larges qui restent l\'hiver', 'Feuilles persistantes', persistants),
  ('Non, les branches sont nues', 'Branches nues', nus),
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
