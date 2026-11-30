# mycélium — application Flutter (en cours)

Nouvelle version de l'application Android (puis iPhone), qui dessine la carte directement avec
la carte graphique au lieu de passer par le navigateur intégré. Le site web reste en JavaScript (`src/`) ;
les deux lisent les mêmes données (`data/`).

## Préparer et construire

```bash
./app-flutter/construire.sh          # AAB signé pour le Play Store (fr.mycelium.carte), version de version.json
./app-flutter/construire.sh test     # APK de test (fr.mycelium.carte.proto), s'installe à côté de l'app du Play Store
```

Le script copie données, photos et schémas (`node app-flutter/donnees.js`), lance les tests (dispositions et arcs
identiques au site, recherche, carnet, dessin, gestes), puis construit. La signature est lue dans
`app-android/signature/` (jamais publiée) : c'est la même clé que l'ancienne app, la 2.0 est donc une mise à jour.

Au premier lancement après la mise à jour, l'app relit une fois le carnet et les réglages de l'ancienne version
(stockage du navigateur intégré, origine `https://localhost`) : voir `lib/migration.dart`.

`test/reference/dispositions.json` : positions calculées par le site (`CARTE.dispo()`), qui servent
de référence. Captures d'écran sans téléphone : `CAPTURES=1 flutter test test/capture_test.dart --update-goldens`.

## Avancement

1. ✅ Mise en place (projet, données, polices)
2. ✅ Prototype de la carte, pour juger la fluidité (validé sur téléphone) (identifiant `fr.mycelium.carte.proto`,
   s'installe à côté de l'app actuelle)
3. ✅ Logique de l'app (filtres, recherche, carnet et stats, réglages, stockage)
4. ✅ Carte complète (mode question, réponses sur les branches, arc, sosies, cercles du carnet, mini-carte, recherche, Démarrer)
5. ✅ Panneaux (fiche, comparaison des sosies, visionneuse, carnet et stats, import/export, filtres, légende, réglages, aide)
6. ✅ Finitions (avertissement, tutoriel, animations du carnet et du démarrage, fondus, textes à très fort zoom)
7. ✅ Android (identifiant `fr.mycelium.carte`, reprise du carnet, signature, AAB)
8. Comparaison écran par écran avec le site, puis test fermé
