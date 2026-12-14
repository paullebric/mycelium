# Fiches de Sente, lot 2 : souris, mulots, campagnols, insectivores et chauves-souris.

PROTEGE = 'Espèce protégée : ne pas capturer, déranger ni détruire son gîte.'
CS = 'Toutes les chauves-souris sont protégées. Ne touchez jamais une chauve-souris à mains nues (rage) : si elle est au sol ou blessée, appelez un centre de soins ou SOS Chauves-souris.'
TOUS = list(range(1, 13))
ACTIF = [3, 4, 5, 6, 7, 8, 9, 10]
F = {}

def f(id, **k):
    F[id] = k

# ---------- souris et mulots ----------
f('apodemus-sylvaticus', autres_noms=['Mulot'],
  taille='8 à 11 cm + queue 9 cm', habitat='Bois, haies, jardins, champs', region='Partout',
  criteres=['Dos brun-roux, ventre gris clair bien séparé', 'Grands yeux et grandes oreilles', 'Queue aussi longue que le corps', 'Sauts rapides'],
  mois=TOUS,
  usages='Très commun ; proie de la chouette, du renard et de la belette.',
  confusions=['apodemus-flavicollis', 'mus-musculus'],
  distinguer={'apodemus-flavicollis': 'Le mulot à collier a une bande jaune sur la gorge.',
              'mus-musculus': 'La souris est grise uniforme, à petits yeux.'})
f('apodemus-flavicollis', autres_noms=[],
  taille='9 à 12 cm + queue 11 cm', habitat='Forêts de feuillus', region='Presque partout',
  criteres=['Dos roux vif, ventre blanc pur', 'Collier jaune sur la gorge', 'Grands yeux et grandes oreilles', 'Queue très longue'],
  mois=TOUS,
  usages='Grimpe aux arbres plus que le mulot sylvestre.',
  confusions=['apodemus-sylvaticus'],
  distinguer={'apodemus-sylvaticus': 'Le mulot sylvestre n\'a pas de collier jaune complet.'})
f('micromys-minutus', autres_noms=[],
  taille='5 à 7 cm + queue 6 cm', habitat='Hautes herbes, roselières, cultures', region='Presque partout, discret',
  criteres=['Le plus petit rongeur d\'Europe', 'Pelage roux vif', 'Queue qui s\'enroule autour des tiges', 'Nid en boule tressé dans les herbes'],
  mois=TOUS,
  usages='On le trouve surtout grâce à ses nids en boule.',
  confusions=['muscardinus-avellanarius'],
  distinguer={'muscardinus-avellanarius': 'Le muscardin a une queue touffue.'})
f('mus-musculus', autres_noms=['Souris domestique'],
  taille='7 à 10 cm + queue 8 cm', habitat='Maisons, fermes, entrepôts', region='Partout',
  criteres=['Gris uniforme, ventre à peine plus clair', 'Petits yeux', 'Odeur forte', 'Près de l\'homme'],
  mois=TOUS,
  usages='Introduite d\'Asie il y a des millénaires.',
  confusions=['apodemus-sylvaticus'],
  distinguer={'apodemus-sylvaticus': 'Le mulot est brun-roux, aux grands yeux, et vit dehors.'})

# ---------- campagnols ----------
f('clethrionomys-glareolus', autres_noms=['Campagnol des bois'],
  taille='8 à 11 cm + queue 5 cm', habitat='Forêts, haies', region='Presque partout',
  criteres=['Dos roux, flancs gris', 'Queue courte', 'Museau arrondi, petites oreilles', 'Actif le jour aussi'],
  mois=TOUS,
  usages='Proie très importante pour les rapaces nocturnes.',
  confusions=['microtus-arvalis'],
  distinguer={'microtus-arvalis': 'Le campagnol des champs est gris-brun, sans dos roux.'})
f('microtus-arvalis', autres_noms=[],
  taille='9 à 12 cm + queue 3 cm', habitat='Champs, prairies, bords de routes', region='Partout sauf le littoral méditerranéen',
  criteres=['Gris-brun clair', 'Queue très courte', 'Petites oreilles un peu visibles', 'Réseaux de petits trous dans les prés'],
  mois=TOUS,
  usages='Ses pullulations font des dégâts aux cultures tous les quelques années.',
  confusions=['microtus-agrestis', 'clethrionomys-glareolus'],
  distinguer={'microtus-agrestis': 'Le campagnol agreste est plus foncé, à pelage hirsute.',
              'clethrionomys-glareolus': 'Le campagnol roussâtre a le dos roux.'})
f('microtus-agrestis', autres_noms=[],
  taille='9 à 13 cm + queue 4 cm', habitat='Prairies humides, landes, lisières', region='Moitié nord, montagnes',
  criteres=['Gris-brun foncé', 'Pelage long et hirsute', 'Oreilles cachées dans le pelage', 'Lieux humides'],
  mois=TOUS,
  usages='Discret, actif jour et nuit.',
  confusions=['microtus-arvalis'],
  distinguer={'microtus-arvalis': 'Le campagnol des champs est plus clair et vit dans les lieux secs.'})
f('arvicola-amphibius', autres_noms=['Rat taupier', 'Grand campagnol'],
  taille='15 à 20 cm + queue 8 cm', habitat='Prairies, vergers ; bords des eaux', region='Partout',
  criteres=['Gros campagnol brun', 'Queue de la moitié du corps', 'Forme fouisseuse : galeries et tas de terre dans les prés', 'Forme aquatique : nage au bord des rivières'],
  mois=TOUS,
  usages='Ses pullulations ravagent les prairies de montagne.',
  confusions=['arvicola-sapidus', 'talpa-europaea'],
  distinguer={'arvicola-sapidus': 'Le campagnol amphibie vit au Sud et à l\'Ouest, toujours au bord de l\'eau.',
              'talpa-europaea': 'La taupe a des pattes en pelles et fait des taupinières en cône.'})
f('arvicola-sapidus', autres_noms=['Rat d\'eau'],
  taille='16 à 22 cm + queue 12 cm', habitat='Bords des rivières, fossés, marais', region='Sud et Ouest',
  criteres=['Gros campagnol brun-gris', 'Toujours au bord de l\'eau', 'Nage bien', 'Crottes en tas sur les berges'],
  mois=TOUS,
  usages=PROTEGE + ' En déclin.',
  confusions=['arvicola-amphibius', 'rattus-norvegicus'],
  distinguer={'arvicola-amphibius': 'Le campagnol terrestre vit surtout dans les prés, partout en France.',
              'rattus-norvegicus': 'Le surmulot a une longue queue nue et un museau pointu.'})
f('chionomys-nivalis', autres_noms=[],
  taille='11 à 14 cm + queue 6 cm', habitat='Éboulis et rochers de montagne', region='Alpes, Pyrénées, Massif central',
  criteres=['Gris clair', 'Longues moustaches', 'Queue claire assez longue', 'Vit dans les éboulis, au-dessus de la forêt'],
  mois=TOUS,
  usages='Actif tout l\'hiver sous la neige.',
  confusions=['microtus-arvalis'],
  distinguer={'microtus-arvalis': 'Le campagnol des champs vit dans les prés, à courtes moustaches.'})

# ---------- insectivores ----------
f('erinaceus-europaeus', autres_noms=['Hérisson'],
  taille='20 à 30 cm ; 0,7 à 1,2 kg', habitat='Jardins, haies, bocage, parcs', region='Partout',
  criteres=['Dos couvert de piquants', 'Se roule en boule', 'Museau pointu, petits yeux noirs', 'Nocturne, souffle et grogne'],
  mois=[3, 4, 5, 6, 7, 8, 9, 10],
  usages=PROTEGE + ' Ne lui donnez jamais de lait (il le rend malade) : de l\'eau et des croquettes pour chat. Laissez un passage dans les clôtures.',
  confusions=[],
  distinguer={})
f('talpa-europaea', autres_noms=['Taupe'],
  taille='12 à 16 cm', habitat='Prairies, jardins, forêts', region='Partout sauf la Corse',
  criteres=['Pelage noir velouté', 'Pattes avant en larges pelles', 'Yeux minuscules cachés', 'Taupinières en cônes de terre'],
  mois=TOUS,
  usages='Elle mange vers et larves ; ses galeries aèrent le sol.',
  confusions=['arvicola-amphibius', 'galemys-pyrenaicus'],
  distinguer={'arvicola-amphibius': 'Le campagnol terrestre est un rongeur, à tas de terre plats.',
              'galemys-pyrenaicus': 'Le desman vit dans les torrents, avec un museau en trompe.'})
f('galemys-pyrenaicus', autres_noms=['Rat-trompette'],
  taille='11 à 16 cm + queue 15 cm', habitat='Torrents et ruisseaux froids et propres', region='Pyrénées',
  criteres=['Museau allongé en trompe mobile', 'Pattes arrière palmées', 'Longue queue aplatie au bout', 'Nage sous l\'eau, la nuit'],
  mois=TOUS,
  usages=PROTEGE + ' Menacé ; ses crottes sur les rochers des torrents signalent sa présence.',
  confusions=['neomys-fodiens'],
  distinguer={'neomys-fodiens': 'La crossope est plus petite, sans trompe, noire et blanche.'})
f('crocidura-russula', autres_noms=[],
  taille='6 à 9 cm + queue 4 cm', habitat='Jardins, haies, près des maisons', region='Partout sauf le Nord-Est',
  criteres=['Musaraigne gris-brun', 'Dents entièrement blanches', 'Longs poils épars sur la queue', 'Odeur musquée'],
  mois=TOUS,
  usages='Souvent trouvée morte, rapportée par les chats.',
  confusions=['sorex-coronatus', 'mus-musculus'],
  distinguer={'sorex-coronatus': 'La musaraigne couronnée a des dents à pointe rouge.',
              'mus-musculus': 'La souris a des incisives de rongeur, de grands yeux et des oreilles visibles.'})
f('sorex-coronatus', autres_noms=[],
  taille='6 à 8 cm + queue 4 cm', habitat='Bois, haies, prairies humides', region='Presque partout',
  criteres=['Dos brun foncé, flancs plus clairs, ventre gris', 'Pointe des dents rouge-brun', 'Museau très pointu', 'Queue courte'],
  mois=TOUS,
  usages='Mange sans arrêt, jour et nuit.',
  confusions=['crocidura-russula', 'sorex-minutus'],
  distinguer={'crocidura-russula': 'La musaraigne musette a des dents blanches.',
              'sorex-minutus': 'La musaraigne pygmée est plus petite, à queue relativement plus longue.'})
f('sorex-minutus', autres_noms=['Musaraigne naine'],
  taille='4 à 6 cm + queue 4 cm', habitat='Landes, prairies, bois', region='Presque partout',
  criteres=['Très petite musaraigne', 'Queue épaisse et longue, poilue', 'Dents à pointe rouge', 'Dos brun'],
  mois=TOUS,
  usages='Doit manger toutes les deux à trois heures.',
  confusions=['sorex-coronatus'],
  distinguer={'sorex-coronatus': 'La musaraigne couronnée est plus grande, à queue plus courte.'})
f('neomys-fodiens', autres_noms=['Musaraigne aquatique'],
  taille='7 à 10 cm + queue 6 cm', habitat='Ruisseaux, sources, fossés propres', region='Presque partout',
  criteres=['Noire dessus, blanche dessous', 'Nage et plonge', 'Franges de poils sous les pattes et la queue', 'Dents à pointe rouge'],
  mois=TOUS,
  usages=PROTEGE + ' Sa salive est légèrement venimeuse pour ses proies.',
  confusions=['galemys-pyrenaicus'],
  distinguer={'galemys-pyrenaicus': 'Le desman est plus grand, avec un museau en trompe.'})
f('suncus-etruscus', autres_noms=['Musaraigne étrusque'],
  taille='3,5 à 5 cm + queue 3 cm ; 2 g', habitat='Murets, garrigues, oliveraies', region='Littoral méditerranéen, Corse',
  criteres=['Le plus petit mammifère d\'Europe', 'Gris-brun', 'Grandes oreilles pour une musaraigne', 'Dents blanches'],
  mois=TOUS,
  usages='Pèse moins qu\'un morceau de sucre.',
  confusions=['crocidura-russula'],
  distinguer={'crocidura-russula': 'La musaraigne musette est deux fois plus grande.'})

# ---------- chauves-souris ----------
f('pipistrellus-pipistrellus', autres_noms=['Pipistrelle'],
  taille='Corps 4 cm ; envergure 20 cm ; 5 g', habitat='Villes, villages, jardins, lisières', region='Partout',
  criteres=['Toute petite chauve-souris brune', 'Vole dès le crépuscule autour des lampadaires', 'Vol rapide et zigzagant', 'Gîte dans les fentes des maisons'],
  mois=ACTIF,
  usages=CS + ' Elle mange des milliers de moustiques par nuit.',
  confusions=['eptesicus-serotinus'],
  distinguer={'eptesicus-serotinus': 'La sérotine est bien plus grande, au vol lent.'})
f('eptesicus-serotinus', autres_noms=['Sérotine'],
  taille='Corps 7 cm ; envergure 35 cm', habitat='Villages, bocage, parcs', region='Partout',
  criteres=['Grande chauve-souris brun foncé', 'Vol lent et ample autour des arbres', 'Sort à la tombée de la nuit', 'Gîte dans les combles'],
  mois=ACTIF,
  usages=CS,
  confusions=['nyctalus-noctula', 'pipistrellus-pipistrellus'],
  distinguer={'nyctalus-noctula': 'La noctule vole beaucoup plus haut et plus vite, tôt le soir.',
              'pipistrellus-pipistrellus': 'La pipistrelle est bien plus petite.'})
f('nyctalus-noctula', autres_noms=['Noctule'],
  taille='Corps 7 cm ; envergure 38 cm', habitat='Forêts, parcs, grands plans d\'eau', region='Partout, surtout en plaine',
  criteres=['Grande, pelage roux doré', 'Vol très haut et rapide, en piqué', 'Sort très tôt, parfois avant le coucher du soleil', 'Gîte dans les trous d\'arbres'],
  mois=ACTIF,
  usages=CS,
  confusions=['eptesicus-serotinus'],
  distinguer={'eptesicus-serotinus': 'La sérotine vole plus bas et plus lentement, plus tard.'})
f('plecotus-auritus', autres_noms=['Oreillard'],
  taille='Corps 4,5 cm ; envergure 26 cm', habitat='Forêts, parcs, greniers', region='Partout',
  criteres=['Oreilles immenses, presque aussi longues que le corps', 'Repliées sous les ailes au repos', 'Vol lent, papillonnant', 'Cueille les insectes sur les feuilles'],
  mois=ACTIF,
  usages=CS,
  confusions=['rhinolophus-hipposideros'],
  distinguer={'rhinolophus-hipposideros': 'Le petit rhinolophe a un nez en fer à cheval et de petites oreilles.'})
f('rhinolophus-ferrumequinum', autres_noms=[],
  taille='Corps 6 cm ; envergure 35 cm', habitat='Bocage, grottes, granges, combles', region='Partout sauf le Nord-Est',
  criteres=['Nez en fer à cheval', 'S\'enveloppe dans ses ailes au repos, pendue la tête en bas', 'Grande, gris-brun', 'Vol lent, près du sol'],
  mois=ACTIF,
  usages=CS + ' En déclin : les combles et les haies lui sont vitaux.',
  confusions=['rhinolophus-hipposideros'],
  distinguer={'rhinolophus-hipposideros': 'Le petit rhinolophe est de la taille d\'une prune.'})
f('rhinolophus-hipposideros', autres_noms=[],
  taille='Corps 4 cm ; envergure 22 cm', habitat='Bocage, caves, combles', region='Partout sauf le Nord',
  criteres=['Nez en fer à cheval', 'Toute petite, enveloppée dans ses ailes comme une prune', 'Pendue librement au plafond', 'Vol bas et souple'],
  mois=ACTIF,
  usages=CS,
  confusions=['rhinolophus-ferrumequinum', 'plecotus-auritus'],
  distinguer={'rhinolophus-ferrumequinum': 'Le grand rhinolophe est deux fois plus gros.',
              'plecotus-auritus': 'L\'oreillard a d\'immenses oreilles et pas de fer à cheval.'})
f('myotis-daubentonii', autres_noms=[],
  taille='Corps 5 cm ; envergure 26 cm', habitat='Étangs, rivières lentes, canaux', region='Partout',
  criteres=['Vole en rasant la surface de l\'eau', 'Attrape les insectes avec ses grands pieds', 'Dos brun, ventre clair', 'Gîte sous les ponts et dans les arbres'],
  mois=ACTIF,
  usages=CS,
  confusions=['pipistrellus-pipistrellus'],
  distinguer={'pipistrellus-pipistrellus': 'La pipistrelle vole autour des lampadaires, pas au ras de l\'eau.'})
f('myotis-myotis', autres_noms=[],
  taille='Corps 8 cm ; envergure 40 cm', habitat='Combles d\'églises, grottes ; chasse en forêt', region='Presque partout sauf le Nord-Ouest',
  criteres=['Très grande chauve-souris', 'Ventre blanc, dos brun', 'Grandes oreilles', 'Colonies dans les combles et les grottes'],
  mois=ACTIF,
  usages=CS + ' Elle chasse les carabes au sol.',
  confusions=['eptesicus-serotinus'],
  distinguer={'eptesicus-serotinus': 'La sérotine est brun foncé dessous aussi.'})
