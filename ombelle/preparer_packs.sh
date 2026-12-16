#!/bin/bash
# Prépare les packs d'ombelle : copie les données, photos et schémas de chaque app de la gamme
# dans ombelle/app/android/pack_<app>/src/main/assets/<app>/ (dossiers jamais versionnés).
# Les données doivent être à jour dans chaque app (node app-flutter/donnees.js, python3 <app>/scripts/donnees.py).
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"
P="$R/ombelle/app/android"
copier() { # app dossier_assets
  local a=$1 src=$2 dst="$P/pack_$1/src/main/assets/$1"
  rm -rf "$P/pack_$a/src/main/assets"; mkdir -p "$dst"
  for d in donnees photos photos-hd schemas; do [ -d "$src/$d" ] && cp -r "$src/$d" "$dst/"; done
  echo "$a : $(du -sh "$dst" | cut -f1)"
}
copier mycelium "$R/app-flutter/assets"
# mycélium : les photos du pack d'espèces « plus » rejoignent les autres (tout est inclus dans ombelle)
PLUS="$R/app-flutter/android/especes_plus/src/main/assets/pack"
for d in photos photos-hd; do [ -d "$PLUS/$d" ] && cp -r "$PLUS/$d/." "$P/pack_mycelium/src/main/assets/mycelium/$d/"; done
echo "mycelium (avec le pack plus) : $(du -sh "$P/pack_mycelium/src/main/assets/mycelium" | cut -f1)"
for a in sylve mue sente estran; do copier $a "$R/$a/app/assets"; done
