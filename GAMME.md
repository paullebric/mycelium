# La gamme Ombelle

Cartes d'identification de la nature, toutes construites sur le même moteur (carte en arbre,
clé dichotomique, fiches, carnet, filtres, dons). Éditeur sur le Play Store : **Ombelle**.

| App | Domaine | Titre Play Store (30 car. max) | Statut |
|---|---|---|---|
| **mycélium** | champignons | mycélium · clé des champignons | publiée (test fermé) |
| **Sylve** | arbres | Sylve · clé des arbres | à faire |
| **Floréal** | plantes sauvages (comestibles, toxiques…) | Floréal · clé des plantes | à faire |
| **Posidonie** | vie sous-marine (Méditerranée) | Posidonie · clé de la mer | à faire |
| **Avis** | oiseaux | Avis · clé des oiseaux | idée |
| **Sente** | mammifères (et leurs traces) | Sente · clé des mammifères | idée (nom provisoire) |
| **Mue** | reptiles et amphibiens (~80 espèces) | Mue · reptiles et amphibiens | idée (nom provisoire) |
| **Estran** | pêche à pied (coquillages, crabes, algues) | Estran · pêche à pied | idée |

Idées pour plus tard : **insectes** (commencer par les papillons de jour ou les libellules ;
noms possibles Élytre, Chrysalide, Envol) (le bord de mer est devenu Estran).

## Direction artistique

| App | Thème | Couleurs |
|---|---|---|
| **mycélium** | sombre | inchangé : fond `#0C120F`, panneaux `#121A15`/`#17211B`, texte `#E6EEE8`, accent menthe `#8DF5C0`, ambre `#FFB547` |
| **Sylve** | clair « lin & rouille » | fond `#FAF7F0`, panneaux `#FDFBF6`/`#FFFFFF`, texte `#2C2419`, accent rouille `#B8582A`, vert mousse `#6A8F3A` |
| **Sylve · hiver** | clair « givre & écorce » (carte d'hiver) | fond `#F1F2EF`, panneaux `#F8F9F7`/`#FFFFFF`, texte `#26292A`, accent brun écorce `#7A5238`, bleu-gris `#5B7C8C` |
| **Floréal** | entre-deux « menthe pâle » | fond `#D8EFE4`, panneaux `#E6F5EC`/`#FFFFFF`, texte `#1C362A`, accent rose `#E7799F`, vert `#4E9B6E` |
| **Posidonie** | entre-deux « bleu profond » | fond `#142D4C`, panneaux `#1A3658`/`#203F64`, texte `#EDF4FB`, accent bleu `#79C8F2`, corail `#FF9A7E` |
| **Avis** | clair « blanc, noir & jaune » | fond `#FFFFFF`, panneau `#F5F2EA`, texte et accent noir `#1F1D1A`, jaune `#F2C230` |
| **Sente** | sombre « nuit & ambre » | fond `#1A1C22`, panneau `#272A33`, texte `#F1E9DC`, accent ambre `#E8A04A`, crème `#F4E4C8` |
| **Estran** | clair « écume, ardoise & algues » | fond `#FAFBF9`, panneau `#E5EDE9`, texte `#24323C`, accent ardoise `#3F5E6E`, vert fucus `#5E8F4E`, corail `#F08A6C` |
| **Mue** | clair « sable & jade » | fond `#F3EEDF`, panneau `#FFFFFF`, texte `#26302C`, accent jade `#178A62`, ocre `#E0A83C` |

- Logos de la même famille (`gamme/logos/`) : carré arrondi sur fond teinté (sombre pour mycélium et
  Posidonie, clair pour Sylve et Floréal), courbes de niveau
  en filigrane, filaments lumineux avec un nœud creux au centre et des points de couleur aux extrémités.
  Retenus : mycélium = champignon à anneau et volve ; Sylve = arbre et racines rouille sur lin ;
  Floréal = fleur verte à 5 pétales en petits arbres de clé, sur menthe pâle, points roses ; Posidonie = corail avec algue et bulles ;
  Avis = plume courbe noire dont les barbes se divisent, points jaunes ; Sente = empreinte de patte ambre ;
  Mue = carapace de tortue en alvéoles, jade et ocre ; Estran = coquille Saint-Jacques ardoise, points vert fucus et corail (propositions dans `gamme/propositions/`, `generateur4.py` à `generateur7.py`).
  Sources SVG générées par `generateur.py` / `generateur2.py` / `generateur3.py` (fonds clairs) (version de travail, à affiner en HD).
- Communs à toutes : polices, organisation des écrans, couleurs de danger (vert comestible,
  orange toxique, rouge mortel).

- Mention dans chaque app : « *nom*, par Ombelle ».
- Description courte (80 car.) : toujours avec « Identifiez … » en toutes lettres
  (ex. « Identifiez les champignons de France pas à pas : 495 espèces, sans connexion. »).
- Vérifier la disponibilité des noms (Play Store, Google, INPI) avant chaque lancement.

## Organisation

1. ✓ Moteur commun extrait dans `moteur/` (paquet Dart `ombelle_moteur`) ; `app-flutter/` est la coquille
   de mycélium (configuration, palette, données, Android). Captures identiques avant / après.
2. ✓ Configurable par app : couleurs (`Palette`), nom, clés de stockage, statuts, vocabulaire et textes
   de prudence (`ConfigApp`). Reste à rendre configurables les dessins propres aux champignons
   (champignon du carnet vide, animation des chapeaux, logo animé de l'accueil).
3. Renommer le dépôt en `ombelle` au lancement de la 2ᵉ app, dans cet ordre :
   site publié dans `/mycelium/` → renommage du dépôt → nouvelle adresse de politique de
   confidentialité dans la Play Console → petit dépôt `mycelium` de redirection pour les anciens liens.
4. Chaque nouvelle app : son identifiant Android, sa signature, sa fiche, son test fermé (12 testeurs, 14 jours).

## Sylve : deux clés selon la saison

- Clé « avec feuilles » (`sylve/data/cle_feuilles.json`) et clé d'hiver (`sylve/data/cle_hiver.json`, bourgeons,
  écorce, fruits restés sur l'arbre). Chaque clé contient les 80 arbres une seule fois.
- Choix automatique selon la date : mai à septembre avec feuilles, décembre à février hiver ; en avril, octobre
  et novembre, la question « L'arbre a-t-il encore ses feuilles ? » est posée au bouton Démarrer.
- Pastille simple dans l'en-tête (« Feuilles » / « Hiver ») qui ouvre un petit menu : avec feuilles, hiver, automatique.
- Changement de clé animé (les feuilles tombent, la carte se redessine) avec passage à la palette d'hiver.
- Carnet : « Goûté » à la place de « Mangé », pour les arbres à fruits comestibles. Identifiant Android : `fr.ombelle.sylve`.

