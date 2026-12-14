// Dispositions de la carte (radiale, éventail, bouquets, horizontale).
// Port fidèle de la partie « Dispositions » de src/app.js : mêmes positions au dixième près
// (vérifié par test/disposition_test.dart contre les positions calculées par le site).
import 'dart:math' as math;

import 'modele.dart';

class Pos {
  double x, y, s, r, a, d;
  Pos(this.x, this.y, this.s, {this.r = 0, this.a = 0, this.d = 0});
}

class Rep {
  final double x, y, s;
  Rep(this.x, this.y, this.s);
}

class Bornes {
  final double x, y, w, h;
  const Bornes(this.x, this.y, this.w, this.h);
}

class Disposition {
  final String nom;
  final Map<String, Pos> pos;
  final Map<String, List<double>> aret; // courbe de Bézier cubique : x0 y0 x1 y1 x2 y2 x3 y3
  final double r, rc, r2, rp, r3; // rp : cercle pointillé du pack ; r3 : anneau de ses espèces
  final bool plein;
  /// Carte de marée : rayons des limites des anneaux, du bord intérieur de la zone 1 au bord extérieur de la zone 4.
  final List<double>? anneaux;
  final List<double> Function(List<double> a, List<double> b) hub;
  final List<double> Function(Noeud nd)? region;
  late Bornes bornes;
  final Map<String, Rep> rep = {}, reg = {};
  final Map<String, List<double>> sos = {}; // quadratique : xA yA xC yC xB yB
  String? arc; // question dont les espèces sont disposées en arc (géométrie dérivée)
  Disposition(
    this.nom,
    this.pos,
    this.aret, {
    this.r = 0,
    this.rc = 0,
    this.r2 = 0,
    this.rp = 0,
    this.r3 = 0,
    this.plein = false,
    this.anneaux,
    required this.hub,
    this.region,
  });

  /// Copie (les tables sont copiées, pas leurs éléments, qui ne sont jamais modifiés après le calcul).
  Disposition copie({double? rc}) {
    final c = Disposition(nom, Map.of(pos), Map.of(aret), r: r, rc: rc ?? this.rc, r2: r2, rp: rp, r3: r3, plein: plein, anneaux: anneaux, hub: hub, region: region)
      ..bornes = bornes;
    c.rep.addAll(rep);
    c.reg.addAll(reg);
    c.sos.addAll(sos);
    c.arc = arc;
    return c;
  }
}

/// Géométrie intermédiaire entre deux dispositions (animations : arc, changement de disposition).
Disposition interpoler(Disposition A, Disposition B, double t) {
  if (t >= 1) return B;
  var rc = lerp(A.rc, B.rc, t);
  if (A.rc == 0 || B.rc == 0) rc = t < .5 ? A.rc : B.rc;
  final rp = A.rp > 0 && B.rp > 0 ? lerp(A.rp, B.rp, t) : (t < .5 ? A.rp : B.rp);
  final R = Disposition(B.nom, {}, {}, r: B.r, rc: rc, r2: B.r2, rp: rp, r3: B.r3, plein: B.plein, anneaux: B.anneaux, hub: B.hub, region: B.region)..bornes = B.bornes;
  R.arc = B.arc;
  B.pos.forEach((k, b) {
    final a = A.pos[k]!;
    final dd = math.atan2(math.sin(b.d - a.d), math.cos(b.d - a.d));
    R.pos[k] = Pos(lerp(a.x, b.x, t), lerp(a.y, b.y, t), lerp(a.s, b.s, t), r: b.r, a: b.a, d: a.d + dd * t);
  });
  B.aret.forEach((k, eb) {
    final ea = A.aret[k]!;
    R.aret[k] = [for (var i = 0; i < 8; i++) lerp(ea[i], eb[i], t)];
  });
  B.rep.forEach((k, rb) {
    final ra = A.rep[k]!;
    R.rep[k] = Rep(lerp(ra.x, rb.x, t), lerp(ra.y, rb.y, t), lerp(ra.s, rb.s, t));
  });
  B.reg.forEach((k, gb) {
    final ga = A.reg[k];
    R.reg[k] = ga == null ? gb : Rep(lerp(ga.x, gb.x, t), lerp(ga.y, gb.y, t), lerp(ga.s, gb.s, t));
  });
  B.sos.forEach((k, sb) {
    final sa = A.sos[k]!;
    R.sos[k] = [for (var j = 0; j < 6; j++) lerp(sa[j], sb[j], t)];
  });
  return R;
}

const espF = 165.0, tailleF = 1.4;
double lerp(double a, double b, double t) => a + (b - a) * t;
List<double> polaire(double a, double r) => [math.cos(a) * r, math.sin(a) * r];
double _min(Iterable<double> v) => v.reduce(math.min);
double _max(Iterable<double> v) => v.reduce(math.max);

const nomsDispositions = {'radial': 'Radiale', 'eventail': 'Éventail', 'bouquets': 'Carte mentale (bouquets)', 'horizontal': 'Arbre horizontal'};

class Dispositions {
  final Donnees d;
  final Map<String, Disposition> _calc = {};

  /// Espèces voisines d'un même anneau décalées une sur deux vers l'intérieur / l'extérieur :
  /// deux fois plus de place pour chaque photo (l'app). Sans : disposition identique au site (tests).
  final bool quinconce;

  /// Carte de marée : chaque espèce est posée sur l'anneau de sa zone (1 à 4).
  final bool maree;
  Dispositions(this.d, {this.quinconce = false, this.maree = false});

  /// Écart entre deux anneaux de marée.
  static const pasMaree = 340.0;

  Disposition get(String nom) => _calc[nom] ??= switch (nom) {
    'radial' => _quinconce(polaire_(-math.pi / 2, math.pi * 1.5, 'radial')),
    'eventail' => _quinconce(polaire_(-math.pi * 0.6, math.pi * 0.6, 'eventail')),
    'bouquets' => horizontale(true),
    _ => horizontale(false),
  };

  Disposition _quinconce(Disposition L) {
    if (!quinconce || maree) return L;
    final parite = <int, int>{};
    for (final f in d.feuilles) {
      final p = L.pos[f.id]!;
      final anneau = p.r.round(), k = parite[anneau] = (parite[anneau] ?? 0) + 1;
      final dr = (k.isEven ? 1 : -1) * 62 * p.s;
      final dx = math.cos(p.a) * dr, dy = math.sin(p.a) * dr;
      p
        ..x += dx
        ..y += dy
        ..r += dr;
      final e = L.aret[f.id];
      if (e != null) {
        e[4] += dx;
        e[5] += dy;
        e[6] = p.x;
        e[7] = p.y;
      }
    }
    for (final p in d.paires) {
      final A = L.pos['sp:${p.a}']!, B = L.pos['sp:${p.b}']!;
      final m = [(A.x + B.x) / 2, (A.y + B.y) / 2], h = L.hub([A.x, A.y], [B.x, B.y]);
      L.sos[p.cle] = [A.x, A.y, lerp(m[0], h[0], .5), lerp(m[1], h[1], .5), B.x, B.y];
    }
    return L;
  }

  Disposition polaire_(double amin, double amax, String nom) {
    final noeuds = d.noeuds;
    final etendueA = amax - amin, plein = etendueA >= math.pi * 2 - 1e-6;
    const ecartC = 470.0, ecartS = 560.0;
    double R = 1400, rc = 0, r2 = 0, rp = 0, r3 = 0, utot = 0;
    var uw = (d.u0, d.uTot0);
    for (var it = 0; it < 4; it++) {
      rc = R + ecartC;
      r2 = rc + ecartS;
      rp = d.nbPack > 0 ? r2 + ecartC : r2; // 2e cercle pointillé, puis anneau du pack
      r3 = d.nbPack > 0 ? rp + ecartS : r2;
      uw = d.nbSec > 0 ? d.calculerU(R / r2, R / r3) : (d.u0, d.uTot0);
      utot = plein ? uw.$2 + 2.6 : uw.$2;
      R = math.max(1400, (utot * espF) / etendueA);
    }
    if (d.nbSec == 0) rc = r2 = rp = r3 = R;
    final uu = uw.$1;
    final hSmax = _max(noeuds.map((n) => (n.aPrinc || n.sp != null || !n.aNP) ? 0.0 : n.hS!.toDouble()).followedBy([1.0]));
    final pasS = (r2 - rc - 120) / (hSmax + 0.5);
    final hPmax = _max(noeuds.map((n) => (n.sp != null || n.aNP) ? 0.0 : n.h.toDouble()).followedBy([1.0]));
    final pasP = (r3 - rp - 120) / (hPmax + 0.5);
    final pos = <String, Pos>{}, aret = <String, List<double>>{};
    for (final nd in noeuds) {
      final u = nd.sp != null ? uu[nd.iF] : (uu[nd.f0] + uu[nd.f1]) / 2;
      final a = plein ? amin + u / utot * etendueA : amin + (u / uw.$2) * etendueA;
      double r;
      if (nd.prof == 0) {
        r = 0;
      } else if (nd.sp != null && maree) {
        r = R + ((nd.sp!.zone ?? 1).clamp(1, 4) - 1) * math.max(pasMaree, R * .14);
      } else if (nd.sp != null) {
        r = nd.pk
            ? r3
            : nd.sec
            ? r2
            : R;
      } else if (nd.aPrinc) {
        r = R * (0.24 + 0.76 * (1 - nd.hP! / d.hpRacine));
      } else {
        r = nd.aNP ? r2 - nd.hS! * pasS : r3 - nd.h * pasP; // au-delà du cercle des principaux, ou de celui du pack
      }
      final p = polaire(a, r);
      double s;
      if (nd.sp != null) {
        s = tailleF;
      } else if (nd.prof == 0) {
        s = R * 0.24 / 150;
      } else {
        final arc = (uu[nd.f1] - uu[nd.f0] + 1.3) / utot * etendueA * r;
        s = math.max(0.3, math.min(math.min(arc / 290, (R * 0.76 / d.hpRacine) / 220), 2.6));
      }
      pos[nd.id] = Pos(p[0], p[1], s, r: r, a: a, d: a);
    }
    for (final nd in noeuds) {
      final par = nd.parent;
      if (par == null) continue;
      final P = pos[par.id]!, C = pos[nd.id]!;
      if (par.prof == 0) {
        final rm0 = P.r + (C.r - P.r) * 0.5;
        final d1 = polaire(C.a, rm0 * 0.4), d2 = polaire(C.a, rm0);
        aret[nd.id] = [P.x, P.y, d1[0], d1[1], d2[0], d2[1], C.x, C.y];
        continue;
      }
      var dmin = _min(par.enfants.map((c) => pos[c.id]!.r - P.r));
      dmin = math.max(dmin, 40);
      final c1 = polaire(P.a, P.r + dmin * 0.45), c2 = polaire(C.a, math.min(C.r - 1, P.r + dmin * 0.95));
      aret[nd.id] = [P.x, P.y, c1[0], c1[1], c2[0], c2[1], C.x, C.y];
    }
    final rr = R, rr2 = r2, rr3 = r3;
    return _finaliser(
      Disposition(
        nom,
        pos,
        aret,
        r: R,
        rc: d.nbSec > 0 ? rc : 0,
        r2: r2,
        rp: d.nbPack > 0 ? rp : 0,
        r3: r3,
        plein: plein,
        anneaux: maree ? [for (var i = 0; i <= 4; i++) R + (i - 0.5) * math.max(pasMaree, R * .14)] : null,
        hub: (a, b) => [0, 0],
        region: (nd) {
          final P = pos[nd.id]!;
          return polaire(
            P.a,
            lerp(
              P.r,
              nd.aPrinc
                  ? rr
                  : nd.aNP
                  ? rr2
                  : rr3,
              0.5,
            ),
          );
        },
      ),
    );
  }

  Disposition horizontale(bool bouquet) {
    final noeuds = d.noeuds, feuilles = d.feuilles, U = d.u0, utot = d.uTot0;
    final col = bouquet ? 330.0 : 360.0, esp = bouquet ? 140.0 : espF;
    final pos = <String, Pos>{}, aret = <String, List<double>>{}, cote = <String, int>{};
    var coupe = -1;
    if (bouquet) {
      int? meilleurK;
      double meilleurScore = double.infinity;
      for (var k = 1; k < feuilles.length; k++) {
        final traverse = noeuds.where((nd) => nd.sp == null && nd.f0 < k && nd.f1 >= k).length;
        final score = traverse * 6 + (U[k] - (utot - U[k])).abs() / 4;
        if (meilleurK == null || score < meilleurScore) {
          meilleurK = k;
          meilleurScore = score;
        }
      }
      coupe = meilleurK!;
    }
    for (final nd in noeuds) {
      if (!bouquet) {
        cote[nd.id] = 1;
      } else if (nd.f1 < coupe) {
        cote[nd.id] = -1;
      } else if (nd.f0 >= coupe) {
        cote[nd.id] = 1;
      } else {
        cote[nd.id] = 0;
      }
    }
    final yF = <String, double>{};
    if (bouquet) {
      final hg = U[coupe - 1] - U[0], hd = U[feuilles.length - 1] - U[coupe];
      for (final f in feuilles.sublist(0, coupe)) {
        yF[f.id] = (U[f.iF] - U[0] - hg / 2) * esp;
      }
      for (final f in feuilles.sublist(coupe)) {
        yF[f.id] = (U[f.iF] - U[coupe] - hd / 2) * esp;
      }
    } else {
      for (final f in feuilles) {
        yF[f.id] = U[f.iF] * esp;
      }
    }
    double yNoeud(Noeud nd) {
      if (nd.sp != null) return yF[nd.id]!;
      final ys = nd.enfants.where((c) => !bouquet || cote[c.id] == cote[nd.id] || cote[nd.id] == 0).map(yNoeud).toList();
      return (_min(ys) + _max(ys)) / 2;
    }

    int nbTronc(Noeud nd) {
      var n = 0;
      var a = nd.parent;
      while (a != null) {
        if (cote[a.id] == 0) n++;
        a = a.parent;
      }
      return n;
    }

    for (final nd in noeuds) {
      final c = cote[nd.id]!;
      double x;
      if (!bouquet) {
        x = nd.sp != null ? d.profMaxRacine * col : nd.prof * col;
      } else if (c == 0) {
        x = 0;
      } else {
        x = c * (nd.prof - nbTronc(nd) + 1) * col;
      }
      final y = yNoeud(nd);
      double s;
      if (nd.sp != null) {
        s = esp / 150;
      } else if (nd.prof == 0) {
        s = 2.2;
      } else {
        s = math.max(0.3, math.min(math.min(((U[nd.f1] - U[nd.f0] + 1) * esp) / 300, col / 290), 2.6));
      }
      pos[nd.id] = Pos(x, y, s, d: c < 0 ? math.pi : 0);
    }
    if (bouquet) {
      for (final nd in noeuds) {
        if (cote[nd.id] == 0 && nd.parent != null) pos[nd.id]!.y = lerp(pos[nd.parent!.id]!.y, pos[nd.id]!.y, 0.6);
      }
      for (final nd in noeuds) {
        if (cote[nd.id] == 0) pos[nd.id]!.s = math.min(pos[nd.id]!.s, nd.prof == 0 ? 2.2 : 1.6);
      }
      for (final nd in noeuds) {
        if (nd.sp != null) continue;
        final fs = nd.enfants.where((c) => c.sp != null).toList();
        if (fs.isEmpty) continue;
        final P = pos[nd.id]!;
        final dmax = _max(fs.map((c) => (pos[c.id]!.y - P.y).abs()));
        final R = math.max(col * 0.95, dmax * 1.12 + 60);
        for (final c in fs) {
          final C = pos[c.id]!, dy = C.y - P.y, sg = (cote[c.id] == 0 ? 1 : cote[c.id]!);
          C.x = P.x + sg * math.sqrt(math.max(0, R * R - dy * dy));
        }
      }
    }
    for (final nd in noeuds) {
      if (nd.parent == null) continue;
      final P = pos[nd.parent!.id]!, C = pos[nd.id]!;
      if (bouquet && nd.sp != null) {
        aret[nd.id] = [P.x, P.y, lerp(P.x, C.x, .45), P.y + (C.y - P.y) * .2, lerp(P.x, C.x, .7), C.y, C.x, C.y];
      } else if (bouquet && cote[nd.id] == 0) {
        aret[nd.id] = [P.x, P.y, P.x, lerp(P.y, C.y, .5), C.x, lerp(P.y, C.y, .5), C.x, C.y];
      } else {
        final mx = (P.x + C.x) / 2;
        aret[nd.id] = [P.x, P.y, mx, P.y, mx, C.y, C.x, C.y];
      }
    }
    return _finaliser(
      Disposition(
        bouquet ? 'bouquets' : 'horizontal',
        pos,
        aret,
        hub: (a, b) {
          final dd = (a[1] - b[1]).abs();
          if (bouquet && a[0] * b[0] < 0) return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 300];
          final sg = bouquet && a[0] < 0 ? -1 : 1;
          final bord = sg > 0 ? math.min(a[0], b[0]) : math.max(a[0], b[0]);
          return [bord - sg * (dd * 0.35 + 120), (a[1] + b[1]) / 2];
        },
      ),
    );
  }

  Disposition _finaliser(Disposition L) {
    final noeuds = d.noeuds;
    var x0 = double.infinity, y0 = double.infinity, x1 = -double.infinity, y1 = -double.infinity;
    for (final nd in noeuds) {
      final p = L.pos[nd.id]!, m = 150 * p.s;
      x0 = math.min(x0, p.x - m);
      y0 = math.min(y0, p.y - m);
      x1 = math.max(x1, p.x + m);
      y1 = math.max(y1, p.y + m);
    }
    L.bornes = Bornes(x0, y0, x1 - x0, y1 - y0);
    // taille des cartes de question limitée par la distance aux voisins
    for (final nd in noeuds.where((n) => n.sp == null)) {
      final P = L.pos[nd.id]!;
      var dq = double.infinity, df = double.infinity;
      for (final o in noeuds) {
        if (o == nd) continue;
        final Q = L.pos[o.id]!;
        final dd = math.sqrt(math.pow(Q.x - P.x, 2) + math.pow((Q.y - P.y) * 2.2, 2));
        if (o.sp != null) {
          df = math.min(df, dd);
        } else {
          dq = math.min(dq, dd - 140 * Q.s * 0.5);
        }
      }
      P.s = math.max(0.25, math.min(math.min(P.s, dq / 140), (df - 90) / 135));
    }
    // étiquettes de réponse : point sur l'arête
    for (final nd in noeuds) {
      if (nd.parent == null) continue;
      final e = L.aret[nd.id]!;
      var t = 0.5;
      if (nd.sp != null) {
        final C = L.pos[nd.id]!, marge = (L.r > 0 ? 150 : 135) * C.s;
        t = 0.3;
        for (var tt = 0.85; tt >= 0.3; tt -= 0.02) {
          final q = bezier(e, tt);
          if (math.sqrt(math.pow(q[0] - C.x, 2) + math.pow(q[1] - C.y, 2)) >= marge) {
            t = tt;
            break;
          }
        }
      }
      final xy = bezier(e, t);
      var sr = math.min(L.pos[nd.id]!.s, L.pos[nd.parent!.id]!.s) * (nd.sp != null ? 1 : 1.05);
      if (nd.sp == null) sr = math.max(sr, L.pos[nd.parent!.id]!.s * 0.9);
      L.rep[nd.id] = Rep(xy[0], xy[1], sr);
    }
    // régions (groupes nommés)
    for (final nd in noeuds) {
      if (nd.groupe == null) continue;
      List<double> p;
      if (L.region != null) {
        p = L.region!(nd);
      } else {
        double sx = 0, sy = 0;
        var n = 0;
        for (var i = nd.f0; i <= nd.f1; i++) {
          final q = L.pos[d.feuilles[i].id]!;
          sx += q.x;
          sy += q.y;
          n++;
        }
        final P = L.pos[nd.id]!;
        p = [lerp(P.x, sx / n, 0.5), lerp(P.y, sy / n, 0.5)];
      }
      L.reg[nd.id] = Rep(p[0], p[1], (0.7 + math.sqrt(nd.nF) * 0.38) * (nd.prof <= 2 ? 1.3 : 1));
    }
    for (final p in d.paires) {
      final A = L.pos['sp:${p.a}']!, B = L.pos['sp:${p.b}']!;
      final m = [(A.x + B.x) / 2, (A.y + B.y) / 2], h = L.hub([A.x, A.y], [B.x, B.y]);
      L.sos[p.cle] = [A.x, A.y, lerp(m[0], h[0], .5), lerp(m[1], h[1], .5), B.x, B.y];
    }
    return L;
  }
}

List<double> bezier(List<double> e, double t) {
  final mt = 1 - t, a = mt * mt * mt, b = 3 * mt * mt * t, c = 3 * mt * t * t, dd = t * t * t;
  return [a * e[0] + b * e[2] + c * e[4] + dd * e[6], a * e[1] + b * e[3] + c * e[5] + dd * e[7]];
}
