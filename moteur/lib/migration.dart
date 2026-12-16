// Reprise des données de l'ancienne application (Capacitor, jusqu'à la version 1.22).
// L'ancienne app gardait le carnet et les réglages dans le stockage de son navigateur intégré
// (localStorage de l'origine https://localhost). Au premier lancement de la nouvelle version, on ouvre
// une page vide sur cette même origine, on relit ce stockage une seule fois et on recopie le carnet
// (fusionné avec celui de la nouvelle app) et les réglages.
import 'dart:async';
import 'dart:convert';
import 'dart:io' show Platform;

import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:material_ui/material_ui.dart';
import 'package:webview_flutter/webview_flutter.dart';

import 'config.dart';
import 'etat.dart';
import 'modele.dart';

const cleMigration = 'mycelium-reprise-capacitor';
List<String> get _clesReglages => [cleAvert, cleTuto, cleOptCarnet, cleDispo];

bool reprisePossible(Stockage st) => app.repriseCapacitor && !kIsWeb && Platform.isAndroid && st.lire(cleMigration) == null;

/// Applique les données relues (clé → valeur) ; renvoie le nombre d'espèces reprises.
int appliquerReprise(Donnees d, Stockage st, Map<String, String> anciennes) {
  var n = 0;
  final carnet = anciennes[cleCarnet];
  if (carnet != null && carnet.isNotEmpty) {
    try {
      n = Carnet(d, st).importer(carnet);
    } catch (_) {}
  }
  for (final k in _clesReglages) {
    final v = anciennes[k];
    if (v != null && st.lire(k) == null) st.ecrire(k, v);
  }
  st.ecrire(cleMigration, 'fait $n');
  return n;
}

/// Écran (noir) affiché le temps de la reprise, au plus quelques secondes, puis [ensuite].
class Reprise extends StatefulWidget {
  final Donnees d;
  final Stockage st;
  final Widget ensuite;
  const Reprise({super.key, required this.d, required this.st, required this.ensuite});
  @override
  State<Reprise> createState() => _RepriseState();
}

class _RepriseState extends State<Reprise> {
  late bool fini = !reprisePossible(widget.st);
  WebViewController? _wv;

  @override
  void initState() {
    super.initState();
    if (!fini) _lancer();
  }

  void _terminer(Map<String, String> donnees) {
    if (fini) return;
    appliquerReprise(widget.d, widget.st, donnees);
    if (mounted) setState(() => fini = true);
  }

  Future<void> _lancer() async {
    final minuterie = Timer(const Duration(seconds: 4), () => _terminer(const {}));
    try {
      final wv = WebViewController()..setJavaScriptMode(JavaScriptMode.unrestricted);
      _wv = wv;
      setState(() {});
      final charge = Completer<void>();
      await wv.setNavigationDelegate(
        NavigationDelegate(
          onPageFinished: (_) {
            if (!charge.isCompleted) charge.complete();
          },
        ),
      );
      await wv.loadHtmlString('<!doctype html><title>reprise</title>', baseUrl: 'https://localhost/');
      await charge.future.timeout(const Duration(seconds: 3));
      final brut = await wv.runJavaScriptReturningResult(
        'JSON.stringify(Object.fromEntries(Object.keys(localStorage).filter(function(k){return k.indexOf("mycelium-")===0||k==="cc-dispo2"}).map(function(k){return [k,localStorage.getItem(k)]})))',
      );
      var texte = brut is String ? brut : '$brut';
      dynamic j = jsonDecode(texte);
      if (j is String) j = jsonDecode(j); // selon la version d'Android, le résultat est encodé une ou deux fois
      minuterie.cancel();
      _terminer({for (final e in (j as Map).entries) '${e.key}': '${e.value}'});
    } catch (_) {
      minuterie.cancel();
      _terminer(const {});
    }
  }

  @override
  Widget build(BuildContext context) {
    if (fini) return widget.ensuite;
    return ColoredBox(
      color: const Color(0xFF0C120F),
      child: Stack(
        children: [
          if (_wv != null)
            Positioned(
              left: 0,
              top: 0,
              width: 1,
              height: 1,
              child: Opacity(opacity: 0.01, child: WebViewWidget(controller: _wv!)),
            ),
        ],
      ),
    );
  }
}
