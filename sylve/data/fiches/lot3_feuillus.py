# Fiches de Sylve, lot 3 : frêne, érables, tilleuls, ormes, platane, marronnier, robinier, cytise,
# févier, sophora, arbre de Judée.

F = {}

F['fraxinus-excelsior'] = dict(
  autres_noms=['Frêne élevé'],
  feuillage='Caduc', hauteur='25 à 35 m', fruits='Fruits ailés en grappes pendantes', habitat='Bords de rivières, sols frais',
  criteres=[
    'Feuilles opposées, composées de 9 à 13 folioles dentées',
    'Bourgeons noirs, mats, comme du velours',
    'Fruits ailés (samares) en grappes pendantes',
    'Écorce grise, lisse puis crevassée en réseau',
  ],
  hiver=['Bourgeons noirs veloutés, opposés', 'Grappes de fruits ailés restées sur l\'arbre'],
  floraison=[3, 4, 5], mois=[9, 10],
  usages='Bois souple et solide (manches d\'outils). Menacé par une maladie, la chalarose.',
  confusions=['sorbus-aucuparia', 'acer-negundo'],
  distinguer={
    'sorbus-aucuparia': 'Le sorbier a des feuilles composées alternes, des bourgeons violet-noir velus et des baies rouges.',
    'acer-negundo': 'L\'érable negundo a seulement 3 à 7 folioles et des rameaux verts couverts de pruine bleutée.',
  },
)

F['acer-pseudoplatanus'] = dict(
  autres_noms=['Érable de montagne', 'Grand érable'],
  feuillage='Caduc', hauteur='20 à 35 m', fruits='Fruits à deux ailes en V', habitat='Montagnes, forêts fraîches, parcs',
  criteres=[
    'Feuilles opposées, 10 à 20 cm, à 5 lobes grossièrement dentés',
    'Pétiole souvent rouge, sans latex blanc quand on le casse',
    'Fruits à deux ailes en V, en grappes pendantes',
    'Écorce grise qui s\'écaille en plaques',
  ],
  hiver=['Gros bourgeons verts aux écailles bordées de brun, opposés', 'Écorce en plaques'],
  floraison=[4, 5], mois=[9, 10],
  usages='Bois clair recherché en lutherie et en ébénisterie.',
  confusions=['acer-platanoides', 'platanus-hispanica'],
  distinguer={
    'acer-platanoides': 'L\'érable plane a des lobes terminés en longues pointes fines et un latex blanc dans le pétiole.',
    'platanus-hispanica': 'Le platane a des feuilles alternes et des fruits en boules pendantes.',
  },
)

F['acer-platanoides'] = dict(
  autres_noms=['Érable de Norvège'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Fruits à deux ailes très écartées', habitat='Forêts, parcs et rues',
  criteres=[
    'Feuilles opposées à 5 lobes terminés en longues pointes fines',
    'Latex blanc qui perle quand on casse le pétiole',
    'Fruits à deux ailes presque en ligne droite',
    'Fleurs jaune-vert en bouquets dressés, avant les feuilles',
  ],
  hiver=['Bourgeons rouge-brun, le terminal gros et arrondi', 'Écorce finement crevassée en réseau régulier'],
  floraison=[3, 4], mois=[9, 10],
  usages='Arbre d\'alignement ; belles couleurs jaunes en automne.',
  confusions=['acer-pseudoplatanus', 'acer-campestre'],
  distinguer={
    'acer-pseudoplatanus': 'Le sycomore a des lobes dentés sans pointes fines et pas de latex.',
    'acer-campestre': 'L\'érable champêtre a une petite feuille à lobes arrondis et des fruits à l\'horizontale.',
  },
)

F['acer-campestre'] = dict(
  autres_noms=['Acéraille'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Fruits à deux ailes à l\'horizontale', habitat='Haies, lisières, bois clairs',
  criteres=[
    'Petite feuille (5 à 10 cm) à 3 ou 5 lobes arrondis',
    'Latex blanc dans le pétiole',
    'Fruits à deux ailes alignées à l\'horizontale',
    'Rameaux souvent bordés d\'ailes de liège',
  ],
  hiver=['Petits bourgeons bruns duveteux, opposés', 'Rameaux à ailes de liège'],
  floraison=[4, 5], mois=[9, 10],
  usages='Arbre des haies champêtres ; bois dur pour le tournage.',
  confusions=['acer-monspessulanum', 'acer-platanoides'],
  distinguer={
    'acer-monspessulanum': 'L\'érable de Montpellier a une feuille plus petite, coriace, à trois lobes égaux, sans latex.',
    'acer-platanoides': 'L\'érable plane a une grande feuille à lobes en longues pointes fines.',
  },
)

F['acer-monspessulanum'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='5 à 12 m', fruits='Fruits à deux ailes presque parallèles', habitat='Midi, coteaux calcaires secs',
  criteres=[
    'Petite feuille (3 à 6 cm), coriace et luisante, à trois lobes arrondis égaux',
    'Bord des lobes entier',
    'Fruits à deux ailes presque parallèles, souvent rougeâtres',
    'Arbre souvent tortueux',
  ],
  hiver=['Petits bourgeons bruns, opposés', 'Fruits ailés restés sur l\'arbre'],
  floraison=[4, 5], mois=[8, 9, 10],
  usages='Petit arbre des garrigues et des haies du Midi.',
  confusions=['acer-campestre'],
  distinguer={'acer-campestre': 'L\'érable champêtre a des feuilles plus grandes, à 5 lobes souvent, avec un latex blanc, et des fruits à l\'horizontale.'},
)

F['acer-negundo'] = dict(
  autres_noms=['Érable à feuilles de frêne'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Fruits à deux ailes en V aigu, en grappes', habitat='Bords de rivières, friches, parcs',
  criteres=[
    'Feuilles opposées, composées de 3 à 7 folioles irrégulièrement dentées',
    'Jeunes rameaux verts ou violacés, couverts d\'une pruine bleutée',
    'Fruits ailés en V aigu, en grappes pendantes',
  ],
  hiver=['Rameaux verts ou violacés à pruine bleutée', 'Bourgeons blancs duveteux', 'Grappes de fruits restées l\'hiver'],
  floraison=[3, 4], mois=[9, 10],
  usages='Originaire d\'Amérique du Nord ; envahissant le long des cours d\'eau.',
  confusions=['fraxinus-excelsior', 'sambucus-nigra'],
  distinguer={
    'fraxinus-excelsior': 'Le frêne a 9 à 13 folioles régulières et des bourgeons noirs.',
    'sambucus-nigra': 'Le sureau a une forte odeur au froissement, une moelle blanche et des baies noires.',
  },
)

F['tilia-cordata'] = dict(
  autres_noms=['Tilleul des bois'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Petites boules sur une bractée allongée', habitat='Forêts, parcs, places',
  criteres=[
    'Feuille en cœur asymétrique, petite (3 à 8 cm), à pointe courte',
    'Dessous bleuté, avec des touffes de poils roux à l\'aisselle des nervures',
    'Fleurs parfumées en bouquets étalés, sur une bractée allongée',
    'Fruits ronds sans côtes, fragiles',
  ],
  hiver=['Petits bourgeons rouges, glabres, à deux écailles visibles', 'Rameaux glabres, en zigzag'],
  floraison=[6, 7], mois=[8, 9, 10],
  usages='Les fleurs séchées font la tisane de tilleul ; bois tendre pour la sculpture.',
  confusions=['tilia-platyphyllos'],
  distinguer={'tilia-platyphyllos': 'Le tilleul à grandes feuilles a des feuilles plus grandes et velues, des poils blancs dessous et des fruits durs à côtes.'},
)

F['tilia-platyphyllos'] = dict(
  autres_noms=['Tilleul de Hollande'],
  feuillage='Caduc', hauteur='25 à 35 m', fruits='Fruits durs à cinq côtes, sur une bractée', habitat='Forêts, parcs, places',
  criteres=[
    'Feuille en cœur asymétrique, 6 à 12 cm, velue',
    'Poils blancs sous la feuille',
    'Fleurs pendantes, le premier tilleul à fleurir (juin)',
    'Fruits durs, à cinq côtes saillantes',
  ],
  hiver=['Bourgeons rouges, plus gros', 'Rameaux duveteux'],
  floraison=[6], mois=[8, 9, 10],
  usages='Fleurs en tisane ; arbre de places et d\'avenues.',
  confusions=['tilia-cordata', 'corylus-avellana'],
  distinguer={
    'tilia-cordata': 'Le tilleul à petites feuilles a des feuilles plus petites, glabres, avec des poils roux dessous.',
    'corylus-avellana': 'Le noisetier a une feuille ronde, doublement dentée, presque symétrique, et des noisettes.',
  },
)

F['ulmus-minor'] = dict(
  autres_noms=['Orme commun'],
  feuillage='Caduc', hauteur='Souvent moins de 15 m aujourd\'hui', fruits='Fruits ronds et ailés, graine décentrée', habitat='Haies, bords des routes',
  criteres=[
    'Feuille ovale de 4 à 8 cm, base nettement asymétrique',
    'Doublement dentée, lisse et luisante dessus',
    'Fruits ronds et ailés, graine décentrée vers le haut, en bouquets avant les feuilles',
    'Rameaux parfois bordés d\'ailes de liège',
  ],
  hiver=['Petits bourgeons noirâtres sur un rameau en zigzag', 'Rameaux parfois à ailes de liège'],
  floraison=[2, 3], mois=[4, 5],
  usages='Décimé par la graphiose depuis les années 1970 : on le voit surtout en haies et en rejets.',
  confusions=['ulmus-glabra', 'carpinus-betulus'],
  distinguer={
    'ulmus-glabra': 'L\'orme de montagne a de grandes feuilles très rugueuses, souvent à trois pointes au sommet.',
    'carpinus-betulus': 'Le charme a une feuille à base symétrique et des fruits sur une bractée à trois lobes.',
  },
)

F['ulmus-glabra'] = dict(
  autres_noms=['Orme blanc'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Grands fruits ailés, graine au centre', habitat='Montagnes, ravins frais',
  criteres=[
    'Grande feuille (8 à 16 cm), très rugueuse dessus comme du papier de verre',
    'Souvent trois pointes au sommet ; base très asymétrique',
    'Pétiole très court',
    'Grands fruits ailés, graine au centre',
  ],
  hiver=['Gros bourgeons noirs à poils roux', 'Rameaux épais'],
  floraison=[3, 4], mois=[5, 6],
  usages='Bois souple et résistant ; lui aussi touché par la graphiose.',
  confusions=['ulmus-minor', 'celtis-australis'],
  distinguer={
    'ulmus-minor': 'L\'orme champêtre a des feuilles plus petites, lisses et luisantes dessus.',
    'celtis-australis': 'Le micocoulier a une feuille à longue pointe effilée et trois nervures partant de la base.',
  },
)

F['platanus-hispanica'] = dict(
  autres_noms=['Platane'],
  feuillage='Caduc', hauteur='30 à 40 m', fruits='Boules pendantes de 2 à 3 cm', habitat='Avenues, quais, places, bords des routes',
  criteres=[
    'Grande feuille alterne, palmée, à 3 ou 5 lobes',
    'Écorce qui se détache en plaques : puzzle vert, beige et gris',
    'Fruits en boules pendantes sur une longue queue, qui restent l\'hiver',
    'La base du pétiole recouvre entièrement le bourgeon',
  ],
  hiver=['Écorce en puzzle', 'Boules pendantes restées sur l\'arbre'],
  floraison=[4, 5], mois=[10, 11, 12, 1, 2, 3],
  usages='Arbre d\'ombrage des villes et des routes ; menacé par le chancre coloré. Les poils des fruits et des jeunes feuilles irritent la gorge et les yeux.',
  confusions=['acer-pseudoplatanus', 'liquidambar-styraciflua'],
  distinguer={
    'acer-pseudoplatanus': 'Le sycomore a des feuilles opposées et des fruits à deux ailes.',
    'liquidambar-styraciflua': 'Le copalme a une feuille en étoile brillante et des boules hérissées d\'épines.',
  },
)

F['aesculus-hippocastanum'] = dict(
  autres_noms=['Marronnier'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Marrons luisants dans une bogue à piquants espacés', habitat='Parcs, avenues, cours d\'école',
  criteres=[
    'Feuilles en main : 5 à 7 grandes folioles dentées partant d\'un même point',
    'Fleurs blanches en grandes grappes dressées (chandelles) en mai',
    'Bogue verte à quelques piquants espacés, avec une graine ronde, brune et luisante',
  ],
  hiver=[
    'Très gros bourgeons collants, brun-rouge',
    'Grandes cicatrices de feuilles en fer à cheval',
  ],
  floraison=[4, 5], mois=[9, 10],
  toxicite='Les marrons, l\'écorce et les feuilles contiennent des saponines (esculine, escine) : ingérés, ils provoquent vomissements et diarrhée, parfois des troubles nerveux, surtout chez l\'enfant. Ce ne sont pas des châtaignes : ne jamais les manger. En cas d\'ingestion : centre antipoison ou 15.',
  usages='Arbre d\'ornement venu des Balkans ; les marrons servent aux jeux d\'enfants (sans les porter à la bouche).',
  confusions=['castanea-sativa'],
  distinguer={'castanea-sativa': 'Le châtaignier a des feuilles simples, longues et dentées, et une bogue couverte de longs piquants serrés contenant 2 à 3 châtaignes aplaties et pointues.'},
)

F['robinia-pseudoacacia'] = dict(
  autres_noms=['Acacia', 'Faux-acacia'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Gousses plates et brunes', habitat='Talus, bords des voies, friches',
  criteres=[
    'Feuilles alternes composées de 9 à 19 folioles ovales, à bord lisse',
    'Paire d\'épines à la base de chaque feuille',
    'Fleurs blanches parfumées en grappes pendantes (mai-juin)',
    'Écorce profondément crevassée en réseau',
  ],
  hiver=['Paires d\'épines de part et d\'autre de chaque bourgeon', 'Gousses brunes restées sur l\'arbre'],
  floraison=[5, 6], mois=[9, 10],
  toxicite='Écorce, graines, gousses et feuilles contiennent des lectines toxiques : douleurs digestives et vomissements, surtout chez l\'enfant qui mâche l\'écorce ou les graines. Seules les fleurs se consomment traditionnellement (en beignets), et seulement si l\'on est certain de l\'arbre : le cytise, mortel, a lui aussi des grappes de fleurs.',
  usages='Bois imputrescible (piquets de vigne) ; fleurs mellifères (miel d\'acacia). Originaire d\'Amérique du Nord, envahissant.',
  confusions=['gleditsia-triacanthos', 'styphnolobium-japonicum', 'laburnum-anagyroides'],
  distinguer={
    'gleditsia-triacanthos': 'Le févier a des épines ramifiées sur le tronc et de longues gousses tordues.',
    'styphnolobium-japonicum': 'Le sophora n\'a pas d\'épines, fleurit en été et a des gousses en chapelet.',
    'laburnum-anagyroides': 'Le cytise a des feuilles à trois folioles seulement et des grappes de fleurs jaunes.',
  },
)

F['laburnum-anagyroides'] = dict(
  autres_noms=['Faux-ébénier', 'Pluie d\'or'],
  feuillage='Caduc', hauteur='5 à 7 m', fruits='Gousses velues puis brunes, graines noires', habitat='Jardins, haies, montagnes calcaires du Sud-Est',
  criteres=[
    'Feuilles à trois folioles, comme un trèfle, soyeuses dessous',
    'Grappes pendantes de fleurs jaune vif en mai',
    'Gousses velues puis brunes, à graines noires',
  ],
  hiver=['Bourgeons argentés et soyeux', 'Rameaux vert-gris', 'Gousses velues restées sur l\'arbre'],
  floraison=[5, 6], mois=[8, 9, 10],
  toxicite='Toutes les parties, surtout les graines, contiennent de la cytisine, qui agit comme la nicotine : vomissements, convulsions, troubles du cœur et de la respiration. Une poignée de graines peut tuer un enfant ; les intoxications d\'enfants qui jouent avec les gousses sont fréquentes. Urgence : appeler le 15 ou un centre antipoison.',
  usages='Arbre d\'ornement pour sa floraison ; bois sombre autrefois appelé faux ébène.',
  confusions=['robinia-pseudoacacia'],
  distinguer={'robinia-pseudoacacia': 'Le robinier a des feuilles à 9 à 19 folioles, des épines par paires et des fleurs blanches.'},
)

F['gleditsia-triacanthos'] = dict(
  autres_noms=['Févier à trois épines'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Très longues gousses plates et tordues', habitat='Parcs, rues',
  criteres=[
    'Feuilles alternes, une ou deux fois divisées, à petites folioles',
    'Grandes épines ramifiées sur le tronc et les branches (absentes chez certaines variétés de rue)',
    'Gousses plates brun-rouge de 20 à 40 cm, tordues',
  ],
  hiver=['Épines ramifiées sur le tronc', 'Longues gousses tordues sur l\'arbre et au sol'],
  floraison=[5, 6], mois=[9, 10, 11],
  usages='Originaire d\'Amérique du Nord ; arbre d\'ombrage léger. La pulpe des gousses est sucrée, mais ne goûtez pas : les graines ne se mangent pas.',
  confusions=['robinia-pseudoacacia'],
  distinguer={'robinia-pseudoacacia': 'Le robinier a des épines courtes par paires, des folioles plus grandes et des gousses courtes et droites.'},
)

F['styphnolobium-japonicum'] = dict(
  autres_noms=['Sophora', 'Arbre des pagodes'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Gousses étranglées en chapelet', habitat='Parcs, rues',
  criteres=[
    'Feuilles alternes composées de 9 à 17 folioles pointues, à bord lisse',
    'Pas d\'épines ; jeunes rameaux verts',
    'Fleurs blanc crème en panicules dressées, en plein été',
    'Gousses étranglées en chapelet, qui restent l\'hiver',
  ],
  hiver=['Rameaux verts et lisses', 'Gousses en chapelet sur l\'arbre'],
  floraison=[7, 8, 9], mois=[10, 11],
  toxicite='Graines et gousses contiennent des alcaloïdes toxiques : troubles digestifs et nerveux en cas d\'ingestion. Ne rien goûter.',
  usages='Originaire de Chine ; apprécié en ville pour sa floraison d\'été.',
  confusions=['robinia-pseudoacacia'],
  distinguer={'robinia-pseudoacacia': 'Le robinier a des épines par paires, fleurit en mai et a des gousses plates.'},
)

F['cercis-siliquastrum'] = dict(
  autres_noms=['Gainier'],
  feuillage='Caduc', hauteur='5 à 10 m', fruits='Gousses plates rouge violacé', habitat='Midi, parcs et jardins',
  criteres=[
    'Feuilles rondes en cœur, à bord entier, vert bleuté',
    'Fleurs rose-violet directement sur les branches et le tronc, en avril, avant les feuilles',
    'Nombreuses gousses plates rouge violacé puis brunes',
  ],
  hiver=['Gousses plates violacées en grand nombre', 'Rameaux noirâtres en zigzag'],
  floraison=[3, 4, 5], mois=[7, 8, 9],
  usages='Arbre d\'ornement pour sa floraison spectaculaire.',
  confusions=['tilia-cordata'],
  distinguer={'tilia-cordata': 'Le tilleul a une feuille en cœur asymétrique et dentée, et des fruits ronds sur une bractée.'},
)
