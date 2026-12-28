// The verses closest in meaning to a search (Daniel 2026-12-23: "wicked doom" should find Proverbs 16:4, "even the wicked
// for the day of bad"). search.js asks for them when few verses have the words themselves. All of it runs here in the
// reader's browser, on two sets of files that tools/search_near.py makes (its opening note says how):
//   data/near/0.json ...    for every ordinary English word, the words of Scripture closest to it in meaning
//   data/search-near.json   for every verse, the words other translations have where this one has another, by place
GHW.near = (() => {
const FILES = 1024, TEXTS = 9;
const ELSEWHERE = 1000; // places from here on: words that stand for none of our verse's words
const BEST = 600;       // how many verses are looked at closely
const json = u => fetch(GHW.ROOT + 'data/' + u).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
// keeps what f gives, unless it fails
const once = f => { const kept = new Map(); return (k, ...a) => { if (!kept.has(k)) kept.set(k, f(k, ...a).catch(e => { kept.delete(k); throw e; })); return kept.get(k); }; };
const file = once(k => json(`near/${k}.json`));
const bucket = w => { let h = 0; for (let i = 0; i < w.length; i++) h = Math.imul(h, 31) + w.charCodeAt(i) | 0; return (h >>> 0) % FILES; };
// the plain words an inflected one may come from, likeliest first (the same rules as bases() in tools/search_near.py)
function bases(w) {
  const out = [];
  for (const [end, put] of [['ies', 'y'], ['ied', 'y'], ['es', ''], ['s', ''], ['ing', ''], ['ing', 'e'], ['ed', ''], ['ed', 'e'], ['ly', '']]) {
    if (!w.endsWith(end) || w.length - end.length + put.length < 3) continue;
    const b = w.slice(0, -end.length) + put; out.push(b);
    if ((end === 'ing' || end === 'ed') && !put && b.length > 3 && b[b.length - 1] === b[b.length - 2]) out.push(b.slice(0, -1)); // begging, begged
  }
  return out;
}
// [[word of Scripture, how close (0 to 1)], ...] for an English word, or null when it isn't one (a name, a misspelling)
async function words(w) {
  for (const x of [w, ...bases(w)]) {
    const s = (await file(bucket(x)))[x];
    if (s !== undefined) return s.split(' ').filter(Boolean).map(y => { const [, a, n] = /^(\D+)(\d+)$/.exec(y); return [a, n / 100]; });
  }
  return null;
}
// All words of all verses as numbers, each with its place in the verse: first our own words (0, 1, 2 ...), then the other
// translations' words, at the place of the word of ours that they stand for. `sure` is a little less for a word that few of
// the nine texts have there. The page stays usable meanwhile: it's done a stretch of verses at a time.
const index = once(async (key, verses) => {
  const extra = (await json('search-near.json')).v, N = verses.length;
  if (extra.length !== N) throw new Error('search-near.json is for other verses');
  const ids = new Map(), id = w => { let k = ids.get(w); if (k === undefined) ids.set(w, k = ids.size); return k; };
  const SURE = Float32Array.from({length: TEXTS + 1}, (_, n) => (Math.max(n, 1) / TEXTS) ** .05);
  let size = 1 << 21, word = new Uint16Array(size), place = new Uint16Array(size), sure = new Float32Array(size), n = 0;
  const start = new Uint32Array(N + 1), length = new Uint16Array(N), others = new Uint8Array(ELSEWHERE);
  for (let i = 0; i < N; i++) {
    if (i % 2000 === 1999) await new Promise(r => setTimeout(r));
    if (n + 2000 > size) { const grow = a => { const b = new a.constructor(size * 2); b.set(a); return b; }; word = grow(word); place = grow(place); sure = grow(sure); size *= 2; }
    const own = verses[i].trim().split(' '), [count, ...row] = extra[i].split(' ');
    start[i] = n; length[i] = own.length;
    own.forEach((w, p) => { word[n] = id(w); place[n++] = p; others[p] = 0; });
    let at = -1, loose = ELSEWHERE;
    const known = +count === own.length; // else the verse was changed after that file was made, and the places are off
    for (const x of row) {
      const c = x.charCodeAt(0), d = x.charCodeAt(x.length - 1) - 48;
      if (c < 58) { at = c === 45 ? -1 : +x; continue; } // a place, or "-"
      const many = d < 10 ? d : 1; // "evil7": seven of the others have it
      word[n] = id(d < 10 ? x.slice(0, -1) : x); sure[n] = SURE[many];
      if (known && at >= 0) { place[n++] = at; others[at] += many; } else place[n++] = loose++;
    }
    for (let j = start[i], p = 0; p < own.length; j++, p++) sure[j] = SURE[Math.max(TEXTS - others[p], 1)];
  }
  start[N] = n;
  // how many verses have a word: a word found in few of them says more about which verse is meant
  const verses_ = new Uint32Array(ids.size), last = new Int32Array(ids.size).fill(-1);
  for (let i = 0; i < N; i++) for (let j = start[i]; j < start[i + 1]; j++) if (last[word[j]] !== i) { last[word[j]] = i; verses_[word[j]]++; }
  return {ids, word, place, sure, start, length, verses: verses_, N};
});
// the longest run of the typed words standing together in that order
function run(from, to, word, typed) {
  let best = 0;
  for (let j = from; j < to; j++) for (let i = 0; i < typed.length; i++) {
    let k = 0; while (i + k < typed.length && j + k < to && word[j + k] === typed[i + k]) k++;
    if (k > best) best = k;
  }
  return best;
}
// The closest verses, best first: [{i: which verse, p: points, at: places of our words that matched}, ...]
//   verses: every verse's text as search.js folds it, a space at both ends; kjv(i): the KJV's words for a verse, the same way
//   typed: the folded words typed, in order; only(i), if given: whether a verse is in the book or chapter searched
// Every typed word gives points for the closest word of the verse, up to 1 for the word itself (squared, so that one good
// match counts for more than two poor ones). One place in the verse can stand for one typed word only: the "bad" of "the day
// of bad" isn't both "wicked" and "doom". Then a little more for typed words that stand together in the verse, or in the same
// order as typed, and a little less for long verses.
async function find(verses, kjv, typed, only) {
  const uniq = [...new Set(typed)], n = uniq.length;
  const [ix, ...lists] = await Promise.all([index('', verses), ...uniq.map(words)]);
  const {ids, word, place, sure, start, length, N} = ix;
  const near = new Array(ids.size);
  const put = (w, k, c) => { const x = ids.get(w); if (x === undefined) return; const a = near[x] || (near[x] = new Float32Array(n)); if (c > a[k]) a[k] = c; };
  uniq.forEach((w, k) => { put(w, k, 1); for (const [x, c] of lists[k] || []) put(x, k, Math.min(c, .98)); });
  let weight = uniq.map(w => Math.max(Math.log((N + 1) / ((ix.verses[ids.get(w)] || 0) + 1)), .3) ** .25);
  const mean = weight.reduce((a, b) => a + b, 0); weight = weight.map(w => w / mean);
  // first quickly, the most points each verse can get
  const most = new Float32Array(N), top = new Float32Array(n);
  for (let i = 0; i < N; i++) {
    if (only && !only(i)) { most[i] = -9; continue; }
    top.fill(0); let any = false;
    for (let j = start[i]; j < start[i + 1]; j++) {
      const a = near[word[j]]; if (!a) continue;
      any = true; for (let k = 0; k < n; k++) { const c = a[k] * sure[j]; if (c > top[k]) top[k] = c; }
    }
    if (!any) { most[i] = -9; continue; }
    let p = 0; for (let k = 0; k < n; k++) p += weight[k] * top[k] * top[k];
    most[i] = p - .1 / n * Math.log(length[i]);
  }
  const least = Math.max(most.slice().sort()[Math.max(N - BEST, 0)], -8), order = typed.map(w => ids.get(w) ?? -1), out = [];
  for (let i = 0; i < N; i++) {
    if (most[i] < least) continue;
    const hits = [];
    for (let j = start[i]; j < start[i + 1]; j++) { const a = near[word[j]]; if (a) for (let k = 0; k < n; k++) if (a[k]) hits.push([(a[k] * sure[j]) ** 2, k, place[j]]); }
    hits.sort((a, b) => b[0] - a[0]);
    const used = new Map(), done = new Set();
    let p = 0, m = 0;
    for (const [c, k, at] of hits) { if (done.has(k) || used.has(at)) continue; done.add(k); used.set(at, c); p += weight[k] * c; }
    if (n > 1) {
      const ours = [...used].filter(([at]) => at < ELSEWHERE).sort((a, b) => a[0] - b[0]);
      for (let z = 1; z < ours.length; z++) m += Math.min(ours[z][1], ours[z - 1][1]) * Math.exp(-(ours[z][0] - ours[z - 1][0] - 1) / 4);
      if (used.size > 1) m *= .15 / (used.size - 1);
      const k = kjv(i).trim().split(' ').map(w => ids.get(w) ?? -2);
      const r = Math.max(run(start[i], start[i] + length[i], word, order), run(0, k.length, k, order));
      if (r > 1) m += .2 * Math.min(r - 1, 6);
    }
    out.push({i, p, s: p + (m - .1 * Math.log(length[i])) / n, at: new Set([...used.keys()].filter(at => at < ELSEWHERE))});
  }
  return out.sort((a, b) => b.s - a.s || a.i - b.i);
}
return {find, words};
})();
