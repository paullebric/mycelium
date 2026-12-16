// Données de mycélium : espèces, clé d'identification, arbre de la carte.
// Port fidèle de la partie « Données → arbre » de src/app.js.
import 'dart:convert';
import 'dart:math' as math;
import 'dart:ui' show Color;

import 'config.dart';

class Statut {
  final String id, label, pluriel, court;
  final Color couleur, clair;
  final List<double> tirets; // pointillés de l'anneau (vide = trait plein)
  const Statut(this.id, this.label, this.pluriel, this.court, this.couleur, this.clair, this.tirets);
}

const _couleursStatuts = <String, (Color, Color, List<double>)>{
  'comestible': (Color(0xFF46D17D), Color(0xFF13291B), []),
  'sans-interet': (Color(0xFF9AA6A0), Color(0xFF1B2320), [2, 5]),
  'toxique': (Color(0xFFFF9F1C), Color(0xFF2E210E), [10, 5]),
  'mortel': (Color(0xFFFF5A3C), Color(0xFF331511), []),
};

/// Statuts : couleurs communes à toute la gamme, libellés propres à chaque app (config.dart).
Map<String, Statut> get statuts {
  if (!identical(_statutsDe, app)) {
    _statutsDe = app;
    _statuts = _calculerStatuts();
  }
  return _statuts!;
}

ConfigApp? _statutsDe;
Map<String, Statut>? _statuts;
Map<String, Statut> _calculerStatuts() => <String, Statut>{
  for (final MapEntry(key: id, value: (c, cl, t)) in _couleursStatuts.entries)
    id: app.couleursStatuts?[id] == null
        ? Statut(id, app.statuts[id]!.$1, app.statuts[id]!.$2, app.statuts[id]!.$3, c, cl, t)
        : Statut(id, app.statuts[id]!.$1, app.statuts[id]!.$2, app.statuts[id]!.$3, Color(app.couleursStatuts![id]!),
            Color.lerp(Color(app.couleursStatuts![id]!), const Color(0xFF15181C), .82)!, t),
};

class Espece {
  final Map<String, dynamic> j;
  Espece(this.j);
  String get id => j['id'];
  String get nom => j['nom'];
  String get latin => j['latin'];
  String get statutId => j['statut'];
  Statut get statut => statuts[statutId]!;
  bool get secondaire => j['rang'] == 'secondaire';

  /// Zone de marée (Estran) : 1 haut de plage … 4 grandes marées ; null hors carte de marée.
  int? get zone => j['zone'] as int?;

  /// Espèce d'un pack en option (null : toujours présente).
  String? get pack => j['pack'] as String?;
  bool get precaution => j['precaution'] != null && j['precaution'] != false && j['precaution'] != '';
  List<String> get criteres => ((j['criteres'] as List?) ?? const []).cast<String>();
  List<String> get confusions => ((j['confusions'] as List?) ?? const []).cast<String>();
}

class Noeud {
  final String id;
  final Noeud? parent;
  final String? reponse, court;
  final int prof;
  final List<Noeud> enfants = [];
  final Map<String, dynamic>? q; // question (null pour une espèce)
  final Espece? sp;
  int iF = -1; // rang parmi les feuilles
  // étendue
  int f0 = 0, f1 = 0, nF = 0, profMax = 0, h = 0;
  bool sec = false, aPrinc = false;
  int? hP;
  bool pk = false, aNP = false; // espèce du pack « plus » ; branche qui mène à une espèce hors pack
  int? hS; // hauteur en ne comptant que les espèces hors pack
  Noeud(this.id, this.parent, this.reponse, this.court, this.prof, this.q, this.sp);
  String get question => q?['question'] ?? '';
  String? get groupe => q?['groupe'];
}

class Paire {
  final String cle, a, b;
  Paire(this.cle, this.a, this.b);
}

class Donnees {
  final Map<String, Espece> esp = {};
  final List<Noeud> noeuds = [], feuilles = [];
  final Map<String, Noeud> parId = {};
  final List<Paire> paires = [];
  final Map<String, dynamic> photos;
  final Map<String, dynamic> version;
  final Map<String, dynamic> aide; // photos d'aide validées (data/aide_photos.json)
  final int octetsPack; // taille des photos du pack « plus »
  late final Noeud racine;
  late final List<double> u0;
  late final double uTot0;
  late final int nbSec, nbPack, hpRacine, hRacine, profMaxRacine;

  /// Espèces des packs en option (avec ou sans le pack installé).
  final Set<String> especesPack = {};
  final bool avecPack;

  /// [avecPack] : false → les espèces des packs en option sont retirées de la clé
  /// (une question qui n'a plus aucune réponse disparaît aussi).
  /// Clé affichée quand les données en contiennent plusieurs ('feuilles', 'hiver'…).
  final String? cle;

  Donnees(Map<String, dynamic> j, {this.avecPack = true, this.cle})
    : photos = (j['photos'] as Map?)?.cast<String, dynamic>() ?? {},
      version = (j['version'] as Map?)?.cast<String, dynamic>() ?? {},
      aide = (j['aide'] as Map?)?.cast<String, dynamic>() ?? {},
      octetsPack = ((j['packs'] as Map?)?['plus']?['octets'] as num?)?.toInt() ?? 0 {
    for (final e in j['especes'] as List) {
      final s = Espece((e as Map).cast<String, dynamic>());
      if (s.j['pack'] != null) {
        especesPack.add(s.id);
        if (!avecPack) continue;
      }
      esp[s.id] = s;
    }
    racine = _construire(_elaguer((((j['cles'] as Map?)?[cle] ?? j['cle']) as Map).cast<String, dynamic>())!, null, null, 0);
    _etendue(racine);
    final u = calculerU(1);
    u0 = u.$1;
    uTot0 = u.$2;
    nbSec = feuilles.where((f) => f.sec).length;
    nbPack = feuilles.where((f) => f.pk).length;
    hpRacine = racine.hP ?? 1;
    hRacine = racine.h;
    profMaxRacine = racine.profMax;
    final vu = <String>{};
    for (final e in j['especes'] as List) {
      final id = e['id'] as String;
      if (!esp.containsKey(id) || !parId.containsKey('sp:$id')) continue; // pas dans la clé affichée
      for (final c in ((e['confusions'] as List?) ?? const [])) {
        final k = id.compareTo(c) < 0 ? '$id|$c' : '$c|$id';
        if (vu.contains(k) || !esp.containsKey(c) || !parId.containsKey('sp:$c')) continue;
        vu.add(k);
        paires.add(Paire(k, id, c));
      }
    }
  }

  /// Photo d'une espèce pour la clé affichée : sur la clé d'hiver, sa photo d'hiver si elle existe.
  /// Si les données donnent une photo de carte par clé (photoCarte), c'est elle.
  String photoId(String id) {
    final pc = (esp[id]?.j['photoCarte'] as Map?)?[cle ?? 'feuilles'];
    if (pc is String && photos.containsKey(pc)) return pc;
    final h = photoHiver(id);
    return cle == 'hiver' && photos.containsKey(h) ? h : id;
  }

  static String photoHiver(String id) => '$id--hiver';

  /// Galerie d'une espèce : (photo, étiquette), la photo de la carte en premier, le schéma ('') en dernier.
  List<(String, String)> galerie(Espece sp) {
    final g = <(String, String)>[];
    final j = sp.j['galerie'] as List?;
    if (j != null) {
      for (final e in j) {
        if (photos.containsKey(e[0])) g.add((e[0] as String, e[1] as String));
      }
    } else {
      if (photos.containsKey(sp.id)) g.add((sp.id, 'Photo'));
      if (photos.containsKey(photoHiver(sp.id))) g.add((photoHiver(sp.id), 'Hiver'));
    }
    final i = g.indexWhere((e) => e.$1 == photoId(sp.id));
    if (i > 0) g.insert(0, g.removeAt(i));
    return g..add(('', 'Schéma'));
  }

  static Donnees depuisTexte(String s, {bool avecPack = true, String? cle}) => Donnees(jsonDecode(s) as Map<String, dynamic>, avecPack: avecPack, cle: cle);

  /// Branche de la clé sans les espèces absentes (null si elle n'en contient plus aucune).
  Map<String, dynamic>? _elaguer(Map<String, dynamic> n) {
    final sp = n['espece'] as String?;
    if (sp != null) return esp.containsKey(sp) ? n : null;
    final opts = <Map<String, dynamic>>[];
    for (final o in n['options'] as List) {
      final om = (o as Map).cast<String, dynamic>();
      final suite = _elaguer((om['suite'] as Map).cast<String, dynamic>());
      if (suite != null) opts.add({...om, 'suite': suite});
    }
    if (opts.isEmpty) return null;
    return {...n, 'options': opts};
  }

  Noeud _construire(Map<String, dynamic> n, Noeud? parent, Map<String, dynamic>? opt, int prof) {
    final espece = n['espece'] as String?;
    final nd = Noeud(
      espece != null ? 'sp:$espece' : n['id'],
      parent,
      opt?['reponse'],
      opt == null ? null : (opt['court'] ?? opt['reponse']),
      prof,
      espece != null ? null : n,
      espece != null ? esp[espece] : null,
    );
    noeuds.add(nd);
    parId[nd.id] = nd;
    parent?.enfants.add(nd);
    if (espece != null) {
      nd.iF = feuilles.length;
      feuilles.add(nd);
    } else {
      for (final o in n['options'] as List) {
        final om = (o as Map).cast<String, dynamic>();
        _construire((om['suite'] as Map).cast<String, dynamic>(), nd, om, prof + 1);
      }
    }
    return nd;
  }

  void _etendue(Noeud nd) {
    if (nd.sp != null) {
      nd.f0 = nd.f1 = nd.iF;
      nd.nF = 1;
      nd.profMax = nd.prof;
      nd.h = 0;
      nd.sec = nd.sp!.secondaire;
      nd.aPrinc = !nd.sec;
      nd.hP = nd.sec ? null : 0;
      nd.pk = nd.sp!.pack != null;
      nd.aNP = !nd.pk;
      nd.hS = nd.pk ? null : 0;
      return;
    }
    nd.enfants.forEach(_etendue);
    nd.f0 = nd.enfants.first.f0;
    nd.f1 = nd.enfants.last.f1;
    nd.nF = nd.enfants.fold(0, (s, c) => s + c.nF);
    nd.profMax = nd.enfants.map((c) => c.profMax).reduce(math.max);
    nd.h = 1 + nd.enfants.map((c) => c.h).reduce(math.max);
    final hp = nd.enfants.where((c) => c.aPrinc).map((c) => c.hP!).toList();
    nd.aPrinc = hp.isNotEmpty;
    nd.hP = nd.aPrinc ? 1 + hp.reduce(math.max) : null;
    final hs = nd.enfants.where((c) => c.aNP).map((c) => c.hS!).toList();
    nd.aNP = hs.isNotEmpty;
    nd.hS = nd.aNP ? 1 + hs.reduce(math.max) : null;
  }

  static List<Noeud> ancetres(Noeud? nd) {
    final a = <Noeud>[];
    while (nd != null) {
      a.insert(0, nd);
      nd = nd.parent;
    }
    return a;
  }

  /// Positions « u » des feuilles avec des espaces entre groupes ; wSec : place d'une espèce secondaire.
  (List<double>, double) calculerU(double wSec, [double? wPack]) {
    final wp = wPack ?? wSec;
    double poids(Noeud f) => f.pk
        ? wp
        : f.sec
        ? wSec
        : 1;
    final res = <double>[];
    double u = 0;
    for (var i = 0; i < feuilles.length; i++) {
      final f = feuilles[i];
      if (i > 0) {
        final prev = feuilles[i - 1];
        final a = ancetres(prev), b = ancetres(f);
        var k = 0;
        while (k < a.length && k < b.length && a[k] == b[k]) {
          k++;
        }
        final commun = k - 1;
        final ecart = commun <= 0
            ? 2.6
            : commun == 1
            ? 2.0
            : (prev.parent == f.parent ? 1.0 : 1.45);
        final w = (poids(prev) + poids(f)) / 2;
        u += ecart * w;
      }
      res.add(u);
    }
    return (res, u);
  }
}

/// Coupe un texte en lignes d'au plus [max] caractères (sans couper les mots), comme couper() de app.js.
List<String> couper(String txt, int max) {
  final lignes = <String>[];
  var cur = '';
  for (final m in txt.split(' ')) {
    if (cur.isNotEmpty && ('$cur $m').length > max) {
      lignes.add(cur);
      cur = m;
    } else {
      cur = cur.isNotEmpty ? '$cur $m' : m;
    }
  }
  if (cur.isNotEmpty) lignes.add(cur);
  return lignes;
}
