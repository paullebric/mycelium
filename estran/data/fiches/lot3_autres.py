# Fiches d'Estran, lot 3 : oursins, étoiles, méduses, anémones, poissons et poulpe.

ZONE = 'Avant de ramasser, vérifiez que la zone est ouverte à la pêche à pied (classement sanitaire, biotoxines) : renseignez-vous en mairie ou auprès de l\'ARS.'
PIQURE_MEDUSE = 'En cas de piqûre : rincez à l\'eau de mer (jamais d\'eau douce), retirez les filaments avec une carte, sans frotter. Appelez le 15 en cas de malaise, de gêne respiratoire ou chez un enfant.'
TOUS = list(range(1, 13))
ETE = [5, 6, 7, 8, 9, 10]
F = {}

def f(id, **k):
    F[id] = k

# ---------- oursins ----------
f('paracentrotus-lividus', autres_noms=['Châtaigne de mer', 'Oursin comestible'],
  taille='5 à 7 cm sans les piquants', habitat='Rochers et flaques, souvent dans des creux qu\'il a creusés', region='Atlantique, Méditerranée, Manche ouest',
  criteres=['Piquants assez longs, violets, verts ou bruns', 'Se loge dans un creux de la roche', 'Se couvre de petits débris (coquilles, algues)', 'Bouche en dessous, au centre'],
  mois=[1, 2, 3, 4, 11, 12], precaution=ZONE + ' Pêche ouverte seulement en hiver dans la plupart des départements, avec taille minimale et quotas.',
  usages='On mange les cinq langues orange (les gonades). Gants épais indispensables.',
  confusions=['psammechinus-miliaris', 'arbacia-lixula'],
  distinguer={'psammechinus-miliaris': 'L\'oursin grimpeur est petit et vert, aux piquants courts.',
              'arbacia-lixula': 'L\'oursin noir est noir mat, sans débris sur lui, et ne se mange pas.'})
f('psammechinus-miliaris', autres_noms=['Oursin vert'],
  taille='2 à 4 cm', habitat='Sous les pierres et dans les algues', region='Manche, Atlantique',
  criteres=['Petit, vert', 'Piquants courts à bout violet', 'Souvent caché sous les pierres', 'Se couvre parfois de débris'],
  mois=TOUS,
  usages='Sans intérêt culinaire, trop petit.',
  confusions=['paracentrotus-lividus'],
  distinguer={'paracentrotus-lividus': 'L\'oursin violet est plus grand, aux piquants longs.'})
f('arbacia-lixula', autres_noms=['Oursin noir'],
  taille='4 à 6 cm', habitat='Rochers éclairés, Méditerranée', region='Méditerranée',
  criteres=['Noir mat, sans reflets', 'Piquants longs et rigides', 'Ne se couvre jamais de débris', 'Sur la roche nue'],
  mois=TOUS,
  usages='Non comestible (presque pas de gonades). Ses piquants cassent dans la peau.',
  confusions=['paracentrotus-lividus'],
  distinguer={'paracentrotus-lividus': 'L\'oursin violet a des reflets colorés et se couvre de débris.'})
f('centrostephanus-longispinus', autres_noms=['Oursin à longs piquants'],
  taille='4 à 6 cm, piquants jusqu\'à 15 cm', habitat='Fonds rocheux, Méditerranée', region='Méditerranée',
  criteres=['Piquants très longs et fins', 'Annelés de violet et de blanc', 'Bouge ses piquants quand on approche', 'Plutôt en profondeur'],
  mois=TOUS,
  precaution='Espèce protégée : ne la touchez pas.',
  usages='Interdit.',
  confusions=['arbacia-lixula'],
  distinguer={'arbacia-lixula': 'L\'oursin noir a des piquants bien plus courts, noirs.'})

# ---------- étoiles ----------
f('asterias-rubens', autres_noms=['Étoile commune', 'Étoile rouge'],
  taille='10 à 30 cm', habitat='Rochers, moulières, sable', region='Manche, Atlantique',
  criteres=['Cinq bras assez épais', 'Orangée à violacée', 'Rangée de petites bosses blanches sur chaque bras', 'Souvent sur les moules qu\'elle mange'],
  mois=TOUS,
  usages='Sans intérêt culinaire. Remettez-la à l\'eau : elle meurt vite au soleil.',
  confusions=['marthasterias-glacialis', 'asterina-gibbosa'],
  distinguer={'marthasterias-glacialis': 'L\'étoile glaciaire est grise-verte, hérissée de grosses épines.',
              'asterina-gibbosa': 'L\'étoile-coussin est petite et presque pentagonale.'})
f('marthasterias-glacialis', autres_noms=['Étoile épineuse'],
  taille='20 à 50 cm', habitat='Fonds rocheux, bas de l\'estran', region='Manche, Atlantique, Méditerranée',
  criteres=['Grands bras longs et fins', 'Hérissée de grosses épines blanches', 'Gris-vert à brun-rose', 'Bras qui se terminent en pointe relevée'],
  mois=TOUS,
  usages='Sans intérêt culinaire.',
  confusions=['asterias-rubens'],
  distinguer={'asterias-rubens': 'L\'étoile commune est orangée et sans grosses épines.'})
f('asterina-gibbosa', autres_noms=['Étoile bossue'],
  taille='2 à 5 cm', habitat='Sous les pierres et dans les flaques', region='Manche, Atlantique, Méditerranée',
  criteres=['Petite, presque pentagonale', 'Bras très courts', 'Vert olive à orangé', 'Dessus un peu bombé, rugueux'],
  mois=TOUS,
  usages='Sans intérêt culinaire.',
  confusions=['asterias-rubens'],
  distinguer={'asterias-rubens': 'L\'étoile commune a de longs bras bien séparés.'})
f('ophiothrix-fragilis', autres_noms=['Ophiure fragile'],
  taille='Disque de 2 cm, bras de 10 cm', habitat='Sous les pierres, bas de l\'estran', region='Manche, Atlantique, Méditerranée',
  criteres=['Petit disque central bien distinct', 'Cinq bras très fins et épineux', 'Bouge en serpentant', 'Perd facilement un bras'],
  mois=TOUS,
  usages='Sans intérêt culinaire. Très fragile : ne la saisissez pas par un bras.',
  confusions=['asterina-gibbosa'],
  distinguer={'asterina-gibbosa': 'L\'étoile-coussin n\'a pas de disque séparé des bras.'})

# ---------- méduses ----------
f('physalia-physalis', autres_noms=['Physalie', 'Vessie de mer'],
  taille='Flotteur de 10 à 30 cm, filaments de plusieurs mètres', habitat='Échouée sur les plages après les vents d\'ouest', region='Atlantique, parfois Manche',
  criteres=['Flotteur gonflé bleu-violet, comme un ballon', 'Crête rose sur le dessus', 'Filaments bleus très longs', 'Arrive en nombre après les tempêtes'],
  mois=TOUS,
  precaution='Très dangereuse, même échouée et morte : ne la touchez jamais. ' + PIQURE_MEDUSE,
  usages='Signalez sa présence au poste de secours.',
  confusions=['pelagia-noctiluca'],
  distinguer={'pelagia-noctiluca': 'La pélagie est une vraie méduse rose, sans flotteur.'})
f('pelagia-noctiluca', autres_noms=['Méduse mauve'],
  taille='5 à 10 cm', habitat='Pleine eau, échouée sur les plages', region='Méditerranée, Atlantique',
  criteres=['Ombrelle rose-mauve', 'Couverte de petites verrues', 'Huit filaments fins et quatre bras', 'Lumineuse la nuit'],
  mois=ETE,
  precaution='Piqûre très douloureuse. ' + PIQURE_MEDUSE,
  usages='Sans intérêt.',
  confusions=['chrysaora-hysoscella', 'aurelia-aurita'],
  distinguer={'chrysaora-hysoscella': 'La méduse rayonnée porte des rayures brunes en V.',
              'aurelia-aurita': 'L\'aurélie est transparente, avec quatre anneaux.'})
f('cyanea-capillata', autres_noms=['Crinière de lion'],
  taille='20 à 50 cm', habitat='Pleine eau, échouée', region='Manche, Atlantique nord',
  criteres=['Grande ombrelle brun-rouge à jaune', 'Masse de filaments très longs', 'Bras plissés comme des rideaux', 'Surtout en Manche'],
  mois=ETE,
  precaution='Piqûre forte, même échouée. ' + PIQURE_MEDUSE,
  usages='Sans intérêt.',
  confusions=['chrysaora-hysoscella'],
  distinguer={'chrysaora-hysoscella': 'La méduse rayonnée a des rayures brunes nettes en V.'})
f('chrysaora-hysoscella', autres_noms=['Méduse boussole'],
  taille='15 à 30 cm', habitat='Pleine eau, échouée', region='Manche, Atlantique, Méditerranée',
  criteres=['Ombrelle blanc-jaune', 'Seize rayures brunes en V, comme une boussole', 'Longs filaments fins', 'Bord brun'],
  mois=ETE,
  precaution='Piqûre douloureuse. ' + PIQURE_MEDUSE,
  usages='Sans intérêt.',
  confusions=['cyanea-capillata', 'pelagia-noctiluca'],
  distinguer={'cyanea-capillata': 'La cyanée est brun-rouge, sans rayures en V.',
              'pelagia-noctiluca': 'La pélagie est petite, rose et couverte de verrues.'})
f('rhizostoma-pulmo', autres_noms=['Poumon de mer', 'Méduse chou-fleur'],
  taille='30 à 60 cm', habitat='Pleine eau, souvent échouée en été', region='Manche, Atlantique, Méditerranée',
  criteres=['Grosse ombrelle blanche et ferme', 'Bord violet-bleu', 'Bras épais en chou-fleur, pas de filaments', 'Très grande'],
  mois=ETE,
  precaution='Peu urticante, mais évitez de la toucher (yeux, peau sensible).',
  usages='Sans intérêt.',
  confusions=['aurelia-aurita'],
  distinguer={'aurelia-aurita': 'L\'aurélie est fine, transparente, avec quatre anneaux.'})
f('aurelia-aurita', autres_noms=['Méduse lune'],
  taille='10 à 25 cm', habitat='Pleine eau, échouée', region='Toutes les côtes',
  criteres=['Ombrelle plate et transparente', 'Quatre anneaux violets au centre', 'Courtes franges sur le bord', 'Souvent en grand nombre'],
  mois=ETE,
  precaution='Très peu urticante, mais ne la manipulez pas.',
  usages='Sans intérêt.',
  confusions=['rhizostoma-pulmo', 'pelagia-noctiluca'],
  distinguer={'rhizostoma-pulmo': 'Le rhizostome est épais, blanc, avec de gros bras.',
              'pelagia-noctiluca': 'La pélagie est rose et piquante.'})

# ---------- anémones ----------
f('actinia-equina', autres_noms=['Tomate de mer', 'Actinie'],
  taille='3 à 6 cm', habitat='Rochers du haut et du milieu de l\'estran', region='Manche, Atlantique, Méditerranée',
  criteres=['Boule rouge luisante à marée basse', 'Tentacules rouges sortis sous l\'eau', 'Petites perles bleues sous les tentacules', 'Collée à la roche'],
  mois=TOUS,
  usages='Sans intérêt culinaire. Ne l\'arrachez pas : elle en meurt.',
  confusions=['anemonia-viridis'],
  distinguer={'anemonia-viridis': 'L\'anémone verte garde ses longs tentacules verts sortis.'})
f('anemonia-viridis', autres_noms=['Ortie de mer', 'Anémone de mer'],
  taille='5 à 10 cm', habitat='Rochers éclairés et flaques', region='Manche, Atlantique, Méditerranée',
  criteres=['Longs tentacules verts ou gris à bout violet', 'Ne rentre jamais ses tentacules', 'Collée à la roche', 'Collante au toucher'],
  mois=TOUS,
  precaution='Urticante : évitez de la toucher, surtout avec le visage ou les bras.',
  usages='Consommée en beignets en Espagne, mais urticante crue : sans intérêt ici.',
  confusions=['actinia-equina'],
  distinguer={'actinia-equina': 'L\'anémone tomate est une boule rouge à marée basse.'})

# ---------- poissons ----------
f('echiichthys-vipera', autres_noms=['Vive', 'Vive araignée'],
  taille='10 à 15 cm', habitat='Enfouie dans le sable, au bord de l\'eau', region='Manche, Atlantique, Méditerranée',
  criteres=['Petit poisson jaune-beige', 'Enfoui dans le sable, seuls les yeux dépassent', 'Nageoire du dos noire, à épines venimeuses', 'Yeux sur le dessus de la tête'],
  mois=ETE,
  precaution='Piqûre très douloureuse en marchant pieds nus. Portez des chaussures. En cas de piqûre : eau très chaude (40 à 45 °C, sans se brûler) pendant 30 minutes, et le 15 en cas de malaise.',
  usages='Se fait piquer surtout en été, à marée basse, dans l\'eau peu profonde.',
  confusions=['trachinus-draco', 'lipophrys-pholis'],
  distinguer={'trachinus-draco': 'La grande vive est bien plus grande et vit plus au large.',
              'lipophrys-pholis': 'La blennie a une tête ronde et vit dans les flaques de rochers.'})
f('trachinus-draco', autres_noms=['Grande vive'],
  taille='25 à 40 cm', habitat='Fonds de sable, au-delà des basses mers', region='Manche, Atlantique, Méditerranée',
  criteres=['Corps allongé jaune-gris rayé en biais', 'Nageoire du dos noire et épines sur les ouïes, venimeuses', 'Bouche relevée', 'S\'enfouit dans le sable'],
  mois=TOUS,
  precaution='Piqûre très douloureuse, même poisson mort. Mêmes gestes que pour la petite vive.',
  usages='Bonne à manger, mais à manipuler avec des gants épais : coupez les épines.',
  confusions=['echiichthys-vipera'],
  distinguer={'echiichthys-vipera': 'La petite vive dépasse rarement 15 cm et vit au bord de l\'eau.'})
f('lipophrys-pholis', autres_noms=['Cabot', 'Mordocet'],
  taille='10 à 16 cm', habitat='Flaques et fissures des rochers', region='Manche, Atlantique',
  criteres=['Tête ronde, grosses lèvres', 'Pas d\'écailles, peau gluante', 'Marbré de vert et de brun', 'Peut rester hors de l\'eau à marée basse'],
  mois=TOUS,
  usages='Sans intérêt culinaire. Inoffensif.',
  confusions=['echiichthys-vipera'],
  distinguer={'echiichthys-vipera': 'La vive vit enfouie dans le sable, avec une nageoire noire sur le dos.'})
f('octopus-vulgaris', autres_noms=['Pieuvre'],
  taille='50 cm à 1 m, bras compris', habitat='Trous de rochers, bas de l\'estran', region='Atlantique, Méditerranée, Manche ouest',
  criteres=['Huit bras à deux rangées de ventouses', 'Change de couleur et de texture', 'Entrée du terrier entourée de coquilles vides', 'Très discret le jour'],
  mois=TOUS, precaution='Réglementation variable selon les régions (poids minimal, périodes). Un bec peut mordre.',
  usages='Comestible et apprécié. Respectez les petits individus.',
  confusions=['aplysia-punctata'],
  distinguer={'aplysia-punctata': 'Le lièvre de mer est une limace sans bras.'})
