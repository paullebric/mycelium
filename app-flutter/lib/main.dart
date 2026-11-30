// mycélium — prototype Flutter (étape 2) : la carte seule, pour juger la fluidité sur téléphone.
import 'dart:ui' as ui;

import 'package:flutter/scheduler.dart';
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

import 'carte.dart';
import 'disposition.dart';
import 'modele.dart';
import 'perf.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  SystemChrome.setEnabledSystemUIMode(SystemUiMode.edgeToEdge);
  runApp(const AppMycelium());
}

class AppMycelium extends StatelessWidget {
  const AppMycelium({super.key});
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'mycélium',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        brightness: Brightness.dark,
        scaffoldBackgroundColor: fond,
        colorScheme: const ColorScheme.dark(primary: menthe, surface: Color(0xFF121A15)),
        fontFamily: 'Plex',
      ),
      home: const Accueil(),
    );
  }
}

class Accueil extends StatefulWidget {
  const Accueil({super.key});
  @override
  State<Accueil> createState() => _AccueilState();
}

class _AccueilState extends State<Accueil> with TickerProviderStateMixin {
  CarteControleur? c;
  String dispo = 'eventail';
  bool perf = false;
  final mesure = MesureImages();

  @override
  void initState() {
    super.initState();
    rootBundle.loadString('assets/donnees/donnees.json').then((s) {
      final d = Donnees.depuisTexte(s);
      final vue = ui.PlatformDispatcher.instance.views.first;
      final largeur = vue.physicalSize.width / vue.devicePixelRatio;
      dispo = largeur > 820 ? 'radial' : 'eventail'; // comme le site : radiale sur ordinateur, éventail sur téléphone
      setState(() => c = CarteControleur(d, dispo, this)..surEspece = _fiche);
    });
    SchedulerBinding.instance.addTimingsCallback(mesure.ajouter);
  }

  @override
  void dispose() {
    SchedulerBinding.instance.removeTimingsCallback(mesure.ajouter);
    c?.dispose();
    super.dispose();
  }

  void _fiche(Noeud nd) {
    final sp = nd.sp!;
    final hd = c!.d.photos[sp.id]?['hd'] as String?;
    showModalBottomSheet(
      context: context,
      backgroundColor: const Color(0xFF121A15),
      builder: (_) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(20),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              if (hd != null) ClipOval(child: Image.asset('assets/photos-hd/$hd', width: 110, height: 110, fit: BoxFit.cover, cacheWidth: 330)),
              const SizedBox(width: 16),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      sp.nom,
                      style: const TextStyle(fontFamily: 'Literata', fontStyle: FontStyle.italic, fontSize: 22, color: texte),
                    ),
                    const SizedBox(height: 4),
                    Text(sp.latin, style: const TextStyle(fontSize: 13, color: gris)),
                    const SizedBox(height: 8),
                    Text(
                      sp.statut.label.toUpperCase(),
                      style: TextStyle(fontSize: 12, letterSpacing: 1.4, fontWeight: FontWeight.w600, color: sp.statut.couleur),
                    ),
                    const SizedBox(height: 10),
                    const Text('Prototype : la fiche complète viendra plus tard.', style: TextStyle(fontSize: 11, color: gris)),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final ctl = c;
    return Scaffold(
      body: ctl == null
          ? const Center(child: CircularProgressIndicator())
          : Stack(
              fit: StackFit.expand,
              children: [
                Positioned.fill(child: Carte(ctl)),
                Positioned(
                  left: 0,
                  right: 0,
                  top: 0,
                  child: SafeArea(
                    child: Padding(
                      padding: const EdgeInsets.all(12),
                      child: Row(
                        children: [
                          const Text(
                            'mycélium.',
                            style: TextStyle(fontFamily: 'Literata', fontStyle: FontStyle.italic, fontSize: 24, color: texte),
                          ),
                          const SizedBox(width: 8),
                          const Text('FLUTTER', style: TextStyle(fontSize: 10, color: menthe, letterSpacing: 1.2)),
                          const Spacer(),
                          _bouton(Icons.center_focus_strong, 'Recentrer', ctl.recentrer),
                          const SizedBox(width: 8),
                          PopupMenuButton<String>(
                            tooltip: 'Disposition',
                            initialValue: dispo,
                            color: const Color(0xFF121A15),
                            onSelected: (v) => setState(() {
                              dispo = v;
                              ctl.changerDisposition(v);
                            }),
                            itemBuilder: (_) => [for (final e in nomsDispositions.entries) PopupMenuItem(value: e.key, child: Text(e.value))],
                            child: _icone(Icons.account_tree_outlined),
                          ),
                          const SizedBox(width: 8),
                          _bouton(Icons.speed, 'Mesure de fluidité', () => setState(() => perf = !perf), actif: perf),
                        ],
                      ),
                    ),
                  ),
                ),
                if (perf)
                  Positioned(
                    left: 12,
                    bottom: 12 + MediaQuery.paddingOf(context).bottom,
                    child: ListenableBuilder(listenable: mesure, builder: (_, _) => mesure.panneau()),
                  ),
              ],
            ),
    );
  }

  Widget _icone(IconData i, {bool actif = false}) => Container(
    width: 42,
    height: 42,
    decoration: BoxDecoration(
      color: actif ? menthe : const Color(0xE6121A15),
      border: Border.all(color: menthe.withValues(alpha: .5)),
      borderRadius: BorderRadius.circular(8),
    ),
    child: Icon(i, size: 20, color: actif ? fond : menthe),
  );

  Widget _bouton(IconData i, String aide, VoidCallback f, {bool actif = false}) => Tooltip(
    message: aide,
    child: GestureDetector(
      onTap: f,
      child: _icone(i, actif: actif),
    ),
  );
}
