# Clé d'Estran (pêche à pied) : écrit estran/data/cle.json et estran/data/reponses_courtes.json.
# Même format que la clé de mycélium : {id, question, aide?, groupe?, options: [{reponse, suite}]}.
import json, os

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, '..', 'data')
COURTES = {}


def Q(id, question, *options, aide=None, groupe=None):
    n = {'id': id, 'question': question}
    if aide: n['aide'] = aide
    if groupe: n['groupe'] = groupe
    n['options'] = [{'reponse': r, 'suite': s if isinstance(s, dict) else {'espece': s}} for r, _, s in options]
    COURTES[id] = [c for _, c, _ in options]
    return n


# ---------- coquillages à deux valves ----------
couteaux = Q('couteaux', 'Forme du couteau ?',
  ('Long (12 à 20 cm) et bien droit', 'Long et droit', 'ensis-siliqua'),
  ('Légèrement courbé, plus court', 'Courbé', 'ensis-ensis'),
  ('Droit, bouts coupés carrés, un sillon le long d\'un bord', 'Bouts carrés', 'solen-marginatus'),
  aide='On le repère au trou en forme de serrure dans le sable : une pincée de sel le fait remonter.')
peignes = Q('peignes', 'Taille et oreillettes ?',
  ('Grande (plus de 10 cm), une valve plate et une bombée', 'Grande', 'pecten-maximus'),
  ('Petit, côtes rugueuses, oreillettes très inégales', 'Oreillettes inégales', 'mimachlamys-varia'),
  ('Petit, côtes lisses, oreillettes presque égales', 'Oreillettes égales', 'aequipecten-opercularis'),
  groupe='Coquilles en éventail')
moules = Q('moules', 'Où êtes-vous ?',
  ('Manche ou Atlantique', 'Manche, Atlantique', 'mytilus-edulis'),
  ('Méditerranée', 'Méditerranée', 'mytilus-galloprovincialis'),
  aide='Les deux moules se ressemblent beaucoup et se croisent sur la côte atlantique : la mer suffit à les séparer.')
huitres = Q('huitres', 'Forme de l\'huître ?',
  ('Allongée, creuse et très irrégulière', 'Creuse', 'magallana-gigas'),
  ('Ronde et plate, écailles fines', 'Ronde et plate', 'ostrea-edulis'))
fixes = Q('bivalves-fixes', 'À quoi ressemble-t-il ?',
  ('Bleu-noir, allongé, attaché par des fils', 'Moule', moules),
  ('Huître, collée à la roche', 'Huître', huitres),
  ('Très grand (jusqu\'à 1 m) en jambon, planté dans le sable', 'Très grand', 'pinna-nobilis'),
  ('Brun, en forme de datte, caché dans un trou de la roche', 'Dans la roche', 'lithophaga-lithophaga'))
palourdes = Q('palourdes', 'Dessin de la coquille ?',
  ('Fins croisillons très nets, couleurs ternes', 'Croisillons nets', 'ruditapes-decussatus'),
  ('Croisillons, couleurs et motifs très variables', 'Motifs variables', 'ruditapes-philippinarum'),
  ('Lisse et dorée, fines stries concentriques', 'Lisse et dorée', 'polititapes-aureus'),
  aide='Les deux palourdes se croisent : chez l\'européenne, les deux siphons sont séparés jusqu\'à la base.')
lisses = Q('bivalves-lisses', 'Taille et forme ?',
  ('Grand (6 à 10 cm), ovale, brun-roux brillant', 'Grand, brillant', 'callista-chione'),
  ('Rond et épais, marbré en zigzag', 'Rond, marbré', 'glycymeris-glycymeris'),
  ('Petit triangle allongé, bord intérieur dentelé', 'Petit triangle', 'donax-trunculus'),
  ('Épais, blanc-crème, en triangle arrondi', 'Blanc, épais', 'spisula-solida'),
  ('Fin, plat, blanc-gris, dans la vase', 'Fin et plat', 'scrobicularia-plana'),
  ('Ovale, entrouvert d\'où sort un gros siphon', 'Entrouvert', 'mya-arenaria'))
ronds = Q('bivalves-ronds', 'Surface de la coquille ?',
  ('Côtes en rayons, profil en cœur', 'Côtes en rayons', 'cerastoderma-edule'),
  ('Lamelles en cercles, rugueuses et épaisses', 'Lamelles rugueuses', 'venus-verrucosa'),
  ('Fins croisillons ou dessin coloré', 'Croisillons', palourdes),
  ('Lisse ou presque', 'Lisse', lisses))
bivalves = Q('bivalves', 'Forme du coquillage ?',
  ('Allongé comme un manche de couteau', 'Couteau', couteaux),
  ('En éventail avec deux oreillettes', 'Éventail', peignes),
  ('Fixé à la roche ou de forme irrégulière', 'Fixé', fixes),
  ('Arrondi, enfoui dans le sable ou la vase', 'Arrondi, enfoui', ronds),
  groupe='Coquillages à deux valves')

# ---------- coquillages d'une seule pièce ----------
chapeaux = Q('chapeaux', 'Forme exacte ?',
  ('Cône pointu, collé au rocher', 'Cône', 'patella-vulgata'),
  ('Grand cône aux côtes très marquées, bord en étoile ; Méditerranée', 'Côtes en étoile', 'patella-ferruginea'),
  ('Oreille plate et nacrée, rangée de petits trous', 'Oreille à trous', 'haliotis-tuberculata'),
  ('Petit sabot avec une cloison dedans, empilés en chaîne', 'Sabot en chaîne', 'crepidula-fornicata'))
gibbules = Q('gibbules', 'Dessin et ouverture ?',
  ('Épaisse, lignes en zigzag, une dent dans l\'ouverture', 'Zigzag, une dent', 'phorcus-lineatus'),
  ('Rayures obliques, trou bien ouvert sous la coquille', 'Trou dessous', 'steromphala-umbilicalis'))
petites_spirales = Q('petites-spirales', 'Forme et couleur ?',
  ('Toupie à reflets nacrés', 'Toupie nacrée', gibbules),
  ('Gris-noir, pointe courte, ouverture ronde', 'Gris-noir', 'littorina-littorea'),
  ('Ronde et aplatie, jaune ou olive, sur les algues', 'Ronde, sur algues', 'littorina-obtusata'),
  ('Épaisse, blanche à jaune, ouverture avec un petit canal', 'Épaisse, blanche', 'nucella-lapillus'),
  ('Quadrillée en relief, pointue', 'Quadrillée', 'tritia-reticulata'))
grandes_spirales = Q('grandes-spirales', 'Forme de la coquille ?',
  ('Spirale haute, beige, grande ouverture ; Manche et Atlantique', 'Spirale beige', 'buccinum-undatum'),
  ('Trapue, bandes sombres, épines courtes ; Méditerranée', 'Trapue, bandes', 'hexaplex-trunculus'),
  ('Longue pointe en bas et épines ; Méditerranée', 'Longue pointe', 'bolinus-brandaris'),
  ('Très grande (plus de 20 cm) ; Méditerranée', 'Très grande', 'charonia-lampas'))
gasteropodes = Q('gasteropodes', 'Forme ?',
  ('En chapeau ou en oreille, sans spirale', 'Chapeau', chapeaux),
  ('Spirale, petite (moins de 4 cm)', 'Petite spirale', petites_spirales),
  ('Spirale, grande (plus de 5 cm)', 'Grande spirale', grandes_spirales),
  ('Animal mou sans coquille visible, qui lâche de l\'encre violette', 'Sans coquille', 'aplysia-punctata'),
  groupe='Coquillages d\'une pièce')

# ---------- crabes, crevettes et autres crustacés ----------
crabes = Q('crabes', 'Carapace et pattes ?',
  ('Grand, ovale, brun-rouge, bord festonné, pinces à bouts noirs', 'Brun-rouge, ovale', 'cancer-pagurus'),
  ('Bombé et épineux, longues pattes fines', 'Épineux', 'maja-brachydactyla'),
  ('Yeux rouges, poils, dernières pattes en palette', 'Yeux rouges', 'necora-puber'),
  ('Vert-olive, cinq dents de chaque côté des yeux', 'Vert-olive', 'carcinus-maenas'),
  ('Petits crabes', 'Petit', None),  # remplacé plus bas
  groupe='Crabes')
petits_crabes = Q('petits-crabes', 'Où et comment ?',
  ('Carré et marbré, très rapide, en haut des rochers', 'Carré, rapide', 'pachygrapsus-marmoratus'),
  ('Plat, larges pinces poilues, sous les pierres', 'Plat, poilu', 'porcellana-platycheles'),
  ('Logé dans une coquille vide', 'Dans une coquille', 'pagurus-bernhardus'))
crabes['options'][4]['suite'] = petits_crabes
longs = Q('crustaces-longs', 'Taille et pinces ?',
  ('Grand, grosses pinces, bleu foncé', 'Grosses pinces', 'homarus-gammarus'),
  ('Grand, antennes énormes, pas de grosses pinces', 'Grandes antennes', 'palinurus-elephas'),
  ('Petit, aplati, longues pinces, queue repliée dessous', 'Queue repliée', 'galathea-squamifera'),
  ('Crevette transparente rayée, pointe dentelée sur la tête', 'Crevette rayée', 'palaemon-serratus'),
  ('Crevette grise couleur sable, sans pointe sur la tête', 'Crevette grise', 'crangon-crangon'))
fixes_crus = Q('crustaces-fixes', 'Forme ?',
  ('Petits cônes blancs serrés sur la roche', 'Petits cônes', 'semibalanus-balanoides'),
  ('Pied charnu en griffe, rochers battus par les vagues', 'Pied en griffe', 'pollicipes-pollicipes'),
  ('Long pied souple, sur du bois flotté échoué', 'Long pied', 'lepas-anatifera'))
sauteurs = Q('crustaces-sauteurs', 'Lequel ?',
  ('Petit, saute dans les algues échouées', 'Il saute', 'talitrus-saltator'),
  ('Gros cloporte rapide sur les rochers', 'Gros cloporte', 'ligia-oceanica'))
crustaces = Q('crustaces', 'Forme du corps ?',
  ('Crabe (carapace large et pinces)', 'Crabe', crabes),
  ('Allongé avec une queue : homard, crevette…', 'Avec une queue', longs),
  ('Fixé à la roche ou au bois, dans une coquille', 'Fixé', fixes_crus),
  ('Petit, en haut de la plage ou dans la laisse de mer', 'Haut de plage', sauteurs),
  groupe='Crustacés')

# ---------- autres animaux ----------
oursins = Q('oursins', 'Piquants et couleur ?',
  ('Violets ou verts, creuse la roche', 'Violet', 'paracentrotus-lividus'),
  ('Petit, vert, piquants courts à bout violet', 'Petit, vert', 'psammechinus-miliaris'),
  ('Noir mat ; Méditerranée', 'Noir', 'arbacia-lixula'),
  ('Piquants très longs et fins ; Méditerranée', 'Très longs piquants', 'centrostephanus-longispinus'),
  aide='Seul l\'oursin violet se récolte, et pas partout : vérifiez les dates d\'ouverture de votre département.')
etoiles = Q('etoiles', 'Forme des bras ?',
  ('Cinq bras orangés, assez souples', 'Orangée', 'asterias-rubens'),
  ('Grands bras gris-vert hérissés d\'épines', 'Épineuse', 'marthasterias-glacialis'),
  ('Petite, presque pentagonale, comme un coussin', 'Coussin', 'asterina-gibbosa'),
  ('Bras très fins et cassants autour d\'un petit disque', 'Bras fins', 'ophiothrix-fragilis'))
meduses = Q('meduses', 'Aspect ?',
  ('Flotteur bleu-violet gonflé comme un ballon', 'Flotteur bleu', 'physalia-physalis'),
  ('Petite, rose-mauve, couverte de verrues', 'Rose, verrues', 'pelagia-noctiluca'),
  ('Grande, brun-rouge, nombreux longs filaments', 'Brun-rouge', 'cyanea-capillata'),
  ('Rayures brunes en V sur le dessus', 'Rayures en V', 'chrysaora-hysoscella'),
  ('Grosse, blanche, bord violet, bras épais sans filaments', 'Blanche, bord violet', 'rhizostoma-pulmo'),
  ('Transparente, quatre anneaux au centre', 'Quatre anneaux', 'aurelia-aurita'),
  aide='Même échouée et morte, une méduse peut encore piquer : ne la touchez pas.', groupe='Méduses')
anemones = Q('anemones', 'Forme ?',
  ('Boule rouge luisante, tentacules rentrés à marée basse', 'Boule rouge', 'actinia-equina'),
  ('Longs tentacules verts à bout violet, toujours sortis', 'Longs tentacules', 'anemonia-viridis'))
vives = Q('vives', 'Taille et lieu ?',
  ('Petite (10 à 15 cm), enfouie dans le sable du bord', 'Petite', 'echiichthys-vipera'),
  ('Grande (30 cm et plus), plus au large', 'Grande', 'trachinus-draco'),
  aide='Une piqûre de vive est très douloureuse : trempez le pied dans de l\'eau très chaude (sans se brûler) et appelez le 15 si besoin.')
poissons = Q('poissons', 'Lequel ?',
  ('Enfoui dans le sable, nageoire noire sur le dos', 'Nageoire noire', vives),
  ('Tête ronde, sans écailles, dans les flaques', 'Tête ronde', 'lipophrys-pholis'))
autres = Q('autres', 'Quel genre d\'animal ?',
  ('Oursin (boule à piquants)', 'Oursin', oursins),
  ('Étoile de mer', 'Étoile', etoiles),
  ('Méduse ou flotteur gélatineux', 'Méduse', meduses),
  ('Anémone (fleur molle collée à la roche)', 'Anémone', anemones),
  ('Poisson', 'Poisson', poissons),
  ('Pieuvre à huit bras', 'Pieuvre', 'octopus-vulgaris'),
  groupe='Autres animaux')

# ---------- algues et plantes ----------
plantes = Q('plantes', 'Aspect ?',
  ('Tiges charnues en petits segments, prés salés', 'Tiges en segments', 'salicornia-europaea'),
  ('Feuilles charnues découpées, odeur forte, falaises', 'Feuilles charnues', 'crithmum-maritimum'),
  ('Longues herbes en ruban vert, en herbier sous l\'eau', 'Herbier', 'zostera-marina'))
flotteurs = Q('brunes-flotteurs', 'Flotteurs ?',
  ('Par paires, de part et d\'autre d\'une nervure', 'Par paires', 'fucus-vesiculosus'),
  ('Un à un en chapelet, longues lanières sans nervure', 'En chapelet', 'ascophyllum-nodosum'),
  ('Petits flotteurs ronds sur des branches fines', 'Petits ronds', 'sargassum-muticum'))
lanieres = Q('brunes-lanieres', 'Forme ?',
  ('Bord en dents de scie', 'Bord denté', 'fucus-serratus'),
  ('Petite, en gouttière, tout en haut des rochers', 'En gouttière', 'pelvetia-canaliculata'),
  ('Très longues lanières plates partant d\'un petit bouton', 'Longues lanières', 'himanthalia-elongata'))
lames = Q('brunes-lames', 'Forme de la lame ?',
  ('Découpée en doigts', 'En doigts', 'laminaria-digitata'),
  ('Entière, longue et ondulée sur les bords', 'Ondulée', 'saccharina-latissima'),
  ('Nervure au milieu, lame découpée en ailes', 'Nervure, découpée', 'undaria-pinnatifida'),
  ('Nervure au milieu, lame entière', 'Nervure, entière', 'alaria-esculenta'))
brunes = Q('algues-brunes', 'Forme ?',
  ('Avec des flotteurs (petites bulles)', 'Flotteurs', flotteurs),
  ('En lanières, sans flotteurs', 'Lanières', lanieres),
  ('Grande lame large', 'Grande lame', lames))
rouges = Q('algues-rouges', 'Forme ?',
  ('Lames plates rouge sombre, en éventail', 'Lames plates', 'palmaria-palmata'),
  ('Fine membrane violacée et transparente', 'Membrane fine', 'porphyra-umbilicalis'),
  ('Petite touffe frisée, reflets bleutés sous l\'eau', 'Touffe frisée', 'chondrus-crispus'),
  ('Rose, dure et calcaire, en petits articles', 'Calcaire', 'corallina-officinalis'))
algues = Q('algues', 'Couleur ?',
  ('Vert vif, fine comme une feuille de salade', 'Verte', 'ulva-lactuca'),
  ('Brune, olive ou dorée', 'Brune', brunes),
  ('Rouge, rose ou violette', 'Rouge', rouges),
  ('Plante à tiges ou à feuilles (avec racines)', 'Plante', plantes),
  aide='Coupez les algues au-dessus du pied sans les arracher : elles repoussent.', groupe='Algues et plantes')

racine = Q('racine', 'Qu\'avez-vous trouvé ?',
  ('Coquillage à deux valves', 'Deux valves', bivalves),
  ('Coquillage d\'une seule pièce', 'Une pièce', gasteropodes),
  ('Crabe, crevette ou autre carapace', 'Carapace', crustaces),
  ('Autre animal : oursin, étoile, méduse, poisson…', 'Autre animal', autres),
  ('Algue ou plante', 'Algue, plante', algues),
  aide='Avant de ramasser, vérifiez que la zone de pêche est ouverte (biotoxines) et respectez les tailles minimales.')

liste = [l.split('\t')[0] for l in open(os.path.join(DATA, 'liste.tsv'), encoding='utf8') if l.strip() and not l.startswith('#')]
vues, ids = [], []
def parcours(n):
    if 'espece' in n: vues.append(n['espece']); return
    ids.append(n['id'])
    for o in n['options']: parcours(o['suite'])
parcours(racine)
manque = set(liste) - set(vues); doubles = {v for v in vues if vues.count(v) > 1}; inconnues = set(vues) - set(liste)
assert not manque and not doubles and not inconnues, (manque, doubles, inconnues)
assert len(ids) == len(set(ids))
json.dump(racine, open(os.path.join(DATA, 'cle.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
json.dump(COURTES, open(os.path.join(DATA, 'reponses_courtes.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(f'clé : {len(vues)} espèces, {len(ids)} questions, {max(len(v) for v in COURTES.values())} réponses au plus')
