// Panneaux : filtres, légende, réglages, carnet (et statistiques), fiche d'une espèce, aide « Comment regarder ? »,
// visionneuse (photo en grand, comparaison avec les sosies, exemples de l'aide).
// Reprend src/app.js (montrerVue, rendreCarnet, statsCarnet, ouvrirFiche, ouvrirAide, rendreVisionneuse) et src/page.css.
import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';
import 'package:in_app_purchase/in_app_purchase.dart' show ProductDetails;
import 'package:url_launcher/url_launcher.dart';

import 'carte.dart';
import 'chemin_svg.dart';
import 'disposition.dart';
import 'don.dart';
import 'ecran.dart';
import 'etat.dart';
import 'icones.dart';
import 'modele.dart';
import 'logo_ombelle.dart';
import 'pack.dart';
import 'ressources.dart';
import 'config.dart';
import 'saisons.dart';
import 'style.dart';

/// Rose de la floraison (frise des mois).
const _rose = Color(0xFFE7799F);

const ordreStatuts = ['mortel', 'toxique', 'sans-interet', 'comestible'];

// ======================= Éléments communs =======================

Widget toucher(VoidCallback? f, Widget enfant, {String? label}) => Semantics(
  button: true,
  label: label,
  child: GestureDetector(behavior: HitTestBehavior.opaque, onTap: f, child: enfant),
);

Widget rubrique(String t, {Color? couleur, double haut = 18}) => Padding(
  padding: EdgeInsets.only(top: haut, bottom: 8),
  child: Text(
    t,
    style: mono_(9.5, couleur: couleur ?? gris, poids: FontWeight.w500, espacement: .14),
  ),
);

Widget carreFermer(VoidCallback f) => toucher(
  f,
  Container(
    width: 40,
    height: 40,
    alignment: Alignment.center,
    decoration: BoxDecoration(
      color: panneau2,
      shape: BoxShape.circle,
      border: Border.all(color: ligne2),
    ),
    child: Text('✕', style: mono_(15, couleur: texte)),
  ),
  label: 'Fermer',
);

Widget tete(String surTitre, String titre, VoidCallback fermer, {Color? couleur, Widget? sous, Widget? droite, double taille = 28.6}) => Row(
  crossAxisAlignment: CrossAxisAlignment.start,
  children: [
    Expanded(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            surTitre,
            style: mono_(9.5, couleur: couleur ?? menthe, poids: FontWeight.w500, espacement: .14),
          ),
          const SizedBox(height: 2),
          Text(titre, style: serif_(taille, hauteur: 1)),
          ?sous,
        ],
      ),
    ),
    if (droite != null) ...[droite, const SizedBox(width: 12)],
    carreFermer(fermer),
  ],
);

/// Ligne d'option (bouton ou réglage) bordée.
Widget ligneOpt(Widget gauche, Widget droite, {VoidCallback? onTap}) => toucher(
  onTap,
  Container(
    constraints: BoxConstraints(minHeight: 50),
    padding: EdgeInsets.symmetric(horizontal: 14, vertical: 8),
    decoration: BoxDecoration(
      color: panneau2,
      borderRadius: BorderRadius.circular(14),
      border: Border.all(color: ligne),
    ),
    child: Row(
      children: [
        Expanded(child: gauche),
        SizedBox(width: 10),
        droite,
      ],
    ),
  ),
);

Widget etatOuiNon(bool oui, {Color? couleur}) => Interrupteur(oui, couleur: couleur);

/// Interrupteur (visuel seul : la ligne entière est touchable).
class Interrupteur extends StatelessWidget {
  final bool oui;
  final Color? _couleur;
  Color get couleur => _couleur ?? menthe;
  const Interrupteur(this.oui, {super.key, Color? couleur}) : _couleur = couleur;
  @override
  Widget build(BuildContext context) => AnimatedContainer(
    duration: const Duration(milliseconds: 180),
    curve: Curves.easeOutCubic,
    width: 40,
    height: 24,
    padding: const EdgeInsets.all(3),
    alignment: oui ? Alignment.centerRight : Alignment.centerLeft,
    decoration: BoxDecoration(color: oui ? couleur : eteint, borderRadius: BorderRadius.circular(12)),
    child: Container(
      width: 18,
      height: 18,
      decoration: BoxDecoration(color: oui ? nuit : gris, shape: BoxShape.circle),
    ),
  );
}

/// Schéma dessiné d'une espèce (mêmes dessins que le site).
class SchemaEspece extends StatelessWidget {
  final String id;
  final Color fond;
  SchemaEspece(this.id, {super.key, Color? fond}) : fond = fond ?? creux;
  @override
  Widget build(BuildContext context) => Container(
    color: fond,
    child: ressources.svg('schemas/$id.svg', fit: BoxFit.contain),
  );
}

/// Photo (miniature 240 px ou HD) ou schéma s'il n'y a pas de photo.
class PhotoOuSchema extends StatelessWidget {
  final Donnees d;
  final Espece sp;
  final bool hd;
  final BoxFit fit;
  final int? cache;
  final String? photo; // fichier photo voulu (par défaut : celui de la clé affichée)
  const PhotoOuSchema(this.d, this.sp, {super.key, this.hd = false, this.fit = BoxFit.cover, this.cache, this.photo});
  @override
  Widget build(BuildContext context) {
    final id = photo ?? d.photoId(sp.id), ph = d.photos[id];
    if (ph == null) return SchemaEspece(sp.id);
    final img = SourcesPhotos.image(id, hd: hd ? ph['hd'] as String? : null);
    return Image(image: ResizeImage.resizeIfNeeded(cache, null, img), fit: fit, gaplessPlayback: true, width: double.infinity, height: double.infinity);
  }
}

String sourcePhoto(Map ph) => (ph['url'] as String? ?? '').contains('inaturalist') ? 'iNaturalist' : 'Wikimedia Commons';

Future<void> ouvrirLien(String url) async {
  final u = Uri.tryParse(url);
  if (u != null) await launchUrl(u, mode: LaunchMode.externalApplication);
}

// ======================= Cadres des panneaux =======================

/// Panneau plein (carnet) : occupe la zone de la carte ; sur grand écran, 440 px à droite.
class CadrePlein extends StatelessWidget {
  final Widget enfant;
  final bool large;
  const CadrePlein({super.key, required this.enfant, required this.large});
  @override
  Widget build(BuildContext context) {
    final haut = MediaQuery.paddingOf(context).top;
    final corps = Material(
      color: nuit,
      child: SingleChildScrollView(padding: EdgeInsets.fromLTRB(18, math.max(18, haut), 18, 24), child: enfant),
    );
    if (!large) return Positioned.fill(child: corps);
    return Positioned(
      top: 0,
      bottom: 0,
      right: 0,
      width: 440,
      child: DecoratedBox(
        decoration: BoxDecoration(
          border: Border(left: BorderSide(color: ligne2)),
        ),
        child: corps,
      ),
    );
  }
}

/// Demi-volet (filtres, légende, réglages) : la carte reste visible au-dessus.
class CadreDemi extends StatelessWidget {
  final Widget enfant;
  final bool large;
  final VoidCallback fermer;
  final Widget? pied; // bouton fixé en bas (filtres : « Voir N espèces »)
  const CadreDemi({super.key, required this.enfant, required this.large, required this.fermer, this.pied});
  @override
  Widget build(BuildContext context) {
    if (large) return CadrePlein(large: true, enfant: enfant);
    final h = MediaQuery.sizeOf(context).height;
    return Positioned.fill(
      child: Stack(
        children: [
          Positioned.fill(
            child: GestureDetector(
              onTap: fermer,
              behavior: HitTestBehavior.opaque,
              child: TweenAnimationBuilder<double>(
                tween: Tween(begin: 0, end: 1),
                duration: Duration(milliseconds: MediaQuery.of(context).disableAnimations ? 0 : 260),
                builder: (_, t, _) => ColoredBox(color: Color.fromRGBO(5, 8, 6, .45 * t)),
              ),
            ),
          ),
          Positioned(
            left: 0,
            right: 0,
            bottom: 0,
            child: TweenAnimationBuilder<double>(
              tween: Tween(begin: 1, end: 0),
              duration: Duration(milliseconds: MediaQuery.of(context).disableAnimations ? 0 : 420),
              curve: const Cubic(.2, .9, .25, 1.12), // léger rebond
              builder: (_, t, enfant) => FractionalTranslation(translation: Offset(0, t), child: enfant),
              child: FeuilleGlissante(
                fermer: fermer,
                child: ConstrainedBox(
                  constraints: BoxConstraints(maxHeight: math.min(h * .62, 600)),
                  child: Material(
                    color: panneau,
                    elevation: 24,
                    shadowColor: Colors.black,
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.vertical(top: Radius.circular(22)),
                      side: BorderSide(color: ligne2),
                    ),
                    clipBehavior: Clip.antiAlias,
                    child: Column(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        Padding(
                          padding: const EdgeInsets.only(top: 10, bottom: 4),
                          child: Container(
                            width: 40,
                            height: 4,
                            decoration: BoxDecoration(color: gris2, borderRadius: BorderRadius.circular(2)),
                          ),
                        ),
                        Flexible(
                          child: SingleChildScrollView(padding: const EdgeInsets.fromLTRB(18, 10, 18, 18), child: enfant),
                        ),
                        if (pied != null)
                          Container(
                            padding: const EdgeInsets.fromLTRB(18, 10, 18, 14),
                            decoration: BoxDecoration(
                              border: Border(top: BorderSide(color: ligne)),
                            ),
                            child: pied,
                          ),
                      ],
                    ),
                  ),
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}

// ======================= Filtres =======================

class PanneauFiltres extends StatelessWidget {
  final CarteControleur c;
  final VoidCallback fermer;
  const PanneauFiltres({super.key, required this.c, required this.fermer});

  @override
  Widget build(BuildContext context) {
    final f = c.filtres, d = c.d;
    final compte = {for (final s in ordreStatuts) s: d.esp.values.where((e) => e.statutId == s).length};
    void maj(VoidCallback x) {
      x();
      c.rafraichir();
    }

    Widget moisBtn(int m, String lib) {
      final on = f.mois == m, tout = m == 0;
      return Padding(
        padding: const EdgeInsets.only(right: 6),
        child: toucher(
          () => maj(() => f.choisirMois(m)),
          AnimatedContainer(
            duration: const Duration(milliseconds: 180),
            height: 36,
            constraints: const BoxConstraints(minWidth: 46),
            padding: const EdgeInsets.symmetric(horizontal: 12),
            decoration: BoxDecoration(
              color: on && !tout ? ambre : null,
              borderRadius: BorderRadius.circular(18),
              border: Border.all(color: on ? (tout ? menthe : ambre) : ligne2),
            ),
            child: Center(
              widthFactor: 1,
              child: Text(
                lib,
                style: mono_(12, couleur: on ? (tout ? menthe : nuit) : texte, poids: on ? FontWeight.w600 : FontWeight.w500),
              ),
            ),
          ),
        ),
      );
    }

    return ListenableBuilder(
      listenable: c,
      builder: (_, _) => Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          tete(
            'FILTRES',
            'Que montrer ?',
            fermer,
            taille: 28,
            droite: f.toutVisible
                ? null
                : toucher(
                    () => maj(() {
                      f.mois = 0;
                      f.coef = 0;
                      f.principales = f.secondaires = f.pack = true;
                      for (final st in ordreStatuts) {
                        if (!f.statuts.contains(st)) f.statuts.add(st);
                      }
                    }),
                    Padding(
                      padding: const EdgeInsets.symmetric(vertical: 11),
                      child: Text(
                        'Réinitialiser',
                        style: mono_(12, couleur: menthe, poids: FontWeight.w600),
                      ),
                    ),
                  ),
            sous: Padding(
              padding: const EdgeInsets.only(top: 6),
              child: Text.rich(
                TextSpan(
                  style: mono_(11, couleur: gris),
                  children: [
                    TextSpan(
                      text: '${c.vis.nb}',
                      style: mono_(11, poids: FontWeight.w500),
                    ),
                    TextSpan(text: f.compte(c.vis.nb).substring('${c.vis.nb}'.length)),
                  ],
                ),
              ),
            ),
          ),
          rubrique(app.rubriqueMois, haut: 14),
          SizedBox(
            height: 36,
            child: ListView(
              scrollDirection: Axis.horizontal,
              children: [moisBtn(0, 'Toute l\'année'), for (var i = 0; i < 12; i++) moisBtn(i + 1, moisMaj(i))],
            ),
          ),
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 6),
            child: Text(app.noteMois, style: mono_(11, couleur: gris2)),
          ),
          if (app.maree != null) ...[
            rubrique('COEFFICIENT DU JOUR', haut: 14),
            Row(
              children: [
                Expanded(
                  child: Slider(
                    value: (f.coef == 0 ? 120 : f.coef).toDouble(),
                    min: 20,
                    max: 120,
                    divisions: 100,
                    activeColor: f.coef == 0 ? menthe : ambre,
                    inactiveColor: ligne2,
                    onChanged: (x) => maj(() => f.coef = x.round() >= 120 ? 0 : x.round()),
                  ),
                ),
                SizedBox(
                  width: 52,
                  child: Text(f.coef == 0 ? 'Tout' : '${f.coef}', textAlign: TextAlign.right, style: mono_(16, couleur: f.coef == 0 ? menthe : ambre, poids: FontWeight.w700)),
                ),
              ],
            ),
            SizedBox(
              height: 36,
              child: ListView(
                scrollDirection: Axis.horizontal,
                children: [
                  for (final (k, lib) in const [(0, 'Tout'), (40, 'Morte-eau'), (70, 'Moyenne'), (95, 'Vive-eau'), (115, 'Équinoxe')])
                    Padding(
                      padding: const EdgeInsets.only(right: 6),
                      child: toucher(
                        () => maj(() => f.coef = k),
                        AnimatedContainer(
                          duration: const Duration(milliseconds: 180),
                          height: 36,
                          padding: const EdgeInsets.symmetric(horizontal: 12),
                          decoration: BoxDecoration(
                            color: f.coef == k && k != 0 ? ambre : null,
                            borderRadius: BorderRadius.circular(18),
                            border: Border.all(color: f.coef == k ? (k == 0 ? menthe : ambre) : ligne2),
                          ),
                          child: Center(
                            widthFactor: 1,
                            child: Text(lib, style: mono_(12, couleur: f.coef == k ? (k == 0 ? menthe : nuit) : texte, poids: f.coef == k ? FontWeight.w600 : FontWeight.w500)),
                          ),
                        ),
                      ),
                    ),
                ],
              ),
            ),
            Padding(
              padding: const EdgeInsets.symmetric(vertical: 6),
              child: Text('Les anneaux hors d\'atteinte s\'assombrissent. Coefficients : horaires des marées locales.', style: mono_(11, couleur: gris2)),
            ),
          ],
          rubrique('STATUT', haut: 14),
          for (final s in ['comestible', 'sans-interet', 'toxique', 'mortel']) ...[
            _filtreStatut(s, compte[s]!, f.statuts.contains(s), s == 'mortel' ? null : () => maj(() => f.basculerStatut(s))),
            const SizedBox(height: 8),
          ],
          rubrique('RARETÉ', haut: 14),
          _filtreCercle(1, 'Courantes', '1er cercle', d.feuilles.where((x) => !x.sec).length, f.principales, () => maj(() => f.principales = !f.principales)),
          const SizedBox(height: 8),
          _filtreCercle(2, 'Plus rares', '2e cercle', d.feuilles.where((x) => x.sec && !x.pk).length, f.secondaires, () => maj(() => f.secondaires = !f.secondaires)),
          if (d.nbPack > 0) ...[
            const SizedBox(height: 8),
            _filtreCercle(3, 'Pack « plus »', '3e cercle', d.nbPack, f.pack, () => maj(() => f.pack = !f.pack)),
          ],
          rubrique('AFFICHAGE', haut: 14),
          ligneOpt(Text('Surligner mon carnet', style: mono_(12)), etatOuiNon(f.carnetVisible), onTap: () => maj(f.basculerCarnet)),
        ],
      ),
    );
  }

  Widget _filtreStatut(String s, int n, bool on, VoidCallback? f) {
    final st = statuts[s]!;
    return toucher(
      f,
      AnimatedOpacity(
        duration: const Duration(milliseconds: 180),
        opacity: on ? 1 : .55,
        child: Container(
          height: 50,
          padding: const EdgeInsets.symmetric(horizontal: 14),
          decoration: BoxDecoration(
            color: panneau2,
            borderRadius: BorderRadius.circular(14),
            border: Border.all(color: ligne),
          ),
          child: Row(
            children: [
              Container(
                width: 12,
                height: 12,
                decoration: BoxDecoration(color: st.couleur, shape: BoxShape.circle),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Text(st.pluriel, style: serif_(16, couleur: texte)),
              ),
              Text(
                '$n',
                style: mono_(12, couleur: gris, poids: FontWeight.w500),
              ),
              const SizedBox(width: 12),
              if (f == null)
                Text(
                  'toujours',
                  style: mono_(11, couleur: vermillon, poids: FontWeight.w600),
                )
              else
                Interrupteur(on, couleur: st.couleur),
            ],
          ),
        ),
      ),
    );
  }

  /// Ligne d'un cercle de rareté : petit schéma des cercles, nom, nombre d'espèces, interrupteur.
  Widget _filtreCercle(int rang, String nom, String sous, int n, bool on, VoidCallback f) => toucher(
    f,
    AnimatedOpacity(
      duration: const Duration(milliseconds: 180),
      opacity: on ? 1 : .55,
      child: Container(
        height: 50,
        padding: const EdgeInsets.symmetric(horizontal: 14),
        decoration: BoxDecoration(color: panneau2, borderRadius: BorderRadius.circular(14), border: Border.all(color: ligne)),
        child: Row(
          children: [
            CustomPaint(size: const Size(22, 22), painter: _IconeCercle(rang)),
            const SizedBox(width: 10),
            Expanded(
              child: Text.rich(
                TextSpan(
                  children: [
                    TextSpan(text: nom, style: serif_(16)),
                    TextSpan(text: '  $sous', style: mono_(11, couleur: gris)),
                  ],
                ),
              ),
            ),
            Text('$n', style: mono_(12, couleur: gris, poids: FontWeight.w500)),
            const SizedBox(width: 12),
            Interrupteur(on),
          ],
        ),
      ),
    ),
  );

  /// Bouton fixé en bas du panneau : nombre d'espèces affichées, ferme le panneau.
  static Widget pied(CarteControleur c, VoidCallback fermer) => ListenableBuilder(
    listenable: c,
    builder: (_, _) => toucher(
      fermer,
      Container(
        height: 48,
        alignment: Alignment.center,
        decoration: BoxDecoration(color: menthe, borderRadius: BorderRadius.circular(12)),
        child: Text(
          'Voir ${c.vis.nb} espèce${c.vis.nb > 1 ? 's' : ''}',
          style: mono_(13, couleur: nuit, poids: FontWeight.w700),
        ),
      ),
    ),
  );
}

/// Trois arcs concentriques, celui du cercle [rang] en menthe.
class _IconeCercle extends CustomPainter {
  final int rang;
  _IconeCercle(this.rang);
  @override
  void paint(Canvas canvas, Size size) {
    for (var i = 1; i <= 3; i++) {
      canvas.drawArc(
        Rect.fromCircle(center: Offset(2, size.height / 2), radius: 5.0 + i * 5),
        -1.0,
        2.0,
        false,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = i == rang ? 2.6 : 1.2
          ..strokeCap = StrokeCap.round
          ..color = i == rang ? menthe : gris2,
      );
    }
  }

  @override
  bool shouldRepaint(covariant _IconeCercle old) => old.rang != rang;
}

String moisMaj(int i) {
  final m = mois3[i];
  return m[0].toUpperCase() + m.substring(1);
}

// ======================= Légende =======================

class PanneauLegende extends StatelessWidget {
  final Donnees d;
  final VoidCallback fermer;
  const PanneauLegende({super.key, required this.d, required this.fermer});

  @override
  Widget build(BuildContext context) {
    final desc = app.legendeStatuts;
    Widget ligne(Widget ico, String t) => Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: Row(
        children: [
          ico,
          const SizedBox(width: 10),
          Expanded(
            child: Text(t, style: mono_(11.5, couleur: gris3)),
          ),
        ],
      ),
    );
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        tete('LÉGENDE', 'Lire la carte', fermer, taille: 28),
        const SizedBox(height: 16),
        for (final s in ordreStatuts)
          Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: Row(
              children: [
                CustomPaint(size: const Size(34, 34), painter: _IconeLegende(s)),
                const SizedBox(width: 10),
                Expanded(
                  child: Text.rich(
                    TextSpan(
                      children: [
                        TextSpan(text: '${statuts[s]!.label}\n', style: serif_(16)),
                        TextSpan(
                          text: desc[s],
                          style: mono_(11.5, couleur: gris3),
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ),
        ligne(CustomPaint(size: const Size(40, 10), painter: _TraitLegende()), 'Sosies de l\'espèce sélectionnée'),
        if (app.legendePrecaution != null) ligne(CustomPaint(size: const Size(22, 22), painter: _PrecLegende()), app.legendePrecaution!),
        ligne(CustomPaint(size: const Size(22, 22), painter: _CarnetLegende()), 'Espèce de mon carnet (trouvée)'),
        if (app.maree != null)
          ligne(
            CustomPaint(size: const Size(40, 22), painter: _AnneauxLegende()),
            'Anneaux de marée : plus une espèce est loin du centre, plus il faut un fort coefficient pour l\'atteindre',
          )
        else
          ligne(
            CustomPaint(size: const Size(40, 22), painter: _CourbesLegende()),
            'Courbes de niveau : plus elles se resserrent et s\'écartent, plus la branche compte d\'espèces',
          ),
        Theme(
          data: Theme.of(context).copyWith(dividerColor: const Color(0x00000000)),
          child: ExpansionTile(
            tilePadding: EdgeInsets.zero,
            childrenPadding: const EdgeInsets.only(bottom: 8),
            iconColor: gris,
            collapsedIconColor: gris,
            title: Text('Crédits et licences · version ${d.version['version'] ?? ''}', style: mono_(11.5, couleur: gris)),
            children: [
              Text(
                'Photos : Wikimedia Commons et iNaturalist (licences CC BY, CC BY-SA, CC BY-NC, CC BY-NC-SA ou domaine public) ; auteur et licence dans chaque fiche. '
                'Polices : Literata et IBM Plex Mono (SIL Open Font License). Application réalisée avec Flutter (licence BSD).',
                style: mono_(11, couleur: gris2, hauteur: 1.45),
              ),
            ],
          ),
        ),
      ],
    );
  }
}

class _IconeLegende extends CustomPainter {
  final String s;
  _IconeLegende(this.s);
  @override
  void paint(Canvas canvas, Size size) {
    final st = statuts[s]!;
    canvas.translate(17, 17);
    canvas.drawCircle(Offset.zero, 12, Paint()..color = st.clair);
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 3
      ..color = st.couleur;
    final c = Path()..addOval(Rect.fromCircle(center: Offset.zero, radius: 12));
    canvas.drawPath(st.tirets.isEmpty ? c : _pointilles(c, st.tirets.map((v) => v / 3).toList()), p);
    if (s == 'mortel') canvas.drawCircle(Offset.zero, 15.5, p..strokeWidth = 1.4);
    canvas.save();
    canvas.translate(-7, -7);
    canvas.scale(.58);
    peindrePastille(canvas, s);
    canvas.restore();
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

Path _pointilles(Path source, List<double> tirets) {
  final out = Path();
  for (final m in source.computeMetrics()) {
    var dd = 0.0, k = 0;
    while (dd < m.length) {
      final l = tirets[k % tirets.length];
      if (k.isEven) out.addPath(m.extractPath(dd, math.min(dd + l, m.length)), Offset.zero);
      dd += l;
      k++;
    }
  }
  return out;
}

class _TraitLegende extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) => canvas.drawPath(
    _pointilles(
      Path()
        ..moveTo(2, 5)
        ..lineTo(38, 5),
      const [6, 4],
    ),
    Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2.5
      ..color = vermillon,
  );
  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

class _PrecLegende extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    canvas.translate(11, 11);
    peindrePrecaution(canvas, 9);
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

/// Quatre arcs aux couleurs des anneaux de marée (plage au centre, laminaires au bord).
class _AnneauxLegende extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    final m = app.maree!;
    canvas.clipRect(Offset.zero & size);
    for (var i = 3; i >= 0; i--) {
      canvas.drawCircle(Offset(2, size.height - 1), 6.0 + i * 5, Paint()..color = Color(m.couleurs[i]));
    }
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

class _CarnetLegende extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    canvas.translate(11, 11);
    canvas.drawCircle(
      Offset.zero,
      9,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 2
        ..color = ambre,
    );
    final e = Path();
    for (var i = 0; i < 10; i++) {
      final r = i.isEven ? 5.0 : 2.3, a = -math.pi / 2 + i * math.pi / 5;
      i == 0 ? e.moveTo(math.cos(a) * r, math.sin(a) * r) : e.lineTo(math.cos(a) * r, math.sin(a) * r);
    }
    canvas.drawPath(e..close(), Paint()..color = ambre);
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

class _CourbesLegende extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..color = menthe.withValues(alpha: .5);
    canvas.drawPath(
      Path()
        ..moveTo(2, 11)
        ..quadraticBezierTo(20, 2, 38, 11)
        ..moveTo(2, 17)
        ..quadraticBezierTo(20, 8, 38, 17),
      p,
    );
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

// ======================= Réglages =======================

class PanneauReglages extends StatelessWidget {
  final CarteControleur c;
  final Reglages reglages;
  final VoidCallback fermer, tutoriel, avertissement;
  final bool mesure;
  final VoidCallback basculerMesure;
  final Pack pack;
  final int nbPack, octetsPack;
  final VoidCallback? exporter, importer;
  final Dons? dons;
  const PanneauReglages({
    this.dons,
    this.exporter,
    this.importer,
    super.key,
    required this.c,
    required this.reglages,
    required this.fermer,
    required this.tutoriel,
    required this.avertissement,
    required this.mesure,
    required this.basculerMesure,
    required this.pack,
    required this.nbPack,
    required this.octetsPack,
  });

  /// « Soutenir mycélium » : dons par la facturation Google Play.
  static Widget soutien(Dons dons) => ListenableBuilder(
    listenable: dons,
    builder: (_, _) {
      final st = dons.statut;
      final libres = st == 'pret' || st == 'merci' || st == 'erreur';
      Widget atout(String t) => Container(
        height: 30,
        padding: const EdgeInsets.symmetric(horizontal: 11),
        decoration: BoxDecoration(color: menthe.withAlpha(0x26), borderRadius: BorderRadius.circular(15)),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text('✓', style: mono_(13, couleur: menthe, poids: FontWeight.w700)),
            const SizedBox(width: 6),
            Text(t, style: mono_(13, couleur: menthe, poids: FontWeight.w700)),
          ],
        ),
      );
      Widget bouton(String prix, VoidCallback? f) => Expanded(
        child: toucher(
          f,
          AnimatedOpacity(
            duration: const Duration(milliseconds: 200),
            opacity: f == null ? .35 : 1,
            child: Container(
              height: 54,
              decoration: BoxDecoration(
                gradient: LinearGradient(
                  begin: Alignment.topLeft,
                  end: Alignment.bottomRight,
                  colors: palette.clair ? [accentClair, menthe] : [accentClair, const Color(0xFF46D17D)],
                ),
                borderRadius: BorderRadius.circular(16),
                boxShadow: f == null ? null : const [BoxShadow(color: Color(0x5546D17D), blurRadius: 16, offset: Offset(0, 6))],
              ),
              alignment: Alignment.center,
              child: Text(prix, style: mono_(17, couleur: palette.clair ? surAccent : nuit, poids: FontWeight.w800)),
            ),
          ),
        ),
      );
      return Container(
        padding: const EdgeInsets.all(16),
        decoration: BoxDecoration(
          color: panneau2,
          borderRadius: BorderRadius.circular(18),
          border: Border.all(color: ligne2),
          gradient: RadialGradient(center: Alignment(-.8, -1), radius: 1.4, colors: [menthe.withAlpha(0x1F), panneau2.withAlpha(0x00)]),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text('Soutenir ${app.nom}', style: serif_(21, italique: false)),
            const SizedBox(height: 10),
            Wrap(spacing: 8, runSpacing: 8, children: [atout('Gratuite'), atout('Sans publicité')]),
            const SizedBox(height: 10),
            Text('Si l\'app vous plaît, un petit don aide à la faire vivre.', style: mono_(12, couleur: texte, hauteur: 1.45)),
            const SizedBox(height: 14),
            Row(
              children: [
                for (final (i, p) in (dons.produits.isNotEmpty ? dons.produits : <dynamic>[null, null, null]).indexed) ...[
                  if (i > 0) const SizedBox(width: 10),
                  p == null ? bouton(const ['2 €', '5 €', '10 €'][i], null) : bouton((p as ProductDetails).price, libres ? () => dons.donner(p) : null),
                ],
              ],
            ),
            if (st != 'pret') ...[
              const SizedBox(height: 12),
              Text(
                switch (st) {
                  'merci' => 'Merci beaucoup pour votre soutien !',
                  'attente' => 'Paiement en attente de confirmation…',
                  'paiement' => 'Paiement en cours…',
                  'erreur' => 'Le paiement n\'a pas abouti. Vous pouvez réessayer.',
                  'chargement' => 'Chargement…',
                  _ => 'Disponible avec l\'app installée depuis Google Play.',
                },
                textAlign: TextAlign.center,
                style: mono_(11.5, couleur: st == 'merci' ? menthe : gris, poids: st == 'merci' ? FontWeight.w700 : FontWeight.w400),
              ),
            ],
          ],
        ),
      );
    },
  );

  /// Pack d'espèces « plus » : télécharger, suivre, afficher ou non, supprimer.
  Widget _pack() => ListenableBuilder(
    listenable: pack,
    builder: (_, _) {
      final mo = ((pack.total > 0 ? pack.total : octetsPack) / 1048576).toStringAsFixed(0);
      final titre = Text.rich(
        TextSpan(
          style: mono_(12),
          children: [
            TextSpan(text: '$nbPack espèces de plus'),
            TextSpan(
              text: '\nPack « plus » · environ $mo Mo',
              style: mono_(10, couleur: gris),
            ),
          ],
        ),
      );
      switch (pack.statut) {
        case 'installe':
          return Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              ligneOpt(titre, etatOuiNon(pack.affiche), onTap: () => pack.affiche = !pack.affiche),
              if (!pack.inclus) Align(
                alignment: Alignment.centerRight,
                child: TextButton(
                  onPressed: pack.supprimer,
                  child: Text(
                    'Supprimer le pack du téléphone',
                    style: mono_(11.5, couleur: gris, poids: FontWeight.w600),
                  ),
                ),
              ),
            ],
          );
        case 'telechargement':
        case 'confirmation':
          final pct = pack.total > 0 ? (100 * pack.octets / pack.total).round() : 0;
          return ligneOpt(
            titre,
            SizedBox(
              width: 90,
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.end,
                children: [
                  Text(
                    pack.total > 0 ? '$pct %' : '…',
                    style: mono_(12, couleur: menthe, poids: FontWeight.w600),
                  ),
                  const SizedBox(height: 4),
                  LinearProgressIndicator(value: pack.total > 0 ? pack.octets / pack.total : null, color: menthe, backgroundColor: ligne2, minHeight: 3),
                ],
              ),
            ),
          );
        case 'indisponible':
          return ligneOpt(
            titre,
            SizedBox(
              width: 130,
              child: Text(
                'Disponible avec l\'app installée depuis Google Play',
                textAlign: TextAlign.right,
                style: mono_(9.5, couleur: gris),
              ),
            ),
          );
        default:
          return ligneOpt(
            titre,
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
              decoration: BoxDecoration(color: menthe, borderRadius: BorderRadius.circular(10)),
              child: Text(
                pack.statut == 'echec' ? 'Réessayer' : 'Télécharger',
                style: mono_(12, couleur: nuit, poids: FontWeight.w700),
              ),
            ),
            onTap: pack.telecharger,
          );
      }
    },
  );

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        tete('RÉGLAGES', 'Paramètres', fermer, taille: 28),
        const SizedBox(height: 14),
        toucher(
          avertissement,
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
            decoration: BoxDecoration(
              color: vermillon.withValues(alpha: .08),
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: vermillon.withValues(alpha: .55)),
            ),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Container(
                  width: 28,
                  height: 28,
                  alignment: Alignment.center,
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    border: Border.all(color: vermillon, width: 1.5),
                  ),
                  child: Text(
                    '!',
                    style: mono_(15, couleur: vermillon, poids: FontWeight.w700),
                  ),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'OUTIL PÉDAGOGIQUE',
                        style: mono_(11, couleur: texteAlerte, poids: FontWeight.w600, espacement: .08),
                      ),
                      const SizedBox(height: 4),
                      Text.rich(
                        TextSpan(
                          style: mono_(12.5, hauteur: 1.45),
                          children: [
                            TextSpan(text: app.alerteFiche),
                            TextSpan(
                              text: app.alerteFicheVerifier,
                              style: mono_(12.5, poids: FontWeight.w600, hauteur: 1.45),
                            ),
                            TextSpan(text: ' ${app.urgenceCas} : '),
                            TextSpan(
                              text: '15',
                              style: mono_(12.5, poids: FontWeight.w600, hauteur: 1.45),
                            ),
                            const TextSpan(text: ' ou un centre antipoison.'),
                          ],
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
        if (dons != null) ...[rubrique('SOUTENIR', haut: 14), soutien(dons!)],
        rubrique('GUIDE', haut: 14),
        ligneOpt(
          Text('Revoir le tutoriel', style: mono_(12)),
          Text(
            '→',
            style: mono_(12, couleur: menthe, poids: FontWeight.w600),
          ),
          onTap: tutoriel,
        ),
        if (exporter != null && importer != null) ...[
          rubrique('CARNET', haut: 14),
          Row(
            children: [
              Expanded(
                child: ligneOpt(
                  Text('Exporter', style: mono_(12)),
                  Text('↑', style: mono_(14, couleur: menthe)),
                  onTap: exporter,
                ),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: ligneOpt(
                  Text('Importer', style: mono_(12)),
                  Text('↓', style: mono_(14, couleur: menthe)),
                  onTap: importer,
                ),
              ),
            ],
          ),
          if (retourGamme == null) ...[
            const SizedBox(height: 8),
            ligneOpt(
              Row(children: [LogoOmbelle(18, menthe), const SizedBox(width: 8), Text('Envoyer mon carnet vers ombelle', style: mono_(12))]),
              Text('→', style: mono_(14, couleur: menthe)),
              onTap: exporter,
            ),
          ],
          Padding(
            padding: const EdgeInsets.only(top: 6),
            child: Text(
              'Le carnet est enregistré sur cet appareil seulement : exportez-le pour le sauvegarder ou le passer sur un autre appareil.',
              style: mono_(11, couleur: gris2, hauteur: 1.4),
            ),
          ),
        ],
        if (nbPack > 0) ...[rubrique('ESPÈCES', haut: 14), _pack()],
        rubrique('CARTE', haut: 14),
        ligneOpt(
          Text('Disposition', style: mono_(12)),
          DropdownButton<String>(
            value: c.nomDispo,
            dropdownColor: panneau,
            underline: const SizedBox(),
            isDense: true,
            style: mono_(12, couleur: menthe, poids: FontWeight.w500),
            items: [for (final e in nomsDispositions.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
            onChanged: (v) {
              if (v == null) return;
              reglages.dispositionChoisie = v;
              c.changerDisposition(v);
              (context as Element).markNeedsBuild();
            },
          ),
        ),
        const SizedBox(height: 8),
        ligneOpt(Text('Afficher la mesure de fluidité', style: mono_(12)), etatOuiNon(mesure), onTap: basculerMesure),
        rubrique('ÉCONOMIE', haut: 14),
        Container(
          padding: const EdgeInsets.all(12),
          decoration: BoxDecoration(color: panneau2, borderRadius: BorderRadius.circular(14), border: Border.all(color: ligne)),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Row(
                children: [
                  Expanded(child: Text('Mode économie', style: mono_(12))),
                  Container(
                    padding: const EdgeInsets.all(3),
                    decoration: BoxDecoration(color: nuit, borderRadius: BorderRadius.circular(16)),
                    child: Row(
                      children: [
                        for (final (v, lib) in const [('auto', 'Auto'), ('oui', 'Oui'), ('non', 'Non')])
                          toucher(
                            () {
                              reglages.eco = v;
                              c.eco = reglages.ecoActif;
                              (context as Element).markNeedsBuild();
                            },
                            Container(
                              height: 28,
                              padding: const EdgeInsets.symmetric(horizontal: 11),
                              decoration: BoxDecoration(color: reglages.eco == v ? menthe : null, borderRadius: BorderRadius.circular(14)),
                              child: Center(
                                widthFactor: 1,
                                child: Text(lib, style: mono_(11.5, couleur: reglages.eco == v ? nuit : gris, poids: FontWeight.w600)),
                              ),
                            ),
                          ),
                      ],
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 8),
              Text(
                (reglages.eco == 'auto' ? (reglages.ecoDetecte ? 'Activé : ce téléphone a été jugé lent. ' : 'S\'active seul si le téléphone est lent. ') : '') +
                    'Moins d\'animations : sosies immobiles, pas d\'onde à l\'ouverture, bouton Démarrer et « ? » fixes.',
                style: mono_(11, couleur: gris, hauteur: 1.45),
              ),
            ],
          ),
        ),
      ],
    );
  }
}

// ======================= Carnet =======================

class PanneauCarnet extends StatefulWidget {
  final CarteControleur c;
  final VoidCallback fermer;
  final void Function(String id) choisir;
  final VoidCallback exporter, importer;
  const PanneauCarnet({super.key, required this.c, required this.fermer, required this.choisir, required this.exporter, required this.importer});
  @override
  State<PanneauCarnet> createState() => _PanneauCarnetState();
}

class _PanneauCarnetState extends State<PanneauCarnet> {
  static String onglet = 'trouves';
  int limite = 40;
  int anim = 0; // relance les animations des statistiques

  @override
  Widget build(BuildContext context) {
    final c = widget.c, cr = c.carnet, d = c.d;
    return ListenableBuilder(
      listenable: c,
      builder: (_, _) {
        final ids = cr.e.keys.toList(), nbT = ids.length, nbM = ids.where((i) => cr.e[i]!.m != null).length;
        final br = branchesCarnet(d);
        final entamees = br.where((b) => _nbTrouves(c, b) > 0).length;
        final enfants = <Widget>[
          Row(
            children: [
              SizedBox(
                width: 68,
                height: 68,
                child: TweenAnimationBuilder<double>(
                  key: ValueKey('anneau-$anim'),
                  tween: Tween(begin: 0, end: d.feuilles.isEmpty ? 0 : nbT / d.feuilles.length),
                  duration: Duration(milliseconds: c.reduit ? 0 : 1100),
                  curve: Curves.easeOutCubic,
                  builder: (_, t, _) => CustomPaint(
                    painter: _Anneau(t),
                    child: Center(
                      child: Compteur(
                        nbT,
                        cle: anim,
                        construire: (n) => Text('$n', style: serif_(22, couleur: ambre, italique: false, hauteur: 1)),
                      ),
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 14),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text('Mes trouvailles', style: serif_(25, hauteur: 1.1)),
                    const SizedBox(height: 4),
                    Text(
                      'sur ${d.feuilles.length} espèces · $entamees branche${entamees > 1 ? 's' : ''} entamée${entamees > 1 ? 's' : ''}',
                      style: mono_(11.5, couleur: gris),
                    ),
                  ],
                ),
              ),
              const SizedBox(width: 8),
              carreFermer(widget.fermer),
            ],
          ),
          const SizedBox(height: 16),
          Container(
            padding: const EdgeInsets.all(3),
            decoration: BoxDecoration(
              color: panneau2,
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: ligne),
            ),
            child: Row(
              children: [
                _onglet('trouves', '★ Trouvés $nbT', ambre),
                _onglet('manges', '${app.ongletManges ?? app.manges} $nbM', comestible),
                _onglet('atrouver', 'À trouver', ambre),
                _onglet('stats', 'Stats', ambre),
              ],
            ),
          ),
        ];
        if (onglet == 'stats') {
          enfants.add(nbT == 0 ? _vide('Les statistiques apparaîtront dès votre première trouvaille.') : StatsVue(c, cle: anim));
        } else {
          enfants.addAll(_liste(nbT));
        }
        return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: enfants);
      },
    );
  }

  static int _nbTrouves(CarteControleur c, Noeud b) {
    var n = 0;
    for (var i = b.f0; i <= b.f1; i++) {
      if (c.carnet.trouve(c.d.feuilles[i].sp!.id)) n++;
    }
    return n;
  }

  /// État vide illustré.
  Widget _vide(String t) => Padding(
    padding: const EdgeInsets.fromLTRB(12, 28, 12, 12),
    child: Column(
      children: [
        CustomPaint(size: const Size(120, 92), painter: _ChampignonVide()),
        const SizedBox(height: 14),
        Text(app.carnetVide, textAlign: TextAlign.center, style: serif_(18)),
        const SizedBox(height: 6),
        Text(
          t,
          textAlign: TextAlign.center,
          style: mono_(12, couleur: gris, hauteur: 1.5),
        ),
        const SizedBox(height: 18),
        toucher(
          widget.fermer,
          Container(
            height: 44,
            padding: const EdgeInsets.symmetric(horizontal: 22),
            decoration: BoxDecoration(color: menthe, borderRadius: BorderRadius.circular(12)),
            child: Center(
              widthFactor: 1,
              child: Text(
                'Ouvrir la carte',
                style: mono_(13, couleur: nuit, poids: FontWeight.w700),
              ),
            ),
          ),
        ),
      ],
    ),
  );

  Widget _onglet(String id, String lib, Color coul) {
    final on = onglet == id;
    return Expanded(
      child: toucher(
        () => setState(() {
          onglet = id;
          limite = 40;
          anim++;
        }),
        AnimatedContainer(
          duration: const Duration(milliseconds: 200),
          height: 34,
          decoration: BoxDecoration(color: on ? coul : const Color(0x00000000), borderRadius: BorderRadius.circular(11)),
          child: Center(
            child: Text(
              lib,
              maxLines: 1,
              overflow: TextOverflow.fade,
              softWrap: false,
              style: mono_(11.5, couleur: on ? nuit : gris, poids: FontWeight.w600),
            ),
          ),
        ),
      ),
    );
  }

  List<Widget> _liste(int nbT) {
    final c = widget.c, cr = c.carnet, d = c.d;
    List<Espece> liste;
    if (onglet == 'atrouver') {
      liste = d.feuilles.map((f) => f.sp!).where((s) => !cr.trouve(s.id)).toList();
      int b(bool x) => x ? 1 : 0;
      liste.sort((a, bb) {
        final x = b(c.filtres.enSaison(bb)) - b(c.filtres.enSaison(a));
        if (x != 0) return x;
        final y = b(a.secondaire) - b(bb.secondaire);
        return y != 0 ? y : normaliser(a.nom).compareTo(normaliser(bb.nom));
      });
    } else {
      liste = cr.e.keys.where((i) => onglet == 'trouves' || cr.e[i]!.m != null).map((i) => d.esp[i]!).toList();
      String date(Espece s) => cr.e[s.id]!.m != null && onglet == 'manges' ? cr.e[s.id]!.m! : cr.e[s.id]!.t;
      liste.sort((a, b) {
        final x = date(b).compareTo(date(a));
        return x != 0 ? x : normaliser(a.nom).compareTo(normaliser(b.nom));
      });
    }
    if (liste.isEmpty) {
      if (onglet == 'atrouver') {
        return [
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 24),
            child: Text('Bravo, tout est trouvé !', textAlign: TextAlign.center, style: serif_(18)),
          ),
        ];
      }
      return [
        _vide(
          onglet == 'manges'
              ? app.videManges
              : 'Sur la carte, touchez une espèce puis « ☆ Trouvé ».',
        ),
      ];
    }
    final out = <Widget>[const SizedBox(height: 12), Container(height: 1, color: menthe.withAlpha(0x1F))];
    for (final s in liste.take(limite)) {
      final e = cr.e[s.id], st = s.statut;
      final dl = e != null
          ? (e.m != null ? '${app.mange.toLowerCase()} le ${dateLisible(e.m)}' : 'trouvé le ${dateLisible(e.t)}')
          : 'pas encore trouvé${(s.j['mois'] as List?)?.isNotEmpty == true ? ' · ${moisLisibles(s.j['mois'] as List?)}' : ''}';
      final danger = s.statutId == 'mortel' || s.statutId == 'toxique';
      out.add(
        toucher(
          () => widget.choisir(s.id),
          Opacity(
            opacity: e == null ? .55 : 1,
            child: Container(
              padding: const EdgeInsets.symmetric(vertical: 10),
              decoration: BoxDecoration(
                border: Border(bottom: BorderSide(color: menthe.withAlpha(0x1F))),
              ),
              child: Row(
                children: [
                  Container(
                    width: 50,
                    height: 50,
                    decoration: BoxDecoration(
                      shape: BoxShape.circle,
                      border: Border.all(color: st.couleur, width: 2.5),
                      color: panneau3,
                    ),
                    child: ClipOval(child: PhotoOuSchema(d, s, cache: 160)),
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(s.nom, maxLines: 1, overflow: TextOverflow.ellipsis, style: serif_(16.8, hauteur: 1.1)),
                        const SizedBox(height: 3),
                        Row(
                          children: [
                            if (danger) ...[IconeStatut(s.statutId, 13), const SizedBox(width: 5)],
                            Expanded(
                              child: Text(
                                dl,
                                maxLines: 1,
                                overflow: TextOverflow.ellipsis,
                                style: mono_(11, couleur: danger ? texteAlerte : gris),
                              ),
                            ),
                          ],
                        ),
                      ],
                    ),
                  ),
                  if (e?.m != null)
                    Container(
                      width: 30,
                      height: 30,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(color: comestible.withValues(alpha: .16), shape: BoxShape.circle),
                      child: IconeCouverts(16, comestible),
                    ),
                  if (e != null)
                    Padding(
                      padding: const EdgeInsets.only(left: 8),
                      child: Text('★', style: TextStyle(color: ambre, fontSize: 16)),
                    ),
                ],
              ),
            ),
          ),
        ),
      );
    }
    if (liste.length > limite) {
      out.add(
        Center(
          child: TextButton(
            onPressed: () => setState(() => limite += 40),
            child: Text(
              'Afficher ${math.min(40, liste.length - limite)} de plus (${liste.length - limite} restantes)',
              style: mono_(12, couleur: menthe, poids: FontWeight.w600),
            ),
          ),
        ),
      );
    }
    return out;
  }
}

/// Grandes branches de la clé (les familles de « dessous » à part).
List<Noeud> branchesCarnet(Donnees d) => [
  for (final n in d.racine.enfants)
    if (n.id == 'dessous') ...n.enfants else n,
];

const _nomsBranches = {
  'volve': 'Lames',
  'bolets': 'Tubes',
  'hydnes': 'Aiguillons',
  'chanterelles': 'Plis',
  'ascos': 'Morilles',
  'boules': 'Boules',
  'coraux': 'Coraux',
  'consoles': 'Consoles',
  'gelatineux': 'Gélatineux',
  'etranges': 'Étranges',
};
String nomBranche(Noeud b) => _nomsBranches[b.id] ?? b.groupe ?? couper(b.reponse ?? '', 12).first;

/// Anneau de progression du carnet (t : part trouvée, 0 à 1).
class _Anneau extends CustomPainter {
  final double t;
  _Anneau(this.t);
  @override
  void paint(Canvas canvas, Size size) {
    final r = Rect.fromLTWH(4, 4, size.width - 8, size.height - 8);
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 6
      ..strokeCap = StrokeCap.round;
    canvas.drawArc(r, 0, math.pi * 2, false, p..color = panneau2);
    if (t > 0) canvas.drawArc(r, -math.pi / 2, math.max(.06, t) * math.pi * 2, false, p..color = ambre);
  }

  @override
  bool shouldRepaint(covariant _Anneau old) => old.t != t;
}

/// Champignon au trait (états vides).
class _ChampignonVide extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    final p = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 2
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..color = gris2;
    canvas.drawPath(cheminSVG('M18 52 Q60 -4 102 52 Z'), p);
    canvas.drawPath(cheminSVG('M50 52 Q48 72 44 84 H76 Q72 72 70 52'), p);
    canvas.drawPath(pointilles(cheminSVG('M8 88 H112'), const [4, 6]), p);
    canvas.drawCircle(const Offset(45, 36), 4, p);
    canvas.drawCircle(const Offset(70, 28), 3, p);
    canvas.drawCircle(const Offset(84, 42), 2.5, p);
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

/// Nombre qui défile de 0 à sa valeur (700 ms), relancé quand [cle] change.
class Compteur extends StatelessWidget {
  final int valeur, cle;
  final Widget Function(int n) construire;
  const Compteur(this.valeur, {super.key, required this.cle, required this.construire});
  @override
  Widget build(BuildContext context) {
    if (MediaQuery.of(context).disableAnimations || valeur <= 1) return construire(valeur);
    return TweenAnimationBuilder<double>(
      key: ValueKey('$cle-$valeur'),
      tween: Tween(begin: 0, end: valeur.toDouble()),
      duration: const Duration(milliseconds: 700),
      curve: Curves.easeOutCubic,
      builder: (_, v, _) => construire(v.round()),
    );
  }
}

/// Onglet « Stats » du carnet.
class StatsVue extends StatelessWidget {
  final CarteControleur c;
  final int cle;
  StatsVue(this.c, {super.key, required this.cle});

  @override
  Widget build(BuildContext context) {
    final s = c.carnet.stats(), d = c.d;
    if (s.nbTrouvees == 0) {
      return Padding(
        padding: EdgeInsets.symmetric(vertical: 20),
        child: Text(
          'Les statistiques apparaîtront dès votre première trouvaille.\nSur la carte, touchez une espèce puis « ★ Trouvé ! ».',
          textAlign: TextAlign.center,
          style: mono_(12, couleur: gris),
        ),
      );
    }
    final reduit = MediaQuery.of(context).disableAnimations;
    Widget chiffre(int n, String suffixe, String lib, {Color? couleur}) => Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
      decoration: BoxDecoration(
        color: panneau2,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: ligne),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Compteur(
            n,
            cle: cle,
            construire: (v) => Text.rich(
              TextSpan(
                children: [
                  TextSpan(
                    text: '$v',
                    style: serif_(28, couleur: couleur ?? ambre, hauteur: 1).copyWith(fontWeight: FontWeight.w600),
                  ),
                  if (suffixe.isNotEmpty)
                    TextSpan(
                      text: suffixe,
                      style: serif_(16, couleur: couleur),
                    ),
                ],
              ),
            ),
          ),
          const SizedBox(height: 2),
          Text(
            lib.toUpperCase(),
            style: mono_(9, couleur: gris, poids: FontWeight.w500, espacement: .04),
          ),
        ],
      ),
    );
    Widget titre(String t) => Padding(
      padding: const EdgeInsets.only(top: 22, bottom: 8),
      child: Text(
        t.toUpperCase(),
        style: mono_(10, couleur: gris, poids: FontWeight.w600, espacement: .1),
      ),
    );
    Widget anime(int i, Widget Function(double t) f) => reduit
        ? f(1)
        : TweenAnimationBuilder<double>(
            key: ValueKey('$cle-$i'),
            tween: Tween(begin: 0, end: 1),
            duration: Duration(milliseconds: 600 + i * 40),
            curve: const Cubic(.2, .7, .3, 1),
            builder: (_, t, _) => f(t),
          );
    final mmax = math.max(1, s.mois.map((m) => m.$2).reduce(math.max));
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        const SizedBox(height: 16),
        Row(
          children: [
            Expanded(child: chiffre(s.pct, ' %', 'de la carte trouvée')),
            const SizedBox(width: 8),
            Expanded(child: chiffre(s.nbJours, '', s.nbJours > 1 ? app.joursSortie : app.jourSortie)),
          ],
        ),
        const SizedBox(height: 8),
        Row(
          children: [
            Expanded(child: chiffre(s.record, '', 'record en un jour · ${dateLisible(s.recordJour)}')),
            const SizedBox(width: 8),
            Expanded(child: chiffre(s.nbMangees, '', s.nbMangees > 1 ? 'espèces ${app.mangeesF}' : 'espèce ${app.mangeeF}', couleur: comestible)),
          ],
        ),
        Padding(
          padding: const EdgeInsets.only(top: 10),
          child: Text.rich(
            TextSpan(
              style: mono_(12, couleur: gris),
              children: [
                const TextSpan(text: 'Dernière trouvaille : '),
                TextSpan(text: s.derniere!.nom, style: serif_(12.5)),
                TextSpan(text: ', le ${dateLisible(c.carnet.e[s.derniere!.id]!.t)}'),
              ],
            ),
          ),
        ),
        titre('Espèces au fil du temps'),
        Row(
          children: [
            Text(
              '★ trouvées · ${s.nbTrouvees}',
              style: mono_(9, couleur: ambre, poids: FontWeight.w600),
            ),
            const SizedBox(width: 14),
            if (s.nbMangees > 0)
              Text(
                '${app.mangeesF} · ${s.nbMangees}',
                style: mono_(9, couleur: comestible, poids: FontWeight.w600),
              ),
          ],
        ),
        const SizedBox(height: 4),
        anime(
          0,
          (t) => AspectRatio(
            aspectRatio: 300 / 120,
            child: CustomPaint(painter: _Courbe(s, c.carnet.aujourdhui, t)),
          ),
        ),
        titre('Nouvelles espèces par mois'),
        SizedBox(
          height: 92,
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              for (var i = 0; i < 12; i++)
                Expanded(
                  child: Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 2),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.end,
                      children: [
                        Text(
                          s.mois[i].$2 > 0 ? '${s.mois[i].$2}' : '',
                          style: mono_(9, couleur: ambre, poids: FontWeight.w600),
                        ),
                        const SizedBox(height: 3),
                        anime(
                          i + 1,
                          (t) => Container(
                            height: (s.mois[i].$2 == 0 ? 0 : math.max(6, 60 * s.mois[i].$2 / mmax)) * t,
                            decoration: BoxDecoration(
                              color: ambre.withValues(alpha: .85),
                              borderRadius: const BorderRadius.vertical(top: Radius.circular(3)),
                            ),
                          ),
                        ),
                        const SizedBox(height: 3),
                        Text(
                          s.mois[i].$1,
                          style: mono_(8, couleur: gris, poids: FontWeight.w500),
                        ),
                      ],
                    ),
                  ),
                ),
            ],
          ),
        ),
        titre('Par branche'),
        for (final (i, b) in branchesCarnet(d).indexed)
          Padding(
            padding: const EdgeInsets.only(bottom: 7),
            child: Row(
              children: [
                SizedBox(
                  width: 88,
                  child: Text(
                    nomBranche(b),
                    maxLines: 1,
                    overflow: TextOverflow.ellipsis,
                    style: mono_(11, couleur: gris),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: Container(
                    height: 8,
                    clipBehavior: Clip.antiAlias,
                    decoration: BoxDecoration(color: menthe.withAlpha(0x14), borderRadius: BorderRadius.circular(4)),
                    alignment: Alignment.centerLeft,
                    child: anime(
                      10 + i,
                      (t) => FractionallySizedBox(
                        widthFactor: t * _PanneauCarnetState._nbTrouves(c, b) / math.max(1, b.nF),
                        child: Container(
                          decoration: BoxDecoration(color: menthe, borderRadius: BorderRadius.circular(4)),
                        ),
                      ),
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                SizedBox(
                  width: 52,
                  child: Text.rich(
                    textAlign: TextAlign.right,
                    TextSpan(
                      children: [
                        TextSpan(
                          text: '${_PanneauCarnetState._nbTrouves(c, b)}',
                          style: mono_(11, poids: FontWeight.w600),
                        ),
                        TextSpan(
                          text: '/${b.nF}',
                          style: mono_(11, couleur: gris2),
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ),
        titre('Par statut'),
        for (final (i, st) in ['comestible', 'sans-interet', 'toxique', 'mortel'].indexed)
          Padding(
            padding: const EdgeInsets.only(bottom: 7),
            child: Row(
              children: [
                SizedBox(
                  width: 88,
                  child: Text(
                    statuts[st]!.pluriel,
                    style: mono_(10, couleur: gris, poids: FontWeight.w500),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: Container(
                    height: 8,
                    clipBehavior: Clip.antiAlias,
                    decoration: BoxDecoration(color: menthe.withAlpha(0x14), borderRadius: BorderRadius.circular(4)),
                    alignment: Alignment.centerLeft,
                    child: anime(
                      20 + i * 2,
                      (t) => FractionallySizedBox(
                        widthFactor: t * s.parStatut[st]!.$1 / math.max(1, s.parStatut[st]!.$2),
                        child: Container(
                          decoration: BoxDecoration(color: statuts[st]!.couleur, borderRadius: BorderRadius.circular(4)),
                        ),
                      ),
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                SizedBox(
                  width: 52,
                  child: Text.rich(
                    textAlign: TextAlign.right,
                    TextSpan(
                      children: [
                        TextSpan(
                          text: '${s.parStatut[st]!.$1}',
                          style: mono_(11, poids: FontWeight.w600),
                        ),
                        TextSpan(
                          text: '/${s.parStatut[st]!.$2}',
                          style: mono_(11, couleur: gris2),
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ),
        if (d.feuilles.isEmpty) const SizedBox(),
      ],
    );
  }
}

/// Courbe cumulée des espèces trouvées (et mangées) du premier jour à aujourd'hui (boîte 300 × 120).
class _Courbe extends CustomPainter {
  final StatsCarnet s;
  final String aujourdhui;
  final double t;
  _Courbe(this.s, this.aujourdhui, this.t);
  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / 300);
    const W = 300.0, H = 120.0, g = 26.0;
    final d0 = joursDe(s.datesTrouvees.first), d1 = math.max(joursDe(aujourdhui), d0 + 1), ymax = math.max(5, s.nbTrouvees);
    double X(int dd) => g + (W - g - 8) * (dd - d0) / (d1 - d0);
    double Y(num n) => H - 16 - (H - 28) * n / ymax;
    List<Offset> escalier(List<String> dates) {
      var n = 0;
      final pts = [Offset(X(d0), Y(0))];
      for (final dd in [...dates]..sort()) {
        final x = X(joursDe(dd));
        pts.add(Offset(x, Y(n)));
        n++;
        pts.add(Offset(x, Y(n)));
      }
      pts.add(Offset(X(d1), Y(n)));
      return pts;
    }

    void texte(String txt, Offset o, {TextAlign al = TextAlign.left}) {
      final tp = TextPainter(
        text: TextSpan(
          text: txt,
          style: mono_(7, couleur: gris),
        ),
        textDirection: TextDirection.ltr,
      )..layout();
      tp.paint(canvas, Offset(al == TextAlign.right ? o.dx - tp.width : o.dx, o.dy - 7));
      tp.dispose();
    }

    for (final f in [0, .5, 1]) {
      final n = (ymax * f).round(), y = Y(n);
      canvas.drawLine(
        Offset(g, y),
        Offset(W - 8, y),
        Paint()
          ..color = menthe.withAlpha(0x1F)
          ..strokeWidth = .6,
      );
      texte('$n', Offset(g - 4, y + 3), al: TextAlign.right);
    }
    // dévoilement de gauche à droite
    canvas.save();
    canvas.clipRect(Rect.fromLTWH(0, 0, g + (W - g) * t, H));
    final lt = escalier(s.datesTrouvees);
    final ligne = Path()..addPolygon(lt, false);
    final aire = Path()..addPolygon([...lt, Offset(X(d1), Y(0))], true);
    canvas.drawPath(aire, Paint()..color = ambre.withAlpha(0x24));
    canvas.drawPath(
      ligne,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1.6
        ..strokeJoin = StrokeJoin.round
        ..color = ambre,
    );
    if (s.datesMangees.isNotEmpty) {
      final lm = Path()..addPolygon(escalier(s.datesMangees), false);
      canvas.drawPath(
        _pointilles(lm, const [3, 2]),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = 1.6
          ..color = comestible,
      );
    }
    canvas.restore();
    if (t > .9) canvas.drawCircle(Offset(X(d1), Y(s.nbTrouvees)), 3, Paint()..color = ambre.withValues(alpha: (t - .9) * 10));
    texte(dateLisible(s.datesTrouvees.first), Offset(g, H - 3));
    texte('aujourd\'hui', Offset(W - 8, H - 3), al: TextAlign.right);
  }

  @override
  bool shouldRepaint(covariant _Courbe old) => old.t != t || old.s != s;
}

// ======================= Fiche d'une espèce =======================

class Fiche extends StatefulWidget {
  final CarteControleur c;
  final Espece sp;
  final VoidCallback fermer;
  final void Function(String act, Espece sp, Rect? bouton) carnet;
  final GlobalKey? cleTrouve, cleMange;
  final void Function(Espece sp, String mode) agrandir;
  final void Function(Espece sp, Espece comp) comparer;
  final void Function(Noeud q) allerQuestion;
  const Fiche({
    super.key,
    required this.c,
    required this.sp,
    required this.fermer,
    required this.carnet,
    required this.agrandir,
    required this.comparer,
    required this.allerQuestion,
    this.cleTrouve,
    this.cleMange,
  });
  @override
  State<Fiche> createState() => _FicheState();
}

Rect? _rect(GlobalKey? k) {
  final b = k?.currentContext?.findRenderObject() as RenderBox?;
  if (b == null || !b.attached || !b.hasSize) return null;
  return b.localToGlobal(Offset.zero) & b.size;
}

class _FicheState extends State<Fiche> {
  static bool _schemaChoisi = false; // le schéma choisi à la main est gardé d'une fiche à l'autre
  final _defil = ScrollController();
  late final _pages = PageController(initialPage: _schemaChoisi ? widget.c.d.galerie(widget.sp).length - 1 : 0);
  late int _page = _pages.initialPage;

  void _aller(int i) => _pages.animateToPage(i, duration: const Duration(milliseconds: 320), curve: Curves.easeOutCubic);
  bool _compact = false; // en-tête collant affiché

  @override
  void initState() {
    super.initState();
    _defil.addListener(() {
      final v = _defil.offset > math.min(260.0, MediaQuery.sizeOf(context).height * .34) - 10;
      if (v != _compact) setState(() => _compact = v);
    });
  }

  @override
  void dispose() {
    _defil.dispose();
    _pages.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final c = widget.c, d = c.d, sp = widget.sp, st = sp.statut;
    final g = d.galerie(sp), page = _page.clamp(0, g.length - 1), m = g[page].$1.isEmpty ? 'schema' : g[page].$1;
    final ph = d.photos[m] as Map?;
    final nd = d.parId['sp:${sp.id}']!, chemin = Donnees.ancetres(nd);
    final mq = MediaQuery.of(context);
    final conf = sp.confusions.map((x) => d.esp[x]).whereType<Espece>().toList()
      ..sort((a, b) => ordreStatuts.indexOf(a.statutId).compareTo(ordreStatuts.indexOf(b.statutId)));
    final dist = (sp.j['distinguer'] as Map?) ?? const {};
    final mois = (sp.j['mois'] as List?)?.cast<int>();
    final autres = ((sp.j['autres_noms'] as List?) ?? const []).cast<String>();
    final hautHero = math.min(260.0, mq.size.height * .34);

    Widget alerte(String titre, String txt, Color bord, Color fond, Color coul, {Color? titreCoul, bool urgence = false, String? icone}) => Container(
      margin: const EdgeInsets.only(top: 14),
      padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
      decoration: BoxDecoration(
        color: fond,
        borderRadius: BorderRadius.circular(14),
        border: Border.all(color: bord),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              if (icone != null) ...[icone == 'precaution' ? const IconePrecaution(20) : IconeStatut(icone, 18), const SizedBox(width: 8)],
              Text(
                titre,
                style: mono_(12, couleur: titreCoul ?? coul, poids: FontWeight.w700, espacement: .08),
              ),
            ],
          ),
          const SizedBox(height: 6),
          Text(txt, style: mono_(12, couleur: coul, hauteur: 1.55)),
          if (urgence) ...[
            const SizedBox(height: 10),
            Row(
              children: [
                Expanded(
                  child: toucher(
                    () => ouvrirLien('tel:15'),
                    Container(
                      height: 40,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(color: vermillon, borderRadius: BorderRadius.circular(10)),
                      child: Text(
                        'Appeler le 15',
                        style: mono_(12, couleur: nuit, poids: FontWeight.w700),
                      ),
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: toucher(
                    () => ouvrirLien('https://centres-antipoison.net/'),
                    Container(
                      height: 40,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(10),
                        border: Border.all(color: vermillon),
                      ),
                      child: Text(
                        'Centre antipoison',
                        style: mono_(12, couleur: vermillon, poids: FontWeight.w700),
                      ),
                    ),
                  ),
                ),
              ],
            ),
          ],
        ],
      ),
    );
    Widget cas(String titre, String valeur) => Expanded(
      child: Container(
        padding: const EdgeInsets.fromLTRB(11, 9, 11, 10),
        decoration: BoxDecoration(
          color: panneau2,
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: ligne),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(titre.toUpperCase(), style: mono_(11, couleur: gris, espacement: .1)),
            const SizedBox(height: 3),
            Text(valeur, maxLines: 2, overflow: TextOverflow.ellipsis, style: mono_(13)),
          ],
        ),
      ),
    );
    final sporee = '${sp.j['sporee'] ?? ''}';
    final hiver = ((sp.j['hiver'] as List?) ?? const []).cast<String>();
    final enHiver = c.d.cle == 'hiver';
    final floraison = ((sp.j['floraison'] as List?) ?? const []).cast<int>();
    Widget critere(String x, Color coul) => Padding(
      padding: const EdgeInsets.only(bottom: 6),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text('✓', style: mono_(13, couleur: coul, poids: FontWeight.w700, hauteur: 1.4)),
          const SizedBox(width: 10),
          Expanded(child: Text(x, style: mono_(12.5, hauteur: 1.45))),
        ],
      ),
    );
    // encadré « En hiver » aux couleurs de la palette d'hiver
    Widget encadreHiver() {
      final h = app.saisons?.paletteHiver;
      final coul = h?.accent2 ?? menthe;
      return Container(
        margin: const EdgeInsets.only(top: 14),
        padding: const EdgeInsets.fromLTRB(14, 10, 14, 6),
        decoration: BoxDecoration(
          color: (h?.fond ?? panneau2).withAlpha(palette.clair ? 0xFF : 0x26),
          borderRadius: BorderRadius.circular(14),
          border: Border.all(color: coul.withAlpha(0x55)),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                CustomPaint(size: const Size(14, 14), painter: IconeSaison('hiver', coul)),
                const SizedBox(width: 6),
                Text('EN HIVER', style: mono_(11, couleur: coul, poids: FontWeight.w600, espacement: .14)),
              ],
            ),
            const SizedBox(height: 8),
            for (final x in hiver) critere(x, coul),
          ],
        ),
      );
    }

    final corps = <Widget>[
      Align(alignment: Alignment.centerLeft, child: EtiquetteStatut(sp, taille: 12)),
      const SizedBox(height: 8),
      Text(sp.nom, style: serif_(31, italique: false, hauteur: 1.05)),
      const SizedBox(height: 4),
      Text('${sp.latin} · N° ${(nd.iF + 1).toString().padLeft(3, '0')}', style: mono_(11, couleur: gris)),
      if (autres.isNotEmpty)
        Padding(
          padding: const EdgeInsets.only(top: 2),
          child: Text('Aussi : ${autres.join(', ')}', style: mono_(11, couleur: gris2)),
        ),
      if (g.where((e) => e.$1.isNotEmpty).length > 1)
        Padding(
          padding: const EdgeInsets.only(top: 12),
          child: Row(
            children: [
              for (var i = 0; i < g.length; i++)
                if (g[i].$1.isNotEmpty) ...[
                  if (i > 0) const SizedBox(width: 8),
                  Expanded(
                    child: toucher(
                      () {
                        _aller(i);
                        if (_defil.hasClients && _defil.offset > 0) _defil.animateTo(0, duration: const Duration(milliseconds: 320), curve: Curves.easeOutCubic);
                      },
                      AnimatedContainer(
                        duration: const Duration(milliseconds: 220),
                        height: 64,
                        clipBehavior: Clip.antiAlias,
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(10),
                          border: Border.all(color: i == page ? menthe : ligne, width: i == page ? 2.5 : 1),
                        ),
                        child: Stack(
                          fit: StackFit.expand,
                          children: [
                            PhotoOuSchema(d, sp, cache: 200, photo: g[i].$1),
                            Positioned(
                              left: 5,
                              bottom: 3,
                              child: Text(
                                g[i].$2,
                                style: mono_(9.5, couleur: Colors.white, poids: FontWeight.w700).copyWith(shadows: const [Shadow(color: Color(0xCC000000), blurRadius: 3)]),
                              ),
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
      if (sp.secondaire)
        Padding(
          padding: const EdgeInsets.only(top: 8),
          child: Align(
            alignment: Alignment.centerLeft,
            child: CustomPaint(
              painter: _CadrePointille(gris),
              child: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 2),
                child: Text('Espèce secondaire (hors du cercle principal)', style: mono_(10, couleur: gris)),
              ),
            ),
          ),
        ),
      if (sp.j['toxicite'] != null && sp.j['toxicite'] != '')
        sp.statutId == 'mortel'
            ? alerte(
                'TOXICITÉ',
                sp.j['toxicite'],
                const Color(0x99FF5A3C),
                const Color(0x1AFF5A3C),
                texteDanger,
                titreCoul: vermillon,
                urgence: true,
                icone: 'mortel',
              )
            : sp.statutId == 'toxique'
            ? alerte(
                'TOXICITÉ',
                sp.j['toxicite'],
                const Color(0x99FF9F1C),
                const Color(0x14FF9F1C),
                palette.clair ? const Color(0xFF6E4300) : const Color(0xFFFFD9A6),
                titreCoul: palette.clair ? const Color(0xFFB86A00) : const Color(0xFFFF9F1C),
                urgence: true,
                icone: 'toxique',
              )
            : alerte('TOXICITÉ', sp.j['toxicite'], ligne2, Colors.transparent, gris3),
      if (sp.precaution)
        alerte(
          'PRÉCAUTION',
          '${sp.j['precaution']}',
          ambre.withAlpha(0x99),
          ambre.withAlpha(0x12),
          palette.clair ? texte : const Color(0xFFFFE2B3),
          titreCoul: ambre,
          icone: 'precaution',
        ),
      if (app.casFiche != null) ...[
        const SizedBox(height: 14),
        for (var i = 0; i < app.casFiche!.length; i += 2) ...[
          if (i > 0) const SizedBox(height: 8),
          Row(
            children: [
              for (final (k, (titre, champ)) in app.casFiche!.skip(i).take(2).indexed) ...[
                if (k > 0) const SizedBox(width: 8),
                cas(titre, '${sp.j[champ] ?? '—'}'),
              ],
            ],
          ),
        ],
      ] else if ((mois != null && mois.isNotEmpty) || sporee.isNotEmpty) ...[
        const SizedBox(height: 14),
        Row(
          children: [
            if (mois != null && mois.isNotEmpty) cas('saison', moisLisibles(mois)),
            if ((mois != null && mois.isNotEmpty) && sporee.isNotEmpty) const SizedBox(width: 8),
            if (sporee.isNotEmpty) cas('sporée', sporee),
          ],
        ),
      ],
      if (enHiver && hiver.isNotEmpty) encadreHiver(),
      rubrique(hiver.isNotEmpty ? 'CRITÈRES CLÉS · AVEC FEUILLES' : 'CRITÈRES CLÉS'),
      for (final x in sp.criteres) critere(x, menthe),
      if (!enHiver && hiver.isNotEmpty) encadreHiver(),
      if (mois != null && mois.isNotEmpty) ...[
        rubrique(floraison.isNotEmpty ? 'FLEURS ET FRUITS' : 'SAISON · ${moisLisibles(mois).toUpperCase()}', haut: 12),
        Row(
          children: [
            for (var i = 1; i <= 12; i++)
              Expanded(
                child: Container(
                  height: 16,
                  margin: const EdgeInsets.symmetric(horizontal: 1.5),
                  decoration: BoxDecoration(
                    color: floraison.isNotEmpty
                        ? (mois.contains(i) ? menthe.withValues(alpha: .8) : floraison.contains(i) ? _rose.withValues(alpha: .65) : eteint3)
                        : (mois.contains(i) ? st.couleur.withValues(alpha: .85) : eteint3),
                    borderRadius: BorderRadius.circular(4),
                    border: c.filtres.mois == i ? Border.all(color: texte) : null,
                  ),
                ),
              ),
          ],
        ),
        const SizedBox(height: 2),
        Row(
          children: [
            for (final l in 'JFMAMJJASOND'.split(''))
              Expanded(
                child: Text(
                  l,
                  textAlign: TextAlign.center,
                  style: mono_(11, couleur: gris2),
                ),
              ),
          ],
        ),
        if (floraison.isNotEmpty)
          Padding(
            padding: const EdgeInsets.only(top: 6),
            child: Row(
              children: [
                for (final (lib, coul) in [('floraison', _rose.withValues(alpha: .65)), ('fruits', menthe.withValues(alpha: .8))]) ...[
                  Container(width: 10, height: 10, decoration: BoxDecoration(color: coul, borderRadius: BorderRadius.circular(2))),
                  const SizedBox(width: 5),
                  Text(lib, style: mono_(11, couleur: gris)),
                  const SizedBox(width: 14),
                ],
              ],
            ),
          ),
      ],
      if (sp.j['usages'] != null) ...[rubrique(app.rubriqueUsages), Text('${sp.j['usages']}', style: mono_(12.5, hauteur: 1.5))],
      const SizedBox(height: 12),
      for (final (dt, dd) in [('habitat', sp.j['habitat']), ('saison', sp.j['saison'])])
        if (dd != null && '$dd'.isNotEmpty && !(app.casFiche?.any((x) => x.$2 == dt) ?? false)) Padding(
          padding: const EdgeInsets.only(bottom: 6),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              SizedBox(
                width: 76,
                child: Text(dt, style: mono_(12, couleur: gris)),
              ),
              const SizedBox(width: 10),
              Expanded(child: Text('${dd ?? ''}', style: mono_(12))),
            ],
          ),
        ),
      if (conf.isNotEmpty) ...[
        rubrique('CONFUSIONS · TOUCHER POUR COMPARER', couleur: texteAlerte),
        SizedBox(
          height: 132,
          child: ListView.separated(
            scrollDirection: Axis.horizontal,
            itemCount: conf.length,
            separatorBuilder: (_, _) => const SizedBox(width: 8),
            itemBuilder: (_, i) {
              final o = conf[i];
              return toucher(
                () => widget.comparer(sp, o),
                SizedBox(
                  width: 118,
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Container(
                        height: 80,
                        clipBehavior: Clip.antiAlias,
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(10),
                          border: Border.all(color: o.statut.couleur, width: 1.5),
                          color: panneau3,
                        ),
                        child: PhotoOuSchema(d, o, cache: 240),
                      ),
                      const SizedBox(height: 5),
                      Text(o.nom, maxLines: 1, overflow: TextOverflow.ellipsis, style: serif_(13, hauteur: 1.1)),
                      const SizedBox(height: 3),
                      EtiquetteStatut(o, taille: 9),
                    ],
                  ),
                ),
              );
            },
          ),
        ),
        for (final o in conf.where((o) => dist[o.id] != null))
          Padding(
            padding: const EdgeInsets.only(top: 6),
            child: Text.rich(
              TextSpan(
                style: mono_(11, couleur: gris3, hauteur: 1.5),
                children: [
                  TextSpan(text: o.nom, style: serif_(12.6)),
                  TextSpan(text: ' — ${dist[o.id]}'),
                ],
              ),
            ),
          ),
      ],
      rubrique('CHEMIN DANS LA CLÉ'),
      for (var i = 0; i < chemin.length - 1; i++)
        Padding(
          padding: const EdgeInsets.only(bottom: 4, left: 4),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              SizedBox(
                width: 18,
                child: Text('${i + 1}.', style: mono_(11.5, couleur: gris)),
              ),
              Expanded(
                child: Text.rich(
                  TextSpan(
                    style: mono_(11.5),
                    children: [
                      WidgetSpan(
                        child: toucher(
                          () => widget.allerQuestion(chemin[i]),
                          Text(
                            chemin[i].question,
                            style: mono_(11.5, couleur: menthe).copyWith(decoration: TextDecoration.underline, decorationColor: menthe),
                          ),
                        ),
                      ),
                      TextSpan(text: ' → ${chemin[i + 1].reponse}'),
                    ],
                  ),
                ),
              ),
            ],
          ),
        ),
      rubrique('SOURCES'),
      for (final s in ((sp.j['sources'] as List?) ?? const []).cast<Map>())
        Padding(
          padding: const EdgeInsets.only(bottom: 4, left: 4),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text('•  ', style: mono_(11)),
              Expanded(
                child: s['url'] != null
                    ? toucher(
                        () => ouvrirLien(s['url']),
                        Text(
                          '${s['titre']}',
                          style: mono_(11, couleur: menthe).copyWith(decoration: TextDecoration.underline, decorationColor: menthe),
                        ),
                      )
                    : Text('${s['titre']}', style: mono_(11)),
              ),
            ],
          ),
        ),
      if (ph != null)
        Padding(
          padding: const EdgeInsets.only(top: 12),
          child: toucher(
            () => ouvrirLien(ph['url']),
            Text('Photo : ${ph['auteur']} — ${ph['licence']}, via ${sourcePhoto(ph)} (${ph['fichier']})', style: mono_(10, couleur: gris2)),
          ),
        ),
      Padding(
        padding: const EdgeInsets.only(top: 14),
        child: Text(
          app.piedFiche,
          style: mono_(10.5, couleur: vermillon, poids: FontWeight.w600),
        ),
      ),
    ];

    final trouve = c.carnet.trouve(sp.id), mange = c.carnet.mange(sp.id);
    Widget bas(String t, Color coul, bool presse, VoidCallback f, {Widget? ico, Key? cle}) => Expanded(
      child: toucher(
        f,
        Container(
          key: cle,
          height: 46,
          alignment: Alignment.center,
          decoration: BoxDecoration(
            color: presse ? coul : panneau2,
            borderRadius: BorderRadius.circular(12),
            border: Border.all(color: presse ? coul : coul.withValues(alpha: .6)),
          ),
          child: Row(
            mainAxisSize: MainAxisSize.min,
            children: [
              if (ico != null) ...[ico, const SizedBox(width: 7)],
              Text(
                t,
                style: mono_(13, couleur: presse ? nuit : coul, poids: FontWeight.w600, espacement: .04),
              ),
            ],
          ),
        ),
      ),
    );
    return Material(
      color: panneau,
      child: Stack(
        children: [
          SingleChildScrollView(
            controller: _defil,
            child: Stack(
              clipBehavior: Clip.none,
              children: [
                Positioned(
                  left: 0,
                  right: 0,
                  top: 0,
                  child: SizedBox(
                    height: hautHero,
                    child: Stack(
                      fit: StackFit.expand,
                      children: [
                        ClipRect(
                          child: AnimatedBuilder(
                            animation: _defil,
                            builder: (_, enfant) =>
                                Transform.translate(offset: Offset(0, _defil.hasClients ? math.max(0.0, _defil.offset) * .45 : 0), child: enfant),
                            child: PageView.builder(
                              controller: _pages,
                              itemCount: g.length,
                              onPageChanged: (i) => setState(() {
                                _page = i;
                                _schemaChoisi = g[i].$1.isEmpty;
                              }),
                              itemBuilder: (_, i) => GestureDetector(
                                onTap: () => widget.agrandir(sp, g[i].$1.isEmpty ? 'schema' : g[i].$1),
                                child: g[i].$1.isNotEmpty
                                    ? PhotoOuSchema(d, sp, hd: true, cache: 900, photo: g[i].$1)
                                    : Padding(padding: const EdgeInsets.all(8), child: SchemaEspece(sp.id)),
                              ),
                            ),
                          ),
                        ),
                        IgnorePointer(child: DecoratedBox(
                          decoration: BoxDecoration(
                            gradient: LinearGradient(
                              begin: Alignment.topCenter,
                              end: Alignment.bottomCenter,
                              stops: [0, .3, .55, 1],
                              colors: [nuit.withAlpha(0x8C), nuit.withAlpha(0x00), nuit.withAlpha(0x00), panneau],
                            ),
                          ),
                        )),
                        if (m != 'schema' && ph != null)
                          Positioned(
                            right: 12,
                            bottom: 24,
                            child: SizedBox(
                              width: MediaQuery.sizeOf(context).width * .7,
                              child: Text(
                                '© ${ph['auteur']} · ${ph['licence']}',
                                textAlign: TextAlign.right,
                                style: mono_(10, couleur: texte.withAlpha(0xB3)),
                              ),
                            ),
                          ),
                        Positioned(
                          left: 14,
                          right: 14,
                          top: math.max(14, mq.padding.top),
                          child: Row(
                            children: [
                              BoutonRetour(widget.fermer),
                              const SizedBox(width: 8),
                              if (g.length > 1)
                                Expanded(
                                  child: Align(
                                    alignment: Alignment.centerRight,
                                    child: SingleChildScrollView(
                                      scrollDirection: Axis.horizontal,
                                      child: Container(
                                        padding: const EdgeInsets.all(3),
                                        decoration: BoxDecoration(color: nuit.withAlpha(0xB3), borderRadius: BorderRadius.circular(20)),
                                        child: Row(
                                          children: [
                                            for (var i = 0; i < g.length; i++)
                                              _boutonHaut(g[i].$2, () => _aller(i), presse: i == page, segment: true, serre: g.length > 3),
                                          ],
                                        ),
                                      ),
                                    ),
                                  ),
                                )
                              else
                                const Spacer(),
                              const SizedBox(width: 8),
                              _boutonHaut('⤢', () => widget.agrandir(sp, m), rond: true),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
                Padding(
                  padding: EdgeInsets.fromLTRB(18, hautHero - 18, 18, 32 + 46 + 24 + mq.padding.bottom),
                  child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: corps),
                ),
              ],
            ),
          ),
          // en-tête collant : apparaît quand la photo est passée
          Positioned(
            left: 0,
            right: 0,
            top: 0,
            child: IgnorePointer(
              ignoring: !_compact,
              child: AnimatedSlide(
                offset: _compact ? Offset.zero : const Offset(0, -1),
                duration: Duration(milliseconds: c.reduit ? 0 : 220),
                curve: Curves.easeOutCubic,
                child: Container(
                  padding: EdgeInsets.fromLTRB(12, 8 + mq.padding.top, 14, 8),
                  decoration: BoxDecoration(
                    color: nuit.withAlpha(0xF5),
                    border: Border(bottom: BorderSide(color: ligne)),
                  ),
                  child: Row(
                    children: [
                      BoutonRetour(widget.fermer),
                      const SizedBox(width: 12),
                      Expanded(
                        child: Text(sp.nom, maxLines: 1, overflow: TextOverflow.ellipsis, style: serif_(18, italique: false)),
                      ),
                      const SizedBox(width: 8),
                      EtiquetteStatut(sp, taille: 10),
                    ],
                  ),
                ),
              ),
            ),
          ),
          Positioned(
            left: 0,
            right: 0,
            bottom: 0,
            child: Container(
              padding: EdgeInsets.fromLTRB(18, 12, 18, 12 + mq.padding.bottom),
              decoration: BoxDecoration(
                color: nuit,
                border: Border(top: BorderSide(color: ligne)),
              ),
              child: Row(
                children: [
                  bas(trouve ? '★ Trouvé' : '☆ Trouvé !', ambre, trouve, () => widget.carnet('trouve', sp, _rect(widget.cleTrouve)), cle: widget.cleTrouve),
                  if (app.mangeTous || sp.statutId == 'comestible') ...[
                    const SizedBox(width: 8),
                    bas(
                      mange ? '${app.mange} ✓' : '${app.mange} !',
                      comestible,
                      mange,
                      () => widget.carnet('mange', sp, _rect(widget.cleMange)),
                      ico: IconeCouverts(16, mange ? nuit : comestible),
                      cle: widget.cleMange,
                    ),
                  ],
                  const SizedBox(width: 8),
                  toucher(
                    widget.fermer,
                    Container(
                      width: 46,
                      height: 46,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(
                        shape: BoxShape.circle,
                        color: panneau2,
                        border: Border.all(color: ligne2),
                      ),
                      child: Text('✕', style: mono_(12, couleur: menthe)),
                    ),
                    label: 'Fermer la fiche',
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _boutonHaut(String t, VoidCallback f, {bool presse = false, bool rond = false, bool segment = false, bool serre = false}) => toucher(
    f,
    Container(
      height: segment ? 34 : 40,
      width: rond ? 40 : null,
      padding: EdgeInsets.symmetric(horizontal: rond ? 0 : (serre ? 10 : 14)),
      alignment: Alignment.center,
      decoration: BoxDecoration(
        color: presse ? texte : (segment ? null : nuit.withAlpha(0xB3)),
        borderRadius: BorderRadius.circular(20),
        border: segment ? null : Border.all(color: texte.withAlpha(0x4D)),
      ),
      child: Text(
        t,
        style: mono_(rond ? 15 : (serre ? 11 : 12), couleur: presse ? nuit : texte, poids: FontWeight.w600),
      ),
    ),
  );
}

class _CadrePointille extends CustomPainter {
  final Color c;
  _CadrePointille(this.c);
  @override
  void paint(Canvas canvas, Size size) => canvas.drawPath(
    _pointilles(Path()..addRect(Offset.zero & size), const [3, 2]),
    Paint()
      ..style = PaintingStyle.stroke
      ..color = c,
  );
  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

// ======================= Aide « Comment regarder ? » =======================

class ExempleAide {
  final Noeud enfant;
  final Espece sp;
  final String? sch, pos;
  final double? t;
  final bool sansPhoto;
  ExempleAide(this.enfant, this.sp, this.sch, this.pos, this.t, this.sansPhoto);
}

List<ExempleAide> exemplesAide(Donnees d, Noeud nd) {
  final spec = (d.aide[nd.id] as Map?) ?? const {};
  Espece representant(Noeud n) {
    final fs = <Espece>[];
    void m(Noeud x) => x.sp != null ? fs.add(x.sp!) : x.enfants.forEach(m);
    m(n);
    bool avec(Espece s) => d.photos.containsKey(s.id);
    return fs.where((s) => !s.secondaire && avec(s)).firstOrNull ?? fs.where(avec).firstOrNull ?? fs.first;
  }

  return [
    for (final (i, c) in nd.enfants.indexed)
      () {
        final x = spec['$i'] as Map?;
        final sp = x != null && d.esp[x['p']] != null ? d.esp[x['p']]! : representant(c);
        final t = x?['t'] is String ? double.tryParse((x!['t'] as String).replaceAll('%', '')) : null;
        return ExempleAide(c, sp, x?['s'] as String?, x?['pos'] as String?, t, x != null && x.containsKey('p') && x['p'] == null);
      }(),
  ];
}

/// Schéma « ce qu'il faut repérer » d'une réponse (ou le schéma de l'espèce d'exemple).
Widget schemaAide(ExempleAide e) => e.sch != null
    ? ressources.svg('schemas/aide-${e.sch}.svg', fit: BoxFit.contain)
    : ressources.svg('schemas/${e.sp.id}.svg', fit: BoxFit.contain, alignment: Alignment.centerLeft);

/// Alignement Flutter d'une « object-position » CSS en pourcentages (« 80% 45% »).
Alignment alignementCss(String? pos) {
  if (pos == null) return Alignment.center;
  final p = pos.split(' ').map((v) => double.tryParse(v.replaceAll('%', '')) ?? 50).toList();
  return Alignment(p[0] / 50 - 1, (p.length > 1 ? p[1] : 50) / 50 - 1);
}

class AideQuestion extends StatelessWidget {
  final Donnees d;
  final Noeud nd;
  final VoidCallback fermer;
  final void Function(Noeud n) aller;
  final void Function(int i) agrandir;
  const AideQuestion({super.key, required this.d, required this.nd, required this.fermer, required this.aller, required this.agrandir});

  @override
  Widget build(BuildContext context) {
    final ex = exemplesAide(d, nd);
    final court = ex.every((e) => (e.enfant.reponse ?? '').length < 60) && ex.length > 1;
    final mq = MediaQuery.of(context);
    Widget cas(int i, ExempleAide e) {
      final avecPhoto = !e.sansPhoto && d.photos.containsKey(e.sp.id);
      final num = (e.enfant.parent?.enfants.indexOf(e.enfant) ?? i) + 1;
      return Container(
        clipBehavior: Clip.antiAlias,
        decoration: BoxDecoration(
          color: panneau2,
          borderRadius: BorderRadius.circular(14),
          border: Border.all(color: ligne),
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            SizedBox(
              height: 86,
              child: Stack(
                fit: StackFit.expand,
                children: [
                  Row(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      Expanded(
                        child: Container(color: creux, padding: const EdgeInsets.all(6), child: schemaAide(e)),
                      ),
                      if (avecPhoto)
                        Expanded(
                          child: toucher(
                            () => agrandir(i),
                            ClipRect(
                              child: Transform.scale(
                                scale: e.t != null ? e.t! / 100 / 1.6 : 1,
                                alignment: alignementCss(e.pos),
                                child: Image(image: SourcesPhotos.image(e.sp.id), fit: BoxFit.cover, alignment: alignementCss(e.pos)),
                              ),
                            ),
                            label: 'Agrandir la photo',
                          ),
                        ),
                    ],
                  ),
                  Positioned(
                    left: 8,
                    top: 8,
                    child: Container(
                      width: 24,
                      height: 24,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(color: menthe, shape: BoxShape.circle),
                      child: Text(
                        '$num',
                        style: mono_(12, couleur: nuit, poids: FontWeight.w700),
                      ),
                    ),
                  ),
                  if (avecPhoto)
                    Positioned(
                      right: 6,
                      bottom: 6,
                      child: IgnorePointer(
                        child: Container(
                          width: 22,
                          height: 22,
                          alignment: Alignment.center,
                          decoration: BoxDecoration(color: nuit.withAlpha(0xCC), shape: BoxShape.circle),
                          child: Text('⤢', style: mono_(11, couleur: texte)),
                        ),
                      ),
                    ),
                ],
              ),
            ),
            Padding(
              padding: const EdgeInsets.fromLTRB(11, 9, 11, 11),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(e.enfant.court ?? '', maxLines: 2, overflow: TextOverflow.ellipsis, style: serif_(15, italique: false, hauteur: 1.15)),
                  if (e.enfant.court != e.enfant.reponse)
                    Padding(
                      padding: const EdgeInsets.only(top: 3),
                      child: Text(
                        e.enfant.reponse ?? '',
                        maxLines: court ? 2 : 4,
                        overflow: TextOverflow.ellipsis,
                        style: mono_(11, couleur: gris3, hauteur: 1.4),
                      ),
                    ),
                  Padding(
                    padding: const EdgeInsets.only(top: 4),
                    child: Text(
                      '${e.enfant.nF} espèce${e.enfant.nF > 1 ? 's' : ''} · ex. ${e.sp.nom}',
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      style: mono_(11, couleur: gris),
                    ),
                  ),
                  Padding(
                    padding: const EdgeInsets.only(top: 8),
                    child: toucher(
                      () => aller(e.enfant),
                      Text(
                        'Voir cette branche →',
                        style: mono_(12, couleur: menthe, poids: FontWeight.w600),
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
      );
    }

    final lignes = <Widget>[];
    if (court) {
      for (var i = 0; i < ex.length; i += 2) {
        lignes.add(
          IntrinsicHeight(
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Expanded(
                  child: Apparition(delai: 60 * i, child: cas(i, ex[i])),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: i + 1 < ex.length ? Apparition(delai: 60 * (i + 1), child: cas(i + 1, ex[i + 1])) : const SizedBox(),
                ),
              ],
            ),
          ),
        );
        lignes.add(const SizedBox(height: 10));
      }
    } else {
      for (var i = 0; i < ex.length; i++) {
        lignes.add(Apparition(delai: 60 * i, child: cas(i, ex[i])));
        lignes.add(const SizedBox(height: 10));
      }
    }
    return Positioned.fill(
      child: Stack(
        children: [
          Positioned.fill(
            child: GestureDetector(
              onTap: fermer,
              child: Container(color: const Color(0x99050806)),
            ),
          ),
          Positioned(
            left: 0,
            right: 0,
            bottom: 0,
            top: 84,
            child: FeuilleGlissante(
              fermer: fermer,
              child: Material(
                color: panneau,
                clipBehavior: Clip.antiAlias,
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.vertical(top: Radius.circular(22)),
                  side: BorderSide(color: ligne2),
                ),
                child: ListView(
                  padding: EdgeInsets.only(bottom: 20 + mq.padding.bottom),
                  children: [
                    Center(
                      child: Container(
                        margin: const EdgeInsets.only(top: 10),
                        width: 40,
                        height: 4,
                        decoration: BoxDecoration(color: gris2, borderRadius: BorderRadius.circular(2)),
                      ),
                    ),
                    Padding(
                      padding: const EdgeInsets.fromLTRB(18, 16, 18, 10),
                      child: Row(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Container(
                            width: 30,
                            height: 30,
                            alignment: Alignment.center,
                            decoration: BoxDecoration(shape: BoxShape.circle, color: menthe),
                            child: Text(
                              '?',
                              style: mono_(15, couleur: nuit, poids: FontWeight.w700),
                            ),
                          ),
                          const SizedBox(width: 10),
                          Expanded(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Text(
                                  'COMMENT REGARDER${nd.groupe != null ? ' · ${nd.groupe!.toUpperCase()}' : ''}',
                                  style: mono_(11, couleur: menthe, poids: FontWeight.w500, espacement: .12),
                                ),
                                const SizedBox(height: 2),
                                Text(nd.question, style: serif_(21.8, hauteur: 1.05)),
                              ],
                            ),
                          ),
                          const SizedBox(width: 10),
                          carreFermer(fermer),
                        ],
                      ),
                    ),
                    Padding(
                      padding: const EdgeInsets.fromLTRB(18, 0, 18, 14),
                      child: Text(
                        (nd.q?['aide'] as String?) ?? app.aideQuestion,
                        style: mono_(11.5, couleur: gris3, hauteur: 1.55),
                      ),
                    ),
                    Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 12),
                      child: Column(children: lignes),
                    ),
                    Padding(
                      padding: const EdgeInsets.fromLTRB(18, 14, 18, 0),
                      child: Row(
                        children: [
                          Container(
                            width: 22,
                            height: 22,
                            alignment: Alignment.center,
                            decoration: BoxDecoration(
                              shape: BoxShape.circle,
                              border: Border.all(color: menthe),
                            ),
                            child: Text('⤢', style: mono_(11, couleur: menthe)),
                          ),
                          const SizedBox(width: 10),
                          Expanded(
                            child: Text(
                              'Toucher une photo pour l\'agrandir. Schéma = ce qu\'il faut repérer ; photo = à quoi ça ressemble en vrai.',
                              style: mono_(10.5, couleur: gris3, hauteur: 1.5),
                            ),
                          ),
                        ],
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
}

// ======================= Visionneuse =======================

/// Photo en grand d'une espèce, comparaison avec un sosie, ou exemples de l'aide.
class Visionneuse extends StatefulWidget {
  final Donnees d;
  final Espece? sp;
  final String mode; // photo de la galerie (id), 'photo' (la première), 'hiver' ou 'schema'
  final Espece? comp; // sosie comparé
  final Noeud? aide; // exemples de l'aide d'une question
  final int indice;
  const Visionneuse({super.key, required this.d, this.sp, this.mode = 'photo', this.comp, this.aide, this.indice = 0});

  static Future<void> ouvrir(BuildContext ctx, Visionneuse v) => Navigator.of(ctx).push(
    PageRouteBuilder(
      opaque: false,
      barrierColor: fondVisionneuse,
      pageBuilder: (_, _, _) => v,
      transitionsBuilder: (_, a, _, enfant) => FadeTransition(opacity: a, child: enfant),
    ),
  );

  @override
  State<Visionneuse> createState() => _VisionneuseState();
}

class _VisionneuseState extends State<Visionneuse> {
  static bool _astuceVue = false; // « Pincer pour zoomer » : montré une fois par lancement
  late final bool _astuce = !_astuceVue;
  late String mode = _depart();
  late Espece? comp = widget.comp;
  PageController? _pages;
  bool _zoome = false;

  /// Page de départ de la galerie : le mode demandé ramené à une photo de la galerie (ou au schéma).
  String _depart() {
    final sp = widget.sp;
    if (sp == null || widget.comp != null) return widget.mode;
    final g = d.galerie(sp);
    final m = widget.mode == 'hiver' ? Donnees.photoHiver(sp.id) : widget.mode;
    if (m == 'schema') return 'schema';
    return g.any((e) => e.$1 == m && m.isNotEmpty) ? m : (g.first.$1.isEmpty ? 'schema' : g.first.$1);
  }

  void _zoomBouge() {
    final z = _zoom.value.getMaxScaleOnAxis() > 1.01;
    if (z != _zoome) setState(() => _zoome = z);
  }

  @override
  void initState() {
    super.initState();
    _zoom.addListener(_zoomBouge);
  }
  late int indice = widget.indice;
  final _zoom = TransformationController();
  List<(String, String)> _galerie = const [];

  Donnees get d => widget.d;

  List<Espece> _sosies(Espece sp) =>
      sp.confusions.map((x) => d.esp[x]).whereType<Espece>().toList()
        ..sort((a, b) => ordreStatuts.indexOf(a.statutId).compareTo(ordreStatuts.indexOf(b.statutId)));

  Widget _image(Espece sp, String m, {BoxFit fit = BoxFit.contain}) {
    if (m == 'hiver' && d.photos.containsKey(Donnees.photoHiver(sp.id))) {
      return PhotoOuSchema(d, sp, hd: true, fit: fit, cache: 1400, photo: Donnees.photoHiver(sp.id));
    }
    if (m == 'photo' && d.photos.containsKey(d.photoId(sp.id))) return PhotoOuSchema(d, sp, hd: true, fit: fit, cache: 1400, photo: d.photoId(sp.id));
    if (m != 'schema' && d.photos.containsKey(m)) return PhotoOuSchema(d, sp, hd: true, fit: fit, cache: 1400, photo: m);
    return Container(color: creux, child: SchemaEspece(sp.id));
  }

  @override
  void dispose() {
    _astuceVue = true;
    _zoom.dispose();
    _pages?.dispose();
    super.dispose();
  }

  /// Traits de progression (« 3 / 13 »).
  Widget _traits(int n, int i, Color coul) => Padding(
    padding: const EdgeInsets.only(top: 8),
    child: Row(
      children: [
        for (var j = 0; j < n; j++) ...[
          if (j > 0) const SizedBox(width: 4),
          Expanded(
            child: AnimatedContainer(
              duration: const Duration(milliseconds: 220),
              height: 3,
              decoration: BoxDecoration(color: j == i ? coul : eteint2, borderRadius: BorderRadius.circular(2)),
            ),
          ),
        ],
      ],
    ),
  );

  @override
  Widget build(BuildContext context) {
    final mq = MediaQuery.of(context);
    Widget titre;
    Widget contenu;
    Widget? tableau;
    String credit = '';
    Widget? nav;
    var boutonsMode = false;
    if (widget.aide != null) {
      final ex = exemplesAide(d, widget.aide!), e = ex[indice], sp = e.sp, ph = d.photos[sp.id];
      titre = Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            (widget.aide!.groupe ?? 'COMMENT REGARDER').toUpperCase(),
            style: mono_(11, couleur: menthe, poids: FontWeight.w500, espacement: .12),
          ),
          const SizedBox(height: 2),
          Text(e.enfant.reponse ?? '', style: serif_(20.2, hauteur: 1.1)),
          if (ex.length > 1) _traits(ex.length, indice, menthe),
        ],
      );
      contenu = Stack(
        children: [
          Positioned.fill(
            child: InteractiveViewer(
              transformationController: _zoom,
              maxScale: 6,
              child: Center(child: _image(sp, 'photo')),
            ),
          ),
          Positioned(
            right: 16,
            bottom: 10,
            child: Container(
              width: 110,
              height: 76,
              clipBehavior: Clip.antiAlias,
              decoration: BoxDecoration(
                color: panneau.withAlpha(0xF0),
                borderRadius: BorderRadius.circular(12),
                border: Border.all(color: ligne2),
              ),
              child: schemaAide(e),
            ),
          ),
        ],
      );
      credit = 'Exemple : ${sp.nom} (${sp.latin})${ph != null ? ' · © ${ph['auteur']} · ${ph['licence']}' : ''}';
      nav = _nav([for (final (j, x) in ex.indexed) (j == indice, x.sp, () => setState(() => indice = j))]);
    } else if (comp != null) {
      final a = widget.sp!, b = comp!, conf = _sosies(a), i = conf.indexOf(b);
      boutonsMode = true;
      _galerie = [
        ('photo', 'Photo'),
        if (d.photos.containsKey(Donnees.photoHiver(a.id))) ('hiver', 'Hiver'),
        ('', 'Schéma'),
      ];
      titre = Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text('Ne pas confondre', style: serif_(21, hauteur: 1.1)),
          if (conf.length > 1) _traits(conf.length, i, texteAlerte),
        ],
      );
      Widget fig(Espece sp) {
        final st = sp.statut, ph = d.photos[sp.id];
        return Expanded(
          child: Container(
            clipBehavior: Clip.antiAlias,
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: st.couleur.withValues(alpha: .7), width: 1.5),
            ),
            child: Stack(
              fit: StackFit.expand,
              children: [
                ZoomImage(
                  key: ValueKey('${sp.id}-$mode'),
                  child: Container(color: fondPhoto, child: _image(sp, mode)),
                ),
                Positioned(
                  left: 0,
                  right: 0,
                  bottom: 0,
                  child: IgnorePointer(
                    child: Container(
                      padding: const EdgeInsets.fromLTRB(10, 30, 10, 8),
                      decoration: BoxDecoration(
                        gradient: LinearGradient(begin: Alignment.topCenter, end: Alignment.bottomCenter, colors: [voilePhoto.withAlpha(0x00), voilePhoto.withAlpha(0xF2)]),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          EtiquetteStatut(sp, taille: 10),
                          const SizedBox(height: 4),
                          Text(sp.nom, style: serif_(17, italique: false, hauteur: 1.1)),
                          if (mode == 'photo')
                            Padding(
                              padding: const EdgeInsets.only(top: 3),
                              child: Text(
                                ph != null ? '© ${ph['auteur']} · ${ph['licence']}' : '(pas de photo : schéma)',
                                maxLines: 1,
                                overflow: TextOverflow.ellipsis,
                                style: mono_(10, couleur: gris),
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

      contenu = Stack(
        children: [
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 6),
            child: Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [fig(a), const SizedBox(width: 6), fig(b)]),
          ),
          IgnorePointer(
            child: Center(
              child: Container(
                width: 42,
                height: 42,
                alignment: Alignment.center,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: nuit,
                  border: Border.all(color: menthe),
                ),
                child: Text('vs', style: serif_(16, couleur: menthe)),
              ),
            ),
          ),
        ],
      );
      final distA = (a.j['distinguer'] as Map?)?[b.id], distB = (b.j['distinguer'] as Map?)?[a.id];
      final dist = distA ?? distB;
      if (dist != null) credit = '§$dist';
      // tableau critère par critère (ce que les deux fiches renseignent)
      String val(Espece x, String cle) => cle == 'mois' ? moisLisibles(x.j['mois'] as List?) : '${x.j[cle] ?? ''}';
      final lignesT = [
        for (final (lib, cle) in const [('sporée', 'sporee'), ('saison', 'mois'), ('habitat', 'habitat')])
          if (val(a, cle).isNotEmpty || val(b, cle).isNotEmpty) (lib, val(a, cle), val(b, cle)),
      ];
      if (lignesT.isNotEmpty) {
        tableau = Padding(
          padding: const EdgeInsets.fromLTRB(14, 10, 14, 0),
          child: Column(
            children: [
              for (final (lib, va, vb) in lignesT)
                Container(
                  padding: const EdgeInsets.symmetric(vertical: 6),
                  decoration: BoxDecoration(
                    border: Border(bottom: BorderSide(color: ligne)),
                  ),
                  child: Row(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      SizedBox(
                        width: 64,
                        child: Text(lib, style: mono_(11, couleur: gris)),
                      ),
                      for (final (v, autre) in [(va, vb), (vb, va)])
                        Expanded(
                          child: Container(
                            margin: const EdgeInsets.only(left: 6),
                            padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 3),
                            decoration: BoxDecoration(color: v != autre ? menthe.withAlpha(0x14) : null, borderRadius: BorderRadius.circular(6)),
                            child: Text(v.isEmpty ? '—' : v, maxLines: 2, overflow: TextOverflow.ellipsis, style: mono_(11.5, hauteur: 1.35)),
                          ),
                        ),
                    ],
                  ),
                ),
            ],
          ),
        );
      }
      if (conf.length > 1) {
        nav = _nav(
          [for (final o in conf) (o == b, o, () => setState(() => comp = o))],
          prec: () => setState(() => comp = conf[(i - 1 + conf.length) % conf.length]),
          suiv: () => setState(() => comp = conf[(i + 1) % conf.length]),
        );
      }
    } else {
      final sp = widget.sp!, g = d.galerie(sp), ph = d.photos[mode];
      final ig = math.max(0, g.indexWhere((e) => (e.$1.isEmpty ? 'schema' : e.$1) == mode));
      _galerie = g;
      boutonsMode = g.length > 1;
      titre = Wrap(
        crossAxisAlignment: WrapCrossAlignment.center,
        spacing: 8,
        children: [
          Text(sp.nom, style: serif_(20.2, hauteur: 1)),
          Text(sp.latin, style: mono_(10.5, couleur: gris)),
          EtiquetteStatut(sp, taille: 10),
        ],
      );
      _pages ??= PageController(initialPage: ig);
      contenu = PageView.builder(
        controller: _pages,
        itemCount: g.length,
        physics: _zoome ? const NeverScrollableScrollPhysics() : null,
        onPageChanged: (i) => setState(() {
          mode = g[i].$1.isEmpty ? 'schema' : g[i].$1;
          _zoom.value = Matrix4.identity();
        }),
        itemBuilder: (_, i) {
          final im = Center(child: _image(sp, g[i].$1.isEmpty ? 'schema' : g[i].$1));
          return i == ig ? InteractiveViewer(transformationController: _zoom, maxScale: 6, child: im) : im;
        },
      );
      credit = mode != 'schema' && ph != null
          ? '${g.length > 2 ? '${g[ig].$2} · ' : ''}Photo : ${ph['auteur']} — ${ph['licence']}, ${sourcePhoto(ph)}'
          : 'Schéma dessiné à partir des critères (non à l\'échelle).';
    }
    Widget bascule(String t, String m) => toucher(
      () {
        final i = _galerie.indexWhere((e) => (e.$1.isEmpty ? 'schema' : e.$1) == m);
        if (_pages != null && _pages!.hasClients && i >= 0) {
          _pages!.animateToPage(i, duration: const Duration(milliseconds: 320), curve: Curves.easeOutCubic);
        } else {
          setState(() => mode = m);
        }
      },
      Container(
        height: 32,
        padding: const EdgeInsets.symmetric(horizontal: 12),
        alignment: Alignment.center,
        decoration: BoxDecoration(color: mode == m ? menthe : null, borderRadius: BorderRadius.circular(16)),
        child: Text(
          t,
          style: mono_(11.5, couleur: mode == m ? nuit : gris, poids: FontWeight.w600),
        ),
      ),
    );
    return Material(
      color: Colors.transparent,
      child: Column(
        children: [
          Padding(
            padding: EdgeInsets.fromLTRB(14, math.max(12, mq.padding.top), 14, 12),
            child: Row(
              children: [
                Expanded(child: titre),
                if (boutonsMode && _galerie.length <= 3) ...[
                  Container(
                    padding: const EdgeInsets.all(3),
                    decoration: BoxDecoration(
                      color: panneau2,
                      borderRadius: BorderRadius.circular(19),
                      border: Border.all(color: ligne),
                    ),
                    child: Row(
                      children: [for (final (id, lib) in _galerie) bascule(lib, id.isEmpty ? 'schema' : id)],
                    ),
                  ),
                  const SizedBox(width: 8),
                ],
                carreFermer(() => Navigator.of(context).pop()),
              ],
            ),
          ),
          if (boutonsMode && _galerie.length > 3)
            Padding(
              padding: const EdgeInsets.only(bottom: 10),
              child: SingleChildScrollView(
                scrollDirection: Axis.horizontal,
                padding: const EdgeInsets.symmetric(horizontal: 14),
                child: Container(
                  padding: const EdgeInsets.all(3),
                  decoration: BoxDecoration(color: panneau2, borderRadius: BorderRadius.circular(19), border: Border.all(color: ligne)),
                  child: Row(children: [for (final (id, lib) in _galerie) bascule(lib, id.isEmpty ? 'schema' : id)]),
                ),
              ),
            ),
          Expanded(
            child: Padding(
              padding: EdgeInsets.symmetric(horizontal: comp != null ? 0 : 12),
              child: contenu,
            ),
          ),
          if (comp != null)
            GestureDetector(
              behavior: HitTestBehavior.opaque,
              onHorizontalDragEnd: (e) {
                final conf = _sosies(widget.sp!), i = conf.indexOf(comp!);
                final v = e.primaryVelocity ?? 0;
                if (conf.length < 2 || v.abs() < 200) return;
                setState(() => comp = conf[(i + (v < 0 ? 1 : -1) + conf.length) % conf.length]);
              },
              child: AnimatedSwitcher(
                duration: const Duration(milliseconds: 220),
                child: KeyedSubtree(key: ValueKey(comp!.id), child: tableau ?? const SizedBox()),
              ),
            )
          else
            ?tableau,
          if (credit.isNotEmpty)
            Padding(
              padding: const EdgeInsets.fromLTRB(14, 8, 14, 0),
              child: credit.startsWith('§')
                  ? Container(
                      padding: const EdgeInsets.fromLTRB(12, 9, 12, 9),
                      decoration: BoxDecoration(
                        color: menthe.withValues(alpha: .07),
                        borderRadius: BorderRadius.circular(12),
                        border: Border(left: BorderSide(color: menthe, width: 3)),
                      ),
                      child: Text.rich(
                        TextSpan(
                          style: mono_(11.5, couleur: texte, hauteur: 1.5),
                          children: [
                            const TextSpan(
                              text: 'À retenir : ',
                              style: TextStyle(fontWeight: FontWeight.w700),
                            ),
                            TextSpan(text: credit.substring(1)),
                          ],
                        ),
                      ),
                    )
                  : Text(
                      credit,
                      textAlign: TextAlign.center,
                      style: mono_(10.5, couleur: gris),
                    ),
            ),
          ?nav,
          Padding(
            padding: EdgeInsets.fromLTRB(14, 6, 14, 10 + mq.padding.bottom),
            child: _astuce
                ? Text(
                    'Pincer ou double-toucher pour zoomer',
                    textAlign: TextAlign.center,
                    style: mono_(11, couleur: gris2),
                  )
                : null,
          ),
        ],
      ),
    );
  }

  Widget _nav(List<(bool, Espece, VoidCallback)> items, {VoidCallback? prec, VoidCallback? suiv}) {
    Widget fl(String t, VoidCallback f) => toucher(
      f,
      Container(
        height: 54,
        padding: const EdgeInsets.symmetric(horizontal: 12),
        alignment: Alignment.center,
        child: Text(
          t,
          style: mono_(12, couleur: menthe, poids: FontWeight.w600),
        ),
      ),
    );
    return Padding(
      padding: const EdgeInsets.only(top: 10),
      child: SizedBox(
        height: 54,
        child: ListView(
          scrollDirection: Axis.horizontal,
          padding: const EdgeInsets.symmetric(horizontal: 12),
          children: [
            if (prec != null) fl('←', prec),
            for (final (actif, sp, f) in items)
              Padding(
                padding: const EdgeInsets.symmetric(horizontal: 4),
                child: toucher(
                  f,
                  Opacity(
                    opacity: actif ? 1 : .55,
                    child: Container(
                      width: 54,
                      height: 54,
                      clipBehavior: Clip.antiAlias,
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(10),
                        border: Border.all(color: actif ? menthe : sp.statut.couleur, width: actif ? 2 : 1),
                        color: panneau3,
                      ),
                      child: PhotoOuSchema(d, sp, cache: 160),
                    ),
                  ),
                ),
              ),
            if (suiv != null) fl('→', suiv),
          ],
        ),
      ),
    );
  }
}

/// Image que l'on agrandit en pinçant (jusqu'à ×6) et que l'on déplace au doigt ; double tape : ×2,5 ou retour.
class ZoomImage extends StatefulWidget {
  final Widget child;
  const ZoomImage({super.key, required this.child});
  @override
  State<ZoomImage> createState() => _ZoomImageState();
}

class _ZoomImageState extends State<ZoomImage> {
  final _t = TransformationController();
  Offset _tape = Offset.zero;

  @override
  void dispose() {
    _t.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => ClipRect(
    child: GestureDetector(
      onDoubleTapDown: (e) => _tape = e.localPosition,
      onDoubleTap: () {
        if (_t.value.getMaxScaleOnAxis() > 1.01) {
          _t.value = Matrix4.identity();
        } else {
          const k = 2.5;
          _t.value = Matrix4.identity()
            ..translateByDouble(-_tape.dx * (k - 1), -_tape.dy * (k - 1), 0, 1)
            ..scaleByDouble(k, k, 1, 1);
        }
      },
      child: InteractiveViewer(
        transformationController: _t,
        minScale: 1,
        maxScale: 6,
        child: SizedBox.expand(child: widget.child),
      ),
    ),
  );
}
