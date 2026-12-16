// Moteur Ombelle : l'application commune (carte, clé, fiches, carnet, filtres, dons).
// Chaque app de la gamme appelle lancer() avec sa configuration et sa palette.
import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:ui' as ui;

import 'package:file_picker/file_picker.dart';
import 'package:flutter/scheduler.dart';
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';
import 'package:path_provider/path_provider.dart';
import 'package:share_plus/share_plus.dart';

import 'accueil.dart';
import 'effets.dart';
import 'carte.dart';
import 'don.dart';
import 'ecran.dart';
import 'etat.dart';
import 'migration.dart';
import 'modele.dart';
import 'pack.dart';
import 'ressources.dart';
import 'panneaux.dart';
import 'perf.dart';
import 'saisons.dart';
import 'stockage_prefs.dart';
import 'config.dart';
import 'style.dart';

Future<void> lancer(ConfigApp config, Palette couleurs) async {
  WidgetsFlutterBinding.ensureInitialized();
  SystemChrome.setEnabledSystemUIMode(SystemUiMode.edgeToEdge);
  final st = await StockagePrefs.ouvrir();
  runApp(await preparerApp(config, couleurs, st));
}

/// Prépare une app de la gamme (config, palette, données) et renvoie son widget.
/// L'app ombelle l'appelle à chaque app ouverte, avec les ressources du pack téléchargé.
Future<Widget> preparerApp(ConfigApp config, Palette couleurs, Stockage st, {Ressources res = const RessourcesApp(), bool packInclus = false, Key? key}) async {
  app = config;
  palette = couleurs;
  ressources = res;
  modeActif = null;
  SourcesPhotos.pack.clear();
  SourcesPhotos.cheminPack = null;
  SystemChrome.setSystemUIOverlayStyle(
    SystemUiOverlayStyle(
      statusBarColor: Color(0x00000000),
      systemNavigationBarColor: panneau,
      statusBarIconBrightness: palette.clair ? Brightness.dark : Brightness.light,
      systemNavigationBarIconBrightness: palette.clair ? Brightness.dark : Brightness.light,
    ),
  );
  final texte = await ressources.texte('donnees/donnees.json');
  final pack = Pack(st, inclus: packInclus);
  await pack.actualiser();
  return AppOmbelle(key: key, texte: texte, st: st, pack: pack);
}

/// L'application : recharge la clé (avec ou sans le pack d'espèces) quand le pack est installé ou masqué.
class AppOmbelle extends StatefulWidget {
  final String texte;
  final Stockage st;
  final Pack pack;
  const AppOmbelle({super.key, required this.texte, required this.st, required this.pack});
  @override
  State<AppOmbelle> createState() => _AppOmbelleState();
}

class _AppOmbelleState extends State<AppOmbelle> with SingleTickerProviderStateMixin {
  final Map<String, Donnees> _d = {};
  late bool avecPack = widget.pack.affiche;
  late final Reglages _reglages = Reglages(widget.st);
  final Palette _paletteBase = palette;
  Saisons? get _saisons => app.saisons;

  /// Clé affichée ('feuilles' / 'hiver'), null si l'app n'a qu'une clé.
  String? cle;

  /// Réponse à la question du démarrage (mois incertains, mode automatique), pour toute la session.
  static final Map<String, String?> _clesSession = {};
  static String? get _cleSession => _clesSession[app.id];
  static set _cleSession(String? v) => _clesSession[app.id] = v;
  bool _demarrerApres = false;

  // transition entre deux clés
  late final AnimationController _trans = AnimationController(vsync: this, duration: const Duration(milliseconds: 1500));
  CustomPainter? _chute;

  Donnees donnees(bool avec) => _d['$avec|$cle'] ??= Donnees.depuisTexte(widget.texte, avecPack: avec, cle: cle);

  String? _cleVoulue() {
    final m = app.modes;
    if (m != null) return m.mode((m.retenir ? _reglages.mode : null) ?? m.parDefaut()).id;
    final s = _saisons;
    if (s == null) return null;
    final mode = _reglages.saison;
    if (mode != 'auto') return mode;
    return _cleSession ?? s.clePour(DateTime.now().month);
  }

  void _appliquerPalette() {
    final m = app.modes;
    if (m != null) modeActif = cle;
    palette = m != null
        ? (m.mode(cle!).palette ?? _paletteBase)
        : cle == 'hiver' && _saisons != null
        ? _saisons!.paletteHiver
        : _paletteBase;
    SystemChrome.setSystemUIOverlayStyle(
      SystemUiOverlayStyle(
        statusBarColor: const Color(0x00000000),
        systemNavigationBarColor: panneau,
        statusBarIconBrightness: palette.clair ? Brightness.dark : Brightness.light,
        systemNavigationBarIconBrightness: palette.clair ? Brightness.dark : Brightness.light,
      ),
    );
  }

  @override
  void initState() {
    super.initState();
    cle = _cleVoulue();
    _appliquerPalette();
    final d = donnees(avecPack);
    if (!widget.pack.inclus) SourcesPhotos.pack.addAll(d.photos.entries.where((e) => e.value['pack'] == true).map((e) => e.key));
    widget.pack.addListener(() {
      if (widget.pack.affiche != avecPack && mounted) setState(() => avecPack = widget.pack.affiche);
    });
  }

  @override
  void dispose() {
    _trans.dispose();
    super.dispose();
  }

  /// Nouveau mode choisi dans la pastille des modes (sente : 'animal', 'empreintes', 'crottes').
  void choisirMode(String id) {
    if (app.modes!.retenir) _reglages.mode = id == app.modes!.modes.first.id ? null : id;
    _allerVers(id);
  }

  /// Nouveau mode choisi dans la pastille ('auto', 'feuilles', 'hiver').
  void choisirSaison(String mode) {
    _reglages.saison = mode;
    if (mode != 'auto') _cleSession = null;
    _allerVers(_cleVoulue());
  }

  /// Réponse à la question du démarrage : renvoie true si la carte affichée convient déjà.
  bool repondreSaison(String c) {
    _cleSession = c;
    if (c == cle) return true;
    _allerVers(c, demarrer: true);
    return false;
  }

  bool get questionSaison {
    final s = _saisons;
    return s != null && _reglages.saison == 'auto' && _cleSession == null && s.incertain(DateTime.now().month);
  }

  void _allerVers(String? nouvelle, {bool demarrer = false}) {
    if (nouvelle == null || nouvelle == cle || _trans.isAnimating) return;
    final reduit = WidgetsBinding.instance.platformDispatcher.accessibilityFeatures.disableAnimations;
    void basculer() => setState(() {
      cle = nouvelle;
      _demarrerApres = demarrer;
      _appliquerPalette();
    });
    if (reduit) return basculer();
    final m = app.modes;
    if (m != null) {
      // piste de pas entre deux groupes (animal ↔ traces), simple bascule dans un même groupe
      final vers = m.mode(nouvelle).palette ?? _paletteBase;
      if (m.transition == 'ciel') {
        _trans.duration = const Duration(milliseconds: 1500);
        _chute = TransitionCiel(_trans, versNuit: nouvelle == m.modeNuit, voile: vers.fond, astre: (nouvelle == m.modeNuit ? vers : palette).accent2);
      } else {
        final piste = m.mode(nouvelle).groupe != m.mode(cle!).groupe;
        _trans.duration = Duration(milliseconds: piste ? 1300 : 450);
        _chute = PistePas(_trans, aller: m.mode(nouvelle).groupe != null, piste: piste, couleur: palette.accent, voile: vers.fond);
      }
      var fait = false;
      void suivre() {
        if (!fait && _trans.value >= .5) {
          fait = true;
          basculer();
        }
      }

      _trans.addListener(suivre);
      setState(() {});
      _trans.forward(from: 0).whenComplete(() {
        _trans.removeListener(suivre);
        if (mounted) setState(() => _chute = null);
      });
      return;
    }
    _trans.duration = const Duration(milliseconds: 1500);
    final vers = nouvelle == 'hiver' ? _saisons!.paletteHiver : _paletteBase;
    final depuis = palette;
    _chute = ChuteFeuilles(
      _trans,
      versHiver: nouvelle == 'hiver',
      couleurs: nouvelle == 'hiver' ? [depuis.accent, depuis.accent2, depuis.accentClair, depuis.gris] : [vers.accent, vers.accent2, vers.accentClair],
      voile: vers.fond,
    );
    var fait = false;
    void suivre() {
      if (!fait && _trans.value >= .5) {
        fait = true;
        basculer();
      }
    }

    _trans.addListener(suivre);
    setState(() {});
    _trans.forward(from: 0).whenComplete(() {
      _trans.removeListener(suivre);
      if (mounted) setState(() => _chute = null);
    });
  }

  @override
  Widget build(BuildContext context) {
    final d = donnees(avecPack), st = widget.st;
    final demarrer = _demarrerApres;
    _demarrerApres = false;
    final appli = MaterialApp(
      title: app.nom,
      debugShowCheckedModeBanner: false,
      scrollBehavior: const DefilementMycelium(),
      theme: ThemeData(
        scrollbarTheme: themeDefilement,
        brightness: palette.clair ? Brightness.light : Brightness.dark,
        scaffoldBackgroundColor: nuit,
        colorScheme: palette.clair ? ColorScheme.light(primary: menthe, surface: panneau) : ColorScheme.dark(primary: menthe, surface: panneau),
        fontFamily: mono,
        textSelectionTheme: TextSelectionThemeData(cursorColor: menthe, selectionColor: menthe.withAlpha(0x55), selectionHandleColor: menthe),
      ),
      home: Reprise(
        d: d,
        st: st,
        ensuite: Accueil(
          key: ValueKey('$avecPack|$cle'),
          d: d,
          st: st,
          pack: widget.pack,
          pastilleMode: app.modes == null ? null : SelecteurMode(m: app.modes!, cle: cle!, choisir: choisirMode),
          sousMode: app.modes == null ? null : SelecteurMode(m: app.modes!, cle: cle!, choisir: choisirMode, niveau: 2),
          saisons: _saisons == null
              ? null
              : ControleSaison(
                  cle: cle!,
                  mode: _reglages.saison,
                  choisir: choisirSaison,
                  question: () => questionSaison,
                  repondre: repondreSaison,
                  demarrerDirect: demarrer,
                ),
        ),
      ),
    );
    final chute = _chute;
    // structure fixe (l'application reste le premier enfant) : ajouter le calque ne la reconstruit pas
    return Directionality(
      textDirection: TextDirection.ltr,
      child: Stack(
        children: [
          appli,
          if (chute != null)
            Positioned.fill(
              child: IgnorePointer(child: CustomPaint(painter: chute)),
            ),
        ],
      ),
    );
  }
}

/// Ce que l'accueil sait des saisons : clé affichée, mode choisi, et de quoi en changer.
class ControleSaison {
  final String cle, mode;
  final void Function(String mode) choisir;
  final bool Function() question;
  final bool Function(String cle) repondre;
  final bool demarrerDirect;
  const ControleSaison({required this.cle, required this.mode, required this.choisir, required this.question, required this.repondre, required this.demarrerDirect});
}

class Accueil extends StatefulWidget {
  final Donnees d;
  final Stockage st;
  final Pack pack;
  final ControleSaison? saisons;

  /// Pastille des modes (apps à plusieurs clés sans saisons), à la place de celle des saisons.
  final Widget? pastilleMode, sousMode;
  const Accueil({super.key, required this.d, required this.st, required this.pack, this.saisons, this.pastilleMode, this.sousMode});
  @override
  State<Accueil> createState() => AccueilState();
}

class AccueilState extends State<Accueil> with TickerProviderStateMixin {
  late final Carnet carnet = Carnet(widget.d, widget.st);
  late final Filtres filtres = Filtres(widget.d, widget.st);
  late final Reglages reglages = Reglages(widget.st);
  final dons = Dons();
  late final Recherche recherche = Recherche(widget.d);
  late final CarteControleur c;
  final mesure = MesureImages();
  bool mesureVisible = false;
  String vue = 'carte'; // 'carte', 'carnet', 'filtres', 'legende', 'reglages'
  Espece? fiche;
  Noeud? aide;
  final tuto = Tuto();
  static bool _dejaOuverte = false;

  /// Notification « Poussées de décembre · 240 espèces » : descend du haut, puis repart après quelques secondes.
  String? _notif;
  bool _notifVisible = false;
  void _annoncerPoussees() {
    final m = filtres.mois;
    _notif = 'Poussées de ${moisLongs[m - 1]} · ${c.vis.nb} espèces';
    Future.delayed(const Duration(milliseconds: 700), () {
      if (mounted) setState(() => _notifVisible = true);
    });
    Future.delayed(const Duration(milliseconds: 4700), () {
      if (mounted) setState(() => _notifVisible = false);
    });
  } // l'avertissement et le guide ne s'affichent qu'au lancement
  bool avert = false;
  final ecran = GlobalKey<EcranCarteState>();
  final cleFicheTrouve = GlobalKey(), cleFicheMange = GlobalKey();
  final effets = <(int, String, Rect)>[];
  int _nEffet = 0;

  Donnees get d => widget.d;

  @override
  void initState() {
    super.initState();
    // poussées du moment : la carte s'ouvre sur le mois en cours (une fois par lancement)
    if (app.poussees && !_dejaOuverte) filtres.mois = DateTime.now().month;
    final vueF = ui.PlatformDispatcher.instance.views.first;
    final telephone = vueF.physicalSize.width / vueF.devicePixelRatio <= 820;
    final reduit = ui.PlatformDispatcher.instance.accessibilityFeatures.disableAnimations;
    c = CarteControleur(d, reglages.disposition(telephone), this, carnet: carnet, filtres: filtres, reduit: reduit)
      ..surAide = _ouvrirAide
      ..surSignal = tuto.signal
      ..eco = reglages.ecoActif;
    if (reglages.eco == 'auto' && !reglages.ecoDetecte) SchedulerBinding.instance.addTimingsCallback(_surveillerFluidite);
    tuto
      ..cibleRect = _cibleTuto
      ..exemple = (() => c.selectionnerEspece(app.exempleTuto ?? d.feuilles.first.sp!.id))
      ..demarre = (() => c.demarre)
      ..especeChoisie = (() => c.selection?.sp != null)
      ..avantFin = _fermerFiche
      ..addListener(() => setState(() {}));
    dons.initialiser();
    final premier = !_dejaOuverte;
    _dejaOuverte = true;
    avert = premier && !reglages.avertissementMasque;
    if (premier && !avert) WidgetsBinding.instance.addPostFrameCallback((_) => _apresAccueil());
    if (widget.saisons?.demarrerDirect ?? false) {
      Future.delayed(const Duration(milliseconds: 450), () => ecran.currentState?.demarrerSansQuestion());
    }
  }

  /// Mois incertain en mode automatique : demande si l'arbre a ses feuilles avant de démarrer.
  Future<bool> _avantDemarrer() async {
    final s = widget.saisons;
    if (s == null || !s.question()) return true;
    final r = await demanderSaison(context, app.saisons!);
    if (r == null || !mounted) return false;
    return s.repondre(r);
  }

  /// Après l'avertissement (ou directement) : le mycélium pousse, puis le guide s'ouvre la première fois.
  void _apresAccueil() {
    ecran.currentState?.lancerPousse();
    if (app.poussees && filtres.mois != 0) _annoncerPoussees();
    if (!reglages.tutoVu) {
      Future.delayed(Duration(milliseconds: c.reduit ? 300 : 1800), () {
        if (!mounted) return;
        reglages.tutoVu = true;
        tuto.lancer();
      });
    }
  }

  Rect? _cibleTuto(String cible) {
    final e = ecran.currentState;
    if (e == null) return null;
    Rect? r(GlobalKey k) {
      final b = k.currentContext?.findRenderObject() as RenderBox?;
      if (b == null || !b.attached || !b.hasSize) return null;
      return b.localToGlobal(Offset.zero) & b.size;
    }

    switch (cible) {
      case 'commencer':
        return c.demarre ? null : r(e.cleCommencer);
      case 'reponses':
        return e.zoneReponses();
      case 'fiche':
        return fiche != null ? null : r(e.cleFiche);
      case 'trouve':
        return fiche != null ? r(cleFicheTrouve) : r(e.cleTrouve);
      case 'mange':
        return fiche != null ? r(cleFicheMange) : r(e.cleMange);
    }
    return null;
  }

  @override
  void dispose() {
    dons.dispose();
    SchedulerBinding.instance.removeTimingsCallback(_surveillerFluidite);
    if (mesureVisible) SchedulerBindingMesure.arreter(mesure);
    c.dispose();
    super.dispose();
  }

  // ======================= Mode économie automatique =======================
  // Les images dessinées (animations, gestes) sont mesurées une fois : si beaucoup dépassent 20 ms,
  // le téléphone est jugé lent et le mode économie s'active (et le reste aux lancements suivants).
  int _nImages = 0, _nLentes = 0;
  void _surveillerFluidite(List<ui.FrameTiming> images) {
    for (final f in images) {
      _nImages++;
      if (_nImages <= 60) continue; // premières images : chargement, compilation des effets
      final ms = math.max(f.buildDuration.inMicroseconds, f.rasterDuration.inMicroseconds) / 1000;
      if (ms > 20) _nLentes++;
    }
    final n = _nImages - 60;
    if (n >= 180 && _nLentes / n > .3) {
      reglages.ecoDetecte = true;
      if (reglages.eco == 'auto') c.eco = true;
      SchedulerBinding.instance.removeTimingsCallback(_surveillerFluidite);
    } else if (n >= 900) {
      SchedulerBinding.instance.removeTimingsCallback(_surveillerFluidite); // téléphone assez rapide
    }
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

  void _ouvrirFiche(Espece sp) {
    setState(() {
      vue = 'carte';
      fiche = sp;
      c.panneauOuvert = true;
    });
    tuto.signal('fiche');
  }

  void _fermerFiche() => setState(() {
    fiche = null;
    c.panneauOuvert = false;
  });

  void _ouvrirAide(Noeud q) => setState(() => aide = q);

  /// Bouton retour d'Android : ferme ce qui est ouvert, du plus récent au plus ancien.
  bool _retour() {
    if (avert) {
      _fermerAvert(reglages.avertissementMasque);
    } else if (tuto.actif) {
      tuto.finir();
    } else if (aide != null) {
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
  void _fermerAvert(bool nePlus) {
    reglages.avertissementMasque = nePlus;
    final premier = avert && !c.demarre;
    setState(() => avert = false);
    if (premier) _apresAccueil();
  }

  Future<void> _carnet(String act, Espece sp, [Rect? bouton]) async {
    final avant = act == 'trouve' ? carnet.trouve(sp.id) : carnet.mange(sp.id);
    if (act == 'trouve') {
      if (carnet.mange(sp.id)) {
        final ok = await showDialog<bool>(
          context: context,
          builder: (ctx) => AlertDialog(
            backgroundColor: panneau,
            shape: RoundedRectangleBorder(side: BorderSide(color: ligne2)),
            content: Text('Retirer cette espèce du carnet (trouvée et ${app.mangeeF}) ?', style: mono_(13, hauteur: 1.45)),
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
    final apres = act == 'trouve' ? carnet.trouve(sp.id) : carnet.mange(sp.id);
    tuto.comestibleChoisi = app.mangeTous || sp.statutId == 'comestible';
    if (!avant && apres) {
      HapticFeedback.lightImpact();
      tuto.signal(act);
      if (bouton != null && !c.reduit) effets.add((_nEffet++, act, bouton));
    }
    setState(() {});
  }

  Future<void> _exporter() async {
    final dir = await getTemporaryDirectory();
    final f = File('${dir.path}/carnet-${app.id}-${carnet.aujourdhui}.json');
    await f.writeAsString(carnet.exporter());
    await SharePlus.instance.share(
      ShareParams(
        files: [XFile(f.path, mimeType: 'application/json')],
        subject: 'Carnet ${app.nom}',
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
      msg = 'Fichier illisible : ce n\'est pas un carnet ${app.nom}.';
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
      Visionneuse.ouvrir(context, Visionneuse(d: d, sp: sp, mode: mode));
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
          pied: large ? null : PanneauFiltres.pied(c, _fermerVue),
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
              tutoriel: () {
                _fermerVue();
                c.recentrerTout();
                Future.delayed(const Duration(milliseconds: 500), () {
                  reglages.tutoVu = true;
                  tuto.lancer();
                });
              },
              avertissement: () {
                _fermerVue();
                setState(() => avert = true);
              },
              pack: widget.pack,
              dons: dons,
              exporter: _exporter,
              importer: _importer,
              nbPack: d.especesPack.length,
              octetsPack: d.octetsPack,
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
            key: ecran,
            c: c,
            recherche: recherche,
            vueCourante: vue,
            selecteurMode: widget.sousMode,
            pastille: widget.saisons == null
                ? widget.pastilleMode
                : PastilleSaison(s: app.saisons!, cle: widget.saisons!.cle, mode: widget.saisons!.mode, choisir: widget.saisons!.choisir),
            avantDemarrer: widget.saisons == null ? null : _avantDemarrer,
            superposition: Stack(
              children: [
                ?panneau,
                if (_notif != null)
                  AnimatedPositioned(
                    duration: Duration(milliseconds: c.reduit ? 0 : 420),
                    curve: _notifVisible ? Curves.easeOutBack : Curves.easeInCubic,
                    left: 0,
                    right: 0,
                    top: _notifVisible ? MediaQuery.of(context).padding.top + 62 : -90,
                    child: Center(
                      child: IgnorePointer(
                        ignoring: !_notifVisible,
                        child: GestureDetector(
                          onTap: () => setState(() => _notifVisible = false),
                          child: Container(
                            padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 11),
                            decoration: BoxDecoration(
                              color: palette.panneau,
                              borderRadius: BorderRadius.circular(22),
                              border: Border.all(color: ambre.withValues(alpha: .7)),
                              boxShadow: const [BoxShadow(color: Color(0x55000000), blurRadius: 18, offset: Offset(0, 6))],
                            ),
                            child: Column(
                              mainAxisSize: MainAxisSize.min,
                              children: [
                                Text(_notif!, style: mono_(12.5, couleur: ambre, poids: FontWeight.w700)),
                                const SizedBox(height: 2),
                                Text('Filtres › Mois pour tout afficher', style: mono_(10.5, couleur: gris)),
                              ],
                            ),
                          ),
                        ),
                      ),
                    ),
                  ),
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
                  cleTrouve: cleFicheTrouve,
                  cleMange: cleFicheMange,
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
          for (final (n, act, b) in effets)
            EffetCarnet(key: ValueKey(n), act: act, bouton: b, fini: () => setState(() => effets.removeWhere((x) => x.$1 == n))),
          if (tuto.actif && !avert) CalqueTuto(tuto),
          if (avert) Avertissement(nbEspeces: d.feuilles.length, masque: reglages.avertissementMasque, fermer: _fermerAvert, dons: dons),
        ],
      ),
    );
  }
}
