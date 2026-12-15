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

// ======================= Modes (plusieurs clés sans lien avec la date : sente) =======================

/// Un mode de la carte : une clé à part entière (« animal », « empreintes », « crottes »).
class ModeCle {
  final String id, lib, menu;

  /// Groupe du menu (null : au premier niveau). Les modes d'un même groupe se suivent sous son titre.
  final String? groupe;

  /// Palette propre au mode (null : celle de l'app).
  final Palette? palette;

  /// Attribut des fiches qui filtre la carte (ex. 'activite') : les espèces dont l'attribut ne vaut ni l'id du mode
  /// ni 'les-deux' sont estompées. Null : toutes les espèces restent pleines.
  final String? filtre;
  const ModeCle(this.id, this.lib, this.menu, {this.groupe, this.palette, this.filtre});
}

/// Mode affiché en ce moment (null : app sans modes) ; lu par les filtres de la carte.
String? modeActif;

/// Modes de l'app (dans ConfigApp) : le premier est celui par défaut. La pastille se place comme celle des saisons.
class ModesCle {
  final List<ModeCle> modes;
  final String titreMenu;

  /// Changement de mode animé : 'pas' (piste de pas entre groupes, sente) ou 'ciel' (soleil et lune, mue).
  final String transition;

  /// Retenir le mode choisi d'une ouverture à l'autre (sinon : mode par défaut à chaque ouverture).
  final bool retenir;

  /// Mode pris automatiquement la nuit (20 h – 7 h) quand rien n'est retenu.
  final String? modeNuit;
  const ModesCle(this.modes, {this.titreMenu = 'CE QUE VOUS OBSERVEZ', this.transition = 'pas', this.retenir = true, this.modeNuit});

  /// Mode par défaut à l'ouverture.
  String parDefaut() {
    final h = DateTime.now().hour;
    return modeNuit != null && (h >= 20 || h < 7) ? modeNuit! : modes.first.id;
  }
  ModeCle mode(String id) => modes.firstWhere((m) => m.id == id, orElse: () => modes.first);
}

/// Empreinte de patte (coussinet et quatre doigts) centrée sur [c], doigts vers le haut, à l'échelle [k].
void dessinerPatte(Canvas canvas, Offset c, double k, Paint p) {
  canvas.drawOval(Rect.fromCenter(center: c + Offset(0, 2.6 * k), width: 7.6 * k, height: 6.4 * k), p);
  for (final (dx, dy) in const [(-4.4, -2.2), (-1.5, -4.6), (1.5, -4.6), (4.4, -2.2)]) {
    canvas.drawOval(Rect.fromCenter(center: c + Offset(dx * k, dy * k), width: 2.9 * k, height: 3.7 * k), p);
  }
}

/// Sélecteur des modes, centré sous l'en-tête : « Animal | Traces » (surbrillance qui glisse), et sous « Traces »
/// un second choix souligné « Empreintes | Crottes ». Le premier niveau montre chaque mode sans groupe et chaque
/// groupe ; toucher un groupe ouvre son premier mode.
class SelecteurMode extends StatelessWidget {
  final ModesCle m;
  final String cle;
  final void Function(String id) choisir;

  /// 1 : « Animal | Traces » (dans l'en-tête, à la place de la pastille de sylve) ; 2 : le sous-choix, dessous.
  final int niveau;
  const SelecteurMode({super.key, required this.m, required this.cle, required this.choisir, this.niveau = 1});

  @override
  Widget build(BuildContext context) {
    final actuel = m.mode(cle);
    // premier niveau : (libellé, id du mode à ouvrir, actif)
    final haut = <(String, String, bool)>[];
    for (final mo in m.modes) {
      if (mo.groupe == null) {
        haut.add((mo.lib, mo.id, mo.id == cle));
      } else if (!haut.any((h) => h.$1 == mo.groupe)) {
        haut.add((mo.groupe!, mo.id, actuel.groupe == mo.groupe));
      }
    }
    final sous = actuel.groupe == null ? <ModeCle>[] : m.modes.where((mo) => mo.groupe == actuel.groupe).toList();
    const larg = 156.0;
    final iHaut = haut.indexWhere((h) => h.$3), iSous = sous.indexWhere((mo) => mo.id == cle);
    final w = larg / haut.length;
    if (niveau == 2) return _sous(sous, iSous, larg);
    return Container(
          width: larg,
          height: 32,
          decoration: BoxDecoration(color: fondBouton, borderRadius: BorderRadius.circular(16), border: Border.all(color: menthe.withValues(alpha: .5))),
          child: Stack(
            children: [
              AnimatedPositioned(
                duration: const Duration(milliseconds: 260),
                curve: Curves.easeOutCubic,
                left: iHaut * w + 3,
                top: 3,
                width: w - 6,
                height: 24,
                child: Container(decoration: BoxDecoration(color: menthe, borderRadius: BorderRadius.circular(12))),
              ),
              Row(
                children: [
                  for (final (lib, id, actif) in haut)
                    Expanded(
                      child: Semantics(
                        button: true,
                        selected: actif,
                        child: GestureDetector(
                          behavior: HitTestBehavior.opaque,
                          onTap: actif ? null : () => choisir(id),
                          child: Center(child: Text(lib, style: mono_(11.5, couleur: actif ? nuit : texte, poids: FontWeight.w700))),
                        ),
                      ),
                    ),
                ],
              ),
            ],
          ),
        );
  }

  Widget _sous(List<ModeCle> sous, int iSous, double larg) => AnimatedSize(
    duration: const Duration(milliseconds: 220),
    curve: Curves.easeOutCubic,
    child: sous.isEmpty
        ? SizedBox(width: larg)
        : Padding(
                  padding: const EdgeInsets.only(top: 6),
                  child: Container(
                    width: larg,
                    height: 30,
                    decoration: BoxDecoration(color: panneau.withValues(alpha: .92), borderRadius: BorderRadius.circular(15), border: Border.all(color: texte.withValues(alpha: .22))),
                    child: Stack(
                      children: [
                        AnimatedPositioned(
                          duration: const Duration(milliseconds: 260),
                          curve: Curves.easeOutCubic,
                          left: iSous * (larg / sous.length) + 14,
                          bottom: 3,
                          width: larg / sous.length - 28,
                          height: 2.5,
                          child: Container(decoration: BoxDecoration(color: menthe, borderRadius: BorderRadius.circular(2))),
                        ),
                        Row(
                          children: [
                            for (final mo in sous)
                              Expanded(
                                child: Semantics(
                                  button: true,
                                  selected: mo.id == cle,
                                  child: GestureDetector(
                                    behavior: HitTestBehavior.opaque,
                                    onTap: mo.id == cle ? null : () => choisir(mo.id),
                                    child: Center(
                                      child: Text(
                                        mo.lib,
                                        style: mono_(11.5, couleur: mo.id == cle ? menthe : gris, poids: mo.id == cle ? FontWeight.w700 : FontWeight.w500),
                                      ),
                                    ),
                                  ),
                                ),
                              ),
                          ],
                        ),
                      ],
                    ),
                  ),
                ),
  );
}

/// Changement de mode. Entre deux groupes (animal ↔ traces) : une piste de pas traverse l'écran en diagonale,
/// chaque empreinte orientée dans le sens de la marche, du bas à gauche vers le haut à droite (en sens inverse
/// au retour). Dans un même groupe (empreintes ↔ crottes) : simple bascule par un voile, plus courte.
class PistePas extends CustomPainter {
  final Animation<double> t;
  final bool aller, piste;
  final Color couleur, voile;
  PistePas(this.t, {required this.aller, required this.piste, required this.couleur, required this.voile}) : super(repaint: t);

  @override
  void paint(Canvas canvas, Size size) {
    final v = t.value;
    final a = (v < .5 ? Curves.easeIn.transform(v / .5) : 1 - Curves.easeOut.transform((v - .5) / .5)) * (piste ? .85 : .95);
    canvas.drawRect(Offset.zero & size, Paint()..color = voile.withValues(alpha: a));
    if (!piste) return;
    // trajet : du coin bas-gauche au coin haut-droit (ou l'inverse), en légère courbe
    final debut = aller ? Offset(-size.width * .1, size.height * .92) : Offset(size.width * 1.1, size.height * .12);
    final fin = aller ? Offset(size.width * 1.1, size.height * .12) : Offset(-size.width * .1, size.height * .92);
    Offset point(double s) {
      final base = Offset.lerp(debut, fin, s)!;
      final n = Offset(-(fin.dy - debut.dy), fin.dx - debut.dx) / (fin - debut).distance;
      return base + n * math.sin(s * math.pi) * size.width * .12;
    }

    const nb = 14;
    final k = size.width / 150;
    for (var i = 0; i < nb; i++) {
      final s = (i + .5) / nb;
      final apparition = s * .75; // le pas s'imprime quand la piste arrive à lui
      final age = v - apparition;
      if (age < 0) continue;
      final op = (1 - age / .55).clamp(0.0, 1.0) * (age / .04).clamp(0.0, 1.0);
      if (op <= 0) continue;
      final p0 = point(s - .02), p1 = point(s + .02);
      final dir = math.atan2(p1.dy - p0.dy, p1.dx - p0.dx); // sens de la marche
      final cote = (i.isEven ? 1 : -1) * 5.0 * k; // pied gauche, pied droit
      final p = point(s) + Offset(-math.sin(dir), math.cos(dir)) * cote;
      canvas.save();
      canvas.translate(p.dx, p.dy);
      canvas.rotate(dir + math.pi / 2); // doigts vers l'avant
      dessinerPatte(canvas, Offset.zero, k * .9, Paint()..color = couleur.withValues(alpha: op));
      canvas.restore();
    }
  }

  @override
  bool shouldRepaint(PistePas o) => false;
}


/// Passage du jour à la nuit (ou l'inverse) : un astre décrit un arc d'un bord à l'autre de l'écran, le voile prend
/// la couleur du nouveau fond, et des étoiles s'allument (vers la nuit) ou s'éteignent (vers le jour).
class TransitionCiel extends CustomPainter {
  final Animation<double> t;
  final bool versNuit;
  final Color voile, astre;
  final List<Offset> _etoiles;
  TransitionCiel(this.t, {required this.versNuit, required this.voile, required this.astre})
    : _etoiles = List.generate(60, (i) {
        final r = math.Random(i * 31 + 7);
        return Offset(r.nextDouble(), r.nextDouble() * .75);
      }),
      super(repaint: t);

  @override
  void paint(Canvas canvas, Size size) {
    final v = t.value;
    final a = (v < .5 ? Curves.easeIn.transform(v / .5) : 1 - Curves.easeOut.transform((v - .5) / .5)) * .92;
    canvas.drawRect(Offset.zero & size, Paint()..color = voile.withValues(alpha: a));
    // étoiles : présentes au milieu de la transition, elles restent un peu plus longtemps vers la nuit
    final et = (math.sin(v * math.pi) * (versNuit ? 1.0 : .7)).clamp(0.0, 1.0);
    for (final (i, e) in _etoiles.indexed) {
      final scint = .5 + .5 * math.sin(v * 20 + i);
      canvas.drawCircle(Offset(e.dx * size.width, e.dy * size.height), 1 + (i % 3) * .5, Paint()..color = astre.withValues(alpha: et * scint * .8));
    }
    // l'astre qui part (soleil vers la nuit, lune vers le jour) descend à droite, l'autre se lève à gauche
    final rArc = size.width * .75, c = Offset(size.width / 2, size.height * .62);
    Offset sur(double ang) => c + Offset(math.cos(ang), -math.sin(ang)) * rArc;
    final depart = sur(math.pi * (.5 - .45 * Curves.easeIn.transform(v)));
    final arrivee = sur(math.pi * (.95 - .45 * Curves.easeOut.transform(v)));
    void soleil(Offset o, double op) {
      canvas.drawCircle(o, 34, Paint()..color = const Color(0xFFF2C14E).withValues(alpha: op * .25));
      canvas.drawCircle(o, 22, Paint()..color = const Color(0xFFF2C14E).withValues(alpha: op));
    }

    void lune(Offset o, double op) {
      canvas.drawCircle(o, 20, Paint()..color = astre.withValues(alpha: op));
      canvas.drawCircle(o + const Offset(8, -6), 17, Paint()..color = voile.withValues(alpha: op));
    }

    final opDepart = (1 - v * 1.3).clamp(0.0, 1.0), opArrivee = ((v - .25) * 1.6).clamp(0.0, 1.0);
    if (versNuit) {
      soleil(depart, opDepart);
      lune(arrivee, opArrivee);
    } else {
      lune(depart, opDepart);
      soleil(arrivee, opArrivee);
    }
  }

  @override
  bool shouldRepaint(TransitionCiel o) => false;
}
