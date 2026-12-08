// Lecture des chemins SVG (attribut « d ») en Path Flutter : icônes et schémas de mycélium.
// Commandes gérées : M L H V C S Q T A Z, absolues et relatives.
import 'dart:math' as math;
import 'dart:ui';

final _jeton = RegExp(r'[MmLlHhVvCcSsQqTtAaZz]|[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?');

Path cheminSVG(String d) {
  final p = Path();
  final t = _jeton.allMatches(d).map((m) => m.group(0)!).toList();
  var i = 0;
  String cmd = 'M';
  double x = 0, y = 0, sx = 0, sy = 0, cx = 0, cy = 0; // point courant, début de sous-chemin, dernier point de contrôle
  String prec = '';
  bool estNombre(int j) => j < t.length && !RegExp(r'^[A-Za-z]$').hasMatch(t[j]);
  double n() => double.parse(t[i++]);
  while (i < t.length) {
    if (!estNombre(i)) cmd = t[i++];
    final rel = cmd.toLowerCase() == cmd;
    final ox = rel ? x : 0.0, oy = rel ? y : 0.0;
    switch (cmd.toUpperCase()) {
      case 'M':
        x = ox + n();
        y = oy + n();
        p.moveTo(x, y);
        sx = x;
        sy = y;
        cmd = rel ? 'l' : 'L'; // coordonnées suivantes : lignes
        break;
      case 'L':
        x = ox + n();
        y = oy + n();
        p.lineTo(x, y);
        break;
      case 'H':
        x = ox + n();
        p.lineTo(x, y);
        break;
      case 'V':
        y = oy + n();
        p.lineTo(x, y);
        break;
      case 'C':
        final x1 = ox + n(), y1 = oy + n(), x2 = ox + n(), y2 = oy + n();
        x = ox + n();
        y = oy + n();
        p.cubicTo(x1, y1, x2, y2, x, y);
        cx = x2;
        cy = y2;
        break;
      case 'S':
        final rx = 'CS'.contains(prec) ? 2 * x - cx : x, ry = 'CS'.contains(prec) ? 2 * y - cy : y;
        final x2 = ox + n(), y2 = oy + n();
        x = ox + n();
        y = oy + n();
        p.cubicTo(rx, ry, x2, y2, x, y);
        cx = x2;
        cy = y2;
        break;
      case 'Q':
        final x1 = ox + n(), y1 = oy + n();
        x = ox + n();
        y = oy + n();
        p.quadraticBezierTo(x1, y1, x, y);
        cx = x1;
        cy = y1;
        break;
      case 'T':
        final rx = 'QT'.contains(prec) ? 2 * x - cx : x, ry = 'QT'.contains(prec) ? 2 * y - cy : y;
        x = ox + n();
        y = oy + n();
        p.quadraticBezierTo(rx, ry, x, y);
        cx = rx;
        cy = ry;
        break;
      case 'A':
        final rx = n(), ry = n(), rot = n(), grand = n() != 0, sens = n() != 0;
        x = ox + n();
        y = oy + n();
        p.arcToPoint(Offset(x, y), radius: Radius.elliptical(rx, ry), rotation: rot, largeArc: grand, clockwise: sens);
        break;
      case 'Z':
        p.close();
        x = sx;
        y = sy;
        break;
    }
    prec = cmd.toUpperCase();
    if (prec == 'Z' && estNombre(i)) cmd = 'L';
  }
  return p;
}

/// Cercle SVG en Path.
Path cercle(double cx, double cy, double r) => Path()..addOval(Rect.fromCircle(center: Offset(cx, cy), radius: r));

/// Chemin pointillé (tirets [plein, vide, ...]) le long d'un chemin, en unités du chemin.
/// [decalage] fait glisser les tirets le long du chemin (« fourmis » qui avancent).
Path pointilles(Path source, List<double> tirets, {double decalage = 0}) {
  final out = Path();
  final periode = tirets.length.isEven ? tirets.fold(0.0, (a, b) => a + b) : 0.0;
  for (final m in source.computeMetrics()) {
    var d = periode > 0 ? -(decalage % periode) : 0.0, k = 0;
    while (d < m.length) {
      final l = tirets[k % tirets.length];
      if (k.isEven && d + l > 0) out.addPath(m.extractPath(math.max(0, d), math.min(d + l, m.length)), Offset.zero);
      d += l;
      k++;
    }
  }
  return out;
}
