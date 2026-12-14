# Photos des 69 arbres ajoutés en 0.7 : photo principale (dossier « feuille » des candidates, numéro, étiquette)
# et photos supplémentaires de la galerie (dossier, numéro, étiquette). Voir galerie.py.
PRINCIPALE = {
  'tilia-x-europaea': (4, 'feuille'), 'tilia-tomentosa': (2, 'feuille'), 'acer-saccharinum': (0, 'feuille'),
  'aesculus-x-carnea': (5, 'fleur'), 'populus-nigra-italica': (5, 'silhouette'), 'corylus-colurna': (0, 'fruit'),
  'alnus-cordata': (4, 'feuille'), 'morus-nigra': (3, 'fruit'), 'koelreuteria-paniculata': (1, 'feuille'),
  'albizia-julibrissin': (2, 'fleur'), 'lagerstroemia-indica': (2, 'fleur'), 'cupressus-x-leylandii': (0, 'feuille'),
  'thuja-occidentalis': (2, 'feuille'), 'chamaecyparis-lawsoniana': (1, 'feuille'), 'prunus-lusitanica': (4, 'feuille'),
  'prunus-serrulata': (1, 'fleur'), 'malus-domestica': (4, 'fleur'), 'pyrus-communis': (5, 'feuille'),
  'ostrya-carpinifolia': (5, 'fruit'), 'fraxinus-ornus': (0, 'fleur'), 'quercus-cerris': (5, 'fruit'),
  'quercus-pyrenaica': (2, 'feuille'), 'prunus-padus': (2, 'fleur'), 'prunus-serotina': (4, 'fleur'),
  'ulmus-laevis': (4, 'feuille'), 'pinus-uncinata': (2, 'fruit'), 'pinus-strobus': (4, 'feuille'),
  'abies-nordmanniana': (4, 'feuille'), 'abies-grandis': (4, 'feuille'), 'picea-sitchensis': (1, 'fruit'),
  'larix-kaempferi': (5, 'fruit'), 'alnus-incana': (5, 'feuille'), 'acer-opalus': (4, 'feuille'),
  'sorbus-latifolia': (0, 'feuille'), 'sorbus-intermedia': (0, 'feuille'), 'juniperus-oxycedrus': (3, 'fruit'),
  'juniperus-thurifera': (2, 'feuille'), 'cupressus-arizonica': (3, 'feuille'), 'pistacia-terebinthus': (0, 'fruit'),
  'ceratonia-siliqua': (0, 'fruit'), 'phillyrea-latifolia': (2, 'feuille'), 'quercus-coccifera': (2, 'fruit'),
  'prunus-mahaleb': (2, 'fruit'), 'acacia-dealbata': (4, 'fleur'), 'eucalyptus-globulus': (4, 'feuille'),
  'trachycarpus-fortunei': (3, 'feuille'), 'phoenix-canariensis': (1, 'silhouette'), 'eriobotrya-japonica': (3, 'feuille'),
  'diospyros-kaki': (5, 'fruit'), 'punica-granatum': (4, 'fruit'), 'sequoia-sempervirens': (1, 'ecorce'),
  'metasequoia-glyptostroboides': (0, 'feuille'), 'taxodium-distichum': (2, 'silhouette'), 'cryptomeria-japonica': (5, 'feuille'),
  'araucaria-araucana': (2, 'feuille'), 'cedrus-deodara': (3, 'silhouette'), 'quercus-palustris': (0, 'feuille'),
  'quercus-coccinea': (1, 'feuille'), 'pterocarya-fraxinifolia': (0, 'feuille'), 'zelkova-serrata': (1, 'feuille'),
  'ulmus-pumila': (0, 'feuille'), 'celtis-occidentalis': (4, 'feuille'), 'nyssa-sylvatica': (4, 'feuille'),
  'parrotia-persica': (3, 'feuille'), 'davidia-involucrata': (2, 'fruit'), 'cotinus-coggygria': (3, 'fleur'),
  'cornus-mas': (5, 'fruit'),
}
# photos en plus : (dossier, id, numéro, étiquette)
EN_PLUS = [
  ('feuille', 'populus-nigra-italica', 0, 'feuille'), ('feuille', 'pyrus-communis', 0, 'fleur'), ('feuille', 'ostrya-carpinifolia', 4, 'feuille'),
  ('feuille', 'quercus-cerris', 4, 'feuille'), ('feuille', 'picea-sitchensis', 0, 'feuille'), ('feuille', 'sorbus-intermedia', 5, 'fruit'),
  ('feuille', 'acacia-dealbata', 1, 'feuille'), ('feuille', 'eucalyptus-globulus', 5, 'fleur'), ('feuille', 'eriobotrya-japonica', 2, 'fruit'),
  ('feuille', 'punica-granatum', 1, 'fleur'), ('feuille', 'araucaria-araucana', 0, 'silhouette'), ('feuille', 'cedrus-deodara', 4, 'fruit'),
  ('feuille', 'celtis-occidentalis', 3, 'ecorce'), ('feuille', 'parrotia-persica', 0, 'fruit'), ('feuille', 'cornus-mas', 3, 'feuille'),
]
# photos d'hiver (dossier « hiver » des candidates)
HIVER = {
  'acer-saccharinum': 3, 'populus-x-canadensis': 0, 'populus-nigra-italica': 0, 'corylus-colurna': 0, 'alnus-cordata': 2,
  'koelreuteria-paniculata': 3, 'albizia-julibrissin': 1, 'lagerstroemia-indica': 0, 'malus-domestica': 1, 'pyrus-communis': 1,
  'ostrya-carpinifolia': 0, 'fraxinus-ornus': 1, 'quercus-cerris': 1, 'quercus-pyrenaica': 0, 'prunus-padus': 5,
  'prunus-serotina': 0, 'ulmus-laevis': 1, 'larix-kaempferi': 0, 'alnus-incana': 3, 'acer-opalus': 1, 'sorbus-latifolia': 0,
  'pistacia-terebinthus': 1, 'prunus-mahaleb': 1, 'diospyros-kaki': 4, 'punica-granatum': 0, 'taxodium-distichum': 0,
  'quercus-palustris': 0, 'quercus-coccinea': 0, 'zelkova-serrata': 0, 'ulmus-pumila': 1, 'celtis-occidentalis': 3,
  'nyssa-sylvatica': 1, 'parrotia-persica': 1, 'cotinus-coggygria': 3, 'cornus-mas': 5,
}
# photo principale prise dans un autre dossier (aucune candidate « feuille »)
PRINCIPALE_AUTRE = {'magnolia-x-soulangeana': ('fleur', 0, 'fleur')}
EN_PLUS += [
  ('fleur', 'koelreuteria-paniculata', 4, 'fleur'), ('fleur', 'eriobotrya-japonica', 4, 'fleur'), ('fleur', 'davidia-involucrata', 0, 'fleur'),
]
EN_PLUS += [
  ('fruit', 'koelreuteria-paniculata', 4, 'fruit'), ('fruit', 'malus-domestica', 0, 'fruit'), ('fruit', 'pyrus-communis', 5, 'fruit'),
  ('fruit', 'prunus-padus', 3, 'fruit'), ('fruit', 'prunus-serotina', 4, 'fruit'), ('fruit', 'ulmus-laevis', 2, 'fruit'),
  ('fruit', 'alnus-cordata', 2, 'fruit'), ('fruit', 'sorbus-latifolia', 1, 'fruit'), ('fruit', 'phillyrea-latifolia', 5, 'fruit'),
  ('fruit', 'quercus-palustris', 0, 'fruit'), ('fruit', 'quercus-coccinea', 1, 'fruit'), ('fruit', 'pterocarya-fraxinifolia', 0, 'fruit'),
  ('fruit', 'ulmus-pumila', 4, 'fruit'), ('fruit', 'celtis-occidentalis', 2, 'fruit'),
]
EN_PLUS += [
  ('ecorce', 'acer-saccharinum', 11, 'ecorce'), ('ecorce', 'corylus-colurna', 10, 'ecorce'), ('ecorce', 'quercus-cerris', 9, 'ecorce'),
  ('ecorce', 'eucalyptus-globulus', 0, 'ecorce'), ('ecorce', 'trachycarpus-fortunei', 8, 'silhouette'),
  ('ecorce', 'metasequoia-glyptostroboides', 3, 'ecorce'), ('ecorce', 'cryptomeria-japonica', 9, 'ecorce'),
  ('ecorce', 'zelkova-serrata', 4, 'ecorce'), ('ecorce', 'parrotia-persica', 11, 'ecorce'),
]
