# Fiches de Sylve, lot 1 : conifères et ginkgo.
# Chaque fiche : nom, latin, autres noms, statut, précaution, toxicité, usages, critères (avec feuilles),
# hiver (critères sans feuilles), feuillage, hauteur, fruits, habitat (milieu), floraison et mois des fruits,
# confusions et ce qui les distingue. Les sources sont ajoutées à la vérification (scripts/sources.py).

F = {}

F['pinus-sylvestris'] = dict(
  autres_noms=[],
  feuillage='Persistant', hauteur='20 à 40 m', fruits='Cônes de 3 à 7 cm, mûrs en 2 ans', habitat='Plaines et montagnes, sols pauvres',
  criteres=[
    'Aiguilles par deux, courtes (3 à 7 cm), bleu-vert, souvent vrillées',
    'Écorce orange saumon et fine en haut du tronc, brun-gris et crevassée en bas',
    'Petits cônes ternes, pointés vers le bas',
    'Cime irrégulière, étalée chez les vieux arbres',
  ],
  hiver=['Garde ses aiguilles bleu-vert', 'L\'écorce orangée du haut du tronc se voit de loin'],
  floraison=[5, 6], mois=[11, 12, 1, 2, 3],
  usages='Bois de charpente et de menuiserie. Les bourgeons servent traditionnellement en sirop.',
  confusions=['pinus-nigra', 'pinus-halepensis'],
  distinguer={
    'pinus-nigra': 'Le pin noir a des aiguilles deux fois plus longues, vert sombre et raides, et une écorce gris foncé, jamais orangée.',
    'pinus-halepensis': 'Le pin d\'Alep a des aiguilles plus longues, fines et vert clair, des cônes luisants sur une queue recourbée, et vit dans le Midi.',
  },
)

F['pinus-pinaster'] = dict(
  autres_noms=['Pin des Landes'],
  feuillage='Persistant', hauteur='20 à 35 m', fruits='Grands cônes luisants de 8 à 22 cm', habitat='Landes, littoral atlantique, sols sableux',
  criteres=[
    'Aiguilles par deux, très longues (10 à 25 cm), épaisses, raides et piquantes',
    'Grands cônes coniques, brun luisant, souvent groupés, qui restent longtemps sur l\'arbre',
    'Écorce épaisse, brun-rouge, profondément crevassée en plaques',
  ],
  hiver=['Garde ses aiguilles', 'Grands cônes luisants sur l\'arbre et au sol'],
  floraison=[4, 5], mois=[9, 10, 11],
  usages='Bois, papeterie ; autrefois gemmé pour sa résine (térébenthine).',
  confusions=['pinus-nigra', 'pinus-pinea'],
  distinguer={
    'pinus-nigra': 'Le pin noir a des aiguilles plus courtes (8 à 16 cm) et des cônes bien plus petits (5 à 8 cm).',
    'pinus-pinea': 'Le pin parasol a une cime plate en parasol et des cônes ronds et lourds, pas allongés.',
  },
)

F['pinus-nigra'] = dict(
  autres_noms=['Pin d\'Autriche', 'Pin laricio'],
  feuillage='Persistant', hauteur='20 à 40 m', fruits='Cônes ovoïdes de 5 à 8 cm', habitat='Reboisements, montagnes calcaires, Corse',
  criteres=[
    'Aiguilles par deux, 8 à 16 cm, raides, vert sombre',
    'Écorce gris foncé à noirâtre, en plaques',
    'Cônes ovoïdes, brun-jaune luisant, sans queue, à l\'horizontale',
    'Cime dense et sombre, conique puis aplatie',
  ],
  hiver=['Garde ses aiguilles vert sombre', 'Écorce presque noire'],
  floraison=[5, 6], mois=[10, 11],
  usages='Reboisement des sols pauvres et calcaires ; bois de charpente.',
  confusions=['pinus-sylvestris', 'pinus-pinaster'],
  distinguer={
    'pinus-sylvestris': 'Le pin sylvestre a des aiguilles courtes et bleutées et une écorce orangée en haut du tronc.',
    'pinus-pinaster': 'Le pin maritime a des aiguilles encore plus longues et de très grands cônes luisants.',
  },
)

F['pinus-pinea'] = dict(
  autres_noms=['Pin pignon'],
  feuillage='Persistant', hauteur='15 à 25 m', fruits='Cônes ronds et lourds, pignons', habitat='Littoral méditerranéen, sols sableux',
  criteres=[
    'Cime plate et étalée en parasol, très reconnaissable',
    'Aiguilles par deux, 10 à 20 cm, vert clair',
    'Cônes globuleux et lourds (8 à 15 cm), brun-rouge luisant, mûrs en trois ans',
    'Écorce brun-rouge en larges plaques',
  ],
  hiver=['Garde ses aiguilles et sa cime en parasol'],
  floraison=[5, 6], mois=[9, 10, 11, 12],
  usages='Les pignons, amandes enfermées dans une coque dure, se mangent crus ou grillés.',
  confusions=['pinus-halepensis', 'pinus-pinaster'],
  distinguer={
    'pinus-halepensis': 'Le pin d\'Alep a des aiguilles fines, une cime irrégulière et des cônes allongés sur une queue recourbée.',
    'pinus-pinaster': 'Le pin maritime a une cime haute et des cônes allongés et pointus.',
  },
)

F['pinus-halepensis'] = dict(
  autres_noms=[],
  feuillage='Persistant', hauteur='10 à 20 m', fruits='Cônes de 6 à 12 cm sur une queue recourbée', habitat='Garrigues et collines calcaires du Midi',
  criteres=[
    'Aiguilles par deux, fines et souples (6 à 12 cm), vert clair',
    'Cônes brun-rouge luisants, sur une queue recourbée vers l\'arrière, qui restent des années',
    'Écorce gris argenté et lisse, puis brun-rouge crevassée',
    'Tronc souvent tortueux, cime claire et irrégulière',
  ],
  hiver=['Garde ses aiguilles vert clair'],
  floraison=[3, 4, 5], mois=[9, 10, 11],
  usages='Bois de chauffage ; résine autrefois utilisée pour le vin grec (retsina).',
  confusions=['pinus-pinea', 'pinus-pinaster'],
  distinguer={
    'pinus-pinea': 'Le pin parasol a une cime en parasol régulière et de gros cônes ronds.',
    'pinus-pinaster': 'Le pin maritime a des aiguilles épaisses, raides et bien plus longues.',
  },
)

F['pinus-cembra'] = dict(
  autres_noms=['Arolle', 'Pin arolle'],
  feuillage='Persistant', hauteur='10 à 25 m', fruits='Cônes violacés qui tombent entiers', habitat='Haute montagne (Alpes, 1 500 à 2 400 m)',
  criteres=[
    'Aiguilles par cinq, raides, 5 à 9 cm, vert foncé avec des lignes blanches',
    'Jeunes rameaux couverts de poils roux',
    'Cônes ovoïdes violacés puis bruns, qui tombent entiers sans s\'ouvrir',
    'Graines sans aile, dispersées par le cassenoix',
  ],
  hiver=['Garde ses aiguilles', 'Rameaux à poils roux'],
  floraison=[6, 7], mois=[9, 10],
  precaution='Arbre de haute montagne : la cueillette peut être interdite dans les parcs nationaux et les réserves.',
  usages='Graines (pignons d\'arolle) comestibles ; bois parfumé recherché en menuiserie.',
  confusions=['pinus-sylvestris', 'larix-decidua'],
  distinguer={
    'pinus-sylvestris': 'Le pin sylvestre a des aiguilles par deux, courtes et bleutées.',
    'larix-decidua': 'Le mélèze, qui pousse avec lui, a des aiguilles souples en rosettes qui tombent en hiver.',
  },
)

F['picea-abies'] = dict(
  autres_noms=['Sapin rouge', 'Sapin de Noël'],
  feuillage='Persistant', hauteur='30 à 50 m', fruits='Cônes pendants de 10 à 15 cm, tombant entiers', habitat='Montagnes, plantations',
  criteres=[
    'Aiguilles isolées, piquantes, à section carrée (elles roulent entre les doigts)',
    'Aiguilles posées sur de petits coussinets : le rameau dénudé reste rugueux',
    'Cônes pendants, cylindriques, qui tombent entiers',
    'Silhouette conique, branches retombantes en rideau ; écorce brun-rouge en petites écailles',
  ],
  hiver=['Garde ses aiguilles', 'Cônes entiers au pied de l\'arbre'],
  floraison=[5, 6], mois=[9, 10],
  usages='Bois de construction, papier, sapin de Noël ; bourgeons traditionnellement en sirop.',
  confusions=['abies-alba', 'pseudotsuga-menziesii'],
  distinguer={
    'abies-alba': 'Le sapin a des aiguilles plates, souples, avec deux bandes blanches dessous, et ses cônes dressés se défont sur l\'arbre : on n\'en trouve jamais d\'entiers au sol.',
    'pseudotsuga-menziesii': 'Le douglas a des aiguilles plates et souples à odeur fruitée, et des cônes à bractées en trois pointes.',
  },
)

F['abies-alba'] = dict(
  autres_noms=['Sapin blanc', 'Sapin des Vosges'],
  feuillage='Persistant', hauteur='30 à 50 m', fruits='Cônes dressés qui se défont sur l\'arbre', habitat='Montagnes (Vosges, Jura, Alpes, Pyrénées, Massif central)',
  criteres=[
    'Aiguilles plates et souples (2 à 3 cm), bout échancré, deux bandes blanches dessous',
    'Aiguilles disposées en peigne sur deux rangs',
    'Cônes dressés sur les branches du haut, qui se défont sur l\'arbre',
    'Écorce gris argenté, lisse puis en plaques ; cime aplatie « en nid de cigogne » chez les vieux',
  ],
  hiver=['Garde ses aiguilles', 'Au sol : écailles de cônes, jamais de cône entier'],
  floraison=[5, 6], mois=[9, 10],
  usages='Bois blanc de charpente et de menuiserie ; sapin de Noël.',
  confusions=['picea-abies', 'taxus-baccata', 'pseudotsuga-menziesii'],
  distinguer={
    'picea-abies': 'L\'épicéa a des aiguilles piquantes à section carrée et des cônes pendants qui tombent entiers.',
    'taxus-baccata': 'L\'if n\'a pas de bandes blanches sous les aiguilles, pas de cônes mais des « baies » rouges ; il est mortel.',
    'pseudotsuga-menziesii': 'Le douglas sent l\'agrume au froissement et ses cônes pendants ont des bractées en trois pointes.',
  },
)

F['pseudotsuga-menziesii'] = dict(
  autres_noms=['Sapin de Douglas'],
  feuillage='Persistant', hauteur='40 à 60 m', fruits='Cônes pendants à bractées en trois pointes', habitat='Plantations (Morvan, Limousin, Massif central)',
  criteres=[
    'Aiguilles plates et souples (2 à 3,5 cm), bout arrondi, odeur d\'agrume au froissement',
    'Cônes pendants de 5 à 10 cm, avec des bractées en trois pointes qui dépassent des écailles',
    'Bourgeons pointus, brun clair, non résineux',
    'Écorce lisse à poches de résine chez les jeunes, épaisse et liégeuse chez les vieux',
  ],
  hiver=['Garde ses aiguilles', 'Cônes « à queues de souris » au sol'],
  floraison=[4, 5], mois=[9, 10],
  usages='Arbre d\'Amérique du Nord, très planté pour son bois de construction.',
  confusions=['abies-alba', 'picea-abies'],
  distinguer={
    'abies-alba': 'Le sapin a des cônes dressés qui se défont sur l\'arbre et des aiguilles sans odeur d\'agrume.',
    'picea-abies': 'L\'épicéa a des aiguilles piquantes à section carrée et des cônes sans bractées visibles.',
  },
)

F['larix-decidua'] = dict(
  autres_noms=['Mélèze'],
  feuillage='Caduc (conifère)', hauteur='25 à 40 m', fruits='Petits cônes dressés de 2 à 4 cm', habitat='Alpes, plantations',
  criteres=[
    'Aiguilles souples, vert tendre, en rosettes de 20 à 40 sur de courts rameaux',
    'Aiguilles jaune d\'or en automne, puis elles tombent',
    'Petits cônes ovoïdes dressés, qui restent des années sur les branches',
    'Écorce rougeâtre, profondément crevassée',
  ],
  hiver=[
    'Sans aiguilles : on dirait un conifère mort',
    'Rameaux hérissés de petits moignons (les rameaux courts)',
    'Petits cônes ovoïdes restés sur les branches',
  ],
  floraison=[3, 4, 5], mois=[9, 10],
  usages='Bois imputrescible, recherché pour les bardeaux, les chalets et les terrasses.',
  confusions=['cedrus-atlantica', 'pinus-cembra'],
  distinguer={
    'cedrus-atlantica': 'Le cèdre a aussi des aiguilles en rosettes, mais raides, piquantes et persistantes.',
    'pinus-cembra': 'L\'arolle a des aiguilles raides groupées par cinq dans une gaine, persistantes.',
  },
)

F['cedrus-atlantica'] = dict(
  autres_noms=['Cèdre bleu'],
  feuillage='Persistant', hauteur='30 à 40 m', fruits='Cônes en tonnelet dressés, qui se défont sur l\'arbre', habitat='Parcs, reboisements du Midi (Ventoux, Luberon)',
  criteres=[
    'Aiguilles raides de 1,5 à 3 cm, souvent bleutées, en rosettes sur de courts rameaux',
    'Branches montantes ; pousse du sommet légèrement penchée',
    'Cônes dressés en tonnelet (5 à 8 cm), qui se défont sur l\'arbre',
  ],
  hiver=['Garde ses aiguilles', 'Fleurit en automne : petits chatons dressés en octobre'],
  floraison=[9, 10], mois=[9, 10, 11],
  usages='Originaire d\'Afrique du Nord ; planté en forêt méditerranéenne et dans les parcs.',
  confusions=['cedrus-libani', 'larix-decidua'],
  distinguer={
    'cedrus-libani': 'Le cèdre du Liban a de grandes branches étalées en plateaux horizontaux et une cime aplatie.',
    'larix-decidua': 'Le mélèze a des aiguilles souples qui tombent en hiver.',
  },
)

F['cedrus-libani'] = dict(
  autres_noms=[],
  feuillage='Persistant', hauteur='25 à 40 m', fruits='Cônes en tonnelet de 8 à 12 cm', habitat='Parcs et jardins de châteaux',
  criteres=[
    'Grandes branches étalées en plateaux horizontaux étagés',
    'Cime aplatie chez les vieux arbres',
    'Aiguilles vert foncé de 2 à 3,5 cm en rosettes',
    'Cônes dressés en tonnelet, qui se défont sur l\'arbre',
  ],
  hiver=['Garde ses aiguilles et sa silhouette en étages'],
  floraison=[9, 10, 11], mois=[9, 10, 11],
  usages='Arbre d\'ornement des grands parcs depuis le XVIIIᵉ siècle.',
  confusions=['cedrus-atlantica'],
  distinguer={'cedrus-atlantica': 'Le cèdre de l\'Atlas a des branches montantes et des aiguilles plus courtes, souvent bleutées.'},
)

F['taxus-baccata'] = dict(
  autres_noms=['If'],
  feuillage='Persistant', hauteur='10 à 20 m', fruits='Graine dans une coupe rouge charnue (arille)', habitat='Haies, parcs, cimetières, sous-bois',
  criteres=[
    'Aiguilles plates et souples (1 à 3 cm), vert sombre luisant dessus, plus claires dessous, sans bandes blanches nettes',
    'Pas de cônes : graine dans une petite coupe rouge et charnue, sur les pieds femelles',
    'Écorce brun-rouge, fine, qui s\'exfolie en plaques',
    'Souvent taillé en haies ou en formes ; croissance très lente',
  ],
  hiver=['Garde ses aiguilles vert sombre', '« Baies » rouges encore présentes en début d\'hiver'],
  floraison=[2, 3, 4], mois=[8, 9, 10],
  toxicite='Feuilles, rameaux, écorce et graines contiennent des taxines, toxiques pour le cœur : quelques dizaines de grammes de feuilles peuvent tuer un adulte, et les intoxications d\'animaux (chevaux, bovins) sont fréquentes. Seule la chair rouge de la coupe n\'est pas toxique, mais la graine qu\'elle contient l\'est : ne rien goûter. Urgence : appeler le 15 ou un centre antipoison.',
  usages='Haies et topiaires ; bois très dur autrefois utilisé pour les arcs.',
  confusions=['abies-alba', 'pseudotsuga-menziesii'],
  distinguer={
    'abies-alba': 'Le sapin a deux bandes blanches nettes sous les aiguilles et porte des cônes.',
    'pseudotsuga-menziesii': 'Le douglas sent l\'agrume au froissement et porte des cônes pendants.',
  },
)

F['cupressus-sempervirens'] = dict(
  autres_noms=['Cyprès d\'Italie', 'Cyprès commun'],
  feuillage='Persistant', hauteur='20 à 30 m', fruits='Cônes ronds de 2 à 4 cm', habitat='Midi, cimetières, haies brise-vent',
  criteres=[
    'Minuscules écailles plaquées sur des rameaux fins orientés dans tous les sens',
    'Silhouette en colonne étroite (forme la plus plantée)',
    'Cônes ronds, gris-brun, aux écailles en bouclier',
  ],
  hiver=['Garde son feuillage en écailles'],
  floraison=[2, 3, 4], mois=[9, 10, 11],
  usages='Brise-vent et arbre ornemental méditerranéen ; bois imputrescible.',
  confusions=['thuja-plicata', 'sequoiadendron-giganteum'],
  distinguer={
    'thuja-plicata': 'Le thuya a des rameaux aplatis en éventails, une odeur fruitée et de petits cônes en urne.',
    'sequoiadendron-giganteum': 'Le séquoia géant a des écailles pointues, un tronc énorme à écorce rousse et spongieuse.',
  },
)

F['thuja-plicata'] = dict(
  autres_noms=['Thuya'],
  feuillage='Persistant', hauteur='20 à 40 m', fruits='Petits cônes en urne de 1 à 1,5 cm', habitat='Haies, parcs, reboisements',
  criteres=[
    'Rameaux aplatis en éventails horizontaux, couverts d\'écailles luisantes',
    'Marques blanchâtres en forme de X sous les rameaux',
    'Odeur fruitée (ananas) au froissement',
    'Petits cônes dressés en forme d\'urne ; écorce rouge-brun fibreuse en lanières',
  ],
  hiver=['Garde son feuillage en écailles'],
  floraison=[3, 4], mois=[8, 9, 10],
  toxicite='Le feuillage contient de la thuyone, toxique pour le système nerveux : ne pas le consommer ni en faire des infusions. Le contact répété peut irriter la peau.',
  usages='Haies ; bois léger et imputrescible (bardeaux).',
  confusions=['cupressus-sempervirens'],
  distinguer={'cupressus-sempervirens': 'Le cyprès a des rameaux fins partant dans tous les sens, sans odeur fruitée, et des cônes ronds.'},
)

F['sequoiadendron-giganteum'] = dict(
  autres_noms=['Wellingtonia'],
  feuillage='Persistant', hauteur='30 à 50 m en France', fruits='Cônes ovoïdes de 5 à 8 cm', habitat='Parcs, châteaux, arboretums',
  criteres=[
    'Écailles pointues et piquantes, bleu-vert, sur des rameaux ronds pendants',
    'Tronc énorme à la base très évasée',
    'Écorce rousse, fibreuse, épaisse et spongieuse : on peut y enfoncer le poing',
    'Cônes ovoïdes aux écailles en losange',
  ],
  hiver=['Garde son feuillage', 'Écorce rousse très visible'],
  floraison=[2, 3, 4], mois=[8, 9],
  usages='Originaire de Californie ; planté comme arbre spectaculaire depuis le XIXᵉ siècle.',
  confusions=['cupressus-sempervirens', 'thuja-plicata'],
  distinguer={
    'cupressus-sempervirens': 'Le cyprès a des écailles plaquées, non piquantes, et une écorce fine.',
    'thuja-plicata': 'Le thuya a des rameaux aplatis en éventails et une odeur fruitée.',
  },
)

F['ginkgo-biloba'] = dict(
  autres_noms=['Arbre aux quarante écus'],
  feuillage='Caduc', hauteur='15 à 30 m', fruits='Graines jaunes charnues (pieds femelles)', habitat='Parcs, rues, jardins',
  criteres=[
    'Feuilles en éventail, souvent en deux lobes, aux nervures en fourche',
    'Feuilles en bouquets sur de courts rameaux en moignons',
    'Jaune d\'or vif en automne ; tombent toutes en quelques jours',
    'Graines jaunes charnues à odeur de beurre rance sur les pieds femelles',
  ],
  hiver=['Rameaux hérissés de courts moignons, bourgeons en dôme au bout', 'Écorce grise, crevassée chez les vieux'],
  floraison=[4, 5], mois=[9, 10, 11],
  toxicite='La pulpe des graines irrite la peau (ne pas la ramasser à mains nues). L\'amande, mangée cuite et en petite quantité en Asie, contient de la ginkgotoxine : crue ou en quantité, elle peut provoquer des convulsions, surtout chez l\'enfant.',
  usages='Arbre « fossile vivant » venu de Chine, très résistant en ville.',
  confusions=[],
  distinguer={},
)
