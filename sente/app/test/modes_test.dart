import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:ombelle_moteur/config.dart';
import 'package:ombelle_moteur/disposition.dart';
import 'package:ombelle_moteur/modele.dart';
import 'package:sente/sente.dart';

void main() {
  test('les trois clés se chargent et se disposent', () {
    app = configSente;
    final texte = File('assets/donnees/donnees.json').readAsStringSync();
    for (final cle in ['animal', 'empreintes', 'crottes']) {
      final d = Donnees.depuisTexte(texte, cle: cle);
      final L = Dispositions(d, quinconce: true);
      for (final n in ['radial', 'eventail', 'bouquets', 'horizontal']) {
        L.get(n);
      }
      expect(d.feuilles, isNotEmpty);
    }
  });
}
