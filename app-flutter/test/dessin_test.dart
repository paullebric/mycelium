// Le dessin de la carte ne doit lever aucune erreur, à tous les niveaux de zoom et dans toutes les dispositions.
import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter_test/flutter_test.dart';
import 'package:mycelium/carte.dart';
import 'package:mycelium/disposition.dart';
import 'package:mycelium/modele.dart';
import 'package:mycelium/photos.dart';

void main() {
  final d = Donnees.depuisTexte(File('assets/donnees/donnees.json').readAsStringSync());
  final dispos = Dispositions(d);
  for (final nom in nomsDispositions.keys) {
    test('dessin $nom', () {
      final dessin = Dessin(d), L = dispos.get(nom);
      dessin.preparer(L);
      final photos = Photos(() {});
      for (final k in [0.01, 0.05, 0.1, 0.3, 1.0, 3.0]) {
        for (final nd in [d.racine, d.feuilles[0], d.feuilles[200], d.noeuds[50]]) {
          final p = L.pos[nd.id]!;
          final cam = Camera(195 - p.x * k, 400 - p.y * k, k);
          final rec = ui.PictureRecorder();
          dessin.dessiner(ui.Canvas(rec), const ui.Size(390, 800), L, cam, photos);
          rec.endRecording().dispose();
        }
      }
    });
  }
}
