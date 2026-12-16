// Écran principal : en-tête (réglages, logo, recherche, mois), fil d'Ariane, carte, mini-carte,
// « Quitter le focus », « Démarrer l'identification », volet du bas, navigation basse.
// Mise en page reprise du site (src/template.html, src/page.css).
import 'dart:math' as math;
import 'dart:ui' as ui;

import 'package:material_ui/material_ui.dart';

import 'carte.dart';
import 'chemin_svg.dart';
import 'etat.dart';
import 'icones.dart';
import 'logo_ombelle.dart';
import 'modele.dart';
import 'pack.dart';
import 'effets.dart';
import 'config.dart';
import 'style.dart';

/// ActionsEcran de l'écran confiées à l'application (panneaux, fiche, aide).
class ActionsEcran {
  final void Function(String vue) vue; // 'carnet', 'filtres', 'legende', 'reglages'
  final void Function(Espece sp) fiche;
  final void Function(Espece sp) agrandir;
  final void Function(Espece sp) sosies;
  final void Function(Noeud q) aide;
  final void Function(String act, Espece sp, Rect? bouton) carnet; // 'trouve' ou 'mange' ; bouton : pour l'effet
  const ActionsEcran({required this.vue, required this.fiche, required this.agrandir, required this.sosies, required this.aide, required this.carnet});
}

class EcranCarte extends StatefulWidget {
  final CarteControleur c;
  final Recherche recherche;
  final ActionsEcran actions;
  final String vueCourante;
  final Widget? superposition; // panneau ouvert, etc.
  final Widget? pastille; // pastille de saison dans l'en-tête (apps à deux clés)
  final Widget? selecteurMode; // sélecteur des modes, centré sous l'en-tête (sente : animal / traces)
  final Future<bool> Function()? avantDemarrer; // false : le démarrage est repris ailleurs (changement de clé)
  const EcranCarte({
    super.key,
    required this.c,
    required this.recherche,
    required this.actions,
    this.vueCourante = 'carte',
    this.superposition,
    this.pastille,
    this.selecteurMode,
    this.avantDemarrer,
  });
  @override
  State<EcranCarte> createState() => EcranCarteState();
}

class EcranCarteState extends State<EcranCarte> with TickerProviderStateMixin {
  CarteControleur get c => widget.c;
  final cleCarte = GlobalKey(),
      cleBarre = GlobalKey(),
      cleAriane = GlobalKey(),
      cleMini = GlobalKey(),
      cleFocus = GlobalKey(),
      cleVolet = GlobalKey(),
      cleCommencer = GlobalKey(),
      cleFiche = GlobalKey(),
      cleTrouve = GlobalKey(),
      cleMange = GlobalKey();
  late final AnimationController _pousse = AnimationController(vsync: this, duration: const Duration(milliseconds: 2000), value: 1);
  late final AnimationController _respire = AnimationController(vsync: this, duration: const Duration(milliseconds: 3200))..repeat();
  late final AnimationController _gigue = AnimationController(vsync: this, duration: const Duration(milliseconds: 2600));
  late final AnimationController _spore = AnimationController(vsync: this, duration: const Duration(milliseconds: 900));
  late final AnimationController _ondes = AnimationController(vsync: this, duration: const Duration(milliseconds: 700));
  final _champ = TextEditingController();
  final _focusChamp = FocusNode();
  List<Resultat> _resultats = [];

  @override
  void initState() {
    super.initState();
    c.rectsInterface = _rectsInterface;
    c.addListener(_majGigue);
    _champ.addListener(() => setState(() => _resultats = widget.recherche.chercher(_champ.text)));
  }

  /// Rectangle (coordonnées écran) d'un élément de l'interface, ou null s'il n'est pas affiché.
  Rect? rectDe(GlobalKey k) {
    final b = k.currentContext?.findRenderObject() as RenderBox?;
    if (b == null || !b.attached || !b.hasSize) return null;
    return b.localToGlobal(Offset.zero) & b.size;
  }

  /// Démarrage : une onde part de la première question et allume la carte.
  void lancerPousse() {
    if (c.calme) return;
    _pousse.forward(from: 0);
  }

  /// Zone des réponses de la question en cours (écran), pour le tutoriel.
  Rect? zoneReponses() {
    final carte = rectDe(cleCarte);
    if (carte == null || c.repsPlacees.isEmpty) return null;
    var r = Rect.zero;
    var premier = true;
    for (final x in c.repsPlacees) {
      final p = c.cam.versEcran(x.x, x.y) + carte.topLeft;
      final q = Rect.fromLTRB(p.dx - 60, p.dy - 22, p.dx + 60, p.dy + 40);
      r = premier ? q : r.expandToInclude(q);
      premier = false;
    }
    return r.intersect(carte.deflate(4));
  }

  @override
  void dispose() {
    _pousse.dispose();
    c.removeListener(_majGigue);
    _respire.dispose();
    _gigue.dispose();
    _spore.dispose();
    _ondes.dispose();
    _champ.dispose();
    _focusChamp.dispose();
    super.dispose();
  }

  void _majGigue() {
    final doit = c.bloque && !c.calme && c.selection != null && c.selection!.sp == null;
    if (doit && !_gigue.isAnimating) _gigue.repeat();
    if (!doit && _gigue.isAnimating) _gigue.reset();
    // ondes du bouton Démarrer : arrêtées en mode économie
    if (c.calme && _respire.isAnimating) _respire.stop();
    if (!c.calme && !_respire.isAnimating) _respire.repeat();
  }

  /// Zones couvertes par l'interface, en coordonnées de la carte (les réponses ne s'y posent pas).
  List<Rect> _rectsInterface() {
    final carte = cleCarte.currentContext?.findRenderObject() as RenderBox?;
    if (carte == null || !carte.attached) return const [];
    final o = carte.localToGlobal(Offset.zero);
    final r = <Rect>[];
    for (final k in [cleBarre, cleAriane, cleMini, cleFocus, cleVolet, cleCommencer]) {
      final b = k.currentContext?.findRenderObject() as RenderBox?;
      if (b == null || !b.attached || !b.hasSize) continue;
      final p = b.localToGlobal(Offset.zero) - o;
      var rect = p & b.size;
      if (k == cleVolet && c.selection?.sp == null) rect = Rect.fromLTRB(rect.left, rect.top + 28, rect.right, rect.bottom);
      r.add(rect);
    }
    return r;
  }

  @override
  Widget build(BuildContext context) {
    final mq = MediaQuery.of(context);
    c.margeHaut = mq.padding.top;
    return Scaffold(
      resizeToAvoidBottomInset: false,
      body: Column(
        children: [
          Expanded(
            child: Stack(
              fit: StackFit.expand,
              children: [
                // ouverture : une onde part de la racine et allume la carte, déjà là en fantôme
                AnimatedBuilder(
                  animation: _pousse,
                  builder: (_, enfant) {
                    if (_pousse.value >= 1) return enfant!;
                    final o = c.positionRacine(), T = c.taille;
                    final rMax = [Offset.zero, Offset(T.width, 0), Offset(0, T.height), Offset(T.width, T.height)].map((p) => (p - o).distance).reduce(math.max) + 80;
                    final r = math.max(1.0, Curves.easeInOutSine.transform(_pousse.value) * rMax);
                    return Stack(
                      fit: StackFit.expand,
                      children: [
                        ShaderMask(
                          blendMode: BlendMode.dstIn,
                          shaderCallback: (_) => ui.Gradient.radial(o, r, const [Color(0xFFFFFFFF), Color(0xFFFFFFFF), Color(0x14FFFFFF)], [0, math.max(0, (r - 70) / r), 1]),
                          child: enfant,
                        ),
                        IgnorePointer(child: CustomPaint(painter: _Onde(o, r, 1 - _pousse.value))),
                      ],
                    );
                  },
                  child: Carte(c, key: cleCarte),
                ),
                ListenableBuilder(listenable: c, builder: (_, _) => _surCarte(context)),
                if (widget.superposition != null) widget.superposition!,
              ],
            ),
          ),
          _nav(mq.padding.bottom),
        ],
      ),
    );
  }

  // ======================= Éléments posés sur la carte =======================
  Widget _surCarte(BuildContext context) {
    final mq = MediaQuery.of(context), haut = mq.padding.top;
    final sel = c.selection;
    return Stack(
      children: [
        // volet du bas
        Positioned(
          left: 0,
          right: 0,
          bottom: 0,
          child: Center(
            child: SizedBox(key: cleVolet, width: math.min(560, mq.size.width), child: _volet()),
          ),
        ),
        // mini-carte et Recentrer, en bas à droite au-dessus du volet
        AnimatedPositioned(
          duration: Duration(milliseconds: c.reduit ? 0 : 320),
          curve: Curves.easeOutCubic,
          right: 10,
          bottom: sel == null
              ? 100
              : sel.sp == null
              ? 96
              : hauteurVoletEspece(sel.sp!.confusions.any(c.d.esp.containsKey)) + 12,
          child: SizedBox(key: cleMini, child: _miniCarte()),
        ),
        // Démarrer l'identification
        if (!c.demarre) _commencer(),
        // fil d'Ariane
        if (sel != null || c.focusNd != null) Positioned(left: 0, right: 0, top: 60 + haut, child: _ariane(sel)),
        // aperçu d'une espèce (appui long)
        if (c.apercu != null) _apercu(c.apercu!.$1, c.apercu!.$2),
        // en-tête
        Positioned(left: 0, right: 0, top: 0, child: _barre(haut)),
        // sélecteur des modes : visible avant de commencer (le fil des questions prend sa place ensuite)
        if (widget.selecteurMode != null)
          Positioned(
            left: 0,
            right: 0,
            top: math.max(10, haut) + 46,
            child: IgnorePointer(
              ignoring: c.questionCourante != null || sel != null,
              child: AnimatedOpacity(
                opacity: c.questionCourante != null || sel != null ? 0 : 1,
                duration: Duration(milliseconds: c.reduit ? 0 : 220),
                child: Align(alignment: Alignment.centerRight, child: Padding(padding: const EdgeInsets.only(right: 60), child: widget.selecteurMode)),
              ),
            ),
          ),
        if (_resultats.isNotEmpty || (_champ.text.isNotEmpty && _focusChamp.hasFocus))
          Positioned(left: 12, right: 12, top: 56 + haut, child: _listeResultats()),
      ],
    );
  }

  /// Carte flottante au-dessus du doigt pendant un appui long sur une espèce.
  Widget _apercu(Espece sp, Offset doigt) {
    const lw = 250.0, lh = 112.0;
    final w = c.taille.width;
    final x = (doigt.dx - lw / 2).clamp(10.0, math.max(10.0, w - lw - 10)).toDouble();
    var y = doigt.dy - lh - 34;
    if (y < 70 + MediaQuery.of(context).padding.top) y = doigt.dy + 34;
    final mois = moisLisibles(sp.j['mois'] as List?);
    return Positioned(
      left: x,
      top: y,
      child: IgnorePointer(
        child: TweenAnimationBuilder<double>(
          tween: Tween(begin: 0, end: 1),
          duration: Duration(milliseconds: c.reduit ? 0 : 220),
          curve: const Cubic(.2, .9, .3, 1.2),
          builder: (_, t, enfant) => Opacity(
            opacity: t.clamp(0, 1),
            child: Transform.scale(scale: .85 + .15 * t, alignment: Alignment.bottomCenter, child: enfant),
          ),
          child: Container(
            width: lw,
            height: lh,
            padding: const EdgeInsets.all(10),
            decoration: BoxDecoration(
              color: panneau,
              borderRadius: BorderRadius.circular(16),
              border: Border.all(color: sp.statut.couleur.withValues(alpha: .7)),
              boxShadow: const [BoxShadow(color: Color(0xB3000000), blurRadius: 24, offset: Offset(0, 8))],
            ),
            child: Row(
              children: [
                Container(
                  width: 90,
                  height: 90,
                  clipBehavior: Clip.antiAlias,
                  decoration: BoxDecoration(borderRadius: BorderRadius.circular(12), color: nuit),
                  child: Vignette(c.d, sp),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      EtiquetteStatut(sp, taille: 10),
                      SizedBox(height: 6),
                      Text(sp.nom, maxLines: 2, overflow: TextOverflow.ellipsis, style: serif_(16, italique: false, hauteur: 1.1)),
                      SizedBox(height: 2),
                      Text(
                        sp.latin,
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        style: serif_(12, couleur: gris),
                      ),
                      if (mois.isNotEmpty) ...[SizedBox(height: 3), Text(mois, style: mono_(11, couleur: gris))],
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _bouton({Key? key, required VoidCallback onTap, required Widget child}) =>
      GestureDetector(key: key, behavior: HitTestBehavior.opaque, onTap: onTap, child: child);

  Widget _rond(Widget enfant, VoidCallback f, {String? aide, Color? bord}) => Semantics(
    button: true,
    label: aide,
    child: _bouton(
      onTap: f,
      child: Container(
        width: 40,
        height: 40,
        decoration: BoxDecoration(
          color: fondBouton,
          shape: BoxShape.circle,
          border: Border.all(color: bord ?? ligne),
        ),
        alignment: Alignment.center,
        child: enfant,
      ),
    ),
  );

  bool _rechOuverte = false;

  void _ouvrirRecherche() {
    setState(() => _rechOuverte = true);
    _focusChamp.requestFocus();
  }

  void _fermerRecherche() {
    _champ.clear();
    _focusChamp.unfocus();
    setState(() {
      _rechOuverte = false;
      _resultats = [];
    });
  }

  Widget _nomApp() => Text.rich(
                          TextSpan(
                            text: app.nom,
                            style: serif_(21.8, hauteur: 1),
                            children: [
                              TextSpan(
                                text: '.',
                                style: serif_(21.8, couleur: menthe, hauteur: 1),
                              ),
                            ],
                          ),
                        );

  Widget _barre(double haut) {
    final v = c.vis, f = c.filtres;
    final tout = f.mois == 0 && v.nb == c.d.feuilles.length;
    final ouverte = _rechOuverte || _champ.text.isNotEmpty;
    final duree = Duration(milliseconds: c.reduit ? 0 : 320);
    return Container(
      key: cleBarre,
      padding: EdgeInsets.fromLTRB(12, math.max(10, haut), 12, 8),
      decoration: BoxDecoration(
        gradient: LinearGradient(begin: Alignment.topCenter, end: Alignment.bottomCenter, stops: [.7, 1], colors: [nuit, nuit.withAlpha(0x00)]),
      ),
      child: Row(
        children: [
          _rond(
            CustomPaint(size: const Size(22, 22), painter: _Roue()),
            () => widget.actions.vue('reglages'),
            aide: 'Réglages',
          ),
          const SizedBox(width: 10),
          Expanded(
            child: LayoutBuilder(
              builder: (_, cons) => SizedBox(
                height: 40,
                child: Stack(
                  children: [
                    Align(
                      alignment: Alignment.centerLeft,
                      child: AnimatedOpacity(
                        opacity: ouverte ? 0 : 1,
                        duration: duree,
                        child: retourGamme == null ? _nomApp() : _bouton(onTap: retourGamme!, child: Row(mainAxisSize: MainAxisSize.min, children: [
                          Semantics(label: 'Retour à ombelle', child: LogoOmbelle(26, texte)),
                          if (widget.pastille == null) ...[const SizedBox(width: 8), _nomApp()],
                        ])),
                      ),
                    ),
                    if (widget.pastille != null)
                      Align(
                        alignment: Alignment.centerRight,
                        child: Padding(
                          padding: const EdgeInsets.only(right: 48),
                          child: AnimatedOpacity(
                            opacity: ouverte ? 0 : 1,
                            duration: duree,
                            child: IgnorePointer(ignoring: ouverte, child: widget.pastille),
                          ),
                        ),
                      ),
                    Align(
                      alignment: Alignment.centerRight,
                      child: AnimatedContainer(
                        duration: duree,
                        curve: const Cubic(.2, .9, .3, 1.1),
                        width: ouverte ? math.min(cons.maxWidth, 420) : 40,
                        height: 40,
                        clipBehavior: Clip.antiAlias,
                        decoration: BoxDecoration(
                          color: fondBouton,
                          borderRadius: BorderRadius.circular(20),
                          border: Border.all(color: ouverte ? ligne2 : ligne),
                        ),
                        child: GestureDetector(
                          behavior: HitTestBehavior.opaque,
                          onTap: ouverte ? null : _ouvrirRecherche,
                          child: Row(
                            children: [
                              const SizedBox(width: 12),
                              CustomPaint(size: const Size(15, 15), painter: _Loupe()),
                              if (ouverte) ...[
                                const SizedBox(width: 8),
                                Expanded(
                                  child: TextField(
                                    controller: _champ,
                                    focusNode: _focusChamp,
                                    style: mono_(13),
                                    cursorColor: menthe,
                                    textInputAction: TextInputAction.search,
                                    onSubmitted: (_) => _resultats.isNotEmpty ? _choisir(_resultats.first) : null,
                                    onTapOutside: (_) {
                                      if (_champ.text.isEmpty) _fermerRecherche();
                                    },
                                    decoration: InputDecoration(
                                      isDense: true,
                                      border: InputBorder.none,
                                      hintText: 'Nom, latin, couleur…',
                                      hintStyle: mono_(13, couleur: gris2),
                                    ),
                                  ),
                                ),
                                _bouton(
                                  onTap: _fermerRecherche,
                                  child: SizedBox(
                                    width: 36,
                                    height: 40,
                                    child: Center(
                                      child: Text('✕', style: mono_(13, couleur: gris)),
                                    ),
                                  ),
                                ),
                              ],
                            ],
                          ),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
          const SizedBox(width: 8),
          Semantics(
            button: true,
            label: 'Filtres',
            child: _bouton(
              onTap: () => widget.actions.vue('filtres'),
              child: SizedBox(
                width: 44,
                height: 44,
                child: Stack(
                  clipBehavior: Clip.none,
                  alignment: Alignment.center,
                  children: [
                    Container(
                      width: 40,
                      height: 40,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(
                        color: fondBouton,
                        shape: BoxShape.circle,
                        border: Border.all(color: tout ? ligne : ambre),
                      ),
                      child: CustomPaint(size: const Size(18, 18), painter: IconeNav('filtres', tout ? texte : ambre)),
                    ),
                    Positioned(
                      right: -6,
                      top: -3,
                      child: Container(
                        padding: const EdgeInsets.symmetric(horizontal: 5, vertical: 1),
                        decoration: BoxDecoration(
                          color: tout ? panneau2 : ambre,
                          borderRadius: BorderRadius.circular(8),
                          border: Border.all(color: tout ? ligne2 : ambre),
                        ),
                        child: Text(
                          f.coef != 0 ? 'C${f.coef} ${v.nb}' : f.mois == 0 ? '${v.nb}' : '${moisCourts[f.mois - 1]} ${v.nb}',
                          style: mono_(10, couleur: tout ? gris : nuit, poids: FontWeight.w700),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _listeResultats() {
    return Material(
      color: panneau,
      child: Container(
        decoration: BoxDecoration(border: Border.all(color: ligne2)),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            if (_resultats.isEmpty)
              Padding(
                padding: const EdgeInsets.all(12),
                child: Text('Aucun résultat', style: mono_(12, couleur: gris)),
              ),
            for (final (i, r) in _resultats.indexed)
              Apparition(
                key: ValueKey('${r.type}${r.id}'),
                delai: 25 * i,
                decalage: 8,
                child: InkWell(
                  onTap: () => _choisir(r),
                  child: Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 9),
                    child: Row(
                      children: [
                        if (r.statut != null) IconeStatut(r.statut!, 16) else Text('◆', style: mono_(12, couleur: menthe)),
                        const SizedBox(width: 8),
                        Flexible(
                          child: Text(r.label, overflow: TextOverflow.ellipsis, style: mono_(13)),
                        ),
                        const SizedBox(width: 8),
                        Expanded(
                          child: Text(
                            r.sous,
                            overflow: TextOverflow.ellipsis,
                            style: serif_(11.5, couleur: gris),
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
          ],
        ),
      ),
    );
  }

  void _choisir(Resultat r) {
    _fermerRecherche();
    if (r.type == 'esp') {
      c.selectionnerEspece(r.id);
    } else {
      c.activerNoeud(c.d.parId[r.id]!);
    }
  }

  bool _arianeComplete = false;

  Widget _puce(String lib, VoidCallback f, {Color? coul, Color? fond, Color? bord, bool serifNom = false, double? largeur, Key? key}) => _bouton(
    key: key,
    onTap: f,
    child: Container(
      height: 30,
      width: largeur,
      constraints: const BoxConstraints(maxWidth: 210),
      padding: EdgeInsets.symmetric(horizontal: largeur != null ? 0 : 11),
      alignment: largeur != null ? Alignment.center : null,
      decoration: BoxDecoration(
        color: fond ?? fondBouton,
        borderRadius: BorderRadius.circular(15),
        border: Border.all(color: bord ?? ligne),
      ),
      child: Center(
        widthFactor: 1,
        child: Text(
          lib,
          maxLines: 1,
          overflow: TextOverflow.ellipsis,
          style: serifNom ? serif_(13, couleur: coul ?? texte, hauteur: 1.2) : mono_(11.5, couleur: coul ?? texte, poids: FontWeight.w500),
        ),
      ),
    ),
  );

  Widget _ariane(Noeud? sel) {
    final ch = sel == null ? <Noeud>[] : Donnees.ancetres(sel);
    final morceaux = <Widget>[];
    void ajoute(Widget w) {
      if (morceaux.isNotEmpty) morceaux.add(const SizedBox(width: 6));
      morceaux.add(w);
    }

    if (sel?.parent != null) ajoute(BoutonRetour(() => c.activerNoeud(sel!.parent!), taille: 34));
    if (ch.isNotEmpty) {
      final milieu = ch.length > 1 ? ch.sublist(1) : <Noeud>[];
      final cache = !_arianeComplete && milieu.length > 2;
      final fil = <Widget>[];
      Widget chevron() => Padding(
        padding: const EdgeInsets.symmetric(horizontal: 1),
        child: Text('›', style: mono_(13, couleur: gris.withValues(alpha: .7))),
      );
      Widget etape(Widget enfant, VoidCallback f) => _bouton(
        onTap: f,
        child: Container(height: 32, padding: const EdgeInsets.symmetric(horizontal: 6), alignment: Alignment.center, child: enfant),
      );
      fil.add(
        Semantics(
          label: 'Première question',
          child: etape(IconeFil('racine', 17, ch.length == 1 ? menthe : gris), () => c.activerNoeud(ch.first)),
        ),
      );
      if (cache) {
        fil
          ..add(chevron())
          ..add(etape(Text('…', style: mono_(12, couleur: gris, poids: FontWeight.w600)), () => setState(() => _arianeComplete = true)));
      }
      for (final n in cache ? milieu.sublist(milieu.length - 2) : milieu) {
        final dernier = n == ch.last;
        final lib = n.sp != null ? n.sp!.nom : (n.groupe ?? couper(n.question, 26).first);
        fil
          ..add(chevron())
          ..add(
            etape(
              ConstrainedBox(
                constraints: const BoxConstraints(maxWidth: 190),
                child: Text(
                  lib,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: n.sp != null ? serif_(13.5, couleur: dernier ? menthe : gris, hauteur: 1.2) : mono_(11.5, couleur: dernier ? menthe : gris, poids: dernier ? FontWeight.w600 : FontWeight.w500),
                ),
              ),
              () => c.activerNoeud(n),
            ),
          );
      }
      ajoute(
        Container(
          height: 32,
          padding: const EdgeInsets.only(left: 2, right: 6),
          decoration: BoxDecoration(
            color: fondBouton,
            borderRadius: BorderRadius.circular(16),
            border: Border.all(color: ligne),
          ),
          child: Row(mainAxisSize: MainAxisSize.min, children: fil),
        ),
      );
    }
    if (c.focusNd != null) {
      ajoute(
        Semantics(
          label: 'Quitter le focus',
          child: _puce('✕', c.quitterFocus, key: cleFocus, largeur: 34, coul: ambre, fond: teinte2.withAlpha(0xF0), bord: ambre.withAlpha(0x99)),
        ),
      );
    }
    return SizedBox(
      key: cleAriane,
      height: 34,
      child: LayoutBuilder(
        builder: (_, cons) => SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          reverse: true, // le bout du chemin reste visible
          padding: const EdgeInsets.fromLTRB(12, 0, 12, 4),
          child: ConstrainedBox(
            constraints: BoxConstraints(minWidth: cons.maxWidth - 24),
            child: Row(children: morceaux),
          ),
        ),
      ),
    );
  }

  /// « Démarrer l'identification » : une spore ronde posée sur la première question, d'où partent deux ondes.
  Widget _commencer() {
    final p = c.positionRacine(), w = c.taille.width;
    final x = p.dx.clamp(44.0, math.max(44.0, w - 44));
    return Positioned(
      left: x - 70,
      top: p.dy - 29,
      width: 140,
      child: AnimatedBuilder(
        animation: Listenable.merge([_respire, _spore]),
        builder: (_, _) {
          final s = _spore.value;
          final ech = s == 0
              ? 1.0
              : s < .42
              ? 1 - s / .42 * .95
              : 0.05;
          Widget onde(double phase) {
            final u = c.calme ? 0.0 : (_respire.value * 2 + phase) % 1; // deux ondes par cycle de 3,2 s
            return IgnorePointer(
              child: Opacity(
                opacity: (0.8 * (1 - u)).clamp(0, 1),
                child: Transform.scale(
                  scale: 1 + 1.1 * u,
                  child: Container(
                    width: 58,
                    height: 58,
                    decoration: BoxDecoration(
                      shape: BoxShape.circle,
                      border: Border.all(color: menthe, width: 1.5),
                    ),
                  ),
                ),
              ),
            );
          }

          return Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              SizedBox(
                width: 58,
                height: 58,
                child: Stack(
                  alignment: Alignment.center,
                  clipBehavior: Clip.none,
                  children: [
                    if (s == 0 && !c.calme) ...[onde(0), onde(.5)],
                    for (var i = 0; i < 3; i++)
                      if (s > .37 + i * .12)
                        IgnorePointer(
                          child: Opacity(
                            opacity: (1 - (s - .37 - i * .12) / .5).clamp(0, 1),
                            child: Transform.scale(
                              scale: .3 + (s - .37 - i * .12) / .5 * (8 + i * 3),
                              child: Container(
                                width: 20,
                                height: 20,
                                decoration: BoxDecoration(
                                  shape: BoxShape.circle,
                                  border: Border.all(color: i == 0 ? ambre : menthe, width: 1.5),
                                ),
                              ),
                            ),
                          ),
                        ),
                    Opacity(
                      opacity: s < .42 ? 1 : 0,
                      child: Transform.scale(
                        scale: ech,
                        child: _bouton(
                          key: cleCommencer,
                          onTap: _demarrer,
                          child: Container(
                            width: 58,
                            height: 58,
                            alignment: Alignment.center,
                            decoration: BoxDecoration(
                              shape: BoxShape.circle,
                              color: menthe,
                              boxShadow: [BoxShadow(color: nuit, spreadRadius: 6)],
                            ),
                            child: Padding(
                              padding: const EdgeInsets.only(left: 3),
                              child: CustomPaint(size: const Size(18, 18), painter: _Lecture()),
                            ),
                          ),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 10),
              Opacity(
                opacity: s == 0 ? 1 : 0,
                child: _bouton(
                  onTap: _demarrer,
                  child: Container(
                    padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
                    color: nuit.withAlpha(0xD9),
                    child: Text(
                      'DÉMARRER',
                      style: mono_(9.5, couleur: menthe, poids: FontWeight.w600, espacement: .1),
                    ),
                  ),
                ),
              ),
            ],
          );
        },
      ),
    );
  }

  Future<void> _demarrer() async {
    if (_spore.isAnimating) return;
    final avant = widget.avantDemarrer;
    if (avant != null && !await avant()) return;
    await demarrerSansQuestion();
  }

  /// Démarre la clé (sans la question de saison).
  Future<void> demarrerSansQuestion() async {
    if (_spore.isAnimating || !mounted) return;
    if (!c.reduit) {
      await _spore.animateTo(.42, duration: const Duration(milliseconds: 380), curve: Curves.easeIn);
      _spore.animateTo(1, duration: const Duration(milliseconds: 520));
    }
    c.demarrer();
    Future.delayed(const Duration(milliseconds: 600), () {
      if (mounted) _spore.value = 0;
    });
  }

  // ======================= Mini-carte =======================
  Widget _miniCarte() {
    return Row(
      crossAxisAlignment: CrossAxisAlignment.end,
      children: [
        Semantics(
          button: true,
          label: 'Recentrer',
          child: _bouton(
            onTap: () {
              if (!c.calme) _ondes.forward(from: 0);
              c.recentrerTout();
            },
            child: SizedBox(
              width: 40,
              height: 40,
              child: Stack(
                clipBehavior: Clip.none,
                alignment: Alignment.center,
                children: [
                  AnimatedBuilder(
                    animation: _ondes,
                    builder: (_, _) => Stack(
                      clipBehavior: Clip.none,
                      alignment: Alignment.center,
                      children: [
                        for (final dec in const [0.0, .25])
                          if (_ondes.isAnimating && _ondes.value > dec)
                            IgnorePointer(
                              child: Opacity(
                                opacity: (1 - (_ondes.value - dec) / (1 - dec)).clamp(0, 1) * .8,
                                child: Transform.scale(
                                  scale: 1 + 1.4 * (_ondes.value - dec) / (1 - dec),
                                  child: Container(
                                    width: 40,
                                    height: 40,
                                    decoration: BoxDecoration(
                                      shape: BoxShape.circle,
                                      border: Border.all(color: menthe, width: 1.5),
                                    ),
                                  ),
                                ),
                              ),
                            ),
                      ],
                    ),
                  ),
                  Container(
                    width: 40,
                    height: 40,
                    alignment: Alignment.center,
                    decoration: BoxDecoration(
                      color: fondBouton,
                      shape: BoxShape.circle,
                      border: Border.all(color: ligne2),
                    ),
                    child: CustomPaint(size: const Size(18, 18), painter: _Cible()),
                  ),
                ],
              ),
            ),
          ),
        ),
        const SizedBox(width: 8),
        GestureDetector(
          onPanDown: (e) => _miniVers(e.localPosition),
          onPanUpdate: (e) => _miniVers(e.localPosition),
          child: Container(
            width: 66,
            height: 66,
            clipBehavior: Clip.antiAlias,
            decoration: BoxDecoration(
              color: panneau.withAlpha(0xEB),
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: ligne2),
            ),
            child: CustomPaint(painter: MiniCarte(c)),
          ),
        ),
      ],
    );
  }

  void _miniVers(Offset p) {
    final t = MiniCarte.transfo(c, const Size(64, 64));
    c.centrerSur(Offset((p.dx - 1 - t.$1) / t.$3, (p.dy - 1 - t.$2) / t.$3));
  }

  // ======================= Volet du bas =======================
  Widget _volet() {
    final sel = c.selection;
    final Widget contenu;
    if (sel == null) {
      contenu = SizedBox(
        height: 92,
        child: Stack(
          children: [
            const Positioned(left: 0, right: 0, top: 18, bottom: 0, child: _FondVolet()),
            Positioned(
              left: 0,
              right: 0,
              top: 26,
              child: Center(child: Container(width: 36, height: 3, color: eteint)),
            ),
            Positioned(
              left: 0,
              right: 0,
              top: 40,
              child: Text(
                'Touchez une question ou une espèce',
                textAlign: TextAlign.center,
                style: serif_(15.1, couleur: gris3, hauteur: 1),
              ),
            ),
            Positioned(
              left: 0,
              right: 0,
              top: 66,
              child: Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  for (final s in ['comestible', 'sans-interet', 'toxique', 'mortel']) ...[
                    Container(
                      width: 8,
                      height: 8,
                      decoration: BoxDecoration(color: statuts[s]!.couleur, shape: BoxShape.circle),
                    ),
                    const SizedBox(width: 4),
                    Text(
                      statuts[s]!.court,
                      style: mono_(9, couleur: gris, poids: FontWeight.w500, espacement: .06),
                    ),
                    const SizedBox(width: 10),
                  ],
                ],
              ),
            ),
          ],
        ),
      );
    } else if (sel.sp == null) {
      contenu = SizedBox(
        height: 84,
        child: Stack(
          clipBehavior: Clip.none,
          children: [
            const Positioned(left: 0, right: 0, top: 28, bottom: 0, child: _FondVolet()),
            Positioned(
              left: 0,
              right: 0,
              top: 2,
              child: Center(
                child: _bouton(
                  onTap: () => widget.actions.aide(sel),
                  child: Container(
                    height: 50,
                    padding: const EdgeInsets.fromLTRB(6, 0, 18, 0),
                    decoration: BoxDecoration(
                      color: panneau2,
                      borderRadius: BorderRadius.circular(25),
                      border: Border.all(color: ligne2),
                      boxShadow: const [BoxShadow(color: Color(0x99000000), blurRadius: 18, offset: Offset(0, 6))],
                    ),
                    child: Row(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        AnimatedBuilder(
                          animation: _gigue,
                          builder: (_, child) {
                            final (rot, ech) = _gigue.isAnimating ? gigue(_gigue.value) : (0.0, 1.0);
                            return Transform.rotate(
                              angle: rot,
                              child: Transform.scale(scale: ech, child: child),
                            );
                          },
                          child: Container(
                            width: 38,
                            height: 38,
                            alignment: Alignment.center,
                            decoration: BoxDecoration(shape: BoxShape.circle, color: menthe),
                            child: Text(
                              '?',
                              style: mono_(18, couleur: nuit, poids: FontWeight.w700),
                            ),
                          ),
                        ),
                        const SizedBox(width: 10),
                        Text(
                          'Plus d\'info sur la question',
                          style: mono_(12.5, couleur: texte, poids: FontWeight.w500),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
            ),
          ],
        ),
      );
    } else {
      contenu = _voletEspece(sel);
    }
    return AnimatedSwitcher(
      duration: Duration(milliseconds: c.reduit ? 0 : 320),
      switchInCurve: const Cubic(.2, .8, .3, 1.15),
      transitionBuilder: (enfant, a) => FadeTransition(
        opacity: a,
        child: SlideTransition(
          position: Tween(begin: const Offset(0, .12), end: Offset.zero).animate(a),
          child: enfant,
        ),
      ),
      layoutBuilder: (actuel, anciens) => Stack(alignment: Alignment.bottomCenter, children: [...anciens, ?actuel]),
      child: KeyedSubtree(key: ValueKey(sel?.id ?? ''), child: contenu),
    );
  }

  /// Hauteur du volet d'une espèce (avec ou sans l'encart des sosies).
  static double hauteurVoletEspece(bool sosies) => sosies ? 270 : 218;

  Widget _voletEspece(Noeud nd) {
    final sp = nd.sp!, st = sp.statut, cr = c.carnet;
    final conf = sp.confusions.where((x) => c.d.esp.containsKey(x)).toList();
    final nbM = conf.where((x) => c.d.esp[x]!.statutId == 'mortel').length;
    final comest = app.mangeTous || sp.statutId == 'comestible';
    final numero = 'N° ${(nd.iF + 1).toString().padLeft(3, '0')}';
    final trouve = cr.trouve(sp.id), mange = cr.mange(sp.id);
    final mois = moisLisibles(sp.j['mois'] as List?);
    Widget action({Key? key, required VoidCallback onTap, required Widget enfant, required Color coul, required bool presse, double? largeur}) => _bouton(
      key: key,
      onTap: onTap,
      child: Container(
        width: largeur,
        height: 46,
        padding: EdgeInsets.symmetric(horizontal: largeur == null ? 14 : 0),
        alignment: Alignment.center,
        decoration: BoxDecoration(
          color: presse ? coul : panneau2,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: presse ? coul : coul.withValues(alpha: .55)),
        ),
        child: enfant,
      ),
    );
    return FeuilleGlissante(
      // glissé vers le bas : retour à la question (ou rien de sélectionné)
      fermer: () => nd.parent != null && nd.parent!.prof > 0 ? c.selectionnerQuestion(nd.parent!) : c.deselectionner(),
      child: Container(
        height: hauteurVoletEspece(conf.isNotEmpty),
        padding: const EdgeInsets.fromLTRB(16, 8, 16, 12),
        decoration: BoxDecoration(
          color: panneau,
          borderRadius: BorderRadius.vertical(top: Radius.circular(22)),
          border: Border(top: BorderSide(color: ligne2)),
          boxShadow: [BoxShadow(color: Color(0xB3000000), blurRadius: 30, offset: Offset(0, -8))],
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Center(
              child: Container(
                width: 40,
                height: 4,
                decoration: BoxDecoration(color: gris2, borderRadius: BorderRadius.circular(2)),
              ),
            ),
            const SizedBox(height: 12),
            Row(
              children: [
                _bouton(
                  onTap: () => widget.actions.agrandir(sp),
                  child: Container(
                    width: 84,
                    height: 84,
                    decoration: BoxDecoration(
                      shape: BoxShape.circle,
                      color: nuit,
                      border: Border.all(color: st.couleur, width: 3),
                      boxShadow: [BoxShadow(color: st.couleur.withValues(alpha: .22), spreadRadius: 5)],
                    ),
                    child: ClipOval(child: Vignette(c.d, sp)),
                  ),
                ),
                const SizedBox(width: 16),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Row(
                        children: [
                          EtiquetteStatut(sp),
                          const SizedBox(width: 8),
                          Flexible(
                            child: Text(
                              numero + (sp.secondaire ? ' · hors cercle' : ''),
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: mono_(11, couleur: gris),
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 6),
                      _bouton(
                        onTap: () => widget.actions.fiche(sp),
                        child: Text(sp.nom, maxLines: 2, overflow: TextOverflow.ellipsis, style: serif_(23, italique: false, hauteur: 1.1)),
                      ),
                      const SizedBox(height: 3),
                      Text(
                        sp.latin,
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        style: serif_(13.5, couleur: gris),
                      ),
                    ],
                  ),
                ),
              ],
            ),
            const SizedBox(height: 12),
            SizedBox(
              height: 28,
              child: ListView(
                scrollDirection: Axis.horizontal,
                children: [
                  if (mois.isNotEmpty) Puce(mois),
                  if ((nd.court ?? '').isNotEmpty) ...[const SizedBox(width: 6), Puce(nd.court!)],
                ],
              ),
            ),
            const SizedBox(height: 12),
            Row(
              children: [
                Expanded(
                  child: action(
                    key: cleFiche,
                    onTap: () => widget.actions.fiche(sp),
                    coul: menthe,
                    presse: true,
                    enfant: Text(
                      'Voir la fiche',
                      style: mono_(13, couleur: nuit, poids: FontWeight.w700, espacement: .04),
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                _bouton(
                  key: cleTrouve,
                  onTap: () => widget.actions.carnet('trouve', sp, rectDe(cleTrouve)),
                  child: BoutonCarnet(
                    presse: trouve,
                    coul: ambre,
                    anime: !c.reduit,
                    retard: retardRemplissage('trouve'),
                    enfant: (encre) => Text(
                      encre == nuit ? '★ Trouvé' : '☆ Trouvé',
                      style: mono_(13, couleur: encre, poids: FontWeight.w600),
                    ),
                  ),
                ),
                if (comest) ...[
                  const SizedBox(width: 8),
                  _bouton(
                    key: cleMange,
                    onTap: () => widget.actions.carnet('mange', sp, rectDe(cleMange)),
                    child: BoutonCarnet(
                      presse: mange,
                      coul: comestible,
                      largeur: 46,
                      anime: !c.reduit,
                      balancer: app.iconeMange == 'hamecon',
                      enfant: (encre) => IconeCouverts(22, encre),
                    ),
                  ),
                ],
              ],
            ),
            if (conf.isNotEmpty) ...[
              const SizedBox(height: 10),
              _bouton(
                onTap: () => widget.actions.sosies(sp),
                child: CustomPaint(
                  painter: CadrePointille(nbM > 0 ? vermillon : ambre),
                  child: Container(
                    height: 40,
                    padding: const EdgeInsets.symmetric(horizontal: 12),
                    decoration: BoxDecoration(color: (nbM > 0 ? vermillon : ambre).withValues(alpha: .08), borderRadius: BorderRadius.circular(12)),
                    child: Row(
                      children: [
                        nbM > 0 || signeDanger() == 'toxique' || iconeDe('toxique') == 'triangle' ? IconeStatut(nbM > 0 ? 'mortel' : 'toxique', 18) : const IconeAlerte(18),
                        const SizedBox(width: 8),
                        Expanded(
                          child: Text.rich(
                            TextSpan(
                              style: mono_(12, couleur: texte),
                              children: [
                                const TextSpan(text: 'Se confond avec '),
                                TextSpan(
                                  text: '${conf.length} espèce${conf.length > 1 ? 's' : ''}',
                                  style: const TextStyle(fontWeight: FontWeight.w700),
                                ),
                                if (nbM > 0) TextSpan(text: ' dont $nbM ${(nbM > 1 ? app.statuts['mortel']!.$2 : app.statuts['mortel']!.$1).toLowerCase()}'),
                              ],
                            ),
                            maxLines: 1,
                            overflow: TextOverflow.ellipsis,
                          ),
                        ),
                        Text(
                          'Comparer →',
                          style: mono_(12, couleur: nbM > 0 ? vermillon : ambre, poids: FontWeight.w600),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
            ],
          ],
        ),
      ),
    );
  }

  // ======================= Navigation basse =======================
  Widget _nav(double bas) {
    const vues = [('carte', 'Carte'), ('carnet', 'Carnet'), ('filtres', 'Filtres'), ('legende', 'Légende')];
    final i = vues.indexWhere((v) => v.$1 == widget.vueCourante);
    final duree = Duration(milliseconds: c.reduit ? 0 : 380);
    return Container(
      height: 62 + bas,
      padding: EdgeInsets.only(bottom: bas),
      decoration: BoxDecoration(
        color: panneau,
        border: Border(top: BorderSide(color: ligne)),
      ),
      child: LayoutBuilder(
        builder: (_, cons) {
          final lc = cons.maxWidth / vues.length;
          return Stack(
            children: [
              // pastille de l'onglet actif : glisse d'un onglet à l'autre
              AnimatedPositioned(
                duration: duree,
                curve: const Cubic(.3, 1.3, .4, 1), // petit dépassement à l'arrivée
                left: (i < 0 ? 0 : i) * lc + (lc - 54) / 2,
                top: 8,
                width: 54,
                height: 28,
                child: AnimatedOpacity(
                  duration: duree,
                  opacity: i < 0 ? 0 : 1,
                  child: AnimatedContainer(
                    duration: duree,
                    decoration: BoxDecoration(
                      color: widget.vueCourante == 'carnet' ? ambre.withAlpha(0x2E) : menthe.withAlpha(0x2E),
                      borderRadius: BorderRadius.circular(14),
                    ),
                  ),
                ),
              ),
              Row(
                children: [
                  for (final (v, lib) in vues)
                    Expanded(
                      child: Semantics(
                        button: true,
                        selected: widget.vueCourante == v,
                        child: _bouton(
                          onTap: () => widget.actions.vue(v),
                          child: Padding(
                            padding: const EdgeInsets.only(top: 8),
                            child: Column(
                              children: [
                                SizedBox(
                                  height: 28,
                                  child: Center(
                                    child: TweenAnimationBuilder<Color?>(
                                      tween: ColorTween(end: widget.vueCourante == v ? (v == 'carnet' ? ambre : menthe) : gris),
                                      duration: duree,
                                      builder: (_, coul, _) => CustomPaint(size: const Size(20, 20), painter: IconeNav(v, coul ?? gris)),
                                    ),
                                  ),
                                ),
                                const SizedBox(height: 3),
                                Text(
                                  lib,
                                  style: mono_(
                                    11,
                                    couleur: widget.vueCourante == v ? texte : gris,
                                    poids: widget.vueCourante == v ? FontWeight.w600 : FontWeight.w500,
                                  ),
                                ),
                              ],
                            ),
                          ),
                        ),
                      ),
                    ),
                ],
              ),
            ],
          );
        },
      ),
    );
  }
}

/// Icônes de la navigation (et du bouton Filtres), au trait, dans une boîte 24 × 24.
class IconeNav extends CustomPainter {
  final String vue;
  final Color couleur;
  IconeNav(this.vue, this.couleur);
  static final _chemins = {
    'carte': [cheminSVG('M12 9.2V4.6M9.6 13.4 5.2 17M14.4 13.4 18.8 17')],
    'carnet': [cheminSVG('M5 4.5h10.5a3 3 0 0 1 3 3V20H8a3 3 0 0 1-3-3z'), cheminSVG('M5 17a3 3 0 0 1 3-3h10.5')],
    'filtres': [cheminSVG('M4 6.5h16M7 12h10M10 17.5h4')],
    'legende': [cheminSVG('M12 11v6M12 7.6v.4')],
  };
  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / 24);
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.8
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..color = couleur;
    for (final x in _chemins[vue]!) {
      canvas.drawPath(x, p);
    }
    if (vue == 'carte') {
      canvas.drawCircle(const Offset(12, 12), 2.8, p);
      for (final o in const [Offset(12, 3.2), Offset(4.2, 17.8), Offset(19.8, 17.8)]) {
        canvas.drawCircle(o, 1.6, Paint()..color = couleur);
      }
    } else if (vue == 'legende') {
      canvas.drawCircle(const Offset(12, 12), 9, p);
    }
  }

  @override
  bool shouldRepaint(covariant IconeNav old) => old.couleur != couleur || old.vue != vue;
}

/// Plage de mois lisible (« juin → déc. », « toute l'année »).
String moisLisibles(List? m) {
  if (m == null || m.isEmpty) return '';
  if (m.length >= 12) return 'toute l\'année';
  final s = m.cast<int>().toList()..sort();
  var deb = s.first, fin = s.last;
  for (var i = 1; i < s.length; i++) {
    if (s[i] - s[i - 1] > 1) {
      deb = s[i];
      fin = s[i - 1];
    }
  }
  return deb == fin ? mois3[deb - 1] : '${mois3[deb - 1]} → ${mois3[fin - 1]}';
}

/// Étiquette de statut (☠ MORTEL, ⚠ TOXIQUE…), la même partout.
class EtiquetteStatut extends StatelessWidget {
  final Espece sp;
  final double taille;
  const EtiquetteStatut(this.sp, {super.key, this.taille = 11});
  @override
  Widget build(BuildContext context) {
    final st = sp.statut;
    return Container(
      height: taille * 2.1,
      padding: EdgeInsets.fromLTRB(taille * .35, 0, taille * .8, 0),
      decoration: BoxDecoration(color: st.couleur.withValues(alpha: .16), borderRadius: BorderRadius.circular(taille * 1.05)),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          IconeStatut(st.id, taille * 1.45),
          SizedBox(width: taille * .45),
          Text(
            '${st.label.toUpperCase()}${sp.precaution ? ' · PRÉCAUTION' : ''}',
            style: mono_(taille, couleur: st.couleur, poids: FontWeight.w700, espacement: .06),
          ),
        ],
      ),
    );
  }
}

/// Petite puce d'information (saison, critère…).
class Puce extends StatelessWidget {
  final String texte_;
  const Puce(this.texte_, {super.key});
  @override
  Widget build(BuildContext context) => Container(
    height: 28,
    padding: const EdgeInsets.symmetric(horizontal: 11),
    decoration: BoxDecoration(
      color: panneau2,
      borderRadius: BorderRadius.circular(14),
      border: Border.all(color: ligne),
    ),
    child: Center(
      widthFactor: 1,
      child: Text(texte_, style: mono_(12, couleur: texte)),
    ),
  );
}

/// Cadre pointillé arrondi (encart des sosies).
class CadrePointille extends CustomPainter {
  final Color couleur;
  CadrePointille(this.couleur);
  @override
  void paint(Canvas canvas, Size size) {
    final r = RRect.fromRectAndRadius(Offset.zero & size, const Radius.circular(12));
    canvas.drawPath(
      pointilles(Path()..addRRect(r), const [5, 4]),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1.2
        ..color = couleur.withValues(alpha: .7),
    );
  }

  @override
  bool shouldRepaint(covariant CadrePointille old) => old.couleur != couleur;
}

/// Plage de mois en chiffres romains (« ix–xi », « toute l'année »).
String plageMois(List? m) {
  if (m == null || m.isEmpty) return '';
  if (m.length >= 12) return 'toute l\'année';
  const romains = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x', 'xi', 'xii'];
  final s = m.cast<int>().toList()..sort();
  var deb = s.first, fin = s.last;
  for (var i = 1; i < s.length; i++) {
    if (s[i] - s[i - 1] > 1) {
      deb = s[i];
      fin = s[i - 1];
    }
  }
  return '${romains[deb - 1]}–${romains[fin - 1]}';
}

/// Fond du volet : arrondi en haut (ellipse), trait menthe et pointillé au-dessus.
class _FondVolet extends StatelessWidget {
  const _FondVolet();
  @override
  Widget build(BuildContext context) => CustomPaint(painter: _PeintreVolet());
}

class _PeintreVolet extends CustomPainter {
  Path _forme(Size s, double dy) {
    final w = s.width, r = math.min(64.0, s.height);
    return Path()
      ..moveTo(0, s.height)
      ..lineTo(0, dy + r)
      ..arcToPoint(Offset(w / 2, dy), radius: Radius.elliptical(w / 2, r))
      ..arcToPoint(Offset(w, dy + r), radius: Radius.elliptical(w / 2, r))
      ..lineTo(w, s.height)
      ..close();
  }

  @override
  void paint(Canvas canvas, Size size) {
    final f = _forme(size, 0);
    canvas.drawPath(f, Paint()..color = panneau);
    canvas.drawPath(
      f,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1.2
        ..color = menthe.withAlpha(0x8C),
    );
    final w = size.width, r = 64.0;
    final haut = Path()
      ..moveTo(-1, r - 11)
      ..arcToPoint(Offset(w / 2, -11), radius: Radius.elliptical(w / 2 + 1, r))
      ..arcToPoint(Offset(w + 1, r - 11), radius: Radius.elliptical(w / 2 + 1, r));
    canvas.drawPath(
      pointilles(haut, const [3, 3]),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1
        ..color = menthe.withAlpha(0x2E),
    );
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

/// Mini-carte : la branche en cours (ou toute la carte) et le cadre de la vue.
class MiniCarte extends CustomPainter {
  final CarteControleur c;
  MiniCarte(this.c) : super(repaint: c);

  static Noeud? baseMini(CarteControleur c) {
    final sel = c.selection;
    var b = c.focusNd ?? (sel == null ? null : (sel.sp != null ? sel.parent : sel));
    if (b != null && b.sp != null) b = b.parent;
    if (b != null && sel != null && sel.sp != null && b.nF < 6 && b.parent != null && b.parent!.prof > 0) b = b.parent;
    return b != null && b.prof > 0 ? b : null;
  }

  /// (décalage x, décalage y, échelle) du monde vers la mini-carte.
  static (double, double, double, Bornesm) transfo(CarteControleur c, Size s) {
    final base = baseMini(c);
    final b = base != null ? c.bornesNoeud(base) : c.courant.bornes;
    final m = math.max(b.w, b.h) * 0.04;
    final bx = b.x - m, by = b.y - m, bw = b.w + 2 * m, bh = b.h + 2 * m;
    final k = math.min(s.width / bw, s.height / bh);
    return (s.width / 2 - (bx + bw / 2) * k, s.height / 2 - (by + bh / 2) * k, k, (base: base, lw: math.max(b.w, b.h) / 160));
  }

  @override
  void paint(Canvas canvas, Size size) {
    final (ox, oy, k, info) = transfo(c, size);
    final base = info.base, lw = info.lw, L = c.courant;
    final dans = <String>{};
    if (base != null) {
      void m(Noeud n) {
        dans.add(n.id);
        n.enfants.forEach(m);
      }

      m(base);
    }
    final chem = c.chemin;
    canvas.save();
    canvas.clipRect(Offset.zero & size);
    canvas.translate(ox, oy);
    canvas.scale(k);
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round;
    for (final nd in c.d.noeuds) {
      if (nd.parent == null || (base != null && !dans.contains(nd.id)) || !(c.vis.visible[nd.id] ?? true) || (c.vis.masque[nd.id] ?? false)) continue;
      final e = L.aret[nd.id]!;
      final surChemin = chem.contains(nd.id) && nd != base;
      p
        ..color = surChemin ? ambre : menthe.withValues(alpha: .7)
        ..strokeWidth = lw * (base != null ? 1.2 : 0.5 + math.sqrt(nd.nF) * .25) * (surChemin ? 1.8 : 1);
      canvas.drawPath(
        Path()
          ..moveTo(e[0], e[1])
          ..cubicTo(e[2], e[3], e[4], e[5], e[6], e[7]),
        p,
      );
    }
    for (final f in c.d.feuilles) {
      if (!(c.vis.visible[f.id] ?? true) || (c.vis.masque[f.id] ?? false) || (base != null && !dans.contains(f.id))) continue;
      final q = L.pos[f.id]!;
      canvas.drawCircle(Offset(q.x, q.y), lw * (base != null ? 4 : 2.6) * (chem.contains(f.id) ? 1.6 : 1), Paint()..color = f.sp!.statut.couleur);
    }
    // vue courante
    final cam = c.cam, T = c.taille;
    final r = Rect.fromLTWH(-cam.x / cam.k, -cam.y / cam.k, T.width / cam.k, T.height / cam.k);
    canvas.drawRect(r, Paint()..color = ambre.withAlpha(0x1A));
    canvas.drawRect(
      r,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = lw * 1.6
        ..color = ambre,
    );
    canvas.restore();
  }

  @override
  bool shouldRepaint(covariant MiniCarte old) => false;
}

typedef Bornesm = ({Noeud? base, double lw});

/// Vignette ronde d'une espèce (photo ou disque de couleur).
class Vignette extends StatelessWidget {
  final Donnees d;
  final Espece sp;
  final double? cache;
  const Vignette(this.d, this.sp, {super.key, this.cache});
  @override
  Widget build(BuildContext context) {
    final id = d.photoId(sp.id), ph = d.photos[id];
    if (ph == null) return Container(color: sp.statut.clair);
    final hd = ph['hd'] as String?;
    return Image(
      image: ResizeImage.resizeIfNeeded(300, null, SourcesPhotos.image(id, hd: hd)),
      fit: BoxFit.cover,
      gaplessPlayback: true,
    );
  }
}

/// Pastille de statut (icône dans un disque de couleur).
class IconeStatut extends StatelessWidget {
  final String statut;
  final double taille;
  const IconeStatut(this.statut, this.taille, {super.key});
  @override
  Widget build(BuildContext context) => CustomPaint(size: Size.square(taille), painter: _PeintreIcone(statut));
}

class _PeintreIcone extends CustomPainter {
  final String statut;
  _PeintreIcone(this.statut);
  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / 24);
    peindrePastille(canvas, statut);
  }

  @override
  bool shouldRepaint(covariant _PeintreIcone old) => old.statut != statut;
}

/// Pastille d'un statut (disque de couleur et icône choisie par l'app) dans une boîte 24 × 24.
void peindrePastille(Canvas canvas, String statut) {
  final st = statuts[statut]!;
  canvas.drawCircle(const Offset(12, 12), 12, Paint()..color = st.couleur);
  peindreGlyphe(canvas, iconeDe(statut), nuit, st.couleur);
}

/// Point d'exclamation sur un disque ambre : attention générale (sosies), quand aucune case de statut ne dit « attention ».
class IconeAlerte extends StatelessWidget {
  final double taille;
  const IconeAlerte(this.taille, {super.key});
  @override
  Widget build(BuildContext context) => CustomPaint(size: Size.square(taille), painter: _PeintreAlerte());
}

class _PeintreAlerte extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / 24);
    canvas.drawCircle(const Offset(12, 12), 12, Paint()..color = ambre);
    peindreGlyphe(canvas, 'point', nuit, ambre);
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

/// Signe « précaution » de l'app (point d'exclamation, œil ou règle), dans une boîte carrée.
class IconePrecaution extends StatelessWidget {
  final double taille;
  const IconePrecaution(this.taille, {super.key});
  @override
  Widget build(BuildContext context) => CustomPaint(size: Size.square(taille), painter: _PeintrePrecaution());
}

class _PeintrePrecaution extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    canvas.translate(size.width / 2, size.height / 2);
    peindrePrecaution(canvas, size.width / 2 - 1);
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

/// Fourchette et couteau au trait (bouton « Mangé ! »).
class IconeCouverts extends StatelessWidget {
  final double taille;
  final Color couleur;
  const IconeCouverts(this.taille, this.couleur, {super.key});
  @override
  Widget build(BuildContext context) => CustomPaint(size: Size.square(taille), painter: _PeintreCouverts(couleur));
}

class _PeintreCouverts extends CustomPainter {
  final Color couleur;
  _PeintreCouverts(this.couleur);
  static final _couverts = [cheminSVG('M7 3v7M4.5 3v4.5a2.5 2.5 0 0 0 5 0V3M7 10v11'), cheminSVG('M17 21V3c-2.2 1.3-3.2 4-3.2 7.2 0 1.6.9 2.8 3.2 2.8')];
  static final _photo = [cheminSVG('M3.5 8.5h3.6l1.6-2.5h6.6l1.6 2.5h3.6v11h-17z'), cheminSVG('M12 16.6a3.3 3.3 0 1 0 0-6.6 3.3 3.3 0 0 0 0 6.6z')];
  static final _baies = [
    cheminSVG('M13.5 3.5c-1.8 2.4-4 5.6-5.4 9.8M13.5 3.5c.4 3.4 1.3 6.6 2.7 10.2M13.5 3.5c2-.9 4.4-.8 6.2.6-1.9 1.4-4.2 1.3-6.2-.6z'),
    Path()..addOval(Rect.fromCircle(center: const Offset(7.6, 16.6), radius: 3.7)),
    Path()..addOval(Rect.fromCircle(center: const Offset(16.6, 17.2), radius: 3.7)),
  ];
  static List<Path> get _p => switch (app.iconeMange) {
    'photo' => _photo,
    'hamecon' => cheminHamecon,
    'baies' => _baies,
    _ => _couverts,
  };
  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / 24);
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.8
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..color = couleur;
    for (final x in _p) {
      canvas.drawPath(x, p);
    }
  }

  @override
  bool shouldRepaint(covariant _PeintreCouverts old) => old.couleur != couleur;
}

class _Roue extends CustomPainter {
  static final _p = cheminSVG(
    'M10.08 4.65 L10.55 1.90 L13.45 1.90 L13.92 4.65 A7.6 7.6 0 0 1 15.84 5.44 L15.84 5.44 L18.11 3.83 L20.17 5.89 L18.56 8.16 A7.6 7.6 0 0 1 19.35 10.08 L19.35 10.08 L22.10 10.55 L22.10 13.45 L19.35 13.92 A7.6 7.6 0 0 1 18.56 15.84 L18.56 15.84 L20.17 18.11 L18.11 20.17 L15.84 18.56 A7.6 7.6 0 0 1 13.92 19.35 L13.92 19.35 L13.45 22.10 L10.55 22.10 L10.08 19.35 A7.6 7.6 0 0 1 8.16 18.56 L8.16 18.56 L5.89 20.17 L3.83 18.11 L5.44 15.84 A7.6 7.6 0 0 1 4.65 13.92 L4.65 13.92 L1.90 13.45 L1.90 10.55 L4.65 10.08 A7.6 7.6 0 0 1 5.44 8.16 L5.44 8.16 L3.83 5.89 L5.89 3.83 L8.16 5.44 A7.6 7.6 0 0 1 10.08 4.65Z',
  );
  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / 24);
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.5
      ..strokeJoin = StrokeJoin.round
      ..color = gris;
    canvas.drawPath(_p, p);
    canvas.drawCircle(const Offset(12, 12), 3, p);
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

class _Loupe extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / 24);
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.8
      ..strokeCap = StrokeCap.round
      ..color = menthe;
    canvas.drawCircle(const Offset(11, 11), 7, p);
    canvas.drawLine(const Offset(16.5, 16.5), const Offset(21, 21), p);
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

class _Cible extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / 24);
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.8
      ..strokeCap = StrokeCap.round
      ..color = menthe;
    canvas.drawCircle(const Offset(12, 12), 7, p);
    for (final (a, b) in const [
      (Offset(12, 1.5), Offset(12, 5)),
      (Offset(12, 19), Offset(12, 22.5)),
      (Offset(1.5, 12), Offset(5, 12)),
      (Offset(19, 12), Offset(22.5, 12)),
    ]) {
      canvas.drawLine(a, b, p);
    }
    canvas.drawCircle(const Offset(12, 12), 2.2, Paint()..color = menthe);
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

class _Lecture extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width, h = size.height;
    final p = Path()
      ..moveTo(w * .22, h * .1)
      ..lineTo(w * .92, h * .5)
      ..lineTo(w * .22, h * .9)
      ..close();
    canvas.drawPath(
      p,
      Paint()
        ..color = nuit
        ..strokeJoin = StrokeJoin.round
        ..strokeWidth = 2
        ..style = PaintingStyle.fill,
    );
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

/// Anneau de l'onde d'ouverture.
class _Onde extends CustomPainter {
  final Offset centre;
  final double r, a;
  _Onde(this.centre, this.r, this.a);
  @override
  void paint(Canvas canvas, Size size) {
    if (a <= 0) return;
    canvas.drawCircle(
      centre,
      r,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 2
        ..color = menthe.withValues(alpha: .7 * a),
    );
    canvas.drawCircle(
      centre,
      r,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 14
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 8)
        ..color = menthe.withValues(alpha: .18 * a),
    );
  }

  @override
  bool shouldRepaint(covariant _Onde old) => old.r != r || old.a != a;
}

/// Icônes au trait de la navigation : 'retour' (chevron) et 'racine' (début de la clé).
class IconeFil extends StatelessWidget {
  final String nom;
  final double taille;
  final Color couleur;
  final double epaisseur;
  const IconeFil(this.nom, this.taille, this.couleur, {super.key, this.epaisseur = 1.8});
  @override
  Widget build(BuildContext context) => CustomPaint(size: Size.square(taille), painter: _PeintreNav(nom, couleur, epaisseur));
}

class _PeintreNav extends CustomPainter {
  final String nom;
  final Color couleur;
  final double ep;
  _PeintreNav(this.nom, this.couleur, this.ep);
  static final _retour = cheminSVG('M14.5 5.5 8 12l6.5 6.5');
  static final _racine = cheminSVG('M8.8 12h3.2M12 12c2.6 0 3-4.6 6.4-4.6M12 12c2.6 0 3 4.6 6.4 4.6');
  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / 24);
    final trait = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = ep
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..color = couleur;
    if (nom == 'retour') {
      canvas.drawPath(_retour, trait);
    } else {
      final plein = Paint()..color = couleur;
      canvas.drawCircle(const Offset(6, 12), 2.7, plein);
      canvas.drawPath(_racine, trait);
      canvas.drawCircle(const Offset(19, 7.4), 1.4, plein);
      canvas.drawCircle(const Offset(19, 16.6), 1.4, plein);
    }
  }

  @override
  bool shouldRepaint(covariant _PeintreNav old) => old.couleur != couleur || old.nom != nom;
}

/// Bouton retour : rond, plein à la couleur de l'app, chevron dessiné.
class BoutonRetour extends StatelessWidget {
  final VoidCallback onTap;
  final double taille;
  const BoutonRetour(this.onTap, {super.key, this.taille = 40});
  @override
  Widget build(BuildContext context) => Semantics(
    button: true,
    label: 'Retour',
    child: GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTap: onTap,
      child: Container(
        width: taille,
        height: taille,
        alignment: Alignment.center,
        decoration: BoxDecoration(
          color: menthe,
          shape: BoxShape.circle,
          boxShadow: [BoxShadow(color: Colors.black.withValues(alpha: .18), blurRadius: 6, offset: const Offset(0, 2))],
        ),
        child: IconeFil('retour', taille * .55, surAccent, epaisseur: 2.3),
      ),
    ),
  );
}
