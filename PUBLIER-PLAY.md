# Publier les apps sur Google Play depuis GitHub

Le workflow **Publier sur Google Play** (`.github/workflows/publier-android.yml`) construit l'AAB signé d'une app
et l'envoie sur la piste choisie, avec la note de version. On le lance depuis l'onglet **Actions** du dépôt.

## 1. Compte de service Google (une seule fois)

1. **Google Cloud Console** (console.cloud.google.com) → créer un projet, par exemple « ombelle-play ».
2. **API et services → Bibliothèque** → activer **Google Play Android Developer API**.
3. **IAM et administration → Comptes de service → Créer un compte de service** (nom : « publication-play »).
   Aucun rôle Google Cloud n'est nécessaire.
4. Ouvrir le compte de service → **Clés → Ajouter une clé → JSON** : un fichier `.json` se télécharge.
   C'est un secret : ne le mettez jamais dans le dépôt ni dans une conversation.

## 2. Autoriser ce compte dans la Play Console (une seule fois)

**Play Console → Utilisateurs et autorisations → Inviter des utilisateurs** :
- adresse : celle du compte de service (`publication-play@….iam.gserviceaccount.com`) ;
- **Autorisations de l'application** : ajouter mycélium, sylve, mue, sente et estran ;
- cocher **Publier en production, exclure des appareils et utiliser la signature d'application Play**,
  **Publier des versions sur les canaux de test** et **Gérer les canaux de test**.

La toute première version d'une nouvelle app doit avoir été envoyée à la main : l'API ne sait pas créer une app.

## 3. Secrets du dépôt GitHub (une seule fois)

**GitHub → dépôt mycelium → Settings → Secrets and variables → Actions → New repository secret** :

| Secret | Contenu |
|---|---|
| `PLAY_SERVICE_ACCOUNT_JSON` | tout le contenu du fichier `.json` du compte de service |
| `KEYSTORE_MYCELIUM`, `KEYSTORE_SYLVE`, `KEYSTORE_MUE`, `KEYSTORE_SENTE`, `KEYSTORE_ESTRAN` | la clé d'envoi `.jks` de l'app, encodée en base64 |
| `KEYSTORE_PROPS_MYCELIUM`, `KEYSTORE_PROPS_SYLVE`, … | le contenu du fichier `keystore.properties` de l'app |

Encoder une clé en base64 : `base64 -w0 sente-upload.jks` (Linux) ou `base64 -i sente-upload.jks` (macOS).

## 4. Publier une version

1. Monter la version dans `version.json` (mycélium) ou `<app>/data/version.json` (les autres),
   écrire la note dans `notes-version/<app>/<versionCode>.txt` (500 caractères au plus), et pousser.
2. **Actions → Publier sur Google Play → Run workflow** : choisir l'app et la piste (`internal` pour tester),
   laisser « notes » vide pour prendre le fichier (ou y taper une note, qui passe alors avant), et lancer.
3. Le résumé de l'exécution indique la version envoyée. Pour passer en production, relancer avec la piste
   `production`, ou promouvoir la version dans la Play Console.
