# estran dans la Play Console : création et test interne

Identifiant : `fr.ombelle.estran` · version 0.1 (code 1) · éditeur Ombelle.

## 1. Créer l'application

Play Console → **Toutes les applications** → **Créer une application**

| Champ | Réponse |
|---|---|
| Nom de l'application | estran · pêche à pied |
| Langue par défaut | Français (France) – fr-FR |
| Application ou jeu | Application |
| Gratuite ou payante | Gratuite |
| Déclarations | cocher les deux (règles du programme, lois d'exportation américaines) |

## 2. Test interne

**Tester → Tests internes**

1. Onglet **Testeurs** → choisir la liste « Ombelle testeurs ».
2. **Créer une version** :
   - signature : accepter **« Utiliser la signature d'application Play »** ;
   - importer `estran-0.1.aab` ;
   - nom de la version : `0.1` ;
   - notes de version (fr-FR) :
     ```
     Première version de test d'estran : 93 espèces de l'estran (coquillages, crabes et crevettes, oursins, méduses, algues), une clé pas à pas et une carte en anneaux de marée, de la plage aux grandes marées.
     ```
3. **Enregistrer → Examiner la version → Lancer le déploiement**.
4. Onglet **Testeurs** → copier le **lien d'inscription** et l'envoyer aux testeurs.

## 3. Contenu de l'application (Règles → Contenu de l'application)

| Rubrique | Réponse |
|---|---|
| Règles de confidentialité | `https://paullebric.github.io/mycelium/confidentialite-estran.html` |
| Accès à l'application | Toutes les fonctionnalités sont disponibles sans restriction |
| Annonces | Non |
| Classification du contenu | Catégorie « Référence, actualités ou enseignement » ; **Non** partout, sauf **achats numériques : Oui** (dons intégrés) |
| Public cible | 13 ans et plus (pas « enfants », pour éviter le programme Familles) |
| Sécurité des données | Aucune donnée collectée ni partagée (le carnet reste sur l'appareil ; pas d'appareil photo ni de position) |
| Applications gouvernementales | Non |
| Fonctionnalités financières | Aucune |
| Santé | Aucune fonctionnalité de santé |
| Actualités | Non |

## 4. Fiche Play Store (Développer la présence → Fiche principale)

- **Nom** : estran · pêche à pied
- **Description courte** (80 car. max) :
  ```
  Reconnaissez coquillages, crabes et algues de l'estran, sans connexion.
  ```
- **Description complète** :
  ```
  estran vous aide à reconnaître ce que vous trouvez à marée basse, question après question, sur une carte en forme d'arbre.

  🌊 Une carte en anneaux de marée
  Plus une espèce est loin du centre, plus il faut un fort coefficient pour l'atteindre : du haut de plage (toujours accessible) au sable mouillé, aux rochers, jusqu'aux laminaires des grandes marées.

  🐚 93 espèces
  Coques, palourdes, praires, couteaux, moules, huîtres, Saint-Jacques ; bigorneaux, patelles, ormeaux, bulots ; tourteaux, étrilles, araignées, homards, crevettes ; oursins, étoiles de mer, anémones ; méduses et vives à éviter ; dulse, laitue de mer, nori, wakamé, kombu, salicorne…

  🔎 Une clé simple
  Deux valves ou une seule pièce ? Carapace ? Algue verte, brune ou rouge ? Chaque question a son aide, avec photos et schémas.

  📖 Des fiches complètes
  Critères, zone de marée, taille minimale de capture, milieu, côtes, espèces à ne pas confondre, conseils de pêche et de cuisine.

  ⚠️ Pêcher en sécurité et dans les règles
  Comestible, sans intérêt, protégé ou dangereux : la carte le montre d'un coup d'œil. Vérifiez toujours l'ouverture sanitaire de la zone (biotoxines), les tailles minimales et les quantités autorisées, et ne vous laissez pas surprendre par la marée montante.

  ✓ Carnet de vos trouvailles (trouvé, pêché), avec statistiques
  ✓ Fonctionne sans connexion
  ✓ Gratuite, sans publicité, sans compte, aucune donnée collectée

  estran fait partie de la gamme Ombelle, avec mycélium (champignons), sylve (arbres), mue (reptiles et amphibiens) et sente (mammifères).
  ```
- **Icône** : `estran-icone-512.png` · **Image de présentation** : `estran-banniere-1024x500.png`
- **Captures (téléphone)** : `estran-capture-1-carte.png` à `estran-capture-5-fiche.png` (1080 × 2160)
- **Catégorie** : Éducation · **Tags** : Éducation, Référence, Nature
- **Coordonnées** : votre adresse e-mail de contact, site `https://paullebric.github.io/mycelium/`

## 5. Dons (après le premier envoi d'un AAB)

**Monétiser → Produits → Produits intégrés** : créer `don_2`, `don_5`, `don_10`
(consommables, « Don de 2 € / 5 € / 10 € », description « Soutenir estran, rien n'est débloqué »).

## 6. À vérifier avant la production

- Les **tailles minimales** de `data/liste.tsv` reprennent la réglementation nationale (Manche, Atlantique) : à revérifier, des arrêtés locaux peuvent être plus stricts.
- Le filtre « coefficient du jour » viendra dans une prochaine version.

## Clé d'envoi

`estran/signature/` (jamais versionné) : `estran-upload.jks` et `keystore.properties` (mot de passe).
**À garder en lieu sûr hors du dépôt.**
