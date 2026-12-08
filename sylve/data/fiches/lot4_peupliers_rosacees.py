# Fiches de Sylve, lot 4 : peupliers, saules, rosacées (merisier, pruniers, laurier-cerise, pommier,
# poirier, sorbiers, alisiers, cormier, aubépine, néflier).

F = {}

F['populus-nigra'] = dict(
  autres_noms=['Peuplier d\'Italie (forme en colonne)'],
  feuillage='Caduc', hauteur='25 à 35 m', fruits='Graines cotonneuses en mai-juin', habitat='Bords des rivières, plaines alluviales',
  criteres=[
    'Feuille triangulaire (5 à 10 cm), à longue pointe, bord finement crénelé, glabre',
    'Pétiole aplati sur les côtés',
    'Écorce gris-noir profondément crevassée ; tronc souvent à grosses bosses',
    'La forme d\'Italie, en colonne étroite, borde les routes',
  ],
  hiver=['Bourgeons longs, pointus, collants et odorants (baume)', 'Écorce noirâtre crevassée, tronc à bosses'],
  floraison=[3, 4], mois=[5, 6],
  usages='Bois léger (cagettes, contreplaqué) ; les peupleraies cultivées sont souvent des hybrides.',
  confusions=['populus-tremula', 'populus-alba'],
  distinguer={
    'populus-tremula': 'Le tremble a une feuille ronde à grosses dents et une écorce lisse gris-vert.',
    'populus-alba': 'Le peuplier blanc a le dessous des feuilles blanc cotonneux et une écorce blanche à losanges.',
  },
)

F['populus-tremula'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Graines cotonneuses au printemps', habitat='Lisières, coupes forestières, landes',
  criteres=[
    'Feuille ronde (3 à 7 cm), à grosses dents arrondies irrégulières',
    'Pétiole très aplati : les feuilles tremblent au moindre souffle',
    'Écorce gris-vert, lisse, marquée de losanges sombres',
    'Pousse souvent en groupes à partir des racines',
  ],
  hiver=['Bourgeons brun luisant, pointus, un peu collants', 'Écorce lisse gris-vert à losanges'],
  floraison=[3, 4], mois=[5],
  usages='Bois léger (allumettes) ; arbre pionnier des coupes.',
  confusions=['populus-nigra', 'betula-pendula'],
  distinguer={
    'populus-nigra': 'Le peuplier noir a une feuille triangulaire pointue et une écorce noirâtre crevassée.',
    'betula-pendula': 'Le bouleau a une feuille en losange doublement dentée et une écorce blanche qui se détache en bandes.',
  },
)

F['populus-alba'] = dict(
  autres_noms=['Blanc de Hollande'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Graines cotonneuses au printemps', habitat='Bords des rivières, dunes, parcs',
  criteres=[
    'Feuilles des pousses longues lobées (3 à 5 lobes), celles des rameaux courts ovales et dentées',
    'Dessous des feuilles blanc cotonneux : l\'arbre blanchit au vent',
    'Écorce blanc-gris marquée de losanges noirs',
  ],
  hiver=['Rameaux et bourgeons couverts d\'un duvet blanc', 'Écorce blanche à losanges noirs'],
  floraison=[3, 4], mois=[5],
  usages='Fixe les berges et les dunes ; arbre d\'ornement.',
  confusions=['betula-pendula', 'sorbus-aria'],
  distinguer={
    'betula-pendula': 'Le bouleau a une écorce qui se détache en bandes et des feuilles glabres, sans duvet blanc.',
    'sorbus-aria': 'L\'alisier blanc a des feuilles ovales jamais lobées et des fruits rouges en bouquets.',
  },
)

F['salix-alba'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Chatons puis graines cotonneuses', habitat='Bords des rivières et des étangs',
  criteres=[
    'Feuilles étroites (5 à 10 cm), finement dentées, dessous argenté et soyeux',
    'L\'arbre paraît gris-argent de loin',
    'Rameaux souples, jaunes à orangés, dressés',
    'Souvent taillé en têtard au bord de l\'eau',
  ],
  hiver=['Rameaux dressés jaunes à orangés', 'Bourgeons plaqués, couverts d\'une seule écaille'],
  floraison=[4, 5], mois=[5, 6],
  usages='Osier pour la vannerie ; son écorce est à l\'origine de l\'acide salicylique (aspirine).',
  confusions=['salix-babylonica', 'salix-caprea'],
  distinguer={
    'salix-babylonica': 'Le saule pleureur a des rameaux très longs qui pendent jusqu\'au sol.',
    'salix-caprea': 'Le saule marsault a des feuilles ovales larges et des chatons argentés très précoces.',
  },
)

F['salix-babylonica'] = dict(
  autres_noms=['Saule de Babylone'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Chatons', habitat='Bords d\'étangs, parcs',
  criteres=[
    'Rameaux très longs qui pendent jusqu\'au sol',
    'Feuilles étroites (8 à 15 cm), finement dentées',
    'Les saules pleureurs plantés sont souvent des hybrides à rameaux dorés',
  ],
  hiver=['Silhouette en rideau de rameaux pendants, souvent jaunes'],
  floraison=[4], mois=[5],
  usages='Arbre d\'ornement des bords d\'eau.',
  confusions=['salix-alba'],
  distinguer={'salix-alba': 'Le saule blanc a des rameaux dressés et le dessous des feuilles argenté.'},
)

F['salix-caprea'] = dict(
  autres_noms=['Saule des chèvres'],
  feuillage='Caduc', hauteur='5 à 12 m', fruits='Chatons puis graines cotonneuses', habitat='Lisières, coupes forestières, friches',
  criteres=[
    'Feuilles ovales et larges (5 à 10 cm), pas étroites comme les autres saules',
    'Bord ondulé, à peine denté ; dessous gris velouté, nervures saillantes',
    'Chatons argentés et soyeux (« minous ») avant les feuilles',
  ],
  hiver=['Gros bourgeons rouges et brillants', 'Chatons argentés dès la fin de l\'hiver'],
  floraison=[2, 3, 4], mois=[5],
  usages='Première nourriture des abeilles à la sortie de l\'hiver.',
  confusions=['salix-alba', 'sorbus-aria'],
  distinguer={
    'salix-alba': 'Le saule blanc a des feuilles étroites et allongées, argentées dessous.',
    'sorbus-aria': 'L\'alisier blanc a des feuilles nettement doublement dentées, blanc feutré dessous, et des fruits rouges.',
  },
)

F['prunus-avium'] = dict(
  autres_noms=['Cerisier des oiseaux'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Merises (petites cerises)', habitat='Forêts, lisières, haies',
  criteres=[
    'Feuille ovale (8 à 15 cm), dentée, qui pend',
    'Deux petites glandes rouges sur le pétiole, près de la feuille',
    'Fleurs blanches en bouquets en avril ; petites cerises rouge sombre',
    'Écorce brun-rouge brillante, cerclée de bandes horizontales qui se déchirent',
  ],
  hiver=['Écorce brun-rouge cerclée, très reconnaissable', 'Bourgeons pointus brun-rouge groupés sur de courts rameaux'],
  floraison=[4], mois=[6, 7],
  precaution='Noyaux, feuilles et écorce contiennent des composés cyanogènes : ne pas croquer les noyaux.',
  usages='Merises comestibles crues ou en confiture ; bois précieux en ébénisterie.',
  confusions=['prunus-cerasifera'],
  distinguer={'prunus-cerasifera': 'Le myrobolan a de petites feuilles, fleurit dès février et donne des prunes rondes jaunes ou rouges.'},
)

F['prunus-cerasifera'] = dict(
  autres_noms=['Prunier cerise', 'Prunier à feuilles pourpres (forme ornementale)'],
  feuillage='Caduc', hauteur='5 à 10 m', fruits='Prunes rondes jaunes ou rouges', habitat='Haies, rues, jardins',
  criteres=[
    'Petite feuille ovale (4 à 7 cm), finement crénelée, luisante',
    'Fleurs blanches très tôt (février-mars), avant les feuilles ; roses chez la forme à feuilles pourpres',
    'Prunes rondes de 2 à 3 cm, jaunes ou rouges, en juillet-août',
  ],
  hiver=['Petits bourgeons brun-rouge', 'Rameaux lisses vert-rouge, parfois épineux', 'Fleurit dès février'],
  floraison=[2, 3], mois=[7, 8],
  precaution='Ne pas croquer les noyaux (composés cyanogènes).',
  usages='Prunes comestibles crues, en confiture ou en tarte ; porte-greffe des pruniers.',
  confusions=['prunus-avium', 'pyrus-pyraster'],
  distinguer={
    'prunus-avium': 'Le merisier a de grandes feuilles pendantes à deux glandes rouges et une écorce brun-rouge cerclée.',
    'pyrus-pyraster': 'Le poirier sauvage a des feuilles à long pétiole et des petites poires dures.',
  },
)

F['prunus-laurocerasus'] = dict(
  autres_noms=['Laurier-palme', 'Laurier du Caucase'],
  feuillage='Persistant', hauteur='3 à 8 m', fruits='Petites cerises noires luisantes en grappes', habitat='Haies, jardins, sous-bois (échappé)',
  criteres=[
    'Grandes feuilles coriaces (10 à 20 cm), très luisantes',
    'Deux à quatre petites glandes sous la feuille, près de la base',
    'Odeur d\'amande amère quand on froisse la feuille',
    'Fleurs blanches en grappes dressées, fruits noirs en grappes',
  ],
  hiver=['Garde ses feuilles toute l\'année'],
  floraison=[4, 5], mois=[8, 9],
  toxicite='Feuilles, graines et écorce libèrent de l\'acide cyanhydrique quand on les écrase : ne jamais utiliser ses feuilles en cuisine à la place du laurier-sauce, ni croquer les noyaux. La graine des fruits est toxique : ne pas les manger. En cas d\'ingestion : centre antipoison ou 15.',
  usages='Haie très répandue ; s\'échappe des jardins en sous-bois.',
  confusions=['laurus-nobilis', 'magnolia-grandiflora'],
  distinguer={
    'laurus-nobilis': 'Le laurier-sauce a des feuilles plus petites (8 à 10 cm), mates, au bord ondulé, qui sentent le laurier et non l\'amande.',
    'magnolia-grandiflora': 'Le magnolia a des feuilles encore plus grandes, au dessous roux feutré, et de grandes fleurs blanches.',
  },
)

F['malus-sylvestris'] = dict(
  autres_noms=['Pommier des bois'],
  feuillage='Caduc', hauteur='5 à 10 m', fruits='Petites pommes très acides', habitat='Lisières, haies, bois clairs',
  criteres=[
    'Feuille ovale arrondie (4 à 8 cm), crénelée, à pétiole court',
    'Fleurs blanches teintées de rose en avril-mai',
    'Petites pommes vert-jaune de 2 à 4 cm, très acides',
  ],
  hiver=['Rameaux courts et trapus, parfois épineux', 'Écorce brune qui s\'écaille'],
  floraison=[4, 5], mois=[9, 10],
  usages='Pommes comestibles cuites (gelées, compotes) ; ancêtre en partie des pommiers cultivés.',
  confusions=['pyrus-pyraster', 'sorbus-aria'],
  distinguer={
    'pyrus-pyraster': 'Le poirier sauvage a un pétiole aussi long que la feuille, des rameaux épineux et des poires.',
    'sorbus-aria': 'L\'alisier blanc a le dessous des feuilles blanc feutré et des fruits rouges en bouquets.',
  },
)

F['pyrus-pyraster'] = dict(
  autres_noms=['Poirier des bois'],
  feuillage='Caduc', hauteur='8 à 15 m', fruits='Petites poires dures et âpres', habitat='Lisières, haies, bois clairs',
  criteres=[
    'Feuille ovale arrondie (3 à 7 cm), luisante, finement crénelée',
    'Pétiole long, presque aussi long que la feuille',
    'Rameaux terminés en épine',
    'Fleurs blanches aux étamines pourpres ; petites poires de 2 à 4 cm',
  ],
  hiver=['Bout des rameaux transformé en épine', 'Écorce découpée en petites plaques carrées', 'Petites poires au sol'],
  floraison=[4], mois=[8, 9, 10],
  usages='Poires comestibles blettes ou cuites ; bois dur et fin pour la gravure.',
  confusions=['malus-sylvestris', 'prunus-cerasifera'],
  distinguer={
    'malus-sylvestris': 'Le pommier sauvage a un pétiole court et des petites pommes.',
    'prunus-cerasifera': 'Le myrobolan a de petites feuilles à pétiole court et des prunes rondes à noyau.',
  },
)

F['sorbus-aucuparia'] = dict(
  autres_noms=['Sorbier des oiseaux'],
  feuillage='Caduc', hauteur='5 à 15 m', fruits='Bouquets de petites baies rouge orangé', habitat='Montagnes, landes, lisières',
  criteres=[
    'Feuilles alternes composées de 9 à 19 folioles dentées',
    'Bouquets de petites baies rouge orangé en fin d\'été',
    'Fleurs blanches en larges bouquets en mai, à forte odeur',
    'Écorce grise et lisse',
  ],
  hiver=['Gros bourgeons violet-noir, velus de gris', 'Baies parfois encore sur l\'arbre'],
  floraison=[5, 6], mois=[8, 9, 10],
  precaution='Les baies crues contiennent de l\'acide parasorbique, irritant : elles se mangent uniquement cuites (gelées, confitures), la cuisson le détruit.',
  usages='Baies très appréciées des oiseaux ; gelées traditionnelles en montagne.',
  confusions=['sorbus-domestica', 'fraxinus-excelsior'],
  distinguer={
    'sorbus-domestica': 'Le cormier a des fruits en petites poires et une écorce en écailles.',
    'fraxinus-excelsior': 'Le frêne a des feuilles opposées, des bourgeons noirs et des fruits ailés.',
  },
)

F['sorbus-torminalis'] = dict(
  autres_noms=['Alisier des bois'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Alises brunes ponctuées', habitat='Chênaies, sols calcaires ou argileux',
  criteres=[
    'Feuille à lobes triangulaires pointus, la paire du bas très écartée',
    'Ressemble à une feuille d\'érable, mais alterne',
    'Rouge vif en automne',
    'Petits fruits bruns ponctués de clair (alises)',
  ],
  hiver=['Bourgeons verts, globuleux et luisants', 'Écorce en petites plaques, comme une peau de crocodile'],
  floraison=[5, 6], mois=[9, 10],
  usages='Alises comestibles blettes ; son bois, très recherché, est l\'un des plus chers de France.',
  confusions=['crataegus-monogyna', 'acer-campestre'],
  distinguer={
    'crataegus-monogyna': 'L\'aubépine a de petites feuilles à lobes profonds, des épines et des fruits rouges.',
    'acer-campestre': 'L\'érable champêtre a des feuilles opposées, à lobes arrondis, et des fruits ailés.',
  },
)

F['sorbus-aria'] = dict(
  autres_noms=['Alouchier'],
  feuillage='Caduc', hauteur='8 à 15 m', fruits='Fruits rouge orangé ponctués, en bouquets', habitat='Montagnes, coteaux calcaires',
  criteres=[
    'Feuille ovale (6 à 12 cm), doublement dentée',
    'Dessous blanc feutré : l\'arbre blanchit au vent',
    'Fruits rouge orangé ponctués, farineux, en bouquets',
  ],
  hiver=['Bourgeons verts à pointe velue blanche'],
  floraison=[5, 6], mois=[9, 10],
  usages='Fruits comestibles blets ou cuits ; arbre résistant au calcaire et au froid.',
  confusions=['populus-alba', 'salix-caprea'],
  distinguer={
    'populus-alba': 'Le peuplier blanc a des feuilles souvent lobées et une écorce blanche à losanges noirs.',
    'salix-caprea': 'Le saule marsault a des feuilles à peine dentées, gris velouté dessous, et des chatons.',
  },
)

F['sorbus-domestica'] = dict(
  autres_noms=['Sorbier domestique'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Cormes en petites poires ou pommes', habitat='Forêts claires du Midi, vergers anciens',
  criteres=[
    'Feuilles alternes composées de 13 à 21 folioles dentées',
    'Fruits en petites poires ou pommes de 2 à 3 cm, jaunes à rougeâtres',
    'Écorce brune en petites écailles rectangulaires',
  ],
  hiver=['Bourgeons verts, luisants et collants', 'Écorce en écailles'],
  floraison=[5], mois=[9, 10],
  usages='Cormes comestibles blettes ; arbre devenu rare, planté dans les vergers anciens.',
  confusions=['sorbus-aucuparia'],
  distinguer={'sorbus-aucuparia': 'Le sorbier des oiseleurs a de petites baies rondes en bouquets, une écorce lisse et des bourgeons violet-noir velus.'},
)

F['crataegus-monogyna'] = dict(
  autres_noms=['Épine blanche'],
  feuillage='Caduc', hauteur='5 à 10 m (souvent arbuste)', fruits='Cenelles rouges à un seul noyau', habitat='Haies, lisières, prés',
  criteres=[
    'Petite feuille (2 à 5 cm) à 3 à 7 lobes profonds',
    'Rameaux épineux',
    'Fleurs blanches parfumées en mai',
    'Petits fruits rouges (cenelles) à un seul noyau',
  ],
  hiver=['Épines courtes et fines sur les rameaux', 'Petits fruits rouges secs encore accrochés'],
  floraison=[4, 5], mois=[9, 10, 11],
  usages='Cenelles comestibles mais fades, crues ou en gelée (sans croquer le noyau) ; haie défensive.',
  confusions=['sorbus-torminalis'],
  distinguer={'sorbus-torminalis': 'L\'alisier torminal est un grand arbre sans épines, aux feuilles plus grandes à lobes triangulaires, et aux fruits bruns.'},
)

F['mespilus-germanica'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='3 à 6 m', fruits='Nèfles brunes, couronnées de sépales', habitat='Lisières, haies, vergers anciens',
  criteres=[
    'Grande feuille allongée (8 à 15 cm), velue dessous, bord presque entier',
    'Grandes fleurs blanches isolées',
    'Nèfles brunes de 2 à 3 cm, couronnées de cinq sépales',
  ],
  hiver=['Rameaux velus, parfois épineux', 'Nèfles brunes encore sur l\'arbre'],
  floraison=[5, 6], mois=[10, 11, 12],
  usages='Nèfles comestibles une fois blettes (après les premières gelées ou conservées sur la paille).',
  confusions=['malus-sylvestris'],
  distinguer={'malus-sylvestris': 'Le pommier sauvage a des feuilles plus courtes, crénelées, à peine velues, et des petites pommes.'},
)
