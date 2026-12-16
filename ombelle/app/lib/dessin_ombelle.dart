// Dessin de l'accueil : le relief (courbes de niveau calculées selon les trouvailles) et l'ombelle organique
// (centre, rayons épais au centre et fins au milieu, qui s'évasent à la base de chaque app et l'entourent).
import 'dart:math' as math;
import 'dart:typed_data';
import 'dart:ui' as ui;

import 'package:flutter/foundation.dart' show listEquals;
import 'package:material_ui/material_ui.dart';
import 'package:ombelle_moteur/moteur.dart';

import 'catalogue.dart';

/// Position des ronds autour du centre (rayons de même longueur).
List<Offset> positionsOmbelle(Offset c, double rayon) => [
  for (final a in anglesOmbelle) c + Offset(math.cos(a * math.pi / 180), math.sin(a * math.pi / 180)) * rayon,
];

// ======================= Relief =======================

/// Courbes de niveau : chaque app pèse selon sa part dans le total des trouvailles (même intensité à tout moment).
class PeintreRelief extends CustomPainter {
  final Offset centre;
  final List<Offset> apps;
  final List<double> parts; // part de chaque app dans le total (somme 1, ou tout à 0)
  final int total; // espèces trouvées dans toute la gamme
  PeintreRelief(this.centre, this.apps, this.parts, this.total);

  static const _pas = 6.0;
  static ui.Picture? _image;
  static String? _cle; // le relief ne se recalcule que si la taille ou les parts changent

  @override
  void paint(Canvas canvas, Size size) {
    final cle = '$size|$centre|$total|${parts.map((p) => p.toStringAsFixed(4)).join(',')}';
    if (_image == null || _cle != cle) {
      _cle = cle;
      _image = _dessiner(size);
    }
    canvas.drawPicture(_image!);
  }

  ui.Picture _dessiner(Size size) {
    final nx = (size.width / _pas).ceil() + 1, ny = (size.height / _pas).ceil() + 1;
    final f = Float32List(nx * ny);
    final k = size.width / 390;
    // les vagues et torsions du relief apparaissent avec les trouvailles : sans trouvaille, il reste symétrique
    final vagues = math.min(1.0, total / 25);
    for (var j = 0; j < ny; j++) {
      for (var i = 0; i < nx; i++) {
        final x = i * _pas, y = j * _pas, xs = (x - centre.dx).abs() / k, xu = x / k, yu = y / k;
        final dc = (x - centre.dx) * (x - centre.dx) + (y - centre.dy) * (y - centre.dy);
        var v = .06 * math.exp(-dc / (2 * math.pow(220 * k, 2)));
        for (var a = 0; a < apps.length; a++) {
          final m = math.sqrt(parts[a]) * .1; // racine : une app à peu de trouvailles pèse déjà
          if (m <= 0) continue;
          final d2 = (x - apps[a].dx) * (x - apps[a].dx) + (y - apps[a].dy) * (y - apps[a].dy);
          final sg = (62 + 18 * math.sqrt(m)) * k;
          v += m * math.exp(-d2 / (2 * sg * sg));
        }
        final calme = .012 * math.cos(xs * .021) * math.cos(yu * .011) + .01 * math.cos(xs * .013) * math.sin(yu * .027 + 1.7) + .006 * math.sin(yu * .017);
        final torsions = .012 * math.sin(xu * .021 + yu * .013) + .01 * math.sin(yu * .027 - xu * .009 + 1.7);
        v += calme * (1 - vagues) + torsions * vagues;
        f[j * nx + i] = v;
      }
    }
    final rec = ui.PictureRecorder();
    final c = Canvas(rec);
    for (var n = 0; n < 30; n++) {
      final lv = .03 * math.pow(1.16, n);
      final p = Path();
      for (var j = 0; j < ny - 1; j++) {
        for (var i = 0; i < nx - 1; i++) {
          final a = f[j * nx + i], b = f[j * nx + i + 1], cc = f[(j + 1) * nx + i + 1], e = f[(j + 1) * nx + i];
          final id = (a > lv ? 8 : 0) | (b > lv ? 4 : 0) | (cc > lv ? 2 : 0) | (e > lv ? 1 : 0);
          if (id == 0 || id == 15) continue;
          final x = i * _pas, y = j * _pas;
          double t(double p, double q) => (lv - p) / (q - p);
          final h = Offset(x + _pas * t(a, b), y), dr = Offset(x + _pas, y + _pas * t(b, cc));
          final bas = Offset(x + _pas * t(e, cc), y + _pas), g = Offset(x, y + _pas * t(a, e));
          void seg(Offset u, Offset w) => p
            ..moveTo(u.dx, u.dy)
            ..lineTo(w.dx, w.dy);
          switch (id) {
            case 1 || 14:
              seg(g, bas);
            case 2 || 13:
              seg(bas, dr);
            case 3 || 12:
              seg(g, dr);
            case 4 || 11:
              seg(h, dr);
            case 6 || 9:
              seg(h, bas);
            case 7 || 8:
              seg(h, g);
            case 5:
              seg(h, g);
              seg(bas, dr);
            case 10:
              seg(h, dr);
              seg(g, bas);
          }
        }
      }
      final fort = n % 4 == 0;
      c.drawPath(
        p,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = fort ? 1.4 : 1
          ..color = ardoise.withValues(alpha: fort ? .42 : .22),
      );
    }
    return rec.endRecording();
  }

  @override
  bool shouldRepaint(covariant PeintreRelief old) => !listEquals(old.parts, parts) || old.centre != centre || old.total != total;
}

// ======================= Ombelle =======================

/// L'ombelle : formes fondues ensemble (flou puis seuil), comme une seule matière.
class PeintreOmbelle extends CustomPainter {
  final Offset centre;
  final List<Offset> apps;
  final double rond, echelle;
  PeintreOmbelle(this.centre, this.apps, this.rond, this.echelle);

  static const _seuil = <double>[
    1, 0, 0, 0, 0, //
    0, 1, 0, 0, 0,
    0, 0, 1, 0, 0,
    0, 0, 0, 24, -10 * 255,
  ];

  Path _rayon(Offset c, Offset x, double k) {
    final d = (x - c).distance, u = (x - c) / d, n = Offset(-u.dy, u.dx);
    final fin = x - u * rond * .85;
    final m = (c + fin) / 2 + n * (k * d * .16);
    Offset p(double t) {
      final s = 1 - t;
      return c * (s * s) + m * (2 * s * t) + fin * (t * t);
    }

    double w(double t) => echelle * (4.5 + 22 * math.pow(1 - t, 3.2)) + .5 * 2 * rond * math.pow(t, 4.5);
    final g = <Offset>[], dr = <Offset>[];
    for (var i = 0; i <= 40; i++) {
      final t = i / 40, q = p(t), av = p(math.min(1, t + .01)), ar = p(math.max(0, t - .01));
      var tg = av - ar;
      tg = tg / tg.distance;
      final no = Offset(-tg.dy, tg.dx) * (w(t) / 2);
      g.add(q + no);
      dr.add(q - no);
    }
    return Path()..addPolygon([...g, ...dr.reversed], true);
  }

  @override
  void paint(Canvas canvas, Size size) {
    final flou = 5.0 * echelle;
    // seuil (calque extérieur) appliqué au flou (calque intérieur) : les formes se fondent en une seule matière
    canvas.saveLayer(Offset.zero & size, Paint()..colorFilter = const ColorFilter.matrix(_seuil));
    canvas.saveLayer(Offset.zero & size, Paint()..imageFilter = ui.ImageFilter.blur(sigmaX: flou, sigmaY: flou));
    final p = Paint()..color = ardoise;
    const courbes = [0.0, .3, -.3, -.3, .3];
    for (var i = 0; i < apps.length; i++) {
      canvas.drawPath(_rayon(centre, apps[i], courbes[i]), p);
      canvas.drawCircle(
        apps[i],
        rond + 4 * echelle,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = 7 * echelle
          ..color = ardoise,
      );
    }
    canvas.drawCircle(centre, 20 * echelle, p);
    canvas.restore();
    canvas.restore();
    canvas.drawCircle(centre, 6 * echelle, Paint()..color = fondOmbelle);
  }

  @override
  bool shouldRepaint(covariant PeintreOmbelle old) => old.centre != centre || old.rond != rond;
}

/// Liseré de progression autour d'un rond, à la couleur de l'app.
class PeintreProgres extends CustomPainter {
  final double part; // 0 à 1
  final Color couleur;
  final double debut; // angle de départ (radians)
  PeintreProgres(this.part, this.couleur, this.debut);
  @override
  void paint(Canvas canvas, Size size) {
    if (part <= 0) return;
    final r = Offset.zero & size;
    canvas.drawArc(
      r.deflate(1.75),
      debut,
      math.max(.2, part * 5.8),
      false,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 3.5
        ..strokeCap = StrokeCap.round
        ..color = couleur,
    );
  }

  @override
  bool shouldRepaint(covariant PeintreProgres old) => old.part != part;
}
