// Moteur Ombelle. Ce qui distingue une app de la gamme Ombelle d'une autre : nom, clés de stockage, vocabulaire
// du domaine et textes de prudence. Le reste du code (carte, clé, carnet, filtres) est commun.
// Les couleurs sont dans style.dart (Palette).

import 'saisons.dart';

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

  /// Deux clés selon la saison (avec feuilles / hiver), ou null pour une seule clé.
  final Saisons? saisons;

  /// Espèce proposée par le guide (« Prendre un exemple »).
  final String? exempleTuto;

  /// Cases en tête de fiche : (titre, champ de la fiche). Null : saison et sporée (mycélium).
  final List<(String, String)>? casFiche;

  /// Reprise des données de l'ancienne app Capacitor de mycélium (première ouverture sur Android).
  final bool repriseCapacitor;

  const ConfigApp({
    this.saisons,
    this.exempleTuto,
    this.casFiche,
    this.repriseCapacitor = false,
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
}

/// Configuration de l'app en cours, fixée par lancer() avant le premier écran.
late ConfigApp app;
