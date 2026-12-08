// Les dispositions calculées par l'app Flutter doivent être celles du site (référence exportée
// par CARTE.dispo() dans test/reference/dispositions.json).
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:ombelle_moteur/modele.dart';
import 'package:ombelle_moteur/disposition.dart';
import 'package:ombelle_moteur/arc.dart';

void main() {
  final d = Donnees.depuisTexte(File('assets/donnees/donnees.json').readAsStringSync());
  final ref = jsonDecode(File('test/reference/dispositions.json').readAsStringSync()) as Map<String, dynamic>;
  final dispos = Dispositions(d);

  test('arbre : toutes les espèces', () {
    expect(d.feuilles.length, d.esp.length);
    expect(d.noeuds.length, (ref['radial']['pos'] as Map).length);
  });

  for (final nom in ['radial', 'eventail', 'bouquets', 'horizontal']) {
    test('disposition $nom identique au site', () {
      final L = dispos.get(nom), R = ref[nom] as Map<String, dynamic>;
      var ecart = 0.0;
      void cmp(double a, num b, String quoi) {
        final e = (a - b).abs();
        if (e > ecart) ecart = e;
        expect(e, lessThan(1e-6), reason: '$nom $quoi : $a ≠ $b');
      }

      (R['pos'] as Map).forEach((id, p) {
        final q = L.pos[id]!;
        cmp(q.x, p['x'], '$id.x');
        cmp(q.y, p['y'], '$id.y');
        cmp(q.s, p['s'], '$id.s');
      });
      (R['aret'] as Map).forEach((id, e) {
        for (var i = 0; i < 8; i++) {
          cmp(L.aret[id]![i], e[i], '$id arête[$i]');
        }
      });
      (R['rep'] as Map).forEach((id, r) {
        cmp(L.rep[id]!.x, r['x'], '$id rép.x');
        cmp(L.rep[id]!.s, r['s'], '$id rép.s');
      });
      (R['reg'] as Map).forEach((id, r) => cmp(L.reg[id]!.y, r['y'], '$id région.y'));
      (R['sos'] as Map).forEach((k, s) {
        for (var i = 0; i < 6; i++) {
          cmp(L.sos[k]![i], s[i], 'sosie $k[$i]');
        }
      });
      cmp(L.bornes.w, R['bornes']['w'], 'bornes.w');
      cmp(L.rc, R['Rc'], 'Rc');
      cmp(L.rp, R['Rp'], 'Rp');
      cmp(L.r3, R['R3'], 'R3');
    });
  }

  test('arcs des espèces identiques au site (95 questions)', () {
    final arcs = jsonDecode(File('test/reference/arcs-eventail-390x800.json').readAsStringSync()) as Map<String, dynamic>;
    final B = dispos.get('eventail');
    var n = 0;
    arcs.forEach((id, R) {
      final z = R['zone'];
      final L = dispositionArc(d, B, d.parId[id]!, (z['w'] as num).toDouble(), (z['h'] as num).toDouble());
      (R['pos'] as Map).forEach((k, p) {
        expect(L.pos[k]!.x, closeTo(p['x'], 1e-6), reason: '$id $k');
        expect(L.pos[k]!.y, closeTo(p['y'], 1e-6), reason: '$id $k');
        n++;
      });
      (R['aret'] as Map).forEach((k, e) {
        for (var i = 0; i < 8; i++) {
          expect(L.aret[k]![i], closeTo(e[i], 1e-6));
        }
      });
      (R['rep'] as Map).forEach((k, r) => expect(L.rep[k]!.y, closeTo(r['y'], 1e-6)));
    });
    expect(n, greaterThan(250));
  });
}
