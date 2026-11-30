// mycélium — application Flutter.
import 'dart:ui' as ui;

import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

import 'carte.dart';
import 'ecran.dart';
import 'etat.dart';
import 'modele.dart';
import 'perf.dart';
import 'stockage_prefs.dart';
import 'style.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  SystemChrome.setEnabledSystemUIMode(SystemUiMode.edgeToEdge);
  SystemChrome.setSystemUIOverlayStyle(
    const SystemUiOverlayStyle(
      statusBarColor: Color(0x00000000),
      systemNavigationBarColor: panneau,
      statusBarIconBrightness: Brightness.light,
      systemNavigationBarIconBrightness: Brightness.light,
    ),
  );
  final st = await StockagePrefs.ouvrir();
  final d = Donnees.depuisTexte(await rootBundle.loadString('assets/donnees/donnees.json'));
  runApp(AppMycelium(d: d, st: st));
}

class AppMycelium extends StatelessWidget {
  final Donnees d;
  final Stockage st;
  const AppMycelium({super.key, required this.d, required this.st});
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'mycélium',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        brightness: Brightness.dark,
        scaffoldBackgroundColor: nuit,
        colorScheme: const ColorScheme.dark(primary: menthe, surface: panneau),
        fontFamily: mono,
        textSelectionTheme: const TextSelectionThemeData(cursorColor: menthe, selectionColor: Color(0x558DF5C0), selectionHandleColor: menthe),
      ),
      home: Accueil(d: d, st: st),
    );
  }
}

class Accueil extends StatefulWidget {
  final Donnees d;
  final Stockage st;
  const Accueil({super.key, required this.d, required this.st});
  @override
  State<Accueil> createState() => AccueilState();
}

class AccueilState extends State<Accueil> with TickerProviderStateMixin {
  late final Carnet carnet = Carnet(widget.d, widget.st);
  late final Filtres filtres = Filtres(widget.d, widget.st);
  late final Reglages reglages = Reglages(widget.st);
  late final Recherche recherche = Recherche(widget.d);
  late final CarteControleur c;
  final mesure = MesureImages();
  String vue = 'carte';

  @override
  void initState() {
    super.initState();
    final vueF = ui.PlatformDispatcher.instance.views.first;
    final telephone = vueF.physicalSize.width / vueF.devicePixelRatio <= 820;
    c = CarteControleur(widget.d, reglages.disposition(telephone), this, carnet: carnet, filtres: filtres)..surAide = _aide;
  }

  @override
  void dispose() {
    c.dispose();
    super.dispose();
  }

  // ---- actions (les panneaux complets arrivent à l'étape 5) ----
  void _vue(String v) {
    if (v == 'carte') {
      setState(() => vue = 'carte');
      return;
    }
    setState(() => vue = v);
    showModalBottomSheet(
      context: context,
      backgroundColor: panneau,
      builder: (_) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Text('Panneau « $v » : à venir (étape 5).', style: mono_(13)),
        ),
      ),
    ).whenComplete(() => setState(() => vue = 'carte'));
  }

  void _aide(Noeud q) {
    showModalBottomSheet(
      context: context,
      backgroundColor: panneau,
      isScrollControlled: true,
      builder: (_) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(20),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                'COMMENT REGARDER ?',
                style: mono_(9.5, couleur: menthe, poids: FontWeight.w500, espacement: .14),
              ),
              const SizedBox(height: 6),
              Text(q.question, style: serif_(20)),
              const SizedBox(height: 10),
              Text((q.q?['aide'] as String?) ?? '', style: mono_(13, hauteur: 1.45)),
            ],
          ),
        ),
      ),
    );
  }

  void _carnet(String act, Espece sp) async {
    if (act == 'trouve') {
      var garder = false;
      if (carnet.mange(sp.id)) {
        garder =
            !(await showDialog<bool>(
                  context: context,
                  builder: (ctx) => AlertDialog(
                    backgroundColor: panneau,
                    content: Text('Retirer cette espèce du carnet (trouvée et mangée) ?', style: mono_(13)),
                    actions: [
                      TextButton(onPressed: () => Navigator.pop(ctx, false), child: const Text('ANNULER')),
                      TextButton(onPressed: () => Navigator.pop(ctx, true), child: const Text('RETIRER')),
                    ],
                  ),
                ) ??
                false);
      }
      if (garder) return;
      carnet.basculerTrouve(sp.id, confirmer: () => true);
    } else {
      carnet.basculerMange(sp.id);
    }
    c.rafraichir();
  }

  void _fiche(Espece sp) => _vue('fiche de ${sp.nom}');

  @override
  Widget build(BuildContext context) {
    return EcranCarte(
      c: c,
      recherche: recherche,
      vueCourante: vue,
      actions: ActionsEcran(vue: _vue, fiche: _fiche, agrandir: _fiche, sosies: _fiche, aide: _aide, carnet: _carnet),
    );
  }
}
