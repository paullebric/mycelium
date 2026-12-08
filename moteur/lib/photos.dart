// Photos des espèces sur la carte.
// - Un atlas : toutes les photos en petit (96 px), déjà découpées en rond, dans une seule texture.
//   Toutes les photos visibles se dessinent alors en un seul appel (drawAtlas), quel que soit leur nombre.
// - De près, la photo en 240 px (découpée en rond), chargée à la demande et gardée en mémoire (60 au plus).
import 'dart:collection';
import 'dart:math' as math;
import 'dart:ui';
import 'dart:ui' as ui;

import 'package:flutter/scheduler.dart';

import 'pack.dart';

class Photos {
  static const cellule = 96.0, colonnes = 20;
  ui.Image? atlas;
  final Map<String, Rect> cases = {};
  final LinkedHashMap<String, ui.Image> _grandes = LinkedHashMap();
  final Set<String> _enCours = {};
  final void Function() quandPret;

  /// Fichier photo d'une espèce (la photo d'hiver sur la clé d'hiver).
  String Function(String id) source = (id) => id;
  Photos(this.quandPret);

  Future<void> charger(Iterable<String> ids) async {
    final liste = ids.toList();
    if (liste.isEmpty) return quandPret(); // aucune photo (app encore sans photos)
    final lignes = (liste.length / colonnes).ceil();
    final rec = ui.PictureRecorder();
    final c = Canvas(rec);
    final p = Paint()..filterQuality = FilterQuality.medium;
    // décodage par lots (plusieurs à la fois, sans bloquer l'affichage)
    for (var i = 0; i < liste.length; i += 16) {
      final lot = liste.sublist(i, math.min(i + 16, liste.length));
      final imgs = await Future.wait(lot.map((id) => _decoder(id, cellule.toInt())));
      for (var j = 0; j < lot.length; j++) {
        final img = imgs[j] ?? await _decoder(lot[j], cellule.toInt()); // une seconde chance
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

  final Map<String, double> _usage = {}; // dernière utilisation (ms), pour ne jamais jeter une photo à l'écran
  final Map<String, int> _echecs = {};
  final _horloge = Stopwatch()..start();

  /// Photo 240 px découpée en rond (null tant qu'elle n'est pas prête : la demande est lancée).
  /// Un échec de décodage est retenté (jusqu'à 3 fois) au lieu de laisser l'espèce sans photo.
  ui.Image? grande(String id) {
    final t = _horloge.elapsedMilliseconds.toDouble();
    _usage[id] = t;
    final img = _grandes.remove(id);
    if (img != null) {
      _grandes[id] = img; // la plus récemment utilisée en dernier
      return img;
    }
    if ((_echecs[id] ?? 0) < 3 && _enCours.add(id)) {
      _decoder(id, 240).then((src) async {
        if (src == null) {
          _echecs[id] = (_echecs[id] ?? 0) + 1;
          Future.delayed(const Duration(seconds: 2), () {
            _enCours.remove(id);
            quandPret(); // redessine : la photo sera redemandée
          });
          return;
        }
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
        _elaguer();
        quandPret();
      });
    }
    return null;
  }

  /// Garde au plus 90 photos ; ne jette jamais une photo utilisée il y a moins de 2 s
  /// (sinon, quand beaucoup de grandes photos sont à l'écran, elles se chassent l'une l'autre).
  /// La libération attend la fin de l'image en cours de dessin.
  void _elaguer() {
    if (_grandes.length <= 90) return;
    final t = _horloge.elapsedMilliseconds.toDouble();
    final aJeter = <ui.Image>[];
    for (final id in _grandes.keys.toList()) {
      if (_grandes.length - aJeter.length <= 90) break;
      if (t - (_usage[id] ?? 0) < 2000) continue;
      aJeter.add(_grandes.remove(id)!);
    }
    if (aJeter.isNotEmpty) {
      SchedulerBinding.instance.addPostFrameCallback((_) {
        for (final i in aJeter) {
          i.dispose();
        }
      });
    }
  }

  Rect _carre(ui.Image img) {
    final w = img.width.toDouble(), h = img.height.toDouble(), m = math.min(w, h);
    return Rect.fromLTWH((w - m) / 2, (h - m) * 0.4, m, m);
  }

  Future<ui.Image?> _decoder(String id, int taille) async {
    try {
      final data = await SourcesPhotos.mini(source(id));
      final codec = await ui.instantiateImageCodec(data, targetWidth: taille, targetHeight: taille);
      return (await codec.getNextFrame()).image;
    } catch (_) {
      return null;
    }
  }
}
