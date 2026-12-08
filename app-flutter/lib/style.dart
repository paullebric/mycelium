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

  static const mycelium = Palette(
    fond: Color(0xFF0C120F),
    panneau: Color(0xFF121A15),
    panneau2: Color(0xFF17211B),
    texte: Color(0xFFE6EEE8),
    accent: Color(0xFF8DF5C0),
    accent2: Color(0xFFFFB547),
    danger: Color(0xFFFF5A3C),
    gris: Color(0xFF8FA39A),
    gris2: Color(0xFF5F7269),
    gris3: Color(0xFFB9C7C0),
    comestible: Color(0xFF46D17D),
    surAccent: Color(0xFF0C120F),
    creux: Color(0xFF141C17),
    panneau3: Color(0xFF1A221D),
    eteint: Color(0xFF2C3A33),
    eteint2: Color(0xFF2A3630),
    eteint3: Color(0xFF1F2A24),
    teinte: Color(0xFF182A21),
    teinte2: Color(0xFF241C0E),
    accentClair: Color(0xFFA6F9CF),
  );
  static const sylve = Palette(
    fond: Color(0xFFFAF7F0),
    panneau: Color(0xFFFDFBF6),
    panneau2: Color(0xFFFFFFFF),
    texte: Color(0xFF2C2419),
    accent: Color(0xFFB8582A),
    accent2: Color(0xFF6A8F3A),
    gris: Color(0xFF7A6E5C),
    gris2: Color(0xFFA3977F),
    gris3: Color(0xFF4E4434),
    surAccent: Color(0xFFFFFFFF),
    creux: Color(0xFFF2EDE2),
    panneau3: Color(0xFFF5F0E6),
    eteint: Color(0xFFD9D0BF),
    eteint2: Color(0xFFE0D8C8),
    eteint3: Color(0xFFEAE3D5),
    teinte: Color(0xFFF3E2D6),
    teinte2: Color(0xFFE5ECD9),
    accentClair: Color(0xFFD27A4C),
    danger: Color(0xFFFF5A3C),
    comestible: Color(0xFF46D17D),
    clair: true,
  );

  static const floreal = Palette(
    fond: Color(0xFFD8EFE4),
    panneau: Color(0xFFE6F5EC),
    panneau2: Color(0xFFFFFFFF),
    texte: Color(0xFF1C362A),
    accent: Color(0xFFE7799F),
    accent2: Color(0xFF4E9B6E),
    gris: Color(0xFF5C7A6B),
    gris2: Color(0xFF8AA698),
    gris3: Color(0xFF3A5547),
    surAccent: Color(0xFFFFFFFF),
    creux: Color(0xFFCDE7DA),
    panneau3: Color(0xFFEEF8F2),
    eteint: Color(0xFFB9D6C7),
    eteint2: Color(0xFFC4DDD0),
    eteint3: Color(0xFFD0E6DA),
    teinte: Color(0xFFF7DCE6),
    teinte2: Color(0xFFD3EBDD),
    accentClair: Color(0xFFF2A0BC),
    danger: Color(0xFFFF5A3C),
    comestible: Color(0xFF46D17D),
    clair: true,
  );

  static const posidonie = Palette(
    fond: Color(0xFF142D4C),
    panneau: Color(0xFF1A3658),
    panneau2: Color(0xFF203F64),
    texte: Color(0xFFEDF4FB),
    accent: Color(0xFF79C8F2),
    accent2: Color(0xFFFF9A7E),
    gris: Color(0xFF8FA8C2),
    gris2: Color(0xFF637E9C),
    gris3: Color(0xFFB8CADC),
    surAccent: Color(0xFF0E2240),
    creux: Color(0xFF17324F),
    panneau3: Color(0xFF25476E),
    eteint: Color(0xFF35577E),
    eteint2: Color(0xFF315276),
    eteint3: Color(0xFF294A70),
    teinte: Color(0xFF1F4A6B),
    teinte2: Color(0xFF4A3A4A),
    accentClair: Color(0xFFA9DEF8),
    danger: Color(0xFFFF5A3C),
    comestible: Color(0xFF46D17D),
  );

  static const toutes = {'mycelium': mycelium, 'sylve': sylve, 'floreal': floreal, 'posidonie': posidonie};
}

/// Palette de l'app en cours (fixée au démarrage, avant le premier dessin).
Palette palette = Palette.toutes[const String.fromEnvironment('PALETTE', defaultValue: String.fromEnvironment('APP', defaultValue: 'mycelium'))] ?? Palette.mycelium;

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
