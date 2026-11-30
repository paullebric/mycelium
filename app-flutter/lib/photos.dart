// Photos des espèces sur la carte.
// - Un atlas : toutes les photos en petit (96 px), déjà découpées en rond, dans une seule texture.
//   Toutes les photos visibles se dessinent alors en un seul appel (drawAtlas), quel que soit leur nombre.
// - De près, la photo en 240 px (découpée en rond), chargée à la demande et gardée en mémoire (60 au plus).
import 'dart:collection';
import 'dart:math' as math;
import 'dart:ui';
import 'dart:ui' as ui;

import 'package:flutter/services.dart';

class Photos {
  static const cellule = 96.0, colonnes = 20;
  ui.Image? atlas;
  final Map<String, Rect> cases = {};
  final LinkedHashMap<String, ui.Image> _grandes = LinkedHashMap();
  final Set<String> _enCours = {};
  final void Function() quandPret;
  Photos(this.quandPret);

  Future<void> charger(Iterable<String> ids) async {
    final liste = ids.toList();
    final lignes = (liste.length / colonnes).ceil();
    final rec = ui.PictureRecorder();
    final c = Canvas(rec);
    final p = Paint()..filterQuality = FilterQuality.medium;
    // décodage par lots (plusieurs à la fois, sans bloquer l'affichage)
    for (var i = 0; i < liste.length; i += 16) {
      final lot = liste.sublist(i, math.min(i + 16, liste.length));
      final imgs = await Future.wait(lot.map((id) => _decoder(id, cellule.toInt())));
      for (var j = 0; j < lot.length; j++) {
        final img = imgs[j];
        if (img == null) continue;
        final n = i + j, x = (n % colonnes) * cellule, y = (n ~/ colonnes) * cellule;
        final r = Rect.fromLTWH(x, y, cellule, cellule);
        c.save();
        c.clipPath(Path()..addOval(r.deflate(0.5)));
        c.drawImageRect(img, _carre(img), r, p);
        c.restore();
        cases[lot[j]] = r;
        img.dispose();
      }
    }
    final pic = rec.endRecording();
    atlas = await pic.toImage((colonnes * cellule).toInt(), (lignes * cellule).toInt());
    pic.dispose();
    quandPret();
  }

  /// Photo 240 px découpée en rond (null tant qu'elle n'est pas prête : la demande est lancée).
  ui.Image? grande(String id) {
    final img = _grandes.remove(id);
    if (img != null) {
      _grandes[id] = img; // la plus récemment utilisée en dernier
      return img;
    }
    if (_enCours.add(id)) {
      _decoder(id, 240).then((src) async {
        if (src == null) return;
        final rec = ui.PictureRecorder();
        final c = Canvas(rec);
        const r = Rect.fromLTWH(0, 0, 240, 240);
        c.clipPath(Path()..addOval(r));
        c.drawImageRect(src, _carre(src), r, Paint()..filterQuality = FilterQuality.medium);
        final pic = rec.endRecording();
        final rond = await pic.toImage(240, 240);
        pic.dispose();
        src.dispose();
        _grandes[id] = rond;
        _enCours.remove(id);
        while (_grandes.length > 60) {
          final vieille = _grandes.keys.first;
          _grandes.remove(vieille)!.dispose();
        }
        quandPret();
      });
    }
    return null;
  }

  Rect _carre(ui.Image img) {
    final w = img.width.toDouble(), h = img.height.toDouble(), m = math.min(w, h);
    return Rect.fromLTWH((w - m) / 2, (h - m) * 0.4, m, m);
  }

  Future<ui.Image?> _decoder(String id, int taille) async {
    try {
      final data = await rootBundle.load('assets/photos/$id.jpg');
      final codec = await ui.instantiateImageCodec(data.buffer.asUint8List(), targetWidth: taille, targetHeight: taille);
      return (await codec.getNextFrame()).image;
    } catch (_) {
      return null;
    }
  }
}
