# ombelle dans la Play Console : création et test fermé

Identifiant : `fr.ombelle.ombelle` · version 0.1 (code 1) · éditeur Ombelle.

## 1. Créer l'application

Play Console → **Toutes les applications** → **Créer une application**

| Champ | Réponse |
|---|---|
| Nom de l'application | ombelle |
| Langue par défaut | Français (France) – fr-FR |
| Application ou jeu | Application |
| Gratuite ou payante | Gratuite |
| Déclarations | cocher les deux (règles du programme, lois d'exportation américaines) |

## 2. Clé d'envoi et secrets GitHub

La clé d'envoi d'ombelle est dans `ombelle/signature/` (jamais versionnée) : `ombelle-envoi.jks` et `keystore.properties`.
Empreinte SHA1 : `88:0D:12:6E:EE:4B:C1:A9:2D:40:E0:04:1E:23:44:70:B5:24:57:37`.
⚠ Garder une copie de ces deux fichiers en lieu sûr : sans eux, impossible de publier une mise à jour.

Ajouter dans GitHub (Settings → Secrets and variables → Actions) :
- `KEYSTORE_OMBELLE` : le fichier `.jks` encodé en base64 ;
- `KEYSTORE_PROPS_OMBELLE` : le contenu de `keystore.properties`.

Puis lancer **Vérifier les secrets** : la ligne OMBELLE doit être ✅.

## 3. Première version (test fermé)

Tant que l'app n'a jamais été publiée, Google Play n'accepte que des versions en brouillon :
1. **Tester → Test fermé** : piste « Alpha », testeurs : la liste « Ombelle testeurs » ;
2. **Actions → Publier sur Google Play** : app `ombelle`, piste `alpha`, notes vides (elles viennent de `notes-version/ombelle/1.txt`), **brouillon coché** ;
3. dans la Play Console, accepter **« Utiliser la signature d'application Play »**, puis **Examiner la version → Lancer le déploiement**.

Les versions suivantes : **Actions → Publier sur Google Play**, app `ombelle`, notes laissées vides.

Les cinq apps sont des **packs à la demande** (Play Asset Delivery) : rien à configurer dans la Play Console, ils sont dans l'AAB.

## 4. Produits intégrés (dons)

**Monétiser → Produits → Produits intégrés** : créer `don_2`, `don_5`, `don_10` (2 €, 5 €, 10 €), comme dans les autres apps.

## 5. Contenu de l'application (Règles → Contenu de l'application)

| Rubrique | Réponse |
|---|---|
| Règles de confidentialité | `https://paullebric.github.io/mycelium/confidentialite-ombelle.html` |
| Accès à l'application | Toutes les fonctionnalités sont disponibles sans restriction |
| Annonces | Non |
| Classification du contenu | Catégorie « Référence, actualités ou enseignement » ; **Non** partout, sauf **achats numériques : Oui** (dons intégrés) |
| Public cible | 13 ans et plus |
| Sécurité des données | Aucune donnée collectée ni partagée (le carnet reste sur l'appareil) |
| Applications gouvernementales / financières / santé / actualités | Non / aucune / aucune / non |

## 6. Fiche Play Store

- **Nom** : ombelle
- **Description courte** (80 car. max) :
  ```
  Champignons, arbres, reptiles, mammifères, estran : toute la gamme, hors ligne.
  ```
- **Description complète** :
  ```
  ombelle réunit les cinq clés d'identification de la gamme dans une seule app : mycélium (champignons), sylve (arbres), mue (reptiles et amphibiens), sente (mammifères et leurs traces) et estran (pêche à pied).

  🌿 Une ombelle pour tout réunir
  Chaque app est un rond de l'ombelle. Touche celle qui t'intéresse : elle se télécharge une fois, puis fonctionne sans connexion. Le relief du fond se dessine selon tes trouvailles.

  📓 Un carnet commun
  Toutes tes trouvailles réunies, filtrables par app, et des stats pour suivre ta progression mois après mois. Tu utilisais déjà une app séparée ? Envoie ton carnet vers ombelle en un geste.

  🔍 Les mêmes clés que les apps séparées
  Question après question sur une carte en forme d'arbre, avec photos, schémas, sosies et fiches détaillées.

  Gratuite, sans publicité, sans compte. Outil pédagogique : ne consommez jamais une espèce sur la seule base de l'application.
  ```
- **Icône 512 px** : `ombelle/play-store/icone-512.png`
- **Captures** : celles envoyées pour relecture (accueil, téléchargement, app ouverte, carnet, stats).

## 7. Coordonnées de la fiche

- **Site web** : `https://paullebric.github.io/mycelium/`
- **Règles de confidentialité** : `https://paullebric.github.io/mycelium/confidentialite-ombelle.html` (en ligne après le prochain envoi sur GitHub)
- **E-mail** : votre adresse e-mail de contact
