// La carte : caméra, gestes (glisser, pincer, élan, double tape, molette), vols animés et dessin.
// Le dessin reprend celui du site (src/carte.css, dessinerFeuille, dessinerQuestion, placerEtiquette)
// avec les mêmes niveaux de détail selon le zoom. Tout est dessiné directement par la carte graphique :
// seuls les éléments à l'écran sont tracés, les photos visibles en un seul appel (atlas).
import 'dart:math' as math;
import 'dart:typed_data';
import 'dart:ui' as ui;

import 'package:flutter/gestures.dart';
import 'package:material_ui/material_ui.dart';
import 'package:flutter/scheduler.dart';

import 'chemin_svg.dart';
import 'disposition.dart';
import 'modele.dart';
import 'photos.dart';

const fond = Color(0xFF0C120F), menthe = Color(0xFF8DF5C0), ambre = Color(0xFFFFB547), texte = Color(0xFFE6EEE8), gris = Color(0xFF8FA39A);
const kMin = 0.008, kMax = 12.0;

class Camera {
  double x, y, k;
  Camera(this.x, this.y, this.k);
  Offset versMonde(Offset e) => Offset((e.dx - x) / k, (e.dy - y) / k);
}

class CarteControleur extends ChangeNotifier {
  final Donnees d;
  final Dispositions dispos;
  late Disposition L;
  final cam = Camera(0, 0, 0.1);
  Size taille = Size.zero;
  late final Photos photos;
  final Dessin dessin;
  void Function(Noeud nd)? surEspece;
  Ticker? _ticker;
  bool _cadre = false;

  CarteControleur(this.d, String dispo, TickerProvider vsync) : dispos = Dispositions(d), dessin = Dessin(d) {
    L = dispos.get(dispo);
    dessin.preparer(L);
    photos = Photos(notifyListeners);
    _ticker = vsync.createTicker(_pas);
    photos.charger(d.feuilles.map((f) => f.sp!.id).where((id) => d.photos.containsKey(id)));
  }

  @override
  void dispose() {
    _ticker?.dispose();
    super.dispose();
  }

  void changerDisposition(String nom) {
    L = dispos.get(nom);
    dessin.preparer(L);
    recentrer();
  }

  /// Taille de la carte : tant qu'on n'a pas touché la carte, elle reste cadrée en entier
  /// (la fenêtre peut changer de taille pendant le démarrage) ; ensuite le centre est conservé.
  void dimensionner(Size s) {
    if (s == taille || s.isEmpty) return;
    final ancienne = taille;
    taille = s;
    if (!_cadre) {
      final c = camPour(L.bornes, 0.02);
      cam
        ..x = c.x
        ..y = c.y
        ..k = c.k;
    } else {
      cam
        ..x += (s.width - ancienne.width) / 2
        ..y += (s.height - ancienne.height) / 2;
    }
  }

  Camera camPour(Bornes b, [double marge = 0.06]) {
    final T = taille;
    var k = math.min(T.width / (b.w * (1 + marge * 2)), T.height / (b.h * (1 + marge * 2)));
    k = k.clamp(kMin, kMax);
    return Camera(T.width / 2 - (b.x + b.w / 2) * k, T.height / 2 - (b.y + b.h / 2) * k, k);
  }

  void recentrer() => volerVers(camPour(L.bornes, 0.02));

  // ---------- gestes ----------
  Camera? _cam0;
  Offset _focal0 = Offset.zero;
  void debutGeste(Offset focal) {
    _cadre = true;
    arreter();
    _cam0 = Camera(cam.x, cam.y, cam.k);
    _focal0 = focal;
  }

  void geste(Offset focal, double echelle) {
    final c0 = _cam0;
    if (c0 == null) return;
    final k = (c0.k * echelle).clamp(kMin, kMax);
    final w = c0.versMonde(_focal0);
    cam
      ..k = k
      ..x = focal.dx - w.dx * k
      ..y = focal.dy - w.dy * k;
    notifyListeners();
  }

  void finGeste(Offset vitesse) {
    _cam0 = null;
    if (vitesse.distance > 120) {
      _elan = vitesse / 1000; // px par ms
      _demarrer();
    }
  }

  void zoomerEn(Offset p, double f) {
    arreter();
    final k2 = (cam.k * f).clamp(kMin, kMax), r = k2 / cam.k;
    cam
      ..x = p.dx - (p.dx - cam.x) * r
      ..y = p.dy - (p.dy - cam.y) * r
      ..k = k2;
    notifyListeners();
  }

  void zoomerEnAnime(Offset p, double f) {
    final k2 = (cam.k * f).clamp(kMin, kMax), r = k2 / cam.k;
    volerVers(Camera(p.dx - (p.dx - cam.x) * r, p.dy - (p.dy - cam.y) * r, k2), 450);
  }

  DateTime _derniereTape = DateTime(0);
  void tape(Offset e) {
    final nd = toucher(e);
    final maintenant = DateTime.now();
    if (nd != null) {
      if (nd.sp != null) {
        volerVers(camPourNoeud(nd, feuilleSeule: true));
        surEspece?.call(nd);
      } else {
        volerVers(camPourNoeud(nd));
      }
    } else if (maintenant.difference(_derniereTape).inMilliseconds < 320) {
      zoomerEnAnime(e, 2.2);
    }
    _derniereTape = maintenant;
  }

  /// Nœud sous le doigt (espèce : son rond ; question : sa carte ou sa pastille).
  Noeud? toucher(Offset e) {
    final w = cam.versMonde(e);
    Noeud? meilleur;
    var dmin = double.infinity;
    for (final nd in d.noeuds) {
      final p = L.pos[nd.id]!;
      final px = p.s * cam.k;
      double rayon;
      if (nd.sp != null) {
        rayon = (px * 48 < 5 ? 72 : 60) * p.s;
      } else {
        final b = dessin.boites[nd.id]!;
        if (dessin.niveauQ(px) > 0 &&
            (w.dx - p.x) / p.s >= b.left &&
            (w.dx - p.x) / p.s <= b.right &&
            (w.dy - p.y) / p.s >= b.top &&
            (w.dy - p.y) / p.s <= b.bottom) {
          return nd;
        }
        rayon = 16 * p.s;
      }
      rayon = math.max(rayon, 22 / cam.k); // cible tactile d'au moins ~44 px
      final dd = (Offset(p.x, p.y) - w).distance;
      if (dd < rayon && dd < dmin) {
        dmin = dd;
        meilleur = nd;
      }
    }
    return meilleur;
  }

  Camera camPourNoeud(Noeud nd, {bool feuilleSeule = false}) {
    var x0 = double.infinity, y0 = double.infinity, x1 = -double.infinity, y1 = -double.infinity;
    void ajoute(Noeud n) {
      final p = L.pos[n.id]!, m = (n.sp != null ? 120 : 140) * p.s;
      x0 = math.min(x0, p.x - m);
      y0 = math.min(y0, p.y - m);
      x1 = math.max(x1, p.x + m);
      y1 = math.max(y1, p.y + m * (n.sp != null ? 1.25 : 1));
    }

    void parcours(Noeud n) {
      ajoute(n);
      if (!feuilleSeule) n.enfants.forEach(parcours);
    }

    parcours(nd);
    if (feuilleSeule) {
      final p = L.pos[nd.id]!;
      x0 = p.x - 260 * p.s;
      x1 = p.x + 260 * p.s;
      y0 = p.y - 200 * p.s;
      y1 = p.y + 320 * p.s;
    }
    return camPour(Bornes(x0, y0, x1 - x0, y1 - y0), 0.04);
  }

  // ---------- animations (vol de van Wijk & Nuij, élan) ----------
  List<double> Function(double)? _interp;
  double _duree = 0;
  Duration _t0 = Duration.zero;
  bool _t0Pose = false;
  Offset? _elan;
  Duration _prec = Duration.zero;

  void arreter() {
    _interp = null;
    _elan = null;
    _ticker?.stop();
  }

  void _demarrer() {
    _ticker?.stop();
    _t0Pose = false;
    _ticker?.start();
  }

  void volerVers(Camera cible, [double dureeMax = 1600]) {
    _cadre = true;
    arreter();
    final T = taille;
    final p0 = [(T.width / 2 - cam.x) / cam.k, (T.height / 2 - cam.y) / cam.k, T.width / cam.k];
    final p1 = [(T.width / 2 - cible.x) / cible.k, (T.height / 2 - cible.y) / cible.k, T.width / cible.k];
    const rho = math.sqrt2, rho2 = 2.0, rho4 = 4.0;
    final ux0 = p0[0], uy0 = p0[1], w0 = p0[2], ux1 = p1[0], uy1 = p1[1], w1 = p1[2];
    final dx = ux1 - ux0, dy = uy1 - uy0, d2 = dx * dx + dy * dy;
    double S;
    if (d2 < 1e-12) {
      S = math.log(w1 / w0) / rho;
      _interp = (t) => [ux0 + t * dx, uy0 + t * dy, w0 * math.exp(rho * t * S)];
    } else {
      final d1 = math.sqrt(d2);
      final b0 = (w1 * w1 - w0 * w0 + rho4 * d2) / (2 * w0 * rho2 * d1), b1 = (w1 * w1 - w0 * w0 - rho4 * d2) / (2 * w1 * rho2 * d1);
      final r0 = math.log(math.sqrt(b0 * b0 + 1) - b0), r1 = math.log(math.sqrt(b1 * b1 + 1) - b1);
      S = (r1 - r0) / rho;
      double cosh(double v) => (math.exp(v) + math.exp(-v)) / 2;
      double sinh(double v) => (math.exp(v) - math.exp(-v)) / 2;
      double tanh(double v) => sinh(v) / cosh(v);
      _interp = (t) {
        final s = t * S, c0 = cosh(r0), uu = w0 / (rho2 * d1) * (c0 * tanh(rho * s + r0) - sinh(r0));
        return [ux0 + uu * dx, uy0 + uu * dy, w0 * c0 / cosh(rho * s + r0)];
      };
    }
    _duree = math.max(350, math.min(dureeMax, S.abs() * 650));
    if (!_duree.isFinite) _duree = 500;
    _demarrer();
  }

  void _pas(Duration t) {
    if (!_t0Pose) {
      _t0 = t;
      _prec = t;
      _t0Pose = true;
    }
    final interp = _interp;
    if (interp != null) {
      final u = math.min(1.0, (t - _t0).inMicroseconds / 1000 / _duree);
      final e = u < .5 ? 2 * u * u : 1 - math.pow(-2 * u + 2, 2) / 2;
      final v = interp(e.toDouble()), k = taille.width / v[2];
      cam
        ..k = k
        ..x = taille.width / 2 - v[0] * k
        ..y = taille.height / 2 - v[1] * k;
      if (u >= 1) arreter();
      notifyListeners();
      return;
    }
    final el = _elan;
    if (el != null) {
      final dt = math.min(40.0, (t - _prec).inMicroseconds / 1000);
      _prec = t;
      final v = el * math.pow(0.995, dt).toDouble();
      cam
        ..x += v.dx * dt
        ..y += v.dy * dt;
      _elan = v;
      if (v.distance < 0.02) arreter();
      notifyListeners();
    }
  }
}

/// Widget de la carte : gestes + peintre.
class Carte extends StatelessWidget {
  final CarteControleur c;
  const Carte(this.c, {super.key});

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, cons) {
        c.dimensionner(cons.biggest);
        return Listener(
          onPointerSignal: (e) {
            if (e is PointerScrollEvent) c.zoomerEn(e.localPosition, math.exp(-e.scrollDelta.dy * 0.0022));
          },
          child: GestureDetector(
            behavior: HitTestBehavior.opaque,
            onScaleStart: (e) => c.debutGeste(e.localFocalPoint),
            onScaleUpdate: (e) => c.geste(e.localFocalPoint, e.scale),
            onScaleEnd: (e) => c.finGeste(e.pointerCount == 0 ? e.velocity.pixelsPerSecond : Offset.zero),
            onTapUp: (e) => c.tape(e.localPosition),
            child: RepaintBoundary(
              child: CustomPaint(painter: Peintre(c), size: Size.infinite),
            ),
          ),
        );
      },
    );
  }
}

class Peintre extends CustomPainter {
  final CarteControleur c;
  Peintre(this.c) : super(repaint: c);
  @override
  void paint(Canvas canvas, Size size) => c.dessin.dessiner(canvas, size, c.L, c.cam, c.photos);
  @override
  bool shouldRepaint(covariant Peintre old) => false;
}

// ======================= Dessin =======================

class Dessin {
  final Donnees d;
  Dessin(this.d) {
    for (final nd in d.noeuds) {
      if (nd.sp == null) boites[nd.id] = _mesurerCarteQ(nd);
    }
  }

  final Map<String, Path> _aretes = {};
  final Map<String, double> _largeurs = {};
  Path? _courbes, _maitresses;
  Float32List? _cercleP; // points du cercle pointillé (un point rond tous les 11 unités)
  final Map<String, ui.Picture> _pics = {};
  final Map<String, Rect> boites = {};
  final Map<String, Path> _icones = {for (final e in _iconesSVG.entries) e.key: cheminSVG(e.value)};

  void preparer(Disposition L) {
    _aretes.clear();
    for (final nd in d.noeuds) {
      if (nd.parent == null) continue;
      final e = L.aret[nd.id]!;
      _aretes[nd.id] = Path()
        ..moveTo(e[0], e[1])
        ..cubicTo(e[2], e[3], e[4], e[5], e[6], e[7]);
      _largeurs[nd.id] = 3 + math.sqrt(nd.nF) * 3.2;
    }
    _courbesDeNiveau(L);
    _cercleP = null;
    if (L.rc > 0) {
      final n = (2 * math.pi * L.rc / 11).round(), pts = Float32List(n * 2);
      for (var i = 0; i < n; i++) {
        pts[2 * i] = math.cos(i / n * 2 * math.pi) * L.rc;
        pts[2 * i + 1] = math.sin(i / n * 2 * math.pi) * L.rc;
      }
      _cercleP = pts;
    }
    // les étiquettes dépendent de l'orientation : on les refait
    _pics.removeWhere((k, v) {
      if (k.startsWith('e|')) v.dispose();
      return k.startsWith('e|');
    });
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
    final rm = (L.r2 > 0 ? L.r2 : L.r) * 1.65;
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

  // ---------- passe de dessin ----------
  void dessiner(Canvas canvas, Size size, Disposition L, Camera cam, Photos photos) {
    canvas.drawRect(Offset.zero & size, Paint()..color = fond);
    final k = cam.k, loin = k < 0.08;
    // zone visible en coordonnées monde (avec une petite marge)
    final mg = 40 / k;
    final vue = Rect.fromLTRB(-cam.x / k - mg, -cam.y / k - mg, (size.width - cam.x) / k + mg, (size.height - cam.y) / k + mg);
    canvas.save();
    canvas.translate(cam.x, cam.y);
    canvas.scale(k);

    // courbes de niveau (épaisseur constante à l'écran)
    if (_courbes != null) {
      final pc = Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1.2 / k
        ..color = menthe.withValues(alpha: .06);
      canvas.drawPath(_courbes!, pc);
      canvas.drawPath(_maitresses!, pc..color = menthe.withValues(alpha: .15));
    }

    // régions (noms de groupes)
    for (final e in L.reg.entries) {
      final g = e.value, tpx = g.s * k * 60;
      var op = tpx < 11
          ? 0.0
          : tpx < 16
          ? (tpx - 11) / 5
          : tpx < 48
          ? 1.0
          : tpx < 90
          ? 1 - (tpx - 48) / 42
          : 0.0;
      if (op <= 0) continue;
      if (!vue.inflate(600 * g.s).contains(Offset(g.x, g.y))) continue;
      final nd = d.parId[e.key]!;
      final pic = _pics.putIfAbsent(
        'r|${nd.id}',
        () => _enregistrer((c) => _texte(c, nd.groupe!, 0, 0, _st(_lit, 55.4, menthe, italique: true, esp: .04 * 55.4), ancre: 0)),
      );
      canvas.save();
      canvas.translate(g.x, g.y);
      canvas.scale(g.s);
      canvas.saveLayer(null, Paint()..color = Color.fromRGBO(0, 0, 0, op * .85));
      canvas.drawPicture(pic);
      canvas.restore();
      canvas.restore();
    }

    // arêtes
    final pa = Paint()
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round
      ..color = menthe.withValues(alpha: loin ? .5 : .32);
    for (final nd in d.noeuds) {
      if (nd.parent == null) continue;
      final e = L.aret[nd.id]!;
      final bx0 = math.min(math.min(e[0], e[2]), math.min(e[4], e[6])), bx1 = math.max(math.max(e[0], e[2]), math.max(e[4], e[6]));
      final by0 = math.min(math.min(e[1], e[3]), math.min(e[5], e[7])), by1 = math.max(math.max(e[1], e[3]), math.max(e[5], e[7]));
      if (bx1 < vue.left || bx0 > vue.right || by1 < vue.top || by0 > vue.bottom) continue;
      pa.strokeWidth = loin ? 1.4 / k : _largeurs[nd.id]!;
      canvas.drawPath(_aretes[nd.id]!, pa);
    }

    // cercle des champignons principaux
    if (_cercleP != null) {
      canvas.drawRawPoints(
        ui.PointMode.points,
        _cercleP!,
        Paint()
          ..strokeWidth = 3.4
          ..strokeCap = StrokeCap.round
          ..color = gris.withValues(alpha: .7),
      );
    }

    // espèces : disques, puis toutes les petites photos en un appel, puis anneaux, badges et noms
    final visibles = <Noeud>[];
    final niveaux = <int>[];
    final pDisque = Paint();
    for (final nd in d.feuilles) {
      final p = L.pos[nd.id]!, m = 260 * p.s;
      if (p.x + m < vue.left || p.x - m > vue.right || p.y + m < vue.top || p.y - m > vue.bottom) continue;
      final n = niveauF(p.s * k);
      visibles.add(nd);
      niveaux.add(n);
      final st = nd.sp!.statut;
      pDisque.color = n <= 1 ? st.couleur : st.clair;
      canvas.drawCircle(Offset(p.x, p.y), (n == 0 ? 72 : 48) * p.s, pDisque);
    }
    final atlas = photos.atlas;
    final trans = <RSTransform>[], rects = <Rect>[];
    final grandes = <(Noeud, ui.Image)>[];
    for (var i = 0; i < visibles.length; i++) {
      if (niveaux[i] == 0) continue;
      final nd = visibles[i], p = L.pos[nd.id]!, id = nd.sp!.id;
      final rayonEcran = 48 * p.s * k;
      if (rayonEcran > 46) {
        final g = photos.grande(id);
        if (g != null) {
          grandes.add((nd, g));
          continue;
        }
      }
      final r = photos.cases[id];
      if (atlas == null || r == null) continue;
      trans.add(
        RSTransform.fromComponents(
          rotation: 0,
          scale: 96 * p.s / Photos.cellule,
          anchorX: Photos.cellule / 2,
          anchorY: Photos.cellule / 2,
          translateX: p.x,
          translateY: p.y,
        ),
      );
      rects.add(r);
    }
    if (atlas != null && trans.isNotEmpty) {
      canvas.drawAtlas(atlas, trans, rects, null, null, null, Paint()..filterQuality = FilterQuality.medium);
    }
    for (final (nd, img) in grandes) {
      final p = L.pos[nd.id]!;
      canvas.drawImageRect(
        img,
        const Rect.fromLTWH(0, 0, 240, 240),
        Rect.fromCircle(center: Offset(p.x, p.y), radius: 48 * p.s),
        Paint()..filterQuality = FilterQuality.medium,
      );
    }
    for (var i = 0; i < visibles.length; i++) {
      final nd = visibles[i], p = L.pos[nd.id]!, n = niveaux[i];
      canvas.save();
      canvas.translate(p.x, p.y);
      canvas.scale(p.s);
      canvas.drawPicture(_pics.putIfAbsent('f|${nd.id}|${n == 0 ? 0 : 1}', () => _enregistrer((c) => _decorFeuille(c, nd, n))));
      canvas.restore();
    }

    // questions (au-dessus des photos)
    final pPast = Paint()..color = fond;
    final pPastB = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 3
      ..color = menthe;
    for (final nd in d.noeuds) {
      if (nd.sp != null) continue;
      final p = L.pos[nd.id]!, m = 220 * p.s;
      if (p.x + m < vue.left || p.x - m > vue.right || p.y + m < vue.top || p.y - m > vue.bottom) continue;
      final n = niveauQ(p.s * k);
      canvas.save();
      canvas.translate(p.x, p.y);
      canvas.scale(p.s);
      canvas.drawCircle(Offset.zero, 11, pPast);
      canvas.drawCircle(Offset.zero, 11, pPastB);
      if (n > 0) canvas.drawPicture(_pics.putIfAbsent('q|${nd.id}', () => _enregistrer((c) => _carteQ(c, nd))));
      canvas.restore();
    }

    // réponses (bourgeons numérotés sur les branches) : visibles de près seulement
    for (final nd in d.noeuds) {
      if (nd.parent == null || nd.sp != null) continue;
      final rp = L.rep[nd.id]!, pr = rp.s * k * 13;
      if (pr < 11) continue;
      if (!vue.inflate(200 * rp.s).contains(Offset(rp.x, rp.y))) continue;
      canvas.save();
      canvas.translate(rp.x, rp.y);
      canvas.scale(rp.s);
      final pic = _pics.putIfAbsent('b|${nd.id}', () => _enregistrer((c) => _bourgeon(c, nd)));
      if (pr > 60) {
        canvas.saveLayer(null, Paint()..color = const Color.fromRGBO(0, 0, 0, .15));
        canvas.drawPicture(pic);
        canvas.restore();
      } else {
        canvas.drawPicture(pic);
      }
      canvas.restore();
    }

    // noms et critères des espèces (tout en haut)
    for (var i = 0; i < visibles.length; i++) {
      final n = niveaux[i];
      if (n < 2) continue;
      final nd = visibles[i], p = L.pos[nd.id]!;
      final mode = _modeDepuisAngle(p.d);
      canvas.save();
      canvas.translate(p.x, p.y);
      canvas.scale(p.s);
      canvas.drawPicture(_pics.putIfAbsent('e|${nd.id}|$mode|$n', () => _enregistrer((c) => _etiquette(c, nd, mode, n))));
      canvas.restore();
    }
    canvas.restore();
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

  // ---------- éléments ----------
  void _decorFeuille(Canvas c, Noeud nd, int n) {
    final sp = nd.sp!, st = sp.statut;
    if (n == 0) return; // de loin : le disque de couleur suffit
    final anneau = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 5
      ..color = st.couleur;
    final rond = cercle(0, 0, 48);
    c.drawPath(st.tirets.isEmpty ? rond : pointilles(rond, st.tirets), anneau);
    if (sp.statutId == 'mortel') c.drawCircle(Offset.zero, 55, anneau..strokeWidth = 2.5);
    // badge du statut
    c.save();
    c.translate(34, -34);
    c.scale(1.25);
    c.translate(-12, -12);
    c.drawCircle(const Offset(12, 12), 13, Paint()..color = fond);
    c.drawCircle(const Offset(12, 12), 11, Paint()..color = st.couleur);
    _icone(c, sp.statutId);
    c.restore();
    if (sp.precaution) {
      c.save();
      c.translate(-34, -34);
      c.drawCircle(Offset.zero, 11, Paint()..color = fond);
      c.drawCircle(
        Offset.zero,
        11,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = 2
          ..color = ambre,
      );
      c.drawLine(
        const Offset(0, -6),
        const Offset(0, .5),
        Paint()
          ..strokeWidth = 2.6
          ..strokeCap = StrokeCap.round
          ..color = ambre,
      );
      c.drawCircle(const Offset(0, 5.2), 1.6, Paint()..color = ambre);
      c.restore();
    }
  }

  void _icone(Canvas c, String statut) {
    final noir = Paint()..color = fond;
    Paint trait(Color col, double w) => Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = w
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..color = col;
    switch (statut) {
      case 'comestible':
        c.drawPath(_icones['comestible']!, trait(fond, 3));
      case 'sans-interet':
        c.drawPath(_icones['sans-interet']!, trait(fond, 3));
      case 'toxique':
        c.drawPath(_icones['toxique']!, noir);
        c.drawLine(const Offset(12, 9.5), const Offset(12, 14.5), trait(const Color(0xFFFF9F1C), 2.2));
        c.drawCircle(const Offset(12, 17.2), 1.25, Paint()..color = const Color(0xFFFF9F1C));
      case 'mortel':
        c.drawPath(_icones['mortel']!, noir);
        final rouge = Paint()..color = const Color(0xFFFF5A3C);
        c.drawCircle(const Offset(9.1, 10.8), 1.9, rouge);
        c.drawCircle(const Offset(14.9, 10.8), 1.9, rouge);
        c.drawPath(_icones['nez']!, rouge);
    }
  }

  static const _iconesSVG = {
    'comestible': 'M5.5 12.5l4.2 4.2 8.8-9.2',
    'sans-interet': 'M6.5 12h11',
    'toxique': 'M12 4.2L21 19.5H3z',
    'mortel': 'M12 3.6c-4.4 0-7.6 3-7.6 7 0 2.4 1.1 4.1 2.9 5.1v3.1h2.2v-1.9h1.4v1.9h2.2v-1.9h1.4v1.9h2.2v-3.1c1.8-1 2.9-2.7 2.9-5.1 0-4-3.2-7-7.6-7z',
    'nez': 'M12 13.2l-1 2h2z',
  };

  // ---------- textes ----------
  static const _lit = 'Literata', _plex = 'Plex';
  ui.TextStyle _st(String famille, double taille, Color couleur, {bool italique = false, FontWeight poids = FontWeight.w400, double esp = 0, double? contour}) {
    return ui.TextStyle(
      fontFamily: famille,
      fontSize: taille,
      fontStyle: italique ? FontStyle.italic : FontStyle.normal,
      fontWeight: poids,
      letterSpacing: esp,
      foreground: contour == null
          ? (Paint()..color = couleur)
          : (Paint()
              ..style = PaintingStyle.stroke
              ..strokeWidth = contour
              ..strokeJoin = StrokeJoin.round
              ..color = fond),
    );
  }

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
    }
  }

  Rect _mesurerCarteQ(Noeud nd) {
    final lignes = couper(nd.question, 24);
    final lmax = [...lignes.map((l) => l.length.toDouble()), nd.groupe != null ? nd.groupe!.length * 0.95 : 0.0, 10.0].reduce(math.max);
    final w = (math.max(150, lmax * 10.2 + 44)).roundToDouble(), hw = w / 2;
    final h = 22 + lignes.length * 23 + (nd.groupe != null ? 18 : 0) + 12.0;
    return Rect.fromLTRB(-hw - 4, -h / 2 - 4, hw + 20, h / 2 + 8);
  }

  void _carteQ(Canvas c, Noeud nd) {
    final lignes = couper(nd.question, 24);
    final lmax = [...lignes.map((l) => l.length.toDouble()), nd.groupe != null ? nd.groupe!.length * 0.95 : 0.0, 10.0].reduce(math.max);
    final w = (math.max(150, lmax * 10.2 + 44)).roundToDouble(), hw = w / 2;
    final h = 22 + lignes.length * 23 + (nd.groupe != null ? 18 : 0) + 12.0;
    c.drawRect(Rect.fromLTWH(-hw + 4, -h / 2 + 5, w, h), Paint()..color = const Color.fromRGBO(0, 0, 0, .35));
    final r = Rect.fromLTWH(-hw, -h / 2, w, h);
    c.drawRect(r, Paint()..color = const Color(0xFF121A15));
    c.drawRect(
      r,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1.6
        ..color = menthe.withValues(alpha: .55),
    );
    var y0 = -h / 2 + 27;
    if (nd.groupe != null) {
      _texte(c, nd.groupe!.toUpperCase(), 0, y0 - 4, _st(_plex, 11, menthe, poids: FontWeight.w500, esp: .14 * 11));
      y0 += 18;
    }
    for (var i = 0; i < lignes.length; i++) {
      _texte(c, lignes[i], 0, y0 + i * 23, _st(_lit, 18.5, texte, italique: true));
    }
    _texte(c, '${nd.nF} ESPÈCE${nd.nF > 1 ? 'S' : ''}', 0, y0 + lignes.length * 23 - 3, _st(_plex, 10, gris, poids: FontWeight.w500, esp: .8));
    c.drawCircle(Offset(hw, 0), 16, Paint()..color = menthe);
    _texte(c, '?', hw, 6, _st(_plex, 17, fond, poids: FontWeight.w600));
  }

  void _bourgeon(Canvas c, Noeud nd) {
    var lg = couper(nd.court ?? '', 14);
    if (lg.length > 3) lg = [...lg.sublist(0, 2), lg.sublist(2).join(' ')];
    final num = nd.parent!.enfants.indexOf(nd) + 1;
    c.drawCircle(Offset.zero, 12, Paint()..color = menthe);
    c.drawCircle(
      Offset.zero,
      12,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 3
        ..color = fond,
    );
    _texte(c, '$num', 0, 4.5, _st(_plex, 13, fond, poids: FontWeight.w600));
    for (var i = 0; i < lg.length; i++) {
      _texte(
        c,
        lg[i],
        0,
        30 + i * 14.5,
        _st(_plex, 13, menthe, poids: FontWeight.w500),
        contour: _st(_plex, 13, fond, poids: FontWeight.w500, contour: 5),
      );
    }
  }

  void _etiquette(Canvas c, Noeud nd, String mode, int n) {
    final sp = nd.sp!, st = sp.statut;
    final lat = mode == 'droite' || mode == 'gauche';
    final lignes = <_Ligne>[];
    for (final l in couper(sp.nom, lat ? 22 : 15)) {
      lignes.add(_Ligne(2, l, 19, _st(_lit, 16, texte, italique: true), _st(_lit, 16, fond, italique: true, contour: 5)));
    }
    for (final l in couper(sp.latin, lat ? 28 : 19)) {
      lignes.add(_Ligne(3, l, 14, _st(_plex, 10.5, gris), _st(_plex, 10.5, fond, contour: 4)));
    }
    lignes.add(
      _Ligne(
        3,
        st.label.toUpperCase() + (sp.precaution ? ' ⚠' : ''),
        13,
        _st(_plex, 9, st.couleur, poids: FontWeight.w600, esp: 1.08),
        _st(_plex, 9, fond, poids: FontWeight.w600, esp: 1.08, contour: 4),
      ),
    );
    final hTete = lignes.fold(0.0, (a, l) => a + l.h);
    for (final l in couper('▸ ${nd.court}', lat ? 30 : 22).take(4)) {
      lignes.add(_Ligne(3, l, 13, _st(_plex, 10, menthe, poids: FontWeight.w500), _st(_plex, 10, fond, poids: FontWeight.w500, contour: 4), crit: true));
    }
    for (final cr in sp.criteres.take(3)) {
      for (final l in couper('• $cr', lat ? 30 : 22).take(2)) {
        lignes.add(_Ligne(4, l, 12.5, _st(_plex, 10, const Color(0xFFB9C7C0)), _st(_plex, 10, fond, contour: 4), crit: true));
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
}

class _Ligne {
  final int niveau;
  final String t;
  double h;
  final ui.TextStyle style, contour;
  final bool crit;
  _Ligne(this.niveau, this.t, this.h, this.style, this.contour, {this.crit = false});
}
