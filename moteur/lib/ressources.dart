// Où le moteur lit les fichiers d'une app (données, photos, schémas) :
// - dans l'app elle-même (apps séparées : assets/…),
// - dans un dossier téléchargé (app ombelle : pack Google Play de chaque app),
// - sur le réseau (essais de l'app ombelle dans un navigateur).
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/services.dart' show rootBundle;
import 'package:flutter_svg/flutter_svg.dart';
import 'package:http/http.dart' as http;
import 'package:material_ui/material_ui.dart';

abstract class Ressources {
  const Ressources();
  Future<String> texte(String rel);
  Future<Uint8List> octets(String rel);
  ImageProvider image(String rel);
  Widget svg(String rel, {BoxFit fit = BoxFit.contain, AlignmentGeometry alignment = Alignment.center});
}

/// Fichiers rangés dans l'app (dossier assets/).
class RessourcesApp extends Ressources {
  const RessourcesApp();
  @override
  Future<String> texte(String rel) => rootBundle.loadString('assets/$rel');
  @override
  Future<Uint8List> octets(String rel) async => (await rootBundle.load('assets/$rel')).buffer.asUint8List();
  @override
  ImageProvider image(String rel) => AssetImage('assets/$rel');
  @override
  Widget svg(String rel, {BoxFit fit = BoxFit.contain, AlignmentGeometry alignment = Alignment.center}) =>
      SvgPicture.asset('assets/$rel', fit: fit, alignment: alignment);
}

/// Fichiers d'un dossier du téléphone (pack téléchargé).
class RessourcesDossier extends Ressources {
  final String dossier;
  const RessourcesDossier(this.dossier);
  File _f(String rel) => File('$dossier/$rel');
  @override
  Future<String> texte(String rel) => _f(rel).readAsString();
  @override
  Future<Uint8List> octets(String rel) => _f(rel).readAsBytes();
  @override
  ImageProvider image(String rel) => FileImage(_f(rel));
  @override
  Widget svg(String rel, {BoxFit fit = BoxFit.contain, AlignmentGeometry alignment = Alignment.center}) => FutureBuilder<Uint8List>(
    future: octets(rel),
    builder: (_, s) => s.hasData ? SvgPicture.memory(s.data!, fit: fit, alignment: alignment) : const SizedBox.shrink(),
  );
}

/// Fichiers servis à une adresse web (essais dans un navigateur).
class RessourcesReseau extends Ressources {
  final String base; // se termine par « / »
  RessourcesReseau(this.base);
  @override
  Future<String> texte(String rel) async => utf8.decode(await octets(rel));
  @override
  Future<Uint8List> octets(String rel) async {
    final r = await http.get(Uri.parse('$base$rel'));
    if (r.statusCode != 200) throw Exception('$base$rel : ${r.statusCode}');
    return r.bodyBytes;
  }
  @override
  ImageProvider image(String rel) => NetworkImage('$base$rel');
  @override
  Widget svg(String rel, {BoxFit fit = BoxFit.contain, AlignmentGeometry alignment = Alignment.center}) =>
      SvgPicture.network('$base$rel', fit: fit, alignment: alignment);
}

/// Ressources de l'app en cours.
Ressources ressources = const RessourcesApp();
