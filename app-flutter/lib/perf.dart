// Mesure de fluidité affichée sur la carte (bouton « compteur ») : temps de chaque image,
// côté calcul (UI) et côté carte graphique (raster), sur les 2 dernières secondes d'animation.
import 'dart:ui';

import 'package:flutter/scheduler.dart';

import 'package:material_ui/material_ui.dart';

class MesureImages extends ChangeNotifier {
  final List<FrameTiming> _images = [];
  void ajouter(List<FrameTiming> t) {
    _images.addAll(t);
    if (_images.length > 120) _images.removeRange(0, _images.length - 120);
    notifyListeners();
  }

  static double _q(List<double> v, double q) {
    if (v.isEmpty) return 0;
    final s = [...v]..sort();
    return s[((s.length - 1) * q).round()];
  }

  Widget panneau() {
    final ui = _images.map((f) => f.buildDuration.inMicroseconds / 1000).toList();
    final gpu = _images.map((f) => f.rasterDuration.inMicroseconds / 1000).toList();
    final total = _images.map((f) => f.totalSpan.inMicroseconds / 1000).toList();
    final lentes = total.where((t) => t > 16.7).length;
    String l(String n, List<double> v) => '$n  médiane ${_q(v, .5).toStringAsFixed(1)} ms · p90 ${_q(v, .9).toStringAsFixed(1)} ms';
    return Container(
      padding: const EdgeInsets.all(10),
      decoration: BoxDecoration(
        color: const Color(0xE60C120F),
        border: Border.all(color: const Color(0x808DF5C0)),
        borderRadius: BorderRadius.circular(8),
      ),
      child: DefaultTextStyle(
        style: const TextStyle(fontFamily: 'Plex', fontSize: 11, color: Color(0xFFE6EEE8), height: 1.5),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          mainAxisSize: MainAxisSize.min,
          children: [
            Text('${_images.length} dernières images', style: const TextStyle(color: Color(0xFF8DF5C0))),
            Text(l('calcul', ui)),
            Text(l('dessin', gpu)),
            Text('images lentes (> 16,7 ms) : $lentes / ${_images.length}'),
          ],
        ),
      ),
    );
  }
}

/// Branche / débranche la mesure (elle ne coûte rien quand elle est éteinte).
class SchedulerBindingMesure {
  static void demarrer(MesureImages m) => SchedulerBinding.instance.addTimingsCallback(m.ajouter);
  static void arreter(MesureImages m) => SchedulerBinding.instance.removeTimingsCallback(m.ajouter);
}
