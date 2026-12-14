# Clé de Sente (mammifères) : écrit sente/data/cle.json et sente/data/reponses_courtes.json.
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


# ---------- ongulés ----------
cervides = Q('cervides', 'Taille, pelage et bois ?',
  ('Très grand (1,2 à 1,5 m au garrot), bois très ramifiés ; brame en automne', 'Très grand', 'cervus-elaphus'),
  ('Petit (70 cm), fesses blanches ; bois courts à trois pointes', 'Petit, fesses blanches', 'capreolus-capreolus'),
  ('Pelage tacheté de blanc en été, bois aplatis en palette', 'Bois en palette', 'dama-dama'),
  ('Taille moyenne, pelage taché, bois peu ramifiés ; quelques forêts (introduit)', 'Taché, bois simples', 'cervus-nippon'),
  groupe='Cerfs et chevreuil')
chamois = Q('chamois', 'Où l\'avez-vous vu ?',
  ('Alpes, Jura, Vosges', 'Alpes, Jura', 'rupicapra-rupicapra'),
  ('Pyrénées', 'Pyrénées', 'rupicapra-pyrenaica'),
  aide='Chamois et isard se ressemblent beaucoup : la montagne où vous êtes suffit à les séparer.')
bovides = Q('bovides', 'Forme des cornes ?',
  ('Petites cornes en crochet, masque noir et blanc sur la tête', 'En crochet', chamois),
  ('Grandes cornes annelées en arc vers l\'arrière ; haute montagne', 'Grandes, en arc', 'capra-ibex'),
  ('Cornes enroulées en spirale (mâle), tache claire sur le flanc', 'En spirale', 'ovis-gmelini'))
ongules = Q('ongules', 'Bois, cornes ou groin ?',
  ('Bois ramifiés qui tombent chaque hiver (mâle) ; femelle sans bois', 'Bois', cervides),
  ('Cornes permanentes, creuses, chez les deux sexes', 'Cornes', bovides),
  ('Groin, pelage sombre et raide ; défenses chez le mâle', 'Groin', 'sus-scrofa'),
  aide='Le sanglier peut charger s\'il est blessé ou avec ses petits : ne l\'approchez jamais.', groupe='Ongulés')

# ---------- carnivores et autres animaux moyens ----------
chiens = Q('canides', 'Pelage, queue et taille ?',
  ('Roux, queue touffue au bout blanc', 'Roux', 'vulpes-vulpes'),
  ('Grand, gris-fauve, queue droite et pendante, masque clair', 'Grand, gris', 'canis-lupus'),
  ('Trapu, pattes courtes, masque sombre comme un raton', 'Masque sombre', 'nyctereutes-procyonoides'),
  groupe='Canidés')
chats = Q('felides', 'Oreilles, queue et pelage ?',
  ('Grand, oreilles à pinceaux noirs, queue très courte', 'Pinceaux aux oreilles', 'lynx-lynx'),
  ('Tigré, queue épaisse annelée à bout noir arrondi', 'Tigré, queue épaisse', 'felis-silvestris'),
  ('Corps taché, très longue queue annelée, museau fin', 'Queue annelée', 'genetta-genetta'))
chiens_chats = Q('chiens-chats', 'Allure générale ?',
  ('Allure de chien', 'Chien', chiens),
  ('Allure de chat', 'Chat', chats),
  ('Très grand et massif, marche à plat sur les pattes', 'Massif', 'ursus-arctos'),
  ('Masque noir, queue annelée, mains très agiles', 'Masque, mains', 'procyon-lotor'))
mustelides_eau = Q('mustelides-eau', 'Taille et lèvres ?',
  ('Grande (plus d\'un mètre avec la queue), queue épaisse à la base', 'Grande', 'lutra-lutra'),
  ('Petit, lèvre du haut et du bas blanches ; Sud-Ouest', 'Deux lèvres blanches', 'mustela-lutreola'),
  ('Petit, seulement la lèvre du bas blanche', 'Lèvre du bas blanche', 'neogale-vison'),
  aide='Le vison d\'Europe est l\'un des mammifères les plus menacés d\'Europe : signalez toute observation.')
martres = Q('martres', 'Gorge et visage ?',
  ('Bavette jaune-orangé arrondie ; forêts', 'Bavette jaune', 'martes-martes'),
  ('Bavette blanche fourchue sur les pattes ; villages, greniers', 'Bavette blanche', 'martes-foina'),
  ('Masque blanc et sombre sur la tête, pelage foncé', 'Masque', 'mustela-putorius'))
petits_mustelides = Q('petits-mustelides', 'Bout de la queue ?',
  ('Queue courte, sans bout noir', 'Sans bout noir', 'mustela-nivalis'),
  ('Bout de la queue noir ; blanche en hiver en montagne', 'Bout noir', 'mustela-erminea'))
mustelides = Q('mustelides', 'Tête, taille et milieu ?',
  ('Tête rayée de noir et de blanc, corps trapu', 'Tête rayée', 'meles-meles'),
  ('Dans l\'eau ou au bord, pattes palmées', 'Près de l\'eau', mustelides_eau),
  ('Moyen (40 à 50 cm), queue touffue', 'Moyen, queue touffue', martres),
  ('Petit et très fin, très rapide', 'Petit et fin', petits_mustelides),
  groupe='Mustélidés')
lievres = Q('lagomorphes', 'Oreilles et milieu ?',
  ('Grandes oreilles à bout noir, longues pattes ; champs', 'Oreilles à bout noir', 'lepus-europaeus'),
  ('Plus petit, oreilles sans bout noir ; terriers en colonies', 'Petit, terriers', 'oryctolagus-cuniculus'),
  ('Montagne ; blanc en hiver', 'Montagne', 'lepus-timidus'),
  groupe='Lièvres et lapin')
ecureuils = Q('ecureuils', 'Pelage ?',
  ('Roux à brun-noir, pinceaux de poils aux oreilles en hiver', 'Roux', 'sciurus-vulgaris'),
  ('Petit, dos rayé de noir et de blanc', 'Rayé', 'tamias-sibiricus'))
rongeurs_eau = Q('rongeurs-eau', 'Taille et queue ?',
  ('Très grand, queue plate en palette ; arbres rongés en crayon', 'Queue en palette', 'castor-fiber'),
  ('Grand, queue ronde, moustaches blanches, incisives orange', 'Queue ronde', 'myocastor-coypus'),
  ('Plus petit, queue aplatie sur les côtés', 'Queue aplatie', 'ondatra-zibethicus'))
rats = Q('rats', 'Oreilles et queue ?',
  ('Gros, petites oreilles, queue plus courte que le corps', 'Gros, queue courte', 'rattus-norvegicus'),
  ('Plus fin, grandes oreilles, queue plus longue que le corps ; grimpe', 'Fin, queue longue', 'rattus-rattus'))
rongeurs_moyens = Q('rongeurs-moyens', 'Où et comment ?',
  ('Dans les arbres, queue en panache', 'Dans les arbres', ecureuils),
  ('Dans l\'eau ou au bord', 'Près de l\'eau', rongeurs_eau),
  ('Rat : queue longue et nue', 'Rat', rats),
  ('Gros et trapu, siffle ; alpages', 'Siffle, alpages', 'marmota-marmota'))
moyens = Q('moyens', 'Quel genre d\'animal ?',
  ('Allure de chien, de chat ou d\'ours', 'Chien, chat, ours', chiens_chats),
  ('Corps long et bas sur pattes', 'Corps long', mustelides),
  ('Lapin ou lièvre (longues oreilles)', 'Lapin, lièvre', lievres),
  ('Rongeur : incisives, queue nue ou en panache', 'Rongeur', rongeurs_moyens))

# ---------- petits mammifères ----------
musaraignes = Q('musaraignes', 'Taille, dents et milieu ?',
  ('Dents blanches, longs poils sur la queue ; près des maisons', 'Dents blanches', 'crocidura-russula'),
  ('Dents à pointe rouge, dos brun foncé, flancs plus clairs', 'Dents rouges', 'sorex-coronatus'),
  ('Très petite, queue épaisse et longue', 'Très petite', 'sorex-minutus'),
  ('La plus petite (4 cm) ; Midi', 'Minuscule, Midi', 'suncus-etruscus'),
  aide='On trouve souvent les musaraignes mortes au bord des chemins : les chats les tuent sans les manger.', groupe='Musaraignes')
museau_pointu = Q('museau-pointu', 'Pattes et milieu ?',
  ('Pattes avant en pelles ; taupinières', 'Taupinières', 'talpa-europaea'),
  ('Museau en trompe, pattes palmées ; torrents des Pyrénées', 'Trompe, torrents', 'galemys-pyrenaicus'),
  ('Noire dessus, blanche dessous ; nage dans les ruisseaux', 'Noire et blanche', 'neomys-fodiens'),
  ('Petite musaraigne', 'Musaraigne', musaraignes))
loirs = Q('loirs', 'Taille et dessin ?',
  ('Gris, queue touffue, gros yeux noirs', 'Gris', 'glis-glis'),
  ('Masque noir, queue en pinceau noir et blanc', 'Masque noir', 'eliomys-quercinus'),
  ('Petit, roux doré ; haies de noisetiers', 'Roux doré', 'muscardinus-avellanarius'),
  groupe='Loirs')
souris = Q('souris', 'Pelage et milieu ?',
  ('Brun, ventre gris clair ; partout', 'Brun, partout', 'apodemus-sylvaticus'),
  ('Collier jaune sur la gorge ; forêts', 'Collier jaune', 'apodemus-flavicollis'),
  ('Tout petit, roux, queue qui s\'enroule ; nid dans les hautes herbes', 'Roux, minuscule', 'micromys-minutus'),
  ('Gris uniforme, odeur forte ; maisons', 'Gris, maisons', 'mus-musculus'))
campagnols_eau = Q('campagnols-eau', 'Région et pelage ?',
  ('Partout ; galeries dans les prés ou bord des eaux', 'Partout', 'arvicola-amphibius'),
  ('Sud et Ouest ; toujours au bord de l\'eau, pelage plus clair', 'Sud et Ouest', 'arvicola-sapidus'))
campagnols_pres = Q('campagnols-pres', 'Pelage ?',
  ('Gris-brun clair, oreilles un peu visibles ; champs', 'Gris-brun clair', 'microtus-arvalis'),
  ('Plus foncé, pelage hirsute ; prairies humides', 'Foncé, hirsute', 'microtus-agrestis'))
campagnols = Q('campagnols', 'Milieu et pelage ?',
  ('Gros (20 cm), près de l\'eau ou dans les prés', 'Gros', campagnols_eau),
  ('Dos roux ; forêts et haies', 'Dos roux', 'clethrionomys-glareolus'),
  ('Prairies et cultures', 'Prairies', campagnols_pres),
  ('Montagne, rochers ; longues moustaches', 'Montagne', 'chionomys-nivalis'),
  groupe='Campagnols')
petits_rongeurs = Q('petits-rongeurs', 'Queue, oreilles et yeux ?',
  ('Queue touffue ; grimpe (loir)', 'Queue touffue', loirs),
  ('Queue longue, grands yeux et grandes oreilles (souris, mulot)', 'Queue longue', souris),
  ('Queue courte, museau arrondi, petites oreilles (campagnol)', 'Queue courte', campagnols),
  ('Joues gonflables, ventre noir ; Alsace', 'Ventre noir', 'cricetus-cricetus'))
petits = Q('petits', 'Museau et dents ?',
  ('Museau pointu, petits yeux (musaraigne, taupe)', 'Museau pointu', museau_pointu),
  ('Dents de rongeur, oreilles visibles', 'Rongeur', petits_rongeurs),
  ('Couvert de piquants', 'Piquants', 'erinaceus-europaeus'),
  groupe='Petits mammifères')

# ---------- chauves-souris ----------
rhinolophes = Q('rhinolophes', 'Taille ?',
  ('Grand (envergure 35 cm)', 'Grand', 'rhinolophus-ferrumequinum'),
  ('Petit (envergure 22 cm)', 'Petit', 'rhinolophus-hipposideros'))
grandes_cs = Q('grandes-chauves-souris', 'Vol et milieu ?',
  ('Vol lent et ample à la tombée de la nuit, autour des arbres', 'Vol lent', 'eptesicus-serotinus'),
  ('Vol très haut et rapide, tôt le soir ; pelage roux doré', 'Très haut', 'nyctalus-noctula'),
  ('Rase la surface des étangs et des rivières', 'Au ras de l\'eau', 'myotis-daubentonii'),
  ('Très grande, ventre blanc ; combles et grottes', 'Très grande', 'myotis-myotis'))
chauves_souris = Q('chauves-souris', 'Nez, oreilles et taille ?',
  ('Nez en fer à cheval ; s\'enveloppe dans ses ailes au repos', 'Fer à cheval', rhinolophes),
  ('Oreilles immenses, presque aussi longues que le corps', 'Grandes oreilles', 'plecotus-auritus'),
  ('Toute petite, vole autour des lampadaires dès le crépuscule', 'Toute petite', 'pipistrellus-pipistrellus'),
  ('Plus grande', 'Plus grande', grandes_cs),
  aide='Ne touchez jamais une chauve-souris à mains nues : elle peut transmettre la rage. Au sol, appelez un centre de soins.', groupe='Chauves-souris')

racine = Q('racine', 'Comment est-il ?',
  ('Il vole (chauve-souris)', 'Il vole', chauves_souris),
  ('Sabots : cerf, sanglier, chamois…', 'Sabots', ongules),
  ('Moyen à grand, avec des griffes', 'Moyen à grand', moyens),
  ('Petit (moins de 20 cm sans la queue)', 'Petit', petits),
  aide='Les mammifères se cachent : on les voit surtout à l\'aube et au crépuscule. Restez à distance et sans bruit.')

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
