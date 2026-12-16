// Logique de l'app hors dessin : carnet (et ses statistiques), filtres, recherche, réglages.
// Port des parties correspondantes de src/app.js, avec les mêmes formats de stockage que le site
// (le carnet de l'app actuelle pourra ainsi être repris tel quel).
import 'config.dart';
import 'dart:convert';

import 'modele.dart';
import 'saisons.dart';

// ======================= Stockage =======================

/// Petit stockage clé → texte (shared_preferences dans l'app, mémoire dans les tests).
abstract class Stockage {
  String? lire(String cle);
  void ecrire(String cle, String? valeur);
}

class StockageMemoire implements Stockage {
  final Map<String, String> m;
  StockageMemoire([Map<String, String>? init]) : m = init ?? {};
  @override
  String? lire(String cle) => m[cle];
  @override
  void ecrire(String cle, String? valeur) => valeur == null ? m.remove(cle) : m[cle] = valeur;
}

// Clés : les mêmes que le site
String get cleCarnet => '${app.id}-carnet-v1';
String get cleOptCarnet => '${app.id}-opt-carnet';
const cleDispo = 'cc-dispo2';
String get cleAvert => '${app.id}-avert-off';
String get cleTuto => '${app.id}-tuto-vu';
String get cleEco => '${app.id}-eco'; // 'auto' (défaut), 'oui', 'non'
String get cleEcoDetecte => '${app.id}-eco-detecte'; // téléphone lent repéré (mode auto)
String get cleSaison => '${app.id}-saison'; // clé choisie : 'auto' (défaut), 'feuilles', 'hiver'

// ======================= Dates =======================

String jourDe(DateTime d) => '${d.year}-${d.month.toString().padLeft(2, '0')}-${d.day.toString().padLeft(2, '0')}';
const mois3 = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];
const moisCourts = ['JAN', 'FÉV', 'MAR', 'AVR', 'MAI', 'JUN', 'JUL', 'AOÛ', 'SEP', 'OCT', 'NOV', 'DÉC'];
const moisLongs = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
const moisBarres = ['jan', 'fév', 'mar', 'avr', 'mai', 'jun', 'jul', 'aoû', 'sep', 'oct', 'nov', 'déc'];

/// « 2026-11-30 » → « 30 nov. 2026 »
String dateLisible(String? s) {
  if (s == null || s.isEmpty) return '';
  final p = s.split('-');
  return '${int.parse(p[2])} ${mois3[int.parse(p[1]) - 1]} ${p[0]}';
}

int joursDe(String d) {
  final p = d.split('-');
  return DateTime.utc(int.parse(p[0]), int.parse(p[1]), int.parse(p[2])).millisecondsSinceEpoch ~/ 86400000;
}

// ======================= Carnet =======================

class Entree {
  String t; // trouvée le
  String? m; // mangée le
  Entree(this.t, [this.m]);
  Map<String, dynamic> json() => {'t': t, 'm': ?m};
}

class Carnet {
  final Donnees d;
  final Stockage st;
  final Map<String, Entree> e = {};
  final Map<String, dynamic> _horsPack = {}; // trouvailles d'espèces d'un pack non installé : gardées telles quelles
  DateTime Function() maintenant;
  Carnet(this.d, this.st, {DateTime Function()? horloge}) : maintenant = horloge ?? DateTime.now {
    try {
      final j = jsonDecode(st.lire(cleCarnet) ?? '{}');
      if (j is Map) {
        j.forEach((id, v) {
          if (v is! Map || v['t'] is! String) return;
          if (d.esp.containsKey(id)) {
            e[id] = Entree(v['t'], v['m'] as String?);
          } else if (d.especesPack.contains(id)) {
            _horsPack[id] = v;
          }
        });
      }
    } catch (_) {}
  }

  String get aujourdhui => jourDe(maintenant());
  bool trouve(String id) => e.containsKey(id);
  bool mange(String id) => e[id]?.m != null;
  void _sauver() => st.ecrire(cleCarnet, jsonEncode({..._horsPack, ...e.map((k, v) => MapEntry(k, v.json()))}));

  /// Trouvé ! / retirer. Retirer une espèce mangée demande confirmation ([confirmer] renvoie false : on garde).
  void basculerTrouve(String id, {bool Function()? confirmer}) {
    if (e.containsKey(id)) {
      if (e[id]!.m != null && !(confirmer?.call() ?? true)) return;
      e.remove(id);
    } else {
      e[id] = Entree(aujourdhui);
    }
    _sauver();
  }

  /// Mangé ! / annuler (marquer mangée marque aussi trouvée).
  void basculerMange(String id) {
    final x = e[id];
    if (x != null && x.m != null) {
      x.m = null;
    } else {
      e[id] = Entree(x?.t ?? aujourdhui, aujourdhui);
    }
    _sauver();
  }

  /// Fichier d'export (même format que le site).
  String exporter() => const JsonEncoder.withIndent(' ')
      .convert({'application': app.id, 'version': 1, 'exporte': maintenant().toUtc().toIso8601String(), 'especes': e.map((k, v) => MapEntry(k, v.json()))});

  /// Import (fusion : date de trouvaille la plus ancienne, « mangée » gardée). Renvoie le nombre d'espèces lues,
  /// ou lève FormatException si ce n'est pas un carnet. Sert aussi à reprendre le carnet de l'ancienne app.
  int importer(String texte) {
    final j = jsonDecode(texte);
    if (j is! Map) throw const FormatException('carnet illisible');
    final src = (j['especes'] is Map ? j['especes'] : j) as Map;
    var n = 0;
    src.forEach((id, x) {
      if (x is! Map || x['t'] is! String) return;
      if (!d.esp.containsKey(id)) {
        if (d.especesPack.contains(id)) {
          _horsPack[id] ??= x; // espèce d'un pack non installé : gardée pour plus tard
          n++;
        }
        return;
      }
      final cur = e[id];
      final t = cur != null && cur.t.compareTo(x['t']) < 0 ? cur.t : x['t'] as String;
      e[id] = Entree(t, cur?.m ?? x['m'] as String?);
      n++;
    });
    _sauver();
    return n;
  }

  StatsCarnet stats() => StatsCarnet(this);
}

class StatsCarnet {
  late final int nbTrouvees, nbMangees, pct, nbJours, record;
  late final String? recordJour, premierJour;
  late final Espece? derniere;
  late final List<(String, int)> mois; // 12 derniers mois : (libellé, nouvelles espèces)
  late final Map<String, (int, int)> parStatut; // statut → (trouvées, total)
  late final List<String> datesTrouvees, datesMangees;

  StatsCarnet(Carnet c) {
    final d = c.d, ids = c.e.keys.toList();
    nbTrouvees = ids.length;
    nbMangees = ids.where((i) => c.e[i]!.m != null).length;
    pct = (100 * ids.length / d.feuilles.length).round();
    final tri = [...ids]..sort((a, b) => c.e[a]!.t.compareTo(c.e[b]!.t));
    final parJour = <String, int>{};
    for (final i in tri) {
      parJour[c.e[i]!.t] = (parJour[c.e[i]!.t] ?? 0) + 1;
    }
    final jours = parJour.keys.toList()..sort();
    nbJours = jours.length;
    premierJour = jours.isEmpty ? null : jours.first;
    recordJour = jours.isEmpty ? null : jours.reduce((r, x) => parJour[x]! > parJour[r]! ? x : r);
    record = recordJour == null ? 0 : parJour[recordJour]!;
    derniere = tri.isEmpty ? null : d.esp[tri.last];
    datesTrouvees = ids.map((i) => c.e[i]!.t).toList()..sort();
    datesMangees = ids.where((i) => c.e[i]!.m != null).map((i) => c.e[i]!.m!).toList()..sort();
    final auj = c.maintenant();
    final m = <(String, int)>[];
    for (var k = 11; k >= 0; k--) {
      final dm = DateTime(auj.year, auj.month - k, 1);
      final cle = '${dm.year}-${dm.month.toString().padLeft(2, '0')}';
      m.add((moisBarres[dm.month - 1], ids.where((i) => c.e[i]!.t.startsWith(cle)).length));
    }
    mois = m;
    parStatut = {
      for (final st in ['comestible', 'sans-interet', 'toxique', 'mortel'])
        st: (ids.where((i) => d.esp[i]!.statutId == st).length, d.feuilles.where((f) => f.sp!.statutId == st).length),
    };
  }
}

// ======================= Filtres =======================

class Filtres {
  final Donnees d;
  final Stockage st;
  final Set<String> statuts = {'mortel', 'toxique', 'sans-interet', 'comestible'};
  int mois = 0; // 0 = toute l'année
  int coef = 0; // carte de marée : coefficient du jour (0 = toutes les zones)
  // rareté (cercles) : courantes (1er cercle), plus rares (2e), pack « plus » (3e)
  bool principales = true, secondaires = true, pack = true;
  bool carnetVisible; // cercles des espèces trouvées
  Filtres(this.d, this.st) : carnetVisible = st.lire(cleOptCarnet) != '0';

  void basculerStatut(String s) => statuts.contains(s) ? statuts.remove(s) : statuts.add(s);
  void choisirMois(int m) => mois = mois == m ? 0 : m;
  void basculerCarnet() {
    carnetVisible = !carnetVisible;
    st.ecrire(cleOptCarnet, carnetVisible ? '1' : '0');
  }

  /// Mode de la carte (mue : jour / nuit) : l'espèce est-elle active à ce moment ?
  bool actifMaintenant(Espece sp) {
    final f = modeActif == null ? null : app.modes?.mode(modeActif!).filtre;
    if (f == null) return true;
    final a = sp.j[f];
    return a == null || a == modeActif || a == 'les-deux';
  }

  /// Carte de marée : la zone de l'espèce est-elle découverte au coefficient choisi ?
  bool accessible(Espece sp) {
    final m = app.maree;
    if (m == null || coef == 0) return true;
    return m.coefMin[((sp.zone ?? 1) - 1).clamp(0, m.coefMin.length - 1)] <= coef;
  }

  bool enSaison(Espece sp) {
    final m = sp.j['mois'] as List?;
    return mois == 0 || m == null || m.isEmpty || m.contains(mois);
  }

  bool get toutVisible => mois == 0 && coef == 0 && principales && secondaires && pack && statuts.length == 4;

  /// visible : à afficher normalement (sinon estompé) ; masque : retiré de la carte (secondaires cachées).
  Visibilite calculer() {
    final v = <String, bool>{}, mq = <String, bool>{};
    var nb = 0;
    for (final nd in d.noeuds.reversed) {
      if (nd.sp != null) {
        mq[nd.id] = nd.pk
            ? !pack
            : nd.sec
            ? !secondaires
            : !principales;
        v[nd.id] = !mq[nd.id]! && statuts.contains(nd.sp!.statutId) && enSaison(nd.sp!) && actifMaintenant(nd.sp!) && accessible(nd.sp!);
        if (v[nd.id]!) nb++;
      } else {
        mq[nd.id] = nd.enfants.every((c) => mq[c.id]!);
        v[nd.id] = nd.enfants.any((c) => v[c.id]!);
      }
    }
    return Visibilite(v, mq, nb);
  }

  /// « TOUT · 378 », « NOV · 120 »…
  String pastille(int nb) => '${mois == 0 ? 'TOUT' : moisCourts[mois - 1]} · $nb';
  String compte(int nb) =>
      '$nb espèce${nb > 1 ? 's' : ''} visible${nb > 1 ? 's' : ''} sur ${d.feuilles.length}${mois == 0 ? '' : ' en ${moisLongs[mois - 1]}'}${coef == 0 ? '' : ' à coef $coef'}';
}

class Visibilite {
  final Map<String, bool> visible, masque;
  final int nb;
  Visibilite(this.visible, this.masque, this.nb);
}

// ======================= Recherche =======================

const _accents = {
  'à': 'a', 'á': 'a', 'â': 'a', 'ã': 'a', 'ä': 'a', 'å': 'a', 'ç': 'c', 'è': 'e', 'é': 'e', 'ê': 'e', 'ë': 'e', //
  'ì': 'i', 'í': 'i', 'î': 'i', 'ï': 'i', 'ñ': 'n', 'ò': 'o', 'ó': 'o', 'ô': 'o', 'õ': 'o', 'ö': 'o', //
  'ù': 'u', 'ú': 'u', 'û': 'u', 'ü': 'u', 'ý': 'y', 'ÿ': 'y',
};
final _pasAlnum = RegExp(r'[^a-z0-9 ]'), _espaces = RegExp(r'\s+');

/// Comme normaliser() du site : minuscules, sans accents, que des lettres et chiffres.
String normaliser(String s) {
  final b = StringBuffer();
  for (final ch in s.toLowerCase().split('')) {
    b.write(_accents[ch] ?? ch);
  }
  return b.toString().replaceAll(_pasAlnum, ' ').replaceAll(_espaces, ' ').trim();
}

class Resultat {
  final String type, id, label, sous; // type : 'esp' (id d'espèce) ou 'grp' (id de question)
  final String? statut;
  final String txt;
  Resultat(this.type, this.id, this.label, this.sous, this.statut, this.txt);
}

class Recherche {
  final List<Resultat> index = [];
  Recherche(Donnees d) {
    for (final e in d.esp.values) {
      if (d.parId['sp:${e.id}'] == null) continue; // absente de la clé affichée (ex. pas d'empreinte connue)
      final noms = [e.nom, e.latin, ...((e.j['autres_noms'] as List?) ?? const []).cast<String>()];
      index.add(Resultat('esp', e.id, e.nom, e.latin, e.statutId, normaliser(noms.join(' '))));
    }
    for (final n in d.noeuds) {
      if (n.groupe != null) index.add(Resultat('grp', n.id, n.groupe!, 'groupe de la clé', null, normaliser(n.groupe!)));
    }
  }

  List<Resultat> chercher(String saisie) {
    final q = normaliser(saisie);
    if (q.isEmpty) return const [];
    final mots = q.split(' ');
    final r = <(Resultat, double)>[];
    for (final it in index) {
      if (!mots.every((m) => it.txt.contains(m))) continue;
      final score = it.txt.startsWith(mots[0])
          ? 0.0
          : (' ${it.txt}').contains(' ${mots[0]}')
          ? 1.0
          : 2.0;
      r.add((it, score + (it.type == 'grp' ? .5 : 0)));
    }
    r.sort((a, b) {
      final c = a.$2.compareTo(b.$2);
      return c != 0 ? c : _comparerFr(a.$1.label, b.$1.label);
    });
    return r.take(9).map((x) => x.$1).toList();
  }

  /// Ordre alphabétique « à la française » (comme localeCompare) : accents et casse comptent après les lettres.
  static int _comparerFr(String a, String b) {
    final na = normaliser(a), nb = normaliser(b);
    final c = na.compareTo(nb);
    if (c != 0) return c;
    return a.compareTo(b);
  }
}

// ======================= Réglages =======================

class Reglages {
  final Stockage st;
  Reglages(this.st);
  String disposition(bool telephone) {
    final v = st.lire(cleDispo);
    return const ['radial', 'eventail', 'bouquets', 'horizontal'].contains(v) ? v! : (telephone ? 'eventail' : 'radial');
  }

  set dispositionChoisie(String v) => st.ecrire(cleDispo, v);
  bool get avertissementMasque => st.lire(cleAvert) == '1';
  set avertissementMasque(bool v) => st.ecrire(cleAvert, v ? '1' : null);
  bool get tutoVu => st.lire(cleTuto) == '1';
  set tutoVu(bool v) => st.ecrire(cleTuto, v ? '1' : null);

  /// Mode économie : 'auto' (activé si le téléphone est lent), 'oui' ou 'non'.
  String get eco => const ['oui', 'non'].contains(st.lire(cleEco)) ? st.lire(cleEco)! : 'auto';
  set eco(String v) => st.ecrire(cleEco, v == 'auto' ? null : v);
  bool get ecoDetecte => st.lire(cleEcoDetecte) == '1';
  set ecoDetecte(bool v) => st.ecrire(cleEcoDetecte, v ? '1' : null);
  bool get ecoActif => eco == 'oui' || (eco == 'auto' && ecoDetecte);

  /// Mode choisi (apps à plusieurs clés sans saisons) : id du mode, null pour celui par défaut.
  String? get mode => st.lire('${app.id}-mode');
  set mode(String? v) => st.ecrire('${app.id}-mode', v);

  /// Saisons : 'auto' (selon la date), 'feuilles' ou 'hiver'.
  String get saison => const ['feuilles', 'hiver'].contains(st.lire(cleSaison)) ? st.lire(cleSaison)! : 'auto';
  set saison(String v) => st.ecrire(cleSaison, v == 'auto' ? null : v);
}

// ======================= Clé : chemin =======================

/// Nœuds du chemin depuis la racine jusqu'à [nd] inclus.
List<Noeud> chemin(Noeud? nd) => Donnees.ancetres(nd);

/// Fil d'Ariane : libellés courts des réponses choisies le long du chemin.
List<String> ariane(Noeud nd) => [for (final n in chemin(nd).skip(1)) n.court ?? ''];
