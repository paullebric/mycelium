// Ce qui distingue une app de la gamme Ombelle d'une autre : nom, clés de stockage, vocabulaire
// du domaine et textes de prudence. Le reste du code (carte, clé, carnet, filtres) est commun.
// Les couleurs sont dans style.dart (Palette).

class ConfigApp {
  /// Identifiant technique : préfixe des clés de stockage, nom des fichiers exportés.
  final String id;

  /// Nom affiché (titre, en-tête, accueil).
  final String nom;

  /// Libellés des statuts : (singulier, pluriel, abrégé) et leur explication dans la légende.
  final Map<String, (String, String, String)> statuts;
  final Map<String, String> legendeStatuts;

  /// Étiquette posée sur l'arc de la carte.
  final String titreCarte;

  /// Vocabulaire de la sortie sur le terrain.
  final String rubriqueMois, jourSortie, joursSortie;

  /// Vocabulaire « mangé » (espèces comestibles).
  final String mange, manges, mangeeF, mangeesF;

  // Accueil (avertissement).
  final String avertTitre, avertVerifier, titreGestes;
  final List<String> gestes;

  // Fiche, carnet, aide.
  final String alerteFiche, alerteFicheVerifier, piedFiche, carnetVide, aideQuestion, videManges;

  // Tutoriel.
  final String tutoBienvenue, tutoReponses, tutoExemple, tutoMange;

  const ConfigApp({
    required this.id,
    required this.nom,
    required this.statuts,
    required this.legendeStatuts,
    required this.titreCarte,
    required this.rubriqueMois,
    required this.jourSortie,
    required this.joursSortie,
    required this.mange,
    required this.manges,
    required this.mangeeF,
    required this.mangeesF,
    required this.avertTitre,
    required this.avertVerifier,
    required this.titreGestes,
    required this.gestes,
    required this.alerteFiche,
    required this.alerteFicheVerifier,
    required this.piedFiche,
    required this.carnetVide,
    required this.aideQuestion,
    required this.videManges,
    required this.tutoBienvenue,
    required this.tutoReponses,
    required this.tutoExemple,
    required this.tutoMange,
  });

  static const mycelium = ConfigApp(
    id: 'mycelium',
    nom: 'mycélium',
    statuts: {
      'comestible': ('Comestible', 'Comestibles', 'COMEST.'),
      'sans-interet': ('Sans intérêt', 'Sans intérêt', 'SANS INT.'),
      'toxique': ('Toxique', 'Toxiques', 'TOXIQUE'),
      'mortel': ('Mortel', 'Mortels', 'MORTEL'),
    },
    legendeStatuts: {
      'mortel': 'peut tuer · double cercle, tête de mort',
      'toxique': 'intoxication · cercle tireté, triangle',
      'sans-interet': 'non toxique mais sans valeur · pointillés, tiret',
      'comestible': 'bon comestible · trait plein, coche',
    },
    titreCarte: 'CHAMPIGNONS PRINCIPAUX',
    rubriqueMois: 'MOIS DE CUEILLETTE',
    jourSortie: 'jour de cueillette',
    joursSortie: 'jours de cueillette',
    mange: 'Mangé',
    manges: 'Mangés',
    mangeeF: 'mangée',
    mangeesF: 'mangées',
    avertTitre: 'Ne mangez jamais un champignon sur la base de cette carte.',
    avertVerifier: 'Faites vérifier toute récolte par un pharmacien ou un mycologue.',
    titreGestes: 'LA MÉTHODE EN 4 GESTES',
    gestes: [
      'Cueillir le pied entier, base comprise',
      'Ne pas mélanger les espèces dans le panier',
      'Observer chapeau, dessous, pied, odeur',
      'Faire vérifier avant toute consommation',
    ],
    alerteFiche: 'Ne mangez jamais un champignon sur la seule base de cette carte : ',
    alerteFicheVerifier: 'faites vérifier toute récolte par un pharmacien ou un mycologue.',
    piedFiche: 'Outil pédagogique : ne consommez jamais un champignon sur la base de cette fiche.',
    carnetVide: 'Votre premier champignon vous attend',
    aideQuestion:
        'Comparez votre champignon à chaque réponse. Le schéma montre ce qu\'il faut repérer ; la photo, un exemple réel tiré de la branche.',
    videManges: 'Après une trouvaille comestible vérifiée, touchez les couverts pour la noter mangée.',
    tutoBienvenue: 'Identifions un champignon ensemble. Cela prend moins d\'une minute.',
    tutoReponses:
        'Touchez sur la carte le numéro de la réponse qui décrit votre champignon, question après question, jusqu\'à une espèce. Bloqué ? Le « ? » explique comment regarder.',
    tutoExemple: 'Pas de champignon sous la main ? Prenez un exemple.',
    tutoMange: 'Ne mangez jamais un champignon sans l\'avoir fait vérifier par un pharmacien ou un mycologue.',
  );

  static const toutes = {'mycelium': mycelium};
}

/// Configuration de l'app en cours (choisie à la compilation : --dart-define=APP=…).
final ConfigApp app = ConfigApp.toutes[const String.fromEnvironment('APP', defaultValue: 'mycelium')] ?? ConfigApp.mycelium;
