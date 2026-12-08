// Stockage sur le téléphone (shared_preferences) : carnet, réglages, filtres.
import 'package:shared_preferences/shared_preferences.dart';

import 'etat.dart';

class StockagePrefs implements Stockage {
  final SharedPreferencesWithCache p;
  StockagePrefs._(this.p);

  /// Lecture de tout le stockage au démarrage : ensuite les lectures sont immédiates.
  static Future<StockagePrefs> ouvrir() async =>
      StockagePrefs._(await SharedPreferencesWithCache.create(cacheOptions: const SharedPreferencesWithCacheOptions()));

  @override
  String? lire(String cle) => p.getString(cle);

  @override
  void ecrire(String cle, String? valeur) => valeur == null ? p.remove(cle) : p.setString(cle, valeur);
}
