# La gamme Ombelle

Cartes d'identification de la nature, toutes construites sur le même moteur (carte en arbre,
clé dichotomique, fiches, carnet, filtres, dons). Éditeur sur le Play Store : **Ombelle**.

| App | Domaine | Titre Play Store (30 car. max) | Statut |
|---|---|---|---|
| **mycélium** | champignons | mycélium · clé des champignons | publiée (test fermé) |
| **Sylve** | arbres | Sylve · clé des arbres | à faire |
| **Floréal** | plantes sauvages (comestibles, toxiques…) | Floréal · clé des plantes | à faire |
| **Posidonie** | vie sous-marine (Méditerranée) | Posidonie · clé de la mer | à faire |

## Direction artistique

| App | Thème | Couleurs |
|---|---|---|
| **mycélium** | sombre | inchangé : fond `#0C120F`, panneaux `#121A15`/`#17211B`, texte `#E6EEE8`, accent menthe `#8DF5C0`, ambre `#FFB547` |
| **Sylve** | clair « lin & rouille » | fond `#FAF7F0`, panneaux `#FDFBF6`/`#FFFFFF`, texte `#2C2419`, accent rouille `#B8582A`, vert mousse `#6A8F3A` |
| **Floréal** | entre-deux « menthe pâle » | fond `#D8EFE4`, panneaux `#E6F5EC`/`#FFFFFF`, texte `#1C362A`, accent rose `#E7799F`, vert `#4E9B6E` |
| **Posidonie** | entre-deux « bleu profond » | fond `#142D4C`, panneaux `#1A3658`/`#203F64`, texte `#EDF4FB`, accent bleu `#79C8F2`, corail `#FF9A7E` |

- Logos de la même famille (`gamme/logos/`) : carré arrondi sur fond teinté (sombre pour mycélium et
  Posidonie, clair pour Sylve et Floréal), courbes de niveau
  en filigrane, filaments lumineux avec un nœud creux au centre et des points de couleur aux extrémités.
  Retenus : mycélium = champignon à anneau et volve ; Sylve = arbre et racines brun écorce sur lin,
  points rouille et mousse ; Floréal = fleur rose à 5 pétales en petits arbres de clé, sur blanc, points verts ; Posidonie = corail avec algue et bulles.
  Sources SVG générées par `generateur.py` / `generateur2.py` / `generateur3.py` (fonds clairs) (version de travail, à affiner en HD).
- Communs à toutes : polices, organisation des écrans, couleurs de danger (vert comestible,
  orange toxique, rouge mortel).

- Mention dans chaque app : « *nom*, par Ombelle ».
- Description courte (80 car.) : toujours avec « Identifiez … » en toutes lettres
  (ex. « Identifiez les champignons de France pas à pas : 495 espèces, sans connexion. »).
- Vérifier la disponibilité des noms (Play Store, Google, INPI) avant chaque lancement.

## Organisation prévue (pas encore faite)

1. Extraire le moteur commun dans ce dépôt, sans rien changer pour mycélium (tests de parité).
2. Rendre configurables les éléments propres à chaque domaine (statuts, vocabulaire, couleurs, textes).
3. Renommer le dépôt en `ombelle` au lancement de la 2ᵉ app, dans cet ordre :
   site publié dans `/mycelium/` → renommage du dépôt → nouvelle adresse de politique de
   confidentialité dans la Play Console → petit dépôt `mycelium` de redirection pour les anciens liens.
4. Chaque nouvelle app : son identifiant Android, sa signature, sa fiche, son test fermé (12 testeurs, 14 jours).
