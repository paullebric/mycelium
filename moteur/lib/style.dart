// Couleurs et polices de mycélium (les mêmes que le site : src/page.css, src/carte.css).
import 'dart:math' as math;
import 'dart:ui' as ui;

import 'package:material_ui/material_ui.dart';

/// Palette d'une app de la gamme (mycélium, Sylve, Floréal, Posidonie).
/// Les noms historiques (nuit, menthe…) restent ceux de mycélium : « nuit » = fond, « menthe » = accent.
class Palette {
  final Color fond, panneau, panneau2, texte, accent, accent2, danger, gris, gris2, gris3, comestible;
  final Color surAccent; // texte posé sur l'accent (boutons pleins)
  /// Nuances secondaires : creux (fond des schémas), panneau3 (cartes dans un panneau),
  /// eteint/eteint2/eteint3 (éléments inactifs), teinte/teinte2 (fonds teintés d'accent),
  /// accentClair (dégradé des boutons).
  final Color creux, panneau3, eteint, eteint2, eteint3, teinte, teinte2, accentClair;
  final bool clair; // thème clair : ombres et contours adaptés
  const Palette({
    required this.fond,
    required this.panneau,
    required this.panneau2,
    required this.texte,
    required this.accent,
    required this.accent2,
    required this.danger,
    required this.gris,
    required this.gris2,
    required this.gris3,
    required this.comestible,
    required this.surAccent,
    required this.creux,
    required this.panneau3,
    required this.eteint,
    required this.eteint2,
    required this.eteint3,
    required this.teinte,
    required this.teinte2,
    required this.accentClair,
    this.clair = false,
  });
}

/// Palette de l'app en cours, fixée par lancer() avant le premier dessin.
late Palette palette;


Color get nuit => palette.fond;
Color get fond => palette.fond;
Color get panneau => palette.panneau;
Color get panneau2 => palette.panneau2;
Color get texte => palette.texte;
Color get menthe => palette.accent;
Color get ambre => palette.accent2;
Color get vermillon => palette.danger;
Color get gris => palette.gris;
Color get gris2 => palette.gris2;
Color get gris3 => palette.gris3;
Color get comestible => palette.comestible;
Color get surAccent => palette.surAccent;
Color get creux => palette.creux;
Color get panneau3 => palette.panneau3;
Color get eteint => palette.eteint;
Color get eteint2 => palette.eteint2;
Color get eteint3 => palette.eteint3;
Color get teinte => palette.teinte;
Color get teinte2 => palette.teinte2;
Color get accentClair => palette.accentClair;
Color get ligne => palette.accent.withAlpha(0x29);
Color get ligne2 => palette.accent.withAlpha(0x52);

/// Visionneuse de photos et comparaison : fond noir sur thème sombre, fond de l'app sur thème clair.
Color get fondVisionneuse => palette.clair ? palette.fond : const Color(0xFF070B09);
Color get fondPhoto => palette.clair ? palette.creux : const Color(0xFF0A0F0C);
Color get voilePhoto => palette.clair ? palette.fond : const Color(0xFF050806);

/// Texte posé sur un encart de danger (rouge) ou d'alerte : clair sur fond sombre, foncé sur fond clair.
Color get texteDanger => palette.clair ? const Color(0xFF8A2414) : const Color(0xFFFFC2B6);
Color get texteAlerte => palette.clair ? const Color(0xFFB0381E) : const Color(0xFFFF8A73);
const serif = 'Literata', mono = 'Plex';

/// Plus petite taille de texte de l'interface (lisibilité).
const tailleMin = 11.0;

TextStyle mono_(double taille, {Color? couleur, FontWeight poids = FontWeight.w400, double espacement = 0, double? hauteur}) => TextStyle(
  fontFamily: mono,
  fontSize: taille < tailleMin ? tailleMin : taille,
  color: couleur ?? texte,
  fontWeight: poids,
  letterSpacing: espacement * taille,
  height: hauteur,
);

TextStyle serif_(double taille, {Color? couleur, bool italique = true, double? hauteur}) => TextStyle(
  fontFamily: serif,
  fontSize: taille < tailleMin ? tailleMin : taille,
  color: couleur ?? texte,
  fontStyle: italique ? FontStyle.italic : FontStyle.normal,
  height: hauteur,
);

/// Style de texte pour le dessin de la carte (dart:ui).
ui.TextStyle styleCarte(
  String famille,
  double taille,
  Color couleur, {
  bool italique = false,
  FontWeight poids = FontWeight.w400,
  double esp = 0,
  double? contour,
}) {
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
            ..color = nuit),
  );
}

/// Fond des pastilles, boutons ronds et champs posés sur la carte.
Color get fondBouton => palette.panneau2.withAlpha(0xEB);

/// Barre de défilement fine aux couleurs de l'app.
const themeDefilement = ScrollbarThemeData(
  thumbColor: WidgetStatePropertyAll(Color(0x808FA39A)),
  thickness: WidgetStatePropertyAll(4),
  radius: Radius.circular(2),
  crossAxisMargin: 3,
  mainAxisMargin: 6,
  thumbVisibility: WidgetStatePropertyAll(false),
);

/// Défilement : barre fine visible sur toutes les plateformes, sans halo bleu en bout de liste.
class DefilementMycelium extends MaterialScrollBehavior {
  const DefilementMycelium();
  @override
  Widget buildScrollbar(BuildContext context, Widget child, ScrollableDetails details) {
    if (axisDirectionToAxis(details.direction) != Axis.vertical) return child;
    return Scrollbar(controller: details.controller, child: child);
  }
}

/// Apparition en fondu qui monte légèrement, après [delai] ms (cascades de listes et de cartes).
class Apparition extends StatelessWidget {
  final int delai;
  final Widget child;
  final double decalage;
  const Apparition({super.key, this.delai = 0, this.decalage = 14, required this.child});
  @override
  Widget build(BuildContext context) {
    if (MediaQuery.of(context).disableAnimations) return child;
    final total = 320 + delai;
    return TweenAnimationBuilder<double>(
      tween: Tween(begin: 0, end: 1),
      duration: Duration(milliseconds: total),
      curve: Interval(delai / total, 1, curve: Curves.easeOutCubic),
      builder: (_, t, enfant) => Opacity(
        opacity: t,
        child: Transform.translate(offset: Offset(0, (1 - t) * decalage), child: enfant),
      ),
      child: child,
    );
  }
}

/// Feuille qui se ferme en la glissant vers le bas : par sa poignée (ou toute partie non défilante),
/// ou en tirant son contenu vers le bas quand il est déjà tout en haut.
class FeuilleGlissante extends StatefulWidget {
  final Widget child;
  final VoidCallback fermer;
  const FeuilleGlissante({super.key, required this.child, required this.fermer});
  @override
  State<FeuilleGlissante> createState() => _FeuilleGlissanteState();
}

class _FeuilleGlissanteState extends State<FeuilleGlissante> with SingleTickerProviderStateMixin {
  double _dy = 0;
  late final AnimationController _a = AnimationController(vsync: this);
  Animation<double>? _anim;
  bool _ferme = false;

  @override
  void initState() {
    super.initState();
    _a.addListener(() {
      if (_anim != null) setState(() => _dy = _anim!.value);
    });
  }

  @override
  void dispose() {
    _a.dispose();
    super.dispose();
  }

  void _deplacer(double d) {
    if (_ferme) return;
    if (_a.isAnimating) _a.stop();
    final n = math.max(0.0, _dy + d);
    if (n != _dy) setState(() => _dy = n);
  }

  void _fin(double vitesse) {
    if (_ferme || _dy == 0 && vitesse <= 0) return;
    final h = context.size?.height ?? 400;
    final fermer = _dy > math.min(110.0, h * .25) || (vitesse > 700 && _dy > 8);
    final reduit = MediaQuery.of(context).disableAnimations;
    _anim = Tween(begin: _dy, end: fermer ? h + 40 : 0.0).animate(CurvedAnimation(parent: _a, curve: fermer ? Curves.easeIn : Curves.easeOutBack));
    _a.duration = Duration(milliseconds: reduit ? 1 : (fermer ? 180 : 260));
    if (fermer) _ferme = true;
    _a.forward(from: 0).whenComplete(() {
      if (fermer && mounted) widget.fermer();
    });
  }

  bool _notif(ScrollNotification n) {
    if (n.depth != 0 || n.metrics.axis != Axis.vertical) return false;
    if (n is OverscrollNotification && n.dragDetails != null && n.overscroll < 0) {
      _deplacer(-n.overscroll);
    } else if (n is ScrollUpdateNotification && n.dragDetails != null && _dy > 0 && (n.scrollDelta ?? 0) > 0) {
      _deplacer(-n.scrollDelta!);
    } else if (n is ScrollEndNotification && _dy > 0) {
      _fin(n.dragDetails?.velocity.pixelsPerSecond.dy ?? 0);
    }
    return false;
  }

  @override
  Widget build(BuildContext context) => Transform.translate(
    offset: Offset(0, _dy),
    child: GestureDetector(
      onVerticalDragUpdate: (d) => _deplacer(d.delta.dy),
      onVerticalDragEnd: (d) => _fin(d.velocity.pixelsPerSecond.dy),
      child: NotificationListener<ScrollNotification>(onNotification: _notif, child: widget.child),
    ),
  );
}
