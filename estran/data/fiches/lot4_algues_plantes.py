# Fiches d'Estran, lot 4 : algues et plantes du littoral.

ZONE = 'Ne cueillez que dans une eau propre, loin des ports, des rejets et des algues vertes en décomposition. Coupez au-dessus du pied, sans arracher.'
TOUS = list(range(1, 13))
PRINTEMPS = [3, 4, 5, 6, 7]
F = {}

def f(id, **k):
    F[id] = k

f('palmaria-palmata', autres_noms=['Goémon à vache', 'Dillisk'],
  taille='20 à 50 cm', habitat='Sur les rochers et les pieds de laminaires, bas de l\'estran', region='Manche, Atlantique',
  criteres=['Lames plates et souples, rouge sombre', 'Se divisent en éventail, en lanières larges', 'Petites pousses sur les bords', 'Texture de cuir fin'],
  mois=PRINTEMPS, precaution=ZONE,
  usages='Goût iodé et noisette. Se mange crue en salade, séchée en paillettes ou poêlée.',
  confusions=['chondrus-crispus', 'porphyra-umbilicalis'],
  distinguer={'chondrus-crispus': 'Le pioka forme de petites touffes frisées et dures.',
              'porphyra-umbilicalis': 'La nori est une membrane très fine et transparente.'})
f('ulva-lactuca', autres_noms=['Ulve', 'Salade de mer'],
  taille='10 à 50 cm', habitat='Rochers, flaques, vasières, du haut au bas de l\'estran', region='Toutes les côtes',
  criteres=['Vert vif, translucide', 'Fine comme une feuille de salade froissée', 'Bords ondulés, souvent percés', 'Pousse aussi sur les cailloux et les coquilles'],
  mois=TOUS, precaution=ZONE + ' Ne ramassez jamais les ulves échouées en tas : en pourrissant, elles dégagent un gaz toxique (sulfure d\'hydrogène).',
  usages='Crue en salade, en tartare ou séchée. Ne prendre que des ulves fixées et fraîches.',
  confusions=['porphyra-umbilicalis'],
  distinguer={'porphyra-umbilicalis': 'La nori est violacée à brune, jamais vert vif.'})
f('porphyra-umbilicalis', autres_noms=['Porphyre', 'Laver'],
  taille='10 à 30 cm', habitat='Rochers du haut de l\'estran, battus par les vagues', region='Manche, Atlantique',
  criteres=['Membrane très fine et transparente', 'Violacée à brun-olive, verdit au soleil', 'Fixée en un seul point', 'Collée à la roche à marée basse comme du plastique'],
  mois=[1, 2, 3, 4, 5, 11, 12], precaution=ZONE,
  usages='C\'est l\'algue des makis une fois séchée et pressée. Grillée, elle se mange comme des chips.',
  confusions=['ulva-lactuca', 'palmaria-palmata'],
  distinguer={'ulva-lactuca': 'L\'ulve est vert vif.',
              'palmaria-palmata': 'La dulse est plus épaisse, rouge sombre, en éventail.'})
f('chondrus-crispus', autres_noms=['Lichen carragheen', 'Mousse d\'Irlande'],
  taille='5 à 15 cm', habitat='Rochers du bas de l\'estran', region='Manche, Atlantique',
  criteres=['Petite touffe frisée', 'Rouge-violet à brun, verdit au soleil', 'Reflets bleutés irisés sous l\'eau', 'Ferme et cartilagineuse'],
  mois=[5, 6, 7, 8, 9], precaution=ZONE,
  usages='Gélifiant naturel : bouillie dans du lait, elle donne des flans (le far au pioka breton).',
  confusions=['palmaria-palmata', 'corallina-officinalis'],
  distinguer={'palmaria-palmata': 'La dulse forme de grandes lames plates et souples.',
              'corallina-officinalis': 'La coralline est rose, dure et calcaire.'})
f('himanthalia-elongata', autres_noms=['Spaghetti de mer'],
  taille='1 à 3 m', habitat='Rochers du bas de l\'estran, eaux battues', region='Manche, Atlantique',
  criteres=['Petit bouton en forme de champignon fixé à la roche', 'Très longues lanières plates qui en partent', 'Brun-olive', 'Pas de flotteurs'],
  mois=[4, 5, 6, 7, 8], precaution=ZONE,
  usages='Cuite al dente comme des haricots verts ou des pâtes. Se récolte jeune, au printemps.',
  confusions=['fucus-serratus', 'laminaria-digitata'],
  distinguer={'fucus-serratus': 'Le fucus denté a des bords en scie et une nervure.',
              'laminaria-digitata': 'Le kombu est une grande lame découpée en doigts.'})
f('fucus-vesiculosus', autres_noms=['Varech vésiculeux', 'Goémon noir'],
  taille='30 à 90 cm', habitat='Rochers du haut et du milieu de l\'estran', region='Manche, Atlantique',
  criteres=['Brun-olive, se divise en deux à chaque branche', 'Nervure au milieu', 'Flotteurs ronds par paires', 'Bords lisses'],
  mois=TOUS, precaution=ZONE,
  usages='Comestible jeune, en petite quantité (riche en iode). Utilisé comme engrais.',
  confusions=['fucus-serratus', 'ascophyllum-nodosum'],
  distinguer={'fucus-serratus': 'Le fucus denté a des bords en dents de scie et pas de flotteurs.',
              'ascophyllum-nodosum': 'L\'ascophylle a de longues lanières sans nervure et des flotteurs un à un.'})
f('fucus-serratus', autres_noms=['Varech denté'],
  taille='30 à 60 cm', habitat='Bas de l\'estran', region='Manche, Atlantique',
  criteres=['Bords découpés en dents de scie', 'Nervure au milieu', 'Pas de flotteurs', 'Brun-orangé'],
  mois=TOUS,
  usages='Peu consommé. Abrite beaucoup d\'animaux : soulevez-le doucement.',
  confusions=['fucus-vesiculosus'],
  distinguer={'fucus-vesiculosus': 'Le fucus vésiculeux a des bords lisses et des flotteurs par paires.'})
f('ascophyllum-nodosum', autres_noms=['Goémon noir', 'Ascophylle noueuse'],
  taille='0,5 à 2 m', habitat='Rochers abrités, milieu de l\'estran', region='Manche, Atlantique',
  criteres=['Longues lanières étroites sans nervure', 'Gros flotteurs ovales un à un, en chapelet', 'Brun-olive', 'Forme d\'épais tapis sur les rochers'],
  mois=TOUS,
  usages='Récolté pour l\'agriculture et les alginates. Glissant : marchez prudemment.',
  confusions=['fucus-vesiculosus'],
  distinguer={'fucus-vesiculosus': 'Le fucus vésiculeux a une nervure et des flotteurs par paires.'})
f('pelvetia-canaliculata', autres_noms=['Pelvétie'],
  taille='5 à 15 cm', habitat='Tout en haut des rochers, à peine mouillée aux marées hautes', region='Manche, Atlantique',
  criteres=['Petite touffe brune', 'Branches roulées en gouttière', 'Pas de nervure ni de flotteurs', 'Sèche et noire à marée basse'],
  mois=TOUS,
  usages='Sans intérêt culinaire. Marque la limite haute de l\'estran.',
  confusions=['fucus-vesiculosus'],
  distinguer={'fucus-vesiculosus': 'Le fucus vésiculeux est plus grand, avec une nervure et des flotteurs.'})
f('undaria-pinnatifida', autres_noms=['Wakame'],
  taille='1 à 2 m', habitat='Rochers, ports, parcs à huîtres, bas de l\'estran', region='Bretagne, Atlantique',
  criteres=['Grande lame brune avec une nervure au milieu', 'Lame découpée en ailes de chaque côté', 'Pied avec une collerette ondulée', 'Souvent près des ports'],
  mois=PRINTEMPS, precaution=ZONE,
  usages='Introduite d\'Asie. Excellente en soupe miso ou en salade, cuite une minute.',
  confusions=['alaria-esculenta', 'saccharina-latissima'],
  distinguer={'alaria-esculenta': 'Le wakamé atlantique a une lame entière, non découpée.',
              'saccharina-latissima': 'Le kombu royal n\'a pas de nervure.'})
f('alaria-esculenta', autres_noms=['Alarie'],
  taille='1 à 2 m', habitat='Rochers très battus, au plus bas des marées', region='Manche, Atlantique nord',
  criteres=['Longue lame entière avec une nervure au milieu', 'Bords fins et ondulés, souvent déchirés', 'Petites lames en grappe sur le pied', 'Brun-olive'],
  mois=PRINTEMPS, precaution=ZONE,
  usages='Se cuisine comme le wakamé.',
  confusions=['undaria-pinnatifida'],
  distinguer={'undaria-pinnatifida': 'Le wakamé a une lame découpée en ailes.'})
f('laminaria-digitata', autres_noms=['Kombu breton', 'Laminaire digitée'],
  taille='1 à 2 m', habitat='Au plus bas des grandes marées, en forêt', region='Manche, Atlantique',
  criteres=['Grande lame brune découpée en doigts', 'Pied souple et lisse', 'Crampons comme des racines', 'Forme des forêts visibles aux grandes marées'],
  mois=TOUS, precaution=ZONE,
  usages='Pour les bouillons (dashi) et la cuisson des légumineuses. Coupez la lame, jamais le pied.',
  confusions=['saccharina-latissima'],
  distinguer={'saccharina-latissima': 'Le kombu royal a une lame entière, ondulée sur les bords.'})
f('saccharina-latissima', autres_noms=['Laminaire sucrée', 'Kombu royal'],
  taille='1 à 3 m', habitat='Au plus bas des grandes marées, fonds abrités', region='Manche, Atlantique',
  criteres=['Longue lame entière et étroite', 'Bords très ondulés, centre gaufré', 'Pas de nervure', 'Couverte d\'un fin dépôt sucré en séchant'],
  mois=PRINTEMPS, precaution=ZONE,
  usages='Goût doux et sucré. En chips, en bouillon ou cuite avec les légumes.',
  confusions=['laminaria-digitata', 'alaria-esculenta'],
  distinguer={'laminaria-digitata': 'Le kombu breton est découpé en doigts.',
              'alaria-esculenta': 'Le wakamé atlantique a une nervure au milieu.'})
f('sargassum-muticum', autres_noms=['Sargasse japonaise'],
  taille='0,5 à 2 m', habitat='Flaques et bas de l\'estran', region='Manche, Atlantique, Méditerranée',
  criteres=['Longues branches fines', 'Petites feuilles et petits flotteurs ronds comme des grains', 'Brun-doré', 'Flotte en surface en été'],
  mois=TOUS,
  usages='Introduite et envahissante. Sans intérêt culinaire.',
  confusions=['fucus-vesiculosus'],
  distinguer={'fucus-vesiculosus': 'Le fucus a des lames plates à nervure et des flotteurs plus gros, par paires.'})
f('corallina-officinalis', autres_noms=['Coralline'],
  taille='3 à 10 cm', habitat='Flaques du milieu et du bas de l\'estran', region='Manche, Atlantique, Méditerranée',
  criteres=['Rose à violacée, blanchit morte', 'Dure et calcaire, craque sous les doigts', 'Petits articles comme des perles', 'En tapis dans les flaques'],
  mois=TOUS,
  usages='Sans intérêt culinaire.',
  confusions=['chondrus-crispus'],
  distinguer={'chondrus-crispus': 'Le pioka est souple, pas calcaire.'})
f('salicornia-europaea', autres_noms=['Passe-pierre', 'Cornichon de mer'],
  taille='10 à 30 cm', habitat='Prés salés, vase inondée aux grandes marées', region='Manche, Atlantique, Méditerranée',
  criteres=['Plante sans feuilles visibles', 'Tiges charnues en petits segments emboîtés', 'Verte, rougit en automne', 'En tapis sur la vase'],
  mois=[5, 6, 7, 8], precaution='Cueillette réglementée dans de nombreux prés salés (réserves, arrêtés locaux) : renseignez-vous. Coupez les pointes, sans arracher.',
  usages='Croquante et salée, crue, en pickles ou juste blanchie.',
  confusions=['crithmum-maritimum'],
  distinguer={'crithmum-maritimum': 'La criste-marine a de vraies feuilles charnues et pousse sur les falaises.'})
f('crithmum-maritimum', autres_noms=['Perce-pierre', 'Fenouil de mer'],
  taille='20 à 50 cm', habitat='Falaises, rochers, digues, galets', region='Manche, Atlantique, Méditerranée',
  criteres=['Feuilles charnues découpées en petites lanières', 'Odeur forte d\'agrume et de carotte', 'Ombelles de petites fleurs jaune-vert en été', 'Pousse dans les fissures'],
  mois=[4, 5, 6, 7], precaution='Protégée dans certaines régions : renseignez-vous avant de cueillir. Ne cueillez que les jeunes pousses, sans arracher.',
  usages='En condiment au vinaigre, comme les câpres.',
  confusions=['salicornia-europaea'],
  distinguer={'salicornia-europaea': 'La salicorne n\'a pas de feuilles et vit sur la vase.'})
f('zostera-marina', autres_noms=['Herbe à bernaches'],
  taille='30 cm à 1 m', habitat='Sable et vase, au plus bas des marées, en herbiers', region='Manche, Atlantique, Méditerranée',
  criteres=['Longues feuilles en ruban vert', 'Pousse en prairies sous l\'eau', 'Vraie plante à fleurs, avec racines', 'Échouée en longs rubans bruns'],
  mois=TOUS,
  precaution='Les herbiers de zostères sont protégés : ne marchez pas dedans, ne grattez pas, ne retournez pas le sable.',
  usages='Interdite. C\'est la nurserie de nombreux poissons et seiches.',
  confusions=['ulva-lactuca'],
  distinguer={'ulva-lactuca': 'L\'ulve est une algue en feuilles larges, sans racines.'})
