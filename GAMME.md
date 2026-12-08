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
| **mycélium** | sombre | nuit, menthe, ambre, vermillon (inchangé) |
| **Sylve** | clair | papier crème, or brun d'automne, vert mousse, rouille |
| **Floréal** | entre-deux | vert clair, rose, blanc (variante à choisir : sauge / vert d'eau / rose pâle) |
| **Posidonie** | entre-deux | bleu-gris profond, bleu lagon, corail |

- Logos de la même famille : carré arrondi, lettre initiale en serif suivie d'un point de couleur,
  petite ombelle en bas (signature Ombelle). Seules les couleurs changent.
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
