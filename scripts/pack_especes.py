"""Pack d'espèces « plus » (v2.1) : 117 champignons courants en France qui manquaient encore (observations iNaturalist),
en option dans l'application (téléchargés à la demande), toujours présents sur le site.

Chaque ligne : fiche (comme scripts/especes_ajouts.py) + place dans la clé (question, texte de la réponse, réponse courte).
Dans une question qui reçoit 4 espèces ou plus, elles sont regroupées dans une sous-question « autres espèces »
(sans le pack, cette branche disparaît entièrement). Sinon elles s'ajoutent à la fin de la question.

Usage : python3 scripts/pack_especes.py   -> ajoute les fiches à data/especes.json (champ "pack": "plus") et les sosies.
La clé est complétée par gen_cle.py / reponses_courtes.py (appliquer() et courts() ci-dessous).
Statuts prudents : espèce douteuse, âcre ou mal connue -> toxique ou sans intérêt ; comestibles délicates avec précaution."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from especes_ajouts import mois, ag, bo, cons, gel, G1, G2, ANSES, BOLETS_CUIRE  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = 'plus'
SI, CO, TX = 'sans-interet', 'comestible', 'toxique'
AUTRES = "Aucune de ces descriptions (autres espèces)"
DIG = "Troubles digestifs (vomissements, diarrhée) quelques heures après le repas."
ACRE = "Saveur très âcre ; troubles digestifs."
AMANITE = "Toxique crue. Jamais pour un débutant : risque de confusion avec les amanites mortelles."
PROTEGE = "Rare et protégé dans plusieurs régions : à laisser en place."

def coupe(ch, **k): return dict(type='coupe', chapeau=ch, **k)
def boule(ch, **k): return dict(type='boule', chapeau=ch, **k)
def corail(ch, **k): return dict(type='corail', chapeau=ch, **k)
def etoile(ch, **k): return dict(type='etoile', chapeau=ch, **k)

# (id, nom, latin, statut, critères, habitat, saison, mois, sporée, schéma, toxicité, précaution, autres noms, question, réponse, court)
L = [
 # ---------- Consoles minces ----------
 ('merulius-tremellosus', "Mérule tremblante", "Merulius tremellosus", SI, ["Petites consoles blanches, velues dessus", "Dessous orange-rosé, plissé en réseau, gélatineux", "Sur bois mort de feuillus, en automne"], "Bois mort de feuillus", "Septembre à janvier", mois(9, 1), "Blanche", cons('#f0ebe0', '#e8946a'), "Sans intérêt.", None, ["Phlebia tremellosa"],
  'consoles-minces-autres', "Blanc velu dessus, dessous orange-rosé plissé et gélatineux", "Dessous rose plissé"),
 ('chondrostereum-purpureum', "Stérée pourpre", "Chondrostereum purpureum", SI, ["Petits chapeaux minces, gris velus, en lignes", "Dessous lisse violet-pourpre", "Sur souches et troncs (maladie du plomb des fruitiers)"], "Bois mort ou affaibli de feuillus", "Toute l'année", mois(1, 12), "Blanche", cons('#bcb2a8', '#8a4a8a'), "Coriace ; sans intérêt.", None, [],
  'consoles-minces-autres', "Gris velu dessus, dessous lisse violet-pourpre", "Dessous lisse pourpre"),
 ('plicatura-crispa', "Plicature crispée", "Plicatura crispa", SI, ["Petits éventails orange-brun, en groupes serrés", "Dessous blanc à plis ondulés et fourchus", "Sur branches mortes de hêtres et bouleaux"], "Branches mortes de feuillus", "Octobre à mars", mois(10, 3), "Blanche", cons('#c98a4a', '#f2e8d8'), "Sans intérêt.", None, [],
  'consoles-minces-autres', "Petits éventails orange-brun ; dessous blanc à plis ondulés", "Plis ondulés dessous"),
 ('phlebia-radiata', "Phlébie rayonnante", "Phlebia radiata", SI, ["Croûte collée au bois, orange à rose", "Surface plissée en rayons, comme une étoile", "Bord frangé ; sur bois mort de feuillus"], "Bois mort de feuillus", "Octobre à mars", mois(10, 3), "Blanche", cons('#e07a4a', '#e8a06a'), "Sans intérêt.", None, [],
  'consoles-minces-autres', "Croûte orange-rose collée au bois, plissée en étoile", "Croûte orange en étoile"),
 ('stereum-subtomentosum', "Stérée remarquable", "Stereum subtomentosum", SI, ["Consoles minces zonées d'ocre et de gris, veloutées", "Dessous lisse jaune-orangé qui jaunit au frottement", "Sur bois mort d'aulnes, hêtres, bouleaux"], "Bois mort de feuillus", "Toute l'année", mois(1, 12), "Blanche", cons('#b89a6a', '#e0b84a'), "Coriace ; sans intérêt.", None, [],
  'consoles-minces-autres', "Zoné ocre et gris velouté ; dessous lisse qui jaunit au frottement", "Lisse, jaunit au frottement"),
 ('cerrena-unicolor', "Tramète à ligne noire", "Cerrena unicolor", SI, ["Consoles grises velues, souvent verdies d'algues", "Pores gris en labyrinthe", "Ligne noire dans la chair, sous le duvet"], "Bois de feuillus (érables, bouleaux)", "Toute l'année", mois(1, 12), "Blanche", cons('#a8aa96', '#c9c2b0'), "Coriace ; sans intérêt.", None, [],
  'consoles-minces-autres', "Gris velu verdi d'algues ; pores en labyrinthe", "Gris verdi, labyrinthe"),
 # ---------- Consoles dures ----------
 ('fuscoporia-torulosa', "Polypore rouillé", "Fuscoporia torulosa", SI, ["Console épaisse brun-rouille, souvent couverte de mousse", "Marge jaune-rouille veloutée", "À la base des arbres vivants (chênes, arbousiers, fruitiers)"], "Base des feuillus vivants", "Toute l'année", mois(1, 12), "Brune", cons('#7a4a26', '#a8642a'), "Ligneux ; sans intérêt.", None, ["Phellinus torulosus"],
  'consoles-dures-autres', "Brun-rouille, marge jaune veloutée ; à la base des arbres vivants", "Brun rouille, base des arbres"),
 ('ganoderma-adspersum', "Ganoderme d'Europe", "Ganoderma adspersum", SI, ["Très grande console brune, épaisse, bosselée", "Surface mate souvent poudrée de spores brunes", "Pores blancs brunissant au toucher ; arbres de parcs"], "Base des feuillus (hêtres, tilleuls), parcs", "Toute l'année", mois(1, 12), "Brune", cons('#5a3a24', '#e8dcc4'), "Ligneux ; sans intérêt.", None, ["Ganoderma europaeum"],
  'consoles-dures-autres', "Très grande, brune et épaisse ; dessus poudré de brun ; parcs", "Énorme, poudrée de brun"),
 ('osmoporus-odoratus', "Polypore anisé", "Osmoporus odoratus", SI, ["Console brun-roux à marge jaune-ocre", "Forte odeur d'anis ou de fenouil", "Sur souches de conifères (épicéas)"], "Souches de conifères, en montagne", "Toute l'année", mois(1, 12), "Brune", cons('#6a3a1e', '#d9a04a'), "Ligneux ; sans intérêt.", None, ["Gloeophyllum odoratum"],
  'consoles-dures-autres', "Brun-roux à marge jaune ; forte odeur d'anis ; souches de conifères", "Odeur d'anis"),
 ('phellinus-igniarius', "Faux amadouvier", "Phellinus igniarius", SI, ["Sabot dur gris-noir, fendillé, très lourd", "Pores brun-roux très fins", "Sur saules, bouleaux, pommiers"], "Saules, bouleaux, fruitiers", "Toute l'année", mois(1, 12), "Brune", cons('#3a3430', '#8a5a2e'), "Ligneux ; sans intérêt.", None, [],
  'consoles-dures-autres', "Sabot noir fendillé, très dur ; sur saules et bouleaux", "Sabot noir, saules"),
 ('heterobasidion-annosum', "Polypore du rond des pins", "Heterobasidion annosum", SI, ["Croûte ou console brune ridée, à marge blanche", "Pores crème", "Au pied des conifères, cachée dans la litière"], "Pied des conifères (pins, épicéas)", "Toute l'année", mois(1, 12), "Blanche", cons('#6a4a32', '#efe6d4'), "Ligneux ; sans intérêt.", None, ["Fomes annosus"],
  'consoles-dures-autres', "Brune ridée à marge blanche ; au pied des conifères", "Marge blanche, pied des pins"),
 ('laricifomes-officinalis', "Polypore du mélèze", "Laricifomes officinalis", SI, ["Grand bloc blanc crayeux, en cylindre allongé", "Chair blanche, très amère", "Sur vieux mélèzes, en haute montagne"], "Vieux mélèzes, Alpes", "Toute l'année", mois(1, 12), "Blanche", cons('#efe8d8', '#f6f0e0'), "Très amer ; sans intérêt.", PROTEGE, ["Agaricon"],
  'consoles-dures-autres', "Grand bloc blanc crayeux en cylindre ; sur vieux mélèzes", "Bloc blanc, mélèzes"),
 # ---------- Consoles molles ----------
 ('hapalopilus-rutilans', "Polypore rutilant", "Hapalopilus rutilans", TX, ["Coussin mou couleur cannelle", "Devient violet au contact de l'ammoniaque", "Sur branches mortes de feuillus"], "Branches mortes de feuillus", "Toute l'année", mois(1, 12), "Blanche", cons('#c98a4a', '#b8783a'), "Intoxications graves décrites (atteinte des reins et du système nerveux).", None, ["Hapalopilus nidulans"],
  'consoles-molles-autres', "Coussin mou couleur cannelle ; sur branches de feuillus", "Mou, cannelle"),
 ('ischnoderma-benzoinum', "Polypore balsamique", "Ischnoderma benzoinum", SI, ["Console brun-noir zonée, à marge blanche", "Odeur balsamique (benjoin)", "Sur souches de conifères"], "Souches de conifères", "Septembre à décembre", mois(9, 12), "Blanche", cons('#3a2a20', '#efe6d4'), "Sans intérêt.", None, [],
  'consoles-molles-autres', "Brun-noir à marge blanche ; odeur balsamique ; conifères", "Odeur balsamique"),
 ('pycnoporellus-fulgens', "Polypore flamboyant", "Pycnoporellus fulgens", SI, ["Console molle orange vif, zonée", "Pores orange", "Sur troncs morts d'épicéas, en montagne"], "Épicéas morts, montagne", "Juillet à novembre", mois(7, 11), "Blanche", cons('#e07a2a', '#e8944a'), "Sans intérêt.", None, [],
  'consoles-molles-autres', "Orange vif, mou ; sur épicéas morts", "Orange, sur épicéas"),
 ('hericium-cirrhatum', "Créolophe ondulé", "Hericium cirrhatum", CO, ["Consoles crème en étages, dessus hérissé", "Aiguillons pendants dessous", "Sur troncs de hêtres"], "Troncs de hêtres", "Août à novembre", mois(8, 11), "Blanche", dict(type='cascade', chapeau='#f2e6cc'), None, PROTEGE, ["Creolophus cirrhatus"],
  'consoles-molles-autres', "Consoles crème en étages, aiguillons pendants dessous ; hêtres", "Étages crème à aiguillons"),
 # ---------- Polypores à pied ----------
 ('lentinus-arcularius', "Polypore alvéolé", "Lentinus arcularius", SI, ["Petit chapeau brun clair frangé de cils", "Pores très larges, anguleux, en alvéoles", "Au printemps, sur branches tombées"], "Branches mortes de feuillus", "Mars à juin", mois(3, 6), "Blanche", ag('entonnoir', '#b8925a', '#f2ead8', '#c9a87a', bois=True, largeur=0.7), "Coriace ; sans intérêt.", None, ["Polyporus arcularius"],
  'polypores-pied', "Petit, brun clair frangé ; pores très larges ; au printemps", "Pores larges, printemps"),
 ('polyporus-umbellatus', "Polypore en ombelle", "Polyporus umbellatus", CO, ["Grand bouquet de dizaines de petits chapeaux gris-brun", "Chaque chapeau sur un rameau d'un pied commun", "Au sol, au pied des feuillus"], "Pied des chênes et hêtres", "Juin à septembre", mois(6, 9), "Blanche", corail('#a8988a'), None, PROTEGE, ["Dendropolyporus umbellatus"],
  'polypores-pied', "Bouquet de dizaines de petits chapeaux gris sur un pied ramifié", "Bouquet de petits chapeaux"),
 ('scutiger-pes-caprae', "Polypore pied-de-chèvre", "Scutiger pes-caprae", CO, ["Chapeau brun écailleux, épais, irrégulier", "Pores blancs à crème, larges", "Au sol, sous les conifères de montagne"], "Sous conifères, montagne", "Août à octobre", mois(8, 10), "Blanche", ag('convexe', '#5a3a26', '#efe6d4', '#e0d0b8', largeur=1.1), None, PROTEGE, ["Albatrellus pes-caprae"],
  'polypores-pied', "Brun écailleux, épais, au sol ; sous les conifères de montagne", "Brun écailleux, au sol"),
 ('boletopsis-leucomelaena', "Polypore blanc et noir", "Boletopsis leucomelaena", SI, ["Chapeau gris-noir, charnu", "Pores blancs", "Au sol, sous les épicéas"], "Sous épicéas, sols acides", "Août à octobre", mois(8, 10), "Blanche", ag('convexe', '#3a3632', '#f2ece0', '#8a8278', largeur=1.1), "Amer ; sans intérêt.", None, [],
  'polypores-pied', "Gris-noir charnu, pores blancs ; au sol sous épicéas", "Gris-noir, pores blancs"),
 # ---------- Formes étranges, gélatineux ----------
 ('kretzschmaria-deusta', "Ustuline brûlée", "Kretzschmaria deusta", SI, ["Croûte noire cassante, comme du charbon", "Gris-blanc poudreux au printemps", "À la base des hêtres et tilleuls"], "Base des feuillus", "Toute l'année", mois(1, 12), "Noire", dict(type='doigts', chapeau='#2a2622'), "Sans intérêt.", None, ["Ustulina deusta"],
  'noirs-bois', "Croûte noire cassante comme du charbon ; base des hêtres", "Croûte noire charbonneuse"),
 ('dacrymyces-stillatus', "Dacrymycète déliquescent", "Dacrymyces stillatus", SI, ["Petits coussins gélatineux orange", "Moins de 5 mm, en groupes", "Sur bois mort humide (planches, piquets)"], "Bois mort, y compris travaillé", "Toute l'année", mois(1, 12), "Jaunâtre", gel('#e8942a'), "Sans intérêt.", None, [],
  'gelatineux-autres', "Minuscules coussins gélatineux orange ; sur bois mort", "Minuscules coussins orange"),
 ('ascocoryne-sarcoides', "Ascocoryne sarcoïde", "Ascocoryne sarcoides", SI, ["Petites masses gélatineuses violet-rose", "Puis disques en coupe", "En groupes sur souches de feuillus"], "Souches de feuillus", "Septembre à janvier", mois(9, 1), "Blanche", gel('#b06a8a'), "Sans intérêt.", None, [],
  'gelatineux-autres', "Petites masses violet-rose, puis petits disques ; sur souches", "Masses violet-rose"),
 ('neobulgaria-pura', "Bulgarie pure", "Neobulgaria pura", SI, ["Petites coupes gélatineuses rose pâle", "Serrées les unes contre les autres", "Sur branches de hêtres"], "Branches mortes de hêtres", "Septembre à décembre", mois(9, 12), "Blanche", gel('#e0b8c0'), "Sans intérêt.", None, [],
  'gelatineux-autres', "Petites coupes gélatineuses rose pâle, serrées ; sur hêtres", "Coupes rose pâle serrées"),
 # ---------- Clavaires ----------
 ('clavaria-fragilis', "Clavaire vermicelle", "Clavaria fragilis", SI, ["Fins tubes blancs non ramifiés", "En touffes serrées, très fragiles", "Dans l'herbe et les mousses"], "Prairies, pelouses, mousses", "Août à novembre", mois(8, 11), "Blanche", corail('#f4f0e6'), "Sans intérêt.", None, ["Clavaria vermicularis"],
  'ramaires-autres', "Fins vermicelles blancs non ramifiés, en touffes ; dans l'herbe", "Vermicelles blancs"),
 ('clavulinopsis-corniculata', "Clavaire cornue", "Clavulinopsis corniculata", SI, ["Petites massues jaune d'œuf", "Fourchues en cornes au sommet", "Dans les prairies et pelouses"], "Prairies non amendées", "Août à novembre", mois(8, 11), "Blanche", corail('#e8b83a'), "Sans intérêt.", None, [],
  'ramaires-autres', "Petites massues jaune d'œuf fourchues au sommet ; dans les prés", "Jaune fourchu, prés"),
 ('clavulina-cinerea', "Clavaire cendrée", "Clavulina cinerea", CO, ["Petits buissons ramifiés gris cendré", "Pointes émoussées", "Au sol, sous feuillus"], "Sol des bois de feuillus", "Août à novembre", mois(8, 11), "Blanche", corail('#8a8580'), None, "Petite espèce sans grand intérêt, souvent parasitée (noircit).", [],
  'ramaires-autres', "Petits buissons ramifiés gris cendré ; au sol", "Rameaux gris cendré"),
 ('clavariadelphus-truncatus', "Clavaire tronquée", "Clavariadelphus truncatus", CO, ["Grosse massue ocre-orangé", "Sommet aplati, comme tronqué", "Saveur sucrée ; sous les conifères"], "Sous conifères, sols calcaires", "Août à octobre", mois(8, 10), "Ocre", corail('#d9944a'), None, "Rare dans plusieurs régions : à ménager.", [],
  'coraux', "Une massue ocre-orangé au sommet aplati ; sous conifères", "Massue tronquée"),
 # ---------- Ascos ----------
 ('helvella-macropus', "Helvelle à long pied", "Helvella macropus", SI, ["Petite coupe grise, veloutée dehors", "Sur un pied grêle et long, gris", "Au sol, dans les bois"], "Sol des bois de feuillus et conifères", "Juillet à octobre", mois(7, 10), "Blanche", coupe('#8a8a88'), "Sans intérêt.", None, ["Macroscyphus macropus"],
  'ascos-autres', "Petite coupe grise veloutée sur un long pied grêle", "Coupe grise à long pied"),
 ('helvella-elastica', "Helvelle élastique", "Helvella elastica", SI, ["Tête en selle beige-gris, à 2 lobes", "Pied lisse, blanc, élastique", "Au sol, dans les bois humides"], "Bois humides, bords de chemins", "Juillet à octobre", mois(7, 10), "Blanche", dict(type='helvelle', chapeau='#b8a890', pied='#f2ece0'), "Toxique crue ; sans intérêt.", None, ["Leptopodia elastica"],
  'ascos-autres', "Selle beige à 2 lobes sur un pied lisse et blanc", "Selle beige, pied lisse"),
 ('sowerbyella-imperialis', "Pézize impériale", "Sowerbyella imperialis", SI, ["Coupe jaune d'œuf à jaune orangé", "Extérieur pâle, base en court pied", "Au sol, sous les conifères de montagne"], "Sous conifères, sols calcaires", "Juin à octobre", mois(6, 10), "Blanche", coupe('#e8b030'), "Sans intérêt.", None, [],
  'coupes-autres', "Coupe jaune d'œuf ; au sol sous conifères", "Coupe jaune d'œuf"),
 ('peziza-varia', "Pézize variable", "Peziza varia", SI, ["Coupe brun clair, puis étalée", "Chair fragile, en couches", "Sur bois pourri ou débris de bois"], "Bois pourri, sciures", "Mars à novembre", mois(3, 11), "Blanche", coupe('#a87a4a'), "Toxique crue ; sans intérêt.", None, ["Peziza repanda"],
  'coupes-autres', "Coupe brun clair, puis étalée ; sur bois pourri", "Brun clair, sur bois"),
 ('humaria-hemisphaerica', "Pézize hémisphérique", "Humaria hemisphaerica", SI, ["Petite coupe blanche à grisâtre dedans", "Extérieur et bord couverts de poils bruns", "Au sol humide, dans les bois"], "Sol humide des bois", "Juillet à novembre", mois(7, 11), "Blanche", coupe('#e8e2d6'), "Sans intérêt.", None, [],
  'coupes-autres', "Petite coupe blanche bordée de poils bruns", "Bordée de poils bruns"),
 ('tolypocladium-capitatum', "Cordyceps capité", "Tolypocladium capitatum", SI, ["Petite tête ronde brun-noir sur un pied jaunâtre", "Pousse sur une truffe de cerf enterrée", "Sous conifères"], "Sous conifères, sur Elaphomyces", "Août à novembre", mois(8, 11), "Blanche", dict(type='doigts', chapeau='#3a2a22'), "Sans intérêt.", None, ["Cordyceps capitata", "Elaphocordyceps capitata"],
  'massues', "Tête ronde brun-noir sur pied jaunâtre ; sur une truffe de cerf enterrée", "Tête noire, sur truffe de cerf"),
 # ---------- Boules, étoiles ----------
 ('myriostoma-coliforme', "Myriostome criblé", "Myriostoma coliforme", SI, ["Étoile brune portant une boule", "Boule percée de nombreux trous, sur plusieurs petits pieds", "Sols sableux secs, haies"], "Sols sableux, bords de chemins", "Toute l'année", mois(1, 12), "Brune", etoile('#8a6a4a'), "Sans intérêt.", PROTEGE, [],
  'etoiles', "Boule percée de nombreux trous, sur plusieurs petits pieds", "Boule criblée de trous"),
 ('geastrum-fornicatum', "Géastre voûté", "Geastrum fornicatum", SI, ["Étoile dressée sur 4 pointes, comme un pantin", "Boule brune au sommet", "Sous feuillus, sols calcaires"], "Sous feuillus, sols riches", "Août à novembre", mois(8, 11), "Brune", etoile('#7a5a3a'), "Sans intérêt.", None, [],
  'etoiles', "Dressé sur 4 pointes, comme un pantin", "Sur 4 pointes"),
 ('geastrum-rufescens', "Géastre rougeâtre", "Geastrum rufescens", SI, ["Étoile rosée-brune, épaisse", "Boule sans pied", "Bras rougissant en vieillissant"], "Sous feuillus et conifères", "Août à novembre", mois(8, 11), "Brune", etoile('#b8806a'), "Sans intérêt.", None, ["Geastrum vulgatum"],
  'etoiles', "Étoile rosée-brune épaisse ; boule sans pied", "Rosée, épaisse"),
 ('pisolithus-arhizus', "Pisolithe du teinturier", "Pisolithus arhizus", SI, ["Grosse massue brune bosselée", "Coupée : remplie de petits grains colorés", "Sols sableux pauvres, sous pins"], "Sols sableux, sous pins et cistes", "Juillet à novembre", mois(7, 11), "Brune", boule('#6a4a2a'), "Non comestible.", None, ["Pisolithus tinctorius"],
  'boules-plus', "Grosse massue brune ; coupée, remplie de petits grains", "Remplie de petits grains"),
 ('scleroderma-polyrhizum', "Scléroderme étoilé", "Scleroderma polyrhizum", TX, ["Grosse boule ocre à peau très épaisse", "S'ouvre en étoile à branches épaisses", "Sols nus, tassés, sablonneux"], "Sols nus et tassés", "Juillet à octobre", mois(7, 10), "Brune noire", boule('#c9a87a'), DIG, None, ["Scleroderma geaster"],
  'boules-plus', "Grosse boule ocre qui s'ouvre en étoile épaisse", "S'ouvre en étoile épaisse"),
 ('scleroderma-areolatum', "Scléroderme aréolé", "Scleroderma areolatum", TX, ["Petite boule ocre couverte de fines écailles en aréoles", "Base en court pied", "Intérieur violet-noir"], "Bois humides, bords de chemins", "Juillet à octobre", mois(7, 10), "Brune noire", boule('#b8925a'), DIG, None, [],
  'boules-plus', "Petite boule ocre à fines écailles en aréoles ; intérieur noir", "Petites écailles, noir dedans"),
 ('lycoperdon-nigrescens', "Vesse-de-loup noircissante", "Lycoperdon nigrescens", CO, ["Petite poire brun foncé", "Épines sombres groupées en petites étoiles", "Landes et bois acides"], "Bois et landes acides", "Juillet à novembre", mois(7, 11), "Brune", boule('#6a4a32'), None, "Seulement jeune, chair toute blanche et ferme.", ["Lycoperdon foetidum"],
  'boules-plus', "Petite poire brun foncé à épines groupées en étoiles", "Brun foncé, épines en étoiles"),
 ('cyathus-stercoreus', "Cyathe coprophile", "Cyathus stercoreus", SI, ["Petit vase gris velu dehors, lisse dedans", "Œufs noirs à l'intérieur", "Sur fumier et sols enrichis"], "Fumier, paille, sols enrichis", "Juin à novembre", mois(6, 11), "Blanche", dict(type='nid', chapeau='#8a7a6a'), "Sans intérêt.", None, [],
  'nids', "Vase gris, œufs noirs ; sur fumier ou paille", "Œufs noirs, sur fumier"),
 ('phallus-hadriani', "Satyre des dunes", "Phallus hadriani", SI, ["Comme le satyre puant, mais œuf rose-violacé", "Tête vert-brun gluante, odeur forte", "Dans les dunes et sols sableux"], "Dunes, sols sableux", "Juin à octobre", mois(6, 10), "Verdâtre", dict(type='phalle', chapeau='#5a5a2a'), "Sans intérêt.", None, [],
  'phalles', "Grand, tête verte ; œuf rose-violacé ; dans les dunes", "Œuf rose, dunes"),
 # ---------- Amanites, lépiotes ----------
 ('amanita-echinocephala', "Amanite épineuse", "Amanita echinocephala", TX, ["Chapeau blanc couvert de verrues pointues", "Lames blanc-verdâtre", "Bulbe radicant ; sols calcaires"], "Sols calcaires chauds, sous feuillus", "Juillet à octobre", mois(7, 10), "Blanche", ag('convexe', '#f2efe6', '#f0f2e6', '#f6f2e8', bulbe=True, anneau=True, verrues=True), "Toxique ; confusion possible avec les amanites mortelles.", None, ["Amanita solitaria"],
  'amanites-bulbe-autres', "Blanc couvert de verrues pointues ; sols calcaires", "Blanc à verrues pointues"),
 ('amanita-battarrae', "Amanite à cocarde", "Amanita battarrae", CO, ["Chapeau brun olive à large bande sombre près de la marge", "Marge striée, pas d'anneau", "Volve blanche teintée de roux ; sous conifères"], "Sous épicéas et sapins, sols acides", "Juillet à octobre", mois(7, 10), "Blanche", ag('convexe', '#8a7a4a', '#f2efe6', '#e8e2d4', volve=True, strie=True), AMANITE, "Toxique crue ; à bien cuire. Jamais pour un débutant.", ["Amanita umbrinolutea"],
  'amanites-vaginees', "Brun olive à bande sombre près de la marge ; sous conifères", "Olive à bande sombre"),
 ('amanita-submembranacea', "Amanite à volve grise", "Amanita submembranacea", CO, ["Chapeau olive-gris, marge striée", "Volve gris foncé, membraneuse", "Sous conifères de montagne"], "Sous conifères, montagne", "Juillet à octobre", mois(7, 10), "Blanche", ag('convexe', '#7a7a62', '#f2efe6', '#e8e2d4', volve=True, strie=True), AMANITE, "Toxique crue ; à bien cuire. Jamais pour un débutant.", [],
  'amanites-vaginees', "Olive-gris, volve gris foncé ; sous conifères de montagne", "Olive-gris, volve grise"),
 ('macrolepiota-excoriata', "Lépiote excoriée", "Macrolepiota excoriata", CO, ["Chapeau blanc-crème dont la peau se déchire en lambeaux", "Marge qui dépasse les lames", "Pied lisse blanc (non chiné), anneau mobile ; prés"], "Prairies, champs", "Juillet à octobre", mois(7, 10), "Blanche", ag('mamelon', '#efe6d4', '#f6f2e8', '#f2ece0', anneau=True, largeur=1.1), None, "Ne jamais confondre avec les petites lépiotes mortelles : ne cueillir que les grands exemplaires typiques.", [],
  'coulemelles-autres', "Moyenne, blanc-crème, peau qui pèle en lambeaux ; pied lisse ; prés", "Pèle en lambeaux, prés"),
 ('melanophyllum-haematospermum', "Lépiote à lames rouges", "Melanophyllum haematospermum", SI, ["Petit chapeau gris-brun granuleux", "Lames rouge vineux puis brunes", "Sur sols riches, débris végétaux"], "Sols riches, bords de chemins", "Juillet à novembre", mois(7, 11), "Rouge puis brune", ag('convexe', '#8a7a6a', '#a8404a', '#8a7a6a', largeur=0.7), "Sans intérêt (petit, toxicité inconnue).", None, ["Melanophyllum echinatum"],
  'lepiotes-autres', "Petit gris granuleux, lames rouge vineux", "Lames rouge vineux"),
 ('cystoderma-amianthinum', "Cystoderme furfuracé", "Cystoderma amianthinum", SI, ["Petit chapeau ocre-jaune granuleux, ridé", "Pied couvert de granules jusqu'à un anneau", "Odeur de terre ; dans les mousses, sous conifères"], "Mousses sous conifères, landes", "Août à novembre", mois(8, 11), "Blanche", ag('convexe', '#d9a85a', '#f2ead8', '#d9b87a', anneau=True, largeur=0.7), "Sans intérêt.", None, [],
  'lepiotes-autres', "Petit ocre granuleux, odeur de terre ; dans les mousses", "Ocre granuleux, mousses"),
 ('lepiota-ignivolvata', "Lépiote à base orange", "Lepiota ignivolvata", TX, ["Chapeau crème à centre brun", "Bas du pied marqué d'un bourrelet orange vif", "Sous conifères et hêtres, sols calcaires"], "Sous conifères et hêtres", "Août à octobre", mois(8, 10), "Blanche", ag('mamelon', '#efe2cc', '#f6f2e8', '#f2ece0', anneau=True, largeur=0.9), "Toxique ; comme toutes les petites lépiotes, à rejeter.", None, [],
  'lepiotes-autres', "Crème à centre brun ; bas du pied orange vif", "Base du pied orange"),
 ('leucocoprinus-brebissonii', "Lépiote de Brébisson", "Leucocoprinus brebissonii", SI, ["Petit chapeau blanc strié à centre gris-noir", "Très fragile, anneau fin", "Sur débris végétaux, souvent en serre"], "Débris végétaux, terreaux, serres", "Juillet à novembre", mois(7, 11), "Blanche", ag('cloche', '#f2efe6', '#f6f2e8', '#f2ece0', anneau=True, largeur=0.6), "Sans intérêt (petit, toxicité inconnue).", None, [],
  'lepiotes-autres', "Blanc strié à centre noir ; très fragile", "Blanc à centre noir"),
 # ---------- Russules ----------
 ('russula-aurea', "Russule dorée", "Russula aurea", CO, ["Chapeau rouge-orangé teinté de jaune doré", "Lames et pied jaune d'or", "Saveur douce ; sous feuillus"], "Sous feuillus, sols calcaires", "Juin à octobre", mois(6, 10), "Jaune", ag('convexe', '#e0602a', '#ecc84a', '#ecd06a'), None, None, [],
  'russules-jaunes', "Rouge-orangé doré ; lames et pied jaunes", "Orangé doré, lames jaunes"),
 ('russula-claroflava', "Russule jaune noircissante", "Russula claroflava", CO, ["Chapeau jaune vif, lisse", "Chair qui grisonne puis noircit", "Sous bouleaux, endroits humides"], "Bouleaux, tourbières", "Juillet à octobre", mois(7, 10), "Crème", ag('convexe', '#ecd23a', '#f2e6b8', '#f2ece0'), None, None, [],
  'russules-jaunes', "Jaune vif, chair noircissant ; sous bouleaux humides", "Jaune vif, noircit"),
 ('russula-lepida', "Russule jolie", "Russula lepida", SI, ["Chapeau rose-rouge mat, comme velouté", "Chair dure, goût de crayon (cèdre)", "Pied souvent teinté de rose ; sous hêtres"], "Sous hêtres et chênes", "Juin à octobre", mois(6, 10), "Crème", ag('convexe', '#d9505a', '#f2ead8', '#f2d8d8'), "Indigeste ; sans intérêt.", None, ["Russula rosea"],
  'russules-rouges', "Rose-rouge mat, chair dure à goût de crayon ; hêtres", "Rose mat, chair dure"),
 ('russula-fragilis', "Russule fragile", "Russula fragilis", TX, ["Petite, pourpre-violacé à centre sombre", "Lames dentelées, très fragile", "Saveur très âcre"], "Bois humides, mousses", "Juillet à novembre", mois(7, 11), "Blanche", ag('convexe', '#8a3a6a', '#f6f2e8', '#f6f2e8', largeur=0.7), ACRE, None, [],
  'russules-rouges', "Petite, pourpre-violacé, très fragile ; âcre", "Petite pourpre, âcre"),
 ('russula-caerulea', "Russule mamelonnée", "Russula caerulea", SI, ["Chapeau violet sombre avec un mamelon pointu", "Lames crème", "Cuticule amère ; sous pins"], "Sous pins", "Août à novembre", mois(8, 11), "Ocre", ag('mamelon', '#4a2a4a', '#efe2c4', '#f2ece0'), "Cuticule amère ; sans intérêt.", None, [],
  'russules-rouges', "Violet sombre avec un mamelon ; sous pins", "Violet à mamelon"),
 ('russula-torulosa', "Russule des pinèdes", "Russula torulosa", TX, ["Chapeau pourpre-violacé brillant, ferme", "Pied teinté de rose-violet", "Saveur âcre ; odeur fruitée ; sous pins"], "Sous pins, sols sableux", "Septembre à décembre", mois(9, 12), "Crème", ag('convexe', '#7a2a4a', '#efe2c4', '#e8c8d0'), ACRE, None, [],
  'russules-rouges', "Pourpre brillant, ferme ; âcre ; sous pins du Midi", "Pourpre ferme, pins"),
 ('russula-aeruginea', "Russule vert-de-gris", "Russula aeruginea", CO, ["Chapeau vert herbe à vert-de-gris, lisse", "Lames crème à taches rouille", "Saveur douce ; sous bouleaux"], "Sous bouleaux", "Juin à octobre", mois(6, 10), "Crème", ag('convexe', '#6a8a5a', '#efe2c4', '#f2ece0'), None, None, [],
  'russules-autres', "Vert herbe lisse, lames tachées de rouille ; sous bouleaux", "Vert herbe, bouleaux"),
 ('russula-densifolia', "Russule à lames serrées", "Russula densifolia", SI, ["Chapeau brun-gris, en entonnoir", "Lames très serrées", "Chair rougit puis noircit"], "Bois de feuillus et conifères", "Juillet à novembre", mois(7, 11), "Blanche", ag('entonnoir', '#5a5048', '#f2ead8', '#e8e0d4'), "Sans intérêt.", None, [],
  'russules-blanches', "Brun-gris, lames très serrées ; chair rougit puis noircit", "Rougit puis noircit"),
 ('russula-chloroides', "Russule à lames glauques", "Russula chloroides", CO, ["Grande russule blanche en entonnoir", "Lames serrées, reflets bleu-vert près du pied", "Saveur un peu âcre"], "Bois de feuillus et conifères", "Juillet à novembre", mois(7, 11), "Blanche", ag('entonnoir', '#f2efe6', '#e0ecea', '#f6f2e8', largeur=1.1), None, "Comestible médiocre, à bien cuire.", [],
  'russules-blanches', "Blanc en entonnoir, lames à reflets bleu-vert", "Blanc, lames bleutées"),
 # ---------- Lactaires ----------
 ('lactarius-zonarius', "Lactaire zoné", "Lactarius zonarius", TX, ["Chapeau ocre-orangé zoné de cercles", "Lait blanc immuable, très âcre", "Sous chênes, sols calcaires"], "Sous chênes", "Juillet à octobre", mois(7, 10), "Crème", ag('entonnoir', '#d9a050', '#efe2c4', '#e8d8b8'), ACRE, None, [],
  'lactaires-blancs', "Ocre-orangé zoné de cercles, lait âcre ; sous chênes", "Ocre zoné, chênes"),
 ('lactarius-pubescens', "Lactaire pubescent", "Lactarius pubescens", TX, ["Chapeau blanc-rosé, marge enroulée barbue", "Lait blanc âcre", "Sous bouleaux"], "Sous bouleaux", "Juillet à novembre", mois(7, 11), "Crème", ag('entonnoir', '#f0dcd0', '#f2e6d8', '#f2e6d8'), ACRE, None, [],
  'lactaires-blancs', "Blanc-rosé à marge barbue ; sous bouleaux", "Blanc-rosé barbu"),
 ('lactarius-camphoratus', "Lactaire à odeur de chicorée", "Lactarius camphoratus", CO, ["Petit chapeau brun-roux", "Lait aqueux", "Forte odeur de chicorée ou de curry, surtout sec"], "Bois de conifères et feuillus acides", "Juillet à novembre", mois(7, 11), "Crème", ag('mamelon', '#8a3a1e', '#c98a5a', '#9a4a2a', largeur=0.7), None, "Utilisé séché comme condiment ; peu charnu.", [],
  'lactaires-blancs', "Petit, brun-roux ; odeur de chicorée ou de curry", "Odeur de curry"),
 ('lactarius-pyrogalus', "Lactaire à lait brûlant", "Lactarius pyrogalus", TX, ["Chapeau gris-beige, zones discrètes", "Lames espacées ocre-jaune", "Lait blanc très brûlant ; sous noisetiers"], "Sous noisetiers et charmes", "Août à novembre", mois(8, 11), "Crème", ag('entonnoir', '#b8a890', '#e0c08a', '#d9cdb8'), ACRE, None, [],
  'lactaires-blancs', "Gris-beige, lames espacées ; lait brûlant ; sous noisetiers", "Lait brûlant, noisetiers"),
 ('lactarius-rufus', "Lactaire roux", "Lactarius rufus", TX, ["Chapeau brun-rouge à mamelon pointu", "Lait blanc, très âcre (après un instant)", "Sous pins et épicéas, sols acides"], "Sous conifères, sols acides", "Juillet à novembre", mois(7, 11), "Crème", ag('mamelon', '#8a2e1e', '#d9a070', '#a8502e'), ACRE, None, [],
  'lactaires-blancs', "Brun-rouge à mamelon pointu ; très âcre ; sous conifères", "Brun-rouge à mamelon"),
 ('lactarius-hepaticus', "Lactaire hépatique", "Lactarius hepaticus", SI, ["Chapeau brun foie, lisse", "Lait blanc qui jaunit sur un mouchoir", "Saveur amère ; sous pins"], "Sous pins", "Septembre à décembre", mois(9, 12), "Crème", ag('entonnoir', '#6a2e1e', '#d9a070', '#8a4a2e'), "Âcre ; sans intérêt.", None, [],
  'lactaires-blancs', "Brun foie ; lait qui jaunit sur un mouchoir ; sous pins", "Brun foie, pins"),
 ('lactarius-scrobiculatus', "Lactaire à fossettes", "Lactarius scrobiculatus", TX, ["Gros chapeau jaune, marge barbue", "Pied creusé de fossettes", "Lait blanc virant vite au jaune ; sous épicéas"], "Sous épicéas, montagne", "Août à octobre", mois(8, 10), "Crème", ag('entonnoir', '#e0b84a', '#f2e6c4', '#ecd8a0', largeur=1.2), ACRE, None, [],
  'lactaires-autres', "Gros, jaune ; pied à fossettes ; lait qui jaunit ; épicéas", "Jaune, pied à fossettes"),
 # ---------- Tricholomes et voisins ----------
 ('tricholoma-aurantium', "Tricholome orangé", "Tricholoma aurantium", SI, ["Chapeau orange vif visqueux", "Pied à bracelets orangés sous une zone blanche", "Odeur de farine ; saveur amère"], "Sous conifères, sols calcaires", "Août à novembre", mois(8, 11), "Blanche", ag('convexe', '#e0702a', '#f2ead8', '#e8a060'), "Amer ; sans intérêt.", None, [],
  'tricho-couleurs', "Orange vif visqueux ; pied à bracelets orangés", "Orange à bracelets"),
 ('laccaria-bicolor', "Laccaire bicolore", "Laccaria bicolor", CO, ["Chapeau orange-rosé à brun", "Lames épaisses roses, espacées", "Base du pied à duvet lilas"], "Bois de conifères et bouleaux", "Juillet à novembre", mois(7, 11), "Blanche", ag('convexe', '#c9805a', '#e0a8a0', '#b8805a', largeur=0.8), None, "Petite espèce ; pied coriace.", ["Laccaria proxima"],
  'tricho-couleurs', "Orange-rosé, lames roses épaisses ; base du pied lilas", "Base du pied lilas"),
 ('calocybe-carnea', "Calocybe couleur chair", "Calocybe carnea", CO, ["Petit chapeau rose chair", "Lames blanches serrées", "Dans l'herbe des prés et lisières"], "Prés, pelouses, lisières", "Août à novembre", mois(8, 11), "Blanche", ag('convexe', '#d9a0a0', '#f6f2e8', '#d9a8a8', largeur=0.7), None, "Petite espèce ; bien l'identifier.", [],
  'tricho-couleurs', "Petit, rose chair, lames blanches ; dans les prés", "Rose chair, prés"),
 ('porpolomopsis-calyptriformis', "Hygrophore en capuchon", "Porpolomopsis calyptriformis", SI, ["Chapeau rose, conique très pointu, souvent fendu", "Cireux ; lames roses", "Dans les vieilles prairies"], "Vieilles prairies non amendées", "Septembre à novembre", mois(9, 11), "Blanche", ag('conique', '#e0a0b0', '#f2d0d8', '#f6f2e8'), "Sans intérêt.", PROTEGE, ["Hygrocybe calyptriformis"],
  'tricho-couleurs', "Rose, conique très pointu, cireux ; vieilles prairies", "Rose conique pointu"),
 ('tricholoma-album', "Tricholome blanc", "Tricholoma album", SI, ["Chapeau blanc mat, charnu", "Lames blanches serrées", "Odeur forte, désagréable ; saveur âcre"], "Bois de feuillus (chênes, bouleaux)", "Août à novembre", mois(8, 11), "Blanche", ag('convexe', '#f2efe6', '#f6f2e8', '#f6f2e8'), "Âcre, odeur désagréable ; sans intérêt.", None, [],
  'tricho-sol', "Blanc mat ; odeur forte et désagréable", "Blanc, odeur forte"),
 ('rhodocollybia-maculata', "Collybie maculée", "Rhodocollybia maculata", SI, ["Chapeau blanc taché de roux", "Lames très serrées, tachées de rouille", "En groupes sous conifères"], "Sous conifères, sols acides", "Juillet à novembre", mois(7, 11), "Crème rosé", ag('convexe', '#f0e6d8', '#f2e8d8', '#f2e8d8'), "Amère ; sans intérêt.", None, [],
  'tricho-sol', "Blanc taché de roux, lames très serrées", "Blanc taché de roux"),
 ('tricholoma-vaccinum', "Tricholome couleur de vache", "Tricholoma vaccinum", SI, ["Chapeau roux couvert de mèches laineuses", "Marge très velue", "Sous épicéas"], "Sous épicéas, sols acides", "Août à novembre", mois(8, 11), "Blanche", ag('mamelon', '#a8603a', '#efe2cc', '#c9a07a'), "Amer ; sans intérêt.", None, [],
  'tricho-bruns', "Roux à mèches laineuses, marge très velue ; sous épicéas", "Roux laineux, épicéas"),
 ('tricholoma-fulvum', "Tricholome fauve", "Tricholoma fulvum", SI, ["Chapeau brun-fauve visqueux", "Lames jaunâtres tachées de roux", "Chair jaune dans le pied ; sous bouleaux"], "Sous bouleaux", "Août à novembre", mois(8, 11), "Blanche", ag('convexe', '#9a5a2a', '#ecd8a0', '#b8804a'), "Sans intérêt.", None, ["Tricholoma flavobrunneum"],
  'tricho-bruns', "Brun-fauve visqueux ; chair jaune dans le pied ; bouleaux", "Fauve, chair jaune"),
 ('leucopaxillus-gentianeus', "Leucopaxille amer", "Leucopaxillus gentianeus", SI, ["Chapeau brun-roux, épais", "Lames crème serrées", "Saveur très amère"], "Sous conifères, en cercles", "Août à octobre", mois(8, 10), "Blanche", ag('convexe', '#8a5a3a', '#f2e8d8', '#f2e8d8', largeur=1.1), "Très amer ; sans intérêt.", None, ["Leucopaxillus amarus"],
  'tricho-bruns', "Brun-roux épais, lames crème ; très amer", "Très amer"),
 ('xerula-pudens', "Marasme à long pied", "Xerula pudens", SI, ["Chapeau brun velouté", "Pied très long, couvert de poils bruns", "Pied enraciné profondément"], "Sous feuillus", "Juin à octobre", mois(6, 10), "Blanche", ag('convexe', '#8a6a4a', '#f2ead8', '#8a6a4a', hauteur=1.5), "Sans intérêt.", None, ["Xerula longipes"],
  'tricho-bruns', "Brun velouté ; très long pied couvert de poils bruns", "Pied long et velu"),
 ('tricholoma-caligatum', "Tricholome guêtré", "Tricholoma caligatum", CO, ["Chapeau crème couvert de mèches brunes", "Pied chaussé de bandes brunes sous un anneau", "Odeur épicée ; sous pins du Midi"], "Sous pins, régions méditerranéennes", "Septembre à décembre", mois(9, 12), "Blanche", ag('convexe', '#b8946a', '#f2ead8', '#f2ead8', anneau=True), None, "Bien identifier (anneau, odeur) ; saveur parfois amère.", ["Armillaria caligata"],
  'blanche-anneau-oui', "Crème à mèches brunes ; pied chaussé de brun sous l'anneau ; pins du Midi", "Pied chaussé de brun"),
 ('strobilurus-esculentus', "Collybie des cônes d'épicéa", "Strobilurus esculentus", CO, ["Petit chapeau brun, lisse", "Pied fin et long", "Sur cônes d'épicéa enterrés, au printemps"], "Cônes d'épicéa", "Février à mai", mois(2, 5), "Blanche", ag('convexe', '#7a5a3a', '#f2ead8', '#c9a87a', largeur=0.6), None, "Minuscule ; seuls les chapeaux se consomment.", [],
  'tricho-bois-autres', "Petit brun, au printemps ; sur cônes d'épicéa", "Sur cônes d'épicéa"),
 ('mycena-epipterygia', "Mycène à gaine visqueuse", "Mycena epipterygia", SI, ["Petit chapeau jaune-gris strié, visqueux", "Pied jaune, gluant", "Dans les mousses, sous conifères"], "Mousses, sous conifères", "Août à décembre", mois(8, 12), "Blanche", ag('cloche', '#c9b86a', '#f2ead8', '#e0cc5a', largeur=0.5), "Sans intérêt.", None, [],
  'tricho-bois-autres', "Petit jaune-gris visqueux ; pied jaune gluant ; mousses", "Pied jaune gluant"),
 ('mycena-galopus', "Mycène à pied laiteux", "Mycena galopus", SI, ["Petit chapeau gris strié", "Pied cassé : une goutte de lait blanc", "Dans la litière des bois"], "Litière des bois", "Août à décembre", mois(8, 12), "Blanche", ag('cloche', '#9a948a', '#f2ead8', '#b8b0a4', largeur=0.5), "Sans intérêt.", None, [],
  'tricho-bois-autres', "Petit gris strié ; lait blanc au pied cassé", "Lait blanc au pied"),
 ('hygrophorus-chrysodon', "Hygrophore à flocons d'or", "Hygrophorus chrysodon", CO, ["Chapeau blanc visqueux", "Flocons jaune d'or à la marge et en haut du pied", "Lames espacées blanches"], "Sous feuillus et conifères, sols calcaires", "Septembre à novembre", mois(9, 11), "Blanche", ag('convexe', '#f2efe6', '#f6f2e8', '#f6f2e8'), None, None, [],
  'clitocybes-plus', "Blanc visqueux à flocons jaune d'or", "Flocons jaune d'or"),
 ('cuphophyllus-russocoriaceus', "Hygrophore à odeur de cuir", "Cuphophyllus russocoriaceus", SI, ["Petit blanc ivoire, cireux", "Odeur forte de cuir de Russie (cèdre)", "Dans les prairies"], "Prairies", "Septembre à novembre", mois(9, 11), "Blanche", ag('convexe', '#f2ebdc', '#f6f0e4', '#f6f0e4', largeur=0.6), "Sans intérêt.", None, ["Hygrocybe russocoriacea"],
  'hygrophores-pres', "Petit blanc ivoire ; odeur de cuir de Russie", "Odeur de cuir"),
 # ---------- Pleurotes et voisins sur bois ----------
 ('sarcomyxa-serotina', "Pleurote tardif", "Sarcomyxa serotina", CO, ["Chapeau vert-olive à jaunâtre, visqueux", "Lames orangées serrées", "En fin d'automne et hiver, sur feuillus"], "Bois mort de feuillus (hêtres, aulnes)", "Octobre à février", mois(10, 2), "Jaunâtre", ag('entonnoir', '#8a8a4a', '#e8b860', '#c9b070', bois=True, excentre=True), None, "Chair un peu amère ; bien cuire.", ["Panellus serotinus"],
  'decurrentes-bois-pack', "Vert-olive visqueux, lames orangées ; en hiver", "Vert-olive, en hiver"),
 ('phyllotopsis-nidulans', "Pleurote en nid", "Phyllotopsis nidulans", SI, ["Éventail orange velu", "Lames orange vif", "Odeur forte de chou pourri ; sur bois"], "Bois mort de feuillus et conifères", "Septembre à décembre", mois(9, 12), "Rose", ag('entonnoir', '#e8944a', '#ef7a2a', '#e8944a', bois=True, excentre=True), "Odeur forte ; sans intérêt.", None, [],
  'decurrentes-bois-pack', "Éventail orange velu, lames orange vif ; odeur forte", "Orange velu, odeur forte"),
 ('pleurocybella-porrigens', "Pleurote en oreille", "Pleurocybella porrigens", TX, ["Petits éventails blanc pur, minces", "Lames blanches serrées", "Sur souches de conifères, en montagne"], "Souches de conifères, montagne", "Août à novembre", mois(8, 11), "Blanche", ag('entonnoir', '#f6f2e8', '#f6f2e8', '#f6f2e8', bois=True, excentre=True), "Intoxications graves décrites au Japon (atteinte du cerveau, surtout chez les malades des reins).", None, [],
  'decurrentes-bois-pack', "Blanc pur, minces éventails ; sur conifères", "Blanc pur, conifères"),
 ('panus-conchatus', "Panus en éventail", "Panus conchatus", SI, ["Éventail violacé puis brun-ocre", "Chair coriace", "Lames décurrentes ; sur feuillus"], "Bois mort de feuillus", "Juin à octobre", mois(6, 10), "Blanche", ag('entonnoir', '#8a6a7a', '#c9a8a8', '#8a6a7a', bois=True, excentre=True), "Coriace ; sans intérêt.", None, ["Panus torulosus"],
  'decurrentes-bois-pack', "Éventail violacé puis ocre, coriace", "Violacé coriace"),
 # ---------- Sporée rose ----------
 ('lepista-luscina', "Argouane", "Lepista luscina", CO, ["Chapeau gris-beige à taches en cercles", "Lames grises serrées", "En ronds dans les prés de montagne"], "Prairies, pâturages", "Août à novembre", mois(8, 11), "Rose pâle", ag('convexe', '#a89a8a', '#c9c0b4', '#b8aea0'), None, "Bien cuire.", ["Lepista panaeolus"],
  'rose-autres-pack', "Gris-beige à taches en cercles ; en ronds dans les prés", "Taches en cercles, prés"),
 ('pluteus-leoninus', "Plutée couleur de lion", "Pluteus leoninus", SI, ["Chapeau jaune vif, velouté", "Lames libres blanches puis roses", "Sur bois mort de feuillus"], "Bois mort de feuillus", "Juin à octobre", mois(6, 10), "Rose", ag('convexe', '#e0b83a', '#f2d8d0', '#f2ead8', bois=True, largeur=0.8), "Sans intérêt.", None, [],
  'rose-autres-pack', "Jaune vif velouté, lames roses ; sur bois", "Jaune, sur bois"),
 ('entoloma-incanum', "Entolome à pied vert", "Entoloma incanum", TX, ["Petit chapeau vert-jaune à brun", "Pied vert bleuissant au toucher", "Odeur de souris ; dans les prés calcaires"], "Pelouses calcaires", "Août à octobre", mois(8, 10), "Rose", ag('convexe', '#9aa04a', '#e0d8a0', '#8ac0a0', largeur=0.6), "Toxique.", None, ["Leptonia incana"],
  'rose-autres-pack', "Petit vert-jaune ; pied vert ; odeur de souris", "Vert, odeur de souris"),
 ('macrocystidia-cucumis', "Naucorie à odeur de concombre", "Macrocystidia cucumis", SI, ["Petit chapeau brun foncé à marge claire", "Pied velouté noir en bas", "Forte odeur de concombre ou de poisson"], "Bords de chemins, débris végétaux", "Août à novembre", mois(8, 11), "Rose ocre", ag('cloche', '#5a3a2a', '#d9b8a0', '#3a2a22', largeur=0.6), "Sans intérêt.", None, [],
  'rose-autres-pack', "Petit brun foncé ; odeur de concombre ou de poisson", "Odeur de concombre"),
 # ---------- Sporée brune ----------
 ('pholiota-gummosa', "Pholiote gommeuse", "Pholiota gummosa", SI, ["Chapeau jaune pâle à verdâtre, visqueux", "Petites squames blanches au début", "En touffes sur souches enterrées"], "Souches de feuillus, bords de chemins", "Août à novembre", mois(8, 11), "Brun rouille", ag('convexe', '#c9c08a', '#c9b88a', '#c9b88a', bois=True, anneau=True, touffe=True), "Sans intérêt.", None, [],
  'touffes-brunes-autres', "Jaune pâle verdâtre visqueux ; en touffes sur souches", "Jaune verdâtre visqueux"),
 ('pholiota-flammans', "Pholiote incandescente", "Pholiota flammans", SI, ["Chapeau jaune soufre vif hérissé d'écailles", "Lames jaunes", "Sur souches de conifères"], "Souches de conifères", "Août à novembre", mois(8, 11), "Brun rouille", ag('convexe', '#ecc82a', '#e0c43a', '#ecc84a', bois=True, anneau=True, touffe=True), "Amère ; sans intérêt.", None, [],
  'touffes-brunes-autres', "Jaune soufre vif hérissé d'écailles ; sur conifères", "Jaune vif hérissé"),
 ('agrocybe-pediades', "Agrocybe des pelouses", "Agrocybe pediades", SI, ["Petit chapeau ocre-jaune, lisse", "Lames brunes", "Dans les pelouses et chemins herbeux"], "Pelouses, chemins", "Mai à octobre", mois(5, 10), "Brune", ag('convexe', '#d9b87a', '#8a6a4a', '#e8d8b8', largeur=0.6), "Sans intérêt.", None, ["Agrocybe semiorbicularis"],
  'brune-autres', "Petit ocre-jaune ; dans les pelouses", "Petit ocre, pelouses"),
 ('conocybe-apala', "Conocybe à pied blanc", "Conocybe apala", SI, ["Chapeau crème en cloche allongée, très fragile", "Pied blanc très fin", "Dans les pelouses, vit moins d'un jour"], "Pelouses tondues", "Mai à octobre", mois(5, 10), "Brun rouille", ag('cloche', '#efe2cc', '#c98a4a', '#f6f2e8', largeur=0.6, hauteur=1.3), "Sans intérêt.", None, ["Conocybe albipes"],
  'brune-autres', "Cloche crème très fragile, pied blanc ; pelouses", "Cloche crème fragile"),
 ('tapinella-panuoides', "Paxille faux-pleurote", "Tapinella panuoides", TX, ["Éventail ocre sans pied", "Lames orangées ridées, détachables", "Sur bois de conifères (poutres, souches)"], "Bois de conifères", "Juillet à novembre", mois(7, 11), "Brun ocre", ag('entonnoir', '#c9a06a', '#e0a050', '#c9a06a', bois=True, excentre=True), "Toxique suspect.", None, ["Paxillus panuoides"],
  'brune-autres', "Éventail ocre sans pied, lames orangées ridées ; conifères", "Éventail ocre, lames ridées"),
 ('cortinarius-sanguineus', "Cortinaire sanguin", "Cortinarius sanguineus", TX, ["Entièrement rouge sang : chapeau, lames et pied", "Petit chapeau soyeux", "Sous conifères, sols acides"], "Sous conifères, mousses", "Août à novembre", mois(8, 11), "Brun rouille", ag('convexe', '#8a1a1a', '#9a2a1e', '#9a2a1e', largeur=0.7), "Toxique ; de la famille des cortinaires mortels.", None, ["Dermocybe sanguinea"],
  'cortinaires-autres', "Entièrement rouge sang ; sous conifères", "Tout rouge sang"),
 ('phlegmacium-glaucopus', "Cortinaire à pied glauque", "Phlegmacium glaucopus", SI, ["Chapeau fauve à fibrilles, visqueux", "Lames et haut du pied bleutés", "Pied à bulbe ; sous conifères"], "Sous conifères", "Août à novembre", mois(8, 11), "Brun rouille", ag('convexe', '#b8804a', '#a8a0b8', '#a8b0c0', bulbe=True), "Sans intérêt ; risque de confusion.", None, ["Cortinarius glaucopus"],
  'cortinaires-autres', "Fauve visqueux, lames et pied bleutés", "Pied bleuté"),
 ('cortinarius-mucosus', "Cortinaire muqueux", "Cortinarius mucosus", SI, ["Chapeau brun-orange très visqueux", "Pied blanc couvert de mucus", "Sous les pins, sols sableux"], "Sous pins, landes", "Août à novembre", mois(8, 11), "Brun rouille", ag('convexe', '#b8602a', '#c9a87a', '#f2ece0'), "Sans intérêt ; risque de confusion.", None, [],
  'cortinaires-autres', "Brun-orange très visqueux, pied blanc gluant ; pins", "Très visqueux, pins"),
 # ---------- Sporée noire ----------
 ('protostropharia-semiglobata', "Strophaire hémisphérique", "Protostropharia semiglobata", SI, ["Chapeau jaune paille en demi-sphère, visqueux", "Pied long, anneau fugace", "Sur crottin et bouses"], "Fumier, pâturages", "Mai à novembre", mois(5, 11), "Pourpre-noire", ag('convexe', '#e0c870', '#5a4a4a', '#efe2b8', anneau=True, hauteur=1.3, largeur=0.6), "Sans intérêt.", None, ["Stropharia semiglobata"],
  'noire-plus', "Jaune paille en demi-sphère, visqueux ; sur crottin", "Jaune, sur crottin"),
 ('panaeolus-semiovatus', "Panéole coprophile", "Panaeolus semiovatus", SI, ["Grand chapeau crème en œuf", "Lames noires tachetées, anneau", "Sur crottin de cheval"], "Crottin, pâturages", "Mai à novembre", mois(5, 11), "Noire", ag('cloche', '#efe2cc', '#3a3430', '#efe2cc', anneau=True, hauteur=1.4), "Sans intérêt.", None, ["Panaeolus separatus"],
  'noire-plus', "Grand crème en œuf, anneau ; sur crottin de cheval", "Crème en œuf, anneau"),
 ('panaeolus-foenisecii', "Panéole des moissons", "Panaeolus foenisecii", TX, ["Petit chapeau brun hygrophane, pâlissant", "Lames brunes tachetées", "Dans les pelouses tondues"], "Pelouses, jardins", "Mai à octobre", mois(5, 10), "Brun foncé", ag('cloche', '#8a6a4a', '#5a4030', '#c9b8a0', largeur=0.6), "Toxique suspect (petite espèce des pelouses).", None, ["Panaeolina foenisecii"],
  'noire-plus', "Petit brun pâlissant ; dans les pelouses tondues", "Petit brun des pelouses"),
 ('gomphidius-roseus', "Gomphide rose", "Gomphidius roseus", CO, ["Chapeau rose corail, visqueux", "Lames décurrentes grises", "Souvent à côté du bolet des bouviers ; sous pins"], "Sous pins", "Août à novembre", mois(8, 11), "Noire", ag('entonnoir', '#d9605a', '#9a948a', '#f2e8e0'), None, "Petit ; retirer la cuticule gluante.", [],
  'gomphides', "Rose corail visqueux ; sous pins", "Rose corail, pins"),
 # ---------- Bolets ----------
 ('cyanoboletus-pulverulentus', "Bolet pulvérulent", "Cyanoboletus pulverulentus", CO, ["Chapeau brun, pores jaunes", "Tout bleuit en noir-bleu dès qu'on le touche", "Sous chênes et hêtres"], "Sous feuillus", "Juillet à octobre", mois(7, 10), "Brun olive", bo('#6a4a2e', '#ecd24a', '#e0b84a', hauteur=1.0), None, BOLETS_CUIRE, ["Boletus pulverulentus"],
  'bolets-bleus-plus', "Brun ; tout bleuit en noir-bleu dès qu'on le touche", "Noircit au toucher"),
 ('xerocomellus-armeniacus', "Bolet abricot", "Xerocomellus armeniacus", CO, ["Chapeau abricot à rose, velouté", "Cuticule qui se craquelle en vieillissant", "Pores jaunes ; sous chênes"], "Sous chênes et châtaigniers", "Juin à octobre", mois(6, 10), "Brun olive", bo('#e08a5a', '#ecd24a', '#e0b870', hauteur=1.0, epaisseur=0.8), None, BOLETS_CUIRE, ["Xerocomus armeniacus"],
  'bolets-bleus-plus', "Abricot à rose velouté, cuticule craquelée ; sous chênes", "Abricot velouté"),
 ('rubroboletus-rubrosanguineus', "Bolet rouge sang", "Rubroboletus rubrosanguineus", TX, ["Chapeau blanchâtre teinté de rose", "Pores rouges, pied à réseau rouge", "Chair bleuissant ; sous sapins et épicéas"], "Sous sapins et épicéas, calcaire", "Juillet à octobre", mois(7, 10), "Brun olive", bo('#e8c8c0', '#c0322a', '#e0a050', reticule=True, hauteur=1.1), DIG, None, ["Boletus rubrosanguineus"],
  'pores-rouges-pack', "Blanc rosé, pores rouges, réseau rouge ; sous sapins", "Blanc rosé, sous sapins"),
 ('rubroboletus-legaliae', "Bolet de Le Gal", "Rubroboletus legaliae", TX, ["Chapeau rose-chamois", "Pores rouges, réseau rouge sur le pied", "Odeur de chicorée ; sous chênes"], "Sous chênes, sols acides", "Juillet à octobre", mois(7, 10), "Brun olive", bo('#d9a090', '#c0322a', '#e0a050', reticule=True, hauteur=1.1), DIG, None, ["Boletus legaliae"],
  'pores-rouges-pack', "Rose-chamois, odeur de chicorée ; sous chênes", "Odeur de chicorée"),
 ('rubroboletus-lupinus', "Bolet des loups", "Rubroboletus lupinus", TX, ["Chapeau jaunâtre à rosé", "Pores rouges, pied sans réseau", "Chair bleuissant ; sous chênes, calcaire"], "Sous chênes", "Juillet à octobre", mois(7, 10), "Brun olive", bo('#d9b090', '#c0322a', '#e0b050', hauteur=1.0), DIG, None, ["Boletus lupinus"],
  'pores-rouges-pack', "Jaunâtre à rosé, pied sans réseau ; sous chênes", "Pied sans réseau"),
 ('imperator-rhodopurpureus', "Bolet pourpre", "Imperator rhodopurpureus", TX, ["Chapeau rose-vineux bosselé", "Pores rouges, réseau rouge en relief", "Chair jaune bleuissant fort"], "Sous chênes et hêtres", "Juillet à octobre", mois(7, 10), "Brun olive", bo('#a8505a', '#c0322a', '#e0a050', reticule=True, hauteur=1.1), DIG, None, ["Boletus rhodopurpureus"],
  'pores-rouges-pack', "Rose-vineux bosselé, réseau rouge en relief", "Rose-vineux bosselé"),
 ('aureoboletus-gentilis', "Bolet cramoisi", "Aureoboletus gentilis", CO, ["Petit chapeau rose-vineux gluant", "Pores jaune-rosé, chair immuable", "Sous feuillus, au sol"], "Sous chênes et châtaigniers", "Juin à octobre", mois(6, 10), "Brun olive", bo('#b8605a', '#ecd06a', '#e0b090', hauteur=0.9, epaisseur=0.8), None, "Petit ; à bien cuire.", ["Aureoboletus cramesinus"],
  'bolets-immuables-plus', "Petit, rose-vineux gluant ; pores jaune-rosé", "Rose-vineux gluant"),
 ('chalciporus-amarellus', "Bolet nain", "Chalciporus amarellus", SI, ["Petit chapeau brun-rose", "Pores roses à rose-orangé", "Saveur poivrée ; sous conifères"], "Sous conifères", "Juillet à octobre", mois(7, 10), "Brun", bo('#a8705a', '#d9807a', '#e0b090', hauteur=0.9, epaisseur=0.7), "Poivré ; sans intérêt.", None, [],
  'bolets-immuables-plus', "Petit brun-rose, pores roses ; saveur poivrée", "Pores roses, poivré"),
 ('suillus-mediterraneensis', "Bolet méditerranéen", "Suillus mediterraneensis", CO, ["Chapeau jaune-orangé très gluant", "Pores jaunes, pied ponctué sans anneau", "Sous les pins du littoral"], "Pins du littoral méditerranéen", "Octobre à janvier", mois(10, 1), "Brun", bo('#e0a03a', '#e0c84a', '#ecdcb0', ponctue=True, hauteur=1.0), None, "Retirer la cuticule gluante, laxative.", [],
  'bolets-immuables-plus', "Jaune-orangé très gluant ; pins du littoral", "Gluant, pins du littoral"),
 ('suillus-tridentinus', "Bolet du Trentin", "Suillus tridentinus", CO, ["Chapeau orange-roux gluant", "Pores orange, anneau", "Sous les mélèzes, sols calcaires"], "Sous mélèzes, calcaire", "Juillet à octobre", mois(7, 10), "Brun", bo('#c9602a', '#e08a3a', '#e8b870', anneau=True, hauteur=1.0), None, "Retirer la cuticule gluante, laxative.", [],
  'suillus-anneau', "Orange-roux, pores orange ; sous mélèzes", "Pores orange, mélèzes"),
 ('leccinellum-lepidum', "Bolet des chênes verts", "Leccinellum lepidum", CO, ["Chapeau jaune-ocre, bosselé", "Pied à scabres pâles", "Sous les chênes verts, dans le Midi"], "Chênes verts, Midi", "Octobre à janvier", mois(10, 1), "Brun", bo('#c9a04a', '#ecd24a', '#ecdc8a', scabres='#c9a03a', hauteur=1.1), None, BOLETS_CUIRE, ["Leccinum lepidum"],
  'leccinum-autres', "Jaune-ocre bosselé ; sous les chênes verts du Midi", "Jaune, chênes verts"),
 # ---------- Plis, aiguillons ----------
 ('cantharellus-friesii', "Girolle abricot", "Cantharellus friesii", CO, ["Petite girolle orange-abricot", "Plis rosés", "Sous hêtres et chênes"], "Sous feuillus, sols acides", "Juin à octobre", mois(6, 10), "Blanche", dict(type='chanterelle', chapeau='#ef8a4a'), None, PROTEGE, [],
  'plis-autres', "Petite, orange-abricot à plis rosés", "Petite abricot"),
 ('craterellus-melanoxeros', "Chanterelle noircissante", "Craterellus melanoxeros", CO, ["Chapeau jaune-brun en entonnoir", "Plis lilas-gris", "Noircit en vieillissant et au toucher"], "Sous feuillus", "Juillet à octobre", mois(7, 10), "Blanche", dict(type='chanterelle', chapeau='#b8904a'), None, "Rare : à ménager.", ["Cantharellus melanoxeros"],
  'plis-autres', "Jaune-brun, plis lilas ; noircit en vieillissant", "Noircit, plis lilas"),
 ('hydnellum-ferrugineum', "Hydne ferrugineux", "Hydnellum ferrugineum", SI, ["Chapeau brun-roux bosselé, velouté", "Perle des gouttes rouges quand il est jeune", "Chair brun rouillé ; sous conifères"], "Sous conifères, sols pauvres", "Août à novembre", mois(8, 11), "Brune", dict(type='agaric', forme='plat', chapeau='#8a4a2a', hymenium='#7a4a32', pied='#7a4a32', feuilles=True), "Coriace ; sans intérêt.", PROTEGE, [],
  'hydnes-autres', "Brun-roux bosselé, chair rouillée ; sous conifères", "Brun-roux, chair rouillée"),
]

# Questions où les espèces du pack sont regroupées dans une sous-question « autres espèces »
SOUS_QUESTIONS = {
  'consoles-minces-autres': 'consoles-minces-pack', 'consoles-dures-autres': 'consoles-dures-pack',
  'consoles-molles-autres': 'consoles-molles-pack', 'polypores-pied': 'polypores-pied-pack',
  'lepiotes-autres': 'lepiotes-pack', 'russules-rouges': 'russules-rouges-pack', 'lactaires-blancs': 'lactaires-blancs-pack',
  'tricho-couleurs': 'tricho-couleurs-pack', 'tricho-bruns': 'tricho-bruns-pack', 'boules-plus': 'boules-pack',
  'decurrentes-bois-autres': 'decurrentes-bois-pack', 'rose-autres': 'rose-autres-pack', 'pores-rouges-autres': 'pores-rouges-pack',
}
_PARENT = {v: k for k, v in SOUS_QUESTIONS.items()}


def _par_question():
    """question cible -> [(texte, id, court)] ; les sous-questions sont rattachées à leur question parente."""
    g = {}
    for x in L:
        qid = x[13]
        qid = SOUS_QUESTIONS.get(qid, qid)  # écrit avec le nom de la question parente ou de la sous-question
        g.setdefault(qid, []).append((x[14], x[0], x[15]))
    return g


def appliquer(racine, Q):
    """Ajoute les branches du pack à l'arbre de la clé (après cle_ajouts)."""
    index = {}
    def visiter(n):
        if 'espece' in n: return
        index[n['id']] = n
        for o in n['options']: visiter(o['suite'])
    visiter(racine)
    for qid, opts in _par_question().items():
        if qid in _PARENT:
            parent = index[_PARENT[qid]]
            assert all(o['reponse'] != AUTRES for o in parent['options']), qid
            parent['options'].append({'reponse': AUTRES, 'suite': Q(qid, 'Aspect ?', [(t, sp) for t, sp, _c in opts])})
        else:
            n = index[qid]
            i = next((k for k, o in enumerate(n['options']) if o['reponse'] == AUTRES), len(n['options']))
            n['options'][i:i] = [{'reponse': t, 'suite': {'espece': sp}} for t, sp, _c in opts]


def courts(C):
    """Réponses courtes des branches du pack (mêmes positions que appliquer())."""
    for qid, opts in _par_question().items():
        if qid in _PARENT:
            C[_PARENT[qid]].append('Autres')
            C[qid] = [c for _t, _sp, c in opts]
        else:
            i = C[qid].index('Autres') if 'Autres' in C[qid] else len(C[qid])
            C[qid][i:i] = [c for _t, _sp, c in opts]


def construire():
    out = []
    for (id_, nom, latin, statut, crit, habitat, saison, m, sporee, schema, tox, prec, autres, *_cle) in L:
        out.append({"id": id_, "nom": nom, "latin": latin, "autres_noms": autres, "statut": statut, "rang": "secondaire", "pack": PACK,
                    "precaution": prec, "toxicite": tox, "criteres": crit, "habitat": habitat, "saison": saison, "sporee": sporee,
                    "schema": schema, "mois": m, "confusions": [], "sources": [G1, G2] + ([ANSES] if statut in ('toxique', 'mortel') else [])})
    return out


# Sosies (réciproques) : (espèce du pack, espèce existante, texte pour la 1re, texte pour la 2e)
SOSIES = [
 ('amanita-battarrae', 'amanita-vaginata', "L'amanite vaginée est grise, sans bande sombre ; l'amanite à cocarde est brun olive avec une large bande sombre près de la marge.", "L'amanite à cocarde est brun olive, avec une bande sombre près de la marge et une volve teintée de roux."),
 ('amanita-echinocephala', 'amanita-virosa', "L'amanite vireuse, mortelle, est lisse et sans verrues, à volve en sac ; l'amanite épineuse est couverte de verrues pointues et a un bulbe.", "L'amanite épineuse a un chapeau couvert de verrues pointues et un bulbe radicant (pas de volve en sac)."),
 ('macrolepiota-excoriata', 'macrolepiota-procera', "La coulemelle est très grande, à pied chiné ; la lépiote excoriée est moyenne, à pied lisse et peau qui pèle en lambeaux.", "La lépiote excoriée est plus petite, à pied lisse (non chiné), dans les prés."),
 ('lepiota-ignivolvata', 'lepiota-cristata', "La lépiote crêtée sent le caoutchouc et a de petites écailles brunes ; la lépiote à base orange a un bourrelet orange vif au bas du pied.", "La lépiote à base orange a un bourrelet orange vif au bas du pied : à rejeter aussi."),
 ('russula-aurea', 'russula-emetica', "La russule émétique est rouge à lames blanches, très âcre ; la russule dorée a des lames et un pied jaunes et une saveur douce.", "La russule dorée a les lames et le pied jaune d'or, et une saveur douce."),
 ('russula-fragilis', 'russula-emetica', "La russule émétique est plus grande, rouge vif ; la russule fragile est petite, pourpre-violacé à centre sombre.", "La russule fragile est plus petite, pourpre-violacé à centre sombre, très fragile."),
 ('russula-aeruginea', 'russula-heterophylla', "La russule hétérophylle a des lames blanches non tachées et pousse sous feuillus ; la russule vert-de-gris a des lames tachées de rouille, sous bouleaux.", "La russule vert-de-gris a des lames crème tachées de rouille et pousse sous les bouleaux."),
 ('russula-chloroides', 'russula-delica', "La russule sans lait a des lames sans reflet ; la russule à lames glauques a des reflets bleu-vert sur les lames près du pied.", "La russule à lames glauques a des reflets bleu-vert sur les lames, près du pied."),
 ('lactarius-rufus', 'lactarius-quietus', "Le lactaire tranquille, comestible, a un lait doux et une odeur de punaise ; le lactaire roux a un mamelon pointu et un lait très âcre.", "Le lactaire roux a un mamelon pointu et un lait très âcre (goûter du bout de la langue, puis recracher)."),
 ('lactarius-pubescens', 'lactarius-torminosus', "Le lactaire à toison est rose saumon zoné ; le lactaire pubescent est plus pâle, blanc-rosé, sans zones nettes.", "Le lactaire pubescent est plus petit et plus pâle, blanc-rosé, sans zones."),
 ('lactarius-scrobiculatus', 'lactarius-chrysorrheus', "Le lactaire à lait jaunissant est petit, sous chênes ; le lactaire à fossettes est gros, à pied creusé de fossettes, sous épicéas.", "Le lactaire à fossettes est gros, jaune, à pied creusé de fossettes, sous épicéas."),
 ('tricholoma-aurantium', 'tricholoma-equestre', "Le tricholome équestre, toxique, est jaune soufre ; le tricholome orangé est orange vif avec des bracelets orangés sur le pied.", "Le tricholome orangé est orange vif, avec des bracelets orangés sur le pied, et amer."),
 ('laccaria-bicolor', 'laccaria-laccata', "Le laccaire laqué a une base du pied blanche ; le laccaire bicolore a un duvet lilas à la base du pied.", "Le laccaire bicolore a un duvet lilas à la base du pied."),
 ('sarcomyxa-serotina', 'pleurotus-ostreatus', "Le pleurote en huître est gris, à lames blanches ; le pleurote tardif est vert-olive, à lames orangées.", "Le pleurote tardif a un chapeau vert-olive visqueux et des lames orangées."),
 ('pleurocybella-porrigens', 'pleurotus-ostreatus', "Le pleurote en huître est gris et charnu, sur feuillus ; le pleurote en oreille est blanc pur, très mince, sur conifères : toxique.", "Le pleurote en oreille est blanc pur, très mince, sur souches de conifères : à rejeter."),
 ('lepista-luscina', 'lepista-nuda', "Le pied bleu est tout violet ; l'argouane est gris-beige, avec des taches en cercles sur le chapeau.", "L'argouane est gris-beige, sans violet, avec des taches en cercles."),
 ('cortinarius-sanguineus', 'cortinarius-semisanguineus', "Le cortinaire semi-sanguin a un chapeau ocre et seulement les lames rouges ; le cortinaire sanguin est rouge sang partout.", "Le cortinaire sanguin est entièrement rouge sang (chapeau, lames et pied)."),
 ('cyanoboletus-pulverulentus', 'imleria-badia', "Le bolet bai bleuit peu, ses pores seuls ; le bolet pulvérulent devient noir-bleu partout dès qu'on le touche.", "Le bolet pulvérulent devient noir-bleu partout au moindre contact."),
 ('rubroboletus-legaliae', 'rubroboletus-satanas', "Le bolet satan est blanc grisâtre, très massif ; le bolet de Le Gal est rose-chamois et sent la chicorée.", "Le bolet de Le Gal a un chapeau rose-chamois et une odeur de chicorée."),
 ('rubroboletus-lupinus', 'suillellus-queletii', "Le bolet de Quélet a des pores orange et une base du pied rouge betterave ; le bolet des loups a des pores rouges et un chapeau rosé.", "Le bolet des loups a des pores rouges et un chapeau jaunâtre rosé."),
 ('cantharellus-friesii', 'cantharellus-cibarius', "La girolle est jaune d'œuf et plus grande ; la girolle abricot est petite, orange-abricot à plis rosés.", "La girolle abricot est plus petite, orange-abricot, à plis rosés : rare, à laisser."),
 ('craterellus-melanoxeros', 'craterellus-tubaeformis', "La chanterelle en tube a un chapeau brun et des plis gris ; la chanterelle noircissante a des plis lilas et noircit.", "La chanterelle noircissante a des plis lilas-gris et noircit en vieillissant."),
 ('scleroderma-areolatum', 'scleroderma-verrucosum', "Le scléroderme verruqueux a un long pied plissé ; le scléroderme aréolé a de petites écailles en aréoles et un pied court.", "Le scléroderme aréolé a de fines écailles en aréoles et un pied très court."),
 ('lycoperdon-nigrescens', 'lycoperdon-perlatum', "La vesse-de-loup perlée est blanche ; la vesse-de-loup noircissante est brun foncé, à épines groupées en étoiles.", "La vesse-de-loup noircissante est brun foncé, à épines sombres groupées en petites étoiles."),
 ('phallus-hadriani', 'phallus-impudicus', "Le satyre puant a un œuf blanc ; le satyre des dunes a un œuf rose-violacé et pousse dans les dunes.", "Le satyre des dunes a un œuf rose-violacé et pousse dans le sable."),
 ('kretzschmaria-deusta', 'daldinia-concentrica', "La daldinie forme des boules dures sur frêne ; l'ustuline brûlée forme une croûte plate cassante à la base des hêtres.", "L'ustuline brûlée forme une croûte noire plate et cassante, à la base des arbres."),
]


def appliquer_sosies(E):
    d = {e['id']: e for e in E}
    for a, b, ta, tb in SOSIES:
        for x, y, t in ((a, b, ta), (b, a, tb)):
            if y not in d[x]['confusions']: d[x]['confusions'].append(y)
            d[x].setdefault('distinguer', {})[y] = t


if __name__ == '__main__':
    P = os.path.join(ROOT, 'data', 'especes.json')
    E = json.load(open(P, encoding='utf-8')); ids = {e['id'] for e in E}
    assert len({x[0] for x in L}) == len(L), 'identifiants en double'
    n = 0
    for e in construire():
        if e['id'] not in ids: E.append(e); n += 1
    if n: appliquer_sosies(E)
    json.dump(E, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(n, 'espèces du pack ajoutées ;', len(E), 'au total')
