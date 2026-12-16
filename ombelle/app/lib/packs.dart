// Téléchargement des apps à la demande : chaque app est un pack Google Play (Play Asset Delivery)
// qui contient ses données, ses photos et ses schémas. Dans un navigateur (essais), les fichiers
// sont servis à côté de l'app, dans apps/<id>/, et le téléchargement est simulé.
import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:ombelle_moteur/moteur.dart';

enum EtatPack { absent, telechargement, installe, indisponible }

class Packs extends ChangeNotifier {
  static const _canal = MethodChannel('ombelle/packs');
  final Stockage st;
  final Map<String, EtatPack> etat = {};
  final Map<String, double> progres = {};
  final Map<String, String> _chemins = {};
  final Map<String, Timer> _suivis = {};
  Packs(this.st);

  bool installe(String id) => etat[id] == EtatPack.installe;

  Future<void> actualiser(Iterable<String> ids) async {
    for (final id in ids) {
      await _lire(id);
    }
    notifyListeners();
  }

  Future<void> _lire(String id) async {
    if (kIsWeb) {
      etat[id] = st.lire('ombelle-pack-$id') == '1' ? EtatPack.installe : (etat[id] ?? EtatPack.absent);
      return;
    }
    try {
      final r = Map<String, dynamic>.from(await _canal.invokeMethod('etat', {'pack': 'pack_$id'}) as Map);
      final s = r['statut'] as String;
      final ch = r['chemin'] as String?;
      if (ch != null) _chemins[id] = ch;
      final o = (r['octets'] as num?)?.toDouble() ?? 0, t = (r['total'] as num?)?.toDouble() ?? 0;
      if (t > 0) progres[id] = o / t;
      etat[id] = switch (s) {
        'installe' when ch != null => EtatPack.installe,
        'installe' || 'telechargement' || 'confirmation' => EtatPack.telechargement,
        'indisponible' => EtatPack.indisponible,
        _ => EtatPack.absent,
      };
      if (s == 'confirmation') await _canal.invokeMethod('confirmer');
      _suivre(id, etat[id] == EtatPack.telechargement);
    } catch (_) {
      etat[id] = EtatPack.indisponible;
    }
  }

  Future<void> telecharger(String id) async {
    etat[id] = EtatPack.telechargement;
    progres[id] = 0;
    notifyListeners();
    if (kIsWeb) {
      // essai dans un navigateur : téléchargement simulé
      var p = 0.0;
      _suivis[id]?.cancel();
      _suivis[id] = Timer.periodic(const Duration(milliseconds: 80), (t) {
        p += .04;
        progres[id] = p.clamp(0, 1);
        if (p >= 1) {
          t.cancel();
          st.ecrire('ombelle-pack-$id', '1');
          etat[id] = EtatPack.installe;
        }
        notifyListeners();
      });
      return;
    }
    try {
      await _canal.invokeMethod('telecharger', {'pack': 'pack_$id'});
      _suivre(id, true);
    } catch (_) {
      etat[id] = EtatPack.indisponible;
      notifyListeners();
    }
  }

  Future<void> supprimer(String id) async {
    if (kIsWeb) {
      st.ecrire('ombelle-pack-$id', null);
    } else {
      try {
        await _canal.invokeMethod('supprimer', {'pack': 'pack_$id'});
      } catch (_) {}
    }
    etat[id] = EtatPack.absent;
    _chemins.remove(id);
    notifyListeners();
  }

  void _suivre(String id, bool oui) {
    _suivis[id]?.cancel();
    if (oui) {
      _suivis[id] = Timer(const Duration(milliseconds: 600), () async {
        await _lire(id);
        notifyListeners();
      });
    }
  }

  /// Où l'app lit ses fichiers une fois téléchargée.
  Ressources ressources(String id) => kIsWeb ? RessourcesReseau('${Uri.base.resolve('apps/$id/')}') : RessourcesDossier('${_chemins[id]}/$id');

  @override
  void dispose() {
    for (final t in _suivis.values) {
      t.cancel();
    }
    super.dispose();
  }
}
