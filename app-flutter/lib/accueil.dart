// Avertissement d'ouverture, tutoriel guidé (première ouverture, relançable), effets du carnet.
// Reprend src/app.js (ouvrirAvert, ETAPES_TUTO, lancerTuto, placerTuto, fxMycelium, fxChapeaux).
import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/scheduler.dart';
import 'package:material_ui/material_ui.dart';

import 'ecran.dart' show IconeStatut;
import 'panneaux.dart' show toucher, ouvrirLien;
import 'style.dart';

// ======================= Avertissement =======================

class Avertissement extends StatefulWidget {
  final int nbEspeces;
  final bool masque; // « Ne plus m'avertir » déjà coché
  final void Function(bool nePlus) fermer;
  const Avertissement({super.key, required this.nbEspeces, required this.masque, required this.fermer});
  @override
  State<Avertissement> createState() => _AvertissementState();
}

class _AvertissementState extends State<Avertissement> {
  late bool nePlus = widget.masque;
  @override
  Widget build(BuildContext context) {
    final mq = MediaQuery.of(context);
    final reduit = mq.disableAnimations;
    const methode = [
      'Cueillir le pied entier, base comprise',
      'Ne pas mélanger les espèces dans le panier',
      'Observer chapeau, dessous, pied, odeur',
      'Faire vérifier avant toute consommation',
    ];
    return Positioned.fill(
      child: Material(
        color: nuit,
        child: SingleChildScrollView(
          padding: EdgeInsets.fromLTRB(18, 26 + mq.padding.top, 18, 24 + mq.padding.bottom),
          child: Center(
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 420),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  // le mycélium se dessine au-dessus du logo
                  SizedBox(
                    height: 70,
                    child: TweenAnimationBuilder<double>(
                      tween: Tween(begin: reduit ? 1 : 0, end: 1),
                      duration: const Duration(milliseconds: 1600),
                      curve: Curves.easeOutCubic,
                      builder: (_, t, _) => CustomPaint(painter: _MyceliumLogo(t)),
                    ),
                  ),
                  Center(
                    child: Text.rich(
                      TextSpan(
                        text: 'mycélium',
                        style: serif_(38, hauteur: 1.1),
                        children: [TextSpan(text: '.', style: serif_(38, couleur: menthe, hauteur: 1.1))],
                      ),
                    ),
                  ),
                  const SizedBox(height: 6),
                  Text(
                    'CARTE D\'IDENTIFICATION · ${widget.nbEspeces} ESPÈCES',
                    textAlign: TextAlign.center,
                    style: mono_(11, couleur: gris, poids: FontWeight.w500, espacement: .12),
                  ),
                  const SizedBox(height: 22),
                  // encart d'alerte
                  Apparition(
                    child: Container(
                      padding: const EdgeInsets.all(14),
                      decoration: BoxDecoration(
                        color: vermillon.withValues(alpha: .09),
                        borderRadius: BorderRadius.circular(16),
                        border: Border.all(color: vermillon.withValues(alpha: .45)),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(
                            children: [
                              IconeStatut('mortel', 30),
                              const SizedBox(width: 10),
                              Text('OUTIL PÉDAGOGIQUE', style: mono_(11, couleur: vermillon, poids: FontWeight.w700, espacement: .12)),
                            ],
                          ),
                          const SizedBox(height: 10),
                          Text('Ne mangez jamais un champignon sur la base de cette carte.', style: serif_(19, italique: false, hauteur: 1.25)),
                          const SizedBox(height: 6),
                          Text(
                            'Faites vérifier toute récolte par un pharmacien ou un mycologue.',
                            style: mono_(12.5, couleur: const Color(0xFFFFC2B6), hauteur: 1.5),
                          ),
                          const SizedBox(height: 10),
                          Row(
                            children: [
                              Expanded(
                                child: Text.rich(
                                  TextSpan(
                                    style: mono_(12, couleur: const Color(0xFFFFC2B6)),
                                    children: [
                                      const TextSpan(text: 'Intoxication : '),
                                      TextSpan(text: '15', style: mono_(12, couleur: texte, poids: FontWeight.w700)),
                                      const TextSpan(text: ' ou centre antipoison'),
                                    ],
                                  ),
                                ),
                              ),
                              toucher(
                                () => ouvrirLien('tel:15'),
                                Container(
                                  height: 34,
                                  padding: const EdgeInsets.symmetric(horizontal: 12),
                                  decoration: BoxDecoration(color: vermillon, borderRadius: BorderRadius.circular(9)),
                                  child: Center(widthFactor: 1, child: Text('Appeler', style: mono_(12, couleur: nuit, poids: FontWeight.w700))),
                                ),
                                label: 'Appeler le 15',
                              ),
                            ],
                          ),
                        ],
                      ),
                    ),
                  ),
                  Padding(
                    padding: const EdgeInsets.only(top: 20, bottom: 10),
                    child: Text('LA MÉTHODE EN 4 GESTES', style: mono_(11, couleur: gris, poids: FontWeight.w500, espacement: .12)),
                  ),
                  for (final (i, m) in methode.indexed)
                    Apparition(
                      delai: 120 + 70 * i,
                      child: Container(
                        margin: const EdgeInsets.only(bottom: 8),
                        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
                        decoration: BoxDecoration(color: panneau2, borderRadius: BorderRadius.circular(12), border: Border.all(color: ligne)),
                        child: Row(
                          children: [
                            Container(
                              width: 28,
                              height: 28,
                              alignment: Alignment.center,
                              decoration: const BoxDecoration(color: Color(0x298DF5C0), shape: BoxShape.circle),
                              child: Text('${i + 1}', style: mono_(12.5, couleur: menthe, poids: FontWeight.w700)),
                            ),
                            const SizedBox(width: 12),
                            Expanded(child: Text(m, style: mono_(12.5, hauteur: 1.35))),
                          ],
                        ),
                      ),
                    ),
                  const SizedBox(height: 8),
                  GestureDetector(
                    onTap: () => setState(() => nePlus = !nePlus),
                    behavior: HitTestBehavior.opaque,
                    child: Padding(
                      padding: const EdgeInsets.symmetric(vertical: 10),
                      child: Row(
                        children: [
                          AnimatedContainer(
                            duration: const Duration(milliseconds: 150),
                            width: 22,
                            height: 22,
                            decoration: BoxDecoration(
                              color: nePlus ? menthe : null,
                              borderRadius: BorderRadius.circular(7),
                              border: Border.all(color: nePlus ? menthe : gris2, width: 1.5),
                            ),
                            child: nePlus ? const Icon(Icons.check, size: 16, color: nuit) : null,
                          ),
                          const SizedBox(width: 12),
                          Text('Ne plus m\'avertir à l\'ouverture', style: mono_(12.5, couleur: gris)),
                        ],
                      ),
                    ),
                  ),
                  const SizedBox(height: 6),
                  GestureDetector(
                    onTap: () => widget.fermer(nePlus),
                    child: Container(
                      height: 52,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(color: menthe, borderRadius: BorderRadius.circular(14)),
                      child: Text('J\'ai compris, explorer', style: mono_(14, couleur: nuit, poids: FontWeight.w700)),
                    ),
                  ),
                  const SizedBox(height: 14),
                  Text(
                    'Ce rappel reste dans les réglages (roue dentée en haut à gauche).',
                    textAlign: TextAlign.center,
                    style: mono_(11, couleur: gris2, hauteur: 1.4),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

/// Petit mycélium au-dessus du logo : les filaments se dessinent (t de 0 à 1).
class _MyceliumLogo extends CustomPainter {
  final double t;
  _MyceliumLogo(this.t);
  @override
  void paint(Canvas canvas, Size size) {
    canvas.translate(size.width / 2 - 130, 0);
    final chemins = [
      Path()
        ..moveTo(130, 68)
        ..cubicTo(130, 40, 100, 30, 70, 22)
        ..cubicTo(50, 18, 30, 10, 14, 6),
      Path()
        ..moveTo(130, 68)
        ..cubicTo(130, 40, 160, 30, 190, 22)
        ..cubicTo(210, 18, 230, 10, 246, 6),
      Path()
        ..moveTo(130, 68)
        ..cubicTo(128, 45, 130, 25, 130, 6),
    ];
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.6
      ..strokeCap = StrokeCap.round
      ..color = menthe;
    for (final c in chemins) {
      for (final m in c.computeMetrics()) {
        canvas.drawPath(m.extractPath(0, m.length * t), p);
      }
    }
    if (t > .9) {
      final a = ((t - .9) / .1).clamp(0.0, 1.0);
      canvas.drawCircle(const Offset(130, 6), 3.2, Paint()..color = menthe.withValues(alpha: a));
      canvas.drawCircle(const Offset(14, 6), 3.2, Paint()..color = comestible.withValues(alpha: a));
      canvas.drawCircle(const Offset(246, 6), 3.2, Paint()..color = vermillon.withValues(alpha: a));
    }
  }

  @override
  bool shouldRepaint(covariant _MyceliumLogo old) => old.t != t;
}

// ======================= Tutoriel =======================

class EtapeTuto {
  final String titre, texte;
  final String? petit, ok, autre, attend, cible, action;
  const EtapeTuto(this.titre, this.texte, {this.petit, this.ok, this.autre, this.attend, this.cible, this.action});
}

const etapesTuto = [
  EtapeTuto('Bienvenue dans mycélium', 'Identifions un champignon ensemble. Cela prend moins d\'une minute.', ok: 'C\'EST PARTI'),
  EtapeTuto('Démarrez', 'Touchez le bouton rond « Démarrer » posé sur la carte.', cible: 'commencer', attend: 'demarre'),
  EtapeTuto(
    'Répondez sur la carte',
    'Touchez sur la carte le numéro de la réponse qui décrit votre champignon, question après question, jusqu\'à une espèce. Bloqué ? Le « ? » explique comment regarder.',
    petit: 'Pas de champignon sous la main ? Prenez un exemple.',
    cible: 'reponses',
    attend: 'espece',
    autre: 'PRENDRE UN EXEMPLE',
  ),
  EtapeTuto(
    'Votre espèce',
    'Touchez « FICHE » pour tout savoir : critères, saison, sosies à ne pas confondre.',
    cible: 'fiche',
    attend: 'fiche',
    ok: 'SUIVANT',
  ),
  EtapeTuto('Trouvé !', 'Vous l\'avez trouvé ? Touchez l\'étoile : il rejoint votre carnet.', cible: 'trouve', attend: 'trouve', ok: 'SUIVANT'),
  EtapeTuto(
    'Mangé !',
    '',
    cible: 'mange',
    attend: 'mange',
    ok: 'SUIVANT',
    petit: 'Ne mangez jamais un champignon sans l\'avoir fait vérifier par un pharmacien ou un mycologue.',
  ),
  EtapeTuto(
    'C\'est tout !',
    'Retrouvez vos trouvailles et vos statistiques dans CARNET. Ce guide se relance depuis les réglages (roue dentée en haut à gauche).',
    ok: 'SUIVANT',
  ),
  EtapeTuto(
    'L\'app vous plaît ?',
    'mycélium est gratuite et sans publicité. Si elle vous est utile, n\'hésitez pas à faire un petit don : il aide à la faire vivre.',
    ok: 'FAIRE UN DON',
    autre: 'PLUS TARD',
    action: 'don',
  ),
];

/// État du tutoriel ; l'application lui fournit la position des éléments à éclairer.
class Tuto extends ChangeNotifier {
  int? i; // étape en cours (null : fermé)
  bool _attente = false;
  bool comestibleChoisi = false;
  Rect? Function(String cible)? cibleRect;
  void Function()? avantFin; // ferme la fiche avant la dernière étape
  void Function()? exemple; // « Prendre un exemple »
  void Function()? soutenir; // « Faire un don » : ouvre les réglages
  bool Function()? demarre, especeChoisie;

  bool get actif => i != null;

  void lancer() {
    i = null;
    _etape(0);
  }

  void finir() {
    i = null;
    notifyListeners();
  }

  void _etape(int n) {
    if (n >= etapesTuto.length) return finir();
    if (n == 6) avantFin?.call();
    if (n == 1 && (demarre?.call() ?? false)) return _etape(2); // déjà démarré : on passe aux questions
    if (n == 2 && (especeChoisie?.call() ?? false)) return _etape(3);
    i = n;
    _attente = false;
    notifyListeners();
  }

  void suivant() => _etape((i ?? -1) + 1);

  void signal(String nom) {
    final n = i;
    if (n == null || _attente || etapesTuto[n].attend != nom) return;
    _attente = true;
    Timer(Duration(milliseconds: nom == 'espece' ? 900 : 450), () {
      if (i == n) _etape(n + 1);
    });
  }

  String texte(EtapeTuto e) => e.titre == 'Mangé !'
      ? (comestibleChoisi
            ? 'Pour une espèce comestible, touchez « Mangé ! » une fois dégustée.'
            : 'Pour une espèce comestible, un bouton « Mangé ! » apparaît à côté de l\'étoile.')
      : e.texte;
}

/// Voile percé autour de l'élément à toucher, et bulle d'explication (suit l'élément image par image).
class CalqueTuto extends StatefulWidget {
  final Tuto t;
  const CalqueTuto(this.t, {super.key});
  @override
  State<CalqueTuto> createState() => _CalqueTutoState();
}

class _CalqueTutoState extends State<CalqueTuto> with SingleTickerProviderStateMixin {
  late final Ticker _suivre = createTicker((_) => setState(() {}))..start();
  final _bulle = GlobalKey();
  Size _tBulle = const Size(330, 160);

  @override
  void dispose() {
    _suivre.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final t = widget.t, n = t.i!;
    final e = etapesTuto[n];
    final mq = MediaQuery.of(context), W = mq.size.width, H = mq.size.height;
    final r = e.cible != null ? t.cibleRect?.call(e.cible!) : null;
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final s = _bulle.currentContext?.size;
      if (s != null && s != _tBulle && mounted) setState(() => _tBulle = s);
    });
    final bw = math.min(330.0, W - 32), bh = _tBulle.height;
    double bx, by;
    Rect? trou;
    if (r == null) {
      bx = (W - bw) / 2;
      by = math.max(16, (H - bh) / 2);
    } else {
      trou = r.inflate(6);
      final haut = r.center.dy > H / 2;
      by = (haut ? trou.top - 14 - bh : trou.bottom + 14).clamp(12, math.max(12, H - bh - 12)).toDouble();
      bx = (r.center.dx - bw / 2).clamp(16, math.max(16, W - bw - 16)).toDouble();
    }
    final bouton = <Widget>[
      if (e.ok != null)
        _bouton(
          e.ok!,
          e.action == 'don'
              ? () {
                  t.finir();
                  t.soutenir?.call();
                }
              : t.suivant,
          plein: true,
        ),
      if (e.autre != null) _bouton(e.autre!, e.action == 'don' ? t.finir : () => t.exemple?.call()),
      const Spacer(),
      if (n < etapesTuto.length - 1)
        GestureDetector(
          onTap: t.finir,
          child: Text(
            '✕ PASSER LE GUIDE',
            style: mono_(10, couleur: gris, poids: FontWeight.w600, espacement: .08),
          ),
        ),
    ];
    return Positioned.fill(
      child: Stack(
        children: [
          IgnorePointer(
            child: CustomPaint(size: Size(W, H), painter: _Voile(trou)),
          ),
          AnimatedPositioned(
            duration: const Duration(milliseconds: 300),
            curve: Curves.ease,
            left: bx,
            top: by,
            width: bw,
            child: TweenAnimationBuilder<double>(
              key: ValueKey(n),
              tween: Tween(begin: 0, end: 1),
              duration: const Duration(milliseconds: 240),
              builder: (_, a, enfant) => Opacity(
                opacity: a,
                child: Transform.translate(offset: Offset(0, 6 * (1 - a)), child: enfant),
              ),
              child: Material(
                key: _bulle,
                color: panneau,
                shape: const Border.fromBorderSide(BorderSide(color: ambre)),
                elevation: 12,
                child: Padding(
                  padding: const EdgeInsets.fromLTRB(16, 14, 16, 12),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Text(
                        'GUIDE · ${n + 1} / ${etapesTuto.length}',
                        style: mono_(9, couleur: ambre, poids: FontWeight.w600, espacement: .12),
                      ),
                      const SizedBox(height: 4),
                      Text(e.titre, style: serif_(19, hauteur: 1.2)),
                      const SizedBox(height: 6),
                      if (t.texte(e).isNotEmpty) Text(t.texte(e), style: mono_(13, hauteur: 1.45)),
                      if (e.petit != null)
                        Padding(
                          padding: const EdgeInsets.only(top: 4),
                          child: Text(e.petit!, style: mono_(11, couleur: gris, hauteur: 1.45)),
                        ),
                      const SizedBox(height: 12),
                      Row(
                        children: [
                          for (final b in bouton) ...[b, if (b is! Spacer) const SizedBox(width: 8)],
                        ],
                      ),
                      const SizedBox(height: 10),
                      Row(
                        children: [
                          for (var k = 0; k < etapesTuto.length; k++)
                            Container(width: 14, height: 3, margin: const EdgeInsets.only(right: 4), color: k <= n ? ambre : ligne2),
                        ],
                      ),
                    ],
                  ),
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _bouton(String t, VoidCallback f, {bool plein = false}) => GestureDetector(
    onTap: f,
    child: Container(
      height: 34,
      padding: const EdgeInsets.symmetric(horizontal: 12),
      decoration: BoxDecoration(
        color: plein ? ambre : null,
        border: Border.all(color: plein ? ambre : ligne2),
      ),
      child: Center(
        widthFactor: 1,
        child: Text(
          t,
          style: mono_(10, couleur: plein ? nuit : menthe, poids: FontWeight.w600, espacement: .08),
        ),
      ),
    ),
  );
}

class _Voile extends CustomPainter {
  final Rect? trou;
  _Voile(this.trou);
  @override
  void paint(Canvas canvas, Size size) {
    if (trou == null) return;
    final r = RRect.fromRectAndRadius(trou!, const Radius.circular(14));
    canvas.drawPath(Path.combine(PathOperation.difference, Path()..addRect(Offset.zero & size), Path()..addRRect(r)), Paint()..color = const Color(0x9E050806));
    canvas.drawRRect(
      r.inflate(3),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 2
        ..color = ambre,
    );
  }

  @override
  bool shouldRepaint(covariant _Voile old) => old.trou != trou;
}

// ======================= Effets du carnet =======================

/// « Trouvé ! » : un petit mycélium pousse autour du bouton. « Mangé ! » : des chapeaux s'envolent.
class EffetCarnet extends StatefulWidget {
  final String act;
  final Rect bouton;
  final VoidCallback fini;
  const EffetCarnet({super.key, required this.act, required this.bouton, required this.fini});
  @override
  State<EffetCarnet> createState() => _EffetCarnetState();
}

class _EffetCarnetState extends State<EffetCarnet> with SingleTickerProviderStateMixin {
  late final AnimationController a = AnimationController(vsync: this, duration: const Duration(milliseconds: 1250))..forward().whenComplete(widget.fini);
  final _hasard = math.Random();
  late final List<List<double>> _chapeaux = [
    for (var i = 0; i < 7; i++)
      [
        12 + _hasard.nextDouble() * 8,
        -math.pi / 2 + (i - 3) * .38 + (_hasard.nextDouble() - .5) * .2,
        55 + _hasard.nextDouble() * 30,
        (_hasard.nextDouble() - .5) * 220,
        .8 + _hasard.nextDouble() * .16,
      ],
  ];

  @override
  void dispose() {
    a.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Positioned.fill(
    child: IgnorePointer(
      child: AnimatedBuilder(
        animation: a,
        builder: (_, _) => CustomPaint(
          painter: widget.act == 'trouve' ? _Mycelium(widget.bouton, a.value * 1250) : _Chapeaux(widget.bouton.center, a.value * 1250, _chapeaux),
        ),
      ),
    ),
  );
}

class _Mycelium extends CustomPainter {
  final Rect b;
  final double t; // ms
  _Mycelium(this.b, this.t);
  @override
  void paint(Canvas canvas, Size size) {
    final op = t < 750 ? 1.0 : math.max(0.0, 1 - (t - 750) / 400);
    final c = b.center, r0 = b.width / 2;
    void branche(Offset p0, double a, double l, int n) {
      final p2 = p0 + Offset(math.cos(a), math.sin(a)) * l, ctrl = p0 + Offset(math.cos(a + .35), math.sin(a + .35)) * l * .5;
      final u = ((t - (3 - n) * 170) / 260).clamp(0.0, 1.0), e = 1 - math.pow(1 - u, 2).toDouble();
      if (u > 0) {
        final chemin = Path()
          ..moveTo(p0.dx, p0.dy)
          ..quadraticBezierTo(ctrl.dx, ctrl.dy, p2.dx, p2.dy);
        final m = chemin.computeMetrics().first;
        canvas.drawPath(
          m.extractPath(0, m.length * e),
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeCap = StrokeCap.round
            ..strokeWidth = n * .6 + .4
            ..color = (n > 1 ? ambre : menthe).withValues(alpha: op),
        );
      }
      if (n > 1) {
        branche(p2, a - .5, l * .62, n - 1);
        branche(p2, a + .55, l * .55, n - 1);
      }
    }

    for (var i = 0; i < 6; i++) {
      final a0 = i / 6 * math.pi * 2 + .3;
      branche(c + Offset(math.cos(a0), math.sin(a0)) * (r0 + 2), a0, 22.0 + (i % 2) * 6, 3);
    }
  }

  @override
  bool shouldRepaint(covariant _Mycelium old) => old.t != t;
}

class _Chapeaux extends CustomPainter {
  final Offset c;
  final double t;
  final List<List<double>> ch;
  _Chapeaux(this.c, this.t, this.ch);
  static const couleurs = [Color(0xFF46D17D), menthe, ambre, Color(0xFF46D17D), texte, Color(0xFF46D17D), menthe];
  @override
  void paint(Canvas canvas, Size size) {
    for (var i = 0; i < 7; i++) {
      final z = ch[i][0], a = ch[i][1], d = ch[i][2], rot = ch[i][3] * math.pi / 180, duree = 1000 + ch[i][4] * 250 - 200;
      final u = (t / duree).clamp(0.0, 1.0);
      final e = const Cubic(.2, .6, .4, 1).transform(u);
      final dx = math.cos(a) * d, dy = math.sin(a) * d;
      double x, y, r, s, op;
      if (e < .45) {
        final k = e / .45;
        x = dx * .8 * k;
        y = dy * .8 * k;
        r = rot * .6 * k;
        s = .3 + .7 * k;
        op = k;
      } else {
        final k = (e - .45) / .55;
        x = dx * .8 + (dx * .2) * k;
        y = dy * .8 + (dy * .2 + 40) * k;
        r = rot * .6 + rot * .4 * k;
        s = 1 - .1 * k;
        op = 1 - k;
      }
      canvas.save();
      canvas.translate(c.dx + x, c.dy + y);
      canvas.rotate(r);
      canvas.scale(s * z / 20);
      canvas.translate(-10, -10);
      final p = Paint()..color = couleurs[i].withValues(alpha: op);
      canvas.drawPath(
        Path()
          ..moveTo(2, 10)
          ..quadraticBezierTo(10, 0, 18, 10)
          ..close(),
        p,
      );
      canvas.drawRRect(
        RRect.fromRectAndRadius(const Rect.fromLTWH(8, 10, 4, 7), const Radius.circular(1.5)),
        Paint()..color = couleurs[i].withValues(alpha: op * .75),
      );
      canvas.restore();
    }
  }

  @override
  bool shouldRepaint(covariant _Chapeaux old) => old.t != t;
}
