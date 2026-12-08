// Logique de l'app : recherche (comparée au site), filtres, carnet et statistiques, réglages.
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:ombelle_moteur/etat.dart';
import 'package:ombelle_moteur/migration.dart';
import 'package:ombelle_moteur/modele.dart';

void main() {
  final d = Donnees.depuisTexte(File('assets/donnees/donnees.json').readAsStringSync());

  group('recherche', () {
    final r = Recherche(d);
    final ref = (jsonDecode(File('test/reference/recherche.json').readAsStringSync()) as Map).cast<String, dynamic>();
    for (final e in ref.entries) {
      test('« ${e.key} » : mêmes résultats que le site', () {
        expect(r.chercher(e.key).map((x) => x.label).toList(), (e.value as List).cast<String>());
      });
    }
    test('normaliser', () {
      expect(normaliser('  Cèpe de BORDEAUX !'), 'cepe de bordeaux');
      expect(normaliser('Langue-de-bœuf'), 'langue de b uf'); // comme le site (œ n'est pas une lettre accentuée)
    });
  });

  group('filtres', () {
    test('tout visible au départ', () {
      final f = Filtres(d, StockageMemoire());
      expect(f.calculer().nb, 495);
      expect(f.pastille(495), 'TOUT · 495');
      expect(f.toutVisible, isTrue);
    });
    test('par mois : espèces de saison (ou sans saison connue)', () {
      final f = Filtres(d, StockageMemoire())..choisirMois(11);
      final attendu = d.esp.values.where((e) {
        final m = e.j['mois'] as List?;
        return m == null || m.isEmpty || m.contains(11);
      }).length;
      final v = f.calculer();
      expect(v.nb, attendu);
      expect(f.pastille(v.nb), 'NOV · $attendu');
      expect(f.compte(v.nb), '$attendu espèces visibles sur 495 en novembre');
      f.choisirMois(11);
      expect(f.mois, 0);
    });
    test('statuts : seulement les mortels', () {
      final f = Filtres(d, StockageMemoire());
      for (final s in ['toxique', 'sans-interet', 'comestible']) {
        f.basculerStatut(s);
      }
      final v = f.calculer();
      expect(v.nb, d.esp.values.where((e) => e.statutId == 'mortel').length);
      expect(v.visible['racine'], isTrue);
      expect(v.visible['sp:amanita-phalloides'], isTrue);
      expect(v.visible['sp:boletus-edulis'], isFalse);
    });
    test('sans les secondaires : 76 espèces, branches vides masquées', () {
      final f = Filtres(d, StockageMemoire())
        ..secondaires = false
        ..pack = false;
      final v = f.calculer();
      expect(v.nb, d.feuilles.where((x) => !x.sec).length);
      expect(v.masque.values.where((x) => x).length, greaterThan(300));
      expect(v.masque['racine'], isFalse);
    });
    test('cercles du carnet : choix mémorisé', () {
      final st = StockageMemoire();
      Filtres(d, st).basculerCarnet();
      expect(Filtres(d, st).carnetVisible, isFalse);
    });
  });

  group('carnet', () {
    late DateTime maintenant;
    Carnet nouveau([StockageMemoire? st]) => Carnet(d, st ?? StockageMemoire(), horloge: () => maintenant);
    setUp(() => maintenant = DateTime(2026, 11, 30, 15));

    test('trouvé, mangé, retirer', () {
      final st = StockageMemoire(), c = nouveau(st);
      c.basculerTrouve('boletus-edulis');
      expect(c.trouve('boletus-edulis'), isTrue);
      expect(jsonDecode(st.m[cleCarnet]!), {
        'boletus-edulis': {'t': '2026-11-30'},
      });
      maintenant = DateTime(2026, 12, 2);
      c.basculerMange('boletus-edulis');
      expect(c.e['boletus-edulis']!.t, '2026-11-30');
      expect(c.e['boletus-edulis']!.m, '2026-12-02');
      c.basculerTrouve('boletus-edulis', confirmer: () => false); // mangée : retrait refusé
      expect(c.trouve('boletus-edulis'), isTrue);
      c.basculerTrouve('boletus-edulis', confirmer: () => true);
      expect(c.trouve('boletus-edulis'), isFalse);
      c.basculerMange('cantharellus-cibarius'); // mangée sans être notée trouvée : les deux
      expect(c.e['cantharellus-cibarius']!.t, '2026-12-02');
      expect(nouveau(st).e.length, 1); // relu depuis le stockage
    });

    test('lecture du format du site, espèces inconnues ignorées', () {
      final st = StockageMemoire({
        cleCarnet: '{"boletus-edulis":{"t":"2026-10-01","m":"2026-10-02"},"espece-inconnue":{"t":"2026-10-01"},"amanita-muscaria":{"t":"2026-09-12"}}',
      });
      final c = nouveau(st);
      expect(c.e.keys.toSet(), {'boletus-edulis', 'amanita-muscaria'});
      expect(c.mange('boletus-edulis'), isTrue);
    });

    test('export puis import : fusion (date la plus ancienne, mangée gardée)', () {
      final a = nouveau()..importer('{"boletus-edulis":{"t":"2026-10-05"},"amanita-muscaria":{"t":"2026-09-12","m":"2026-09-13"}}');
      final b = nouveau()..importer('{"boletus-edulis":{"t":"2026-10-01","m":"2026-10-02"}}');
      final n = b.importer(a.exporter());
      expect(n, 2);
      expect(b.e['boletus-edulis']!.t, '2026-10-01');
      expect(b.e['boletus-edulis']!.m, '2026-10-02');
      expect(b.e['amanita-muscaria']!.m, '2026-09-13');
      expect(() => b.importer('[1,2]'), throwsFormatException);
    });

    test('statistiques', () {
      final c = nouveau()
        ..importer(
          jsonEncode({
            'boletus-edulis': {'t': '2026-10-01', 'm': '2026-10-02'},
            'amanita-muscaria': {'t': '2026-10-01'},
            'amanita-phalloides': {'t': '2026-11-20'},
            'cantharellus-cibarius': {'t': '2025-06-10'},
          }),
        );
      final s = c.stats();
      expect(s.nbTrouvees, 4);
      expect(s.nbMangees, 1);
      expect(s.pct, (400 / 495).round());
      expect(s.nbJours, 3);
      expect(s.record, 2);
      expect(dateLisible(s.recordJour), '1 oct. 2026');
      expect(s.derniere!.id, 'amanita-phalloides');
      expect(s.mois.length, 12);
      expect(s.mois.last, ('nov', 1));
      expect(s.mois[10], ('oct', 2));
      expect(s.mois.first.$1, 'déc'); // décembre 2025 … novembre 2026
      expect(s.parStatut['mortel']!.$1, 1);
      expect(s.parStatut.values.fold(0, (a, x) => a + x.$2), 495);
    });
  });

  test('réglages : disposition par défaut selon l\'appareil, puis celle choisie', () {
    final st = StockageMemoire(), r = Reglages(st);
    expect(r.disposition(true), 'eventail');
    expect(r.disposition(false), 'radial');
    r.dispositionChoisie = 'bouquets';
    expect(Reglages(st).disposition(true), 'bouquets');
    expect(r.tutoVu, isFalse);
    r.tutoVu = true;
    expect(Reglages(st).tutoVu, isTrue);
  });

  test('fil d\'Ariane', () {
    final nd = d.parId['sp:amanita-phalloides']!;
    expect(chemin(nd).first, d.racine);
    expect(ariane(nd).first, 'Chapeau et pied');
  });

  test('reprise des données de l\'ancienne app : carnet fusionné, réglages copiés sans écraser', () {
    final st = StockageMemoire({cleCarnet: '{"amanita-muscaria":{"t":"2026-11-01"}}', cleDispo: 'bouquets'});
    final n = appliquerReprise(d, st, {
      cleCarnet: '{"boletus-edulis":{"t":"2025-09-01","m":"2025-09-02"},"amanita-muscaria":{"t":"2026-10-01"}}',
      cleTuto: '1',
      cleAvert: '1',
      cleDispo: 'radial',
    });
    expect(n, 2);
    final c = Carnet(d, st);
    expect(c.e['amanita-muscaria']!.t, '2026-10-01');
    expect(c.mange('boletus-edulis'), isTrue);
    expect(st.lire(cleTuto), '1');
    expect(st.lire(cleDispo), 'bouquets'); // déjà choisi dans la nouvelle app : gardé
    expect(st.lire(cleMigration), 'fait 2');
  });

  group('pack d\'espèces « plus »', () {
    final texte = File('assets/donnees/donnees.json').readAsStringSync();
    final sans = Donnees.depuisTexte(texte, avecPack: false);
    test('sans le pack : ses espèces sont retirées de la clé, sans question vide', () {
      expect(d.especesPack.length, 117);
      expect(sans.esp.length, d.esp.length - 117);
      expect(sans.feuilles.length, sans.esp.length);
      expect(sans.noeuds.where((n) => n.sp == null && n.enfants.isEmpty), isEmpty);
      expect(sans.parId.keys.where((k) => k.endsWith('-pack')), isEmpty);
      expect(sans.paires.every((p) => sans.esp.containsKey(p.a) && sans.esp.containsKey(p.b)), isTrue);
      expect(sans.feuilles.length, 378);
    });
    test('le carnet garde les trouvailles du pack quand il n\'est pas installé', () {
      final st = StockageMemoire({cleCarnet: '{"boletus-edulis":{"t":"2026-10-01"},"russula-aurea":{"t":"2026-10-02"}}'});
      final c = Carnet(sans, st)..basculerTrouve('amanita-muscaria');
      expect(c.e.keys.toSet(), {'boletus-edulis', 'amanita-muscaria'});
      final relu = jsonDecode(st.m[cleCarnet]!) as Map;
      expect(relu.containsKey('russula-aurea'), isTrue);
      expect(Carnet(d, st).trouve('russula-aurea'), isTrue); // de retour avec le pack
    });
  });
}
