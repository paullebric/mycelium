# Fiches de Sylve, lot 2 : chênes, hêtre, charme, châtaignier, noisetier, bouleaux, aulne.

F = {}

F['quercus-robur'] = dict(
  autres_noms=['Chêne commun'],
  feuillage='Caduc', hauteur='25 à 40 m', fruits='Glands sur une longue queue', habitat='Plaines, sols frais et profonds',
  criteres=[
    'Feuille à lobes arrondis, pétiole très court (moins de 1 cm)',
    'Deux petites oreillettes à la base de la feuille',
    'Glands portés par une longue queue (2 à 8 cm)',
    'Écorce gris-brun, profondément crevassée',
  ],
  hiver=[
    'Bourgeons ovoïdes arrondis, bruns, glabres, groupés au bout des rameaux',
    'Les jeunes arbres gardent souvent leurs feuilles mortes',
    'Glands et cupules au pied',
  ],
  floraison=[4, 5], mois=[9, 10],
  usages='Bois d\'œuvre (charpente, tonnellerie). Les glands, très riches en tanins, ne se mangent pas crus et sont dangereux pour les chevaux et les bovins.',
  confusions=['quercus-petraea', 'quercus-pubescens'],
  distinguer={
    'quercus-petraea': 'Le chêne sessile a un pétiole long (1 à 2,5 cm), une feuille sans oreillettes et des glands sans queue.',
    'quercus-pubescens': 'Le chêne pubescent a des feuilles plus petites, duveteuses dessous, et pousse dans le Midi sur sol calcaire.',
  },
)

F['quercus-petraea'] = dict(
  autres_noms=['Chêne rouvre'],
  feuillage='Caduc', hauteur='25 à 40 m', fruits='Glands sans queue, collés au rameau', habitat='Collines, sols plus secs et acides',
  criteres=[
    'Feuille à lobes réguliers, pétiole de 1 à 2,5 cm',
    'Base de la feuille en coin, sans oreillettes',
    'Glands sans queue, serrés contre le rameau',
    'Tronc droit, écorce gris-brun finement crevassée',
  ],
  hiver=[
    'Bourgeons plus gros et pointus, à nombreuses écailles, groupés au bout des rameaux',
    'Glands au pied',
  ],
  floraison=[4, 5], mois=[9, 10],
  usages='Bois de qualité (tonnellerie, menuiserie). Glands riches en tanins : à ne pas manger crus.',
  confusions=['quercus-robur', 'quercus-pubescens'],
  distinguer={
    'quercus-robur': 'Le chêne pédonculé a un pétiole très court, deux oreillettes à la base et des glands sur une longue queue.',
    'quercus-pubescens': 'Le chêne pubescent a le dessous des feuilles et les jeunes rameaux duveteux.',
  },
)

F['quercus-pubescens'] = dict(
  autres_noms=['Chêne blanc'],
  feuillage='Caduc (garde ses feuilles sèches l\'hiver)', hauteur='10 à 20 m', fruits='Petits glands à queue courte', habitat='Midi et coteaux calcaires secs',
  criteres=[
    'Petites feuilles (5 à 10 cm) à lobes peu profonds, souvent ondulées',
    'Dessous des feuilles et pétiole couverts d\'un duvet gris',
    'Jeunes rameaux duveteux',
    'Arbre souvent tortueux, de taille moyenne',
  ],
  hiver=[
    'Garde longtemps ses feuilles sèches et brunes',
    'Bourgeons et jeunes rameaux gris duveteux',
  ],
  floraison=[4, 5], mois=[9, 10],
  usages='Arbre des truffières (truffe noire) ; bois de chauffage.',
  confusions=['quercus-petraea', 'quercus-robur'],
  distinguer={
    'quercus-petraea': 'Le chêne sessile a des feuilles plus grandes, lisses dessous, et des rameaux glabres.',
    'quercus-robur': 'Le chêne pédonculé a des feuilles glabres à oreillettes et des glands sur une longue queue.',
  },
)

F['quercus-ilex'] = dict(
  autres_noms=['Yeuse'],
  feuillage='Persistant', hauteur='10 à 20 m', fruits='Petits glands', habitat='Midi, garrigues, littoral',
  criteres=[
    'Feuilles coriaces de 3 à 7 cm, vert foncé dessus, gris feutré dessous',
    'Bord entier, ou denté et piquant sur les rejets (on dirait du houx)',
    'Écorce gris foncé, finement craquelée en petits carrés',
    'Petits glands à cupule aux écailles serrées',
  ],
  hiver=['Garde ses feuilles toute l\'année'],
  floraison=[4, 5], mois=[10, 11],
  usages='Bois très dur (chauffage, charbon) ; arbre d\'ombrage du Midi.',
  confusions=['quercus-suber', 'ilex-aquifolium'],
  distinguer={
    'quercus-suber': 'Le chêne-liège a une écorce de liège épaisse et élastique.',
    'ilex-aquifolium': 'Le houx a des feuilles luisantes des deux côtés, sans feutrage gris dessous, et des baies rouges.',
  },
)

F['quercus-suber'] = dict(
  autres_noms=[],
  feuillage='Persistant', hauteur='10 à 20 m', fruits='Glands', habitat='Var, Pyrénées-Orientales, Landes, Corse ; sols acides',
  criteres=[
    'Écorce de liège très épaisse, crevassée, élastique sous le doigt',
    'Tronc rouge sombre là où le liège vient d\'être récolté',
    'Feuilles de 3 à 7 cm, dentées, dessous gris feutré',
  ],
  hiver=['Garde ses feuilles toute l\'année', 'Écorce en liège'],
  floraison=[4, 5], mois=[10, 11, 12],
  usages='Le liège, récolté tous les 9 à 12 ans, sert aux bouchons et à l\'isolation.',
  confusions=['quercus-ilex'],
  distinguer={'quercus-ilex': 'Le chêne vert a une écorce gris foncé, dure et finement craquelée, jamais en liège.'},
)

F['quercus-rubra'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Glands courts à cupule plate', habitat='Plantations, parcs',
  criteres=[
    'Grandes feuilles (12 à 22 cm) à lobes pointus terminés par une soie',
    'Rouge vif en automne',
    'Glands courts dans une cupule plate en soucoupe, mûrs en deux ans',
    'Écorce grise, longtemps lisse',
  ],
  hiver=['Bourgeons rougeâtres, pointus, groupés au bout des rameaux', 'Écorce grise lisse', 'Glands à cupule plate au pied'],
  floraison=[5], mois=[9, 10],
  usages='Originaire d\'Amérique du Nord ; planté pour son bois et ses couleurs d\'automne.',
  confusions=['quercus-robur'],
  distinguer={'quercus-robur': 'Le chêne pédonculé a des lobes arrondis, sans soie, et une écorce crevassée.'},
)

F['fagus-sylvatica'] = dict(
  autres_noms=['Fayard'],
  feuillage='Caduc', hauteur='30 à 40 m', fruits='Faînes dans une cupule hérissée', habitat='Forêts fraîches, plaines et montagnes',
  criteres=[
    'Feuilles ovales (5 à 10 cm), bord entier et ondulé, cilié chez les jeunes',
    '5 à 9 paires de nervures bien parallèles',
    'Écorce grise et lisse, même chez les vieux arbres',
    'Faînes triangulaires, par deux, dans une cupule hérissée à quatre valves',
  ],
  hiver=[
    'Bourgeons très longs (2 à 3 cm), pointus en fuseau, brun clair, écartés du rameau',
    'Écorce grise et lisse',
    'Les jeunes arbres gardent leurs feuilles mortes',
  ],
  floraison=[4, 5], mois=[9, 10],
  usages='Bois de menuiserie et de chauffage. Les faînes, riches en huile, étaient grillées autrefois ; crues et en quantité, elles sont légèrement toxiques.',
  confusions=['carpinus-betulus'],
  distinguer={'carpinus-betulus': 'Le charme a des feuilles doublement dentées et plissées, un tronc cannelé, et des fruits à bractée à trois lobes.'},
)

F['carpinus-betulus'] = dict(
  autres_noms=['Charmille (en haie)'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Petites noix sur une bractée à trois lobes, en grappes', habitat='Forêts de plaine, haies',
  criteres=[
    'Feuille ovale pointue, doublement dentée, plissée entre 10 à 15 paires de nervures',
    'Tronc gris, lisse, cannelé comme un muscle',
    'Fruits en grappes pendantes, chacun sur une bractée à trois lobes',
  ],
  hiver=[
    'Bourgeons fins et pointus, plaqués contre un rameau en zigzag',
    'Tronc cannelé gris',
    'Les haies taillées gardent leurs feuilles mortes',
  ],
  floraison=[4, 5], mois=[9, 10],
  usages='Haies taillées (charmilles) ; bois très dur, excellent bois de chauffage.',
  confusions=['fagus-sylvatica', 'ulmus-minor'],
  distinguer={
    'fagus-sylvatica': 'Le hêtre a des feuilles à bord entier et ondulé, un tronc lisse non cannelé et des bourgeons très longs.',
    'ulmus-minor': 'L\'orme a une feuille à base nettement asymétrique et des fruits ronds et ailés.',
  },
)

F['castanea-sativa'] = dict(
  autres_noms=['Châtaignier commun'],
  feuillage='Caduc', hauteur='20 à 35 m', fruits='Châtaignes dans des bogues épineuses', habitat='Sols acides, collines (Cévennes, Ardèche, Limousin, Corse)',
  criteres=[
    'Grande feuille (15 à 25 cm), étroite et allongée',
    'Dents en pointes régulières, nervures parallèles',
    'Bogues couvertes de longs piquants serrés, avec 2 à 3 châtaignes',
    'Écorce en longues crêtes, souvent torsadées en spirale chez les vieux arbres',
  ],
  hiver=[
    'Bourgeons rouge-brun, globuleux, à 2 ou 3 écailles',
    'Rameaux anguleux, à côtes',
    'Écorce en crêtes torsadées',
    'Bogues vides au pied de l\'arbre',
  ],
  floraison=[6, 7], mois=[9, 10],
  precaution='Ne pas confondre avec le marron d\'Inde, toxique : la châtaigne est aplatie d\'un côté, pointue avec une petite touffe au sommet, et sa bogue est couverte de longs piquants serrés.',
  usages='Châtaignes comestibles cuites (grillées, bouillies, en farine) ; bois imputrescible (piquets, charpente).',
  confusions=['aesculus-hippocastanum'],
  distinguer={'aesculus-hippocastanum': 'Le marronnier a des feuilles en main (5 à 7 folioles) et une bogue à quelques piquants espacés contenant une seule graine ronde et luisante, toxique.'},
)

F['corylus-avellana'] = dict(
  autres_noms=['Coudrier'],
  feuillage='Caduc', hauteur='3 à 8 m', fruits='Noisettes dans une collerette frangée', habitat='Haies, lisières, sous-bois',
  criteres=[
    'Feuilles rondes (6 à 12 cm), doublement dentées, base en cœur, courte pointe',
    'Feuilles velues et rêches au toucher',
    'Souvent plusieurs tiges partant du sol (cépée)',
    'Noisettes dans une collerette verte frangée',
  ],
  hiver=[
    'Chatons jaunes pendants déjà formés, en fleurs dès janvier',
    'Bourgeons ronds, vert-brun, duveteux',
    'Rameaux velus',
  ],
  floraison=[1, 2, 3], mois=[8, 9],
  usages='Noisettes comestibles ; tiges souples pour la vannerie. Pollen allergisant en fin d\'hiver.',
  confusions=['alnus-glutinosa', 'tilia-platyphyllos'],
  distinguer={
    'alnus-glutinosa': 'L\'aulne a une feuille au bout tronqué ou échancré, lisse et collante, et de petits cônes noirs.',
    'tilia-platyphyllos': 'Le tilleul a une feuille en cœur nettement asymétrique et des fruits ronds sur une bractée.',
  },
)

F['betula-pendula'] = dict(
  autres_noms=['Bouleau blanc'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Chatons cylindriques qui se défont en petites graines ailées', habitat='Landes, lisières, sols pauvres',
  criteres=[
    'Écorce blanche qui se détache en fines bandes ; base noire crevassée en losanges',
    'Rameaux fins et pendants, couverts de petites verrues',
    'Feuille en losange ou triangle, doublement dentée, glabre, à longue pointe',
  ],
  hiver=[
    'Écorce blanche visible de loin',
    'Rameaux pendants à verrues résineuses',
    'Chatons mâles déjà formés au bout des rameaux',
  ],
  floraison=[4, 5], mois=[7, 8, 9],
  usages='Sève récoltée au printemps ; bois de chauffage. Pollen très allergisant.',
  confusions=['betula-pubescens', 'populus-alba'],
  distinguer={
    'betula-pubescens': 'Le bouleau pubescent a des rameaux dressés et duveteux, sans verrues, et des feuilles duveteuses.',
    'populus-alba': 'Le peuplier blanc a une écorce marquée de losanges mais qui ne se détache pas en bandes, et le dessous des feuilles blanc cotonneux.',
  },
)

F['betula-pubescens'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='15 à 20 m', fruits='Chatons cylindriques', habitat='Lieux humides, tourbières, montagnes',
  criteres=[
    'Rameaux dressés, duveteux, sans verrues',
    'Feuille plus arrondie, à pointe courte, duveteuse dessous',
    'Écorce blanche, peu crevassée à la base',
  ],
  hiver=['Écorce blanche', 'Rameaux dressés et duveteux'],
  floraison=[4, 5], mois=[7, 8, 9],
  usages='Pionnier des sols humides et pauvres. Pollen allergisant.',
  confusions=['betula-pendula'],
  distinguer={'betula-pendula': 'Le bouleau verruqueux a des rameaux pendants couverts de verrues et une base de tronc noire très crevassée.'},
)

F['alnus-glutinosa'] = dict(
  autres_noms=['Aulne noir', 'Verne'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Petits cônes noirs ligneux', habitat='Bords des rivières, sols détrempés',
  criteres=[
    'Feuille ronde au bout tronqué ou échancré, collante quand elle est jeune',
    'Touffes de poils roux à l\'aisselle des nervures, dessous',
    'Petits cônes ligneux noirs qui restent sur l\'arbre',
  ],
  hiver=[
    'Petits cônes noirs et chatons violacés sur les branches',
    'Bourgeons violets portés par un petit pied',
  ],
  floraison=[2, 3], mois=[9, 10],
  usages='Fixe les berges ; bois qui résiste sous l\'eau (pilotis).',
  confusions=['corylus-avellana'],
  distinguer={'corylus-avellana': 'Le noisetier a une feuille velue et rêche, à courte pointe, et des noisettes.'},
)
