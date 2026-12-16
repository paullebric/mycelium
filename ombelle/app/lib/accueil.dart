// Accueil d'ombelle : l'ombelle des cinq apps sur le relief de ta collection.
import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';
import 'package:ombelle_moteur/moteur.dart';

import 'catalogue.dart';
import 'dessin_ombelle.dart';
import 'packs.dart';

TextStyle serifO(double t, {Color c = encreOmbelle, bool it = false}) =>
    TextStyle(fontFamily: 'Literata', fontSize: t, color: c, fontStyle: it ? FontStyle.italic : FontStyle.normal, height: 1.1);
TextStyle monoO(double t, {Color c = grisOmbelle, FontWeight p = FontWeight.w400, double esp = 0}) =>
    TextStyle(fontFamily: 'Plex', fontSize: t, color: c, fontWeight: p, letterSpacing: esp, height: 1.2);

class AccueilGamme extends StatelessWidget {
  final Stockage st;
  final Packs packs;
  final void Function(AppGamme) ouvrir;
  const AccueilGamme({super.key, required this.st, required this.packs, required this.ouvrir});

  Future<void> _toucher(BuildContext context, AppGamme a) async {
    switch (packs.etat[a.id]) {
      case EtatPack.installe:
        ouvrir(a);
      case EtatPack.telechargement:
        return;
      case EtatPack.indisponible:
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('${a.nom} n\'est pas disponible pour le moment. Réessaie plus tard.')));
      default:
        final ok = await demanderTelechargement(context, a);
        if (ok == true) packs.telecharger(a.id);
    }
  }

  @override
  Widget build(BuildContext context) => LayoutBuilder(
    builder: (context, cons) {
      final w = cons.maxWidth, h = cons.maxHeight;
      final k = math.min(w / 390, h / 700).clamp(.75, 1.3);
      final centre = Offset(w / 2, math.min(h * .47, 330 * k + 60));
      final rond = 40 * k;
      final pos = positionsOmbelle(centre, 126 * k);
      final trouvees = [for (final a in catalogue) a.trouvees(st)];
      final total = trouvees.fold(0, (t, n) => t + n);
      final parts = [for (final n in trouvees) total == 0 ? 0.0 : n / total];
      final derniere = _derniere();
      return Stack(
        children: [
          Positioned.fill(child: CustomPaint(painter: PeintreRelief(centre, pos, parts, total))),
          Positioned.fill(child: IgnorePointer(child: CustomPaint(painter: PeintreOmbelle(centre, pos, rond, k)))),
          for (var i = 0; i < catalogue.length; i++) ..._app(context, catalogue[i], pos[i], rond, centre, trouvees[i]),
          Positioned(
            left: 0,
            right: 0,
            top: pos[3].dy + rond + 64 * k,
            child: Column(
              children: [
                Text('$total', style: serifO(34 * k)),
                const SizedBox(height: 6),
                Text('ESPÈCES TROUVÉES SUR $especesGamme', style: monoO(11, esp: 1.6)),
                if (derniere != null) ...[const SizedBox(height: 8), Text(derniere, style: monoO(11.5))],
              ],
            ),
          ),
        ],
      );
    },
  );

  String? _derniere() {
    String? jour, texte;
    for (final a in catalogue) {
      a.trouvailles(st).forEach((id, j) {
        if (jour == null || j.compareTo(jour!) > 0) {
          jour = j;
          texte = '${a.nom} · ${_quand(j)}';
        }
      });
    }
    return texte == null ? null : 'dernière trouvaille : $texte';
  }

  static String _quand(String j) {
    final d = DateTime.tryParse(j);
    if (d == null) return j;
    final n = DateTime.now(), aujourdhui = DateTime(n.year, n.month, n.day);
    final ecart = aujourdhui.difference(DateTime(d.year, d.month, d.day)).inDays;
    if (ecart <= 0) return 'aujourd\'hui';
    if (ecart == 1) return 'hier';
    if (ecart < 7) return 'il y a $ecart jours';
    return '${d.day}/${d.month}/${d.year}';
  }

  List<Widget> _app(BuildContext context, AppGamme a, Offset p, double r, Offset centre, int n) {
    final etat = packs.etat[a.id] ?? EtatPack.absent;
    final pret = etat == EtatPack.installe;
    final ang = math.atan2(centre.dy - p.dy, centre.dx - p.dx);
    final haut = p.dy < centre.dy - 20;
    final sous = switch (etat) {
      EtatPack.installe => '$n / ${a.especes}',
      EtatPack.telechargement => 'téléchargement… ${((packs.progres[a.id] ?? 0) * 100).round()} %',
      EtatPack.indisponible => 'indisponible',
      EtatPack.absent => 'à télécharger · ${a.mo} Mo',
    };
    return [
      Positioned(
        left: p.dx - r - 6,
        top: p.dy - r - 6,
        width: 2 * r + 12,
        height: 2 * r + 12,
        child: Semantics(
          button: true,
          label: pret ? 'Ouvrir ${a.nom}' : 'Télécharger ${a.nom}',
          child: GestureDetector(
            onTap: () => _toucher(context, a),
            child: Stack(
              alignment: Alignment.center,
              children: [
                Container(
                  width: 2 * r,
                  height: 2 * r,
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    color: fondOmbelle,
                    boxShadow: [BoxShadow(color: const Color(0xFF3A2F22).withValues(alpha: .35), blurRadius: 6, offset: const Offset(0, 2))],
                  ),
                  child: ClipOval(
                    child: Opacity(
                      opacity: pret ? 1 : .45,
                      child: Transform.scale(scale: 1.08, child: Image.asset(a.logo, fit: BoxFit.cover)),
                    ),
                  ),
                ),
                if (pret && n > 0) Positioned.fill(child: CustomPaint(painter: PeintreProgres(n / a.especes, a.couleur, ang + .9))),
                if (etat == EtatPack.absent)
                  Container(
                    width: 30,
                    height: 30,
                    decoration: BoxDecoration(color: encreOmbelle.withValues(alpha: .85), shape: BoxShape.circle),
                    child: const Icon(Icons.download_rounded, color: Colors.white, size: 18),
                  ),
                if (etat == EtatPack.telechargement)
                  SizedBox(
                    width: 2 * r - 10,
                    height: 2 * r - 10,
                    child: CircularProgressIndicator(value: packs.progres[a.id], strokeWidth: 4, color: a.couleur, backgroundColor: Colors.white.withValues(alpha: .6)),
                  ),
              ],
            ),
          ),
        ),
      ),
      Positioned(
        left: p.dx - 90,
        width: 180,
        top: haut ? p.dy - r - 46 : p.dy + r + 12,
        child: IgnorePointer(
          child: Column(
            children: [
              Text.rich(TextSpan(text: a.nom, style: serifO(17), children: [TextSpan(text: '.', style: serifO(17, c: a.couleur))])),
              const SizedBox(height: 3),
              Text(sous, style: monoO(10.5)),
            ],
          ),
        ),
      ),
    ];
  }
}

/// Petite fenêtre avant de télécharger une app : place nécessaire, Télécharger ou Annuler.
Future<bool?> demanderTelechargement(BuildContext context, AppGamme a) => showDialog<bool>(
  context: context,
  barrierColor: encreOmbelle.withValues(alpha: .35),
  builder: (c) => Dialog(
    backgroundColor: barreOmbelle,
    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(22)),
    child: Padding(
      padding: const EdgeInsets.fromLTRB(22, 22, 22, 16),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              ClipOval(child: Image.asset(a.logo, width: 48, height: 48)),
              const SizedBox(width: 14),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text.rich(TextSpan(text: a.nom, style: serifO(22), children: [TextSpan(text: '.', style: serifO(22, c: a.couleur))])),
                    const SizedBox(height: 2),
                    Text(a.sujet, style: serifO(14, c: grisOmbelle, it: true)),
                  ],
                ),
              ),
            ],
          ),
          const SizedBox(height: 18),
          Text('Télécharger ${a.nom} ?', style: serifO(18)),
          const SizedBox(height: 8),
          Text(
            '${a.especes} espèces, avec leurs photos et leurs schémas, utilisables hors ligne.',
            style: monoO(12.5, c: encreOmbelle),
          ),
          const SizedBox(height: 14),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 11),
            decoration: BoxDecoration(color: fondOmbelle, borderRadius: BorderRadius.circular(12), border: Border.all(color: ligneOmbelle)),
            child: Row(
              children: [
                const Icon(Icons.sd_storage_outlined, size: 18, color: ardoise),
                const SizedBox(width: 10),
                Expanded(child: Text('Espace de stockage nécessaire', style: monoO(12, c: encreOmbelle))),
                Text('${a.mo} Mo', style: monoO(13, c: encreOmbelle, p: FontWeight.w600)),
              ],
            ),
          ),
          const SizedBox(height: 18),
          Row(
            children: [
              Expanded(
                child: TextButton(
                  onPressed: () => Navigator.pop(c, false),
                  style: TextButton.styleFrom(
                    minimumSize: const Size.fromHeight(46),
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12), side: const BorderSide(color: ligneOmbelle)),
                  ),
                  child: Text('Annuler', style: monoO(13, c: encreOmbelle, p: FontWeight.w500)),
                ),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: TextButton(
                  onPressed: () => Navigator.pop(c, true),
                  style: TextButton.styleFrom(
                    backgroundColor: ardoise,
                    minimumSize: const Size.fromHeight(46),
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                  ),
                  child: Text('Télécharger', style: monoO(13, c: Colors.white, p: FontWeight.w600)),
                ),
              ),
            ],
          ),
        ],
      ),
    ),
  ),
);
