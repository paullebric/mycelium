// Le dessin de la carte ne doit lever aucune erreur : tous les zooms, toutes les dispositions,
// sans sélection, question choisie (avec arc), espèce choisie (sosies), focus, filtres, carnet.
import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter_test/flutter_test.dart';
import 'package:ombelle_moteur/carte.dart';
import 'package:ombelle_moteur/disposition.dart';
import 'package:ombelle_moteur/modele.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  final d = Donnees.depuisTexte(File('assets/donnees/donnees.json').readAsStringSync());
  for (final nom in nomsDispositions.keys) {
    test('dessin $nom', () {
      final c = CarteControleur(d, nom, const TestVSync())..dimensionner(const ui.Size(390, 746));
      c.carnet.basculerTrouve('boletus-edulis');
      void tout() {
        for (final k in [0.01, 0.05, 0.1, 0.3, 1.0, 3.0]) {
          for (final nd in [d.racine, d.feuilles[0], d.feuilles[200], d.noeuds[50], d.parId['sp:boletus-edulis']!]) {
            final p = c.courant.pos[nd.id]!;
            c.cam
              ..k = k
              ..x = 195 - p.x * k
              ..y = 400 - p.y * k;
            final rec = ui.PictureRecorder();
            c.placerReponses();
            c.dessin.dessiner(ui.Canvas(rec), const ui.Size(390, 746), c);
            rec.endRecording().dispose();
          }
        }
      }

      tout();
      c.demarrer();
      tout();
      c.selectionnerQuestion(d.parId['bolets']!);
      tout();
      final arc = d.noeuds.firstWhere((n) => n.sp == null && n.enfants.where((x) => x.sp != null).length >= 3);
      c.selectionnerQuestion(arc);
      tout();
      c.selectionnerEspece('amanita-phalloides');
      tout();
      c.filtres.basculerStatut('comestible');
      c.filtres.secondaires = false;
      c.rafraichir();
      tout();
      c.quitterFocus();
      tout();
    });
  }
}
