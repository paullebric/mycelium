// Dessin de la carte (src/carte.css, dessinerFeuille, dessinerQuestion, placerEtiquette de app.js).
// Mêmes niveaux de détail selon le zoom que le site. Seuls les éléments à l'écran sont tracés,
// les petites photos en un seul appel (atlas), les textes enregistrés une fois (Picture) puis réutilisés.
import 'dart:math' as math;
import 'dart:typed_data';
import 'dart:ui' as ui;

import 'package:material_ui/material_ui.dart';

import 'carte.dart';
import 'chemin_svg.dart';
import 'disposition.dart';
import 'modele.dart';
import 'config.dart';
import 'icones.dart';
import 'style.dart';

class Dessin {
  final Donnees d;
  Dessin(this.d) {
    for (final nd in d.noeuds) {
      if (nd.sp == null) boites[nd.id] = _mesurerCarteQ(nd);
    }
  }

  final Map<String, Rect> boites = {}; // boîte de la carte de chaque question (unités locales)
  Path? _courbes, _maitresses;
  ui.Picture? _fondMaree;
  Float32List? _cercleP;
  double _rc = 0;
  final Map<String, ui.Picture> _pics = {};
  final Map<String, Path> _anneaux = {for (final s in statuts.values) s.id: s.tirets.isEmpty ? cercle(0, 0, 48) : pointilles(cercle(0, 0, 48), s.tirets)};
  final Path _etoile = cheminSVG('M0-7l2.1 4.4 4.8.6-3.5 3.3.9 4.8L0 3.7-4.3 6.1l.9-4.8-3.5-3.3 4.8-.6z');
  double? _titreA; // angle (lissé) du titre « Champignons principaux »
  // Fondus (filtres, focus) : opacité affichée de chaque élément, qui rejoint sa cible en ~0,35 s
  final Map<String, double> _alpha = {};
  double _tPrec = 0, _dt = 0;
  bool enTransition = false;
  bool _reduit = false;
  // Grands textes pendant un mouvement : image toute prête plutôt que du texte à redessiner à chaque taille
  final Map<String, Rect> _bornes = {};
  Rect? _bornesEnr;
  final Map<String, ui.Image> _rasters = {};
  bool _bouge = false;
  double _dpr = 2;

  /// Préparation propre à une disposition : courbes de niveau, cercle des principaux.
  void preparer(Disposition L) {
    _fondMaree?.dispose();
    _fondMaree = L.anneaux != null && app.maree != null ? _enregistrer((cv) => _peindreMaree(cv, L.anneaux!, app.maree!, L.plein)) : null;
    if (_fondMaree != null) {
      _courbes = _maitresses = null;
    } else {
      _courbesDeNiveau(L);
    }
    _cercleP = null;
    _rc = L.rc;
    // cercles pointillés : principaux, et limite des espèces du pack
    final rayons = [if (L.rc > 0) L.rc, if (L.rp > 0) L.rp];
    if (rayons.isNotEmpty) {
      final n = [for (final r in rayons) (2 * math.pi * r / 11).round()];
      final pts = Float32List(n.fold(0, (a, b) => a + b) * 2);
      var j = 0;
      for (var c = 0; c < rayons.length; c++) {
        for (var i = 0; i < n[c]; i++) {
          pts[j++] = math.cos(i / n[c] * 2 * math.pi) * rayons[c];
          pts[j++] = math.sin(i / n[c] * 2 * math.pi) * rayons[c];
        }
      }
      _cercleP = pts;
    }
  }

  int niveauF(double px) => px * 48 < 5
      ? 0
      : px * 14 < 6
      ? 1
      : px * 11 < 8
      ? 2
      : px * 10 < 9.5
      ? 3
      : 4;
  int niveauQ(double px) => px * 17 < 6
      ? 0
      : px * 10 < 8.5
      ? 2
      : 4;

  /// Fond de la carte de marée : un anneau par zone, bords doucement ondulés, textures discrètes
  /// (grains de sable, rides, rochers et fucus, laminaires et vaguelettes) et nom de chaque anneau en haut.
  void _peindreMaree(Canvas c, List<double> rb, Maree m, bool plein) {
    final pas = rb[1] - rb[0], u = pas / 40; // u : une unité de la maquette
    final alea = math.Random(7);
    Path bord(double r, double amp, int k, double ph) {
      final p = Path();
      for (var i = 0; i <= 360; i++) {
        final a = i / 360 * 2 * math.pi;
        final rr = r + amp * math.sin(k * a + ph) + amp * .5 * math.sin((k + 3) * a + ph * 2);
        i == 0 ? p.moveTo(math.cos(a) * rr, math.sin(a) * rr) : p.lineTo(math.cos(a) * rr, math.sin(a) * rr);
      }
      return p..close();
    }

    const ph = [.3, 1.7, 2.9, 4.1, 5.3];
    final bords = [for (var i = 0; i < 5; i++) bord(rb[i], i == 4 ? 0 : 4 * u, 9 + 2 * i, ph[i])];
    // du bord vers le centre : chaque disque recouvre le précédent
    for (var i = 3; i >= 0; i--) {
      c.drawPath(bords[i + 1], Paint()..color = Color(m.couleurs[i]));
    }
    c.drawPath(bords[0], Paint()..color = Color.lerp(Color(m.couleurs[0]), const Color(0xFFFFFFFF), .72)!);
    double rDans(int i) => rb[i] + (rb[i + 1] - rb[i]) * (.12 + .76 * alea.nextDouble());
    Offset pt(double a, double r) => Offset(math.cos(a) * r, math.sin(a) * r);
    int nb(int i, double surf) => (math.pi * (rb[i + 1] * rb[i + 1] - rb[i] * rb[i]) / (surf * u * u)).round();
    // zone 1 : grains de sable
    final grain = Paint()..color = const Color(0xFFC8B78A).withValues(alpha: .45);
    for (var n = nb(0, 90); n > 0; n--) {
      c.drawCircle(pt(alea.nextDouble() * 2 * math.pi, rDans(0)), (.6 + alea.nextDouble() * .7) * u, grain);
    }
    // zone 2 : rides de sable mouillé
    final ride = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = u
      ..strokeCap = StrokeCap.round
      ..color = const Color(0xFFB8AE8C).withValues(alpha: .55);
    for (var n = nb(1, 260); n > 0; n--) {
      final a = alea.nextDouble() * 2 * math.pi, r = rDans(1), l = (6 + alea.nextDouble() * 6) * u, ta = a + math.pi / 2;
      final o = pt(a, r);
      c.drawPath(
        Path()
          ..moveTo(o.dx - l * math.cos(ta), o.dy - l * math.sin(ta))
          ..quadraticBezierTo(o.dx + 2 * u * math.cos(a), o.dy + 2 * u * math.sin(a), o.dx + l * math.cos(ta), o.dy + l * math.sin(ta)),
        ride,
      );
    }
    // zone 3 : rochers et touffes de fucus
    final roche = Paint()..color = const Color(0xFFA9B4AF).withValues(alpha: .75);
    final fucus = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.6 * u
      ..strokeCap = StrokeCap.round
      ..color = const Color(0xFF8C8A4A).withValues(alpha: .65);
    for (var n = nb(2, 520); n > 0; n--) {
      final o = pt(alea.nextDouble() * 2 * math.pi, rDans(2)), w = (5 + alea.nextDouble() * 6) * u, h = (3.5 + alea.nextDouble() * 3) * u;
      c.save();
      c.translate(o.dx, o.dy);
      c.rotate(alea.nextDouble() * math.pi);
      c.drawOval(Rect.fromCenter(center: Offset.zero, width: 2 * w, height: 2 * h), roche);
      c.restore();
      if (alea.nextDouble() < .7) {
        final fa = alea.nextDouble() * 2 * math.pi;
        for (final d in const [.4, -1.0]) {
          c.drawPath(
            Path()
              ..moveTo(o.dx, o.dy)
              ..quadraticBezierTo(o.dx + 4 * u * math.cos(fa + d * .5), o.dy + 4 * u * math.sin(fa + d * .5), o.dx + 7 * u * math.cos(fa + d), o.dy + 7 * u * math.sin(fa + d)),
            fucus,
          );
        }
      }
    }
    // zone 4 : rubans de laminaires et vaguelettes
    final lam = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.4 * u
      ..strokeCap = StrokeCap.round
      ..color = const Color(0xFF6F8B6A).withValues(alpha: .45);
    final vague = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.2 * u
      ..strokeCap = StrokeCap.round
      ..color = const Color(0xFFFFFFFF).withValues(alpha: .7);
    for (var n = nb(3, 300); n > 0; n--) {
      final a = alea.nextDouble() * 2 * math.pi, o = pt(a, rDans(3));
      if (n.isOdd) {
        final ta = a + math.pi / 2, l = 5 * u;
        c.drawPath(
          Path()
            ..moveTo(o.dx - l * math.cos(ta), o.dy - l * math.sin(ta))
            ..quadraticBezierTo(o.dx + 2 * u * math.cos(a), o.dy + 2 * u * math.sin(a), o.dx, o.dy)
            ..quadraticBezierTo(o.dx - 2 * u * math.cos(a) + l * .5 * math.cos(ta), o.dy - 2 * u * math.sin(a) + l * .5 * math.sin(ta), o.dx + l * math.cos(ta), o.dy + l * math.sin(ta)),
          vague,
        );
      } else {
        final dx = (3 + alea.nextDouble() * 3) * u;
        c.drawPath(
          Path()
            ..moveTo(o.dx, o.dy)
            ..quadraticBezierTo(o.dx + dx, o.dy - 4 * u, o.dx + (alea.nextDouble() * 2 - 1) * u, o.dy - 9 * u)
            ..quadraticBezierTo(o.dx - dx * .6, o.dy - 13 * u, o.dx + alea.nextDouble() * 3 * u, o.dy - 17 * u),
          lam,
        );
      }
    }
    // la mer : liseré d'écume discret le long des laminaires, puis vaguelettes clairsemées (trois formes mêlées)
    if (m.mer != null) {
      for (final (dr, a) in const [(14.0, .10), (8.0, .22), (3.0, .40)]) {
        c.drawCircle(Offset.zero, rb[4] + dr * u * .5, _maree(const Color(0xFFF5F9F9).withValues(alpha: a), dr * u));
      }
      final formes = [
        cheminSVG('M-12 3 Q-4 -1 2 -5 Q4 -1 12 1'), // crête qui penche
        cheminSVG('M-14 1 Q-9 1 -7 -4 Q-5 1 0 1 Q5 1 7 -4 Q9 1 14 1'), // deux petits pics
        cheminSVG('M-10 0 Q0 -9 10 0'), // arc
      ];
      final vague = _maree(const Color(0xFFECF3F4), 2.2 / .9);
      final cell = 64.0 * u, r0 = rb[4] + 10 * u, r1 = rb[4] * 3.2;
      for (var gx = -r1; gx < r1; gx += cell) {
        for (var gy = -r1; gy < r1; gy += cell) {
          if (alea.nextDouble() > .6) continue;
          final x = gx + alea.nextDouble() * cell * .7, y = gy + alea.nextDouble() * cell * .7, d = math.sqrt(x * x + y * y);
          if (d < r0 || d > r1) continue;
          c.save();
          c.translate(x, y);
          c.scale(u * .9 * (.8 + alea.nextDouble() * .45));
          c.drawPath(formes[alea.nextInt(3)], vague);
          c.restore();
        }
      }
    }
    // limites claires entre les anneaux
    final lim = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.5 * u
      ..color = const Color(0xFFFFFFFF).withValues(alpha: .7);
    for (var i = 0; i < 4; i++) {
      c.drawPath(bords[i], lim);
    }
    // nom de chaque anneau dans une pastille : à gauche (côté vide de l'éventail), en haut sur la carte ronde
    for (var i = 0; i < 4 && i < m.noms.length; i++) {
      final rm = (rb[i] + rb[i + 1]) / 2, st = styleCarte(mono, 11 * u, texte, poids: FontWeight.w600);
      final w = (_para(m.noms[i], st).maxIntrinsicWidth + 14 * u) / 2, hh = 10 * u;
      final x = plein ? 0.0 : -rm, y = plein ? -rm : 0.0;
      c.save();
      c.translate(x, y);
      if (!plein) c.rotate(-math.pi / 2);
      final r = RRect.fromRectAndRadius(Rect.fromLTRB(-w, -hh, w, hh), Radius.circular(hh));
      c.drawRRect(r, Paint()..color = const Color(0xFFFFFFFF).withValues(alpha: .9));
      c.drawRRect(
        r,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = .8 * u
          ..color = texte.withValues(alpha: .25),
      );
      _texte(c, m.noms[i], 0, 4 * u, st);
      c.restore();
    }
  }

  Paint _maree(Color c, double w) => Paint()
    ..style = PaintingStyle.stroke
    ..strokeWidth = w
    ..strokeCap = StrokeCap.round
    ..strokeJoin = StrokeJoin.round
    ..color = c;

  void _courbesDeNiveau(Disposition L) {
    _courbes = _maitresses = null;
    if (L.r == 0) return;
    const N = 240;
    final dens = List<double>.filled(N, 0);
    for (final f in d.feuilles) {
      final p = L.pos[f.id]!, a = math.atan2(p.y, p.x);
      dens[((a + math.pi) / (2 * math.pi) * N).floor() % N] += f.sec ? 0.55 : 1;
    }
    const sig = 6;
    final lis = <double>[];
    double mx = 0, moy = 0;
    for (var i = 0; i < N; i++) {
      double v = 0;
      for (var j = -3 * sig; j <= 3 * sig; j++) {
        v += dens[(i + j + N) % N] * math.exp(-j * j / (2 * sig * sig));
      }
      lis.add(v);
      mx = math.max(mx, v);
      moy += v / N;
    }
    final rm =
        (L.r3 > 0
            ? L.r3
            : L.r2 > 0
            ? L.r2
            : L.r) *
        1.65;
    const n = 20;
    final c = Path(), m = Path();
    for (var k = 1; k <= n; k++) {
      final tk = k / n, r0 = rm * tk, amp = 0.04 + 1.0 * tk * tk;
      final p = k % 4 == 0 ? m : c;
      for (var i = 0; i <= N; i++) {
        final ii = i % N, a2 = -math.pi + (ii + 0.5) * 2 * math.pi / N;
        final rr = r0 * (1 + amp * (lis[ii] - moy) / mx) + r0 * 0.012 * math.sin(a2 * 7 + k * 1.7);
        final x = (math.cos(a2) * rr).roundToDouble(), y = (math.sin(a2) * rr).roundToDouble();
        i == 0 ? p.moveTo(x, y) : p.lineTo(x, y);
      }
      p.close();
    }
    _courbes = c;
    _maitresses = m;
  }

  // ======================= Passe de dessin =======================
  void dessiner(Canvas canvas, Size size, CarteControleur c) {
    final L = c.courant, cam = c.cam, k = cam.k, loin = k < 0.08;
    final vis = c.vis, chem = c.chemin, sel = c.selection, arc = c.arcNd;
    canvas.drawRect(Offset.zero & size, Paint()..color = _fondMaree != null && app.maree?.mer != null ? Color(app.maree!.mer!) : nuit);
    final mg = 40 / k;
    final vue = Rect.fromLTRB(-cam.x / k - mg, -cam.y / k - mg, (size.width - cam.x) / k + mg, (size.height - cam.y) / k + mg);
    bool dehors(double x, double y, double m) => x + m < vue.left || x - m > vue.right || y + m < vue.top || y - m > vue.bottom;
    bool estompe(Noeud n) => !(vis.visible[n.id] ?? true);
    _dt = math.min(100.0, c.maintenant - _tPrec);
    _tPrec = c.maintenant;
    _reduit = c.reduit;
    enTransition = false;
    _bouge = c.enMouvement;
    _dpr = ui.PlatformDispatcher.instance.views.first.devicePixelRatio;
    if (!_bouge && _rasters.isNotEmpty) {
      for (final i in _rasters.values) {
        i.dispose();
      }
      _rasters.clear();
    }
    double alphaNoeud(Noeud n) {
      var a = estompe(n) ? .1 : 1.0;
      if (c.horsFocus(n)) a = loin ? .15 : .2;
      return _lisse(n.id, a);
    }

    canvas.save();
    canvas.translate(cam.x, cam.y);
    canvas.scale(k);

    // carte de marée : plage, sable mouillé, rochers, laminaires
    if (_fondMaree != null) {
      canvas.drawPicture(_fondMaree!);
      // coefficient du jour : les anneaux que la mer ne découvre pas s'assombrissent
      final rb = L.anneaux, m = app.maree, coef = c.filtres.coef;
      if (rb != null && m != null && coef > 0) {
        for (var i = 0; i < 4; i++) {
          if (m.coefMin[i] <= coef) continue;
          final p = Path()
            ..fillType = PathFillType.evenOdd
            ..addOval(Rect.fromCircle(center: Offset.zero, radius: rb[i + 1]))
            ..addOval(Rect.fromCircle(center: Offset.zero, radius: rb[i]));
          canvas.drawPath(p, Paint()..color = (m.mer != null ? Color(m.mer!) : nuit).withValues(alpha: .62));
        }
      }
    }

    // courbes de niveau (épaisseur constante à l'écran)
    if (_courbes != null) {
      final pc = Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1.2 / k
        ..color = menthe.withValues(alpha: .06);
      canvas.drawPath(_courbes!, pc);
      canvas.drawPath(_maitresses!, pc..color = menthe.withValues(alpha: .15));
    }

    // régions (noms de groupes) : cachées pendant l'arc et hors du focus
    if (arc == null) {
      for (final e in L.reg.entries) {
        final nd = d.parId[e.key]!;
        if ((vis.masque[nd.id] ?? false) || (c.focusNd != null && (c.horsFocus(nd) || nd == c.focusNd!.parent))) continue;
        final g = e.value, tpx = g.s * k * 60;
        final op = tpx < 11
            ? 0.0
            : tpx < 16
            ? (tpx - 11) / 5
            : tpx < 48
            ? 1.0
            : tpx < 90
            ? 1 - (tpx - 48) / 42
            : 0.0;
        if (op <= 0 || dehors(g.x, g.y, 600 * g.s)) continue;
        final pic = _pics.putIfAbsent(
          'r|${nd.id}',
          () => _enregistrer((cv) => _texte(cv, nd.groupe!, 0, 0, styleCarte(serif, 55.4, menthe, italique: true, esp: .04 * 55.4))),
        );
        canvas.save();
        canvas.translate(g.x, g.y);
        canvas.scale(g.s);
        canvas.saveLayer(null, Paint()..color = Color.fromRGBO(0, 0, 0, op * .85));
        canvas.drawPicture(pic);
        canvas.restore();
        canvas.restore();
      }
    }

    // arêtes
    final pa = Paint()
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round;
    for (final nd in d.noeuds) {
      if (nd.parent == null || (vis.masque[nd.id] ?? false)) continue;
      final e = L.aret[nd.id]!;
      final bx0 = math.min(math.min(e[0], e[2]), math.min(e[4], e[6])), bx1 = math.max(math.max(e[0], e[2]), math.max(e[4], e[6]));
      final by0 = math.min(math.min(e[1], e[3]), math.min(e[5], e[7])), by1 = math.max(math.max(e[1], e[3]), math.max(e[5], e[7]));
      if (bx1 < vue.left || bx0 > vue.right || by1 < vue.top || by0 > vue.bottom) continue;
      final surChemin = chem.contains(nd.id);
      var a = loin ? .5 : .32;
      if (estompe(nd)) a = .1;
      if (c.horsFocus(nd)) a = loin ? .05 : .06;
      if (surChemin) a = 1;
      a = _lisse('a|${nd.id}', a);
      pa
        ..color = menthe.withValues(alpha: a)
        ..strokeWidth = loin ? (surChemin ? 2.6 : 1.4) / k : 3 + math.sqrt(nd.nF) * 3.2;
      canvas.drawPath(
        Path()
          ..moveTo(e[0], e[1])
          ..cubicTo(e[2], e[3], e[4], e[5], e[6], e[7]),
        pa,
      );
    }

    // cercle des champignons principaux (le même que la disposition de base, qui ne change pas pendant l'arc)
    if (_cercleP != null && c.filtres.secondaires) {
      canvas.drawRawPoints(
        ui.PointMode.points,
        _cercleP!,
        Paint()
          ..strokeWidth = 3.4
          ..strokeCap = StrokeCap.round
          ..color = gris.withValues(alpha: .7),
      );
    }

    // sosies de l'espèce sélectionnée
    if (sel != null && sel.sp != null) _sosies(canvas, c, sel);

    // ---- espèces ----
    final visibles = <Noeud>[], niveaux = <int>[], alphas = <double>[];
    for (final nd in d.feuilles) {
      if (vis.masque[nd.id] ?? false) continue;
      final p = L.pos[nd.id]!;
      final dansArc = arc != null && nd.parent == arc;
      if (dehors(p.x, p.y, (dansArc ? 520 : 260) * p.s)) continue;
      visibles.add(nd);
      niveaux.add(niveauF(p.s * k));
      alphas.add(alphaNoeud(nd));
    }
    void parGroupe(void Function(int i) f) {
      final groupes = <double, List<int>>{};
      for (var i = 0; i < visibles.length; i++) {
        groupes.putIfAbsent(alphas[i], () => []).add(i);
      }
      for (final g in groupes.entries) {
        if (g.key < 1) canvas.saveLayer(null, Paint()..color = Color.fromRGBO(0, 0, 0, g.key));
        g.value.forEach(f);
        if (g.key < 1) canvas.restore();
      }
    }

    final atlas = c.photos.atlas;
    parGroupe((i) {
      final nd = visibles[i], p = L.pos[nd.id]!, n = niveaux[i], st = nd.sp!.statut;
      final dansArc = arc != null && nd.parent == arc;
      final o = Offset(p.x, p.y);
      // en arc : photo grossie comme le nom ; ailleurs : elle occupe la place libre autour d'elle
      final ps = p.s * (dansArc ? c.echelleArcPhoto(p.s * k) : (n == 0 ? 1.0 : c.facteurFeuille(nd)));
      if (sel == nd) {
        canvas.drawCircle(
          o,
          48 * ps,
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = 18 * ps
            ..color = ambre.withValues(alpha: .45),
        );
      }
      // de près, en attendant la photo : fond sombre teinté plutôt qu'un aplat de couleur vive
      final couleur = n == 0 && dansArc
          ? creux
          : n <= 1 && 48 * ps * k <= 46
          ? st.couleur
          : st.clair;
      canvas.drawCircle(o, (n == 0 && !dansArc ? 72 : 48) * ps, Paint()..color = couleur);
      if (n == 0 && !dansArc) return;
      // photo : grande de près, sinon l'atlas (un seul appel par groupe)
      if (48 * ps * k > 46) {
        final g = c.photos.grande(nd.sp!.id);
        if (g != null) {
          canvas.drawImageRect(
            g,
            const Rect.fromLTWH(0, 0, 240, 240),
            Rect.fromCircle(center: o, radius: 48 * ps),
            Paint()..filterQuality = FilterQuality.medium,
          );
          return;
        }
      }
      final r = c.photos.cases[nd.sp!.id];
      if (atlas != null && r != null) {
        canvas.drawImageRect(atlas, r, Rect.fromCircle(center: o, radius: 48 * ps), Paint()..filterQuality = FilterQuality.medium);
      }
    });
    parGroupe((i) {
      final nd = visibles[i], p = L.pos[nd.id]!, n = niveaux[i], sp = nd.sp!;
      final dansArc = arc != null && nd.parent == arc;
      canvas.save();
      canvas.translate(p.x, p.y);
      canvas.scale(p.s * (dansArc ? c.echelleArcPhoto(p.s * k) : (n == 0 ? 1.0 : c.facteurFeuille(nd))));
      if (n > 0 || dansArc) {
        canvas.drawPath(
          _anneaux[sp.statutId]!,
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = sel == nd ? 9 : 5
            ..color = sp.statut.couleur,
        );
        if (sp.statutId == 'mortel') {
          final u = c.pulsation(nd);
          canvas.drawCircle(
            Offset.zero,
            55 + 16 * u,
            Paint()
              ..style = PaintingStyle.stroke
              ..strokeWidth = 2.5 + 3 * u
              ..color = sp.statut.couleur.withValues(alpha: 1 - 0.45 * u),
          );
        }
        canvas.drawPicture(_pics.putIfAbsent('b|${sp.statutId}|${sp.precaution}', () => _enregistrer((cv) => _badges(cv, sp))));
      }
      if (c.filtres.carnetVisible && c.carnet.trouve(sp.id)) _marqueCarnet(canvas, p.s * k);
      canvas.restore();
    });

    // ---- réponse qui suit la branche pendant le trajet : dessinée avant les questions, elle passe derrière elles ----
    final g = c.glisse;
    if (g != null && g.nd.parent != null) {
      final q = bezier(g.e, g.u);
      canvas.save();
      canvas.translate(q[0], q[1]);
      canvas.scale(1 / k); // taille fixe à l'écran
      _volante(canvas, Offset.zero, g.nd);
      canvas.restore();
    }

    // ---- questions (au-dessus des photos) ----
    final pPast = Paint()..color = nuit;
    final pPastB = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 3
      ..color = menthe;
    for (final nd in d.noeuds) {
      if (nd.sp != null || !c.estAffiche(nd)) continue;
      final p = L.pos[nd.id]!;
      if (dehors(p.x, p.y, 220 * p.s)) continue;
      final n = niveauQ(p.s * k), a = alphaNoeud(nd);
      canvas.save();
      canvas.translate(p.x, p.y);
      canvas.scale(p.s);
      if (a < 1) canvas.saveLayer(null, Paint()..color = Color.fromRGBO(0, 0, 0, a));
      canvas.drawCircle(Offset.zero, 11, pPast);
      canvas.drawCircle(Offset.zero, 11, pPastB);
      if (n > 0) {
        final anc = c.ancetreFocus(nd);
        if (anc) canvas.saveLayer(null, Paint()..color = const Color.fromRGBO(0, 0, 0, .22));
        _dessinerTexte(canvas, 'q|${nd.id}', () => _carteQ, nd, p.s * k);
        final b = boites[nd.id]!, r = Rect.fromLTRB(b.left + 4, b.top + 4, b.right - 20, b.bottom - 8);
        final selQ = sel == nd, surChemin = chem.contains(nd.id);
        canvas.drawRect(
          r,
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = selQ
                ? 3
                : surChemin
                ? 2.4
                : 1.6
            ..color = selQ ? ambre : menthe.withValues(alpha: surChemin ? 1 : .55),
        );
        // bouton « ? » (il gigote si l'on reste bloqué sur la question)
        final (rot, ech) = c.gigote(nd);
        canvas.save();
        canvas.translate(r.right, 0);
        if (rot != 0 || ech != 1) {
          canvas.rotate(rot);
          canvas.scale(ech);
        }
        canvas.drawCircle(Offset.zero, 16, Paint()..color = menthe);
        canvas.drawPicture(_pics.putIfAbsent('?', () => _enregistrer((cv) => _texte(cv, '?', 0, 6, styleCarte(mono, 17, nuit, poids: FontWeight.w600)))));
        canvas.restore();
        if (anc) canvas.restore();
      }
      if (a < 1) canvas.restore();
      canvas.restore();
    }

    // ---- réponses de la question en cours ----
    for (final r in c.repsPlacees) {
      if (r.alpha <= 0) continue;
      if (r.lx != null) {
        // trait fin qui relie la réponse au bout de sa branche
        final coul = (r.chemin ? ambre : menthe).withValues(alpha: .8 * r.alpha);
        canvas.drawLine(Offset(r.x, r.y), Offset(r.lx!, r.ly!), Paint()
          ..color = coul
          ..strokeWidth = 1.6 * r.s
          ..strokeCap = StrokeCap.round);
        canvas.drawCircle(Offset(r.lx!, r.ly!), 3.2 * r.s, Paint()..color = coul);
      }
      canvas.save();
      canvas.translate(r.x, r.y);
      canvas.scale(r.s);
      final pic = _pics.putIfAbsent('rep|${r.nd.id}|${r.chemin}', () => _enregistrer((cv) => _bourgeon(cv, r.nd, r.chemin)));
      if (r.alpha < 1) {
        canvas.saveLayer(null, Paint()..color = Color.fromRGBO(0, 0, 0, r.alpha));
        canvas.drawPicture(pic);
        canvas.restore();
      } else {
        canvas.drawPicture(pic);
      }
      canvas.restore();
    }

    // ---- noms et critères des espèces (tout en haut) ----
    parGroupe((i) {
      final nd = visibles[i], n = niveaux[i], p = L.pos[nd.id]!;
      final dansArc = arc != null && nd.parent == arc;
      if (n < 2 && !dansArc) return;
      canvas.save();
      canvas.translate(p.x, p.y);
      canvas.scale(p.s);
      if (dansArc) {
        final mode = c.modeArc(nd), sc = c.echelleArc(p.s * k);
        canvas.scale(sc);
        _dessinerTexte(
          canvas,
          'a|${nd.id}|$mode',
          () =>
              (cv, x) => _etiquetteArc(cv, x, mode),
          nd,
          p.s * k * sc,
        );
      } else {
        final mode = _modeDepuisAngle(p.d);
        // le nom s'écarte d'autant que la photo a grossi
        final ec = 48 * (c.facteurFeuille(nd) - 1);
        if (ec > 0) {
          canvas.translate(
            mode == 'droite'
                ? ec
                : mode == 'gauche'
                ? -ec
                : 0,
            mode == 'bas'
                ? ec
                : mode == 'haut'
                ? -ec
                : 0,
          );
        }
        _dessinerTexte(
          canvas,
          'e|${nd.id}|$mode|$n',
          () =>
              (cv, x) => _etiquette(cv, x, mode, n),
          nd,
          p.s * k,
        );
      }
      canvas.restore();
    });
    canvas.restore();

    // ---- en coordonnées écran : titre du cercle ----
    if (arc == null && c.filtres.secondaires) _titreCercle(canvas, size, c);
  }

  String _modeDepuisAngle(double a) {
    final c = math.cos(a), s = math.sin(a);
    if (c > 0.6) return 'droite';
    if (c < -0.6) return 'gauche';
    return s > 0 ? 'bas' : 'haut';
  }

  ui.Picture _enregistrer(void Function(Canvas c) f) {
    final rec = ui.PictureRecorder();
    f(Canvas(rec));
    return rec.endRecording();
  }

  /// Opacité affichée d'un élément : rejoint la cible en douceur (fondu des filtres et du focus).
  double _lisse(String id, double cible) {
    final a = _alpha[id];
    if (a == null || _reduit || (a - cible).abs() < .03) {
      _alpha[id] = cible;
      return cible;
    }
    final na = a + (cible - a) * math.min(1.0, _dt / 110);
    _alpha[id] = na;
    enTransition = true;
    return (na * 20).round() / 20; // par paliers : peu de calques différents
  }

  /// Bloc de texte (carte de question, étiquette d'espèce) enregistré une fois. À l'arrêt : dessiné en
  /// vectoriel (net à toute taille). Pendant un mouvement, s'il est grand à l'écran : image préparée
  /// à la bonne résolution (une par palier ×2), bien moins coûteuse que du texte qui change de taille à chaque image.
  void _dessinerTexte(Canvas canvas, String cle, void Function(Canvas, Noeud) Function() f, Noeud nd, double echelle) {
    final pic = _pics.putIfAbsent(cle, () {
      _bornesEnr = null;
      final p = _enregistrer((cv) => f()(cv, nd));
      if (_bornesEnr != null) _bornes[cle] = _bornesEnr!;
      return p;
    });
    final b = cle.startsWith('q|') ? boites[nd.id]! : _bornes[cle];
    if (!_bouge || b == null || echelle * _dpr < 3 || b.width < 1 || b.height < 1) {
      canvas.drawPicture(pic);
      return;
    }
    final palier = math.pow(2, (math.log(echelle * _dpr) / math.ln2).ceil()).toDouble();
    final res = math.min(palier, 2048 / math.max(b.width, b.height));
    final cr = '$cle@${res.toStringAsFixed(2)}';
    var img = _rasters[cr];
    if (img == null) {
      if (_rasters.length > 80) {
        final k = _rasters.keys.first;
        _rasters.remove(k)!.dispose();
      }
      final rec = ui.PictureRecorder();
      Canvas(rec)
        ..scale(res)
        ..translate(-b.left, -b.top)
        ..drawPicture(pic);
      final pr = rec.endRecording();
      img = pr.toImageSync((b.width * res).ceil(), (b.height * res).ceil());
      pr.dispose();
      _rasters[cr] = img;
    }
    canvas.drawImageRect(img, Rect.fromLTWH(0, 0, img.width.toDouble(), img.height.toDouble()), b, Paint()..filterQuality = FilterQuality.medium);
  }

  // ======================= Éléments =======================
  void _sosies(Canvas canvas, CarteControleur c, Noeud sel) {
    final id = sel.sp!.id, L = c.courant, P = L.pos[sel.id]!;
    final liste = d.paires.where((p) => (p.a == id || p.b == id) && (c.vis.visible['sp:${p.a}'] ?? true) && (c.vis.visible['sp:${p.b}'] ?? true)).toList();
    if (liste.isEmpty) return;
    double rMax = 0;
    for (final p in liste) {
      final s = L.sos[p.cle]!;
      rMax = math.max(rMax, math.max((Offset(s[0], s[1]) - Offset(P.x, P.y)).distance, (Offset(s[4], s[5]) - Offset(P.x, P.y)).distance));
    }
    final masque = c.masqueSosies(id, rMax);
    if (masque != null && masque <= 0) return;
    canvas.save();
    if (masque != null) canvas.clipPath(cercle(P.x, P.y, masque));
    for (final p in liste) {
      final s = L.sos[p.cle]!;
      final grave = d.esp[p.a]!.statutId == 'mortel' || d.esp[p.b]!.statutId == 'mortel';
      // trajet presque direct vers le sosie : légère courbe tournée vers l'extérieur de la carte
      final ax = s[0], ay = s[1], bx = s[4], by = s[5];
      final mx = (ax + bx) / 2, my = (ay + by) / 2, dx = bx - ax, dy = by - ay;
      final lg = math.sqrt(dx * dx + dy * dy);
      var nx = lg == 0 ? 0.0 : -dy / lg, ny = lg == 0 ? 0.0 : dx / lg;
      if (nx * mx + ny * my < 0) {
        nx = -nx;
        ny = -ny;
      }
      final chemin = Path()
        ..moveTo(ax, ay)
        ..quadraticBezierTo(mx + nx * lg * .16, my + ny * lg * .16, bx, by);
      canvas.drawPath(
        pointilles(chemin, const [14, 12], decalage: c.calme ? 0 : -c.maintenant * .026),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = 4.5
          ..strokeCap = StrokeCap.round
          ..color = (grave ? vermillon : const Color(0xFFFF9F1C)).withValues(alpha: .95),
      );
    }
    canvas.restore();
  }

  /// Cercle pointillé jaune des espèces du carnet : garde au moins 6 px de rayon à l'écran.
  void _marqueCarnet(Canvas c, double px) {
    final petit = px * 63 < 6;
    final r = petit ? 6 / px : 63.0, w = petit ? 1.6 / px : 3.0, t = petit ? 2.4 / px : 3.0, v = petit ? 2.4 / px : 5.0;
    c.drawPath(
      pointilles(cercle(0, 0, r), [t, v]),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = w
        ..color = ambre,
    );
    if (petit) return;
    c.save();
    c.translate(-40, 38);
    c.drawCircle(Offset.zero, 12, Paint()..color = nuit);
    c.drawCircle(
      Offset.zero,
      12,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 2
        ..color = ambre,
    );
    c.drawPath(_etoile, Paint()..color = ambre);
    c.restore();
  }

  void _badges(Canvas c, Espece sp) {
    final st = sp.statut;
    c.save();
    c.translate(34, -34);
    c.scale(1.25);
    c.translate(-12, -12);
    c.drawCircle(const Offset(12, 12), 13, Paint()..color = nuit);
    c.drawCircle(const Offset(12, 12), 11, Paint()..color = st.couleur);
    _icone(c, sp.statutId);
    c.restore();
    if (sp.precaution) {
      c.save();
      c.translate(-34, -34);
      peindrePrecaution(c, 11);
      c.restore();
    }
  }

  void _icone(Canvas c, String statut) => peindreGlyphe(c, iconeDe(statut), nuit, statuts[statut]!.couleur);

  // ---------- textes ----------
  ui.Paragraph _para(String s, ui.TextStyle st) {
    final b = ui.ParagraphBuilder(ui.ParagraphStyle(maxLines: 1))
      ..pushStyle(st)
      ..addText(s);
    return b.build()..layout(const ui.ParagraphConstraints(width: double.infinity));
  }

  /// Texte posé comme en SVG : (x, y) = ligne de base ; ancre -1 début, 0 milieu, 1 fin.
  /// Avec [contour] : liseré sombre sous le texte (paint-order: stroke).
  void _texte(Canvas c, String s, double x, double y, ui.TextStyle st, {int ancre = 0, ui.TextStyle? contour}) {
    for (final style in [?contour, st]) {
      final p = _para(s, style);
      final w = p.maxIntrinsicWidth;
      final dx = ancre < 0
          ? x
          : ancre == 0
          ? x - w / 2
          : x - w;
      c.drawParagraph(p, Offset(dx, y - p.alphabeticBaseline));
      final r = Rect.fromLTWH(dx - 3, y - p.alphabeticBaseline - 3, w + 6, p.height + 6);
      _bornesEnr = _bornesEnr == null ? r : _bornesEnr!.expandToInclude(r);
    }
  }

  Rect _mesurerCarteQ(Noeud nd) {
    final (w, h) = _tailleCarteQ(nd);
    final hw = w / 2;
    return Rect.fromLTRB(-hw - 4, -h / 2 - 4, hw + 20, h / 2 + 8);
  }

  (double, double) _tailleCarteQ(Noeud nd) {
    final lignes = couper(nd.question, 24);
    final lmax = [...lignes.map((l) => l.length.toDouble()), nd.groupe != null ? nd.groupe!.length * 0.95 : 0.0, 10.0].reduce(math.max);
    final w = (math.max(150, lmax * 10.2 + 44)).roundToDouble();
    final h = 22 + lignes.length * 23 + (nd.groupe != null ? 18 : 0) + 12.0;
    return (w, h);
  }

  /// Carte d'une question, sans son cadre ni son « ? » (dessinés à part : ils changent avec la sélection).
  void _carteQ(Canvas c, Noeud nd) {
    final lignes = couper(nd.question, 24);
    final (w, h) = _tailleCarteQ(nd);
    final hw = w / 2;
    c.drawRect(Rect.fromLTWH(-hw + 4, -h / 2 + 5, w, h), Paint()..color = const Color.fromRGBO(0, 0, 0, .35));
    c.drawRect(Rect.fromLTWH(-hw, -h / 2, w, h), Paint()..color = panneau);
    var y0 = -h / 2 + 27;
    if (nd.groupe != null) {
      _texte(c, nd.groupe!.toUpperCase(), 0, y0 - 4, styleCarte(mono, 11, menthe, poids: FontWeight.w500, esp: .14 * 11));
      y0 += 18;
    }
    for (var i = 0; i < lignes.length; i++) {
      _texte(c, lignes[i], 0, y0 + i * 23, styleCarte(serif, 18.5, texte, italique: true));
    }
    _texte(c, '${nd.nF} ESPÈCE${nd.nF > 1 ? 'S' : ''}', 0, y0 + lignes.length * 23 - 3, styleCarte(mono, 10, gris, poids: FontWeight.w500, esp: .8));
  }

  /// Réponse : numéro posé sur la branche, et texte dans une pastille opaque juste dessous.
  void _bourgeon(Canvas c, Noeud nd, bool chemin) {
    final lg = lignesRep(nd);
    final num = nd.parent!.enfants.indexOf(nd) + 1;
    final coul = chemin ? ambre : menthe;
    final poids = chemin ? FontWeight.w600 : FontWeight.w500;
    final st = styleCarte(mono, 13, chemin ? ambre : texte, poids: poids);
    final lw = lg.map((l) => _para(l, st).maxIntrinsicWidth).fold(0.0, math.max);
    final pastille = RRect.fromRectAndRadius(Rect.fromLTRB(-lw / 2 - 9, 15, lw / 2 + 9, 36 + (lg.length - 1) * 14.5), const Radius.circular(10));
    c.drawRRect(pastille.shift(const Offset(0, 2)), Paint()..color = const Color(0x59000000));
    c.drawRRect(pastille, Paint()..color = panneau.withAlpha(0xF2));
    c.drawRRect(
      pastille,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1
        ..color = chemin ? ambre.withAlpha(0xB3) : ligne2,
    );
    c.drawCircle(Offset.zero, 12, Paint()..color = coul);
    c.drawCircle(
      Offset.zero,
      12,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 3
        ..color = nuit,
    );
    _texte(c, '$num', 0, 4.5, styleCarte(mono, 13, nuit, poids: FontWeight.w600));
    for (var i = 0; i < lg.length; i++) {
      _texte(c, lg[i], 0, 30 + i * 14.5, st);
    }
  }

  /// Réponse qui suit la branche pendant le trajet (en pixels écran).
  void _volante(Canvas c, Offset e, Noeud nd) {
    final num = nd.parent!.enfants.indexOf(nd) + 1;
    c.drawCircle(e, 14, Paint()..color = nuit);
    c.drawCircle(e, 11, Paint()..color = ambre);
    _texte(c, '$num', e.dx, e.dy + 4, styleCarte(mono, 11.5, nuit, poids: FontWeight.w700));
    final lignes = couper(nd.court ?? '', 20);
    for (var i = 0; i < lignes.length; i++) {
      _texte(
        c,
        lignes[i],
        e.dx,
        e.dy + 30 + i * 14.4,
        styleCarte(mono, 11.5, ambre, poids: FontWeight.w600),
        contour: styleCarte(mono, 11.5, nuit, poids: FontWeight.w600, contour: 4),
      );
    }
  }

  /// « CHAMPIGNONS PRINCIPAUX » le long du cercle pointillé, à l'endroit le plus proche du centre de l'écran.
  void _titreCercle(Canvas canvas, Size size, CarteControleur c) {
    final rc = _rc, cam = c.cam, k = cam.k;
    if (rc == 0 || rc * k < 120) {
      _titreA = null;
      return;
    }
    const fsPx = 15.0;
    final fs = fsPx / k;
    final vx0 = -cam.x / k, vy0 = -cam.y / k, vx1 = vx0 + size.width / k, vy1 = vy0 + size.height / k;
    final cx = (vx0 + vx1) / 2, cy = (vy0 + vy1) / 2, m = 3 * fs;
    double? meilleur, dmin;
    var nVis = 0;
    const N = 180;
    for (var i = 0; i < N; i++) {
      final a = -math.pi + i * 2 * math.pi / N, x = math.cos(a) * rc, y = math.sin(a) * rc;
      if (x < vx0 + m || x > vx1 - m || y < vy0 + m || y > vy1 - m) continue;
      nVis++;
      final dd = (x - cx) * (x - cx) + (y - cy) * (y - cy);
      if (dmin == null || dd < dmin) {
        dmin = dd;
        meilleur = a;
      }
    }
    if (meilleur == null) {
      _titreA = null;
      return;
    }
    final cible = nVis > N * 0.9 ? -math.pi / 2 : meilleur;
    if (_titreA == null) {
      _titreA = cible;
    } else {
      final dA = math.atan2(math.sin(cible - _titreA!), math.cos(cible - _titreA!));
      _titreA = dA.abs() > 0.0015 ? _titreA! + dA * 0.25 : cible;
    }
    final a0 = _titreA!, bas = math.sin(a0) > 0.05;
    final rt = (bas ? rc - fs * 0.45 : rc - fs * 1.05) * k; // en pixels
    final txt = app.titreCarte;
    final st = styleCarte(mono, fsPx, gris, poids: FontWeight.w500);
    final lettres = [for (final ch in txt.split('')) _pics.putIfAbsent('t|$ch', () => _enregistrer((cv) => _texte(cv, ch, 0, 0, st)))];
    final largeurs = [for (final ch in txt.split('')) _para(ch, st).maxIntrinsicWidth + .3 * fsPx];
    final total = largeurs.fold(0.0, (a, b) => a + b);
    final centre = cam.versEcran(0, 0);
    // en haut : texte lu dans le sens horaire ; en bas : anti-horaire (jamais à l'envers)
    final dir = bas ? -1.0 : 1.0;
    var s = -total / 2;
    canvas.save();
    for (var i = 0; i < lettres.length; i++) {
      final milieu = s + largeurs[i] / 2;
      final a = a0 + dir * milieu / rt;
      final p = centre + Offset(math.cos(a), math.sin(a)) * rt;
      canvas.save();
      canvas.translate(p.dx, p.dy);
      canvas.rotate(a + dir * math.pi / 2);
      canvas.translate(0, bas ? -fsPx * 0.1 : fsPx * 0.8);
      canvas.drawPicture(lettres[i]);
      canvas.restore();
      s += largeurs[i];
    }
    canvas.restore();
  }

  void _etiquette(Canvas c, Noeud nd, String mode, int n) {
    final sp = nd.sp!, st = sp.statut;
    final lat = mode == 'droite' || mode == 'gauche';
    final lignes = <_Ligne>[];
    for (final l in couper(sp.nom, lat ? 22 : 15)) {
      lignes.add(_Ligne(2, l, 19, styleCarte(serif, 16, texte, italique: true), styleCarte(serif, 16, nuit, italique: true, contour: 5)));
    }
    for (final l in couper(sp.latin, lat ? 28 : 19)) {
      lignes.add(_Ligne(3, l, 14, styleCarte(mono, 10.5, gris), styleCarte(mono, 10.5, nuit, contour: 4)));
    }
    lignes.add(
      _Ligne(
        3,
        st.label.toUpperCase() + (sp.precaution ? ' · PRÉCAUTION' : ''),
        13,
        styleCarte(mono, 9, st.couleur, poids: FontWeight.w600, esp: 1.08),
        styleCarte(mono, 9, nuit, poids: FontWeight.w600, esp: 1.08, contour: 4),
      ),
    );
    final hTete = lignes.fold(0.0, (a, l) => a + l.h);
    for (final l in couper('▸ ${nd.court}', lat ? 30 : 22).take(4)) {
      lignes.add(
        _Ligne(3, l, 13, styleCarte(mono, 10, menthe, poids: FontWeight.w500), styleCarte(mono, 10, nuit, poids: FontWeight.w500, contour: 4), crit: true),
      );
    }
    for (final cr in sp.criteres.take(3)) {
      for (final l in couper('• $cr', lat ? 30 : 22).take(2)) {
        lignes.add(_Ligne(4, l, 12.5, styleCarte(mono, 10, gris3), styleCarte(mono, 10, nuit, contour: 4), crit: true));
      }
    }
    var x = 0.0, y = 72.0, ancre = 0;
    var ordre = lignes;
    if (mode == 'droite') {
      x = 62;
      ancre = -1;
      y = -hTete / 2 + 12;
    } else if (mode == 'gauche') {
      x = -62;
      ancre = 1;
      y = -hTete / 2 + 12;
    } else if (mode == 'haut') {
      final tete = lignes.where((l) => !l.crit).toList(), crit = lignes.where((l) => l.crit).toList();
      final hc = crit.fold(0.0, (a, l) => a + l.h);
      if (crit.isNotEmpty) crit.last.h += 8;
      ordre = [...crit, ...tete];
      y = -64 - hTete - hc + 6;
    }
    for (final l in ordre) {
      if (l.niveau <= n) _texte(c, l.t, x, y, l.style, ancre: ancre, contour: l.contour);
      y += l.h;
    }
  }

  /// Espèce en arc : le nom, puis la réponse juste dessous (sous le rond, ou à côté).
  void _etiquetteArc(Canvas c, Noeud nd, String mode) {
    final sp = nd.sp!;
    final cote = mode == 'arc-d'
        ? 1
        : mode == 'arc-g'
        ? -1
        : 0;
    final nomL = couper(sp.nom, 16), repL = couper('${nd.parent!.enfants.indexOf(nd) + 1} · ${nd.court}', 24).take(4).toList();
    final xa = cote * 64.0,
        ancre = cote > 0
            ? -1
            : cote < 0
            ? 1
            : 0;
    var ya = cote != 0 ? -(nomL.length * 19 + repL.length * 14) / 2 + 14 : 74.0;
    for (final l in nomL) {
      _texte(c, l, xa, ya, styleCarte(serif, 16, texte, italique: true), ancre: ancre, contour: styleCarte(serif, 16, nuit, italique: true, contour: 5));
      ya += 19;
    }
    ya -= 3;
    for (final l in repL) {
      _texte(
        c,
        l,
        xa,
        ya,
        styleCarte(mono, 12.5, ambre, poids: FontWeight.w500),
        ancre: ancre,
        contour: styleCarte(mono, 12.5, nuit, poids: FontWeight.w500, contour: 4),
      );
      ya += 14;
    }
  }
}

class _Ligne {
  final int niveau;
  final String t;
  double h;
  final ui.TextStyle style, contour;
  final bool crit;
  _Ligne(this.niveau, this.t, this.h, this.style, this.contour, {this.crit = false});
}
