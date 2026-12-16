// Pack d'espèces « plus » : 117 espèces en option, dont les photos sont téléchargées à la demande
// par Google Play (Play Asset Delivery, module android/especes_plus). Leurs fiches et leur place dans
// la clé sont toujours dans l'app ; sans le pack, elles sont simplement retirées de la clé.
import 'config.dart';
import 'dart:async';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

import 'etat.dart';
import 'ressources.dart';

String get clePackAffiche => '${app.id}-pack-plus'; // '0' : pack installé mais masqué

/// Où lire les photos : dans l'app, ou dans le dossier du pack téléchargé.
class SourcesPhotos {
  static String? cheminPack; // dossier « assets » du pack installé
  static final Set<String> pack = {}; // espèces dont les photos sont dans le pack

  static bool dansPack(String id) => pack.contains(id);

  static File _fichier(String rel) => File('$cheminPack/pack/$rel');

  /// Miniature 240 px (octets JPEG).
  static Future<Uint8List> mini(String id) async {
    if (dansPack(id)) return _fichier('photos/$id.jpg').readAsBytes();
    return ressources.octets('photos/$id.jpg');
  }

  /// Image d'une espèce : HD (fichier [hd] si connu) ou miniature.
  static ImageProvider image(String id, {String? hd}) {
    if (dansPack(id)) return FileImage(_fichier(hd != null ? 'photos-hd/$hd' : 'photos/$id.jpg'));
    return ressources.image(hd != null ? 'photos-hd/$hd' : 'photos/$id.jpg');
  }
}

class Pack extends ChangeNotifier {
  static MethodChannel get _canal => MethodChannel('${app.id}/pack');
  final Stockage st;
  String statut = 'inconnu'; // absent, telechargement, confirmation, installe, echec, indisponible
  int octets = 0, total = 0;
  String? erreur;
  Timer? _suivi;
  /// Pack livré avec l'app (app ombelle : ses photos sont rangées avec les autres).
  final bool inclus;
  Pack(this.st, {this.inclus = false});

  bool get installe => statut == 'installe';
  bool get affiche => installe && st.lire(clePackAffiche) != '0';
  set affiche(bool v) {
    st.ecrire(clePackAffiche, v ? '1' : '0');
    notifyListeners();
  }

  /// Lit l'état auprès de Google Play (au démarrage, puis pendant un téléchargement).
  Future<void> actualiser() async {
    if (inclus) {
      statut = 'installe';
      notifyListeners();
      return;
    }
    if (kIsWeb || !Platform.isAndroid) {
      statut = 'indisponible';
      notifyListeners();
      return;
    }
    try {
      final r = Map<String, dynamic>.from(await _canal.invokeMethod('etat') as Map);
      statut = r['statut'] as String;
      octets = (r['octets'] as num?)?.toInt() ?? octets;
      total = (r['total'] as num?)?.toInt() ?? total;
      erreur = r['erreur'] as String?;
      final ch = r['chemin'] as String?;
      if (ch != null) SourcesPhotos.cheminPack = ch;
      if (statut == 'installe' && ch == null) statut = 'telechargement'; // transfert pas tout à fait fini
    } catch (e) {
      statut = 'indisponible';
      erreur = '$e';
    }
    if (statut == 'confirmation') await _canal.invokeMethod('confirmer');
    _suivre(statut == 'telechargement' || statut == 'confirmation');
    notifyListeners();
  }

  Future<void> telecharger() async {
    statut = 'telechargement';
    octets = 0;
    notifyListeners();
    try {
      final r = await _canal.invokeMethod('telecharger');
      if (r is Map && r['statut'] == 'indisponible') {
        statut = 'indisponible';
        erreur = r['erreur'] as String?;
        notifyListeners();
        return;
      }
    } catch (e) {
      statut = 'indisponible';
      erreur = '$e';
      notifyListeners();
      return;
    }
    st.ecrire(clePackAffiche, '1');
    _suivre(true);
  }

  Future<void> supprimer() async {
    try {
      await _canal.invokeMethod('supprimer');
    } catch (_) {}
    SourcesPhotos.cheminPack = null;
    statut = 'absent';
    notifyListeners();
  }

  void _suivre(bool oui) {
    _suivi?.cancel();
    if (oui) _suivi = Timer(const Duration(milliseconds: 600), actualiser);
  }

  @override
  void dispose() {
    _suivi?.cancel();
    super.dispose();
  }
}
