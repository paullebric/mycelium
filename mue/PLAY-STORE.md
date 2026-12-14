# mue dans la Play Console : création et test interne

Identifiant : `fr.ombelle.mue` · version 0.1 (code 1) · éditeur Ombelle.

## 1. Créer l'application

Play Console → **Toutes les applications** → **Créer une application**

| Champ | Réponse |
|---|---|
| Nom de l'application | mue · reptiles et amphibiens |
| Langue par défaut | Français (France) – fr-FR |
| Application ou jeu | Application |
| Gratuite ou payante | Gratuite |
| Déclarations | cocher les deux (règles du programme, lois d'exportation américaines) |

## 2. Test interne

**Tester → Tests internes**

1. Onglet **Testeurs** → choisir la liste « Ombelle testeurs » (celle de mycélium et sylve).
2. **Créer une version** :
   - signature : accepter **« Utiliser la signature d'application Play »** ;
   - importer `mue-0.1.aab` ;
   - nom de la version : `0.1` ;
   - notes de version (fr-FR) :
     ```
     Première version de test de mue : 72 reptiles et amphibiens de France (tortues, lézards, serpents, grenouilles, crapauds, tritons, salamandres), une clé pas à pas, des fiches complètes avec photos et schémas.
     ```
3. **Enregistrer → Examiner la version → Lancer le déploiement**.
4. Onglet **Testeurs** → copier le **lien d'inscription** et l'envoyer aux testeurs.

## 3. Contenu de l'application (Règles → Contenu de l'application)

| Rubrique | Réponse |
|---|---|
| Règles de confidentialité | `https://paullebric.github.io/mycelium/confidentialite-mue.html` (en ligne après le prochain envoi sur GitHub) |
| Accès à l'application | Toutes les fonctionnalités sont disponibles sans restriction |
| Annonces | Non |
| Classification du contenu | Catégorie « Référence, actualités ou enseignement » ; **Non** partout, sauf **achats numériques : Oui** (dons intégrés) |
| Public cible | 13 ans et plus (pas « enfants », pour éviter le programme Familles) |
| Sécurité des données | Aucune donnée collectée ni partagée (le carnet reste sur l'appareil ; pas d'appareil photo ni de position : « Photographié » est une simple case) |
| Applications gouvernementales | Non |
| Fonctionnalités financières | Aucune |
| Santé | Aucune fonctionnalité de santé |
| Actualités | Non |

## 4. Fiche Play Store (Développer la présence → Fiche principale)

- **Nom** : mue · reptiles et amphibiens
- **Description courte** (80 car. max) :
  ```
  Identifiez les reptiles et amphibiens de France pas à pas, sans connexion.
  ```
- **Description complète** :
  ```
  mue vous aide à reconnaître les reptiles et les amphibiens de France, question après question, sur une carte en forme d'arbre.

  🦎 72 espèces
  Tortues, geckos, lézards, orvet, couleuvres et vipères ; grenouilles, crapauds, rainettes, tritons et salamandres. Corse et montagnes comprises, ainsi que les espèces introduites (tortue de Floride, grenouille taureau…).

  🔎 Une clé simple
  Écailles ou peau nue ? Carapace, pattes ou pas de pattes ? Pupille ronde ou en fente ? Chaque question a son aide, avec photos et schémas.

  📖 Des fiches complètes
  Critères, taille, région, milieu, mois d'activité, espèces à ne pas confondre, et ce qu'il faut savoir.

  ⚠️ Prudence et respect
  Les vipères sont signalées comme venimeuses, et les espèces à la peau toxique (crapauds, salamandres) comme « ne pas toucher ». Presque toutes ces espèces sont protégées : observez et photographiez sans toucher ni déplacer. En cas de morsure : 15.

  ✓ Carnet de vos rencontres (trouvé, photographié), avec statistiques
  ✓ Fonctionne sans connexion
  ✓ Gratuite, sans publicité, sans compte, aucune donnée collectée

  mue fait partie de la gamme Ombelle, avec mycélium (champignons) et sylve (arbres).
  ```
- **Icône** : `mue-icone-512.png` · **Image de présentation** : `mue-banniere-1024x500.png`
- **Captures (téléphone)** : `mue-capture-1-carte.png` à `mue-capture-4-aide.png` (1080 × 2160)
- **Catégorie** : Éducation · **Tags** : Éducation, Référence, Nature
- **Coordonnées** : votre adresse e-mail de contact, site `https://paullebric.github.io/mycelium/`

## 5. Dons (après le premier envoi d'un AAB)

**Monétiser → Produits → Produits intégrés** : créer `don_2`, `don_5`, `don_10`
(consommables, « Don de 2 € / 5 € / 10 € », description « Soutenir mue, rien n'est débloqué »).

## Clé d'envoi

`mue/signature/` (jamais versionné) : `mue-upload.jks` et `keystore.properties` (mot de passe).
**À garder en lieu sûr hors du dépôt.**
