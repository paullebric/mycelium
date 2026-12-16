// mycélium : ce qui est propre à l'app (textes, vocabulaire, couleurs). Le reste vient du moteur Ombelle.
import 'dart:ui' show Color;

import 'package:ombelle_moteur/moteur.dart';

const configMycelium = ConfigApp(
  repriseCapacitor: true,
  id: 'mycelium',
  nom: 'mycélium',
  statuts: {
    'comestible': ('Comestible', 'Comestibles', 'COMEST.'),
    'sans-interet': ('Sans intérêt', 'Sans intérêt', 'SANS INT.'),
    'toxique': ('Toxique', 'Toxiques', 'TOXIQUE'),
    'mortel': ('Mortel', 'Mortels', 'MORTEL'),
  },
  iconePrecaution: 'oeil',
  poussees: true,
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

const paletteMycelium = Palette(
  fond: Color(0xFF0C120F),
  panneau: Color(0xFF121A15),
  panneau2: Color(0xFF17211B),
  texte: Color(0xFFE6EEE8),
  accent: Color(0xFF8DF5C0),
  accent2: Color(0xFFFFB547),
  danger: Color(0xFFFF5A3C),
  gris: Color(0xFF8FA39A),
  gris2: Color(0xFF5F7269),
  gris3: Color(0xFFB9C7C0),
  comestible: Color(0xFF46D17D),
  surAccent: Color(0xFF0C120F),
  creux: Color(0xFF141C17),
  panneau3: Color(0xFF1A221D),
  eteint: Color(0xFF2C3A33),
  eteint2: Color(0xFF2A3630),
  eteint3: Color(0xFF1F2A24),
  teinte: Color(0xFF182A21),
  teinte2: Color(0xFF241C0E),
  accentClair: Color(0xFFA6F9CF),
);
