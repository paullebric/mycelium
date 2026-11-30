// Copie les données de mycélium (les mêmes que le site) dans l'app Flutter.
// Usage (depuis la racine du projet) : node app-flutter/donnees.js
// Écrit app-flutter/assets/donnees/donnees.json et les photos (miniatures 240 px, HD 800 px).
const fs = require('fs'), path = require('path');
const R = (...p) => path.join(__dirname, '..', ...p), A = (...p) => path.join(__dirname, 'assets', ...p);
const lire = f => JSON.parse(fs.readFileSync(R(f), 'utf8'));
const cle = lire('data/cle.json'), especes = lire('data/especes.json'), courtes = lire('data/reponses_courtes.json');
(function fusion(q) { if (q.espece) return; const c = courtes[q.id]; q.options.forEach((o, i) => { if (c && c[i]) o.court = c[i]; fusion(o.suite); }); })(cle);
const meta = lire('data/photos.json'), photos = {};
for (const d of ['photos', 'photos-hd']) { fs.rmSync(A(d), { recursive: true, force: true }); fs.mkdirSync(A(d), { recursive: true }); }
for (const [id, p] of Object.entries(meta)) {
  const f = R('data', 'photos', id + '.jpg');
  if (!fs.existsSync(f)) continue;
  fs.copyFileSync(f, A('photos', id + '.jpg'));
  photos[id] = { auteur: p.auteur, licence: p.licence, url: p.url, fichier: p.fichier };
  for (const ext of ['webp', 'jpg']) {
    const h = R('data', 'photos-hd', id + '.' + ext);
    if (fs.existsSync(h)) { fs.copyFileSync(h, A('photos-hd', id + '.' + ext)); photos[id].hd = id + '.' + ext; break; }
  }
}
// Schémas dessinés (les mêmes que le site : src/schema.js), un fichier SVG par espèce, et ceux de l'aide « Comment regarder ? »
const Schema = require(R('src', 'schema.js'));
fs.rmSync(A('schemas'), { recursive: true, force: true }); fs.mkdirSync(A('schemas'), { recursive: true });
for (const e of especes) fs.writeFileSync(A('schemas', e.id + '.svg'), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 110 110">${Schema.dessiner(e.schema, e.id)}</svg>`);
const app = fs.readFileSync(R('src', 'app.js'), 'utf8'), debSch = app.indexOf('var SCH = {'), finSch = app.indexOf('};', debSch);
const SCH = eval('(' + app.slice(debSch + 'var SCH = '.length, finSch + 1) + ')');
for (const [n, svg] of Object.entries(SCH)) fs.writeFileSync(A('schemas', 'aide-' + n + '.svg'), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 150 84">${svg}</svg>`);
const version = lire('version.json');
// numéro de version de l'app (le même que le site) : version.json → pubspec.yaml
const pubspec = path.join(__dirname, 'pubspec.yaml');
fs.writeFileSync(pubspec, fs.readFileSync(pubspec, 'utf8').replace(/^version: .*$/m, `version: ${version.version}.0+${version.versionCode}`));
const aide = fs.existsSync(R('data/aide_photos.json')) ? lire('data/aide_photos.json') : {};
fs.mkdirSync(A('donnees'), { recursive: true });
fs.writeFileSync(A('donnees', 'donnees.json'), JSON.stringify({ cle, especes, photos, aide, version }));
console.log(`app-flutter : ${especes.length} espèces, ${Object.keys(photos).length} photos, ${especes.length} schémas + ${Object.keys(SCH).length} d'aide, version ${version.version}`);
