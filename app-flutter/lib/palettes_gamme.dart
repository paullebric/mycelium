// Palettes des autres apps de la gamme, pour essayer un thème sur mycélium :
//   flutter run --dart-define=PALETTE=sylve   (sylve, floreal, posidonie)
import 'dart:ui' show Color;

import 'package:ombelle_moteur/moteur.dart';

import 'mycelium.dart';

const paletteSylve = Palette(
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

const paletteFloreal = Palette(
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

const palettePosidonie = Palette(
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

const palettesGamme = {'mycelium': paletteMycelium, 'sylve': paletteSylve, 'floreal': paletteFloreal, 'posidonie': palettePosidonie};
