// Bibliothèque d'icônes des statuts et des signes (précaution, carnet), commune à toute la gamme.
// Chaque app choisit l'icône de chacune de ses 4 cases de statut (ConfigApp.iconesStatuts) :
// une icône garde le même sens dans toutes les apps.
import 'dart:ui';

import 'chemin_svg.dart';
import 'config.dart';
import 'style.dart';

/// Icône de chaque case quand l'app n'en choisit pas (celles des champignons).
const iconesParDefaut = {'comestible': 'check', 'sans-interet': 'tiret', 'toxique': 'triangle', 'mortel': 'crane'};

/// Icône affichée pour une case de statut dans l'app en cours.
String iconeDe(String statut) => app.iconesStatuts?[statut] ?? iconesParDefaut[statut] ?? 'tiret';

final _p = <String, Path>{
  'check': cheminSVG('M5.5 12.5l4.2 4.2 8.8-9.2'),
  'tiret': cheminSVG('M6.5 12h11'),
  'triangle': cheminSVG('M12 4.2L21 19.5H3z'),
  'crane': cheminSVG('M12 3.6c-4.4 0-7.6 3-7.6 7 0 2.4 1.1 4.1 2.9 5.1v3.1h2.2v-1.9h1.4v1.9h2.2v-1.9h1.4v1.9h2.2v-3.1c1.8-1 2.9-2.7 2.9-5.1 0-4-3.2-7-7.6-7z'),
  'nez': cheminSVG('M12 13.2l-1 2h2z'),
  'bouclier': cheminSVG('M12 3.5l7 2.8v5.2c0 4.4-3 7.6-7 9-4-1.4-7-4.6-7-9V6.3z'),
  'bouclier-coche': cheminSVG('M8.6 12.2l2.4 2.4 4.6-4.8'),
  'sablier': cheminSVG('M7 4h10M7 20h10M8 4c0 4 8 5 8 8s-8 4-8 8M16 4c0 4-8 5-8 8s8 4 8 8'),
  'sablier-sable': cheminSVG('M9.5 18.5h5L12 15.5z'),
  'fleche': cheminSVG('M4 12h11M11 7l5 5-5 5M19 5v14'),
  'croc': cheminSVG('M5 6h14l-3.2 6.5L14 9l-2 8-2-8-1.8 3.5z'),
  'eclair': cheminSVG('M13.5 3L6 13.5h5L9.5 21 18 10h-5.2z'),
  'main': cheminSVG('M8 12V6.5a1.3 1.3 0 0 1 2.6 0V11M10.6 11V5a1.3 1.3 0 0 1 2.6 0v6M13.2 11V6a1.3 1.3 0 0 1 2.6 0v7.5c0 3.5-2 6-5.2 6-2.4 0-3.6-1.4-4.8-3.6L5 13.4a1.2 1.2 0 0 1 2-1.2L8 13.5'),
  'barre': cheminSVG('M4 20L20 4'),
  'oeil': cheminSVG('M2.5 12S6 6 12 6s9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6z'),
  'regle': cheminSVG('M4 8h16a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z'),
  'graduations': cheminSVG('M7 8v4M11 8v3M15 8v4M19 8v3'),
};

Paint _trait(Color c, double w) => Paint()
  ..style = PaintingStyle.stroke
  ..strokeWidth = w
  ..strokeCap = StrokeCap.round
  ..strokeJoin = StrokeJoin.round
  ..color = c;

/// Dessine l'icône [nom] dans une boîte 24 × 24, en [encre] sur un disque de couleur [fond]
/// (les détails évidés, comme le point du triangle ou les yeux du crâne, prennent la couleur du disque).
void peindreGlyphe(Canvas c, String nom, Color encre, Color fond) {
  final plein = Paint()..color = encre;
  switch (nom) {
    case 'check':
    case 'tiret':
      c.drawPath(_p[nom]!, _trait(encre, 3));
    case 'triangle':
      c.drawPath(_p['triangle']!, plein);
      c.drawLine(const Offset(12, 9.5), const Offset(12, 14.5), _trait(fond, 2.2));
      c.drawCircle(const Offset(12, 17.2), 1.25, Paint()..color = fond);
    case 'crane':
      c.drawPath(_p['crane']!, plein);
      final f = Paint()..color = fond;
      c.drawCircle(const Offset(9.1, 10.8), 1.9, f);
      c.drawCircle(const Offset(14.9, 10.8), 1.9, f);
      c.drawPath(_p['nez']!, f);
    case 'bouclier':
      c.drawPath(_p['bouclier']!, plein);
      c.drawPath(_p['bouclier-coche']!, _trait(fond, 2));
    case 'sablier':
      c.drawPath(_p['sablier']!, _trait(encre, 2.2));
      c.drawPath(_p['sablier-sable']!, plein);
    case 'fleche':
      c.drawPath(_p['fleche']!, _trait(encre, 2.8));
    case 'croc':
    case 'eclair':
      c.drawPath(_p[nom]!, plein);
    case 'main':
      c.drawPath(_p['main']!, _trait(encre, 1.8));
      c.drawPath(_p['barre']!, _trait(encre, 2.4));
    case 'cercle':
      c.drawCircle(const Offset(12, 12), 5.5, _trait(encre, 2.6));
    case 'oeil':
      c.drawPath(_p['oeil']!, _trait(encre, 2));
      c.drawCircle(const Offset(12, 12), 2.6, plein);
    case 'regle':
      c.drawPath(_p['regle']!, _trait(encre, 2));
      c.drawPath(_p['graduations']!, _trait(encre, 1.6));
    default: // 'point' : point d'exclamation
      c.drawLine(const Offset(12, 6.5), const Offset(12, 13.5), _trait(encre, 2.6));
      c.drawCircle(const Offset(12, 17), 1.5, plein);
  }
}

/// Signe « précaution » (choisi par l'app : point d'exclamation, œil, règle) : disque sombre cerclé d'ambre,
/// centré sur l'origine, de rayon [r].
void peindrePrecaution(Canvas c, double r) {
  c.drawCircle(Offset.zero, r, Paint()..color = nuit);
  c.drawCircle(Offset.zero, r, _trait(ambre, r * 2 / 11));
  c.save();
  final k = r / 15;
  c.scale(k);
  c.translate(-12, -12);
  peindreGlyphe(c, app.iconePrecaution, ambre, nuit);
  c.restore();
}

/// Hameçon au trait (bouton « Pêché ! »), dans une boîte 24 × 24.
final cheminHamecon = [cheminSVG('M15 3v10a4.5 4.5 0 0 1-9 0v-2l3 2'), cheminSVG('M15 3.5m-1.6 0a1.6 1.6 0 1 0 3.2 0a1.6 1.6 0 1 0-3.2 0')];

/// Case de statut dont l'icône dit un danger (crâne, crocs, éclair, triangle, main barrée), la plus grave d'abord ;
/// null si l'app n'en a pas (sente : ses statuts parlent de protection). Sert à l'avertissement d'ouverture.
String? signeDanger() {
  for (final s in const ['mortel', 'toxique']) {
    if (const {'crane', 'croc', 'eclair', 'triangle', 'main'}.contains(iconeDe(s))) return s;
  }
  return null;
}
