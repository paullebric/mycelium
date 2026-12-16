// Onglets Carnet (toutes les trouvailles de la gamme, filtrables par app) et Stats (par app et dans le temps).
import 'dart:convert';
import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';
import 'package:ombelle_moteur/moteur.dart';

import 'accueil.dart' show serifO, monoO;
import 'catalogue.dart';
import 'packs.dart';

/// Une trouvaille de la gamme.
class Trouvaille {
  final AppGamme app;
  final String id, jour;
  final String? nom, latin;
  Trouvaille(this.app, this.id, this.jour, this.nom, this.latin);
}

/// Noms des espèces de chaque app téléchargée (lus une fois dans ses données).
class Noms {
  static final Map<String, Map<String, (String, String)>> _parApp = {};
  static Future<void> charger(Packs packs) async {
    for (final a in catalogue) {
      if (_parApp.containsKey(a.id) || !packs.installe(a.id)) continue;
      try {
        final j = jsonDecode(await packs.ressources(a.id).texte('donnees/donnees.json'));
        _parApp[a.id] = {for (final e in j['especes'] as List) e['id'] as String: (e['nom'] as String, e['latin'] as String)};
      } catch (_) {}
    }
  }

  static (String, String)? de(String app, String id) => _parApp[app]?[id];
}

List<Trouvaille> trouvaillesGamme(Stockage st) => [
  for (final a in catalogue)
    for (final MapEntry(:key, :value) in a.trouvailles(st).entries) Trouvaille(a, key, value, Noms.de(a.id, key)?.$1, Noms.de(a.id, key)?.$2),
]..sort((x, y) => y.jour.compareTo(x.jour));

const _mois = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];
String jourLisible(String j) {
  final d = DateTime.tryParse(j);
  return d == null ? j : '${d.day} ${_mois[d.month - 1]} ${d.year}';
}

// ======================= Carnet =======================

class CarnetGamme extends StatefulWidget {
  final Stockage st;
  final Packs packs;
  const CarnetGamme({super.key, required this.st, required this.packs});
  @override
  State<CarnetGamme> createState() => _CarnetGammeState();
}

class _CarnetGammeState extends State<CarnetGamme> {
  String? _filtre; // id d'app, null : toutes

  @override
  void initState() {
    super.initState();
    Noms.charger(widget.packs).then((_) {
      if (mounted) setState(() {});
    });
  }

  @override
  Widget build(BuildContext context) {
    final toutes = trouvaillesGamme(widget.st);
    final liste = _filtre == null ? toutes : toutes.where((t) => t.app.id == _filtre).toList();
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(22, 18, 22, 4),
          child: Text('Carnet', style: serifO(26)),
        ),
        Padding(
          padding: const EdgeInsets.fromLTRB(22, 0, 22, 12),
          child: Text('${toutes.length} espèces trouvées dans la gamme', style: monoO(12)),
        ),
        SizedBox(
          height: 38,
          child: ListView(
            scrollDirection: Axis.horizontal,
            padding: const EdgeInsets.symmetric(horizontal: 18),
            children: [
              _puce(null, 'Toutes', toutes.length, ardoise),
              for (final a in catalogue) _puce(a.id, a.nom, toutes.where((t) => t.app == a).length, a.couleur),
            ],
          ),
        ),
        const SizedBox(height: 8),
        Expanded(
          child: liste.isEmpty
              ? Center(
                  child: Padding(
                    padding: const EdgeInsets.all(40),
                    child: Text(
                      'Aucune trouvaille pour l\'instant.\nOuvre une app et touche « Trouvé » sur une espèce.',
                      textAlign: TextAlign.center,
                      style: serifO(16, c: grisOmbelle, it: true),
                    ),
                  ),
                )
              : ListView.builder(
                  padding: const EdgeInsets.fromLTRB(16, 4, 16, 20),
                  itemCount: liste.length,
                  itemBuilder: (_, i) => _ligne(liste[i], i == 0 || liste[i - 1].jour.substring(0, 7) != liste[i].jour.substring(0, 7)),
                ),
        ),
      ],
    );
  }

  Widget _puce(String? id, String lib, int n, Color c) {
    final actif = _filtre == id;
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 4),
      child: GestureDetector(
        onTap: () => setState(() => _filtre = id),
        child: Container(
          padding: const EdgeInsets.symmetric(horizontal: 12),
          alignment: Alignment.center,
          decoration: BoxDecoration(
            color: actif ? ardoise : barreOmbelle,
            borderRadius: BorderRadius.circular(19),
            border: Border.all(color: actif ? ardoise : ligneOmbelle),
          ),
          child: Row(
            mainAxisSize: MainAxisSize.min,
            children: [
              if (id != null) ...[Container(width: 8, height: 8, decoration: BoxDecoration(color: c, shape: BoxShape.circle)), const SizedBox(width: 6)],
              Text('$lib  $n', style: monoO(12, c: actif ? Colors.white : encreOmbelle, p: FontWeight.w500)),
            ],
          ),
        ),
      ),
    );
  }

  Widget _ligne(Trouvaille t, bool titreMois) {
    final d = DateTime.tryParse(t.jour);
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        if (titreMois && d != null)
          Padding(
            padding: const EdgeInsets.fromLTRB(6, 14, 6, 6),
            child: Text('${_mois[d.month - 1].toUpperCase()} ${d.year}', style: monoO(11, esp: 1.6)),
          ),
        Container(
          margin: const EdgeInsets.symmetric(vertical: 3),
          padding: const EdgeInsets.all(10),
          decoration: BoxDecoration(color: barreOmbelle, borderRadius: BorderRadius.circular(14), border: Border.all(color: ligneOmbelle)),
          child: Row(
            children: [
              Container(
                width: 46,
                height: 46,
                decoration: BoxDecoration(shape: BoxShape.circle, border: Border.all(color: t.app.couleur, width: 2)),
                child: ClipOval(
                  child: widget.packs.installe(t.app.id)
                      ? Image(image: widget.packs.ressources(t.app.id).image('photos/${t.id}.jpg'), fit: BoxFit.cover, errorBuilder: (_, _, _) => const SizedBox())
                      : Image.asset(t.app.logo, fit: BoxFit.cover),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(t.nom ?? t.id, style: serifO(16), maxLines: 1, overflow: TextOverflow.ellipsis),
                    const SizedBox(height: 2),
                    if (t.latin != null) Text(t.latin!, style: serifO(12.5, c: grisOmbelle, it: true), maxLines: 1, overflow: TextOverflow.ellipsis),
                  ],
                ),
              ),
              Column(
                crossAxisAlignment: CrossAxisAlignment.end,
                children: [
                  Text.rich(TextSpan(text: t.app.nom, style: serifO(13), children: [TextSpan(text: '.', style: serifO(13, c: t.app.couleur))])),
                  const SizedBox(height: 3),
                  Text(jourLisible(t.jour), style: monoO(10.5)),
                ],
              ),
            ],
          ),
        ),
      ],
    );
  }
}

// ======================= Stats =======================

class StatsGamme extends StatelessWidget {
  final Stockage st;
  const StatsGamme({super.key, required this.st});

  @override
  Widget build(BuildContext context) {
    final toutes = trouvaillesGamme(st);
    final maintenant = DateTime.now();
    // 12 derniers mois
    final mois = [for (var i = 11; i >= 0; i--) DateTime(maintenant.year, maintenant.month - i)];
    String cle(DateTime d) => '${d.year}-${d.month.toString().padLeft(2, '0')}';
    final parMois = {for (final m in mois) cle(m): <AppGamme, int>{}};
    for (final t in toutes) {
      final c = t.jour.length >= 7 ? t.jour.substring(0, 7) : '';
      final m = parMois[c];
      if (m != null) m[t.app] = (m[t.app] ?? 0) + 1;
    }
    final maxMois = parMois.values.map((m) => m.values.fold(0, (a, b) => a + b)).fold(1, math.max);
    final ceMois = parMois[cle(maintenant)]!.values.fold(0, (a, b) => a + b);
    return ListView(
      padding: const EdgeInsets.fromLTRB(22, 18, 22, 24),
      children: [
        Text('Stats', style: serifO(26)),
        const SizedBox(height: 14),
        Row(
          children: [
            _chiffre('${toutes.length}', 'espèces trouvées'),
            const SizedBox(width: 10),
            _chiffre('${(toutes.length * 100 / especesGamme).toStringAsFixed(toutes.isEmpty ? 0 : 1)} %', 'de la gamme'),
            const SizedBox(width: 10),
            _chiffre('$ceMois', 'ce mois-ci'),
          ],
        ),
        const SizedBox(height: 26),
        Text('PAR APP', style: monoO(11, esp: 1.6)),
        const SizedBox(height: 10),
        for (final a in catalogue) _barreApp(a, a.trouvees(st)),
        const SizedBox(height: 26),
        Text('TROUVAILLES PAR MOIS', style: monoO(11, esp: 1.6)),
        const SizedBox(height: 12),
        SizedBox(
          height: 150,
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              for (final m in mois)
                Expanded(
                  child: Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 3),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.end,
                      children: [
                        for (final a in catalogue.reversed)
                          if ((parMois[cle(m)]![a] ?? 0) > 0)
                            Container(height: 120 * parMois[cle(m)]![a]! / maxMois, color: a.couleur),
                        const SizedBox(height: 6),
                        Text(_mois[m.month - 1].substring(0, 1).toUpperCase(), style: monoO(10)),
                      ],
                    ),
                  ),
                ),
            ],
          ),
        ),
        const SizedBox(height: 12),
        Wrap(
          spacing: 14,
          runSpacing: 6,
          children: [
            for (final a in catalogue)
              Row(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Container(width: 9, height: 9, decoration: BoxDecoration(color: a.couleur, shape: BoxShape.circle)),
                  const SizedBox(width: 5),
                  Text(a.nom, style: monoO(11, c: encreOmbelle)),
                ],
              ),
          ],
        ),
      ],
    );
  }

  Widget _chiffre(String v, String lib) => Expanded(
    child: Container(
      padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 10),
      decoration: BoxDecoration(color: barreOmbelle, borderRadius: BorderRadius.circular(14), border: Border.all(color: ligneOmbelle)),
      child: Column(children: [Text(v, style: serifO(24)), const SizedBox(height: 4), Text(lib, style: monoO(10.5), textAlign: TextAlign.center)]),
    ),
  );

  Widget _barreApp(AppGamme a, int n) => Padding(
    padding: const EdgeInsets.symmetric(vertical: 7),
    child: Row(
      children: [
        ClipOval(child: Image.asset(a.logo, width: 34, height: 34)),
        const SizedBox(width: 12),
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  Text.rich(TextSpan(text: a.nom, style: serifO(15), children: [TextSpan(text: '.', style: serifO(15, c: a.couleur))])),
                  const Spacer(),
                  Text('$n / ${a.especes}', style: monoO(11.5, c: encreOmbelle)),
                ],
              ),
              const SizedBox(height: 6),
              ClipRRect(
                borderRadius: BorderRadius.circular(4),
                child: LinearProgressIndicator(value: n / a.especes, minHeight: 7, color: a.couleur, backgroundColor: ligneOmbelle),
              ),
            ],
          ),
        ),
      ],
    ),
  );
}
