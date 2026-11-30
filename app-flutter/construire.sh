#!/usr/bin/env bash
# Construit l'application Android (depuis n'importe où).
#   ./app-flutter/construire.sh          → AAB signé pour le Play Store (fr.mycelium.carte)
#   ./app-flutter/construire.sh test     → APK de test (fr.mycelium.carte.proto, s'installe à côté de l'app du Play Store)
# La signature (app-android/signature/) n'est jamais publiée ; sans elle, la version est signée avec la clé de débogage.
set -euo pipefail
ICI="$(cd "$(dirname "$0")" && pwd)"
cd "$ICI/.."
node app-flutter/donnees.js
NOM=$(node -p "require('./version.json').version"); CODE=$(node -p "require('./version.json').versionCode")
cd "$ICI"
flutter pub get >/dev/null
flutter test
if [ "${1:-}" = "test" ]; then
  flutter build apk --release --split-per-abi --target-platform android-arm64 --build-name="$NOM" --build-number="$CODE" --android-project-arg proto=true
  echo "→ build/app/outputs/flutter-apk/app-arm64-v8a-release.apk"
else
  flutter build appbundle --release --build-name="$NOM" --build-number="$CODE"
  echo "→ build/app/outputs/bundle/release/app-release.aab"
fi
