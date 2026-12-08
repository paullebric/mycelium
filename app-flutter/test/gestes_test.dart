// Gestes tactiles sur la carte : glisser, élan, pincer, toucher une espèce, double tape.
import 'dart:io';

import 'package:flutter/gestures.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:ombelle_moteur/carte.dart';
import 'package:ombelle_moteur/modele.dart';

class _Hote extends StatefulWidget {
  final Donnees d;
  final void Function(CarteControleur) pret;
  const _Hote(this.d, this.pret);
  @override
  State<_Hote> createState() => _HoteState();
}

class _HoteState extends State<_Hote> with TickerProviderStateMixin {
  late final CarteControleur c = CarteControleur(widget.d, 'eventail', this);
  @override
  void initState() {
    super.initState();
    widget.pret(c);
  }

  @override
  Widget build(BuildContext context) => Carte(c);
}

void main() {
  final d = Donnees.depuisTexte(File('assets/donnees/donnees.json').readAsStringSync());
  late CarteControleur c;

  Future<void> monter(WidgetTester t) async {
    t.view.physicalSize = const Size(390, 800);
    t.view.devicePixelRatio = 1;
    await t.pumpWidget(MaterialApp(home: _Hote(d, (x) => c = x)));
    await t.pump();
  }

  testWidgets('cadrage initial : toute la carte', (t) async {
    await monter(t);
    expect(c.cam.k, closeTo(0.0087, 0.001)); // toute la carte dans la zone utile (sous l'en-tête, au-dessus du volet)
  });

  testWidgets('glisser déplace la carte du même nombre de pixels', (t) async {
    await monter(t);
    final x0 = c.cam.x, y0 = c.cam.y;
    final g = await t.startGesture(const Offset(200, 400));
    for (var i = 0; i < 10; i++) {
      await g.moveBy(const Offset(-10, 5));
      await t.pump(const Duration(milliseconds: 16));
    }
    await t.pump(const Duration(milliseconds: 200)); // doigt arrêté avant de lâcher : pas d'élan
    await g.up();
    await t.pump();
    expect(c.cam.x - x0, closeTo(-100, 25)); // le seuil de reconnaissance du geste absorbe quelques pixels
    expect(c.cam.y - y0, closeTo(50, 25));
  });

  testWidgets('élan : la carte continue de glisser après un lancer, puis s\'arrête', (t) async {
    await monter(t);
    await t.fling(find.byType(Carte), const Offset(-150, 0), 1500);
    final x1 = c.cam.x;
    for (var i = 0; i < 6; i++) {
      await t.pump(const Duration(milliseconds: 16));
    }
    expect(c.cam.x, lessThan(x1 - 50)); // ≈ 1,5 px/ms pendant ~80 ms
    await t.pumpAndSettle(); // jusqu'à l'arrêt de l'élan
    final x3 = c.cam.x;
    await t.pump(const Duration(milliseconds: 200));
    expect(c.cam.x, x3);
  });

  testWidgets('pincer agrandit autour des doigts', (t) async {
    await monter(t);
    final k0 = c.cam.k;
    final a = await t.startGesture(const Offset(150, 400), pointer: 1);
    final b = await t.startGesture(const Offset(250, 400), pointer: 2);
    for (var i = 0; i < 10; i++) {
      await a.moveBy(const Offset(-10, 0));
      await b.moveBy(const Offset(10, 0));
      await t.pump(const Duration(milliseconds: 16));
    }
    await a.up();
    await b.up();
    await t.pump();
    expect(c.cam.k / k0, inInclusiveRange(2.0, 3.0)); // écart des doigts ×3, moins le seuil de reconnaissance
  });

  testWidgets('molette : zoom', (t) async {
    await monter(t);
    final k0 = c.cam.k;
    final m = TestPointer(1, PointerDeviceKind.mouse);
    await t.sendEventToBinding(m.hover(const Offset(200, 400)));
    await t.sendEventToBinding(m.scroll(const Offset(0, -300)));
    await t.pump();
    expect(c.cam.k, greaterThan(k0 * 1.5));
  });

  testWidgets('toucher une espèce ouvre sa fiche et vole vers elle', (t) async {
    await monter(t);
    final f = d.feuilles[10], p = c.courant.pos[f.id]!;
    c.cam
      ..k = 0.5
      ..x = 195 - p.x * 0.5
      ..y = 400 - p.y * 0.5;
    await t.tapAt(const Offset(195, 400));
    await t.pump();
    expect(c.selection, f);
    // le trait des sosies est animé tant que l'espèce est sélectionnée : on avance le temps à la main
    for (var i = 0; i < 40; i++) {
      await t.pump(const Duration(milliseconds: 100));
    }
    final centre = c.cam.versMonde(const Offset(195, 400));
    expect((centre - Offset(p.x, p.y)).distance, lessThan(400 * p.s));
    c.selection = null;
    await t.pumpAndSettle();
  });

  testWidgets('double tape dans le vide : zoom ×2,2', (t) async {
    await monter(t);
    final k0 = c.cam.k;
    await t.tapAt(const Offset(380, 790));
    await t.pump(const Duration(milliseconds: 100));
    await t.tapAt(const Offset(380, 790));
    await t.pumpAndSettle();
    expect(c.cam.k / k0, closeTo(2.2, 0.05));
  });
}
