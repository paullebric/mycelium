# Fiches de Sylve, lot 5 : noyers, houx, laurier-sauce, olivier, figuier, mûrier, micocoulier, arbousier,
# sureau, ailante, magnolia, tulipier, copalme, paulownia, catalpa.

F = {}

F['juglans-regia'] = dict(
  autres_noms=['Noyer'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Noix dans une enveloppe verte (brou)', habitat='Vergers, bords des champs, villages',
  criteres=[
    'Feuilles alternes composées de 5 à 9 grandes folioles à bord lisse, la dernière la plus grande',
    'Odeur aromatique de noix au froissement',
    'Noix dans une enveloppe verte (brou) qui noircit et tache les doigts',
    'Écorce gris clair, lisse puis crevassée',
  ],
  hiver=['Rameaux épais, moelle découpée en cloisons quand on les fend', 'Gros bourgeons gris-noir', 'Écorce gris clair'],
  floraison=[4, 5], mois=[9, 10],
  usages='Noix comestibles ; bois d\'ébénisterie très recherché. Ses feuilles freinent la pousse des plantes en dessous.',
  confusions=['juglans-nigra', 'ailanthus-altissima'],
  distinguer={
    'juglans-nigra': 'Le noyer noir a 15 à 23 folioles étroites et dentées, et une écorce noire très crevassée.',
    'ailanthus-altissima': 'L\'ailante a 13 à 25 folioles avec une ou deux dents à la base, une odeur désagréable et des fruits ailés.',
  },
)

F['juglans-nigra'] = dict(
  autres_noms=['Noyer d\'Amérique'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Noix ronde à coque très dure', habitat='Plantations, parcs, bords des rivières',
  criteres=[
    'Feuilles composées de 15 à 23 longues folioles étroites et dentées',
    'Odeur de noix au froissement',
    'Noix ronde, à coque très dure et sillonnée, dans un brou vert rugueux',
    'Écorce noire, profondément crevassée en losanges',
  ],
  hiver=['Écorce noire très crevassée', 'Bourgeons gris velus', 'Noix rondes au sol'],
  floraison=[5], mois=[9, 10],
  usages='Noix comestibles mais difficiles à casser ; bois sombre recherché. Originaire d\'Amérique du Nord.',
  confusions=['juglans-regia', 'ailanthus-altissima'],
  distinguer={
    'juglans-regia': 'Le noyer commun a 5 à 9 grandes folioles à bord lisse et une écorce gris clair.',
    'ailanthus-altissima': 'L\'ailante sent mauvais au froissement et porte des fruits ailés torsadés.',
  },
)

F['ilex-aquifolium'] = dict(
  autres_noms=[],
  feuillage='Persistant', hauteur='3 à 10 m', fruits='Baies rouges (pieds femelles)', habitat='Sous-bois de hêtres et de chênes, haies',
  criteres=[
    'Feuilles coriaces, très luisantes, au bord ondulé garni de grosses épines',
    'Les feuilles du haut de l\'arbre sont parfois sans épines',
    'Baies rouges en hiver, seulement sur les pieds femelles',
    'Écorce grise et lisse',
  ],
  hiver=['Garde ses feuilles', 'Baies rouges en plein hiver'],
  floraison=[5, 6], mois=[10, 11, 12, 1],
  toxicite='Les baies contiennent des saponines : quelques baies provoquent vomissements et diarrhée, surtout chez l\'enfant, et une vingtaine peuvent être graves. Ne pas les manger.',
  usages='Décoration de Noël ; la cueillette est réglementée dans certains départements.',
  confusions=['quercus-ilex'],
  distinguer={'quercus-ilex': 'Le chêne vert a le dessous des feuilles gris feutré et porte des glands, pas de baies rouges.'},
)

F['laurus-nobilis'] = dict(
  autres_noms=['Laurier noble', 'Laurier d\'Apollon'],
  feuillage='Persistant', hauteur='5 à 10 m', fruits='Petites baies noires', habitat='Midi, jardins, haies',
  criteres=[
    'Feuilles coriaces de 8 à 10 cm, allongées, au bord ondulé',
    'Odeur de laurier (aromatique) quand on froisse la feuille',
    'Petits points translucides dans la feuille, visibles à contre-jour',
    'Petites fleurs jaunâtres en mars-avril, baies noires',
  ],
  hiver=['Garde ses feuilles'],
  floraison=[3, 4], mois=[9, 10],
  precaution='Vérifiez l\'odeur : le laurier-cerise sent l\'amande amère et le laurier-rose (arbuste aux fleurs roses) n\'a pas d\'odeur ; tous deux sont toxiques. Au moindre doute, n\'utilisez pas la feuille.',
  usages='Feuilles utilisées en cuisine (bouquet garni).',
  confusions=['prunus-laurocerasus'],
  distinguer={'prunus-laurocerasus': 'Le laurier-cerise a des feuilles plus grandes (10 à 20 cm), très luisantes, avec de petites glandes à la base, et sent l\'amande amère. Il est toxique.'},
)

F['olea-europaea'] = dict(
  autres_noms=[],
  feuillage='Persistant', hauteur='5 à 15 m', fruits='Olives vertes puis noires', habitat='Midi, oliveraies, jardins',
  criteres=[
    'Feuilles opposées, étroites (4 à 8 cm), coriaces',
    'Vert-gris dessus, argentées dessous',
    'Tronc tortueux, souvent creusé chez les vieux arbres',
    'Olives vertes puis noires en automne',
  ],
  hiver=['Garde ses feuilles gris-vert', 'Olives mûres en hiver'],
  floraison=[5, 6], mois=[10, 11, 12, 1],
  precaution='Les olives crues sont immangeables d\'amertume : elles doivent être préparées (saumure) avant d\'être consommées.',
  usages='Olives et huile d\'olive ; bois dur et veiné.',
  confusions=['salix-alba'],
  distinguer={'salix-alba': 'Le saule blanc a des feuilles alternes, finement dentées, qui tombent en hiver, et vit au bord de l\'eau.'},
)

F['ficus-carica'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='3 à 10 m', fruits='Figues', habitat='Murs, rocailles, jardins, surtout dans le Midi',
  criteres=[
    'Grandes feuilles épaisses et rugueuses, à 3 ou 5 lobes',
    'Latex blanc quand on casse une feuille ou un rameau',
    'Figues vertes à violettes, sans fleurs visibles (elles sont cachées dans la figue)',
  ],
  hiver=['Rameaux très épais, gris et lisses', 'Bourgeon du bout vert, en cône pointu'],
  floraison=[6, 7], mois=[7, 8, 9, 10],
  precaution='Le latex et les feuilles rendent la peau sensible au soleil (brûlures) : se laver les mains après la cueillette.',
  usages='Figues comestibles fraîches ou séchées.',
  confusions=['morus-alba'],
  distinguer={'morus-alba': 'Le mûrier a des feuilles plus fines, luisantes, parfois sans lobes, et des mûres.'},
)

F['morus-alba'] = dict(
  autres_noms=[],
  feuillage='Caduc', hauteur='8 à 15 m', fruits='Mûres blanches, roses ou noires', habitat='Midi, rues, anciennes magnaneries',
  criteres=[
    'Feuilles très variables : en cœur sans lobes, ou lobées de façon irrégulière',
    'Feuilles luisantes, dentées',
    'Mûres blanches, roses ou noires, comme celles de la ronce',
    'Sève laiteuse',
  ],
  hiver=['Écorce orangée à brune', 'Sève laiteuse quand on casse un rameau'],
  floraison=[4, 5], mois=[6, 7],
  usages='Mûres comestibles et sucrées ; ses feuilles nourrissaient les vers à soie. Les mûriers de rue sont souvent des variétés sans fruits.',
  confusions=['ficus-carica'],
  distinguer={'ficus-carica': 'Le figuier a de grandes feuilles épaisses et rugueuses, toujours lobées, et des figues.'},
)

F['celtis-australis'] = dict(
  autres_noms=['Micocoulier'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Micocoules rondes, vertes puis noires', habitat='Places, rues et coteaux du Midi',
  criteres=[
    'Feuille allongée (5 à 15 cm) à longue pointe effilée, dentée',
    'Base asymétrique, trois nervures partant de la base',
    'Dessus rêche au toucher',
    'Petits fruits ronds sur une longue queue, vert puis noirs',
  ],
  hiver=['Écorce grise et lisse, comme celle du hêtre', 'Petits bourgeons plaqués'],
  floraison=[4, 5], mois=[9, 10, 11],
  usages='Micocoules comestibles et sucrées (peu de chair autour du noyau) ; arbre d\'ombrage du Midi.',
  confusions=['ulmus-minor'],
  distinguer={'ulmus-minor': 'L\'orme a une feuille plus courte, sans longue pointe effilée, et des fruits ronds et ailés au printemps.'},
)

F['arbutus-unedo'] = dict(
  autres_noms=['Arbre aux fraises'],
  feuillage='Persistant', hauteur='3 à 10 m', fruits='Arbouses rouges et granuleuses', habitat='Maquis, garrigues, littoral (jusqu\'en Bretagne)',
  criteres=[
    'Feuilles coriaces et luisantes (5 à 10 cm), finement dentées, pétiole rougeâtre',
    'Fleurs blanches en clochettes en automne',
    'Arbouses rondes, rouges et granuleuses, en même temps que les fleurs',
    'Écorce brun-rouge qui s\'exfolie',
  ],
  hiver=['Garde ses feuilles', 'Fleurs et fruits en même temps en automne et en début d\'hiver'],
  floraison=[10, 11, 12], mois=[10, 11, 12],
  usages='Arbouses comestibles bien mûres, assez fades ; confitures et liqueurs.',
  confusions=['prunus-laurocerasus'],
  distinguer={'prunus-laurocerasus': 'Le laurier-cerise a des feuilles bien plus grandes, sent l\'amande amère et porte des grappes de fruits noirs. Il est toxique.'},
)

F['sambucus-nigra'] = dict(
  autres_noms=['Sureau'],
  feuillage='Caduc', hauteur='3 à 8 m', fruits='Baies noires en ombelles pendantes', habitat='Haies, friches, abords des villages',
  criteres=[
    'Feuilles opposées composées de 5 à 7 folioles dentées, forte odeur au froissement',
    'Moelle blanche et épaisse dans les rameaux',
    'Fleurs blanc crème parfumées en larges ombelles plates (mai-juin)',
    'Baies noires luisantes en ombelles pendantes (août-septembre)',
  ],
  hiver=['Écorce couverte de petites bosses liégeuses', 'Moelle blanche', 'Bourgeons violacés, opposés'],
  floraison=[5, 6], mois=[8, 9],
  precaution='Fleurs (beignets, sirop) et baies bien mûres se consomment cuites uniquement. Crues ou vertes, ainsi que les feuilles, les tiges et les graines, elles contiennent des composés qui provoquent nausées et vomissements. Ne pas confondre avec le sureau yèble, plante herbacée toxique aux baies dressées.',
  usages='Sirop et beignets de fleurs, confitures de baies cuites.',
  confusions=['acer-negundo', 'fraxinus-excelsior'],
  distinguer={
    'acer-negundo': 'L\'érable negundo n\'a pas d\'odeur forte, ni de moelle blanche, et porte des fruits ailés.',
    'fraxinus-excelsior': 'Le frêne a 9 à 13 folioles, des bourgeons noirs et des fruits ailés.',
  },
)

F['ailanthus-altissima'] = dict(
  autres_noms=['Faux vernis du Japon', 'Arbre du ciel'],
  feuillage='Caduc', hauteur='15 à 25 m', fruits='Grappes de fruits ailés torsadés', habitat='Friches, voies ferrées, villes',
  criteres=[
    'Très longues feuilles (40 à 90 cm) composées de 13 à 25 folioles',
    'Une ou deux dents à la base de chaque foliole, sinon bord lisse',
    'Odeur désagréable au froissement',
    'Grosses grappes de fruits ailés torsadés, beige rosé',
  ],
  hiver=['Rameaux très épais', 'Grandes cicatrices de feuilles en cœur', 'Grappes de fruits ailés restées l\'hiver'],
  floraison=[6, 7], mois=[9, 10, 11, 12],
  usages='Espèce envahissante réglementée dans l\'Union européenne : ne pas la planter. Sa sève peut irriter la peau.',
  confusions=['juglans-regia'],
  distinguer={'juglans-regia': 'Le noyer a 5 à 9 folioles sans dents à la base, sent bon la noix et porte des noix.'},
)

F['magnolia-grandiflora'] = dict(
  autres_noms=['Laurier-tulipier'],
  feuillage='Persistant', hauteur='10 à 25 m', fruits='Cônes rouges à graines rouges', habitat='Parcs et jardins',
  criteres=[
    'Très grandes feuilles (15 à 25 cm), coriaces, luisantes dessus',
    'Dessous des feuilles roux et feutré',
    'Très grandes fleurs blanches parfumées en été',
    'Fruits en cônes d\'où sortent des graines rouges',
  ],
  hiver=['Garde ses feuilles'],
  floraison=[6, 7, 8], mois=[9, 10],
  usages='Arbre d\'ornement venu du sud-est des États-Unis.',
  confusions=['prunus-laurocerasus'],
  distinguer={'prunus-laurocerasus': 'Le laurier-cerise a des feuilles vertes dessous, sent l\'amande amère et porte des grappes de fleurs et de fruits noirs.'},
)

F['liriodendron-tulipifera'] = dict(
  autres_noms=['Tulipier'],
  feuillage='Caduc', hauteur='25 à 35 m', fruits='Cônes dressés de fruits ailés', habitat='Parcs, grands jardins',
  criteres=[
    'Feuille à quatre lobes, au sommet coupé net comme aux ciseaux',
    'Longue queue de feuille',
    'Fleurs en forme de tulipe, vert-jaune et orange, en juin',
    'Jaune d\'or en automne',
  ],
  hiver=['Cônes dressés de fruits ailés, comme des tulipes sèches', 'Bourgeons aplatis en bec de canard'],
  floraison=[5, 6], mois=[9, 10],
  usages='Arbre d\'ornement d\'Amérique du Nord.',
  confusions=['platanus-hispanica'],
  distinguer={'platanus-hispanica': 'Le platane a des feuilles à 3 ou 5 lobes pointus, une écorce en puzzle et des fruits en boules.'},
)

F['liquidambar-styraciflua'] = dict(
  autres_noms=['Liquidambar'],
  feuillage='Caduc', hauteur='20 à 30 m', fruits='Boules épineuses pendantes', habitat='Parcs, rues',
  criteres=[
    'Feuille en étoile à 5 à 7 lobes pointus, brillante, finement dentée',
    'Feuilles alternes (celles des érables sont opposées)',
    'Couleurs d\'automne flamboyantes, du jaune au pourpre',
    'Odeur résineuse au froissement',
  ],
  hiver=['Boules épineuses pendantes restées sur l\'arbre', 'Rameaux souvent bordés d\'ailes de liège'],
  floraison=[4, 5], mois=[9, 10, 11],
  usages='Arbre d\'ornement d\'Amérique du Nord, planté pour ses couleurs d\'automne.',
  confusions=['acer-platanoides', 'platanus-hispanica'],
  distinguer={
    'acer-platanoides': 'L\'érable plane a des feuilles opposées, un latex blanc et des fruits à deux ailes.',
    'platanus-hispanica': 'Le platane a des feuilles mates, une écorce en puzzle et des boules non épineuses.',
  },
)

F['paulownia-tomentosa'] = dict(
  autres_noms=['Arbre impérial'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Capsules ovoïdes pointues en grappes', habitat='Parcs, villes, friches',
  criteres=[
    'Très grandes feuilles opposées en cœur (15 à 40 cm), veloutées',
    'Fleurs mauves parfumées en grandes grappes dressées, avant les feuilles (avril-mai)',
    'Capsules ovoïdes pointues en grappes',
  ],
  hiver=['Boutons floraux bruns et veloutés déjà formés', 'Rameaux creux', 'Capsules restées sur l\'arbre'],
  floraison=[4, 5], mois=[9, 10],
  usages='Arbre d\'ornement venu de Chine, à croissance très rapide.',
  confusions=['catalpa-bignonioides'],
  distinguer={'catalpa-bignonioides': 'Le catalpa a des feuilles souvent par trois, une odeur désagréable, des fleurs blanches en été et de très longs fruits en haricot.'},
)

F['catalpa-bignonioides'] = dict(
  autres_noms=['Arbre aux haricots'],
  feuillage='Caduc', hauteur='10 à 15 m', fruits='Très longs fruits en haricot pendants', habitat='Parcs, places, cours',
  criteres=[
    'Très grandes feuilles en cœur (10 à 25 cm), opposées ou par trois',
    'Odeur désagréable au froissement',
    'Fleurs blanches tachées de jaune et de pourpre en été',
    'Fruits très longs (20 à 40 cm), fins, pendants comme des haricots',
  ],
  hiver=['Longs fruits en haricot restés sur l\'arbre', 'Cicatrices de feuilles rondes, souvent par trois'],
  floraison=[6, 7], mois=[9, 10],
  usages='Arbre d\'ornement d\'Amérique du Nord. Fruits et graines ne se mangent pas.',
  confusions=['paulownia-tomentosa'],
  distinguer={'paulownia-tomentosa': 'Le paulownia a des feuilles veloutées par deux, des fleurs mauves au printemps et des capsules ovoïdes.'},
)
