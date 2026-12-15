// Effets des boutons du carnet (Trouvé, et le 2e bouton : Mangé, Goûté, Photographié, Pêché).
// Chaque app choisit ses effets dans sa config (effetTrouve, effetMange).
import 'dart:math' as math;
import 'dart:ui' as ui;
import 'package:material_ui/material_ui.dart';
import 'config.dart';
import 'style.dart';

// ---------- petites courbes ----------
double _cl(double x, [double a = 0, double b = 1]) => x < a ? a : (x > b ? b : x);
double _seg(double t, double a, double b) => _cl((t - a) / (b - a));
double _eo(double x) => 1 - math.pow(1 - x, 3).toDouble();
double _eio(double x) => x < .5 ? 4 * x * x * x : 1 - math.pow(-2 * x + 2, 3) / 2;
double _back(double x) {
  const c = 1.7;
  return math.max(.02, 1 + (c + 1) * math.pow(x - 1, 3) + c * math.pow(x - 1, 2));
}

Color _mix(Color a, Color b, double k) => Color.lerp(a, b, k)!;

/// Durée totale d'un effet.
const _dureeMs = 2300;

/// Délai entre l'appui et le remplissage du bouton (sente : la piste arrive d'abord jusqu'au bouton).
Duration retardRemplissage(String act) => act == 'trouve' && app.effetTrouve == 'piste' ? const Duration(milliseconds: 900) : Duration.zero;

String _effetDe(String act) => act == 'trouve' ? app.effetTrouve : app.effetMange;

/// L'effet lancé à l'appui d'un bouton du carnet, dessiné par-dessus tout l'écran.
class EffetCarnet extends StatefulWidget {
  final String act;
  final Rect bouton;
  final VoidCallback fini;
  const EffetCarnet({super.key, required this.act, required this.bouton, required this.fini});
  @override
  State<EffetCarnet> createState() => _EffetCarnetState();
}

class _EffetCarnetState extends State<EffetCarnet> with SingleTickerProviderStateMixin {
  late final AnimationController a = AnimationController(vsync: this, duration: const Duration(milliseconds: _dureeMs))..forward().whenComplete(widget.fini);
  late final _Effet effet = _Effet.de(_effetDe(widget.act), widget.bouton, math.Random());

  @override
  void dispose() {
    a.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Positioned.fill(
    child: IgnorePointer(
      child: RepaintBoundary(
        child: AnimatedBuilder(
          animation: a,
          builder: (_, _) => CustomPaint(painter: _Peintre(effet, a.value * _dureeMs / 1000)),
        ),
      ),
    ),
  );
}

class _Peintre extends CustomPainter {
  final _Effet e;
  final double t;
  _Peintre(this.e, this.t);
  @override
  void paint(Canvas canvas, Size size) => e.peindre(canvas, size, t);
  @override
  bool shouldRepaint(covariant _Peintre old) => old.t != t;
}

abstract class _Effet {
  final Rect b;
  _Effet(this.b);
  Offset get c => b.center;
  void peindre(Canvas k, Size s, double t);

  static _Effet de(String nom, Rect b, math.Random r) => switch (nom) {
    'feuilles' => _Feuilles(b, r),
    'baies' => _Baies(b, r),
    'ecailles' => _Ecailles(b),
    'photo' => _Photo(b),
    'piste' => _Piste(b),
    'lune' => _Lune(b),
    'bulles' => _Bulles(b, r),
    'coquillages' => _Coquillages(b, r),
    'chapeaux' => _Chapeaux(b, r),
    _ => _Hyphes(b, r),
  };
}

// ======================= mycélium =======================

class _Branche {
  final List<Offset> pts;
  final double del;
  final int d;
  _Branche(this.pts, this.del, this.d);
}

/// Trouvé : des hyphes lumineuses poussent et se ramifient autour du bouton.
class _Hyphes extends _Effet {
  final br = <_Branche>[];
  _Hyphes(super.b, math.Random r) {
    void pousse(Offset o, double a, int len, int d, double del) {
      final pts = [o];
      var p = o;
      for (var k = 0; k < len; k++) {
        a += (r.nextDouble() - .5) * .55;
        p += Offset(math.cos(a), math.sin(a)) * 4;
        pts.add(p);
        if (d < 2 && k > 4 && r.nextDouble() < .09) pousse(p, a + (r.nextBool() ? -1 : 1) * (.5 + r.nextDouble() * .4), (len * .55).floor(), d + 1, del + k * .012);
      }
      br.add(_Branche(pts, del, d));
    }

    for (var i = 0; i < 16; i++) {
      final a = -math.pi + r.nextDouble() * math.pi + (r.nextDouble() < .25 ? math.pi * .9 : 0);
      pousse(c + Offset(math.cos(a) * b.width * .5, math.sin(a) * b.height * .55), a, 10 + r.nextInt(12), 0, r.nextDouble() * .12);
    }
  }

  @override
  void peindre(Canvas k, Size s, double u) {
    final fade = 1 - _seg(u, 1.15, 1.7);
    if (fade <= 0) return;
    final halo = Paint()
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 3);
    final trait = Paint()
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round;
    for (final x in br) {
      final q = _cl((u - x.del) / .75);
      if (q <= 0) continue;
      final n = math.max(2, (_eo(q) * x.pts.length).floor());
      final p = Path()..moveTo(x.pts[0].dx, x.pts[0].dy);
      for (var i = 1; i < n; i++) {
        p.lineTo(x.pts[i].dx, x.pts[i].dy);
      }
      final w = x.d > 0 ? 1.0 : 1.6;
      k.drawPath(p, halo..strokeWidth = w + 2.5..color = menthe.withValues(alpha: .45 * fade));
      k.drawPath(p, trait..strokeWidth = w..color = menthe.withValues(alpha: .85 * fade * (x.d > 0 ? .75 : 1)));
      if (q < 1 || u < 1) k.drawCircle(x.pts[n - 1], x.d > 0 ? 1.2 : 1.8, Paint()..color = Colors.white.withValues(alpha: .9 * fade));
    }
  }
}

class _Jet {
  final double a, v, s, w, d;
  final int type;
  _Jet(this.a, this.v, this.s, this.w, this.d, [this.type = 0]);
}

/// Mangé : de petits cèpes sautent du bouton.
class _Chapeaux extends _Effet {
  late final List<_Jet> j;
  _Chapeaux(super.b, math.Random r) {
    j = [for (var i = 0; i < 7; i++) _Jet(-math.pi / 2 - .38 + (i - 3) * .3 + (r.nextDouble() - .5) * .15, 190 + r.nextDouble() * 90, .9 + r.nextDouble() * .5, (r.nextDouble() - .5) * 9, i * .025)];
  }
  static final _chapeau = Path()
    ..moveTo(-10, 1.5)
    ..cubicTo(-10, -10, 10, -10, 10, 1.5)
    ..quadraticBezierTo(0, 4, -10, 1.5);
  static final _degrade = ui.Gradient.linear(const Offset(0, -9), const Offset(0, 2), [const Color(0xFFC98B4E), const Color(0xFF7E4E26)]);

  @override
  void peindre(Canvas k, Size s, double u) {
    for (final x in j) {
      final t = u - x.d;
      if (t < 0) continue;
      final al = 1 - _seg(t, .75, 1.15);
      if (al <= 0) continue;
      final pos = c + Offset(math.cos(x.a) * x.v * t, -10 + math.sin(x.a) * x.v * t + 260 * t * t);
      final pop = t < .12 ? _back(t / .12) : 1.0;
      k.save();
      k.translate(pos.dx, pos.dy);
      k.rotate(x.w * t);
      k.scale(x.s * pop);
      k.saveLayer(null, Paint()..color = Colors.white.withValues(alpha: al));
      k.drawRRect(RRect.fromRectAndRadius(const Rect.fromLTWH(-2.2, 0, 4.4, 8), const Radius.circular(2)), Paint()..color = const Color(0xFFEADBC0));
      k.drawPath(_chapeau, Paint()..shader = _degrade);
      k.save();
      k.translate(-3.5, -4.5);
      k.rotate(-.5);
      k.drawOval(const Rect.fromLTWH(-3, -1.6, 6, 3.2), Paint()..color = const Color(0x59FFF0D2));
      k.restore();
      k.restore();
      k.restore();
    }
  }
}

// ======================= sylve =======================

class _Feuille {
  final double vx, vy, sw, om, ph, s, d, fl;
  final Color col;
  _Feuille(this.vx, this.vy, this.sw, this.om, this.ph, this.s, this.col, this.d, this.fl);
}

/// Trouvé : des feuilles d'automne s'envolent puis virevoltent en se retournant.
class _Feuilles extends _Effet {
  static const _cols = [Color(0xFFB8582A), Color(0xFFD27A4C), Color(0xFFC98A1E), Color(0xFF6A8F3A), Color(0xFF8FAE4F), Color(0xFFA4471F)];
  late final List<_Feuille> f;
  _Feuilles(super.b, math.Random r) {
    f = [
      for (var i = 0; i < 11; i++)
        _Feuille((r.nextDouble() - .5) * 300, -170 - r.nextDouble() * 120, 12 + r.nextDouble() * 16, 5 + r.nextDouble() * 4, r.nextDouble() * 6, .75 + r.nextDouble() * .45, _cols[i % _cols.length], r.nextDouble() * .1, 5 + r.nextDouble() * 5),
    ];
  }
  static final _limbe = Path()
    ..moveTo(0, -12)
    ..cubicTo(8, -8, 9, 4, 0, 12)
    ..cubicTo(-9, 4, -8, -8, 0, -12);
  static final _nervures = () {
    final p = Path()
      ..moveTo(0, -11)
      ..lineTo(0, 15);
    for (var i = -1; i < 3; i++) {
      p
        ..moveTo(0, i * 4.0)
        ..lineTo(5, i * 4.0 - 4)
        ..moveTo(0, i * 4.0)
        ..lineTo(-5, i * 4.0 - 4);
    }
    return p;
  }();

  @override
  void peindre(Canvas k, Size s, double u) {
    const amorti = 2.0;
    for (final x in f) {
      final t = u - x.d;
      if (t < 0) continue;
      final al = 1 - _seg(t, 1.2, 1.75);
      if (al <= 0) continue;
      final e = 1 - math.exp(-amorti * t);
      final sway = math.sin(x.om * t + x.ph) * x.sw * _cl(t * 2);
      final pos = c + Offset(x.vx / amorti * e + sway, x.vy / amorti * e + 38 * t * t);
      final pop = t < .15 ? _back(t / .15) : 1.0;
      k.save();
      k.translate(pos.dx, pos.dy);
      k.rotate(math.cos(x.om * t + x.ph) * .7 + x.vx * .003);
      k.scale(x.s * pop * math.cos(x.fl * t), x.s * pop);
      final coul = x.col.withValues(alpha: al);
      k.drawPath(_limbe, Paint()..color = coul);
      k.drawPath(
        _nervures,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = .9
          ..color = Colors.white.withValues(alpha: .45 * al),
      );
      k.drawLine(
        const Offset(0, 12),
        const Offset(0, 16),
        Paint()
          ..strokeWidth = 1.3
          ..color = coul,
      );
      k.restore();
    }
  }
}

/// Goûté : des baies sautent du bouton et rebondissent au fond du volet.
class _Baies extends _Effet {
  static const _cols = [Color(0xFF3B1F3F), Color(0xFF4A2350), Color(0xFFB3263A), Color(0xFF2E1A33), Color(0xFFC8352F), Color(0xFF3B1F3F), Color(0xFF5A2A5E)];
  late final List<List<double>> bs;
  _Baies(super.b, math.Random r) {
    bs = [for (var i = 0; i < 7; i++) [-60 + (i - 3) * 34 + (r.nextDouble() - .5) * 30, -230 - r.nextDouble() * 90, 4.2 + r.nextDouble() * 2.2, i * .02]];
  }

  @override
  void peindre(Canvas k, Size s, double u) {
    final sol = b.bottom + 16;
    for (var i = 0; i < bs.length; i++) {
      final [vx0, vy0, rb, d] = bs[i];
      final t = u - d;
      if (t < 0) continue;
      final al = 1 - _seg(t, 1.25, 1.7);
      if (al <= 0) continue;
      // rebonds calculés analytiquement
      var x = c.dx, y = c.dy - 6, vx = vx0, vy = vy0, reste = t, ecrase = 0.0;
      const g = 900.0;
      for (var n = 0; n < 12 && reste > 0; n++) {
        final h = math.max(0.0, sol - rb - y);
        final tImp = (-vy + math.sqrt(vy * vy + 2 * g * h)) / g;
        if (tImp > reste || (vy.abs() < 40 && y >= sol - rb - .5)) {
          x += vx * reste;
          y = math.min(sol - rb, y + vy * reste + .5 * g * reste * reste);
          if (vy.abs() < 40) y = sol - rb;
          break;
        }
        x += vx * tImp;
        y = sol - rb;
        vy = -(vy + g * tImp) * .48;
        vx *= .7;
        reste -= tImp;
        ecrase = math.max(0, .06 - reste) / .06;
      }
      final pop = t < .1 ? _back(t / .1) : 1.0;
      final r = rb * pop, col = _cols[i];
      k.save();
      k.translate(x, y);
      k.scale(1 + .35 * ecrase, 1 - .3 * ecrase);
      k.drawCircle(
        Offset.zero,
        r,
        Paint()..shader = ui.Gradient.radial(Offset(-r * .35, -r * .35), r * 1.2, [_mix(col, Colors.white, .35).withValues(alpha: al), col.withValues(alpha: al)]),
      );
      k.drawCircle(Offset(-r * .38, -r * .38), r * .22, Paint()..color = Colors.white.withValues(alpha: .75 * al));
      k.drawCircle(Offset(0, -r * .95), r * .18, Paint()..color = Colors.black.withValues(alpha: .35 * al));
      k.restore();
    }
  }
}

// ======================= mue =======================

/// Trouvé : une vague d'écailles part du bouton et s'éteint.
class _Ecailles extends _Effet {
  _Ecailles(super.b);
  static Path _hexa(Offset o, double r) {
    final p = Path();
    for (var i = 0; i < 6; i++) {
      final a = math.pi / 6 + i * math.pi / 3;
      i == 0 ? p.moveTo(o.dx + r * math.cos(a), o.dy + r * math.sin(a)) : p.lineTo(o.dx + r * math.cos(a), o.dy + r * math.sin(a));
    }
    return p..close();
  }

  @override
  void peindre(Canvas k, Size s, double u) {
    final fin = 1 - _seg(u, 1.1, 1.6);
    if (fin <= 0) return;
    final r0 = 105 * _eo(_cl(u / .8));
    const r = 7.5, dx = r * 1.7320508, dy = r * 1.5;
    k.save();
    k.clipPath(
      Path()
        ..fillType = PathFillType.evenOdd
        ..addRect(Offset.zero & s)
        ..addRRect(RRect.fromRectAndRadius(b.inflate(3), const Radius.circular(14))),
    );
    final clair = _mix(menthe, Colors.white, .35), fonce = _mix(menthe, Colors.black, .25);
    for (var j = -14; j <= 14; j++) {
      for (var i = -14; i <= 14; i++) {
        final o = c + Offset(i * dx + (j.isOdd ? dx / 2 : 0), j * dy);
        final d = math.sqrt(math.pow((o.dx - c.dx) * .8, 2) + math.pow((o.dy - c.dy) * 1.25, 2));
        if (d > r0) continue;
        final derriere = r0 - d;
        final a = math.exp(-derriere / 16) * (1 - d / 125) * fin;
        if (a < .02) continue;
        final sc = .25 + .75 * _back(_cl(derriere / 14));
        final h = _hexa(o, r * .92 * sc);
        k.drawPath(h, Paint()..shader = ui.Gradient.linear(o - const Offset(0, r), o + const Offset(0, r), [clair.withValues(alpha: a * .95), menthe.withValues(alpha: a * .95)]));
        k.drawPath(
          h,
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = .8
            ..color = fonce.withValues(alpha: a * .7),
        );
        k.save();
        k.translate(o.dx - r * .25 * sc, o.dy - r * .35 * sc);
        k.rotate(-.4);
        k.drawOval(Rect.fromCenter(center: Offset.zero, width: r * .64 * sc, height: r * .3 * sc), Paint()..color = Colors.white.withValues(alpha: a * .55));
        k.restore();
      }
    }
    k.restore();
  }
}

/// Photographié : le viseur se resserre, le diaphragme se ferme, flash blanc, la photo sort du bouton.
class _Photo extends _Effet {
  _Photo(super.b);
  @override
  void peindre(Canvas k, Size s, double u) {
    // viseur : quatre coins qui se resserrent (gardés dans l'écran)
    final q = _eio(_cl(u / .32));
    final m = 70 - 46 * q, al = 1 - _seg(u, .75, 1.1);
    if (al > 0) {
      final mx = math.min(m, s.width - c.dx - 8), my = m * .82;
      final p = Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 2.4
        ..strokeCap = StrokeCap.round
        ..strokeJoin = StrokeJoin.round
        ..color = texte.withValues(alpha: .9 * al);
      for (final (sx, sy) in const [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)]) {
        final x = c.dx + sx * mx, y = c.dy - 8 + sy * my;
        k.drawPath(
          Path()
            ..moveTo(x, y + sy * 11)
            ..lineTo(x, y)
            ..lineTo(x - sx * 11, y),
          p,
        );
      }
    }
    // diaphragme
    final ouv = u < .32 ? 1.0 : (u < .42 ? 1 - _seg(u, .32, .4) : _seg(u, .42, .6));
    if (u > .3 && u < .62) {
      k.save();
      k.clipRRect(RRect.fromRectAndRadius(b, const Radius.circular(12)));
      const rExt = 30.0;
      final rInt = 2 + 28 * ouv;
      k.drawPath(
        Path()
          ..fillType = PathFillType.evenOdd
          ..addOval(Rect.fromCircle(center: c, radius: rExt))
          ..addOval(Rect.fromCircle(center: c, radius: rInt)),
        Paint()..color = const Color(0xFF1E2622),
      );
      final l = Paint()
        ..strokeWidth = 1
        ..color = Colors.white.withValues(alpha: .25);
      for (var i = 0; i < 6; i++) {
        final a = i * math.pi / 3 + ouv;
        k.drawLine(c + Offset(math.cos(a), math.sin(a)) * rInt, c + Offset(math.cos(a + 1.2), math.sin(a + 1.2)) * rExt, l);
      }
      k.restore();
    }
    // flash
    final f = u < .4 ? 0.0 : math.exp(-(u - .4) * 7);
    if (f > .01) {
      k.drawRect(
        Offset.zero & s,
        Paint()
          ..shader = ui.Gradient.radial(c, 420, [Colors.white.withValues(alpha: .95 * f), Colors.white.withValues(alpha: .35 * f), Colors.white.withValues(alpha: 0)], [0, .7, 1]),
      );
    }
    // la photo glisse hors du bouton
    if (u > .45) {
      final e = _eo(_seg(u, .45, .9)), a3 = 1 - _seg(u, 1.15, 1.55);
      if (a3 <= 0) return;
      k.save();
      k.translate(c.dx - 60 * e, c.dy - 70 * e);
      k.rotate(-.18 * e);
      k.saveLayer(null, Paint()..color = Colors.white.withValues(alpha: a3));
      final cadre = const Rect.fromLTWH(-24, -26, 48, 56);
      k.drawRect(cadre.shift(const Offset(0, 3)), Paint()..color = Colors.black.withValues(alpha: .18)..maskFilter = const MaskFilter.blur(BlurStyle.normal, 5));
      k.drawRect(cadre, Paint()..color = Colors.white);
      k.drawRect(const Rect.fromLTWH(-20, -22, 40, 38), Paint()..shader = ui.Gradient.linear(const Offset(0, -22), const Offset(0, 16), [const Color(0xFFBFD9C9), menthe]));
      k.drawPath(
        Path()
          ..moveTo(-14, 8)
          ..cubicTo(-6, -4, 4, 10, 13, -6),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = 2.2
          ..strokeCap = StrokeCap.round
          ..color = _mix(menthe, Colors.black, .3),
      );
      k.restore();
      k.restore();
    }
  }
}

// ======================= sente =======================

/// Trouvé : une piste de renard arrive jusqu'au bouton, qui se remplit au dernier pas.
class _Piste extends _Effet {
  _Piste(super.b);
  static const _arrivee = .9; // s après l'appui
  static final _patte = () {
    final p = Path()
      ..moveTo(-4.6, 3)
      ..cubicTo(-5.5, -1.5, 5.5, -1.5, 4.6, 3)
      ..cubicTo(4, 6.2, 1.5, 5, 0, 6)
      ..cubicTo(-1.5, 5, -4, 6.2, -4.6, 3)
      ..close();
    for (final (x, y, r) in const [(-4.4, -4.0, .3), (-1.5, -7.2, .1), (1.5, -7.2, -.1), (4.4, -4.0, -.3)]) {
      final doigt = Path()..addOval(Rect.fromCenter(center: Offset.zero, width: 3.4, height: 4.8));
      doigt
        ..moveTo(-.6, -2.6)
        ..lineTo(0, -4.2)
        ..lineTo(.6, -2.6)
        ..close();
      p.addPath(doigt, Offset.zero, matrix4: (Matrix4.translationValues(x, y, 0)..rotateZ(r)).storage);
    }
    return p;
  }();

  @override
  void peindre(Canvas k, Size s, double t) {
    final e = math.min(1.0, (c.dx - 16) / 268); // piste raccourcie sur écran étroit
    final p0 = c + Offset(-268 * e, -149), p1 = c + Offset(-174 * e, -229), p2 = c + const Offset(-70, -120), p3 = c + const Offset(-6, -2);
    Offset bz(double s) {
      final m = 1 - s;
      return p0 * (m * m * m) + p1 * (3 * m * m * s) + p2 * (3 * m * s * s) + p3 * (s * s * s);
    }

    const n = 9;
    final fin = 1 - _seg(t, _arrivee + .55, _arrivee + .9);
    for (var i = 0; i < n; i++) {
      final ti = i * _arrivee / (n - 1), dt = t - ti;
      if (dt < 0) continue;
      final s0 = i / (n - 1) * .92, o = bz(s0), o2 = bz(s0 + .01);
      final a = math.atan2(o2.dy - o.dy, o2.dx - o.dx), cote = i.isOdd ? 1.0 : -1.0;
      final pos = o + Offset(math.cos(a + math.pi / 2), math.sin(a + math.pi / 2)) * 8 * cote;
      final tampon = dt < .12 ? 1.5 - .5 * _eo(dt / .12) : 1.0;
      final al = (dt < .06 ? dt / .06 : 1) * (1 - _seg(dt, .55, 1.0)) * fin;
      if (al <= 0) continue;
      k.save();
      k.translate(pos.dx, pos.dy);
      k.rotate(a + math.pi / 2);
      k.scale(1.45 * tampon);
      k.drawPath(_patte, Paint()..color = menthe.withValues(alpha: al * .95));
      k.restore();
    }
  }
}

/// Photographié : halo couleur lune, un croissant monte du bouton, les étoiles s'allument.
class _Lune extends _Effet {
  _Lune(super.b);
  static const _etoiles = [(-150.0, -96.0, .2), (-112.0, -128.0, .3), (-40.0, -118.0, .38), (-178.0, -56.0, .46), (-92.0, -70.0, .54), (-20.0, -150.0, .62), (-135.0, -150.0, .7)];

  void _croissant(Canvas k, Offset o, double r, Color col, double al) {
    final zone = Rect.fromCircle(center: o, radius: r + 20);
    k.drawCircle(o, r * 1.4, Paint()..color = col.withValues(alpha: .25 * al)..maskFilter = const MaskFilter.blur(BlurStyle.normal, 10));
    k.saveLayer(zone, Paint());
    k.drawCircle(o, r, Paint()..color = col.withValues(alpha: al));
    k.drawCircle(o + Offset(r * .48, -r * .28), r * .86, Paint()..blendMode = BlendMode.dstOut);
    k.restore();
  }

  void _scintille(Canvas k, Offset o, double r, Color col, double al) {
    final p = Path();
    for (var i = 0; i < 4; i++) {
      final a = i * math.pi / 2;
      final pt = Offset(math.cos(a), math.sin(a)) * r;
      i == 0 ? p.moveTo(pt.dx, pt.dy) : p.lineTo(pt.dx, pt.dy);
      p.quadraticBezierTo(0, 0, math.cos(a + math.pi / 2) * r, math.sin(a + math.pi / 2) * r);
    }
    p.close();
    k.save();
    k.translate(o.dx, o.dy);
    k.drawPath(p, Paint()..color = col.withValues(alpha: .5 * al)..maskFilter = const MaskFilter.blur(BlurStyle.normal, 3));
    k.drawPath(p, Paint()..color = col.withValues(alpha: al));
    k.restore();
  }

  @override
  void peindre(Canvas k, Size s, double u) {
    final col = ambre;
    final h = math.exp(-math.max(0, u - .06) * 3.2) * _seg(u, 0, .08);
    if (h > .01) {
      final r = 60 + 170 * _eo(_cl(u / .5));
      k.drawRect(Offset.zero & s, Paint()..shader = ui.Gradient.radial(c, r, [col.withValues(alpha: .55 * h), col.withValues(alpha: .18 * h), col.withValues(alpha: 0)], [0, .45, 1]));
    }
    if (u < .6) {
      final q = u / .6;
      k.drawCircle(
        c,
        26 + 70 * _eo(q),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = 1.5
          ..color = col.withValues(alpha: .6 * (1 - q)),
      );
    }
    final fin = 1 - _seg(u, 1.3, 1.75);
    final m = _eo(_seg(u, .08, .9)), al = _seg(u, .08, .25) * fin;
    if (al > 0) _croissant(k, c + Offset(-70 * m, -30 - 62 * m + 18 * m * m), 9 + 5 * m, col, al);
    for (var i = 0; i < _etoiles.length; i++) {
      final (dx, dy, d) = _etoiles[i];
      final t = u - d;
      if (t < 0 || fin <= 0) continue;
      final pop = t < .18 ? _back(t / .18) : 1.0, tw = .65 + .35 * math.sin(t * 11 + i * 2);
      _scintille(k, c + Offset(dx, dy), (5 + (i % 3) * 2) * pop * tw, col, fin);
    }
  }
}

// ======================= estran =======================

class _Bulle {
  final double x, r, d, h, w, ph;
  _Bulle(this.x, this.r, this.d, this.h, this.w, this.ph);
}

/// Trouvé : des bulles remontent en oscillant et éclatent.
class _Bulles extends _Effet {
  late final List<_Bulle> bs;
  _Bulles(super.b, math.Random r) {
    bs = [for (var i = 0; i < 15; i++) _Bulle((r.nextDouble() - .5) * b.width * .9, 2.5 + r.nextDouble() * 5.5, r.nextDouble() * .45, 70 + r.nextDouble() * 90, 1.5 + r.nextDouble() * 3, r.nextDouble() * 6)];
  }

  @override
  void peindre(Canvas k, Size s, double u) {
    const eau = Color(0xFFCFE3E8);
    for (final x in bs) {
      final t = u - x.d;
      if (t < 0) continue;
      final v = 60 + x.r * 14;
      final monte = v * t + 20 * t * t;
      final px = c.dx + x.x + math.sin(t * x.w * 3 + x.ph) * 4 * x.r * .4;
      if (monte < x.h) {
        final o = Offset(px, c.dy - 6 - monte);
        final r = x.r * (t < .1 ? _back(t / .1) : 1.0);
        k.drawCircle(o, r, Paint()..shader = ui.Gradient.radial(o - Offset(r * .3, r * .3), r * 1.1, [Colors.white.withValues(alpha: .1), eau.withValues(alpha: .35), menthe.withValues(alpha: .45)], [0, .8, 1]));
        k.drawCircle(
          o,
          r,
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = 1.1
            ..color = menthe.withValues(alpha: .75),
        );
        k.save();
        k.translate(o.dx - r * .38, o.dy - r * .4);
        k.rotate(-.6);
        k.drawOval(Rect.fromCenter(center: Offset.zero, width: r * .6, height: r * .36), Paint()..color = Colors.white.withValues(alpha: .95));
        k.restore();
      } else {
        final tPop = (-v + math.sqrt(v * v + 80 * x.h)) / 40, sp = t - tPop;
        if (sp >= .25) continue;
        final q = sp / .25, o = Offset(px, c.dy - 6 - x.h);
        k.drawCircle(
          o,
          x.r * (1 + q * 1.2),
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = 1
            ..color = menthe.withValues(alpha: .7 * (1 - q)),
        );
        for (var i = 0; i < 5; i++) {
          final a = i * 1.26 + x.ph;
          k.drawCircle(o + Offset(math.cos(a), math.sin(a)) * x.r * (1.3 + q * 1.8), 1, Paint()..color = menthe.withValues(alpha: .8 * (1 - q)));
        }
      }
    }
  }
}

/// Pêché : des coquillages et des gouttes sautent du bouton (l'hameçon se balance dans le bouton).
class _Coquillages extends _Effet {
  late final List<_Jet> j;
  late final List<List<double>> gouttes;
  _Coquillages(super.b, math.Random r) {
    j = [for (var i = 0; i < 7; i++) _Jet(-math.pi / 2 - .4 + (i - 3) * .28 + (r.nextDouble() - .5) * .15, 200 + r.nextDouble() * 80, .85 + r.nextDouble() * .4, (r.nextDouble() - .5) * 8, i * .03, i % 3)];
    gouttes = [for (var i = 0; i < 9; i++) [-math.pi / 2 + (r.nextDouble() - .5) * 2.2, 120 + r.nextDouble() * 90]];
  }

  static final _petoncle = () {
    final p = Path()..moveTo(0, 7);
    for (var i = 0; i <= 8; i++) {
      final t = math.pi * (1.12 + .76 * i / 8);
      p.lineTo(11 * math.cos(t), 3 + 11 * math.sin(t));
    }
    return p..close();
  }();
  static final _cotesPetoncle = () {
    final p = Path();
    for (var i = 1; i < 8; i++) {
      final t = math.pi * (1.12 + .76 * i / 8);
      p
        ..moveTo(0, 7)
        ..lineTo(10 * math.cos(t), 3 + 10 * math.sin(t));
    }
    return p;
  }();
  static final _cotesCoque = () {
    final p = Path();
    for (var i = -3; i <= 3; i++) {
      p
        ..moveTo(i * 2.3, -8)
        ..quadraticBezierTo(i * 3.4, 0, i * 2.6, 8);
    }
    return p;
  }();
  static final _spirale = () {
    final p = Path();
    for (var k = 0; k < 26; k++) {
      final t = k * .42, r = 1 + k * .26;
      final o = Offset(math.cos(t) * r, -1 + math.sin(t) * r * 1.05);
      k == 0 ? p.moveTo(o.dx, o.dy) : p.lineTo(o.dx, o.dy);
    }
    return p;
  }();

  void _coquille(Canvas k, int type) {
    final trait = Paint()..style = PaintingStyle.stroke;
    switch (type) {
      case 0: // pétoncle
        k.drawPath(_petoncle, Paint()..shader = ui.Gradient.linear(const Offset(0, -10), const Offset(0, 8), [const Color(0xFFF2B48A), const Color(0xFFC9714A)]));
        k.drawRect(const Rect.fromLTWH(-4, 5, 8, 3.5), Paint()..color = const Color(0xFFC9714A));
        k.drawPath(_cotesPetoncle, trait..strokeWidth = .8..color = const Color(0x8CFFFFFF));
      case 1: // coque
        k.drawOval(
          const Rect.fromLTWH(-9.5, -8.5, 19, 17),
          Paint()..shader = ui.Gradient.radial(const Offset(-3, -4), 11, [const Color(0xFFFBF3E2), const Color(0xFFCDB892)]),
        );
        k.drawPath(_cotesCoque, trait..strokeWidth = .8..color = const Color(0x73785F3C));
      default: // bigorneau
        k.drawOval(const Rect.fromLTWH(-7, -7, 14, 16), Paint()..color = const Color(0xFF5B4A43));
        k.drawPath(_spirale, trait..strokeWidth = 1.2..color = const Color(0xFFA08A78));
        k.save();
        k.translate(2.5, 4);
        k.rotate(.3);
        k.drawOval(const Rect.fromLTWH(-2.6, -3.2, 5.2, 6.4), Paint()..color = const Color(0xFFEDE0CF));
        k.restore();
    }
  }

  @override
  void peindre(Canvas k, Size s, double u) {
    for (final x in j) {
      final t = u - x.d;
      if (t < 0) continue;
      final al = 1 - _seg(t, .8, 1.15);
      if (al <= 0) continue;
      final pos = c + Offset(math.cos(x.a) * x.v * t, -10 + math.sin(x.a) * x.v * t + 300 * t * t);
      k.save();
      k.translate(pos.dx, pos.dy);
      k.rotate(x.w * t);
      k.scale(x.s * (t < .12 ? _back(t / .12) : 1.0));
      k.saveLayer(null, Paint()..color = Colors.white.withValues(alpha: al));
      _coquille(k, x.type);
      k.restore();
      k.restore();
    }
    final t = u - .02, al = 1 - _seg(t, .3, .6);
    if (t > 0 && al > 0) {
      for (final [a, v] in gouttes) {
        final o = c + Offset(math.cos(a) * v * t, -12 + math.sin(a) * v * t + 420 * t * t);
        k.save();
        k.translate(o.dx, o.dy);
        k.rotate(a + math.pi / 2);
        k.drawOval(const Rect.fromLTWH(-1.6, -2.4, 3.2, 4.8), Paint()..color = const Color(0xFF6FA3B8).withValues(alpha: al));
        k.restore();
      }
    }
  }
}

// ======================= le bouton lui-même =======================

/// Bouton du carnet : à l'activation, il s'écrase puis rebondit, se remplit depuis le centre,
/// et son contenu fait un petit « pop » (l'hameçon se balance pour Pêché).
class BoutonCarnet extends StatefulWidget {
  final bool presse;
  final Color coul;
  final double? largeur;
  final bool anime;
  final Duration retard;
  final bool balancer;
  final Widget Function(Color encre) enfant;
  const BoutonCarnet({super.key, required this.presse, required this.coul, required this.enfant, this.largeur, this.anime = true, this.retard = Duration.zero, this.balancer = false});
  @override
  State<BoutonCarnet> createState() => _BoutonCarnetState();
}

class _BoutonCarnetState extends State<BoutonCarnet> with SingleTickerProviderStateMixin {
  late final AnimationController a = AnimationController(vsync: this, duration: const Duration(milliseconds: 1400), value: 1);
  bool _attente = false;

  @override
  void didUpdateWidget(BoutonCarnet old) {
    super.didUpdateWidget(old);
    if (widget.presse && !old.presse && widget.anime) {
      if (widget.retard == Duration.zero) {
        a.forward(from: 0);
      } else {
        _attente = true;
        a.value = 0;
        Future.delayed(widget.retard, () {
          if (!mounted) return;
          _attente = false;
          if (widget.presse) a.forward(from: 0);
        });
      }
    } else if (!widget.presse && old.presse) {
      _attente = false;
      a.value = 1;
    }
  }

  @override
  void dispose() {
    a.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => AnimatedBuilder(
    animation: a,
    builder: (_, _) {
      final t = a.value * 1.4; // s depuis l'activation
      final remplissage = !widget.presse || _attente ? 0.0 : _seg(t, .04, .26);
      final enAnim = widget.presse && !_attente && a.value < 1;
      var echelle = 1.0;
      if (enAnim) echelle = t < .09 ? 1 - .07 * (t / .09) : 1 - .07 * math.exp(-7 * (t - .09)) * math.cos(15 * (t - .09));
      final uPop = _cl((t - .12) / .45), pop = enAnim ? 1 + .14 * math.sin(math.pi * uPop) * (1 - uPop * .4) : 1.0;
      final plein = remplissage > .45;
      Widget contenu = widget.enfant(plein ? nuit : widget.coul);
      if (widget.balancer && enAnim) {
        contenu = Transform.rotate(angle: .55 * math.exp(-2.6 * t) * math.sin(11 * t), alignment: const Alignment(0, -.7), child: contenu);
      } else if (pop != 1) {
        contenu = Transform.scale(scale: pop, child: contenu);
      }
      return Transform.scale(
        scale: echelle,
        child: CustomPaint(
          painter: _FondBouton(widget.coul, remplissage),
          child: Container(
            width: widget.largeur,
            height: 46,
            padding: EdgeInsets.symmetric(horizontal: widget.largeur == null ? 14 : 0),
            alignment: Alignment.center,
            child: contenu,
          ),
        ),
      );
    },
  );
}

class _FondBouton extends CustomPainter {
  final Color coul;
  final double q;
  _FondBouton(this.coul, this.q);
  @override
  void paint(Canvas k, Size s) {
    final rr = RRect.fromRectAndRadius(Offset.zero & s, const Radius.circular(12));
    k.drawRRect(rr, Paint()..color = panneau2);
    if (q > 0) {
      k.save();
      k.clipRRect(rr);
      final c = s.center(Offset.zero);
      k.drawCircle(c, _eo(q) * math.sqrt(s.width * s.width + s.height * s.height) / 2 + 1, Paint()..color = coul);
      k.restore();
    }
    k.drawRRect(
      rr.deflate(.5),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1
        ..color = q > .5 ? coul : coul.withValues(alpha: .55),
    );
  }

  @override
  bool shouldRepaint(covariant _FondBouton old) => old.q != q || old.coul != coul;
}
