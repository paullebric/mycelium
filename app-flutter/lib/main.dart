// mycélium — carte d'identification des champignons, construite sur le moteur Ombelle.
import 'package:ombelle_moteur/moteur.dart';

import 'mycelium.dart';
import 'palettes_gamme.dart';

Future<void> main() => lancer(
  configMycelium,
  palettesGamme[const String.fromEnvironment('PALETTE', defaultValue: 'mycelium')] ?? paletteMycelium,
);
