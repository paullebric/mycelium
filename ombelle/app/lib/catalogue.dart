// Les apps de la gamme réunies dans ombelle : config et palette partagées avec les apps séparées.
import 'dart:convert';

import 'package:material_ui/material_ui.dart';
import 'package:ombelle_configs/estran.dart';
import 'package:ombelle_configs/mue.dart';
import 'package:ombelle_configs/mycelium.dart';
import 'package:ombelle_configs/sente.dart';
import 'package:ombelle_configs/sylve.dart';
import 'package:ombelle_moteur/moteur.dart';

class AppGamme {
  final String id, nom, sujet;
  final ConfigApp config;
  final Palette palette;
  final Color couleur; // couleur de l'app (liseré de progression, point du nom)
  final int especes; // nombre d'espèces de l'app
  final int mo; // place prise une fois téléchargée (Mo)
  const AppGamme(this.id, this.nom, this.sujet, this.config, this.palette, this.couleur, this.especes, this.mo);
  String get logo => 'assets/apps/$id.png';

  /// Espèces trouvées, lues dans le carnet de l'app (même clé que dans l'app séparée).
  int trouvees(Stockage st) => trouvailles(st).length;

  /// Trouvailles : id de l'espèce → date (aaaa-mm-jj).
  Map<String, String> trouvailles(Stockage st) {
    try {
      final j = jsonDecode(st.lire('$id-carnet-v1') ?? '{}');
      if (j is! Map) return {};
      return {
        for (final MapEntry(:key, :value) in j.entries)
          if (value is Map && value['t'] is String) key as String: value['t'] as String,
      };
    } catch (_) {
      return {};
    }
  }
}

// Ordre de l'ombelle : en haut, puis la paire du milieu, puis la paire du bas.
final catalogue = <AppGamme>[
  AppGamme('mycelium', 'mycélium', 'champignons', configMycelium, paletteMycelium, const Color(0xFF46B37E), 495, 51),
  AppGamme('sylve', 'sylve', 'arbres', configSylve, paletteSylve, const Color(0xFFB8582A), 149, 30),
  AppGamme('sente', 'sente', 'mammifères', configSente, paletteSente, const Color(0xFFE8A04A), 67, 11),
  AppGamme('estran', 'estran', 'pêche à pied', configEstran, paletteEstran, const Color(0xFF3F5E6E), 93, 8),
  AppGamme('mue', 'mue', 'reptiles et amphibiens', configMue, paletteMue, const Color(0xFF178A62), 72, 7),
];

int get especesGamme => catalogue.fold(0, (t, a) => t + a.especes);

// Couleurs d'ombelle
const fondOmbelle = Color(0xFFEEF2EC), // sauge plus claire
    barreOmbelle = Color(0xFFF8FAF7),
    encreOmbelle = Color(0xFF23302E),
    grisOmbelle = Color(0xFF6E7C76),
    ardoise = Color(0xFF34504C), // rayons de l'ombelle
    ligneOmbelle = Color(0xFFD3DCD3),
    accentOmbelle = Color(0xFFB8582A); // le point de « ombelle. »
