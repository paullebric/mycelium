# Fiches de Sylve, lot 8 : grands arbres de parc.

F = {}

F['sequoia-sempervirens'] = dict(
  autres_noms=['Séquoia à feuilles d\'if', 'Redwood'],
  feuillage='Persistant', hauteur='30 à 60 m', fruits='Petits cônes ronds de 2 cm', habitat='Grands parcs, arboretums',
  criteres=[
    'Aiguilles plates, de deux longueurs, disposées en peigne',
    'Deux bandes blanches sous les aiguilles',
    'Écorce rousse, épaisse et fibreuse, tendre au toucher',
    'Petits cônes ronds pendants',
  ],
  hiver=['Garde ses aiguilles'],
  floraison=[2, 3], mois=[9, 10],
  usages='Le plus grand arbre du monde (plus de 110 m en Californie) ; planté dans les parcs.',
  confusions=['sequoiadendron-giganteum', 'taxus-baccata'],
  distinguer={
    'sequoiadendron-giganteum': 'Le séquoia géant a des écailles pointues sur des rameaux ronds et des cônes plus gros.',
    'taxus-baccata': 'L\'if a une écorce fine qui s\'écaille, sans bandes blanches nettes, et des baies rouges.',
  },
)

F['metasequoia-glyptostroboides'] = dict(
  autres_noms=['Séquoia de l\'aube'],
  feuillage='Caduc', hauteur='25 à 40 m', fruits='Petits cônes ronds pendants sur une longue queue', habitat='Parcs, bords de pièces d\'eau (planté)',
  criteres=[
    'Aiguilles plates et souples, opposées deux à deux',
    'Rameaux eux-mêmes opposés',
    'Feuillage vert tendre, rose-orangé en automne, puis tombe',
    'Tronc creusé de cannelures, écorce rousse fibreuse',
  ],
  hiver=['Bourgeons opposés', 'Silhouette en cône, aiguilles tombées au pied'],
  floraison=[2, 3], mois=[10, 11],
  usages='Connu seulement en fossile jusqu\'à sa découverte en Chine en 1941 ; très planté depuis.',
  confusions=['taxodium-distichum', 'larix-decidua'],
  distinguer={
    'taxodium-distichum': 'Le cyprès chauve a des aiguilles alternes et pousse souvent les pieds dans l\'eau, avec des « genoux ».',
    'larix-decidua': 'Le mélèze a des aiguilles en rosettes sur de courts rameaux.',
  },
)

F['taxodium-distichum'] = dict(
  autres_noms=['Cyprès de Louisiane'],
  feuillage='Caduc', hauteur='25 à 35 m', fruits='Cônes ronds de 2 à 3 cm', habitat='Bords des lacs et des étangs des parcs',
  criteres=[
    'Aiguilles plates et souples, alternes, en peigne',
    'Feuillage roux en automne, qui tombe avec les petits rameaux',
    'Au bord de l\'eau, des « genoux » de bois sortent du sol',
    'Tronc évasé à la base',
  ],
  hiver=['Bourgeons alternes', 'Genoux de bois autour du tronc'],
  floraison=[3, 4], mois=[10, 11],
  usages='Arbre de parc capable de vivre les pieds dans l\'eau.',
  confusions=['metasequoia-glyptostroboides'],
  distinguer={
    'metasequoia-glyptostroboides': 'Le métaséquoia a des aiguilles et des rameaux opposés deux à deux.',
  },
)

F['cryptomeria-japonica'] = dict(
  autres_noms=['Cèdre du Japon', 'Sugi'],
  feuillage='Persistant', hauteur='25 à 40 m', fruits='Petits cônes ronds hérissés de pointes', habitat='Parcs, plantations de l\'Ouest et des Açores',
  criteres=[
    'Aiguilles en alène, courbées vers l\'avant, disposées en spirale',
    'Rameaux qui retombent en longues queues',
    'Écorce rousse qui se détache en longues lanières',
    'Petits cônes ronds aux écailles terminées par des pointes',
  ],
  hiver=['Garde ses aiguilles, parfois bronzées'],
  floraison=[2, 3], mois=[10, 11],
  usages='Arbre national du Japon ; bois parfumé et léger.',
  confusions=['sequoiadendron-giganteum', 'araucaria-araucana'],
  distinguer={
    'sequoiadendron-giganteum': 'Le séquoia géant a un tronc énorme à écorce spongieuse et des cônes ovoïdes de 5 à 8 cm.',
    'araucaria-araucana': 'L\'araucaria a de grandes écailles triangulaires très piquantes.',
  },
)

F['araucaria-araucana'] = dict(
  autres_noms=['Araucaria du Chili'],
  feuillage='Persistant', hauteur='15 à 30 m', fruits='Gros cônes ronds (15 cm) qui se défont sur l\'arbre', habitat='Jardins et parcs, surtout en Bretagne',
  criteres=[
    'Grandes écailles triangulaires, raides, très piquantes',
    'Écailles serrées tout autour des branches',
    'Branches en candélabre, en étages réguliers',
    'Gros cônes ronds sur les arbres femelles',
  ],
  hiver=['Garde ses écailles piquantes'],
  floraison=[6, 7], mois=[9, 10],
  precaution='Les graines (pignons) ne se mangent que cuites. Attention aux écailles très piquantes.',
  usages='Graines comestibles cuites, appréciées au Chili ; arbre emblématique des jardins bretons.',
  confusions=['cryptomeria-japonica'],
  distinguer={
    'cryptomeria-japonica': 'Le cryptoméria a de fines aiguilles courbées, pas de grandes écailles piquantes.',
  },
)

F['cedrus-deodara'] = dict(
  autres_noms=['Déodar'],
  feuillage='Persistant', hauteur='25 à 40 m', fruits='Cônes dressés en tonneau, bleutés puis bruns', habitat='Parcs, jardins (planté)',
  criteres=[
    'Aiguilles en rosettes, longues (3 à 5 cm), souples',
    'Pointe de l\'arbre et bout des branches qui retombent',
    'Port en cône large et souple',
    'Cônes dressés en tonneau, qui se défont sur l\'arbre',
  ],
  hiver=['Garde ses aiguilles'],
  floraison=[9, 10], mois=[10, 11],
  usages='Arbre d\'ornement des grands jardins ; arbre sacré en Inde.',
  confusions=['cedrus-atlantica', 'cedrus-libani'],
  distinguer={
    'cedrus-atlantica': 'Le cèdre de l\'Atlas a des aiguilles courtes, souvent bleutées, et des branches montantes.',
    'cedrus-libani': 'Le cèdre du Liban a de grandes branches en plateaux horizontaux.',
  },
)

F['quercus-palustris'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Petits glands ronds dans une cupule plate', habitat='Parcs, avenues (planté)',
  criteres=[
    'Feuille à 5 à 7 lobes profonds, terminés par des soies',
    'Creux entre les lobes larges, en U',
    'Branches basses fines qui retombent',
    'Rouge vif en automne',
  ],
  hiver=['Nombreuses petites branches basses retombantes', 'Petits bourgeons pointus groupés au bout'],
  floraison=[4, 5], mois=[9, 10],
  usages='Arbre d\'avenue pour sa silhouette régulière et ses couleurs d\'automne.',
  confusions=['quercus-rubra', 'quercus-coccinea'],
  distinguer={
    'quercus-rubra': 'Le chêne rouge a des lobes peu profonds et une feuille plus grande.',
    'quercus-coccinea': 'Le chêne écarlate a des creux encore plus profonds, arrondis en C, et des glands cerclés.',
  },
)

F['quercus-coccinea'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Glands à petits cercles concentriques au sommet', habitat='Parcs (planté)',
  criteres=[
    'Feuille luisante à lobes très profonds terminés par des soies',
    'Creux entre les lobes arrondis en C',
    'Rouge écarlate en automne, longtemps',
    'Glands marqués de petits cercles au sommet',
  ],
  hiver=['Bourgeons pointus, blanchâtres et velus au sommet'],
  floraison=[4, 5], mois=[9, 10],
  usages='Arbre de parc planté pour ses couleurs d\'automne.',
  confusions=['quercus-palustris', 'quercus-rubra'],
  distinguer={
    'quercus-palustris': 'Le chêne des marais a des creux en U et des branches basses retombantes.',
    'quercus-rubra': 'Le chêne rouge a des lobes peu profonds et une feuille mate.',
  },
)

F['pterocarya-fraxinifolia'] = dict(
  autres_noms=['Noyer du Caucase'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Longues grappes pendantes (30 à 50 cm) de petits fruits ailés', habitat='Parcs, bords d\'eau (planté)',
  criteres=[
    'Très longue feuille composée (jusqu\'à 50 cm) de 11 à 25 folioles dentées',
    'Longues grappes pendantes de fruits ailés, comme des guirlandes',
    'Souvent plusieurs troncs et des rejets au pied',
    'Moelle des rameaux en cloisons',
  ],
  hiver=['Bourgeons nus, bruns et velus, sur un petit pied', 'Moelle cloisonnée'],
  floraison=[4, 5], mois=[8, 9, 10],
  usages='Arbre de parc au bord de l\'eau ; croissance très rapide.',
  confusions=['juglans-nigra', 'ailanthus-altissima'],
  distinguer={
    'juglans-nigra': 'Le noyer noir sent la noix et porte de grosses noix rondes.',
    'ailanthus-altissima': 'L\'ailante a des folioles à bord lisse et des fruits ailés torsadés en grappes courtes.',
  },
)

F['zelkova-serrata'] = dict(
  autres_noms=['Orme du Japon', 'Keyaki'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Petits fruits secs sans ailes', habitat='Parcs, avenues (planté)',
  criteres=[
    'Feuille ovale pointue, dents simples régulières en pointes arrondies',
    'Base presque symétrique, nervures parallèles',
    'Port en vase, branches montantes',
    'Écorce grise lisse qui s\'écaille en plaques orangées',
  ],
  hiver=['Écorce en plaques orangées', 'Rameaux fins en zigzag, petits bourgeons pointus'],
  floraison=[4], mois=[9, 10],
  usages='Remplace souvent les ormes dans les avenues : résiste à la graphiose.',
  confusions=['ulmus-minor', 'carpinus-betulus'],
  distinguer={
    'ulmus-minor': 'L\'orme a des dents doubles, une base asymétrique et des fruits ronds ailés.',
    'carpinus-betulus': 'Le charme a des dents doubles et une écorce lisse qui ne s\'écaille pas.',
  },
)

F['ulmus-pumila'] = dict(
  autres_noms=['Orme nain'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Petits fruits ronds ailés, en abondance', habitat='Villes, bords de routes, friches (planté, parfois échappé)',
  criteres=[
    'Très petite feuille (2 à 6 cm), presque symétrique',
    'Dents simples, régulières',
    'Rameaux très fins',
    'Fruits ronds ailés en masse au printemps',
  ],
  hiver=['Petits bourgeons ronds noirs', 'Rameaux très fins'],
  floraison=[3], mois=[4, 5],
  usages='Arbre de rue rustique, résistant à la graphiose ; peut devenir envahissant.',
  confusions=['ulmus-minor', 'zelkova-serrata'],
  distinguer={
    'ulmus-minor': 'L\'orme champêtre a une feuille plus grande, à base nettement asymétrique et dents doubles.',
    'zelkova-serrata': 'Le zelkova a une feuille plus longue et une écorce qui s\'écaille en plaques orangées.',
  },
)

F['celtis-occidentalis'] = dict(
  autres_noms=['Micocoulier de Virginie'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Petites boules pourpres à noires', habitat='Parcs, avenues (planté)',
  criteres=[
    'Feuille ovale, trois nervures partant de la base',
    'Pointe courte ; dents surtout dans la moitié haute',
    'Feuille lisse, un peu luisante',
    'Écorce grise couverte de crêtes liégeuses',
  ],
  hiver=['Écorce grise à crêtes liégeuses', 'Petits bourgeons plaqués'],
  floraison=[4, 5], mois=[9, 10],
  usages='Arbre d\'avenue rustique ; fruits comestibles, à la chair mince et sucrée.',
  confusions=['celtis-australis', 'ulmus-minor'],
  distinguer={
    'celtis-australis': 'Le micocoulier de Provence a une longue pointe effilée, des dents jusqu\'à la base et une écorce lisse.',
    'ulmus-minor': 'L\'orme a des nervures parallèles nombreuses et des fruits ailés.',
  },
)

F['nyssa-sylvatica'] = dict(
  autres_noms=['Tupelo', 'Gommier noir'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Petits fruits bleu-noir ovales', habitat='Parcs, bords d\'eau (planté)',
  criteres=[
    'Feuille ovale, entière, luisante',
    'Feuilles groupées vers le bout des rameaux',
    'Rouge vif à écarlate en automne',
    'Petits rameaux partant à angle droit',
  ],
  hiver=['Rameaux courts à angle droit', 'Bourgeons ovoïdes bruns'],
  floraison=[5, 6], mois=[9, 10],
  usages='Arbre de parc pour ses couleurs d\'automne ; très mellifère.',
  confusions=['diospyros-kaki', 'liquidambar-styraciflua'],
  distinguer={
    'diospyros-kaki': 'Le kaki a de plus grandes feuilles et de gros fruits orange.',
    'liquidambar-styraciflua': 'Le copalme a des feuilles en étoile, lobées.',
  },
)

F['parrotia-persica'] = dict(
  autres_noms=['Parrotie de Perse'],
  feuillage='Caduc', hauteur='6 à 12 m', fruits='Petites capsules brunes', habitat='Parcs, jardins (planté)',
  criteres=[
    'Feuille ovale, bord ondulé seulement vers le sommet',
    'Base un peu asymétrique',
    'Couleurs d\'automne jaunes, orange et pourpres',
    'Écorce qui s\'écaille en plaques comme celle du platane',
  ],
  hiver=['Écorce en plaques grises, vertes et roses', 'Bourgeons noirs velus ; petites fleurs rouges en février'],
  floraison=[2, 3], mois=[9, 10],
  usages='Arbre d\'ornement pour ses couleurs d\'automne ; bois très dur.',
  confusions=['fagus-sylvatica', 'platanus-hispanica'],
  distinguer={
    'fagus-sylvatica': 'Le hêtre a un bord de feuille cilié, une base symétrique et une écorce lisse.',
    'platanus-hispanica': 'Le platane est un grand arbre aux feuilles lobées en main et aux fruits en boules.',
  },
)

F['davidia-involucrata'] = dict(
  autres_noms=['Arbre aux pochettes', 'Arbre aux colombes'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Fruits ronds verts à violacés, pendant sur une longue queue', habitat='Parcs, jardins (planté)',
  criteres=[
    'Feuille en cœur, pointue, à grosses dents',
    'Nervures très marquées, base symétrique',
    'En mai, grandes bractées blanches pendantes comme des mouchoirs',
    'Fruits ronds de 3 cm au bout d\'une longue queue',
  ],
  hiver=['Fruits ronds pendants restés sur l\'arbre', 'Gros bourgeons rouges luisants'],
  floraison=[5], mois=[9, 10],
  usages='Arbre d\'ornement spectaculaire en floraison.',
  confusions=['tilia-cordata', 'tilia-x-europaea'],
  distinguer={
    'tilia-cordata': 'Le tilleul a une feuille à base asymétrique, à petites dents fines, et des fleurs jaunes parfumées.',
    'tilia-x-europaea': 'Le tilleul commun a une feuille asymétrique et de petits fruits sous une bractée en languette.',
  },
)

F['magnolia-x-soulangeana'] = dict(
  autres_noms=['Magnolia à fleurs de tulipe'],
  feuillage='Caduc', hauteur='5 à 10 m', fruits='Fruits allongés et bosselés, rarement formés', habitat='Jardins, parcs (planté)',
  criteres=[
    'Grande feuille (10 à 20 cm), entière, plus large au sommet',
    'Grosses fleurs roses et blanches en tulipe, avant les feuilles',
    'Écorce grise et lisse',
    'Petit arbre étalé, souvent à plusieurs troncs',
  ],
  hiver=['Très gros bourgeons à fleurs (2 cm), gris argenté et velus'],
  floraison=[3, 4], mois=[9, 10],
  usages='Arbre de jardin très populaire pour sa floraison printanière.',
  confusions=['magnolia-grandiflora'],
  distinguer={
    'magnolia-grandiflora': 'Le magnolia à grandes fleurs garde ses feuilles luisantes l\'hiver et fleurit blanc en été.',
  },
)

F['cotinus-coggygria'] = dict(
  autres_noms=['Fustet', 'Barbe de Jupiter'],
  feuillage='Caduc', hauteur='3 à 6 m', fruits='Petits fruits secs au milieu de panaches plumeux', habitat='Coteaux calcaires du Sud-Est, jardins',
  criteres=[
    'Feuille ovale-ronde, entière, à long pétiole',
    'Après la floraison, grands panaches plumeux roses ou gris, comme une perruque',
    'Couleurs d\'automne orange et rouges ; variétés pourpres',
    'Rameaux à odeur résineuse quand on les casse',
  ],
  hiver=['Rameaux à odeur résineuse ; petit arbre touffu'],
  floraison=[6, 7], mois=[7, 8, 9],
  precaution='La sève peut irriter la peau.',
  usages='Arbuste d\'ornement ; son bois jaune donnait une teinture.',
  confusions=['cercis-siliquastrum'],
  distinguer={
    'cercis-siliquastrum': 'L\'arbre de Judée a une feuille en cœur et des fleurs roses directement sur les branches.',
  },
)

F['cornus-mas'] = dict(
  autres_noms=['Cornouiller jaune'],
  feuillage='Caduc', hauteur='3 à 8 m', fruits='Cornouilles : petits fruits rouges allongés', habitat='Lisières, haies, bois clairs sur calcaire',
  criteres=[
    'Feuilles opposées, ovales, à bord entier',
    'Nervures courbées vers la pointe de la feuille',
    'Petites fleurs jaunes en bouquets dès février, avant les feuilles',
    'Fruits rouges allongés comme de petites olives',
  ],
  hiver=['Boutons floraux ronds sur de courts pieds', 'Fleurs jaunes dès février'],
  floraison=[2, 3], mois=[8, 9],
  usages='Cornouilles acidulées, en confiture ou en sirop ; bois très dur.',
  confusions=['prunus-cerasifera'],
  distinguer={
    'prunus-cerasifera': 'Le prunier myrobolan fleurit aussi en février, mais en blanc, et ses feuilles sont alternes et dentées.',
  },
)
