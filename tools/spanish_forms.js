// Checks that docs/es.js can say every form description of the word box in Spanish (GHW_FORM there): runs every line of
// "g" in docs/data/orig/<book>/<chapter>.json through it and lists the pieces that stayed in English.
//   node tools/spanish_forms.js          one line with the count; exit code 1 if a piece is unknown
//   node tools/spanish_forms.js -v       also prints 40 lines in both languages
const fs = require('fs'), path = require('path'), vm = require('vm');
const docs = path.join(__dirname, '..', 'docs');
const window = {}, document = { head: { append() {} }, createElement: () => ({}) };
vm.runInNewContext(fs.readFileSync(path.join(docs, 'es.js'), 'utf8'), { window, document, Object });
const lines = new Set();
for (const book of fs.readdirSync(path.join(docs, 'data', 'orig'))) {
  const dir = path.join(docs, 'data', 'orig', book);
  if (book === 'words' || !fs.statSync(dir).isDirectory()) continue;
  for (const f of fs.readdirSync(dir)) JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')).g.forEach(x => lines.add(x));
}
const bad = new Map();
for (const s of lines) for (const w of window.GHW_FORM.unknown(s)) bad.set(w, (bad.get(w) || []).concat(s));
if (process.argv.includes('-v')) [...lines].filter((s, i) => i % Math.ceil(lines.size / 40) === 0).forEach(s => console.log(s + '\n    ' + window.GHW_FORM(s)));
for (const [w, at] of bad) console.log(`  not in docs/es.js: "${w}" (${at.length} lines, such as: ${at[0]})`);
console.log(`${lines.size} form descriptions, ${bad.size ? bad.size + ' pieces still in English' : 'all said in Spanish'}`);
process.exit(bad.size ? 1 : 0);
