// ombelle : toute la gamme Ombelle dans une seule app. Chaque app se télécharge à la demande
// et s'ouvre avec le même moteur et la même configuration que l'app séparée.
import 'package:material_ui/material_ui.dart';
import 'package:flutter/services.dart';
import 'package:ombelle_moteur/moteur.dart';

import 'accueil.dart';
import 'carnet_gamme.dart';
import 'reglages.dart';
import 'catalogue.dart';
import 'packs.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  SystemChrome.setEnabledSystemUIMode(SystemUiMode.edgeToEdge);
  final st = await StockagePrefs.ouvrir();
  final packs = Packs(st);
  await packs.actualiser(catalogue.map((a) => a.id));
  runApp(Ombelle(st: st, packs: packs));
}

class Ombelle extends StatefulWidget {
  final Stockage st;
  final Packs packs;
  const Ombelle({super.key, required this.st, required this.packs});
  @override
  State<Ombelle> createState() => _OmbelleState();
}

class _OmbelleState extends State<Ombelle> with WidgetsBindingObserver {
  final _messager = GlobalKey<ScaffoldMessengerState>();
  final _nav = GlobalKey<NavigatorState>();
  Widget? _app; // app de la gamme ouverte
  int _onglet = 0;

  @override
  void initState() {
    super.initState();
    _barreSysteme();
    widget.packs.addListener(_maj);
    WidgetsBinding.instance.addObserver(this);
    _verifierPartage();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState s) {
    if (s == AppLifecycleState.resumed) _verifierPartage();
  }

  /// Carnet envoyé par une app séparée (partage Android) : importé dès l'ouverture d'ombelle.
  Future<void> _verifierPartage() async {
    final t = await carnetRecu();
    if (t == null || !mounted) return;
    if (_app != null) _fermer();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final c = _nav.currentContext;
      if (c != null) annoncerImport(c, widget.st, t, _maj);
    });
  }

  void _maj() {
    if (mounted) setState(() {});
  }

  void _barreSysteme() => SystemChrome.setSystemUIOverlayStyle(
    const SystemUiOverlayStyle(
      statusBarColor: Color(0x00000000),
      systemNavigationBarColor: barreOmbelle,
      statusBarIconBrightness: Brightness.dark,
      systemNavigationBarIconBrightness: Brightness.dark,
    ),
  );

  Future<void> _ouvrir(AppGamme a) async {
    retourGamme = _fermer;
    final w = await preparerApp(a.config, a.palette, widget.st, res: widget.packs.ressources(a.id), packInclus: true, key: ValueKey(a.id));
    if (mounted) setState(() => _app = w);
  }

  void _fermer() {
    setState(() => _app = null);
    _barreSysteme();
  }

  @override
  Widget build(BuildContext context) {
    final app = _app;
    if (app != null) {
      return PopScope(
        canPop: false,
        onPopInvokedWithResult: (pop, _) {
          if (!pop) _fermer();
        },
        child: app,
      );
    }
    return MaterialApp(
      title: 'ombelle',
      scaffoldMessengerKey: _messager,
      navigatorKey: _nav,
      debugShowCheckedModeBanner: false,
      theme: ThemeData(scaffoldBackgroundColor: fondOmbelle, fontFamily: 'Plex', colorScheme: ColorScheme.light(primary: ardoise, surface: barreOmbelle)),
      home: Scaffold(
        body: SafeArea(
          bottom: false,
          child: Column(
            children: [
              _entete(),
              Expanded(
                child: switch (_onglet) {
                  0 => AccueilGamme(st: widget.st, packs: widget.packs, ouvrir: _ouvrir),
                  1 => CarnetGamme(st: widget.st, packs: widget.packs),
                  2 => StatsGamme(st: widget.st),
                  _ => const SoutenirGamme(),
                },
              ),
            ],
          ),
        ),
        bottomNavigationBar: _barre(),
      ),
    );
  }

  Widget _entete() => Padding(
    padding: const EdgeInsets.fromLTRB(22, 14, 16, 0),
    child: Row(
      children: [
        Text.rich(TextSpan(text: 'ombelle', style: serifO(30, it: true), children: [TextSpan(text: '.', style: serifO(30, c: accentOmbelle))])),
        const Spacer(),
        Semantics(
          button: true,
          label: 'Réglages',
          child: GestureDetector(
            onTap: () => _nav.currentState?.push(MaterialPageRoute(builder: (_) => ReglagesGamme(st: widget.st, packs: widget.packs, maj: _maj))),
            child: Container(
              width: 42,
              height: 42,
              decoration: BoxDecoration(color: barreOmbelle, shape: BoxShape.circle, border: Border.all(color: ligneOmbelle)),
              child: const Icon(Icons.settings_outlined, color: grisOmbelle, size: 21),
            ),
          ),
        ),
      ],
    ),
  );

  Widget _barre() {
    const onglets = [('Accueil', Icons.blur_circular_outlined), ('Carnet', Icons.menu_book_outlined), ('Stats', Icons.insights_outlined), ('Soutenir', Icons.favorite_border)];
    return Container(
      decoration: const BoxDecoration(color: barreOmbelle, border: Border(top: BorderSide(color: ligneOmbelle))),
      child: SafeArea(
        top: false,
        child: SizedBox(
          height: 64,
          child: Row(
            children: [
              for (var i = 0; i < onglets.length; i++)
                Expanded(
                  child: GestureDetector(
                    behavior: HitTestBehavior.opaque,
                    onTap: () => setState(() => _onglet = i),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 4),
                          decoration: BoxDecoration(color: _onglet == i ? ardoise.withValues(alpha: .1) : null, borderRadius: BorderRadius.circular(14)),
                          child: Icon(onglets[i].$2, size: 21, color: _onglet == i ? ardoise : grisOmbelle),
                        ),
                        const SizedBox(height: 3),
                        Text(onglets[i].$1, style: monoO(11.5, c: _onglet == i ? encreOmbelle : grisOmbelle, p: _onglet == i ? FontWeight.w600 : FontWeight.w400)),
                      ],
                    ),
                  ),
                ),
            ],
          ),
        ),
      ),
    );
  }
}
