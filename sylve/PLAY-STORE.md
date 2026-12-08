# Sylve dans la Play Console : création et test interne

Identifiant : `fr.ombelle.sylve` · version 0.1 (code 1) · éditeur Ombelle.

## 1. Créer l'application

Play Console → **Toutes les applications** → **Créer une application**

| Champ | Réponse |
|---|---|
| Nom de l'application | Sylve · clé des arbres |
| Langue par défaut | Français (France) – fr-FR |
| Application ou jeu | Application |
| Gratuite ou payante | Gratuite |
| Déclarations | cocher les deux (règles du programme, lois d'exportation américaines) |

## 2. Test interne (à faire en premier, c'est le plus court)

**Tester → Tests internes**

1. Onglet **Testeurs** → créer une liste (« Ombelle testeurs ») avec les adresses Gmail des testeurs ; on peut réutiliser celle de mycélium.
2. **Créer une version** :
   - signature : accepter **« Utiliser la signature d'application Play »** (Google garde la clé de l'app ; la nôtre ne sert qu'à envoyer) ;
   - importer `sylve-0.1.aab` ;
   - nom de la version : `0.1` ;
   - notes de version (fr-FR) :
     ```
     Première version de test de Sylve : 80 arbres de France, une clé avec feuilles et une clé d'hiver (bourgeons, écorce), fiches complètes. Les photos arrivent dans une prochaine version.
     ```
3. **Enregistrer → Examiner la version → Lancer le déploiement**.
4. Onglet **Testeurs** → copier le **lien d'inscription** et l'envoyer aux testeurs.

## 3. Contenu de l'application (Règles → Contenu de l'application)

| Rubrique | Réponse |
|---|---|
| Règles de confidentialité | `https://paullebric.github.io/mycelium/confidentialite-sylve.html` (en ligne après le prochain envoi sur GitHub) |
| Accès à l'application | Toutes les fonctionnalités sont disponibles sans restriction |
| Annonces | Non, l'application ne contient pas d'annonces |
| Classification du contenu | Catégorie « Référence, actualités ou enseignement » ; répondre **Non** à toutes les questions (violence, sexualité, langage, substances, jeux d'argent, interactions entre utilisateurs, partage de position, achats numériques : **Oui** car dons intégrés) |
| Public cible | 13 ans et plus (pas « enfants », pour éviter le programme Familles) ; l'application n'attire pas spécialement les enfants |
| Sécurité des données | Aucune donnée collectée ni partagée ; données chiffrées en transit : sans objet ; suppression des données : sans objet (rien n'est collecté). Les paiements des dons sont traités par Google Play et n'ont pas à être déclarés |
| Applications gouvernementales | Non |
| Fonctionnalités financières | Aucune |
| Santé | Aucune fonctionnalité de santé |
| Actualités | Non |

## 4. Fiche Play Store (Développer la présence → Fiche principale)

Pas obligatoire pour le test interne, mais à remplir avant le test fermé.

- **Nom** : Sylve · clé des arbres
- **Description courte** (80 car. max) :
  ```
  Identifiez les arbres de France pas à pas, avec ou sans feuilles, hors ligne.
  ```
- **Description complète** :
  ```
  Sylve vous aide à reconnaître les arbres de France, question après question, sur une carte en forme d'arbre.

  🌿 Deux clés selon la saison
  Avec feuilles : aiguilles ou feuilles larges, simples ou composées, opposées ou alternes, lobées, dentées…
  En hiver : bourgeons, écorce, épines, fruits restés sur l'arbre. Sylve choisit la bonne clé selon la date, et vous pouvez en changer à tout moment.

  🌳 80 arbres
  Forêts, haies, parcs et villes : chênes, hêtre, érables, tilleuls, pins, sapin, cèdres, fruitiers sauvages, arbres d'ornement…

  📖 Des fiches complètes
  Critères avec feuilles et en hiver, hauteur, fruits, milieu, floraison, usages, et les arbres à ne pas confondre.

  ⚠️ Prudence
  Les arbres toxiques et mortels (if, cytise, laurier-cerise, marronnier…) sont signalés clairement. Sylve est un outil pédagogique : ne goûtez jamais un fruit ou une feuille sur la seule base de l'application.

  ✓ Carnet de vos trouvailles, avec statistiques
  ✓ Fonctionne sans connexion
  ✓ Gratuite, sans publicité, sans compte, aucune donnée collectée

  Sylve fait partie de la gamme Ombelle, avec mycélium (clé des champignons).
  ```
- **Icône** : `sylve-icone-512.png` · **Image de présentation** : `sylve-banniere-1024x500.png`
- **Captures (téléphone)** : `sylve-capture-1-question.png` à `sylve-capture-4-hiver.png` (1080 × 2160)
- **Catégorie** : Éducation · **Tags** : Éducation, Référence, Nature
- **Coordonnées** : votre adresse e-mail de contact, site `https://paullebric.github.io/mycelium/`

## 5. Dons (après le premier envoi d'un AAB)

**Monétiser → Produits → Produits intégrés** : créer `don_2`, `don_5`, `don_10` comme pour mycélium
(consommables, « Don de 2 € / 5 € / 10 € », description « Soutenir Sylve, rien n'est débloqué »).
Tant qu'ils n'existent pas, l'encart des dons s'affiche « indisponible », sans gêner le reste.

## Clé d'envoi

`sylve/signature/` (jamais versionné) : `sylve-upload.jks` et `keystore.properties` (mot de passe).
**À garder en lieu sûr hors du dépôt.** Si elle est perdue, la Play Console permet de demander une nouvelle clé d'envoi
(la clé de l'application, elle, est gardée par Google).
