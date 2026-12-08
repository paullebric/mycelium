// Avant chaque fichier de test : le moteur tourne avec la configuration et la palette de mycélium.
import 'dart:async';

import 'package:mycelium/mycelium.dart';
import 'package:ombelle_moteur/config.dart';
import 'package:ombelle_moteur/style.dart';

Future<void> testExecutable(FutureOr<void> Function() lancerTests) async {
  app = configMycelium;
  palette = paletteMycelium;
  await lancerTests();
}
