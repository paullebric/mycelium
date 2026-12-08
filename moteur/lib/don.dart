// Dons : achats intégrés « consommables » de Google Play (facturation Google Play, obligatoire pour
// un don dans l'app). Rien n'est débloqué : l'app remercie, c'est tout. Les produits sont à créer
// dans la Play Console (Monétiser > Produits intégrés) avec les identifiants ci-dessous.
import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:in_app_purchase/in_app_purchase.dart';

/// Identifiants des produits dans la Play Console, du plus petit au plus grand don.
const produitsDon = ['don_2', 'don_5', 'don_10'];

class Dons extends ChangeNotifier {
  /// 'chargement', 'pret', 'indisponible' (web, app non installée depuis Google Play…),
  /// 'paiement' (fenêtre Google Play ouverte), 'attente' (paiement en attente), 'merci', 'erreur'.
  String statut = 'chargement';
  List<ProductDetails> produits = [];
  StreamSubscription<List<PurchaseDetails>>? _abonnement;

  Future<void> initialiser() async {
    if (kIsWeb || defaultTargetPlatform != TargetPlatform.android) return _changer('indisponible');
    try {
      final iap = InAppPurchase.instance;
      _abonnement ??= iap.purchaseStream.listen(_achats, onError: (_) => _changer('erreur'));
      if (!await iap.isAvailable()) return _changer('indisponible');
      final r = await iap.queryProductDetails(produitsDon.toSet());
      produits = [...r.productDetails]..sort((a, b) => a.rawPrice.compareTo(b.rawPrice));
      _changer(produits.isEmpty ? 'indisponible' : 'pret');
    } catch (_) {
      _changer('indisponible');
    }
  }

  Future<void> donner(ProductDetails p) async {
    if (statut == 'paiement') return;
    _changer('paiement');
    try {
      // consommable : on peut redonner autant de fois qu'on veut
      final ok = await InAppPurchase.instance.buyConsumable(purchaseParam: PurchaseParam(productDetails: p));
      if (!ok) _changer('pret');
    } catch (_) {
      _changer('erreur');
    }
  }

  Future<void> _achats(List<PurchaseDetails> achats) async {
    for (final a in achats) {
      switch (a.status) {
        case PurchaseStatus.pending:
          _changer('attente');
        case PurchaseStatus.purchased:
        case PurchaseStatus.restored:
          _changer('merci');
        case PurchaseStatus.error:
          _changer('erreur');
        case PurchaseStatus.canceled:
          _changer('pret');
      }
      if (a.pendingCompletePurchase) await InAppPurchase.instance.completePurchase(a);
    }
  }

  void _changer(String s) {
    statut = s;
    notifyListeners();
  }

  @override
  void dispose() {
    _abonnement?.cancel();
    super.dispose();
  }
}
