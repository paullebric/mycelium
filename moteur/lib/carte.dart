// La carte : caméra, gestes, vols animés, sélection (question / espèce), focus, arc des espèces,
// réponses posées le long des branches. Port de src/app.js (parties Caméra, Sélection, Réponses glissantes).
// Le dessin lui-même est dans dessin.dart.
import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/gestures.dart';
import 'package:flutter/scheduler.dart';
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

import 'arc.dart';
import 'config.dart';
import 'dessin.dart';
import 'disposition.dart';
import 'etat.dart';
import 'modele.dart';
import 'photos.dart';

const kMin = 0.008, kMax = 12.0;

class Camera {
  double x, y, k;
  Camera(this.x, this.y, this.k);
  Offset versMonde(Offset e) => Offset((e.dx - x) / k, (e.dy - y) / k);
  Offset versEcran(double wx, double wy) => Offset(x + wx * k, y + wy * k);
}

/// Boîte en coordonnées monde.
class Boite {
  double x0, y0, x1, y1;
  Boite(this.x0, this.y0, this.x1, this.y1);
  bool chevauche(Boite b) => x0 < b.x1 && x1 > b.x0 && y0 < b.y1 && y1 > b.y0;
  bool contient(double x, double y) => x > x0 && x < x1 && y > y0 && y < y1;
}

/// Réponse posée sur la carte pour cette image.
class RepPlacee {
  final Noeud nd;
  final double x, y, s, alpha;
  final bool chemin;
  /// Point de la branche auquel la réponse est reliée par un trait fin, quand elle n'a pas pu se poser dessus.
  final double? lx, ly;
  RepPlacee(this.nd, this.x, this.y, this.s, this.alpha, this.chemin, {this.lx, this.ly});
}

/// Ce qui est sous le doigt.
class Cible {
  final String type; // 'aide', 'rep', 'noeud'
  final Noeud nd;
  Cible(this.type, this.nd);
}

class CarteControleur extends ChangeNotifier {
  final Donnees d;
  final Dispositions dispos;
  final Carnet carnet;
  final Filtres filtres;
  String nomDispo;
  late Disposition courant;
  late Visibilite vis;
  final cam = Camera(0, 0, 0.1);
  Size taille = Size.zero;
  double margeHaut = 0; // barre d'état du téléphone
  bool panneauOuvert = false; // grand écran : panneau à droite
  late final Photos photos;
  final Dessin dessin;
  final bool reduit; // animations réduites (réglage d'accessibilité du téléphone)
  bool _eco = false; // mode économie : pas d'animations continues (fourmis, ondes, pulsations)
  bool get eco => _eco;
  set eco(bool v) {
    if (v == _eco) return;
    _eco = v;
    notifyListeners();
  }

  /// Animations décoratives coupées (accessibilité ou mode économie).
  bool get calme => reduit || _eco;

  // ---- état de l'interface ----
  Noeud? selection, focusNd, arcNd;
  bool demarre = false;
  bool bloque = false; // resté plus de 3,5 s sur une question : le « ? » gigote
  void Function(Noeud q)? surAide;
  void Function(String quoi)? surSignal; // pour le tutoriel : 'demarre', 'espece'
  List<Rect> Function()? rectsInterface; // zones de l'écran couvertes par l'interface

  late final Ticker _ticker;
  bool _cadre = false;

  CarteControleur(this.d, this.nomDispo, TickerProvider vsync, {Carnet? carnet, Filtres? filtres, this.reduit = false})
    : dispos = Dispositions(d, quinconce: true, maree: app.maree != null),
      carnet = carnet ?? Carnet(d, StockageMemoire()),
      filtres = filtres ?? Filtres(d, StockageMemoire()),
      dessin = Dessin(d) {
    courant = dispos.get(nomDispo);
    dessin.preparer(courant);
    vis = this.filtres.calculer();
    photos = Photos(notifyListeners)..source = d.photoId;
    _ticker = vsync.createTicker(_pas);
    photos.charger(d.feuilles.map((f) => f.sp!.id).where((id) => d.photos.containsKey(d.photoId(id))));
  }

  @override
  void dispose() {
    _ticker.dispose();
    _minuterieBlocage?.cancel();
    super.dispose();
  }

  Disposition get base => dispos.get(nomDispo);
  bool get large => taille.width > 820;
  Noeud? get questionCourante => selection == null ? null : (selection!.sp != null ? selection!.parent : selection);

  /// Après un changement de filtres ou de carnet.
  void rafraichir() {
    vis = filtres.calculer();
    _demarrer(); // fondu des éléments filtrés
    notifyListeners();
  }

  /// Trait des sosies animé (« fourmis ») : une espèce avec des sosies est sélectionnée.
  bool get fourmis {
    final sp = selection?.sp;
    if (calme || sp == null) return false;
    return d.paires.any((p) => p.a == sp.id || p.b == sp.id);
  }

  // ======================= Aperçu sur appui long =======================
  /// Espèce montrée en aperçu (appui long) et position du doigt, ou null.
  (Espece, Offset)? apercu;

  void debutApercu(Offset e) {
    final c = toucher(e);
    final sp = c?.nd.sp;
    if (sp == null || c!.type != 'noeud') return;
    HapticFeedback.mediumImpact();
    apercu = (sp, e);
    notifyListeners();
  }

  void finApercu() {
    if (apercu == null) return;
    apercu = null;
    notifyListeners();
  }

  /// La carte bouge (geste ou vol) : les grands textes sont dessinés à partir d'images prêtes.
  bool get enMouvement => _cam0 != null || enVol;

  // ======================= Horloge et animations =======================
  // Temps en ms, avancé par le ticker (donc aussi par les tests).
  double _t = 0, _base = 0;
  bool _tourne = false;
  double get maintenant => _t;

  void _demarrer() {
    if (_tourne) return;
    _tourne = true;
    _base = _t;
    _ticker.start();
  }

  void _pas(Duration e) {
    _t = _base + e.inMicroseconds / 1000;
    var actif = false;
    actif |= _pasVol();
    actif |= _pasGeometrie();
    if (_apparition != null && _t > _apparition!.$2 + _apparition!.$1.enfants.length * 70 + 300) _apparition = null;
    if (_sosies != null && _t > _sosies!.$2 + 900) _sosies = null;
    if (_pulsation != null && _t > _pulsation!.$2 + 1700) _pulsation = null;
    actif |= _apparition != null || _sosies != null || _pulsation != null || (bloque && !reduit) || _lisse || dessin.enTransition || fourmis;
    notifyListeners();
    if (!actif) {
      _ticker.stop();
      _tourne = false;
    }
  }

  // ---- vols de caméra ----
  List<double> Function(double)? _interp; // van Wijk & Nuij : centre x, y, largeur vue
  double _duree = 0, _tv0 = 0;
  Glisse? glisse; // trajet le long d'une branche
  Offset? _elan;
  double _tPrec = 0;

  void arreter() {
    _interp = null;
    _elan = null;
    if (glisse != null) _finGlisse();
  }

  bool get enVol => _interp != null || glisse != null || _elan != null;

  bool _pasVol() {
    final interp = _interp;
    if (interp != null) {
      final u = math.min(1.0, (_t - _tv0) / _duree);
      final e = u < .5 ? 2 * u * u : 1 - math.pow(-2 * u + 2, 2) / 2;
      final v = interp(e.toDouble()), k = taille.width / v[2];
      cam
        ..k = k
        ..x = taille.width / 2 - v[0] * k
        ..y = taille.height / 2 - v[1] * k;
      if (u >= 1) _interp = null;
      return true;
    }
    final g = glisse;
    if (g != null) {
      final t = math.min(1.0, (_t - g.t0) / g.duree), u = t < .5 ? 2 * t * t : 1 - math.pow(-2 * t + 2, 2) / 2;
      g.u = u.toDouble();
      final q = bezier(g.e, g.u);
      final wx = q[0] + (1 - u) * (g.s0.dx - g.b0[0]) + u * (g.s1.dx - g.b1[0]), wy = q[1] + (1 - u) * (g.s0.dy - g.b0[1]) + u * (g.s1.dy - g.b1[1]);
      final k = math.exp(lerp(math.log(g.k0), math.log(g.k1), g.u)) * (1 - g.recul * math.sin(math.pi * g.u));
      cam
        ..k = k
        ..x = g.cx - wx * k
        ..y = g.cy - wy * k;
      if (t >= 1) _finGlisse();
      return true;
    }
    final el = _elan;
    if (el != null) {
      final dt = math.min(40.0, _t - _tPrec);
      _tPrec = _t;
      final v = el * math.pow(0.995, dt).toDouble();
      cam
        ..x += v.dx * dt
        ..y += v.dy * dt;
      _elan = v.distance < 0.02 ? null : v;
      return _elan != null;
    }
    return false;
  }

  void _finGlisse() {
    glisse = null;
    final L = _arcEnAttente;
    if (L != null) {
      _arcEnAttente = null;
      animerGeometrie(L, 650);
    }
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
      _interp = (t) {
        final s = t * S, c0 = _cosh(r0), uu = w0 / (rho2 * d1) * (c0 * _tanh(rho * s + r0) - _sinh(r0));
        return [ux0 + uu * dx, uy0 + uu * dy, w0 * c0 / _cosh(rho * s + r0)];
      };
    }
    _duree = math.max(350, math.min(dureeMax, S.abs() * 650));
    if (!_duree.isFinite) _duree = 500;
    if (reduit) _duree = 1;
    _tv0 = _t;
    _demarrer();
  }

  /// Vol « en glissant » : la caméra suit la branche jusqu'à l'étape suivante.
  void glisserVers(Noeud nd, Camera cible) {
    final e = courant.aret[nd.id];
    if (e == null || reduit) return volerVers(cible);
    arreter();
    _cadre = true;
    final Z = zoneUtile();
    final cx = Z.w / 2, cy = Z.haut + Z.h / 2, k0 = cam.k, k1 = cible.k;
    final s0 = Offset((cx - cam.x) / k0, (cy - cam.y) / k0), s1 = Offset((cx - cible.x) / k1, (cy - cible.y) / k1);
    final b0 = bezier(e, 0), b1 = bezier(e, 1);
    final dist = math.sqrt(math.pow(b1[0] - b0[0], 2) + math.pow(b1[1] - b0[1], 2)) * math.sqrt(k0 * k1);
    glisse = Glisse(nd, e, s0, s1, b0, b1, k0, k1, cx, cy, math.min(0.45, dist / 2500), math.max(700, math.min(1700, 500 + dist * 0.9)), _t);
    _demarrer();
  }

  // ---- géométrie (arc, changement de disposition) ----
  Disposition? _geoA, _geoB, _arcEnAttente;
  double _tg0 = 0, _dureeG = 0;

  void animerGeometrie(Disposition L, double duree) {
    _geoA = courant;
    _geoB = L;
    _tg0 = _t;
    _dureeG = reduit ? 1 : duree;
    _demarrer();
  }

  bool _pasGeometrie() {
    final A = _geoA, B = _geoB;
    if (A == null || B == null) return false;
    final t = math.min(1.0, (_t - _tg0) / _dureeG), e = t < .5 ? 4 * t * t * t : 1 - math.pow(-2 * t + 2, 3) / 2;
    courant = t < 1 ? interpoler(A, B, e.toDouble()) : B;
    if (t >= 1) _geoA = _geoB = null;
    return true;
  }

  // ---- effets ----
  (Noeud, double)? _apparition; // réponses de la question qui apparaissent l'une après l'autre
  (String, double)? _sosies; // traits des sosies dévoilés depuis l'espèce
  (Noeud, double)? _pulsation; // double cercle d'une espèce mortelle
  double _tBloque = 0;
  Timer? _minuterieBlocage;
  bool _lisse = false; // une réponse glisse encore vers sa place

  double opaciteApparition(Noeud P, Noeud c) {
    final a = _apparition;
    if (a == null || a.$1 != P) return 1;
    final t = (_t - a.$2 - P.enfants.indexOf(c) * 70) / 260;
    return t >= 1
        ? 1
        : t <= 0
        ? 0
        : t;
  }

  /// Rayon (monde) du cercle qui dévoile les sosies, ou null s'ils sont tous visibles.
  double? masqueSosies(String id, double rMax) {
    final s = _sosies;
    if (s == null || s.$1 != id) return null;
    final k = ((_t - s.$2 - 250) / 650).clamp(0.0, 1.0), u = 1 - math.pow(1 - k, 3);
    return k >= 1 ? null : rMax * 1.05 * u;
  }

  /// Pulsation (0 → 1 → 0) du double cercle d'une espèce mortelle.
  double pulsation(Noeud nd) {
    final p = _pulsation;
    if (p == null || p.$1 != nd) return 0;
    final k = (_t - p.$2 - 350) / 1300;
    return k <= 0 || k >= 1 ? 0 : math.sin(math.pi * k);
  }

  /// Gigue du « ? » de la question où l'on est bloqué : (rotation en radians, échelle).
  (double, double) gigote(Noeud nd) {
    if (!bloque || reduit || selection != nd) return (0, 1);
    return gigue((_t - _tBloque) / 2600);
  }

  void _surveillerBlocage(Noeud? nd) {
    _minuterieBlocage?.cancel();
    bloque = false;
    if (nd == null) return;
    _minuterieBlocage = Timer(const Duration(milliseconds: 3500), () {
      bloque = true;
      _tBloque = _t;
      _demarrer();
      notifyListeners();
    });
  }

  // ======================= Taille, zone utile, cadrages =======================
  void dimensionner(Size s) {
    if (s == taille || s.isEmpty) return;
    final ancienne = taille;
    taille = s;
    SchedulerBinding.instance.addPostFrameCallback((_) => notifyListeners()); // l'interface posée sur la carte suit
    if (!_cadre) {
      final c = camDans(courant.bornes, 0.02);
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

  /// Zone de la carte réellement visible : sous l'en-tête, au-dessus du volet, à gauche de la mini-carte.
  ({double haut, double bas, double droite, double w, double h}) zoneUtile() {
    final haut = (focusNd != null ? 150.0 : 100.0) + margeHaut;
    final bas = selection == null
        ? 96.0
        : selection!.sp != null
        ? 236.0
        : 184.0;
    final droite = !large
        ? 84.0
        : panneauOuvert
        ? 440.0
        : 0.0;
    return (haut: haut, bas: bas, droite: droite, w: taille.width - droite, h: math.max(120.0, taille.height - haut - bas));
  }

  Camera camDans(Bornes b, [double marge = 0.04]) {
    final Z = zoneUtile();
    var k = math.min(Z.w / (b.w * (1 + 2 * marge)), Z.h / (b.h * (1 + 2 * marge)));
    k = k.clamp(kMin, kMax);
    return Camera(Z.w / 2 - (b.x + b.w / 2) * k, Z.haut + Z.h / 2 - (b.y + b.h / 2) * k, k);
  }

  void recentrer() => volerVers(camDans(courant.bornes, 0.02));

  /// Bouton Recentrer : désélectionne tout, recentre et remet « Démarrer ».
  void recentrerTout() {
    quitterFocus();
    recentrer();
    demarre = false;
    notifyListeners();
  }

  Bornes bornesNoeud(Noeud nd, [Disposition? L]) {
    final D = L ?? courant;
    var x0 = double.infinity, y0 = double.infinity, x1 = -double.infinity, y1 = -double.infinity;
    void parcours(Noeud n) {
      final p = D.pos[n.id]!, m = (n.sp != null ? 120 : 140) * p.s;
      x0 = math.min(x0, p.x - m);
      y0 = math.min(y0, p.y - m);
      x1 = math.max(x1, p.x + m);
      y1 = math.max(y1, p.y + m * (n.sp != null ? 1.25 : 1));
      n.enfants.forEach(parcours);
    }

    parcours(nd);
    return Bornes(x0, y0, x1 - x0, y1 - y0);
  }

  Bornes bornesQuestion(Noeud nd) {
    final P = courant.pos[nd.id]!, bx = dessin.boites[nd.id]!;
    final pts = <List<double>>[
      [P.x + bx.left * P.s, P.y + bx.top * P.s],
      [P.x + bx.right * P.s, P.y + bx.bottom * P.s],
    ];
    final dists = nd.enfants.map((c) {
      final C = courant.pos[c.id]!;
      return math.sqrt(math.pow(C.x - P.x, 2) + math.pow(C.y - P.y, 2));
    }).toList();
    final D = math.max(330 * P.s, dists.reduce(math.min) * 1.1);
    for (var i = 0; i < nd.enfants.length; i++) {
      final c = nd.enfants[i], C = courant.pos[c.id]!, e = courant.aret[c.id]!;
      if (dists[i] <= D) {
        final m = (c.sp != null ? 95 : 150) * C.s;
        pts.add([C.x - m, C.y - m]);
        pts.add([C.x + m, C.y + 150 * C.s]);
        continue;
      }
      for (var t = 0.04; t <= 1; t += 0.04) {
        final q = bezier(e, t);
        if (math.sqrt(math.pow(q[0] - P.x, 2) + math.pow(q[1] - P.y, 2)) >= D) {
          pts.add(q);
          break;
        }
      }
    }
    double dx = 0, dy = 0;
    for (final q in pts) {
      dx = math.max(dx, (q[0] - P.x).abs());
      dy = math.max(dy, (q[1] - P.y).abs());
    }
    return Bornes(P.x - dx, P.y - dy, 2 * dx, 2 * dy);
  }

  Bornes bornesArc(Noeud nd, Disposition L) {
    final P = L.pos[nd.id]!, bx = dessin.boites[nd.id]!;
    var x0 = P.x + bx.left * P.s, x1 = P.x + bx.right * P.s, y0 = P.y + bx.top * P.s, y1 = P.y + bx.bottom * P.s;
    double rmax = 0;
    for (final c in nd.enfants) {
      if (c.sp == null) continue;
      final C = L.pos[c.id]!;
      rmax = math.max(rmax, math.sqrt(math.pow(C.x - P.x, 2) + math.pow(C.y - P.y, 2)));
    }
    for (final c in nd.enfants) {
      var C = L.pos[c.id]!;
      if (c.sp == null) {
        final e = L.aret[c.id]!;
        for (var t = 0.05; t <= 1; t += 0.05) {
          final q = bezier(e, t);
          if (math.sqrt(math.pow(q[0] - P.x, 2) + math.pow(q[1] - P.y, 2)) > rmax) break;
          C = Pos(q[0], q[1], P.s);
        }
        x0 = math.min(x0, C.x - 60 * C.s);
        x1 = math.max(x1, C.x + 60 * C.s);
        y0 = math.min(y0, C.y - 60 * C.s);
        y1 = math.max(y1, C.y + 60 * C.s);
        continue;
      }
      final ca = math.cos(math.atan2(C.y - P.y, C.x - P.x)),
          cote = ca > 0.55
              ? 1
              : ca < -0.55
              ? -1
              : 0;
      if (cote != 0) {
        x0 = math.min(x0, C.x - (cote < 0 ? 380 : 75) * C.s);
        x1 = math.max(x1, C.x + (cote > 0 ? 380 : 75) * C.s);
        y0 = math.min(y0, C.y - 80 * C.s);
        y1 = math.max(y1, C.y + 80 * C.s);
      } else {
        x0 = math.min(x0, C.x - 150 * C.s);
        x1 = math.max(x1, C.x + 150 * C.s);
        y0 = math.min(y0, C.y - 70 * C.s);
        y1 = math.max(y1, C.y + 230 * C.s);
      }
    }
    return Bornes(x0, y0, x1 - x0, y1 - y0);
  }

  // ======================= Sélection, focus =======================
  void activerNoeud(Noeud nd) {
    final glisser = selection != null && nd.parent == selection; // réponse de la question en cours : on glisse le long de la branche
    if (nd.sp != null) {
      selectionnerEspece(nd.sp!.id, voler: true, glisser: glisser);
    } else {
      selectionnerQuestion(nd, glisser: glisser);
    }
  }

  void demarrer() {
    _marquerDemarre();
    selectionnerQuestion(d.racine);
  }

  void _marquerDemarre() {
    if (demarre) return;
    demarre = true;
    surSignal?.call('demarre');
  }

  void selectionnerQuestion(Noeud nd, {bool glisser = false}) {
    if (glisser) HapticFeedback.selectionClick();
    _marquerDemarre();
    _surveillerBlocage(nd);
    selection = nd;
    _sosies = null;
    appliquerFocus(nd.prof > 0 ? nd : null);
    _apparition = reduit ? null : (nd, _t + (glisser ? 350 : 150));
    final lc = majArc(nd, differer: glisser);
    if (arcNd == nd) {
      final ca = camDans(bornesArc(nd, lc), 0.04);
      glisser ? glisserVers(nd, ca) : volerVers(ca);
      notifyListeners();
      return;
    }
    var c = camDans(bornesQuestion(nd), 0.06);
    final P = courant.pos[nd.id]!, Z = zoneUtile();
    final kLisible = (large ? 1.0 : 0.85) / P.s, kMx = 1.4 / P.s;
    if (c.k < kLisible || c.k > kMx) {
      final k = (c.k < kLisible ? kLisible : kMx).clamp(kMin, kMax);
      c = Camera(Z.w / 2 - P.x * k, Z.haut + Z.h / 2 - P.y * k, k);
    }
    glisser ? glisserVers(nd, c) : volerVers(c);
    notifyListeners();
  }

  void selectionnerEspece(String id, {bool voler = true, bool glisser = false}) {
    _surveillerBlocage(null);
    _marquerDemarre();
    surSignal?.call('espece');
    final nd = d.parId['sp:$id'];
    if (nd == null) return;
    if (!dansFocus(nd)) appliquerFocus(null);
    final lc = arcNd == nd.parent ? (_geoB ?? _arcEnAttente ?? courant) : majArc(null);
    selection = nd;
    _sosies = reduit ? null : (id, _t);
    if (nd.sp!.statutId == 'mortel' && !calme) _pulsation = (nd, _t);
    nd.sp!.statutId == 'mortel' ? HapticFeedback.mediumImpact() : HapticFeedback.selectionClick();
    if (voler) {
      final p = lc.pos[nd.id]!, Z = zoneUtile();
      final k = math.min(kMax, math.max(math.min(cam.k, 2.2 / p.s), 1.5 / p.s * math.min(1, Z.h / 700)));
      final cible = Camera(Z.w / 2 - p.x * k, Z.haut + Z.h / 2 - (p.y + 30 * p.s) * k, k);
      glisser ? glisserVers(nd, cible) : volerVers(cible);
    }
    _demarrer();
    notifyListeners();
  }

  void appliquerFocus(Noeud? nd) {
    focusNd = nd != null && nd.prof > 0 ? nd : null;
    _demarrer(); // fondu du focus
    _dedans.clear();
    final f = focusNd;
    if (f != null) {
      void m(Noeud n) {
        _dedans[n.id] = 1;
        n.enfants.forEach(m);
      }

      m(f);
      var a = f.parent;
      while (a != null) {
        _dedans[a.id] = 2;
        a = a.parent;
      }
    }
  }

  final Map<String, int> _dedans = {};
  bool horsFocus(Noeud n) => focusNd != null && !_dedans.containsKey(n.id);
  bool ancetreFocus(Noeud n) => focusNd != null && n.sp == null && _dedans[n.id] == 2;
  bool dansFocus(Noeud? nd) {
    if (focusNd == null) return true;
    while (nd != null) {
      if (nd == focusNd) return true;
      nd = nd.parent;
    }
    return false;
  }

  /// Quitter le focus : sort de la question en cours, sans bouger la carte.
  void quitterFocus() {
    appliquerFocus(null);
    deselectionner();
  }

  void deselectionner() {
    _surveillerBlocage(null);
    majArc(null);
    selection = null;
    _sosies = null;
    notifyListeners();
  }

  /// Nœuds du chemin depuis la racine jusqu'à la sélection.
  Set<String> get chemin {
    final s = <String>{};
    var n = selection;
    while (n != null) {
      s.add(n.id);
      n = n.parent;
    }
    return s;
  }

  Disposition majArc(Noeud? nd, {bool differer = false}) {
    if (!aDesFeuilles(nd)) nd = null;
    if (nd != null && arcNd != null && nd != arcNd) {
      arcNd = null;
      courant = base;
      _geoA = _geoB = null;
    }
    if (nd == arcNd) return _geoB ?? courant;
    arcNd = nd;
    final Z = zoneUtile();
    final L = nd != null ? dispositionArc(d, base, nd, Z.w, Z.h) : base;
    _arcEnAttente = null;
    if (differer) {
      _arcEnAttente = L;
    } else {
      animerGeometrie(L, 650);
    }
    return L;
  }

  void changerDisposition(String nom) {
    if (nom == nomDispo) return;
    arcNd = null;
    _arcEnAttente = null;
    final A = courant;
    nomDispo = nom;
    final B = base;
    dessin.preparer(B);
    courant = A;
    animerGeometrie(B, 900);
    final sel = selection;
    if (sel != null) {
      selection = null;
      courant = B; // les cadrages se calculent sur la nouvelle disposition
      activerNoeud(sel);
      courant = A;
    } else {
      volerVers(camDans(B.bornes, 0.02));
    }
  }

  // ======================= Gestes =======================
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
    if (vitesse.distance > 120 && !reduit) {
      _elan = vitesse / 1000;
      _tPrec = _t;
      _demarrer();
    }
  }

  void zoomerEn(Offset p, double f) {
    arreter();
    _cadre = true;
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

  /// Mini-carte : amène ce point du monde au centre de l'écran.
  void centrerSur(Offset monde) {
    arreter();
    _cadre = true;
    cam
      ..x = taille.width / 2 - monde.dx * cam.k
      ..y = taille.height / 2 - monde.dy * cam.k;
    notifyListeners();
  }

  DateTime _derniereTape = DateTime(0);
  void tape(Offset e) {
    final c = toucher(e);
    final maintenant = DateTime.now();
    if (c != null) {
      if (c.type == 'aide') {
        surAide?.call(c.nd);
      } else {
        activerNoeud(c.nd);
      }
    } else if (maintenant.difference(_derniereTape).inMilliseconds < 320) {
      zoomerEnAnime(e, 2.2);
    }
    _derniereTape = maintenant;
  }

  bool estAffiche(Noeud nd) => !(vis.masque[nd.id] ?? false) && !(nd == d.racine && !demarre);

  /// Ce qui est sous le doigt : « ? » d'une question, réponse, puis question ou espèce.
  Cible? toucher(Offset e) {
    final w = cam.versMonde(e), k = cam.k;
    for (final nd in d.noeuds) {
      if (nd.sp != null || !estAffiche(nd) || horsFocus(nd)) continue;
      final p = courant.pos[nd.id]!;
      if (dessin.niveauQ(p.s * k) == 0) continue;
      final b = dessin.boites[nd.id]!;
      final ax = p.x + (b.right - 20) * p.s, r = math.max(20 * p.s, 20 / k);
      if ((Offset(ax, p.y) - w).distance < r) return Cible('aide', nd);
    }
    for (final r in repsPlacees.reversed) {
      final hw = math.max(60 * r.s, 22 / k), hh = math.max(30 * r.s, 22 / k);
      if (w.dx > r.x - hw && w.dx < r.x + hw && w.dy > r.y - 16 * r.s && w.dy < r.y + hh + 14 * r.s) return Cible('rep', r.nd);
    }
    Noeud? meilleur;
    var dmin = double.infinity;
    for (final nd in d.noeuds) {
      if (!estAffiche(nd)) continue;
      final p = courant.pos[nd.id]!;
      final px = p.s * k;
      double rayon;
      if (nd.sp != null) {
        rayon = dessin.niveauF(px) == 0 && arcNd != nd.parent ? 72 * p.s : 60 * p.s * (arcNd == nd.parent ? echelleArcPhoto(px) : facteurFeuille(nd));
      } else {
        final b = dessin.boites[nd.id]!;
        final lx = (w.dx - p.x) / p.s, ly = (w.dy - p.y) / p.s;
        if (dessin.niveauQ(px) > 0 && lx >= b.left && lx <= b.right && ly >= b.top && ly <= b.bottom) return Cible('noeud', nd);
        rayon = 16 * p.s;
      }
      rayon = math.max(rayon, 22 / k);
      final dd = (Offset(p.x, p.y) - w).distance;
      if (dd < rayon && dd < dmin) {
        dmin = dd;
        meilleur = nd;
      }
    }
    return meilleur == null ? null : Cible('noeud', meilleur);
  }

  // ======================= Réponses posées le long des branches =======================
  List<RepPlacee> repsPlacees = [];
  final Map<String, double> _tCur = {};
  final Map<String, (double, double)> _tailleRep = {};

  /// Largeur et hauteur (sous le bourgeon) de l'étiquette d'une réponse, en unités locales.
  (double, double) dimRep(Noeud c) => _tailleRep.putIfAbsent(c.id, () {
    final lg = lignesRep(c);
    final lw = lg.map((l) => l.length).fold(0, math.max) * 7.9 + 20;
    return (math.max(lw, 30), 36 + (lg.length - 1) * 14.5);
  });

  Boite boiteQ(Noeud nd) {
    final p = courant.pos[nd.id]!, s = p.s;
    if (nd.sp != null) return Boite(p.x - 60 * s, p.y - 60 * s, p.x + 60 * s, p.y + 60 * s);
    if (dessin.niveauQ(s * cam.k) == 0) return Boite(p.x - 14 * s, p.y - 14 * s, p.x + 14 * s, p.y + 14 * s);
    final b = dessin.boites[nd.id]!;
    return Boite(p.x + b.left * s, p.y + b.top * s, p.x + b.right * s, p.y + b.bottom * s);
  }

  /// Calcule où se posent les réponses de la question en cours pour cette image (appelé avant chaque dessin).
  void placerReponses() {
    final qCour = questionCourante;
    final out = <RepPlacee>[];
    _lisse = false;
    if (qCour == null || taille.isEmpty) {
      repsPlacees = out;
      return;
    }
    final k = cam.k, m = 8 / k;
    final vx0 = -cam.x / k, vy0 = -cam.y / k, vx1 = vx0 + taille.width / k, vy1 = vy0 + taille.height / k;
    final caches = <Boite>[
      for (final r in rectsInterface?.call() ?? const <Rect>[]) Boite((r.left - cam.x) / k, (r.top - cam.y) / k, (r.right - cam.x) / k, (r.bottom - cam.y) / k),
    ];
    final cartes = <(String, Boite)>[];
    for (final n in d.noeuds) {
      if (n.sp != null || !estAffiche(n) || horsFocus(n) || dessin.niveauQ(courant.pos[n.id]!.s * k) == 0) continue;
      final bq = boiteQ(n);
      if (bq.x1 < vx0 || bq.x0 > vx1 || bq.y1 < vy0 || bq.y0 > vy1) continue;
      cartes.add((n.id, bq));
      caches.add(bq);
    }
    for (final f in d.feuilles) {
      if (!estAffiche(f) || horsFocus(f)) continue;
      final p = courant.pos[f.id]!;
      final dansArc = arcNd != null && f.parent == arcNd;
      if (dessin.niveauF(p.s * k) < 1 && !dansArc) continue;
      final sc = (dansArc ? echelleArc(p.s * k) : facteurFeuille(f)) * p.s;
      final mode = dansArc ? modeArc(f) : '';
      final bf = Boite(p.x - 70 * sc, p.y - 60 * p.s, p.x + 70 * sc, p.y + (mode == 'arc' ? 150 : 60) * sc);
      if (dansArc && mode != 'arc') {
        if (mode == 'arc-d') {
          bf.x1 += 190 * sc;
        } else {
          bf.x0 -= 190 * sc;
        }
      }
      if (bf.x1 < vx0 || bf.x0 > vx1 || bf.y1 < vy0 || bf.y0 > vy1) continue;
      caches.add(bf);
    }
    final poses = <Boite>[];
    final P = qCour;
    final enf = P.enfants.where((c) => estAffiche(c) && (c.sp == null || !aDesFeuilles(P))).toList();
    final bp = boiteQ(P);
    final chem = chemin;
    for (final c in enf) {
      final e = courant.aret[c.id]!;
      var s = math.max(math.max(courant.rep[c.id]!.s, courant.pos[P.id]!.s * 0.9), 0.9 / k);
      final (repW, repBas) = dimRep(c);
      const repHaut = 15.0;
      final bc = boiteQ(c);
      (List<double>, Boite, double, bool)? choix; // point (x, y, t), boîte, facteur, posée à côté
      for (final f in const [1.0, 0.8]) {
        if (choix != null) break;
        final hw = repW * s * f / 2, hh = (repHaut + repBas) * s * f / 2, dyb = (repBas - repHaut) * s * f / 2;
        for (var i = 1; i < 48; i++) {
          final t = i / 48, q = bezier(e, t);
          final b = Boite(q[0] - hw, q[1] + dyb - hh, q[0] + hw, q[1] + dyb + hh);
          if (!(b.x0 > vx0 + m && b.x1 < vx1 - m && b.y0 > vy0 + m && b.y1 < vy1 - m)) continue;
          if (cartes.any((x) => x.$1 != P.id && x.$2.contient(q[0], q[1]))) break;
          if (b.chevauche(bc) || b.chevauche(bp)) continue;
          if (caches.any(b.chevauche) || poses.any(b.chevauche)) continue;
          choix = ([q[0], q[1], t], b, f, false);
          break;
        }
      }
      double? lx, ly;
      if (choix == null) {
        // Pas de place sur la branche : on pose la réponse tout contre le bout de SA branche (là où elle
        // entre dans la carte suivante), jamais sur une branche sœur, et on l'y relie par un trait fin.
        var ancre = bezier(e, 1);
        for (var i = 1; i <= 48; i++) {
          final q = bezier(e, i / 48);
          if (bc.contient(q[0], q[1])) {
            ancre = bezier(e, math.max(0, (i - 1) / 48));
            break;
          }
        }
        final g = 6 / k, sp2 = s * 0.75, hw2 = repW * sp2 / 2, hh2 = (repHaut + repBas) * sp2 / 2, dyb2 = (repBas - repHaut) * sp2 / 2;
        // branches à ne pas recouvrir : les sœurs et celle qui arrive sur la question
        final autres = <List<double>>[
          for (final o in P.enfants)
            if (o != c && estAffiche(o) && courant.aret[o.id] != null)
              for (var i = 2; i < 40; i++) bezier(courant.aret[o.id]!, i / 40),
          if (courant.aret[P.id] != null)
            for (var i = 2; i < 40; i++) bezier(courant.aret[P.id]!, i / 40),
        ];
        final cands = <List<double>>[]; // centre de la boîte
        for (final dx in const [-1, 0, 1]) {
          for (final dy in const [-1, 0, 1]) {
            if (dx == 0 && dy == 0) continue;
            cands.add([ancre[0] + dx * (hw2 + g), ancre[1] + dy * (hh2 + g)]);
          }
        }
        cands.sort((a, b) => (math.pow(a[0] - ancre[0], 2) + math.pow(a[1] - ancre[1], 2)).compareTo(math.pow(b[0] - ancre[0], 2) + math.pow(b[1] - ancre[1], 2)));
        for (final c2 in cands) {
          final b2 = Boite(c2[0] - hw2, c2[1] - hh2, c2[0] + hw2, c2[1] + hh2);
          if (!(b2.x0 > vx0 + m && b2.x1 < vx1 - m && b2.y0 > vy0 + m && b2.y1 < vy1 - m)) continue;
          if (b2.chevauche(bp) || b2.chevauche(bc) || caches.any(b2.chevauche) || poses.any(b2.chevauche)) continue;
          if (autres.any((q) => b2.contient(q[0], q[1]))) continue;
          choix = ([c2[0], c2[1] - dyb2, -1], b2, 0.75, true);
          lx = ancre[0];
          ly = ancre[1];
          break;
        }
      }
      if (choix == null) {
        _tCur.remove(c.id);
        continue; // pas de place : la réponse se cache
      }
      s *= choix.$3;
      poses.add(choix.$2);
      final alpha = opaciteApparition(P, c);
      if (choix.$4) {
        _tCur.remove(c.id);
        out.add(RepPlacee(c, choix.$1[0], choix.$1[1], s, alpha, chem.contains(c.id), lx: lx, ly: ly));
        continue;
      }
      final cible = choix.$1[2], prec = _tCur[c.id];
      var tc = prec == null ? cible : prec + (cible - prec) * 0.3;
      if ((cible - tc).abs() < 0.002) {
        tc = cible;
      } else {
        _lisse = true;
      }
      _tCur[c.id] = tc;
      final qa = bezier(e, tc);
      out.add(RepPlacee(c, qa[0], qa[1], s, alpha, chem.contains(c.id)));
    }
    if (_lisse) _demarrer();
    repsPlacees = out;
  }

  /// Étiquettes des espèces en arc : toujours lisibles (noms ≈ 14 px).
  // ======================= Taille des photos d'espèces =======================
  final _places = Expando<Map<String, double>>();

  /// Agrandissement de la photo d'une espèce (1 à 3) : elle occupe la place libre autour d'elle
  /// (moins de vide entre les ronds quand on zoome). Calculé une fois par disposition.
  double facteurFeuille(Noeud nd) {
    final B = dispos.get(nomDispo);
    final m = _places[B] ??= _calculerPlaces(B);
    return m[nd.id] ?? 1;
  }

  Map<String, double> _calculerPlaces(Disposition B) {
    final F = d.feuilles, m = <String, double>{};
    final xs = [for (final f in F) B.pos[f.id]!.x], ys = [for (final f in F) B.pos[f.id]!.y];
    for (var i = 0; i < F.length; i++) {
      var dmin = double.infinity;
      for (var j = 0; j < F.length; j++) {
        if (i == j) continue;
        final dx = xs[i] - xs[j], dy = ys[i] - ys[j], dd = dx * dx + dy * dy;
        if (dd < dmin) dmin = dd;
      }
      final s = B.pos[F[i].id]!.s;
      m[F[i].id] = (0.42 * math.sqrt(dmin) / (48 * s)).clamp(1.0, 3.0);
    }
    return m;
  }

  /// Photos des espèces en arc : grossies comme les noms, mais au plus ×2.
  double echelleArcPhoto(double px) => math.min(2.0, echelleArc(px));

  double echelleArc(double px) => math.min(2.6, math.max(1, 16.5 / (19 * px)));

  String modeArc(Noeud f) {
    final p = courant.pos[f.id]!, q = courant.pos[f.parent!.id]!;
    final ca = math.cos(math.atan2(p.y - q.y, p.x - q.x));
    return ca > 0.55
        ? 'arc-d'
        : ca < -0.55
        ? 'arc-g'
        : 'arc';
  }

  /// Position à l'écran de la première question (bouton « Démarrer »).
  Offset positionRacine() {
    final P = courant.pos[d.racine.id]!;
    return cam.versEcran(P.x, P.y);
  }
}

/// Lignes du texte d'une réponse (au plus 3).
List<String> lignesRep(Noeud c) {
  var lg = couper(c.court ?? '', 14);
  if (lg.length > 3) lg = [...lg.sublist(0, 2), lg.sublist(2).join(' ')];
  return lg;
}

/// Gigue d'un « ? » (u : position dans le cycle de 2,6 s) : rotation (radians) et échelle.
(double, double) gigue(double u) {
  const K = [
    [0.0, 0.0, 1.0],
    [.06, -14.0, 1.1],
    [.12, 11.0, 1.1],
    [.18, -8.0, 1.06],
    [.24, 5.0, 1.03],
    [.30, 0.0, 1.0],
    [1.0, 0.0, 1.0],
  ];
  u %= 1;
  var i = 0;
  while (K[i + 1][0] < u) {
    i++;
  }
  final a = K[i], b = K[i + 1], f = (u - a[0]) / (b[0] - a[0]), e = f < .5 ? 2 * f * f : 1 - math.pow(-2 * f + 2, 2) / 2;
  return ((a[1] + (b[1] - a[1]) * e) * math.pi / 180, a[2] + (b[2] - a[2]) * e);
}

class Glisse {
  final Noeud nd;
  final List<double> e, b0, b1;
  final Offset s0, s1;
  final double k0, k1, cx, cy, recul, duree, t0;
  double u = 0;
  Glisse(this.nd, this.e, this.s0, this.s1, this.b0, this.b1, this.k0, this.k1, this.cx, this.cy, this.recul, this.duree, this.t0);
}

double _cosh(double v) => (math.exp(v) + math.exp(-v)) / 2;
double _sinh(double v) => (math.exp(v) - math.exp(-v)) / 2;
double _tanh(double v) => _sinh(v) / _cosh(v);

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
            onLongPressStart: (e) => c.debutApercu(e.localPosition),
            onLongPressEnd: (_) => c.finApercu(),
            onLongPressCancel: c.finApercu,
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
  void paint(Canvas canvas, Size size) {
    c.placerReponses();
    c.dessin.dessiner(canvas, size, c);
  }

  @override
  bool shouldRepaint(covariant Peintre old) => false;
}
