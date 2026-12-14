# Galerie de photos de Sylve et photo montrée sur la carte selon la clé.
# Étiquettes : feuille, fruit, ecorce, fleur, silhouette, hiver.
# - BASE : ce que montre la photo principale actuelle (<id>.jpg) ;
# - la photo d'hiver (<id>--hiver) existe pour les arbres caducs (étiquette « hiver ») ;
# - NOUVELLES : photos ajoutées (dossier de candidates, numéro, étiquette) → <id>--<étiquette> ;
# - CARTE : (clé avec feuilles, clé d'hiver) = étiquette de la photo qui répond à la dernière question.
#   Si la photo voulue manque, on prend la plus proche (REPLI).

BASE = {
  'pinus-sylvestris': 'feuille', 'pinus-pinaster': 'fruit', 'pinus-nigra': 'silhouette', 'pinus-pinea': 'silhouette',
  'pinus-halepensis': 'silhouette', 'pinus-cembra': 'feuille', 'picea-abies': 'feuille', 'abies-alba': 'feuille',
  'pseudotsuga-menziesii': 'fruit', 'larix-decidua': 'fruit', 'cedrus-atlantica': 'fruit', 'cedrus-libani': 'fruit',
  'taxus-baccata': 'feuille', 'cupressus-sempervirens': 'silhouette', 'thuja-plicata': 'feuille',
  'sequoiadendron-giganteum': 'ecorce', 'ginkgo-biloba': 'feuille', 'quercus-robur': 'feuille', 'quercus-petraea': 'fruit',
  'quercus-pubescens': 'fruit', 'quercus-ilex': 'fruit', 'quercus-suber': 'ecorce', 'quercus-rubra': 'feuille',
  'fagus-sylvatica': 'feuille', 'carpinus-betulus': 'feuille', 'castanea-sativa': 'fruit', 'corylus-avellana': 'fruit',
  'betula-pendula': 'ecorce', 'betula-pubescens': 'feuille', 'alnus-glutinosa': 'feuille', 'fraxinus-excelsior': 'feuille',
  'acer-pseudoplatanus': 'fruit', 'acer-platanoides': 'feuille', 'acer-campestre': 'feuille', 'acer-monspessulanum': 'feuille',
  'acer-negundo': 'feuille', 'tilia-cordata': 'fleur', 'tilia-platyphyllos': 'fruit', 'ulmus-minor': 'feuille',
  'ulmus-glabra': 'feuille', 'platanus-hispanica': 'feuille', 'aesculus-hippocastanum': 'feuille', 'robinia-pseudoacacia': 'feuille',
  'laburnum-anagyroides': 'fleur', 'gleditsia-triacanthos': 'feuille', 'styphnolobium-japonicum': 'feuille',
  'cercis-siliquastrum': 'feuille', 'populus-nigra': 'feuille', 'populus-tremula': 'feuille', 'populus-alba': 'feuille',
  'salix-alba': 'feuille', 'salix-babylonica': 'silhouette', 'salix-caprea': 'feuille', 'prunus-avium': 'fruit',
  'prunus-cerasifera': 'fruit', 'prunus-laurocerasus': 'feuille', 'malus-sylvestris': 'fruit', 'pyrus-pyraster': 'feuille',
  'sorbus-aucuparia': 'fruit', 'sorbus-torminalis': 'feuille', 'sorbus-aria': 'fruit', 'sorbus-domestica': 'fruit',
  'crataegus-monogyna': 'fruit', 'mespilus-germanica': 'fruit', 'juglans-regia': 'fruit', 'juglans-nigra': 'feuille',
  'ilex-aquifolium': 'fruit', 'laurus-nobilis': 'feuille', 'olea-europaea': 'fruit', 'ficus-carica': 'feuille',
  'morus-alba': 'fruit', 'celtis-australis': 'feuille', 'arbutus-unedo': 'fruit', 'sambucus-nigra': 'fleur',
  'ailanthus-altissima': 'fruit', 'magnolia-grandiflora': 'fleur', 'liriodendron-tulipifera': 'feuille',
  'liquidambar-styraciflua': 'feuille', 'paulownia-tomentosa': 'feuille', 'catalpa-bignonioides': 'fleur',
}

# (dossier de candidates, id, numéro, étiquette)
NOUVELLES = [
  ('fruit', 'quercus-robur', 5, 'fruit'), ('fruit', 'acer-monspessulanum', 4, 'fruit'), ('fruit', 'laburnum-anagyroides', 1, 'fruit'),
  ('fruit', 'styphnolobium-japonicum', 3, 'fruit'), ('fruit', 'pyrus-pyraster', 4, 'fruit'), ('fruit', 'juglans-nigra', 2, 'fruit'),
  ('fruit', 'catalpa-bignonioides', 5, 'fruit'), ('ecorce', 'taxus-baccata', 11, 'fruit'),
  ('fleur', 'cercis-siliquastrum', 4, 'fleur'), ('fleur', 'paulownia-tomentosa', 0, 'fleur'),
  ('ecorce', 'platanus-hispanica', 10, 'ecorce'), ('ecorce', 'malus-sylvestris', 2, 'ecorce'), ('ecorce', 'morus-alba', 4, 'ecorce'),
  ('ecorce', 'taxus-baccata', 3, 'ecorce'),
  ('feuille', 'cedrus-atlantica', 4, 'feuille'), ('feuille', 'acer-pseudoplatanus', 3, 'feuille'), ('feuille', 'olea-europaea', 0, 'feuille'),
  ('feuille', 'quercus-pubescens', 5, 'feuille'), ('feuille', 'crataegus-monogyna', 3, 'feuille'), ('feuille', 'magnolia-grandiflora', 5, 'feuille'),
  ('feuille', 'quercus-ilex', 5, 'feuille'), ('feuille', 'tilia-cordata', 4, 'feuille'), ('feuille', 'tilia-platyphyllos', 5, 'feuille'),
  ('feuille', 'betula-pendula', 5, 'feuille'), ('feuille', 'corylus-avellana', 5, 'feuille'), ('feuille', 'ilex-aquifolium', 3, 'feuille'),
  ('feuille', 'sorbus-aria', 4, 'feuille'), ('feuille', 'laburnum-anagyroides', 0, 'feuille'), ('feuille', 'sambucus-nigra', 1, 'feuille'),
  ('feuille', 'ailanthus-altissima', 3, 'feuille'), ('feuille', 'cedrus-libani', 0, 'silhouette'),
]

# dernière question → (avec feuilles, hiver)
CARTE = {
  'pinus-sylvestris': ('feuille', 'feuille'), 'pinus-halepensis': ('silhouette', 'silhouette'), 'pinus-pinaster': ('fruit', 'fruit'),
  'pinus-nigra': ('ecorce', 'ecorce'), 'pinus-pinea': ('silhouette', 'silhouette'), 'pinus-cembra': ('feuille', 'feuille'),
  'larix-decidua': ('feuille', 'fruit'), 'cedrus-atlantica': ('feuille', 'feuille'), 'cedrus-libani': ('silhouette', 'silhouette'),
  'taxus-baccata': ('fruit', 'fruit'), 'abies-alba': ('feuille', 'feuille'), 'pseudotsuga-menziesii': ('fruit', 'fruit'),
  'picea-abies': ('feuille', 'feuille'), 'cupressus-sempervirens': ('silhouette', 'silhouette'), 'thuja-plicata': ('feuille', 'feuille'),
  'sequoiadendron-giganteum': ('ecorce', 'ecorce'),
  'acer-monspessulanum': ('feuille', 'fruit'), 'acer-campestre': ('feuille', 'hiver'), 'acer-platanoides': ('feuille', 'hiver'),
  'acer-pseudoplatanus': ('feuille', 'hiver'), 'paulownia-tomentosa': ('fleur', 'hiver'), 'catalpa-bignonioides': ('fruit', 'fruit'),
  'olea-europaea': ('feuille', 'feuille'), 'quercus-robur': ('fruit', 'hiver'), 'quercus-petraea': ('fruit', 'hiver'),
  'quercus-pubescens': ('feuille', 'hiver'), 'quercus-rubra': ('feuille', 'hiver'), 'platanus-hispanica': ('ecorce', 'ecorce'),
  'liquidambar-styraciflua': ('feuille', 'hiver'), 'ficus-carica': ('feuille', 'hiver'), 'liriodendron-tulipifera': ('feuille', 'hiver'),
  'crataegus-monogyna': ('feuille', 'hiver'), 'sorbus-torminalis': ('feuille', 'hiver'), 'populus-alba': ('feuille', 'hiver'),
  'morus-alba': ('fruit', 'ecorce'), 'magnolia-grandiflora': ('feuille', 'feuille'), 'laurus-nobilis': ('feuille', 'feuille'),
  'prunus-laurocerasus': ('feuille', 'feuille'), 'quercus-ilex': ('feuille', 'ecorce'), 'fagus-sylvatica': ('feuille', 'hiver'),
  'cercis-siliquastrum': ('fleur', 'hiver'), 'salix-caprea': ('feuille', 'hiver'), 'salix-alba': ('feuille', 'hiver'),
  'salix-babylonica': ('silhouette', 'silhouette'), 'castanea-sativa': ('fruit', 'hiver'), 'populus-nigra': ('feuille', 'hiver'),
  'populus-tremula': ('feuille', 'hiver'), 'tilia-cordata': ('feuille', 'hiver'), 'tilia-platyphyllos': ('feuille', 'hiver'),
  'betula-pendula': ('feuille', 'hiver'), 'betula-pubescens': ('feuille', 'hiver'), 'alnus-glutinosa': ('feuille', 'hiver'),
  'corylus-avellana': ('feuille', 'hiver'), 'ulmus-minor': ('feuille', 'hiver'), 'ulmus-glabra': ('feuille', 'hiver'),
  'celtis-australis': ('feuille', 'ecorce'), 'ilex-aquifolium': ('feuille', 'feuille'), 'quercus-suber': ('ecorce', 'ecorce'),
  'arbutus-unedo': ('fruit', 'fruit'), 'carpinus-betulus': ('feuille', 'hiver'), 'sorbus-aria': ('feuille', 'hiver'),
  'prunus-avium': ('fruit', 'hiver'), 'prunus-cerasifera': ('fruit', 'hiver'), 'malus-sylvestris': ('fruit', 'ecorce'),
  'pyrus-pyraster': ('fruit', 'fruit'), 'mespilus-germanica': ('fruit', 'hiver'), 'ginkgo-biloba': ('feuille', 'hiver'),
  'aesculus-hippocastanum': ('feuille', 'hiver'), 'laburnum-anagyroides': ('feuille', 'fruit'), 'fraxinus-excelsior': ('feuille', 'hiver'),
  'acer-negundo': ('feuille', 'hiver'), 'sambucus-nigra': ('feuille', 'hiver'), 'robinia-pseudoacacia': ('feuille', 'hiver'),
  'gleditsia-triacanthos': ('feuille', 'hiver'), 'sorbus-aucuparia': ('fruit', 'hiver'), 'sorbus-domestica': ('fruit', 'hiver'),
  'juglans-nigra': ('fruit', 'hiver'), 'juglans-regia': ('fruit', 'hiver'), 'ailanthus-altissima': ('feuille', 'hiver'),
  'styphnolobium-japonicum': ('fruit', 'fruit'),
}

# si l'étiquette voulue manque : ordre de repli
REPLI = {
  'ecorce': ['hiver', 'silhouette', 'feuille', 'fruit'], 'fruit': ['hiver', 'feuille', 'fleur'], 'fleur': ['feuille', 'fruit'],
  'silhouette': ['feuille', 'fruit'], 'feuille': ['fruit', 'fleur', 'silhouette'], 'hiver': ['ecorce', 'fruit', 'feuille'],
}
NOMS = {'feuille': 'Feuille', 'fruit': 'Fruit', 'ecorce': 'Écorce', 'fleur': 'Fleur', 'silhouette': 'Silhouette', 'hiver': 'Hiver'}
ORDRE = ['feuille', 'fruit', 'fleur', 'ecorce', 'silhouette', 'hiver']

# ---- arbres ajoutés en 0.7 (photos_choix2.py) ----
import photos_choix2 as _P2
for _i, (_n, _e) in _P2.PRINCIPALE.items(): BASE[_i] = _e
for _i, (_d, _n, _e) in _P2.PRINCIPALE_AUTRE.items(): BASE[_i] = _e
NOUVELLES += [x for x in _P2.EN_PLUS]
# par défaut : (étiquette de la photo principale, hiver)
CARTE.update({
  'lagerstroemia-indica': ('ecorce', 'hiver'), 'koelreuteria-paniculata': ('fruit', 'hiver'), 'albizia-julibrissin': ('fleur', 'hiver'),
  'prunus-serrulata': ('fleur', 'ecorce'), 'malus-domestica': ('fruit', 'hiver'), 'pyrus-communis': ('fruit', 'hiver'),
  'ulmus-laevis': ('fruit', 'hiver'), 'larix-kaempferi': ('fruit', 'hiver'), 'punica-granatum': ('fruit', 'hiver'),
  'diospyros-kaki': ('fruit', 'hiver'), 'davidia-involucrata': ('fleur', 'fruit'), 'cornus-mas': ('feuille', 'hiver'),
  'parrotia-persica': ('feuille', 'hiver'), 'zelkova-serrata': ('ecorce', 'ecorce'), 'celtis-occidentalis': ('feuille', 'hiver'),
  'taxodium-distichum': ('silhouette', 'hiver'), 'sequoia-sempervirens': ('ecorce', 'ecorce'), 'acacia-dealbata': ('fleur', 'fleur'),
  'populus-nigra-italica': ('silhouette', 'silhouette'), 'corylus-colurna': ('silhouette', 'hiver'), 'acer-saccharinum': ('feuille', 'hiver'),
  'magnolia-x-soulangeana': ('fleur', 'hiver'), 'cotinus-coggygria': ('fleur', 'hiver'), 'fraxinus-ornus': ('fleur', 'hiver'),
  'pterocarya-fraxinifolia': ('fruit', 'hiver'),
  'aesculus-x-carnea': ('fleur', 'hiver'), 'cedrus-deodara': ('silhouette', 'silhouette'), 'eriobotrya-japonica': ('feuille', 'fleur'),
})
