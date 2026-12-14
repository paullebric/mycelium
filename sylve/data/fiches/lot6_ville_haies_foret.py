# Fiches de Sylve, lot 6 : arbres de rue et de parc, haies et jardins, arbres forestiers complémentaires.

F = {}

F['tilia-x-europaea'] = dict(
  autres_noms=['Tilleul de Hollande', 'Tilleul intermédiaire'],
  feuillage='Caduc', hauteur='20 à 35 m', fruits='Petites boules duveteuses sous une bractée en languette', habitat='Rues, places, parcs, allées',
  criteres=[
    'Feuille en cœur, 6 à 10 cm, base asymétrique, dentée',
    'Dessous vert, petites touffes de poils clairs à l\'aisselle des nervures',
    'Nombreux rejets et grosses bosses au pied du tronc',
    'Fleurs jaune pâle très parfumées en juin-juillet',
  ],
  hiver=['Gros bourgeons rouges luisants à deux écailles', 'Rejets et bosses au pied du tronc'],
  floraison=[6, 7], mois=[8, 9, 10],
  usages='Le tilleul le plus planté en ville. Fleurs séchées en tisane.',
  confusions=['tilia-cordata', 'tilia-platyphyllos'],
  distinguer={
    'tilia-cordata': 'Le tilleul à petites feuilles a une feuille plus petite (3 à 8 cm), bleutée dessous, avec des touffes de poils roux.',
    'tilia-platyphyllos': 'Le tilleul à grandes feuilles a une feuille velue, dessous couvert de poils blancs.',
  },
)

F['tilia-tomentosa'] = dict(
  autres_noms=['Tilleul de Hongrie'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Petites boules duveteuses sous une bractée', habitat='Parcs, avenues, places (planté)',
  criteres=[
    'Feuille en cœur, dentée, dessous blanc argenté feutré',
    'Le feuillage scintille au vent : vert dessus, argent dessous',
    'Jeunes rameaux et bourgeons couverts d\'un feutre gris',
    'Fleurs jaune pâle très parfumées en juillet, après les autres tilleuls',
  ],
  hiver=['Rameaux et bourgeons feutrés de gris'],
  floraison=[7], mois=[9, 10],
  usages='Arbre d\'avenue résistant à la sécheresse et à la chaleur des villes.',
  confusions=['tilia-x-europaea', 'populus-alba'],
  distinguer={
    'tilia-x-europaea': 'Le tilleul commun a un dessous de feuille vert, presque lisse.',
    'populus-alba': 'Le peuplier blanc a des feuilles lobées et une écorce blanche marquée de losanges.',
  },
)

F['acer-saccharinum'] = dict(
  autres_noms=['Érable blanc'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Grands fruits à deux ailes, mûrs dès le printemps', habitat='Parcs, avenues, bords d\'eau (planté)',
  criteres=[
    'Feuilles opposées à 5 lobes très profonds et découpés',
    'Dessous de la feuille blanc argenté',
    'Pas de latex quand on casse le pétiole',
    'Écorce gris argenté qui se décolle en longues bandes',
  ],
  hiver=['Bourgeons rouges en bouquets ; fleurs rouges dès février, avant les feuilles', 'Écorce gris argenté en bandes'],
  floraison=[2, 3], mois=[4, 5],
  usages='Arbre d\'ornement à croissance rapide ; bois cassant, branches fragiles par grand vent.',
  confusions=['acer-platanoides', 'acer-pseudoplatanus'],
  distinguer={
    'acer-platanoides': 'L\'érable plane a des lobes moins profonds à longues pointes fines, un dessous vert et du latex dans le pétiole.',
    'acer-pseudoplatanus': 'Le sycomore a des lobes peu profonds, grossièrement dentés, et une feuille épaisse.',
  },
)

F['aesculus-x-carnea'] = dict(
  autres_noms=['Marronnier à fleurs rouges'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Marrons dans une bogue presque lisse', habitat='Parcs, avenues, places (planté)',
  criteres=[
    'Feuille composée en main de 5 folioles sombres, un peu gaufrées',
    'Fleurs rose-rouge en grandes grappes dressées en mai',
    'Bogue presque sans épines',
    'Arbre plus petit et plus arrondi que le marronnier d\'Inde',
  ],
  hiver=['Bourgeons opposés rouge sombre, peu collants', 'Grandes cicatrices de feuilles en fer à cheval'],
  floraison=[5], mois=[9, 10],
  toxicite='Les marrons sont toxiques (saponines) : troubles digestifs. Ne pas les confondre avec les châtaignes. En cas d\'ingestion : centre antipoison ou 15.',
  usages='Arbre d\'ornement très planté pour ses fleurs ; moins sensible que le marronnier d\'Inde à la mineuse des feuilles.',
  confusions=['aesculus-hippocastanum', 'castanea-sativa'],
  distinguer={
    'aesculus-hippocastanum': 'Le marronnier d\'Inde a 7 folioles, des fleurs blanches et une bogue épineuse.',
    'castanea-sativa': 'Le châtaignier a des feuilles simples et allongées, et une bogue couverte de longs piquants serrés.',
  },
)

F['populus-x-canadensis'] = dict(
  autres_noms=['Peuplier du Canada', 'Peuplier euraméricain'],
  feuillage='Caduc', hauteur='25 à 40 m', fruits='Pas de coton : surtout des arbres mâles', habitat='Peupleraies, vallées, bords de rivières',
  criteres=[
    'Feuille triangulaire large, à base tronquée, bord finement cilié',
    'Deux petites glandes en haut du pétiole aplati',
    'Tronc très droit, cime en éventail',
    'Arbres plantés en lignes régulières (peupleraies)',
  ],
  hiver=['Bourgeons collants à odeur de baume', 'Rameaux un peu anguleux ; arbres alignés'],
  floraison=[3, 4], mois=[5, 6],
  usages='Le peuplier des peupleraies : bois léger pour les cagettes, le contreplaqué et les allumettes.',
  confusions=['populus-nigra', 'populus-nigra-italica'],
  distinguer={
    'populus-nigra': 'Le peuplier noir sauvage a un port étalé, un tronc à grosses bosses et des feuilles sans glandes au pétiole.',
    'populus-nigra-italica': 'Le peuplier d\'Italie a une silhouette en colonne très étroite.',
  },
)

F['populus-nigra-italica'] = dict(
  autres_noms=['Peuplier pyramidal', 'Peuplier fastigié'],
  feuillage='Caduc', hauteur='25 à 35 m', fruits='Aucun : ce sont des arbres mâles', habitat='Bords de routes, de canaux et de champs (planté)',
  criteres=[
    'Silhouette en colonne très étroite, branches serrées contre le tronc',
    'Feuille en losange, souvent plus large que longue',
    'Pétiole aplati : la feuille tremble au vent',
    'Planté en alignements le long des routes et des canaux',
  ],
  hiver=['Silhouette en colonne, reconnaissable de loin', 'Bourgeons collants à odeur de baume'],
  floraison=[3, 4], mois=[],
  usages='Brise-vent et alignements ; repère des paysages de plaine.',
  confusions=['populus-nigra', 'cupressus-sempervirens'],
  distinguer={
    'populus-nigra': 'Le peuplier noir a la même feuille mais une cime large et étalée.',
    'cupressus-sempervirens': 'Le cyprès de Provence, aussi en colonne, garde un feuillage d\'écailles vert foncé toute l\'année.',
  },
)

F['corylus-colurna'] = dict(
  autres_noms=['Noisetier de Turquie', 'Noisetier arborescent'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Noisettes groupées dans un étui très frangé', habitat='Rues, parcs (planté)',
  criteres=[
    'Grand arbre à tronc unique et cime en cône régulier',
    'Feuille en cœur, ronde, doublement dentée',
    'Écorce grise liégeuse, en écailles',
    'Noisettes en groupes, dans un étui découpé en longues franges',
  ],
  hiver=['Chatons jaunes déjà formés', 'Écorce liégeuse en écailles ; un seul tronc droit'],
  floraison=[2, 3], mois=[9, 10],
  usages='Arbre d\'alignement résistant ; noisettes comestibles mais petites et à coque très dure.',
  confusions=['corylus-avellana', 'tilia-x-europaea'],
  distinguer={
    'corylus-avellana': 'Le noisetier commun est un arbuste en touffe de nombreuses tiges, à noisettes dans un étui court.',
    'tilia-x-europaea': 'Le tilleul a une feuille plus lisse, à base asymétrique, et pas de chatons.',
  },
)

F['alnus-cordata'] = dict(
  autres_noms=['Aulne à feuilles en cœur', 'Aulne d\'Italie'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Petits cônes ligneux de 2 à 3 cm, les plus gros des aulnes', habitat='Rues, parcs, talus ; Corse',
  criteres=[
    'Feuille en cœur, vert foncé luisant, finement dentée',
    'Cônes noirs ovoïdes de 2 à 3 cm, groupés par 1 à 3',
    'Port en cône régulier',
    'Supporte les sols secs, contrairement aux autres aulnes',
  ],
  hiver=['Gros cônes noirs restés sur l\'arbre', 'Chatons mâles déjà formés'],
  floraison=[2, 3], mois=[9, 10],
  usages='Arbre de ville et de talus, enrichit le sol en azote.',
  confusions=['alnus-glutinosa', 'tilia-x-europaea'],
  distinguer={
    'alnus-glutinosa': 'L\'aulne glutineux a une feuille ronde au bout échancré, mate, et des cônes plus petits ; il vit au bord de l\'eau.',
    'tilia-x-europaea': 'Le tilleul a une feuille à base asymétrique et pas de cônes.',
  },
)

F['morus-nigra'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='6 à 10 m', fruits='Grosses mûres noires très juteuses', habitat='Jardins, cours de fermes, villages du Midi',
  criteres=[
    'Feuille en cœur, rêche dessus, velue dessous',
    'Parfois lobée, surtout sur les jeunes pousses',
    'Grosses mûres noir-violet, presque sans queue, très juteuses et tachantes',
    'Petit arbre trapu au tronc noueux',
  ],
  hiver=['Rameaux épais et rugueux', 'Sève laiteuse si l\'on casse un rameau'],
  floraison=[5], mois=[7, 8],
  usages='Mûres délicieuses crues, en confiture ou en sirop ; elles tachent fortement.',
  confusions=['morus-alba'],
  distinguer={
    'morus-alba': 'Le mûrier blanc a des feuilles luisantes et lisses, et des mûres plus petites, blanches, roses ou noires, sur une queue.',
  },
)

F['koelreuteria-paniculata'] = dict(
  autres_noms=['Arbre aux lanternes', 'Bois de Panama'],
  feuillage='Caduc', hauteur='8 à 15 m', fruits='Lanternes de papier vertes puis rosées et brunes', habitat='Parcs, rues, places (planté)',
  criteres=[
    'Feuille composée de folioles grossièrement dentées ou découpées',
    'Grandes grappes dressées de petites fleurs jaunes en été',
    'Fruits en lanternes de papier gonflées, à trois côtés',
    'Graines noires et rondes dans les lanternes',
  ],
  hiver=['Lanternes brunes restées sur l\'arbre'],
  floraison=[7, 8], mois=[9, 10, 11],
  toxicite='Les graines contiennent des saponines : ne pas les manger. Les enfants aiment jouer avec les lanternes : surveillez.',
  usages='Arbre d\'ornement pour ses fleurs d\'été et ses fruits décoratifs.',
  confusions=['ailanthus-altissima', 'fraxinus-excelsior'],
  distinguer={
    'ailanthus-altissima': 'L\'ailante a des folioles à bord lisse avec 1 ou 2 dents à la base, et des fruits ailés torsadés.',
    'fraxinus-excelsior': 'Le frêne a des feuilles opposées et des fruits ailés plats.',
  },
)

F['albizia-julibrissin'] = dict(
  autres_noms=['Acacia de Constantinople', 'Albizia'],
  feuillage='Caduc', hauteur='6 à 12 m', fruits='Gousses plates, minces et beiges', habitat='Jardins, places, rues du Midi (planté)',
  criteres=[
    'Feuille deux fois divisée en très nombreuses petites folioles',
    'Fleurs en pompons roses soyeux en été',
    'Port étalé en parasol',
    'Les folioles se replient la nuit',
  ],
  hiver=['Gousses plates beiges restées sur l\'arbre', 'Port en parasol, bourgeons minuscules'],
  floraison=[6, 7, 8], mois=[9, 10],
  usages='Arbre d\'ornement très planté dans le Midi pour sa floraison d\'été.',
  confusions=['acacia-dealbata', 'gleditsia-triacanthos'],
  distinguer={
    'acacia-dealbata': 'Le mimosa garde son feuillage gris-bleu l\'hiver et fleurit en boules jaunes en février.',
    'gleditsia-triacanthos': 'Le févier porte de grandes épines ramifiées et de longues gousses tordues.',
  },
)

F['lagerstroemia-indica'] = dict(
  autres_noms=['Lilas d\'été'],
  feuillage='Caduc', hauteur='3 à 8 m', fruits='Petites capsules rondes, brunes puis noires', habitat='Rues, places, jardins du Midi (planté)',
  criteres=[
    'Petites feuilles ovales, entières, presque sans pétiole, opposées',
    'Écorce lisse et marbrée qui pèle en plaques',
    'Fleurs froissées roses, rouges, mauves ou blanches, de juillet à septembre',
    'Petit arbre souvent à plusieurs troncs',
  ],
  hiver=['Écorce lisse marbrée qui pèle', 'Capsules rondes au bout des rameaux'],
  floraison=[7, 8, 9], mois=[10, 11],
  usages='Arbre d\'ornement très planté dans le Midi ; feuillage rouge en automne.',
  confusions=['parrotia-persica', 'punica-granatum'],
  distinguer={
    'parrotia-persica': 'L\'arbre de fer a des feuilles alternes, plus grandes, ondulées au sommet.',
    'punica-granatum': 'Le grenadier a des fleurs rouge-orangé et des grenades ; ses rameaux sont un peu épineux.',
  },
)

F['cupressus-x-leylandii'] = dict(
  autres_noms=['Cyprès de Leyland', 'Leylandii'],
  feuillage='Persistant', hauteur='20 à 35 m', fruits='Petits cônes ronds (2 cm), rares', habitat='Haies, jardins, brise-vent (planté)',
  criteres=[
    'Rameaux en plans irréguliers couverts de petites écailles vert sombre',
    'Croissance très rapide : plus de 1 m par an',
    'Peu d\'odeur au froissement',
    'Le plus souvent taillé en haie haute et dense',
  ],
  hiver=['Garde son feuillage toute l\'année'],
  floraison=[3, 4], mois=[9, 10],
  usages='Haie brise-vent très répandue ; dépasse vite 20 m si on ne la taille pas.',
  confusions=['thuja-occidentalis', 'chamaecyparis-lawsoniana'],
  distinguer={
    'thuja-occidentalis': 'Le thuya du Canada a des rameaux en plans bien plats, vert-jaune dessous, à odeur de pomme.',
    'chamaecyparis-lawsoniana': 'Le cyprès de Lawson a des X blancs sous les rameaux et une pointe qui retombe.',
  },
)

F['thuja-occidentalis'] = dict(
  autres_noms=['Thuya d\'Occident', 'Cèdre blanc'],
  feuillage='Persistant', hauteur='10 à 20 m', fruits='Petits cônes ovoïdes (1 cm) dressés', habitat='Haies, jardins, cimetières (planté)',
  criteres=[
    'Rameaux aplatis en plans, en éventails',
    'Dessous vert-jaune, sans taches blanches nettes',
    'Odeur de pomme au froissement',
    'Feuillage qui brunit souvent en hiver',
  ],
  hiver=['Garde son feuillage, parfois bruni'],
  floraison=[4, 5], mois=[9, 10],
  toxicite='Le feuillage contient de la thuyone, toxique pour le système nerveux : ne pas en faire de tisane ni le donner à mâcher. En cas d\'ingestion : centre antipoison ou 15.',
  usages='Haie très courante ; nombreuses variétés naines ou dorées.',
  confusions=['thuja-plicata', 'cupressus-x-leylandii'],
  distinguer={
    'thuja-plicata': 'Le thuya géant a le dessous des rameaux marqué de taches blanches et une odeur d\'ananas.',
    'cupressus-x-leylandii': 'Le cyprès de Leyland a des rameaux en plans irréguliers, peu odorants.',
  },
)

F['chamaecyparis-lawsoniana'] = dict(
  autres_noms=['Faux-cyprès de Lawson'],
  feuillage='Persistant', hauteur='15 à 30 m', fruits='Petits cônes ronds (8 mm), bleutés puis bruns', habitat='Parcs, jardins, haies, plantations',
  criteres=[
    'Rameaux en plans, en éventails, retombant au bout',
    'Dessous marqué de petits X blancs',
    'Pointe de l\'arbre qui penche',
    'Odeur de persil au froissement',
  ],
  hiver=['Garde son feuillage toute l\'année'],
  floraison=[3, 4], mois=[9, 10],
  usages='Très planté en haie et en ornement (nombreuses variétés colorées).',
  confusions=['thuja-plicata', 'cupressus-x-leylandii'],
  distinguer={
    'thuja-plicata': 'Le thuya géant a une odeur d\'ananas, une pointe droite et des cônes en urne.',
    'cupressus-x-leylandii': 'Le cyprès de Leyland a des plans irréguliers sans X blancs et une pointe droite.',
  },
)

F['prunus-lusitanica'] = dict(
  autres_noms=['Laurier-cerise du Portugal'],
  feuillage='Persistant', hauteur='5 à 12 m', fruits='Petites cerises pourpres puis noires en grappes', habitat='Haies, parcs, jardins (planté)',
  criteres=[
    'Feuille ovale, 10 à 15 cm, luisante, finement dentée',
    'Pétiole rouge vif',
    'Fleurs blanches parfumées en longues grappes en juin',
    'Grappes de petits fruits pourpres à noirs',
  ],
  hiver=['Garde ses feuilles toute l\'année ; pétioles rouges'],
  floraison=[6], mois=[8, 9],
  toxicite='Feuilles et graines libèrent de l\'acide cyanhydrique : ne pas les utiliser en cuisine ni croquer les noyaux. En cas d\'ingestion : centre antipoison ou 15.',
  usages='Haie élégante, plus rustique que le laurier-palme.',
  confusions=['prunus-laurocerasus', 'laurus-nobilis'],
  distinguer={
    'prunus-laurocerasus': 'Le laurier-palme a une feuille plus grande, presque sans dents, à pétiole vert et odeur d\'amande amère.',
    'laurus-nobilis': 'Le laurier-sauce a une feuille mate à bord ondulé, qui sent le laurier, et un pétiole vert.',
  },
)

F['prunus-serrulata'] = dict(
  autres_noms=['Cerisier à fleurs', 'Sakura'],
  feuillage='Caduc', hauteur='5 à 10 m', fruits='Rarement des fruits (variétés à fleurs doubles)', habitat='Rues, parcs, jardins (planté)',
  criteres=[
    'Feuille ovale à longue pointe, dents fines terminées en arête',
    'Deux petites glandes sur le pétiole',
    'Fleurs roses, souvent doubles, en avril',
    'Écorce brun-rouge luisante cerclée de bandes',
  ],
  hiver=['Écorce brun-rouge cerclée', 'Port en vase ; gros bourgeons à fleurs sur de courts rameaux'],
  floraison=[4, 5], mois=[],
  usages='Arbre d\'ornement pour sa floraison spectaculaire ; souvent greffé.',
  confusions=['prunus-avium', 'prunus-cerasifera'],
  distinguer={
    'prunus-avium': 'Le merisier est un grand arbre droit aux fleurs blanches simples, qui donne des cerises.',
    'prunus-cerasifera': 'Le prunier myrobolan a de petites feuilles mates et fleurit blanc dès février.',
  },
)

F['malus-domestica'] = dict(
  autres_noms=['Pommier'],
  feuillage='Caduc', hauteur='4 à 10 m', fruits='Pommes', habitat='Vergers, jardins, haies',
  criteres=[
    'Feuille ovale, crénelée, dessous duveteux',
    'Fleurs blanches teintées de rose en avril-mai',
    'Grosses pommes de toutes couleurs selon la variété',
    'Rameaux courts et trapus, sans épines',
  ],
  hiver=['Bourgeons velus sur des rameaux épais et trapus'],
  floraison=[4, 5], mois=[8, 9, 10],
  precaution='Les pépins contiennent un peu d\'amygdaline : sans danger en petite quantité, mais ne pas les croquer en grand nombre.',
  usages='Pommes à croquer, à cuire, en jus et en cidre ; des milliers de variétés.',
  confusions=['malus-sylvestris', 'pyrus-communis'],
  distinguer={
    'malus-sylvestris': 'Le pommier sauvage a des feuilles glabres, des rameaux parfois épineux et de petites pommes acides.',
    'pyrus-communis': 'Le poirier a une feuille ronde, luisante, à long pétiole, et des fleurs blanc pur.',
  },
)

F['pyrus-communis'] = dict(
  autres_noms=['Poirier'],
  feuillage='Caduc', hauteur='5 à 15 m', fruits='Poires', habitat='Vergers, jardins, haies',
  criteres=[
    'Feuille ovale arrondie, luisante, à long pétiole',
    'Fleurs blanc pur aux étamines rouges en avril',
    'Poires de formes et couleurs variées',
    'Port élancé, en pyramide',
  ],
  hiver=['Bourgeons pointus, glabres, écartés du rameau', 'Écorce en petites plaques carrées'],
  floraison=[4], mois=[8, 9, 10],
  usages='Poires de table, à cuire, en poiré ; bois dur et fin en sculpture.',
  confusions=['pyrus-pyraster', 'malus-domestica'],
  distinguer={
    'pyrus-pyraster': 'Le poirier sauvage a des rameaux épineux et de petites poires âpres.',
    'malus-domestica': 'Le pommier a une feuille mate au dessous duveteux et des fleurs teintées de rose.',
  },
)

F['ostrya-carpinifolia'] = dict(
  autres_noms=['Ostryer'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Grappes pendantes en cônes de houblon', habitat='Versants secs et calcaires du Sud-Est, Corse',
  criteres=[
    'Feuille ovale pointue, doublement dentée, nervures parallèles',
    'Fruits en grappes blanchâtres qui ressemblent à des cônes de houblon',
    'Écorce brune qui s\'écaille en lanières',
    'Chatons mâles déjà visibles en hiver',
  ],
  hiver=['Bourgeons un peu écartés du rameau', 'Écorce brune en lanières'],
  floraison=[4, 5], mois=[8, 9, 10],
  usages='Bois très dur, autrefois utilisé pour le charronnage.',
  confusions=['carpinus-betulus', 'ulmus-minor'],
  distinguer={
    'carpinus-betulus': 'Le charme a une écorce grise et lisse, un tronc cannelé et des fruits à trois ailes.',
    'ulmus-minor': 'L\'orme a une feuille à base nettement asymétrique et des fruits ronds ailés.',
  },
)

F['fraxinus-ornus'] = dict(
  autres_noms=['Orne', 'Frêne à manne'],
  feuillage='Caduc', hauteur='8 à 15 m', fruits='Grappes de fruits ailés étroits', habitat='Coteaux secs du Midi, parcs et rues',
  criteres=[
    'Feuilles opposées, composées de 5 à 9 folioles à petite queue',
    'Bourgeons gris, poudrés, non noirs',
    'Fleurs blanches plumeuses et parfumées en mai',
    'Écorce grise et lisse',
  ],
  hiver=['Bourgeons gris poudrés, opposés', 'Grappes de fruits ailés étroits'],
  floraison=[5], mois=[9, 10],
  usages='Arbre d\'ornement pour sa floraison ; en Sicile, sa sève sucrée (manne) est récoltée.',
  confusions=['fraxinus-excelsior', 'sambucus-nigra'],
  distinguer={
    'fraxinus-excelsior': 'Le frêne commun a des bourgeons noirs et des fleurs sans pétales, avant les feuilles.',
    'sambucus-nigra': 'Le sureau a des folioles moins nombreuses, une forte odeur et une moelle blanche.',
  },
)

F['quercus-cerris'] = dict(
  autres_noms=['Chêne de Bourgogne'],
  feuillage='Caduc', hauteur='25 à 35 m', fruits='Glands dans une cupule hérissée de longs filaments', habitat='Forêts claires, parcs ; Sud-Est',
  criteres=[
    'Feuille à lobes irréguliers, un peu pointus, rêche dessus',
    'Longs filaments tordus autour des bourgeons (stipules)',
    'Cupule couverte de longues écailles chevelues',
    'Écorce gris foncé, profondément crevassée, rouge au fond des fentes',
  ],
  hiver=['Bourgeons entourés de longs filaments tordus'],
  floraison=[4, 5], mois=[9, 10],
  usages='Arbre de parc ; bois de qualité médiocre, utilisé en chauffage.',
  confusions=['quercus-robur', 'quercus-pubescens'],
  distinguer={
    'quercus-robur': 'Le chêne pédonculé a des lobes arrondis, des oreillettes et une cupule à écailles plates.',
    'quercus-pubescens': 'Le chêne pubescent a un dessous duveteux et une cupule à écailles plates.',
  },
)

F['quercus-pyrenaica'] = dict(
  autres_noms=['Chêne des Pyrénées'],
  feuillage='Caduc', hauteur='15 à 20 m', fruits='Glands sur une courte queue', habitat='Sols sableux et acides de l\'Ouest et du Sud-Ouest',
  criteres=[
    'Feuille à lobes profonds et étroits',
    'Dessous très velouté, gris-vert',
    'Jeunes rameaux très feutrés',
    'Drageonne : forme souvent des taillis serrés',
  ],
  hiver=['Rameaux et bourgeons très feutrés', 'Garde longtemps ses feuilles mortes'],
  floraison=[5, 6], mois=[10, 11],
  usages='Bois de chauffage ; arbre des landes et des sols pauvres.',
  confusions=['quercus-pubescens', 'quercus-robur'],
  distinguer={
    'quercus-pubescens': 'Le chêne pubescent a des lobes moins profonds et vit sur sols calcaires.',
    'quercus-robur': 'Le chêne pédonculé a une feuille lisse dessous et des glands sur une longue queue.',
  },
)

F['prunus-padus'] = dict(
  autres_noms=['Cerisier à grappes', 'Bois puant'],
  feuillage='Caduc', hauteur='5 à 15 m', fruits='Petites cerises noires amères en grappes pendantes', habitat='Bords de rivières, forêts humides, montagne',
  criteres=[
    'Feuille ovale, finement dentée, deux glandes au pétiole',
    'Fleurs blanches parfumées en longues grappes pendantes en avril-mai',
    'Petits fruits noirs amers en grappes',
    'L\'écorce grattée sent fort et désagréable',
  ],
  hiver=['Bourgeons longs et très pointus', 'Odeur forte de l\'écorce grattée'],
  floraison=[4, 5], mois=[7, 8],
  precaution='Les fruits ne se mangent que cuits et dénoyautés ; noyaux, feuilles et écorce sont toxiques (cyanogènes).',
  usages='Fruits en confiture ou en gelée après cuisson ; arbre mellifère.',
  confusions=['prunus-serotina', 'prunus-avium'],
  distinguer={
    'prunus-serotina': 'Le cerisier tardif a une feuille plus étroite et luisante, avec des poils roux le long de la nervure dessous.',
    'prunus-avium': 'Le merisier a des fleurs en bouquets, non en grappes, et des cerises sucrées.',
  },
)

F['prunus-serotina'] = dict(
  autres_noms=['Cerisier noir', 'Cerisier d\'automne'],
  feuillage='Caduc', hauteur='10 à 25 m', fruits='Petites cerises noires en grappes', habitat='Forêts de plaine sur sable (invasif), lisières',
  criteres=[
    'Feuille étroite, luisante, finement dentée',
    'Poils roux le long de la nervure centrale, dessous',
    'Fleurs blanches en grappes en mai-juin, après les feuilles',
    'L\'écorce grattée sent l\'amande amère',
  ],
  hiver=['Bourgeons brun-rouge plus petits que ceux du merisier à grappes', 'Écorce grattée à odeur d\'amande amère'],
  floraison=[5, 6], mois=[8, 9],
  precaution='Seule la chair des fruits mûrs se mange ; noyaux, feuilles et écorce sont toxiques (cyanogènes). Arbre invasif : ne pas le planter.',
  usages='Fruits en confiture ou en liqueur ; envahit les forêts de plaine et empêche les autres arbres de pousser.',
  confusions=['prunus-padus', 'prunus-avium'],
  distinguer={
    'prunus-padus': 'Le merisier à grappes a une feuille mate, plus large, sans poils roux, et fleurit plus tôt.',
    'prunus-avium': 'Le merisier a une grande feuille pendante et des fleurs en bouquets.',
  },
)

F['ulmus-laevis'] = dict(
  autres_noms=['Orme blanc', 'Orme pédonculé'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Fruits ronds ailés, ciliés, sur de longues queues', habitat='Forêts alluviales, bords de rivières',
  criteres=[
    'Feuille à base très asymétrique, dents doubles recourbées',
    'Fruits ronds ailés bordés de cils, pendant au bout de longues queues',
    'Contreforts à la base du tronc',
    'Résiste mieux que les autres ormes à la graphiose',
  ],
  hiver=['Bourgeons pointus brun clair, en fuseau', 'Tronc à contreforts'],
  floraison=[3, 4], mois=[4, 5],
  usages='Arbre des forêts inondables, devenu rare.',
  confusions=['ulmus-minor', 'ulmus-glabra'],
  distinguer={
    'ulmus-minor': 'L\'orme champêtre a une feuille plus petite et lisse, et des fruits sans queue.',
    'ulmus-glabra': 'L\'orme de montagne a une grande feuille rugueuse, souvent à trois pointes.',
  },
)
