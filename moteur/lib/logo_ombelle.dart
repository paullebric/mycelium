// Logo de la gamme : l'ombelle pleine (un point central, cinq rayons égaux qui s'évasent vers cinq ronds).
import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';

/// Angles des cinq ronds (degrés) : mycélium en haut, sylve et sente, estran et mue un peu écartés en bas.
const anglesOmbelle = [-90.0, -162.0, -18.0, 133.0, 47.0];

/// Formes de l'ombelle pleine dans un carré de côté 1 (centre au milieu), à remplir une à une.
List<Path> formesOmbelle({double rayon = .3, double rond = .11, double centre = .055}) {
  final p = <Path>[Path()..addOval(Rect.fromCircle(center: const Offset(.5, .5), radius: centre))];
  for (final a in anglesOmbelle) {
    final t = a * math.pi / 180, ux = math.cos(t), uy = math.sin(t), nx = -uy, ny = ux;
    final c = Offset(.5 + ux * rayon, .5 + uy * rayon);
    p.add(Path()..addOval(Rect.fromCircle(center: c, radius: rond)));
    // rayon : large au centre, fin au milieu, qui s'évase à la base du rond
    final g = <Offset>[], d = <Offset>[];
    for (var i = 0; i <= 24; i++) {
      final s = i / 24, l = s * (rayon - rond * .7);
      final w = .022 + .07 * math.pow(1 - s, 3.2) + rond * 1.1 * math.pow(s, 4.5);
      final m = Offset(.5 + ux * l, .5 + uy * l);
      g.add(m + Offset(nx, ny) * (w / 2));
      d.add(m - Offset(nx, ny) * (w / 2));
    }
    p.add(Path()..addPolygon([...g, ...d.reversed], true));
  }
  return p;
}

class LogoOmbelle extends StatelessWidget {
  final double taille;
  final Color couleur;
  const LogoOmbelle(this.taille, this.couleur, {super.key});
  @override
  Widget build(BuildContext context) => CustomPaint(size: Size.square(taille), painter: _PeintreLogo(couleur));
}

class _PeintreLogo extends CustomPainter {
  final Color couleur;
  _PeintreLogo(this.couleur);
  static final _p = formesOmbelle();
  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width);
    final pinceau = Paint()..color = couleur;
    for (final f in _p) {
      canvas.drawPath(f, pinceau);
    }
  }

  @override
  bool shouldRepaint(covariant _PeintreLogo old) => old.couleur != couleur;
}
