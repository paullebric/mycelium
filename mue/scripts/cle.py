# Clé de Mue (reptiles et amphibiens) : écrit mue/data/cle.json et mue/data/reponses_courtes.json.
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


# ---------- tortues ----------
tortues_eau = Q('tortues-eau', 'Tête et carapace ?',
  ('Tache rouge ou jaune vif derrière l\'œil ; souvent au soleil sur un tronc, dans les parcs', 'Tache rouge à l\'œil', 'trachemys-scripta'),
  ('Carapace et peau noires constellées de petits points jaunes', 'Points jaunes', 'emys-orbicularis'),
  ('Carapace olive à brune, cou rayé de lignes jaunes à orange ; Sud', 'Cou rayé', 'mauremys-leprosa'),
  aide='La tortue de Floride est introduite et envahissante : ne la relâchez jamais dans la nature.')
tortues = Q('tortues', 'Forme de la carapace et milieu ?',
  ('Bombée et haute, écailles jaunes et noires ; tortue terrestre du Var et de Corse', 'Bombée, terrestre', 'testudo-hermanni'),
  ('Plate ; tortue d\'eau, dans les mares et les rivières', 'Plate, aquatique', tortues_eau),
  groupe='Tortues')

# ---------- serpents et lézards sans pattes ----------
viperes = Q('viperes', 'Museau, taille et région ?',
  ('Museau nettement retroussé ; Sud, Centre et Ouest', 'Museau retroussé', 'vipera-aspis'),
  ('Museau plat, zigzag noir continu sur le dos ; Nord, Massif central, Alpes', 'Zigzag continu', 'vipera-berus'),
  ('Petite (moins de 50 cm), zigzag bordé de noir ; prairies d\'altitude du Sud-Est', 'Petite, Sud-Est', 'vipera-ursinii'),
  ('Petite, motif variable ; Pays basque', 'Pays basque', 'vipera-seoanei'),
  aide='Ne vous approchez jamais à moins de deux mètres d\'un serpent. En cas de morsure : restez calme, ne posez pas de garrot, appelez le 15.',
  groupe='Vipères')
couleuvres_eau = Q('couleuvres-eau', 'Dessin derrière la tête et sur le dos ?',
  ('Collier jaune ou blanc bordé de noir derrière la tête ; corps gris-vert', 'Collier clair', 'natrix-helvetica'),
  ('Zigzag sombre comme une vipère, mais pupille ronde ; souvent dans l\'eau', 'Zigzag, pupille ronde', 'natrix-maura'),
  ('Damier de taches sombres, museau pointu ; rare, bords de lacs de l\'Est', 'Damier', 'natrix-tessellata'))
grandes_couleuvres = Q('grandes-couleuvres', 'Couleur et dessin ?',
  ('Noire barrée de jaune vif ; très rapide', 'Noire et jaune', 'hierophis-viridiflavus'),
  ('Brun-olive uniforme, petits points blancs ; grimpe aux arbres', 'Brun-olive uni', 'zamenis-longissimus'),
  ('Deux bandes sombres sur le dos (jeune : dessin en échelle) ; Sud', 'Deux bandes', 'zamenis-scalaris'),
  ('Très grande, gris-olive, gros yeux sous des sourcils saillants ; Sud', 'Sourcils saillants', 'malpolon-monspessulanus'),
  aide='La couleuvre de Montpellier a un venin à l\'arrière de la bouche : ne la manipulez jamais.')
coronelles = Q('coronelles', 'Tête et dessous ?',
  ('Bande sombre de la narine à l\'œil ; dos brun à taches par paires', 'Bande à l\'œil', 'coronella-austriaca'),
  ('Dessous en damier rouge et noir ; Sud-Ouest', 'Dessous en damier', 'coronella-girondica'),
  groupe='Coronelles')
couleuvres = Q('couleuvres', 'Où et comment est-elle ?',
  ('Dans ou près de l\'eau', 'Près de l\'eau', couleuvres_eau),
  ('Grande (plus d\'un mètre adulte), terrestre', 'Grande, terrestre', grandes_couleuvres),
  ('Petite et mince, tête peu distincte du cou', 'Petite, mince', coronelles),
  groupe='Couleuvres')
serpents = Q('serpents', 'Pupille et forme de la tête ?',
  ('Pupille verticale (en fente), tête triangulaire bien distincte du cou', 'Pupille en fente', viperes),
  ('Pupille ronde, tête ovale', 'Pupille ronde', couleuvres),
  aide='Regardez la pupille sur une photo zoomée, jamais de près. Toutes les vipères ont la pupille en fente ; aucune couleuvre de France.')
sans_pattes = Q('sans-pattes', 'Paupières et corps ?',
  ('Lézard luisant, petit, paupières mobiles ; queue qui se casse', 'Luisant, paupières', 'anguis-fragilis'),
  ('Minuscules pattes à trois doigts ; corps très allongé, rayé ; Sud', 'Minuscules pattes', 'chalcides-striatus'),
  ('Serpent : pas de paupières, langue fourchue, écailles mates', 'Serpent', serpents))

# ---------- lézards ----------
geckos = Q('geckos', 'Taille et peau ?',
  ('Gros et trapu, rangées de tubercules, lamelles sous tout le doigt', 'Gros, tubercules', 'tarentola-mauritanica'),
  ('Plus petit, rosé et translucide, griffes visibles au bout des doigts', 'Rosé, translucide', 'hemidactylus-turcicus'),
  ('Minuscule, peau lisse ; Corse et îles de Provence', 'Minuscule, Corse', 'euleptes-europaea'),
  groupe='Geckos')
verts = Q('lezards-verts', 'Taille et dessin ?',
  ('Vert vif, 30 à 40 cm ; gorge bleue chez le mâle au printemps', 'Vert vif, gorge bleue', 'lacerta-bilineata'),
  ('Très grand (50 à 70 cm), taches bleues sur les flancs ; Sud', 'Très grand, ocelles', 'timon-lepidus'),
  ('Trapu ; mâle aux flancs verts, dos brun à bande claire ; Nord-Est', 'Trapu, dos brun', 'lacerta-agilis'))
corse = Q('lezards-corse', 'Dessin, milieu et taille ?',
  ('Dos vert-brun finement réticulé ; très commun', 'Réticulé, commun', 'podarcis-tiliguerta'),
  ('Tête aplatie, réseau noir serré ; montagne', 'Montagne, tête plate', 'archaeolacerta-bedriagae'),
  ('Minuscule, brun foncé, écailles carénées', 'Minuscule', 'algyroides-fitzingeri'),
  ('Vert à dos rayé ; côtes et villes', 'Vert, rayé', 'podarcis-siculus'))
pyrenees = Q('lezards-pyrenees', 'Où dans les Pyrénées ?',
  ('Hautes-Pyrénées, au-dessus de 1 800 m', 'Hautes-Pyrénées', 'iberolacerta-bonnali'),
  ('Val d\'Aran et Haute-Garonne', 'Val d\'Aran', 'iberolacerta-aranica'),
  ('Ariège, près de l\'Andorre', 'Ariège', 'iberolacerta-aurelioi'),
  aide='Ces trois lézards de montagne se ressemblent beaucoup : la localité compte autant que l\'aspect.')
psammodromes = Q('psammodromes', 'Taille et milieu ?',
  ('Assez grand, deux lignes claires, queue très longue ; garrigues', 'Grand, garrigue', 'psammodromus-algirus'),
  ('Petit, rayé ; sables du littoral méditerranéen', 'Petit, sables', 'psammodromus-edwarsianus'))
courants = Q('lezards-courants', 'Milieu et silhouette ?',
  ('Sur les murs et les rochers ; queue longue, gorge tachée ; partout', 'Murs, partout', 'podarcis-muralis'),
  ('Dos rayé de lignes claires ; Roussillon et Languedoc', 'Rayé, Roussillon', 'podarcis-liolepis'),
  ('Trapu, tête courte ; prairies humides, tourbières, montagne', 'Trapu, humide', 'zootoca-vivipara'),
  ('Écailles du dos rugueuses, queue très longue ; Midi', 'Rugueux, Midi', psammodromes))
petits = Q('petits-lezards', 'Où l\'avez-vous vu ?',
  ('En Corse', 'Corse', corse),
  ('Dans les Pyrénées, en haute montagne', 'Pyrénées', pyrenees),
  ('Ailleurs', 'Ailleurs', courants))
lezards = Q('lezards', 'Doigts et couleur ?',
  ('Doigts élargis en lamelles adhésives ; sur les murs, souvent la nuit (gecko)', 'Gecko', geckos),
  ('Grand lézard vert', 'Grand, vert', verts),
  ('Petit lézard brun, gris ou vert-brun', 'Petit, brun', petits),
  groupe='Lézards')

reptiles = Q('reptiles', 'Carapace ou pattes ?',
  ('Une carapace', 'Carapace', tortues),
  ('Pas de pattes, ou presque', 'Sans pattes', sans_pattes),
  ('Quatre pattes', 'Quatre pattes', lezards),
  groupe='Reptiles')

# ---------- amphibiens à queue ----------
salamandres = Q('salamandres', 'Couleur et région ?',
  ('Noire tachée de jaune vif ; continent', 'Noire et jaune', 'salamandra-salamandra'),
  ('Noire unie ; Alpes en altitude', 'Noire unie', 'salamandra-atra'),
  ('Noire tachée de jaune ; Corse', 'Corse', 'salamandra-corsica'),
  aide='La peau des salamandres sécrète un venin irritant : ne les touchez pas, lavez-vous les mains si c\'est arrivé.', groupe='Salamandres')
grands_tritons = Q('grands-tritons', 'Couleur du dos ?',
  ('Noir, ventre jaune-orange taché de noir ; crête dentelée chez le mâle', 'Noir, ventre orange', 'triturus-cristatus'),
  ('Marbré de vert et de noir', 'Marbré de vert', 'triturus-marmoratus'))
tritons_clairs = Q('tritons-ventre-clair', 'Pattes et queue du mâle ?',
  ('Pattes arrière palmées de noir, petit filament au bout de la queue', 'Filament à la queue', 'lissotriton-helveticus'),
  ('Ventre taché, haute crête ondulée sur le dos ; Nord', 'Crête ondulée', 'lissotriton-vulgaris'))
tritons = Q('tritons', 'Taille et ventre ?',
  ('Grand (12 à 18 cm)', 'Grand', grands_tritons),
  ('Petit, ventre orange vif sans taches', 'Ventre orange uni', 'ichthyosaura-alpestris'),
  ('Petit, ventre clair ou taché', 'Ventre clair', tritons_clairs),
  groupe='Tritons')
torrents = Q('tritons-torrents', 'Région ?',
  ('Pyrénées : peau rugueuse brune, ligne jaune sur le dos', 'Pyrénées', 'calotriton-asper'),
  ('Corse', 'Corse', 'euproctus-montanus'))
urodeles = Q('urodeles', 'Peau et milieu ?',
  ('Peau noire et jaune ou noire unie, à terre, souvent les nuits de pluie', 'Noire et jaune', salamandres),
  ('Dans les mares au printemps (triton)', 'Triton de mare', tritons),
  ('Dans les torrents de montagne', 'Torrent', torrents),
  ('Dans les grottes, doigts palmés aplatis ; Alpes-Maritimes', 'Grotte', 'speleomantes-strinatii'),
  groupe='Tritons et salamandres')

# ---------- amphibiens sans queue ----------
bufos = Q('crapauds-bruns', 'Peau et région ?',
  ('Verrues arrondies ; Nord et Est', 'Nord et Est', 'bufo-bufo'),
  ('Verrues pointues comme des épines ; Ouest et Sud', 'Ouest et Sud', 'bufo-spinosus'),
  aide='Les deux crapauds communs se ressemblent beaucoup : la région aide.')
verts_jaunes = Q('crapauds-colores', 'Dessin du dos ?',
  ('Fine ligne jaune au milieu du dos', 'Ligne jaune', 'epidalea-calamita'),
  ('Grandes taches vertes sur fond clair', 'Taches vertes', 'bufotes-viridis'))
pupille_v = Q('crapauds-pupille-verticale', 'Taille et signes ?',
  ('Petit (5 cm), le mâle porte les œufs sur ses pattes arrière', 'Mâle porteur d\'œufs', 'alytes-obstetricans'),
  ('Éperon noir tranchant sous les pattes arrière ; dunes et sables du Sud', 'Éperon noir, Sud', 'pelobates-cultripes'),
  ('Éperon clair, bosse sur la tête ; Est, très rare', 'Est, très rare', 'pelobates-fuscus'),
  ('Petit et élancé, points verts sur le dos', 'Points verts', 'pelodytes-punctatus'))
crapauds = Q('crapauds', 'Couleur et pupille ?',
  ('Gros, brun, yeux cuivrés à pupille horizontale', 'Gros, brun', bufos),
  ('Dos marqué de jaune ou de vert', 'Jaune ou vert', verts_jaunes),
  ('Pupille verticale (en fente)', 'Pupille en fente', pupille_v),
  ('Petit, ventre jaune vif taché de noir', 'Ventre jaune', 'bombina-variegata'),
  aide='La peau des crapauds est toxique : ne les portez pas à la bouche, lavez-vous les mains après.', groupe='Crapauds')
rainettes = Q('rainettes', 'Bande sombre sur le flanc ?',
  ('Va de l\'œil jusqu\'à l\'aine', 'Jusqu\'à l\'aine', 'hyla-arborea'),
  ('S\'arrête à l\'épaule ; Sud', 'S\'arrête à l\'épaule', 'hyla-meridionalis'),
  ('Petites taches sombres ; Corse', 'Corse', 'hyla-sarda'),
  groupe='Rainettes')
brunes = Q('grenouilles-brunes', 'Pattes, museau et milieu ?',
  ('Trapue, pattes moyennes ; partout, pond très tôt', 'Trapue, partout', 'rana-temporaria'),
  ('Pattes arrière très longues, sauts immenses', 'Pattes très longues', 'rana-dalmatina'),
  ('Museau pointu, mâle bleuté au printemps ; Nord-Est, rare', 'Museau pointu', 'rana-arvalis'),
  ('Petite, torrents des Pyrénées', 'Torrents pyrénéens', 'rana-pyrenaica'),
  groupe='Grenouilles brunes')
vertes = Q('grenouilles-vertes', 'Taille, couleur et région ?',
  ('Grande, vert-gris à brun, chant comme un rire', 'Grande, rire', 'pelophylax-ridibundus'),
  ('Petite, vert vif, cuisses jaunes', 'Petite, vert vif', 'pelophylax-lessonae'),
  ('Moyenne, vert à vert-brun ; la plus commune', 'La plus commune', 'pelophylax-esculentus'),
  ('Vert-brun ; Sud-Ouest et Languedoc', 'Sud-Ouest', 'pelophylax-perezi'),
  aide='Les grenouilles vertes s\'hybrident : même les spécialistes les distinguent surtout au chant.', groupe='Grenouilles vertes')
discoglosses = Q('discoglosses', 'Région ?',
  ('Roussillon et Languedoc', 'Roussillon', 'discoglossus-pictus'),
  ('Corse', 'Corse', 'discoglossus-sardus'))
grenouilles = Q('grenouilles', 'Couleur et taille ?',
  ('Brune avec un masque sombre derrière l\'œil', 'Masque brun', brunes),
  ('Verte ou vert-brun, yeux rapprochés, toujours près de l\'eau', 'Verte', vertes),
  ('Énorme (jusqu\'à 20 cm), tympan très grand', 'Énorme', 'lithobates-catesbeianus'),
  ('Taches rondes cerclées de clair, pupille en forme de cœur', 'Pupille en cœur', discoglosses),
  groupe='Grenouilles')
anoures = Q('anoures', 'Peau et silhouette ?',
  ('Peau verruqueuse et sèche, marche plus qu\'elle ne saute (crapaud)', 'Crapaud', crapauds),
  ('Doigts terminés par des ventouses ; grimpe dans les buissons', 'Ventouses', rainettes),
  ('Peau lisse, grands bonds (grenouille)', 'Grenouille', grenouilles),
  ('Aplatie, griffes noires aux pattes arrière, ne sort jamais de l\'eau', 'Toujours dans l\'eau', 'xenopus-laevis'),
  groupe='Grenouilles et crapauds')

amphibiens = Q('amphibiens', 'A-t-il une queue (adulte) ?',
  ('Oui : triton ou salamandre', 'Avec queue', urodeles),
  ('Non : grenouille, crapaud ou rainette', 'Sans queue', anoures),
  groupe='Amphibiens')

racine = Q('racine', 'Écailles ou peau nue ?',
  ('Peau sèche couverte d\'écailles, ou carapace', 'Écailles', reptiles),
  ('Peau nue, lisse ou verruqueuse, souvent humide', 'Peau nue', amphibiens),
  aide='Presque tous les reptiles et amphibiens de France sont protégés : observez et photographiez sans toucher ni déplacer.')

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
