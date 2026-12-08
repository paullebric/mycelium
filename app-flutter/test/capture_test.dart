// Captures d'écran de la carte (sans navigateur) : flutter test test/capture_test.dart --update-goldens
// Les images sont écrites dans test/captures/ pour être regardées.
import 'dart:io';

import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:ombelle_moteur/carte.dart';
import 'package:ombelle_moteur/modele.dart';

Future<void> chargerPolices() async {
  for (final (fam, fic) in [
    ('Literata', ['literata-latin-400-normal', 'literata-latin-400-italic']),
    ('Plex', ['ibm-plex-mono-latin-400-normal', 'ibm-plex-mono-latin-500-normal', 'ibm-plex-mono-latin-600-normal']),
  ]) {
    final l = FontLoader(fam);
    for (final f in fic) {
      l.addFont(Future.value(ByteData.sublistView(File('assets/polices/$f.ttf').readAsBytesSync())));
    }
    await l.load();
  }
}

void main() {
  // Lancer avec CAPTURES=1 (sinon ignoré : ce sont des images à regarder, pas un test de non-régression).
  testWidgets('carte éventail', skip: !Platform.environment.containsKey('CAPTURES'), (t) async {
    await t.runAsync(chargerPolices);
    t.view.physicalSize = const Size(390, 800);
    t.view.devicePixelRatio = 1;
    final d = Donnees.depuisTexte(File('assets/donnees/donnees.json').readAsStringSync());
    late CarteControleur c;
    await t.pumpWidget(
      MaterialApp(
        home: Builder(
          builder: (ctx) {
            return _Hote((v) => c = CarteControleur(d, 'eventail', v));
          },
        ),
      ),
    );
    await t.runAsync(() => Future.delayed(const Duration(seconds: 3)));
    await t.pump();
    debugPrint('cam ${c.cam.x} ${c.cam.y} ${c.cam.k} taille ${c.taille}');
    await expectLater(find.byType(Carte), matchesGoldenFile('captures/eventail-1.png'));
    final r = d.racine.enfants[0];
    final p = c.courant.pos[r.id]!;
    c.cam
      ..k = 0.25
      ..x = 195 - p.x * 0.25
      ..y = 400 - p.y * 0.25;
    c.notifyListeners();
    await t.runAsync(() => Future.delayed(const Duration(seconds: 2)));
    await t.pump();
    await expectLater(find.byType(Carte), matchesGoldenFile('captures/eventail-2.png'));
    final f = d.feuilles[3], q = c.courant.pos[f.id]!;
    c.cam
      ..k = 0.9
      ..x = 195 - q.x * 0.9
      ..y = 400 - q.y * 0.9;
    c.notifyListeners();
    await t.pump();
    await t.runAsync(() => Future.delayed(const Duration(seconds: 2)));
    await t.pump();
    await expectLater(find.byType(Carte), matchesGoldenFile('captures/eventail-3.png'));
  });
}

class _Hote extends StatefulWidget {
  final CarteControleur Function(TickerProvider) creer;
  const _Hote(this.creer);
  @override
  State<_Hote> createState() => _HoteState();
}

class _HoteState extends State<_Hote> with TickerProviderStateMixin {
  late final CarteControleur c = widget.creer(this);
  @override
  Widget build(BuildContext context) => Carte(c);
}
