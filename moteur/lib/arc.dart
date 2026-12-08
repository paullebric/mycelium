// Arc des espèces finales : autour d'une question qui mène à plusieurs espèces (dispositionArc de app.js).
import 'dart:math' as math;

import 'disposition.dart';
import 'modele.dart';

bool aDesFeuilles(Noeud? nd) => nd != null && nd.sp == null && nd.enfants.where((c) => c.sp != null).length >= 2;

/// [zw], [zh] : taille de la zone utile de la carte (pour les proportions de l'ellipse).
Disposition dispositionArc(Donnees d, Disposition B, Noeud nd, double zw, double zh) {
  final L = B.copie();
  final P = B.pos[nd.id]!;
  final par = nd.parent != null ? B.pos[nd.parent!.id]! : Pos(0, 0, 1);
  final fs = nd.enfants.where((c) => c.sp != null).toList(), n = fs.length;
  final dir = math.sqrt(math.pow(P.x - par.x, 2) + math.pow(P.y - par.y, 2)) > 1 ? math.atan2(P.y - par.y, P.x - par.x) : -math.pi / 2;
  const s = tailleF;
  const pas = 205 * s;
  final ratio = math.max(0.7, math.min(1.6, 0.8 * zw / math.max(200, zh - 60)));
  final plein = n >= 4;
  final span = plein ? math.pi * 2 * (n - 1) / n : math.max(0.5, (n - 1) * 0.55);
  final rmin = 150 * P.s + 115 * s;
  var r = math.max(rmin, n > 1 ? pas * (n - 1) / span : 0.0), rx = r, ry = r;
  if (plein) {
    final somme = pas * n / math.pi;
    ry = math.max(rmin * 0.75, somme / (1 + ratio));
    rx = math.max(rmin, ry * ratio);
  }
  // sous-questions : l'arc laisse libre le secteur de leur branche
  const tour = math.pi * 2;
  double norm(double x) {
    x %= tour;
    return x < 0 ? x + tour : x;
  }

  final exclus = <(double, double)>[];
  for (final c in nd.enfants) {
    if (c.sp != null) continue;
    final angs = <double>[];
    void m(Noeud q) {
      final Q = B.pos[q.id]!;
      if (math.sqrt(math.pow(Q.x - P.x, 2) + math.pow(Q.y - P.y, 2)) > 1) angs.add(math.atan2(Q.y - P.y, Q.x - P.x));
      if (q.sp == null) q.enfants.forEach(m);
    }

    m(c);
    if (angs.isEmpty) continue;
    final a0 = angs[0];
    double lo = 0, hi = 0;
    for (final x in angs) {
      final dd = math.atan2(math.sin(x - a0), math.cos(x - a0));
      lo = math.min(lo, dd);
      hi = math.max(hi, dd);
    }
    exclus.add((norm(a0 + lo - 0.3), hi - lo + 0.6));
  }
  Map<String, double>? angles;
  if (exclus.isNotEmpty && n > 0) {
    const pasA = tour / 720;
    final libres = <double>[], depart = norm(dir + math.pi);
    for (var j = 0; j < 720; j++) {
      final x0 = norm(depart + j * pasA);
      if (!exclus.any((e) => norm(x0 - e.$1) < e.$2)) libres.add(depart + j * pasA);
    }
    if (libres.length * pasA >= n * 0.35) {
      double cle(Noeud u) {
        final pu = B.pos[u.id]!;
        return norm(math.atan2(pu.y - P.y, pu.x - P.x) - depart);
      }

      final ordre = [...fs]..sort((u, v) => cle(u).compareTo(cle(v)));
      angles = {};
      for (var i = 0; i < ordre.length; i++) {
        angles[ordre[i].id] = libres[math.min(libres.length - 1, ((i + 0.5) / n * libres.length).floor())];
      }
      if (!plein) {
        r = math.max(rmin, r * 0.8);
        rx = ry = r;
      }
    }
  }
  for (var i = 0; i < n; i++) {
    final f = fs[i];
    var a = angles != null ? angles[f.id]! : dir + (n > 1 ? (i - (n - 1) / 2) * span / (n - 1) : 0);
    final x = P.x + math.cos(a) * rx, y = P.y + math.sin(a) * ry;
    a = math.atan2(y - P.y, x - P.x);
    final b = B.pos[f.id]!;
    L.pos[f.id] = Pos(x, y, s, r: b.r, a: b.a, d: math.pi / 2);
    final c1 = [P.x + math.cos(dir) * r * 0.35, P.y + math.sin(dir) * r * 0.35], c2 = [P.x + math.cos(a) * r * 0.6, P.y + math.sin(a) * r * 0.6];
    final e = [P.x, P.y, c1[0], c1[1], c2[0], c2[1], x, y];
    L.aret[f.id] = e;
    final mm = bezier(e, 0.55);
    L.rep[f.id] = Rep(mm[0], mm[1], math.max(P.s, s * 0.85));
  }
  for (final p in d.paires) {
    final A = L.pos['sp:${p.a}']!, Bp = L.pos['sp:${p.b}']!;
    if (identical(A, B.pos['sp:${p.a}']) && identical(Bp, B.pos['sp:${p.b}'])) continue;
    final mm = [(A.x + Bp.x) / 2, (A.y + Bp.y) / 2], h = L.hub([A.x, A.y], [Bp.x, Bp.y]);
    L.sos[p.cle] = [A.x, A.y, lerp(mm[0], h[0], .5), lerp(mm[1], h[1], .5), Bp.x, Bp.y];
  }
  L.arc = nd.id;
  return L;
}
