// Saisons : une app peut avoir deux clés (avec feuilles / hiver). La clé se choisit selon la date
// (« automatique ») ou à la main depuis la pastille de l'en-tête ; aux mois incertains, la question
// est posée au bouton Démarrer. Le changement de clé est animé (les feuilles tombent) et la palette
// passe à celle de la saison.
import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';

import 'style.dart';

/// Réglages de saison d'une app (dans ConfigApp).
class Saisons {
  /// Palette de la clé d'hiver (la palette de l'app sert pour la clé avec feuilles).
  final Palette paletteHiver;

  /// Mois (1 à 12) où la clé avec feuilles / d'hiver s'impose ; les autres mois sont « incertains ».
  final Set<int> moisFeuilles, moisHiver;
  final String libFeuilles, libHiver, menuFeuilles, menuHiver, question, precisionQuestion, astuceQuestion;
  final String reponseFeuilles, reponseHiver;
  const Saisons({
    required this.paletteHiver,
    this.moisFeuilles = const {5, 6, 7, 8, 9},
    this.moisHiver = const {12, 1, 2},
    this.libFeuilles = 'Feuilles',
    this.libHiver = 'Hiver',
    this.menuFeuilles = 'Avec feuilles',
    this.menuHiver = 'Hiver (branches nues)',
    this.question = 'L\'arbre a-t-il encore ses feuilles ?',
    this.precisionQuestion = 'En automne et au printemps, ça dépend de l\'arbre, de la région et de l\'altitude.',
    this.astuceQuestion = 'Feuilles mortes encore accrochées ? Répondez « non ».',
    this.reponseFeuilles = 'Oui, des feuilles',
    this.reponseHiver = 'Non, branches nues',
  });

  /// Clé conseillée pour un mois donné (les mois incertains gardent la clé avec feuilles).
  String clePour(int mois) => moisHiver.contains(mois) ? 'hiver' : 'feuilles';
  bool incertain(int mois) => !moisFeuilles.contains(mois) && !moisHiver.contains(mois);
}

const _moisNoms = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];

// ======================= Icônes =======================

class IconeSaison extends CustomPainter {
  final String cle;
  final Color couleur;
  IconeSaison(this.cle, this.couleur);
  @override
  void paint(Canvas canvas, Size size) {
    final k = size.width / 24;
    canvas.scale(k);
    final p = Paint()
      ..color = couleur
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.1
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round;
    if (cle == 'hiver') {
      canvas.drawLine(const Offset(12, 22), const Offset(12, 9), p);
      canvas.drawPath(
        Path()
          ..moveTo(12, 3)
          ..cubicTo(15, 5.5, 15.4, 9, 12, 11)
          ..cubicTo(8.6, 9, 9, 5.5, 12, 3),
        p,
      );
      canvas.drawLine(const Offset(12, 15), const Offset(16, 12), p);
      canvas.drawLine(const Offset(12, 18), const Offset(8, 15), p);
    } else if (cle == 'auto') {
      canvas.drawCircle(const Offset(12, 12), 8.5, p);
      canvas.drawLine(const Offset(12, 12), const Offset(12, 7), p);
      canvas.drawLine(const Offset(12, 12), const Offset(15.5, 14), p);
    } else {
      canvas.drawPath(
        Path()
          ..moveTo(5, 19)
          ..cubicTo(5, 10, 11, 4, 20, 4)
          ..cubicTo(20, 13, 14, 19, 5, 19),
        p,
      );
      canvas.drawLine(const Offset(5, 19), const Offset(14, 10), p);
    }
  }

  @override
  bool shouldRepaint(IconeSaison o) => o.cle != cle || o.couleur != couleur;
}

// ======================= Pastille et menu =======================

/// Pastille de l'en-tête : montre la clé affichée ; un toucher ouvre le menu (avec feuilles, hiver, automatique).
class PastilleSaison extends StatelessWidget {
  final Saisons s;
  final String cle; // clé affichée : 'feuilles' ou 'hiver'
  final String mode; // 'auto', 'feuilles' ou 'hiver'
  final void Function(String mode) choisir;
  const PastilleSaison({super.key, required this.s, required this.cle, required this.mode, required this.choisir});

  @override
  Widget build(BuildContext context) => Semantics(
    button: true,
    label: 'Clé : ${cle == 'hiver' ? s.libHiver : s.libFeuilles}. Changer de clé',
    child: GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTap: () => _menu(context),
      child: Container(
        height: 32,
        padding: const EdgeInsets.fromLTRB(9, 0, 12, 0),
        decoration: BoxDecoration(color: fondBouton, borderRadius: BorderRadius.circular(16), border: Border.all(color: ligne)),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            CustomPaint(size: const Size(15, 15), painter: IconeSaison(cle, menthe)),
            const SizedBox(width: 6),
            Text(cle == 'hiver' ? s.libHiver : s.libFeuilles, style: mono_(11.5, poids: FontWeight.w600)),
          ],
        ),
      ),
    ),
  );

  void _menu(BuildContext context) {
    final b = context.findRenderObject() as RenderBox;
    final r = b.localToGlobal(Offset.zero) & b.size;
    final larg = MediaQuery.of(context).size.width;
    showGeneralDialog(
      context: context,
      barrierDismissible: true,
      barrierLabel: 'Fermer',
      barrierColor: const Color(0x1A000000),
      transitionDuration: const Duration(milliseconds: 160),
      pageBuilder: (ctx, _, _) {
        final mois = DateTime.now().month;
        Widget ligneMenu(String m, String lib, {String? sous}) {
          final actif = m == mode;
          return GestureDetector(
            behavior: HitTestBehavior.opaque,
            onTap: () {
              Navigator.of(ctx).pop();
              choisir(m);
            },
            child: Padding(
              padding: const EdgeInsets.symmetric(vertical: 8),
              child: Row(
                children: [
                  CustomPaint(size: const Size(17, 17), painter: IconeSaison(m, actif ? menthe : gris)),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(lib, style: mono_(12.5, couleur: actif ? menthe : texte, poids: actif ? FontWeight.w700 : FontWeight.w500)),
                        if (sous != null) Text(sous, style: mono_(11, couleur: gris)),
                      ],
                    ),
                  ),
                  if (actif) Text('✓', style: mono_(13, couleur: menthe, poids: FontWeight.w700)),
                ],
              ),
            ),
          );
        }

        return Stack(
          children: [
            Positioned(
              top: r.bottom + 8,
              right: math.max(12, larg - r.right - 40),
              child: Material(
                color: const Color(0x00000000),
                child: Container(
                  width: 250,
                  padding: const EdgeInsets.fromLTRB(14, 10, 14, 8),
                  decoration: BoxDecoration(
                    color: panneau,
                    borderRadius: BorderRadius.circular(16),
                    border: Border.all(color: ligne),
                    boxShadow: const [BoxShadow(color: Color(0x33000000), blurRadius: 24, offset: Offset(0, 8))],
                  ),
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Padding(
                        padding: const EdgeInsets.only(bottom: 4),
                        child: Text('CLÉ UTILISÉE', style: mono_(11, couleur: gris, poids: FontWeight.w600, espacement: .1)),
                      ),
                      ligneMenu('feuilles', s.menuFeuilles),
                      ligneMenu('hiver', s.menuHiver),
                      ligneMenu(
                        'auto',
                        'Automatique selon la date',
                        sous: s.incertain(mois) ? 'En ${_moisNoms[mois - 1]}, la question est posée au départ' : null,
                      ),
                    ],
                  ),
                ),
              ),
            ),
          ],
        );
      },
      transitionBuilder: (_, a, _, enfant) => FadeTransition(
        opacity: a,
        child: ScaleTransition(scale: Tween(begin: .96, end: 1.0).animate(a), alignment: Alignment.topRight, child: enfant),
      ),
    );
  }
}

// ======================= Question au démarrage =======================

/// « L'arbre a-t-il encore ses feuilles ? » : renvoie 'feuilles', 'hiver' ou null (fermé sans répondre).
Future<String?> demanderSaison(BuildContext context, Saisons s) {
  final mois = DateTime.now().month;
  return showGeneralDialog<String>(
    context: context,
    barrierDismissible: true,
    barrierLabel: 'Fermer',
    barrierColor: const Color(0x66000000),
    transitionDuration: const Duration(milliseconds: 220),
    pageBuilder: (ctx, _, _) {
      Widget choix(String cle, String lib) => Expanded(
        child: GestureDetector(
          behavior: HitTestBehavior.opaque,
          onTap: () => Navigator.of(ctx).pop(cle),
          child: Container(
            padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 8),
            decoration: BoxDecoration(color: panneau2, borderRadius: BorderRadius.circular(16), border: Border.all(color: ligne2, width: 1.5)),
            child: Column(
              children: [
                CustomPaint(size: const Size(30, 30), painter: IconeSaison(cle, menthe)),
                const SizedBox(height: 8),
                Text(lib, textAlign: TextAlign.center, style: mono_(12, poids: FontWeight.w600, hauteur: 1.3)),
              ],
            ),
          ),
        ),
      );
      return Center(
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 18),
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 400),
            child: Material(
              color: const Color(0x00000000),
              child: Container(
                padding: const EdgeInsets.fromLTRB(18, 18, 18, 14),
                decoration: BoxDecoration(
                  color: panneau,
                  borderRadius: BorderRadius.circular(22),
                  boxShadow: const [BoxShadow(color: Color(0x55000000), blurRadius: 40, offset: Offset(0, 16))],
                ),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text('${_moisNoms[mois - 1].toUpperCase()} · AVANT DE COMMENCER', style: mono_(11, couleur: menthe, poids: FontWeight.w700, espacement: .12)),
                    const SizedBox(height: 6),
                    Text(s.question, style: serif_(22, hauteur: 1.2)),
                    const SizedBox(height: 6),
                    Text(s.precisionQuestion, style: mono_(11.5, couleur: gris, hauteur: 1.45)),
                    const SizedBox(height: 14),
                    Row(children: [choix('feuilles', s.reponseFeuilles), const SizedBox(width: 10), choix('hiver', s.reponseHiver)]),
                    const SizedBox(height: 10),
                    Center(child: Text(s.astuceQuestion, textAlign: TextAlign.center, style: mono_(11, couleur: gris))),
                  ],
                ),
              ),
            ),
          ),
        ),
      );
    },
    transitionBuilder: (_, a, _, enfant) => FadeTransition(
      opacity: a,
      child: ScaleTransition(scale: Tween(begin: .94, end: 1.0).animate(CurvedAnimation(parent: a, curve: Curves.easeOutCubic)), child: enfant),
    ),
  );
}

// ======================= Transition =======================

/// Feuilles qui tombent (vers l'hiver) ou qui tourbillonnent en montant (vers les feuilles), avec un voile
/// de la couleur du nouveau fond qui cache le changement de carte et de palette au milieu de l'animation.
class ChuteFeuilles extends CustomPainter {
  final Animation<double> t;
  final bool versHiver;
  final List<Color> couleurs;
  final Color voile;
  final List<(double, double, double, double, int)> _f; // x, retard, vitesse, taille, couleur
  ChuteFeuilles(this.t, {required this.versHiver, required this.couleurs, required this.voile})
    : _f = List.generate(46, (i) {
        final r = math.Random(i * 7919 + 13);
        return (r.nextDouble(), r.nextDouble() * .35, .8 + r.nextDouble() * .5, 9 + r.nextDouble() * 9, r.nextInt(1000));
      }),
      super(repaint: t);

  @override
  void paint(Canvas canvas, Size size) {
    final v = t.value;
    // voile : monte jusqu'à 0,9 au milieu, puis s'efface
    final a = (v < .5 ? Curves.easeIn.transform(v / .5) : 1 - Curves.easeOut.transform((v - .5) / .5)) * .9;
    canvas.drawRect(Offset.zero & size, Paint()..color = voile.withValues(alpha: a));
    final feuille = Path()
      ..moveTo(-1, 0)
      ..cubicTo(-1, -.55, -.35, -1, 1, -1)
      ..cubicTo(1, .1, .3, .7, -1, 0)
      ..close();
    for (final (i, f) in _f.indexed) {
      final (x0, retard, vit, taille, c) = f;
      final p = ((v - retard) / (1 - retard)).clamp(0.0, 1.0);
      if (p <= 0 || p >= 1) continue;
      final dy = versHiver ? -40 + p * vit * (size.height + 80) : size.height + 40 - p * vit * (size.height + 80);
      final dx = x0 * size.width + math.sin(p * 6 + i) * 26;
      final op = math.sin(p * math.pi).clamp(0.0, 1.0);
      canvas.save();
      canvas.translate(dx, dy);
      canvas.rotate(p * 5 * (i.isEven ? 1 : -1) + i);
      canvas.scale(taille, taille * (.6 + .4 * math.cos(p * 9 + i).abs()));
      canvas.drawPath(feuille, Paint()..color = couleurs[c % couleurs.length].withValues(alpha: op * .9));
      canvas.restore();
    }
  }

  @override
  bool shouldRepaint(ChuteFeuilles o) => false;
}
