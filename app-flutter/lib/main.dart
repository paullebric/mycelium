// mycélium — application Flutter.
import 'dart:convert';
import 'dart:io';
import 'dart:ui' as ui;

import 'package:file_picker/file_picker.dart';
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';
import 'package:path_provider/path_provider.dart';
import 'package:share_plus/share_plus.dart';

import 'carte.dart';
import 'ecran.dart';
import 'etat.dart';
import 'modele.dart';
import 'panneaux.dart';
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
  bool mesureVisible = false;
  String vue = 'carte'; // 'carte', 'carnet', 'filtres', 'legende', 'reglages'
  Espece? fiche;
  Noeud? aide;

  Donnees get d => widget.d;

  @override
  void initState() {
    super.initState();
    final vueF = ui.PlatformDispatcher.instance.views.first;
    final telephone = vueF.physicalSize.width / vueF.devicePixelRatio <= 820;
    c = CarteControleur(d, reglages.disposition(telephone), this, carnet: carnet, filtres: filtres)..surAide = _ouvrirAide;
  }

  @override
  void dispose() {
    if (mesureVisible) SchedulerBindingMesure.arreter(mesure);
    c.dispose();
    super.dispose();
  }

  // ======================= Navigation entre les vues =======================
  void montrerVue(String v) {
    setState(() {
      if (v == 'carte' && vue == 'carte') {
        fiche = null;
        c.recentrer();
        return;
      }
      vue = v == vue ? 'carte' : v;
      if (vue != 'carte') fiche = null;
      c.panneauOuvert = vue != 'carte' || fiche != null;
    });
  }

  void _fermerVue() => setState(() {
    vue = 'carte';
    c.panneauOuvert = fiche != null;
  });

  void _ouvrirFiche(Espece sp) => setState(() {
    vue = 'carte';
    fiche = sp;
    c.panneauOuvert = true;
  });

  void _fermerFiche() => setState(() {
    fiche = null;
    c.panneauOuvert = false;
  });

  void _ouvrirAide(Noeud q) => setState(() => aide = q);

  /// Bouton retour d'Android : ferme ce qui est ouvert, du plus récent au plus ancien.
  bool _retour() {
    if (aide != null) {
      setState(() => aide = null);
    } else if (fiche != null) {
      _fermerFiche();
    } else if (vue != 'carte') {
      _fermerVue();
    } else if (c.selection != null || c.focusNd != null) {
      c.quitterFocus();
    } else {
      return false;
    }
    return true;
  }

  // ======================= Carnet =======================
  Future<void> _carnet(String act, Espece sp) async {
    if (act == 'trouve') {
      if (carnet.mange(sp.id)) {
        final ok = await showDialog<bool>(
          context: context,
          builder: (ctx) => AlertDialog(
            backgroundColor: panneau,
            shape: const RoundedRectangleBorder(side: BorderSide(color: ligne2)),
            content: Text('Retirer cette espèce du carnet (trouvée et mangée) ?', style: mono_(13, hauteur: 1.45)),
            actions: [
              TextButton(
                onPressed: () => Navigator.pop(ctx, false),
                child: Text(
                  'ANNULER',
                  style: mono_(11, couleur: gris, poids: FontWeight.w600),
                ),
              ),
              TextButton(
                onPressed: () => Navigator.pop(ctx, true),
                child: Text(
                  'RETIRER',
                  style: mono_(11, couleur: menthe, poids: FontWeight.w600),
                ),
              ),
            ],
          ),
        );
        if (ok != true) return;
      }
      carnet.basculerTrouve(sp.id, confirmer: () => true);
    } else {
      carnet.basculerMange(sp.id);
    }
    c.rafraichir();
    setState(() {});
  }

  Future<void> _exporter() async {
    final dir = await getTemporaryDirectory();
    final f = File('${dir.path}/carnet-mycelium-${carnet.aujourdhui}.json');
    await f.writeAsString(carnet.exporter());
    await SharePlus.instance.share(
      ShareParams(
        files: [XFile(f.path, mimeType: 'application/json')],
        subject: 'Carnet mycélium',
      ),
    );
  }

  Future<void> _importer() async {
    final r = await FilePicker.pickFiles(type: FileType.any);
    if (r.isEmpty || !mounted) return;
    final octets = await r.single.readAsBytes();
    if (!mounted) return;
    String msg;
    try {
      final n = carnet.importer(utf8.decode(octets));
      msg = '$n espèce${n > 1 ? 's' : ''} importée${n > 1 ? 's' : ''} dans le carnet.';
      c.rafraichir();
    } catch (_) {
      msg = 'Fichier illisible : ce n\'est pas un carnet mycélium.';
    }
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        backgroundColor: panneau,
        content: Text(msg, style: mono_(12)),
      ),
    );
    setState(() {});
  }

  // ======================= Visionneuse =======================
  void _agrandir(Espece sp, [String mode = 'photo']) =>
      Visionneuse.ouvrir(context, Visionneuse(d: d, sp: sp, mode: d.photos.containsKey(sp.id) ? mode : 'schema'));
  void _comparer(Espece sp, [Espece? comp]) {
    final conf = sp.confusions.map((x) => d.esp[x]).whereType<Espece>().toList()
      ..sort((a, b) => ordreStatuts.indexOf(a.statutId).compareTo(ordreStatuts.indexOf(b.statutId)));
    if (conf.isEmpty) return;
    Visionneuse.ouvrir(context, Visionneuse(d: d, sp: sp, comp: comp ?? conf.first));
  }

  // ======================= Construction =======================
  @override
  Widget build(BuildContext context) {
    final large = c.large;
    Widget? panneau;
    switch (vue) {
      case 'filtres':
        panneau = CadreDemi(
          large: large,
          fermer: _fermerVue,
          enfant: PanneauFiltres(c: c, fermer: _fermerVue),
        );
      case 'legende':
        panneau = CadreDemi(
          large: large,
          fermer: _fermerVue,
          enfant: PanneauLegende(d: d, fermer: _fermerVue),
        );
      case 'reglages':
        panneau = CadreDemi(
          large: large,
          fermer: _fermerVue,
          enfant: StatefulBuilder(
            builder: (ctx, maj) => PanneauReglages(
              c: c,
              reglages: reglages,
              fermer: _fermerVue,
              tutoriel: () => _fermerVue(),
              avertissement: () => _fermerVue(),
              mesure: mesureVisible,
              basculerMesure: () {
                setState(() => mesureVisible = !mesureVisible);
                mesureVisible ? SchedulerBindingMesure.demarrer(mesure) : SchedulerBindingMesure.arreter(mesure);
              },
            ),
          ),
        );
      case 'carnet':
        panneau = CadrePlein(
          large: large,
          enfant: PanneauCarnet(
            c: c,
            fermer: _fermerVue,
            choisir: (id) {
              _fermerVue();
              c.selectionnerEspece(id);
            },
            exporter: _exporter,
            importer: _importer,
          ),
        );
    }
    final mq = MediaQuery.of(context);
    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (fait, _) {
        if (fait) return;
        if (!_retour()) SystemNavigator.pop();
      },
      child: Stack(
        children: [
          EcranCarte(
            c: c,
            recherche: recherche,
            vueCourante: vue,
            superposition: Stack(
              children: [
                ?panneau,
                if (mesureVisible)
                  Positioned(
                    left: 12,
                    bottom: 100,
                    child: IgnorePointer(
                      child: ListenableBuilder(listenable: mesure, builder: (_, _) => mesure.panneau()),
                    ),
                  ),
              ],
            ),
            actions: ActionsEcran(
              vue: montrerVue,
              fiche: _ouvrirFiche,
              agrandir: (sp) => _agrandir(sp),
              sosies: (sp) => _comparer(sp),
              aide: _ouvrirAide,
              carnet: _carnet,
            ),
          ),
          if (fiche != null)
            Positioned(
              top: 0,
              bottom: large ? 54 + mq.padding.bottom : 0,
              right: 0,
              width: large ? 440 : mq.size.width,
              child: ListenableBuilder(
                listenable: c,
                builder: (_, _) => Fiche(
                  key: ValueKey(fiche!.id),
                  c: c,
                  sp: fiche!,
                  fermer: _fermerFiche,
                  carnet: _carnet,
                  agrandir: _agrandir,
                  comparer: _comparer,
                  allerQuestion: (q) {
                    _fermerFiche();
                    c.activerNoeud(q);
                  },
                ),
              ),
            ),
          if (aide != null)
            AideQuestion(
              d: d,
              nd: aide!,
              fermer: () => setState(() => aide = null),
              aller: (n) {
                setState(() => aide = null);
                c.activerNoeud(n);
              },
              agrandir: (i) => Visionneuse.ouvrir(context, Visionneuse(d: d, aide: aide, indice: i)),
            ),
        ],
      ),
    );
  }
}
