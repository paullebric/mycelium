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

  /// Plusieurs clés au choix, sans lien avec la date (sente : animal, empreintes, crottes).
  final ModesCle? modes;

  /// Espèce proposée par le guide (« Prendre un exemple »).
  final String? exempleTuto;

  /// Cases en tête de fiche : (titre, champ de la fiche). Null : saison et sporée (mycélium).
  final List<(String, String)>? casFiche;

  /// Reprise des données de l'ancienne app Capacitor de mycélium (première ouverture sur Android).
  final bool repriseCapacitor;

  /// Bouton « mangé » (vocabulaire app.mange) proposé pour toutes les espèces, pas seulement les comestibles.
  final bool mangeTous;

  /// Icône du bouton « mangé » : 'couverts', 'photo', 'hamecon' ou 'baies'.
  final String iconeMange;

  /// Effet à l'appui sur « Trouvé » : 'mycelium', 'feuilles', 'ecailles', 'piste' ou 'bulles'.
  final String effetTrouve;

  /// Effet à l'appui sur le 2e bouton : 'chapeaux', 'baies', 'photo', 'lune' ou 'coquillages'.
  final String effetMange;

  /// Titre de la rubrique « usages » de la fiche.
  final String rubriqueUsages;

  /// Mot devant le numéro d'urgence de l'avertissement d'ouverture.
  final String urgence;

  /// Début de phrase de l'urgence dans les réglages.
  final String urgenceCas;

  /// Note sous le choix du mois dans les filtres.
  final String noteMois;

  /// Ligne de la légende pour le signe « précaution » (null : pas de ligne).
  final String? legendePrecaution;

  /// Titre court de l'onglet « mangés » du carnet (par défaut : manges).
  final String? ongletManges;

  /// Carte en anneaux de marée (Estran) : la distance au centre d'une espèce suit sa zone (1 à 4).
  final Maree? maree;

  /// Icône de chaque case de statut (null : celles des champignons). Voir icones.dart :
  /// check, tiret, triangle, crane, bouclier, cercle, fleche, sablier, croc, eclair, main.
  final Map<String, String>? iconesStatuts;

  /// Couleur de chaque case de statut (null : vert, gris, orange, rouge).
  final Map<String, int>? couleursStatuts;

  /// Poussées du moment : à l'ouverture, la carte est filtrée sur le mois en cours et une notification l'annonce.
  final bool poussees;

  /// Signe « précaution » : 'point' (point d'exclamation), 'oeil' (à vérifier) ou 'regle' (taille minimale).
  final String iconePrecaution;

  const ConfigApp({
    this.saisons,
    this.modes,
    this.exempleTuto,
    this.casFiche,
    this.repriseCapacitor = false,
    this.mangeTous = false,
    this.iconeMange = 'couverts',
    this.effetTrouve = 'mycelium',
    this.effetMange = 'chapeaux',
    this.rubriqueUsages = 'USAGES',
    this.urgence = 'Intoxication',
    this.urgenceCas = 'En cas d\'intoxication',
    this.noteMois = 'Tranches larges : la pousse varie selon la météo, l\'altitude et la région.',
    this.legendePrecaution = 'Comestible seulement avec précautions',
    this.ongletManges,
    this.maree,
    this.iconesStatuts,
    this.couleursStatuts,
    this.iconePrecaution = 'point',
    this.poussees = false,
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

/// Dans l'app ombelle : retour à l'accueil de la gamme (null dans une app séparée).
void Function()? retourGamme;

/// Anneaux de marée : du haut de plage (zone 1) aux grandes marées (zone 4).
class Maree {
  /// Nom de chaque anneau, du centre vers le bord (ex. « Plage · toujours »).
  final List<String> noms;

  /// Teinte de fond de chaque anneau, du centre vers le bord.
  final List<int> couleurs;

  /// Coefficient de marée minimal pour atteindre chaque anneau (pour le filtre du coefficient du jour).
  final List<int> coefMin;

  /// Couleur de la mer autour de l'estran (fond de la carte), avec ses vaguelettes blanches ; null : fond de l'app.
  final int? mer;
  const Maree({required this.noms, required this.couleurs, required this.coefMin, this.mer});
}
