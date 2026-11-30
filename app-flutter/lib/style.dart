// Couleurs et polices de mycélium (les mêmes que le site : src/page.css, src/carte.css).
import 'dart:ui' as ui;

import 'package:material_ui/material_ui.dart';

const nuit = Color(0xFF0C120F), fond = nuit, panneau = Color(0xFF121A15), panneau2 = Color(0xFF17211B);
const texte = Color(0xFFE6EEE8), menthe = Color(0xFF8DF5C0), ambre = Color(0xFFFFB547), vermillon = Color(0xFFFF5A3C);
const gris = Color(0xFF8FA39A), gris2 = Color(0xFF5F7269), comestible = Color(0xFF46D17D);
const ligne = Color(0x298DF5C0), ligne2 = Color(0x528DF5C0); // rgba(141,245,192,.16) et .32
const serif = 'Literata', mono = 'Plex';

/// Plus petite taille de texte de l'interface (lisibilité).
const tailleMin = 11.0;

TextStyle mono_(double taille, {Color couleur = texte, FontWeight poids = FontWeight.w400, double espacement = 0, double? hauteur}) => TextStyle(
  fontFamily: mono,
  fontSize: taille < tailleMin ? tailleMin : taille,
  color: couleur,
  fontWeight: poids,
  letterSpacing: espacement * taille,
  height: hauteur,
);

TextStyle serif_(double taille, {Color couleur = texte, bool italique = true, double? hauteur}) => TextStyle(
  fontFamily: serif,
  fontSize: taille < tailleMin ? tailleMin : taille,
  color: couleur,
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
const fondBouton = Color(0xEB17211B);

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
