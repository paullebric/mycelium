// Onglet Soutenir (dons) et réglages d'ombelle (import d'un carnet, apps téléchargées, à propos).
import 'dart:convert';

import 'package:file_picker/file_picker.dart';
import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter/services.dart';
import 'package:in_app_purchase/in_app_purchase.dart' show ProductDetails;
import 'package:material_ui/material_ui.dart';
import 'package:ombelle_moteur/moteur.dart';

import 'accueil.dart' show serifO, monoO;
import 'catalogue.dart';
import 'packs.dart';

// ======================= Import d'un carnet =======================

/// Fusionne un carnet exporté par une app de la gamme (fichier « carnet-app-jour.json »)
/// dans le carnet de cette app : la date de trouvaille la plus ancienne et « mangée » sont gardées.
/// Renvoie l'app et le nombre d'espèces lues ; lève FormatException si ce n'est pas un carnet.
(AppGamme, int) importerCarnet(Stockage st, String texte) {
  final j = jsonDecode(texte);
  if (j is! Map || j['especes'] is! Map) throw const FormatException('Ce fichier n\'est pas un carnet.');
  final app = catalogue.where((a) => a.id == j['application']).firstOrNull;
  if (app == null) throw const FormatException('Ce carnet ne vient pas d\'une app de la gamme.');
  final cle = '${app.id}-carnet-v1';
  final actuel = Map<String, dynamic>.from(jsonDecode(st.lire(cle) ?? '{}') as Map);
  var n = 0;
  (j['especes'] as Map).forEach((id, x) {
    if (x is! Map || x['t'] is! String) return;
    n++;
    final a = actuel[id];
    if (a is! Map || a['t'] is! String) {
      actuel[id] = {'t': x['t'], if (x['m'] is String) 'm': x['m']};
      return;
    }
    final t = (x['t'] as String).compareTo(a['t'] as String) < 0 ? x['t'] : a['t'];
    final m = a['m'] ?? x['m'];
    actuel[id] = {'t': t, if (m is String) 'm': m};
  });
  st.ecrire(cle, jsonEncode(actuel));
  return (app, n);
}

/// Carnets envoyés par les apps séparées (« Envoyer mon carnet vers ombelle ») : Android les transmet ici.
const canalPartage = MethodChannel('ombelle/partage');

Future<String?> carnetRecu() async {
  if (kIsWeb) return null;
  try {
    return await canalPartage.invokeMethod<String>('recu');
  } catch (_) {
    return null;
  }
}

Future<void> importerDepuisFichier(BuildContext context, Stockage st, VoidCallback fini) async {
  final r = await FilePicker.pickFiles(type: FileType.any);
  if (r.isEmpty) return;
  final o = await r.single.readAsBytes();
  if (!context.mounted) return;
  annoncerImport(context, st, utf8.decode(o, allowMalformed: true), fini);
}

void annoncerImport(BuildContext context, Stockage st, String texte, VoidCallback fini) {
  String msg;
  try {
    final (a, n) = importerCarnet(st, texte);
    msg = 'Carnet ${a.nom} importé : $n espèces.';
    fini();
  } on FormatException catch (e) {
    msg = e.message;
  } catch (_) {
    msg = 'Fichier illisible : ce n\'est pas un carnet de la gamme.';
  }
  ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(msg), backgroundColor: encreOmbelle));
}

// ======================= Soutenir =======================

class SoutenirGamme extends StatefulWidget {
  const SoutenirGamme({super.key});
  @override
  State<SoutenirGamme> createState() => _SoutenirGammeState();
}

class _SoutenirGammeState extends State<SoutenirGamme> {
  final dons = Dons();

  @override
  void initState() {
    super.initState();
    dons.initialiser();
  }

  @override
  void dispose() {
    dons.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(
    listenable: dons,
    builder: (_, _) {
      final s = dons.statut;
      final libres = s == 'pret' || s == 'merci' || s == 'erreur';
      final message = switch (s) {
        'merci' => 'Merci beaucoup pour ton soutien !',
        'attente' => 'Paiement en attente de validation par Google Play.',
        'erreur' => 'Le don n\'a pas abouti. Tu peux réessayer.',
        'indisponible' => 'Les dons passent par Google Play : ils sont disponibles dans l\'app installée depuis le Play Store.',
        _ => null,
      };
      return ListView(
        padding: const EdgeInsets.fromLTRB(22, 18, 22, 24),
        children: [
          Text('Soutenir', style: serifO(26)),
          const SizedBox(height: 16),
          Container(
            padding: const EdgeInsets.all(20),
            decoration: BoxDecoration(color: barreOmbelle, borderRadius: BorderRadius.circular(18), border: Border.all(color: ligneOmbelle)),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(children: [LogoOmbelle(30, ardoise), const SizedBox(width: 12), Text('La gamme ombelle', style: serifO(20))]),
                const SizedBox(height: 14),
                Wrap(spacing: 8, runSpacing: 8, children: [for (final t in ['Gratuite', 'Sans publicité', 'Hors ligne']) _etiquette(t)]),
                const SizedBox(height: 14),
                Text(
                  'Cinq clés d\'identification, sans compte ni publicité. Si elles te plaisent, un petit don aide à les faire vivre et à en ajouter de nouvelles.',
                  style: monoO(12.5, c: encreOmbelle),
                ),
                const SizedBox(height: 18),
                Row(
                  children: [
                    for (final (i, p) in (dons.produits.isNotEmpty ? dons.produits : <ProductDetails?>[null, null, null]).indexed) ...[
                      if (i > 0) const SizedBox(width: 10),
                      Expanded(
                        child: TextButton(
                          onPressed: p != null && libres ? () => dons.donner(p) : null,
                          style: TextButton.styleFrom(
                            backgroundColor: p != null && libres ? ardoise : ardoise.withValues(alpha: .25),
                            minimumSize: const Size.fromHeight(52),
                            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14)),
                          ),
                          child: Text(p?.price ?? const ['2 €', '5 €', '10 €'][i], style: monoO(15, c: Colors.white, p: FontWeight.w600)),
                        ),
                      ),
                    ],
                  ],
                ),
                if (message != null) ...[const SizedBox(height: 12), Text(message, style: monoO(11.5))],
              ],
            ),
          ),
        ],
      );
    },
  );

  Widget _etiquette(String t) => Container(
    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
    decoration: BoxDecoration(color: ardoise.withValues(alpha: .1), borderRadius: BorderRadius.circular(10)),
    child: Text('✓ $t', style: monoO(12, c: ardoise, p: FontWeight.w600)),
  );
}

// ======================= Réglages =======================

class ReglagesGamme extends StatelessWidget {
  final Stockage st;
  final Packs packs;
  final VoidCallback maj;
  const ReglagesGamme({super.key, required this.st, required this.packs, required this.maj});

  @override
  Widget build(BuildContext context) => Scaffold(
    backgroundColor: fondOmbelle,
    appBar: AppBar(
      backgroundColor: fondOmbelle,
      surfaceTintColor: fondOmbelle,
      title: Text('Réglages', style: serifO(22)),
      iconTheme: const IconThemeData(color: encreOmbelle),
    ),
    body: ListenableBuilder(
      listenable: packs,
      builder: (context, _) => ListView(
        padding: const EdgeInsets.fromLTRB(20, 6, 20, 30),
        children: [
          _titre('CARNET'),
          _carte(
            Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text('Importer un carnet', style: serifO(17)),
                const SizedBox(height: 6),
                Text(
                  'Reprends les trouvailles d\'une app séparée (mycélium, sylve, mue, sente ou estran). Dans l\'app, touche « Envoyer mon carnet vers ombelle », ou choisis ici un carnet exporté.',
                  style: monoO(12, c: encreOmbelle),
                ),
                const SizedBox(height: 12),
                _bouton('Choisir un fichier de carnet', () => importerDepuisFichier(context, st, maj)),
              ],
            ),
          ),
          _titre('APPS TÉLÉCHARGÉES'),
          _carte(
            Column(
              children: [
                for (final a in catalogue)
                  Padding(
                    padding: const EdgeInsets.symmetric(vertical: 6),
                    child: Row(
                      children: [
                        ClipOval(child: Image.asset(a.logo, width: 34, height: 34)),
                        const SizedBox(width: 12),
                        Expanded(
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(a.nom, style: serifO(16)),
                              Text(packs.installe(a.id) ? 'téléchargée · ${a.mo} Mo' : 'non téléchargée', style: monoO(11)),
                            ],
                          ),
                        ),
                        if (packs.installe(a.id))
                          TextButton(
                            onPressed: () async {
                              final ok = await _confirmer(context, a);
                              if (ok == true) {
                                packs.supprimer(a.id);
                                maj();
                              }
                            },
                            child: Text('Supprimer', style: monoO(12, c: accentOmbelle, p: FontWeight.w600)),
                          ),
                      ],
                    ),
                  ),
                const SizedBox(height: 4),
                Text('Supprimer une app libère de la place ; ton carnet est gardé.', style: monoO(11)),
              ],
            ),
          ),
          _titre('À PROPOS'),
          _carte(
            Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(children: [LogoOmbelle(26, ardoise), const SizedBox(width: 10), Text('ombelle', style: serifO(18, it: true))]),
                const SizedBox(height: 8),
                Text('Toute la gamme dans une seule app. Les apps séparées restent disponibles sur Google Play.', style: monoO(12, c: encreOmbelle)),
              ],
            ),
          ),
        ],
      ),
    ),
  );

  Future<bool?> _confirmer(BuildContext context, AppGamme a) => showDialog<bool>(
    context: context,
    builder: (c) => AlertDialog(
      backgroundColor: barreOmbelle,
      title: Text('Supprimer ${a.nom} ?', style: serifO(20)),
      content: Text('Les données de ${a.nom} (${a.mo} Mo) seront retirées du téléphone. Ton carnet est gardé.', style: monoO(12.5, c: encreOmbelle)),
      actions: [
        TextButton(onPressed: () => Navigator.pop(c, false), child: Text('Annuler', style: monoO(13, c: encreOmbelle))),
        TextButton(onPressed: () => Navigator.pop(c, true), child: Text('Supprimer', style: monoO(13, c: accentOmbelle, p: FontWeight.w600))),
      ],
    ),
  );

  Widget _titre(String t) => Padding(padding: const EdgeInsets.fromLTRB(4, 18, 4, 8), child: Text(t, style: monoO(11, esp: 1.6)));
  Widget _carte(Widget c) => Container(
    padding: const EdgeInsets.all(16),
    decoration: BoxDecoration(color: barreOmbelle, borderRadius: BorderRadius.circular(16), border: Border.all(color: ligneOmbelle)),
    child: c,
  );
  Widget _bouton(String t, VoidCallback f) => TextButton(
    onPressed: f,
    style: TextButton.styleFrom(
      backgroundColor: ardoise,
      minimumSize: const Size.fromHeight(46),
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
    ),
    child: Text(t, style: monoO(13, c: Colors.white, p: FontWeight.w600)),
  );
}
