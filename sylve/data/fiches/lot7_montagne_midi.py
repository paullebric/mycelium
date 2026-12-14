# Fiches de Sylve, lot 7 : arbres de montagne et de plantation, arbres méditerranéens.

F = {}

F['pinus-uncinata'] = dict(
  autres_noms=['Pin de montagne'],
  feuillage='Persistant', hauteur='10 à 20 m', fruits='Cônes de 4 à 6 cm aux écailles recourbées en crochet', habitat='Haute montagne (1 500 à 2 400 m), Pyrénées et Alpes',
  criteres=[
    'Aiguilles par deux, courtes (3 à 6 cm), vert sombre, serrées',
    'Cônes asymétriques aux écailles terminées en crochet',
    'Écorce grise, en petites plaques, jamais orangée',
    'Arbre de la limite des forêts',
  ],
  hiver=['Garde ses aiguilles'],
  floraison=[6, 7], mois=[9, 10],
  usages='Protège les pentes contre les avalanches et l\'érosion.',
  confusions=['pinus-sylvestris', 'pinus-cembra'],
  distinguer={
    'pinus-sylvestris': 'Le pin sylvestre a des aiguilles bleu-vert vrillées et une écorce orangée en haut du tronc.',
    'pinus-cembra': 'Le pin cembro a des aiguilles par cinq.',
  },
)

F['pinus-strobus'] = dict(
  autres_noms=['Pin blanc d\'Amérique'],
  feuillage='Persistant', hauteur='25 à 40 m', fruits='Longs cônes pendants (10 à 20 cm), souvent couverts de résine', habitat='Parcs, plantations forestières',
  criteres=[
    'Aiguilles par cinq, fines et très souples, bleu-vert',
    'Longs cônes pendants, étroits, un peu courbés',
    'Écorce lisse et grise sur les jeunes arbres',
    'Branches en étages réguliers',
  ],
  hiver=['Garde ses aiguilles'],
  floraison=[5, 6], mois=[9, 10],
  usages='Planté pour son bois léger et en ornement ; sensible à une rouille.',
  confusions=['pinus-cembra'],
  distinguer={
    'pinus-cembra': 'Le pin cembro a des aiguilles par cinq plus raides et des cônes courts et dressés ; il vit en haute montagne.',
  },
)

F['abies-nordmanniana'] = dict(
  autres_noms=['Sapin du Caucase'],
  feuillage='Persistant', hauteur='25 à 40 m', fruits='Grands cônes dressés qui se défont sur l\'arbre', habitat='Parcs, plantations de sapins de Noël',
  criteres=[
    'Aiguilles plates, denses, vert très foncé luisant',
    'Elles couvrent le dessus du rameau, pointées vers l\'avant',
    'Deux bandes blanches dessous',
    'Cônes dressés de 10 à 20 cm',
  ],
  hiver=['Garde ses aiguilles'],
  floraison=[5], mois=[9, 10],
  usages='Le sapin de Noël le plus vendu : il garde ses aiguilles longtemps.',
  confusions=['abies-alba', 'picea-abies'],
  distinguer={
    'abies-alba': 'Le sapin pectiné a des aiguilles moins denses, disposées en peigne de chaque côté du rameau.',
    'picea-abies': 'L\'épicéa a des aiguilles piquantes à section carrée et des cônes pendants.',
  },
)

F['abies-grandis'] = dict(
  autres_noms=['Grand sapin'],
  feuillage='Persistant', hauteur='35 à 60 m', fruits='Cônes dressés vert-jaune puis bruns', habitat='Plantations forestières, parcs',
  criteres=[
    'Aiguilles plates, de longueurs inégales (2 à 6 cm), en peigne très plat',
    'Odeur d\'orange au froissement',
    'Deux bandes blanches dessous, bout échancré',
    'Croissance très rapide ; arbre très haut',
  ],
  hiver=['Garde ses aiguilles'],
  floraison=[5], mois=[9, 10],
  usages='Planté pour la production de bois (papeterie, menuiserie).',
  confusions=['abies-alba', 'pseudotsuga-menziesii'],
  distinguer={
    'abies-alba': 'Le sapin pectiné a des aiguilles plus courtes, sans odeur d\'orange.',
    'pseudotsuga-menziesii': 'Le douglas a des cônes pendants à bractées en trois pointes.',
  },
)

F['picea-sitchensis'] = dict(
  autres_noms=[],
  feuillage='Persistant', hauteur='30 à 50 m', fruits='Cônes pendants de 6 à 10 cm, à écailles fines comme du papier', habitat='Plantations de l\'Ouest (Bretagne, Normandie), climat humide',
  criteres=[
    'Aiguilles très piquantes, aplaties',
    'Dessous bleu-blanc, dessus vert',
    'Cônes pendants courts, écailles minces et ondulées',
    'Aime les climats océaniques humides',
  ],
  hiver=['Garde ses aiguilles'],
  floraison=[5], mois=[9, 10],
  usages='Planté pour son bois léger (papeterie, caisses) ; utilisé en lutherie.',
  confusions=['picea-abies'],
  distinguer={
    'picea-abies': 'L\'épicéa commun a des aiguilles vert foncé peu piquantes et des cônes plus grands (10 à 16 cm).',
  },
)

F['larix-kaempferi'] = dict(
  autres_noms=['Mélèze du Japon'],
  feuillage='Caduc', hauteur='25 à 35 m', fruits='Petits cônes en rose, écailles recourbées vers l\'extérieur', habitat='Plantations forestières de plaine et de moyenne montagne',
  criteres=[
    'Aiguilles en rosettes, souples, bleu-vert',
    'Rameaux de l\'année rougeâtres, pruineux',
    'Petits cônes en forme de rose, écailles recourbées',
    'Perd ses aiguilles en automne après avoir jauni',
  ],
  hiver=['Rameaux rougeâtres', 'Petits cônes en rose restés sur les branches'],
  floraison=[3, 4], mois=[9, 10],
  usages='Planté pour son bois ; pousse plus vite que le mélèze d\'Europe en plaine.',
  confusions=['larix-decidua'],
  distinguer={
    'larix-decidua': 'Le mélèze d\'Europe a des rameaux jaunâtres, des aiguilles vert tendre et des cônes à écailles droites.',
  },
)

F['alnus-incana'] = dict(
  autres_noms=['Aulne de montagne'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Petits cônes noirs ligneux', habitat='Bords des torrents de montagne, Alpes et Jura',
  criteres=[
    'Feuille ovale pointue, doublement dentée',
    'Dessous gris-vert et velu',
    'Écorce gris clair, lisse',
    'Petits cônes noirs groupés',
  ],
  hiver=['Bourgeons gris velus', 'Écorce gris clair lisse ; petits cônes noirs'],
  floraison=[2, 3], mois=[9, 10],
  usages='Fixe les berges des torrents ; enrichit le sol en azote.',
  confusions=['alnus-glutinosa', 'carpinus-betulus'],
  distinguer={
    'alnus-glutinosa': 'L\'aulne glutineux a une feuille ronde au bout échancré, verte dessous, et une écorce foncée.',
    'carpinus-betulus': 'Le charme a une feuille plissée, verte dessous, et des fruits à trois ailes.',
  },
)

F['acer-opalus'] = dict(
  autres_noms=['Érable d\'Italie', 'Érable à feuilles d\'aubier'],
  feuillage='Caduc', hauteur='10 à 15 m', fruits='Fruits à deux ailes presque parallèles', habitat='Montagnes calcaires du Sud (Préalpes, Pyrénées, Jura)',
  criteres=[
    'Feuilles opposées, larges, à 3 à 5 lobes peu profonds et obtus',
    'Dessous un peu velu, gris-vert',
    'Fleurs jaunes pendantes avant les feuilles',
    'Écorce gris-rose qui s\'écaille en plaques',
  ],
  hiver=['Bourgeons bruns pointus, glabres, opposés', 'Écorce qui s\'écaille'],
  floraison=[3, 4], mois=[9, 10],
  usages='Arbre des forêts de montagne calcaires ; beau feuillage jaune-orange en automne.',
  confusions=['acer-campestre', 'acer-pseudoplatanus'],
  distinguer={
    'acer-campestre': 'L\'érable champêtre a une feuille plus petite à 5 lobes bien découpés, et du latex dans le pétiole.',
    'acer-pseudoplatanus': 'Le sycomore a une feuille plus grande, à lobes grossièrement dentés.',
  },
)

F['sorbus-latifolia'] = dict(
  autres_noms=['Alisier à larges feuilles'],
  feuillage='Caduc', hauteur='10 à 20 m', fruits='Petites pommes brun-orangé ponctuées', habitat='Forêts de chênes, surtout en Île-de-France (Fontainebleau)',
  criteres=[
    'Feuille large, à lobes courts et triangulaires tout autour',
    'Dessous gris feutré',
    'Fleurs blanches en bouquets en mai',
    'Petits fruits brun-orangé ponctués de clair',
  ],
  hiver=['Bourgeons verts à pointe velue', 'Feuilles mortes lobées à dessous gris au pied'],
  floraison=[5], mois=[9, 10],
  usages='Espèce issue d\'un croisement entre alisier blanc et alisier torminal ; protégée dans certaines régions.',
  confusions=['sorbus-aria', 'sorbus-torminalis'],
  distinguer={
    'sorbus-aria': 'L\'alisier blanc a une feuille sans lobes, au dessous blanc.',
    'sorbus-torminalis': 'L\'alisier torminal a des lobes profonds et pointus et un dessous vert.',
  },
)

F['sorbus-intermedia'] = dict(
  autres_noms=['Alisier de Scandinavie', 'Sorbier de Suède'],
  feuillage='Caduc', hauteur='10 à 15 m', fruits='Fruits rouge orangé en bouquets', habitat='Rues, parkings, parcs (planté)',
  criteres=[
    'Feuille ovale, lobée surtout vers la base, dentée vers le haut',
    'Dessous gris-jaune feutré',
    'Fleurs blanches en bouquets en mai',
    'Fruits rouge orangé, ovales',
  ],
  hiver=['Bourgeons verts à pointe velue', 'Feuilles mortes à dessous gris au pied'],
  floraison=[5], mois=[9, 10],
  usages='Arbre de rue très résistant à la pollution et au vent.',
  confusions=['sorbus-aria', 'sorbus-latifolia'],
  distinguer={
    'sorbus-aria': 'L\'alisier blanc a une feuille sans lobes, au dessous blanc pur.',
    'sorbus-latifolia': 'L\'alisier de Fontainebleau a des lobes courts tout autour et des fruits brun-orangé.',
  },
)

F['juniperus-oxycedrus'] = dict(
  autres_noms=['Cade', 'Genévrier oxycèdre'],
  feuillage='Persistant', hauteur='2 à 8 m', fruits='Baies rouge-brun luisantes (8 à 12 mm)', habitat='Garrigues, maquis, coteaux secs du Midi',
  criteres=[
    'Aiguilles piquantes, groupées par trois',
    'Deux bandes blanches sur le dessus de l\'aiguille',
    'Baies rouge-brun à maturité, en deux ans',
    'Arbuste ou petit arbre touffu',
  ],
  hiver=['Garde ses aiguilles'],
  floraison=[3, 4], mois=[9, 10, 11],
  precaution='Les baies ne se mangent pas, contrairement à celles du genévrier commun. L\'huile de cade est réservée à l\'usage externe.',
  usages='Le bois distillé donne l\'huile de cade, utilisée en savonnerie.',
  confusions=['juniperus-thurifera', 'taxus-baccata'],
  distinguer={
    'juniperus-thurifera': 'Le genévrier thurifère a des écailles plaquées et des baies bleu-noir.',
    'taxus-baccata': 'L\'if a des aiguilles plates et souples, isolées, et des baies rouges en coupe.',
  },
)

F['juniperus-thurifera'] = dict(
  autres_noms=['Genévrier porte-encens'],
  feuillage='Persistant', hauteur='6 à 15 m', fruits='Petites baies bleu-noir pruineuses', habitat='Montagnes sèches des Alpes du Sud, Pyrénées, Corse',
  criteres=[
    'Rameaux ronds couverts de petites écailles plaquées',
    'Baies bleu-noir couvertes de pruine',
    'Tronc épais, tortueux, à écorce fibreuse',
    'Arbre très ancien, souvent isolé sur des pentes sèches',
  ],
  hiver=['Garde son feuillage'],
  floraison=[3, 4], mois=[10, 11],
  usages='Arbre rare et protégé ; bois parfumé, autrefois brûlé comme encens.',
  confusions=['cupressus-sempervirens', 'juniperus-oxycedrus'],
  distinguer={
    'cupressus-sempervirens': 'Le cyprès porte de vrais cônes ronds de 2 à 4 cm, pas de baies.',
    'juniperus-oxycedrus': 'Le cade a des aiguilles piquantes par trois et des baies rouge-brun.',
  },
)

F['cupressus-arizonica'] = dict(
  autres_noms=['Cyprès bleu'],
  feuillage='Persistant', hauteur='10 à 20 m', fruits='Cônes ronds de 2 à 3 cm, gris-brun', habitat='Haies, parcs, reboisements du Midi',
  criteres=[
    'Petites écailles bleu-gris sur des rameaux ronds',
    'Odeur de résine au froissement',
    'Cônes ronds à écailles bosselées',
    'Écorce rouge qui s\'écaille en lamelles',
  ],
  hiver=['Garde son feuillage bleu-gris'],
  floraison=[2, 3], mois=[9, 10],
  usages='Haies et brise-vent résistant à la sécheresse.',
  confusions=['cupressus-sempervirens', 'cupressus-x-leylandii'],
  distinguer={
    'cupressus-sempervirens': 'Le cyprès de Provence est vert foncé, en colonne étroite.',
    'cupressus-x-leylandii': 'Le cyprès de Leyland a des rameaux aplatis en plans, vert sombre.',
  },
)

F['pistacia-terebinthus'] = dict(
  autres_noms=['Térébinthe', 'Pudis'],
  feuillage='Caduc', hauteur='3 à 8 m', fruits='Petits fruits ronds rouges puis bruns, en grappes', habitat='Garrigues, coteaux calcaires du Midi',
  criteres=[
    'Feuille composée de 5 à 11 folioles à bord lisse, luisantes',
    'Odeur forte de résine (térébenthine) au froissement',
    'Petits fruits rouges puis bruns en grappes',
    'Galles en forme de cornes sur les rameaux',
  ],
  hiver=['Gros bourgeons ronds rouge-brun', 'Odeur de résine des rameaux'],
  floraison=[4, 5], mois=[8, 9, 10],
  usages='Arbuste de garrigue ; sa résine donnait la térébenthine de Chio.',
  confusions=['ceratonia-siliqua', 'juglans-regia'],
  distinguer={
    'ceratonia-siliqua': 'Le caroubier a des folioles rondes, persistantes, et de grandes gousses brunes.',
    'juglans-regia': 'Le noyer a de plus grandes folioles qui sentent la noix.',
  },
)

F['ceratonia-siliqua'] = dict(
  autres_noms=['Carouge'],
  feuillage='Persistant', hauteur='5 à 12 m', fruits='Grandes gousses brunes (10 à 30 cm), sucrées', habitat='Côte méditerranéenne, Corse (zones sans gel)',
  criteres=[
    'Feuille composée de 2 à 5 paires de folioles rondes, coriaces',
    'Folioles vert sombre luisant dessus',
    'Grandes gousses plates, brun foncé, pendantes',
    'Fleurs sur le tronc et les grosses branches',
  ],
  hiver=['Garde son feuillage ; gousses brunes'],
  floraison=[9, 10, 11], mois=[8, 9],
  usages='La pulpe des gousses (caroube) se mange et remplace le cacao ; les graines servent d\'épaississant.',
  confusions=['pistacia-terebinthus', 'gleditsia-triacanthos'],
  distinguer={
    'pistacia-terebinthus': 'Le térébinthe perd ses feuilles l\'hiver, sent la résine et porte de petits fruits rouges.',
    'gleditsia-triacanthos': 'Le févier a de petites folioles, perd ses feuilles et porte de grandes épines.',
  },
)

F['phillyrea-latifolia'] = dict(
  autres_noms=['Filaria', 'Alavert'],
  feuillage='Persistant', hauteur='3 à 8 m', fruits='Petits fruits noir-bleu', habitat='Maquis, chênaies vertes du Midi',
  criteres=[
    'Feuilles opposées, ovales, vert sombre luisant',
    'Bord souvent finement denté',
    'Petites fleurs blanc-vert parfumées au printemps',
    'Petits fruits ronds noir-bleu',
  ],
  hiver=['Garde ses feuilles opposées vert sombre'],
  floraison=[3, 4, 5], mois=[9, 10],
  usages='Arbuste du maquis, utilisé en haie champêtre dans le Midi.',
  confusions=['olea-europaea', 'quercus-ilex'],
  distinguer={
    'olea-europaea': 'L\'olivier a des feuilles étroites, argentées dessous, et des olives.',
    'quercus-ilex': 'Le chêne vert a des feuilles alternes, au dessous gris feutré, et des glands.',
  },
)

F['quercus-coccifera'] = dict(
  autres_noms=['Chêne des garrigues'],
  feuillage='Persistant', hauteur='1 à 5 m', fruits='Glands dans une cupule hérissée d\'écailles piquantes', habitat='Garrigues sèches du Midi',
  criteres=[
    'Petites feuilles (2 à 4 cm), raides, bordées d\'épines',
    'Vertes et luisantes des deux côtés',
    'Glands dans une cupule aux écailles piquantes',
    'Buisson dense, rarement un petit arbre',
  ],
  hiver=['Garde ses feuilles piquantes'],
  floraison=[4, 5], mois=[9, 10],
  usages='Plante typique de la garrigue ; une cochenille qui y vit donnait une teinture rouge (le kermès).',
  confusions=['ilex-aquifolium', 'quercus-ilex'],
  distinguer={
    'ilex-aquifolium': 'Le houx a des feuilles plus grandes (5 à 10 cm) et des baies rouges.',
    'quercus-ilex': 'Le chêne vert a un dessous gris feutré et devient un vrai arbre.',
  },
)

F['prunus-mahaleb'] = dict(
  autres_noms=['Bois de Sainte-Lucie', 'Cerisier mahaleb'],
  feuillage='Caduc', hauteur='3 à 10 m', fruits='Petites cerises noires amères', habitat='Coteaux secs, lisières, sols calcaires',
  criteres=[
    'Petite feuille presque ronde, luisante, finement crénelée',
    'Fleurs blanches parfumées en bouquets en avril-mai',
    'Petits fruits noirs amers',
    'Les rameaux sentent le foin coupé (coumarine)',
  ],
  hiver=['Petits bourgeons ronds', 'Écorce grattée à odeur de foin coupé'],
  floraison=[4, 5], mois=[7, 8],
  precaution='Fruits amers, non comestibles ; noyaux toxiques. L\'amande du noyau, préparée, est utilisée comme épice (mahaleb) au Proche-Orient.',
  usages='Bois odorant utilisé en ébénisterie et pour les pipes ; porte-greffe des cerisiers.',
  confusions=['prunus-cerasifera', 'prunus-avium'],
  distinguer={
    'prunus-cerasifera': 'Le prunier myrobolan a une feuille ovale mate et des prunes rondes.',
    'prunus-avium': 'Le merisier est un grand arbre à grandes feuilles pendantes.',
  },
)

F['acacia-dealbata'] = dict(
  autres_noms=['Mimosa des fleuristes'],
  feuillage='Persistant', hauteur='6 à 15 m', fruits='Gousses plates gris-bleu', habitat='Côte méditerranéenne (Esterel, Tanneron), littoral atlantique doux',
  criteres=[
    'Feuille deux fois divisée en très nombreuses petites folioles',
    'Feuillage gris-bleu argenté, persistant',
    'Petites boules jaunes parfumées en grappes, de janvier à mars',
    'Drageonne et forme des peuplements denses',
  ],
  hiver=['Garde son feuillage gris-bleu', 'Fleurit en plein hiver'],
  floraison=[1, 2, 3], mois=[5, 6],
  usages='Fleurs coupées et parfumerie ; invasif dans le Midi.',
  confusions=['albizia-julibrissin'],
  distinguer={
    'albizia-julibrissin': 'L\'arbre de soie perd ses feuilles l\'hiver et fleurit en pompons roses l\'été.',
  },
)

F['eucalyptus-globulus'] = dict(
  autres_noms=['Gommier bleu'],
  feuillage='Persistant', hauteur='20 à 50 m', fruits='Capsules anguleuses gris-bleu en forme de toupie', habitat='Côte méditerranéenne, Corse, littoral atlantique doux',
  criteres=[
    'Feuilles adultes longues, étroites, en faux, pendantes',
    'Jeunes feuilles rondes, bleutées, opposées',
    'Forte odeur d\'eucalyptus au froissement',
    'Écorce lisse qui se détache en longues lanières',
  ],
  hiver=['Garde ses feuilles'],
  floraison=[11, 12, 1, 2, 3], mois=[9, 10, 11],
  precaution='L\'huile essentielle avalée est toxique, surtout pour les enfants ; à n\'utiliser qu\'en inhalation et sur avis.',
  usages='Feuilles en inhalation ; arbre à croissance très rapide.',
  confusions=['salix-alba', 'laurus-nobilis'],
  distinguer={
    'salix-alba': 'Le saule blanc perd ses feuilles, dentées et argentées dessous, et ne sent rien.',
    'laurus-nobilis': 'Le laurier-sauce a des feuilles plus courtes, raides, au bord ondulé, qui sentent le laurier.',
  },
)

F['trachycarpus-fortunei'] = dict(
  autres_noms=['Palmier chanvre'],
  feuillage='Persistant', hauteur='5 à 12 m', fruits='Petits fruits bleu-noir en grappes', habitat='Jardins, parcs, villes (planté) ; naturalisé au Tessin',
  criteres=[
    'Grandes palmes en éventail, découpées en lanières raides',
    'Tronc couvert d\'une bourre de fibres brunes',
    'Fleurs jaunes en grosses grappes au printemps',
    'Le palmier le plus résistant au froid (jusqu\'à -15 °C)',
  ],
  hiver=['Garde ses palmes'],
  floraison=[4, 5], mois=[10, 11],
  usages='Palmier des jardins jusqu\'en Bretagne et en Alsace ; fibres utilisées pour des cordes et des brosses.',
  confusions=['phoenix-canariensis'],
  distinguer={
    'phoenix-canariensis': 'Le palmier des Canaries a des palmes en plume, très longues, et un tronc à cicatrices en losanges.',
  },
)

F['phoenix-canariensis'] = dict(
  autres_noms=['Dattier des Canaries'],
  feuillage='Persistant', hauteur='10 à 20 m', fruits='Petites dattes orange, non comestibles', habitat='Promenades et jardins de la Côte d\'Azur, Corse',
  criteres=[
    'Palmes en plume, très longues (4 à 6 m)',
    'Folioles basses transformées en épines dures',
    'Gros tronc marqué de cicatrices en losanges',
    'Grosses grappes de petites dattes orange',
  ],
  hiver=['Garde ses palmes'],
  floraison=[4, 5], mois=[10, 11],
  precaution='Les épines à la base des palmes sont très dures et blessent : attention en taillant.',
  usages='Palmier d\'ornement emblématique des promenades méditerranéennes ; menacé par le charançon rouge.',
  confusions=['trachycarpus-fortunei'],
  distinguer={
    'trachycarpus-fortunei': 'Le palmier de Chine a des palmes en éventail et un tronc couvert de fibres brunes.',
  },
)

F['eriobotrya-japonica'] = dict(
  autres_noms=['Bibacier', 'Loquat'],
  feuillage='Persistant', hauteur='5 à 10 m', fruits='Nèfles du Japon : fruits ovales orange, juteux', habitat='Jardins du Midi et de l\'Ouest (planté)',
  criteres=[
    'Très grandes feuilles (15 à 30 cm), raides, gaufrées',
    'Dessous roux feutré, bord denté',
    'Fleurs blanches parfumées en plein hiver',
    'Fruits orange en grappes au printemps',
  ],
  hiver=['Garde ses feuilles ; fleurit en hiver'],
  floraison=[11, 12, 1], mois=[4, 5, 6],
  precaution='Les noyaux (gros pépins bruns) sont toxiques : ne pas les croquer.',
  usages='Fruits juteux et acidulés, crus ou en confiture.',
  confusions=['magnolia-grandiflora', 'mespilus-germanica'],
  distinguer={
    'magnolia-grandiflora': 'Le magnolia a des feuilles lisses, très luisantes, à bord entier, et de grandes fleurs blanches en été.',
    'mespilus-germanica': 'Le néflier commun perd ses feuilles et donne des nèfles brunes en automne.',
  },
)

F['diospyros-kaki'] = dict(
  autres_noms=['Kaki', 'Plaqueminier du Japon'],
  feuillage='Caduc', hauteur='5 à 12 m', fruits='Kakis orange, gros comme des tomates', habitat='Jardins, vergers du Midi et de l\'Ouest',
  criteres=[
    'Grandes feuilles ovales (10 à 18 cm), entières, coriaces et luisantes',
    'Belles couleurs orange et rouges en automne',
    'Gros fruits orange qui restent sur l\'arbre nu',
    'Petites fleurs jaune pâle discrètes',
  ],
  hiver=['Kakis orange vif sur l\'arbre sans feuilles'],
  floraison=[5, 6], mois=[10, 11, 12],
  precaution='Manger les kakis bien mûrs et mous : verts, ils sont très âpres.',
  usages='Fruits sucrés quand ils sont blets ou séchés.',
  confusions=['nyssa-sylvatica'],
  distinguer={
    'nyssa-sylvatica': 'Le tupélo a des feuilles plus petites et de petits fruits bleu-noir.',
  },
)

F['punica-granatum'] = dict(
  autres_noms=['Balaustier'],
  feuillage='Caduc', hauteur='2 à 6 m', fruits='Grenades rouges couronnées', habitat='Jardins, haies du Midi',
  criteres=[
    'Petites feuilles étroites, luisantes, souvent opposées',
    'Fleurs rouge-orangé en trompette, en été',
    'Grenades rondes, rouges, couronnées de pointes',
    'Rameaux fins, un peu épineux',
  ],
  hiver=['Rameaux fins un peu épineux', 'Grenades sèches parfois restées sur l\'arbre'],
  floraison=[6, 7, 8], mois=[9, 10],
  usages='Graines juteuses (grains) crues ou en jus.',
  confusions=['lagerstroemia-indica'],
  distinguer={
    'lagerstroemia-indica': 'Le lilas des Indes a une écorce lisse qui pèle, des fleurs froissées en grappes et pas de grenades.',
  },
)
