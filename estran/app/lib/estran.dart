// Estran : ce qui est propre à l'app (textes, vocabulaire de la pêche à pied, couleurs, anneaux de marée).
// Le reste vient du moteur Ombelle.
import 'dart:ui' show Color;

import 'package:ombelle_moteur/moteur.dart';

/// Palette « écume, ardoise & algues ».
const paletteEstran = Palette(
  fond: Color(0xFFFAFBF9),
  panneau: Color(0xFFFDFEFD),
  panneau2: Color(0xFFFFFFFF),
  texte: Color(0xFF24323C),
  accent: Color(0xFF3F5E6E),
  accent2: Color(0xFF5E8F4E),
  gris: Color(0xFF5E6E76),
  gris2: Color(0xFF93A2A8),
  gris3: Color(0xFF3A4A53),
  surAccent: Color(0xFFFFFFFF),
  creux: Color(0xFFE5EDE9),
  panneau3: Color(0xFFF1F5F3),
  eteint: Color(0xFFCCD8D4),
  eteint2: Color(0xFFD7E1DD),
  eteint3: Color(0xFFE3EBE7),
  teinte: Color(0xFFFBE3DA),
  teinte2: Color(0xFFE1ECDD),
  accentClair: Color(0xFF6F8E9C),
  danger: Color(0xFFFF5A3C),
  comestible: Color(0xFF46D17D),
  clair: true,
);

const configEstran = ConfigApp(
  id: 'estran',
  nom: 'estran',
  exempleTuto: 'cerastoderma-edule',
  casFiche: [('Marée', 'maree'), ('Taille minimale', 'taille_min'), ('Taille', 'taille'), ('Milieu', 'habitat'), ('Côtes', 'region')],
  rubriqueUsages: 'PÊCHE ET CUISINE',
  urgence: 'Piqûre ou intoxication',
  urgenceCas: 'En cas de piqûre (vive, méduse) ou d\'intoxication par des coquillages',
  noteMois: 'Mois où l\'espèce se trouve ou se récolte le mieux.',
  legendePrecaution: 'Réglementée : taille minimale, zones et dates',
  ongletManges: 'Pêchés',
  maree: Maree(
    noms: ['Plage · toujours', 'Sable mouillé · coef < 70', 'Rochers · coef 70 à 95', 'Laminaires · coef > 95'],
    couleurs: [0xFFF3E9CF, 0xFFE4DFC9, 0xFFCBD7CF, 0xFF9FBCC2],
    coefMin: [0, 45, 70, 95],
    mer: 0xFF7E9FAE,
  ),
  statuts: {
    'comestible': ('Comestible', 'Comestibles', 'COMESTIBLE'),
    'sans-interet': ('Sans intérêt', 'Sans intérêt', 'SANS INTÉRÊT'),
    'toxique': ('Protégé', 'Protégés', 'PROTÉGÉ'),
    'mortel': ('Dangereux', 'Dangereux', 'DANGEREUX'),
  },
  iconesStatuts: {'comestible': 'check', 'sans-interet': 'tiret', 'toxique': 'bouclier', 'mortel': 'eclair'},
  couleursStatuts: {'toxique': 0xFF3B8FE0, 'mortel': 0xFFFF9F1C},
  iconePrecaution: 'regle',
  iconeMange: 'hamecon',
  legendeStatuts: {
    'mortel': 'pique ou brûle : ne pas toucher · double cercle, éclair',
    'toxique': 'protégé ou pêche interdite · cercle tireté, bouclier',
    'sans-interet': 'sans intérêt culinaire · pointillés, tiret',
    'comestible': 'comestible, dans le respect des règles · trait plein, coche',
  },
  titreCarte: 'ESTRAN DE FRANCE',
  rubriqueMois: 'MOIS DE RÉCOLTE',
  jourSortie: 'marée',
  joursSortie: 'marées',
  mange: 'Pêché',
  manges: 'Pêchés',
  mangeeF: 'pêchée',
  mangeesF: 'pêchées',
  avertTitre: 'Avant chaque marée : horaires, zones ouvertes, tailles minimales.',
  avertVerifier:
      'Les coquillages filtrent l\'eau et peuvent concentrer des toxines invisibles : ne ramassez que dans les zones classées et ouvertes (mairie, ARS, Ifremer). La marée remonte vite : partez au moins une heure avant la basse mer et revenez tôt.',
  titreGestes: 'LES BONS GESTES EN 4 POINTS',
  gestes: [
    'Vérifier l\'heure de la marée et l\'ouverture de la zone avant de partir',
    'Respecter les tailles minimales et les quantités autorisées',
    'Remettre chaque pierre retournée à sa place',
    'Ne jamais se laisser surprendre par la marée montante',
  ],
  alerteFiche: 'Une erreur peut coûter cher (toxines, espèce protégée) : ',
  alerteFicheVerifier: 'en cas de doute, ne ramassez pas et demandez à un connaisseur.',
  piedFiche: 'Outil pédagogique : vérifiez toujours la réglementation locale et l\'ouverture sanitaire de la zone. Urgence : 15 ou 112.',
  carnetVide: 'Votre première pêche vous attend',
  aideQuestion: 'Comparez votre trouvaille à chaque réponse. Le schéma montre ce qu\'il faut repérer ; la photo, un exemple réel tiré de la branche.',
  videManges: 'Après avoir pêché une espèce identifiée, touchez l\'icône pour la noter.',
  tutoBienvenue: 'Identifions une trouvaille de l\'estran ensemble. Cela prend moins d\'une minute.',
  tutoReponses:
      'Touchez sur la carte le numéro de la réponse qui décrit votre trouvaille, question après question, jusqu\'à une espèce. Plus une espèce est loin du centre, plus il faut un fort coefficient pour l\'atteindre.',
  tutoExemple: 'Rien sous la main ? Prenez un exemple.',
  tutoMange: 'Notez vos pêches, en respectant tailles et quantités.',
);
