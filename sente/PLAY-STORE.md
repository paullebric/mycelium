# sente dans la Play Console : création et test interne

Identifiant : `fr.ombelle.sente` · version 0.1 (code 1) · éditeur Ombelle.

## 1. Créer l'application

Play Console → **Toutes les applications** → **Créer une application**

| Champ | Réponse |
|---|---|
| Nom de l'application | sente · mammifères |
| Langue par défaut | Français (France) – fr-FR |
| Application ou jeu | Application |
| Gratuite ou payante | Gratuite |
| Déclarations | cocher les deux (règles du programme, lois d'exportation américaines) |

## 2. Test interne

**Tester → Tests internes**

1. Onglet **Testeurs** → choisir la liste « Ombelle testeurs » (celle de mycélium et sylve).
2. **Créer une version** :
   - signature : accepter **« Utiliser la signature d'application Play »** ;
   - importer `sente-0.1.aab` ;
   - nom de la version : `0.1` ;
   - notes de version (fr-FR) :
     ```
     Première version de test de sente : 67 mammifères de France (cerfs, sanglier, renard, mustélidés, écureuils, micromammifères, chauves-souris), une clé pas à pas, des fiches complètes avec photos et schémas.
     ```
3. **Enregistrer → Examiner la version → Lancer le déploiement**.
4. Onglet **Testeurs** → copier le **lien d'inscription** et l'envoyer aux testeurs.

## 3. Contenu de l'application (Règles → Contenu de l'application)

| Rubrique | Réponse |
|---|---|
| Règles de confidentialité | `https://paullebric.github.io/mycelium/confidentialite-sente.html` (en ligne après le prochain envoi sur GitHub) |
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

- **Nom** : sente · mammifères
- **Description courte** (80 car. max) :
  ```
  Identifiez les mammifères de France pas à pas, sans connexion.
  ```
- **Description complète** :
  ```
  sente vous aide à reconnaître les mammifères de France, question après question, sur une carte en forme d'arbre.

  🦊 67 espèces
  Cerfs, chevreuil, sanglier, chamois, bouquetin ; renard, loup, lynx, ours, blaireau, martre, loutre ; lièvre, lapin, écureuil, castor, marmotte ; souris, mulots, campagnols, musaraignes, hérisson, taupe ; et les chauves-souris les plus courantes.

  🔎 Une clé simple
  Il vole ? Des sabots ? Des griffes ? Bois ou cornes, queue touffue ou nue, museau pointu ou dents de rongeur… Chaque question a son aide, avec photos et schémas.

  📖 Des fiches complètes
  Critères, taille, région, milieu, mois d'observation, espèces à ne pas confondre, et ce qu'il faut savoir.

  🛡️ Protégé, introduit ou menacé
  La carte montre d'un coup d'œil les espèces protégées, les espèces introduites et celles qui sont menacées, à signaler.

  ⚠️ Prudence et respect
  Observez de loin, sans déranger ni nourrir. Ne touchez jamais un animal sauvage, même blessé : appelez un centre de soins de la faune sauvage.

  ✓ Carnet de vos rencontres (trouvé, photographié), avec statistiques
  ✓ Fonctionne sans connexion
  ✓ Gratuite, sans publicité, sans compte, aucune donnée collectée

  sente fait partie de la gamme Ombelle, avec mycélium (champignons), sylve (arbres) et mue (reptiles et amphibiens).
  ```
- **Icône** : `sente-icone-512.png` · **Image de présentation** : `sente-banniere-1024x500.png`
- **Captures (téléphone)** : `sente-capture-1-carte.png` à `sente-capture-4-aide.png` (1080 × 2160)
- **Catégorie** : Éducation · **Tags** : Éducation, Référence, Nature
- **Coordonnées** : votre adresse e-mail de contact, site `https://paullebric.github.io/mycelium/`

## 5. Dons (après le premier envoi d'un AAB)

**Monétiser → Produits → Produits intégrés** : créer `don_2`, `don_5`, `don_10`
(consommables, « Don de 2 € / 5 € / 10 € », description « Soutenir sente, rien n'est débloqué »).

## Clé d'envoi

`sente/signature/` (jamais versionné) : `sente-upload.jks` et `keystore.properties` (mot de passe).
**À garder en lieu sûr hors du dépôt.**
