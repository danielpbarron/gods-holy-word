// The search page, search/?q=... (Daniel 2026-12-19): the box in every page's header opens it. Every word typed must appear, whole
// or partial, in any order, in Scripture and in the articles, like Bible Gateway. A reference ("John 3:16") never gets
// here: refs.js, loaded first, goes to the passage. Words with a book or chapter ("faith in hebrews 11"; GHW.scope in
// refs.js) are searched in that place only, without the articles (Daniel 2026-12-27).
(() => {
const app = document.getElementById('app');
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fold = s => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ');
// Text in quotes ("..." or “...”) is one fragment, words in that order (Daniel 2026-12-19), and whole words only
// (Daniel 2026-12-20: "vessel" in quotes finds vessel, not vessels). Other words are separate and match partly.
// A term is {t: folded text, w: whole words only, q: it was in quotes}.
const QUOTE = /["“”„]([^"“”„]*)["“”„]?/g;
const terms = q => {
  const out = new Map();
  for (const m of q.matchAll(QUOTE)) { const t = fold(m[1]).trim(); if (t) out.set('w' + t, {t, w: true, q: true}); }
  // words with an apostrophe (Daniel 2026-12-20: "God's love" matched "Gods"): a possessive finds the word itself,
  // whole (God's -> God and God's, not Gods); other ones are found as typed (don't)
  const rest = q.replace(QUOTE, ' ').replace(/[\p{L}\p{N}]+(?:['’‘][\p{L}\p{N}]+)+/gu, m => {
    const pos = /['’‘]s$/i.test(m), t = fold(pos ? m.slice(0, -2) : m).trim();
    if (t && !out.has('w' + t)) out.set('w' + t, {t, w: true});
    return ' ';
  });
  for (const t of fold(rest).split(' ')) if (t && !out.has('w' + t)) out.set('p' + t, {t, w: false});
  return [...out.values()];
};
// a search term as a regular expression on the original text (a quoted fragment allows any spaces or punctuation between its words)
const termRe = ({t, w}) => (w ? '(?<![\\p{L}\\p{N}])' : '') + t.split(' ').map(reEsc).join('[^\\p{L}\\p{N}]+') + (w ? '(?![\\p{L}\\p{N}])' : '');
// does folded text (padded with a space at each end) contain the term
const has = (hay, {t, w}) => hay.includes(w ? ' ' + t + ' ' : t);
let SV = null, SA = null;
function loadSearch() {
  if (!SV) SV = fetch(GHW.ROOT + 'data/search-verses.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(d => ({b: d.b, his: d.his, v: d.v.map(x => [...x, ' ' + fold(x[3]) + ' '])})).catch(e => { SV = null; throw e; });
  if (!SA) SA = fetch(GHW.ROOT + 'data/search-articles.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(d => d.map(([u, t, x, n = '']) => ({u, t, x, fn: ' ' + fold(n).trim() + ' ', ft: ' ' + fold(t).trim() + ' ', fx: ' ' + fold(x) + ' '}))).catch(e => { SA = null; throw e; });
  return Promise.all([SV, SA]);
}
const reEsc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
// <mark> every place a search word appears (case-insensitive; text is escaped first), and the words numbered in `at`
// (counted as fold() leaves them, the first one is 0)
function marks(text, ts, at) {
  const spots = [];
  const re = ts.length && new RegExp(ts.slice().sort((a, b) => b.t.length - a.t.length).map(termRe).join('|'), 'giu');
  if (re) for (const m of text.matchAll(re)) spots.push([m.index, m.index + m[0].length]);
  if (at) {
    let n = 0;
    for (const m of text.matchAll(/[\p{L}\p{N}\p{M}]+/gu)) if (/[\p{L}\p{N}]/u.test(m[0]) && at.has(n++)) spots.push([m.index, m.index + m[0].length]);
    spots.sort((a, b) => a[0] - b[0]);
  }
  let out = '', i = 0;
  for (const [a, b] of spots) if (b > i) { const from = Math.max(a, i); out += esc(text.slice(i, from)) + '<mark>' + esc(text.slice(from, b)) + '</mark>'; i = b; }
  return out + esc(text.slice(i));
}
function count(hay, {t, w}) { if (w) t = ' ' + t + ' '; let n = 0, i = 0; while ((i = hay.indexOf(t, i)) >= 0) { n++; i += t.length - (w ? 1 : 0); } return n; }
// a piece of the article around the first place a search word appears, and that word for a #:~:text= link
function snippet(x, ts) {
  const re = new RegExp(ts.map(termRe).join('|'), 'iu');
  const m = re.exec(x); const at = m ? m.index : 0;
  let a = Math.max(0, at - 90), z = Math.min(x.length, at + 170);
  if (a > 0) a = x.indexOf(' ', a) + 1; if (z < x.length) z = Math.max(x.lastIndexOf(' ', z), at + 1);
  let word = '';
  if (m) { let s = at, e = at + m[0].length; while (s > 0 && /[\p{L}\p{N}'’]/u.test(x[s - 1])) s--; while (e < x.length && /[\p{L}\p{N}'’]/u.test(x[e])) e++; word = x.slice(s, e); }
  return {html: (a > 0 ? '… ' : '') + marks(x.slice(a, z), ts) + (z < x.length ? ' …' : ''), word};
}
// "Did you mean this verse?" (Daniel 2026-12-20): when this translation has fewer than ALT_UNDER verses with all the
// words, look for verses that have them in another translation's wording (KJV, KJV in modern words, BSB, YLT, BLB; all public domain), and
// show those verses in this translation's own text. data/search-alt.json holds, per verse and translation, only the
// words that translation uses there and this one doesn't (tools/search_alt.py); the reader never sees its text.
const ALT_UNDER = 5;
let SALT = null;
function loadAlt() {
  if (!SALT) SALT = fetch(GHW.ROOT + 'data/search-alt.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(d => { const m = d.t.indexOf('KJV (in modern words)'), k = d.t.indexOf('KJV');
      // the modern-words column holds only what it adds to the KJV's words
      return {t: d.t, v: d.v.map(row => row.map((x, i) => i === m && row[k] ? row[k] + ' ' + x : x).map(x => x.trim() ? ' ' + x.trim() + ' ' : ''))}; }).catch(e => { SALT = null; throw e; });
  return SALT;
}
// verses (not already found) where every word is in this translation's verse or in one other translation's words for it;
// quoted phrases count as their separate whole words there, since the word order isn't kept.
// Ranking (Daniel 2026-12-20, after "the Lord is a man" offered Isaiah 6:11 before Exodus 15:3): the other translations'
// word order isn't kept, so closeness is judged on this translation's own wording: first the longest run of the search
// words standing together in order in the verse ("is a man"), then how many search words the verse itself has, then how
// many translations have them all, then shorter verses.
// The KJV column holds the whole KJV verse in order, so quoted phrases are checked against it too, and the run counts
// the longer of this translation's and the KJV's ("the Lord is a man" -> Exodus 15:3 first).
function run(text, qw) {
  const sw = text.trim().split(' '); let best = 0;
  for (let j = 0; j < sw.length; j++) for (let i = 0; i < qw.length; i++) {
    let k = 0; while (i + k < qw.length && j + k < sw.length && sw[j + k].startsWith(qw[i + k])) k++;
    if (k > best) best = k;
  }
  return best;
}
function altHits(V, ALT, ts, skip, q, inside) {
  const ws = ts.flatMap(t => t.w ? t.t.split(' ').map(x => ({t: x, w: true})) : [t]);
  const qw = fold(q.replace(/["“”„]/g, ' ')).trim().split(' ');
  const phrases = ts.filter(t => t.w && t.t.includes(' ')), ki = ALT.t.indexOf('KJV');
  const out = [];
  V.v.forEach((x, i) => {
    if (skip.has(i) || !inside(x)) return;
    const own = ws.map(t => has(x[4], t));
    if (own.every(Boolean)) return;
    const row = ALT.v[i], names = [];
    row.forEach((bag, k) => { if (bag && ws.every((t, j) => own[j] || has(bag, t))) names.push(ALT.t[k]); });
    // the KJV in modern words has every KJV word, so name it only when the KJV itself didn't match
    if (names.includes('KJV')) names.splice(names.indexOf('KJV (in modern words)'), names.includes('KJV (in modern words)') ? 1 : 0);
    if (!names.length) return;
    const kjv = row[ki] || '';
    const ph = phrases.filter(t => has(x[4], t) || has(kjv, t)).length;
    out.push({i, names, ph, r: Math.max(run(x[4], qw), kjv ? run(kjv, qw) : 0), o: own.filter(Boolean).length});
  });
  return out.sort((a, b) => b.ph - a.ph || b.r - a.r || b.o - a.o || b.names.length - a.names.length || V.v[a.i][3].length - V.v[b.i][3].length || a.i - b.i);
}
// The verses closest in meaning (Daniel 2026-12-23: "wicked doom" should find Proverbs 16:4, "even the wicked for the day of
// bad"), for a search that finds little by the words themselves. near.js puts all verses in order; here the ones already
// listed (skip) and the poor ones are left out. A verse needs 55 to 70 percent of the best one's points, more for longer
// searches, and none are listed when even the best has few (p goes from 0 to 1, for a verse with every word; "pope" is close
// to nothing in Scripture). Text in quotes stays exact: a verse must have it, here or in the KJV.
const NEAR_UNDER = 10, NEAR_MOST = 50;
async function nearHits(V, ts, q, skip, inside) {
  if (ts.every(t => t.q)) return [];
  const ALT = await loadAlt(), k = ALT.t.indexOf('KJV'), exact = ts.filter(t => t.q);
  const typed = fold(q.replace(/["“”„]/g, ' ').replace(/([\p{L}\p{N}])['’‘]s(?![\p{L}\p{N}])/giu, '$1')).trim().split(' ');
  const n = new Set(typed).size, least = n > 1 ? .5 : .4, part = n > 1 ? Math.min(.45 + .05 * n, .7) : .6;
  const all = await GHW.near.find(V.v.map(x => x[4]), i => ALT.v[i][k], typed, i => inside(V.v[i]));
  if (!all.length) return [];
  const best = Math.max(...all.map(h => h.p)), enough = best < least ? Infinity : best * part;
  return all.filter(h => h.p >= enough && !skip.has(h.i) && exact.every(t => has(V.v[h.i][4], t) || has(ALT.v[h.i][k], t))).slice(0, NEAR_MOST);
}
// How closely an article matches (Daniel 2026-12-20), best first:
//  is   the search is the article's whole title, its title up to the first comma, colon or question mark, or its whole name
//       on the Articles list ("christmas" -> Christmas, A Biblical Perspective; Daniel 2026-12-25)
//  ph   the words as typed, in that order (how many times)
//  near the most of the words close together (within a stretch about as long as the search, so slightly different
//       wording, like a verse quoted in another translation, still counts)
//  ti   words in the title or in the name on the Articles list
//  pos  where that close group first appears, in rough steps (an article that opens with the words is likely about them)
//  w    the shortest stretch holding every word, in rough steps
// and last, how often the words appear.
const bare = s => s.trim().replace(/^(?:the|an?) /, '');
function closeness(a, ts, q) {
  const typed = fold(q.replace(/["“”„]/g, ' ')).trim(), phrase = ts.length > 1 ? typed : '';
  const is = [a.t, a.t.split(/[,:?]/)[0], a.fn].some(n => bare(fold(n)) === bare(typed)) ? 1 : 0;
  let ph = 0;
  if (phrase) for (let i = a.fx.indexOf(phrase); i >= 0; i = a.fx.indexOf(phrase, i + 1)) ph++;
  const ti = ts.filter(t => (a.ft + a.fn).includes(' ' + t.t + (t.w ? ' ' : ''))).length; // words that start a word of the title
  if (ts.length < 2) return {is, ph, near: 0, pos: 0, w: 0, ti};
  // every place each word appears in the body, then the shortest stretch that has one of each
  const at = [];
  // here a word counts only where a word starts with it ("he" in "her", not in "the"), so short words don't match everywhere
  ts.forEach((t, k) => { const n = ' ' + t.t + (t.w ? ' ' : ''); for (let i = a.fx.indexOf(n); i >= 0; i = a.fx.indexOf(n, i + 1)) at.push([i, k]); });
  if (!at.length) return {is, ph, near: 0, pos: 0, w: 99, ti};
  at.sort((x, y) => x[0] - y[0]);
  const seen = new Array(ts.length).fill(0); let have = 0, best = Infinity;
  for (let i = 0, j = 0; j < at.length; j++) {
    if (!seen[at[j][1]]++) have++;
    while (have === ts.length) { best = Math.min(best, at[j][0] - at[i][0]); if (!--seen[at[i][1]]) have--; i++; }
  }
  // the most of the words found together in a stretch about as long as the search (wording that's close but not the same)
  const span = Math.round(phrase.length * 1.5) + 20; seen.fill(0); have = 0; let near = 0, pos = 0;
  for (let i = 0, j = 0; j < at.length; j++) {
    if (!seen[at[j][1]]++) have++;
    while (at[j][0] - at[i][0] > span) { if (!--seen[at[i][1]]) have--; i++; }
    if (have > near) { near = have; pos = at[i][0]; }
  }
  // pos: where that closest group first appears, in rough steps (an article that opens with the words is likely about them)
  return {is, ph, near, pos: Math.ceil(Math.log2(pos / 200 + 1)), w: Math.ceil(Math.log2(best + 2) * 2), ti};
}
// Spelling: a typed word (not in quotes, 4+ letters) that's in no verse of this translation, in none of the other
// translations' words, isn't an English word that near.js knows ("cremation" isn't a misspelled "creation") and isn't a
// word of the articles ("christmas" isn't a misspelled "christian", Daniel 2026-12-25) is
// replaced by the nearest word of this translation or of an article's title (1 letter off, 2 for words of 7+ letters,
// a swap of two letters counting as 1). A name (data/search-names.json) is only replaced by a word that
// sounds like it, with the same consonants and last letter: "shepard" is likely "shepherd", but "ramadan" isn't "baladan". See the order below. Returns the new query, the query to show with
// the changed words in bold, and the original with those words in quotes (quoted words are never changed).
let VOCAB = null;
function vocab(V) {
  if (!VOCAB) { const m = new Map(); for (const x of V.v) for (const w of x[4].trim().split(' ')) if (w) m.set(w, (m.get(w) || 0) + 1); VOCAB = {m, all: ' ' + [...m.keys()].join(' ') + ' '}; }
  return VOCAB;
}
// The articles' words: every word of a title, and those in ART_LEAST or more articles (one or two may share a typo)
const ART_LEAST = 3;
let ARTWORDS = null;
function artWords(A) {
  if (!ARTWORDS) {
    const n = new Map(), title = new Set();
    for (const a of A) {
      const t = (a.ft + a.fn).split(' ').filter(Boolean);
      for (const w of t) title.add(w);
      for (const w of new Set([...t, ...a.fx.split(' ')])) if (w) n.set(w, (n.get(w) || 0) + 1);
    }
    ARTWORDS = {n, title, has: w => title.has(w) || n.get(w) >= ART_LEAST};
  }
  return ARTWORDS;
}
const sound = w => w[0] + w[w.length - 1] + w.slice(1).replace(/[aeiouyh]/g, '').replace(/(.)\1+/g, '$1');
let NAMES = null;
function names() {
  if (!NAMES) NAMES = fetch(GHW.ROOT + 'data/search-names.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(d => new Set(d.w.split(' '))).catch(e => { NAMES = null; throw e; });
  return NAMES;
}
let ALTWORDS = null;
function dist(a, b, max) {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  const d = [...Array(a.length + 1)].map((_, i) => [i, ...Array(b.length).fill(0)]);
  for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) {
    let low = Infinity;
    for (let j = 1; j <= b.length; j++) {
      const c = a[i - 1] === b[j - 1] ? 0 : 1;
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c);
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
      low = Math.min(low, d[i][j]);
    }
    if (low > max) return max + 1;
  }
  return d[a.length][b.length];
}
async function spellFix(V, A, ts, q) {
  const vb = vocab(V), art = artWords(A);
  let odd = ts.filter(t => !t.w && t.t.length >= 4 && !vb.all.includes(t.t) && !art.has(t.t));
  if (!odd.length) return null;
  try {
    if (!ALTWORDS) { const ALT = await loadAlt(); ALTWORDS = ' ' + [...new Set(ALT.v.flatMap(r => r.join(' ').split(' ')))].join(' ') + ' '; }
    odd = odd.filter(t => !ALTWORDS.includes(t.t));
    const known = await Promise.all(odd.map(t => GHW.near.words(t.t)));
    odd = odd.filter((t, i) => !known[i]);
  } catch (e) {}
  if (!odd.length) return null;
  const real = await names().catch(() => new Set());
  let nq = q, html = esc(q), orig = q, n = 0;
  for (const t of odd) {
    const max = t.t.length >= 7 ? 2 : 1, name = real.has(t.t);
    // nearest first; then same first letter, length closest, and more common. Words used only once or twice (often a
    // typo in the text itself, like "sheperd" in Mark 6:34) lose to any commoner candidate.
    let cands = [];
    for (const [w, c] of [...vb.m, ...[...art.title].filter(w => !vb.m.has(w)).map(w => [w, art.n.get(w)])]) {
      const d = dist(t.t, w, max);
      if (d <= max && (!name || sound(w) === sound(t.t))) cands.push({w, c, k: d * 10 + (w[0] !== t.t[0] ? 5 : 0) + 2 * Math.abs(w.length - t.t.length) - 2 * Math.log(c)});
    }
    if (cands.some(x => x.c >= 3)) cands = cands.filter(x => x.c >= 3);
    if (!cands.length) continue;
    const best = cands.sort((a, b) => a.k - b.k)[0].w;
    const re = new RegExp(`(?<![\\p{L}\\p{N}])${reEsc(t.t)}(?![\\p{L}\\p{N}])`, 'giu');
    if (!re.test(fold(q))) continue;
    const wre = () => new RegExp(`(?<![\\p{L}\\p{N}])${reEsc(t.t)}(?![\\p{L}\\p{N}])`, 'giu');
    const cased = m => m[0] !== m[0].toLowerCase() ? best[0].toUpperCase() + best.slice(1) : best;
    nq = nq.replace(wre(), cased); html = html.replace(wre(), m => '<b>' + esc(cased(m)) + '</b>'); orig = orig.replace(wre(), m => '"' + m + '"'); n++;
  }
  return n ? {q: nq, html, orig} : null;
}
const SHOW = {v: 100, a: 25, d: 10, n: 10};
let lists = {}; // what the "Show all" buttons add from: [the whole list, what turns one into HTML]
const asked = () => new URLSearchParams(location.search).get('q') || '';
let shown = null;
async function show() {
  const q = shown = asked();
  document.title = `${q ? q + ' · ' : ''}Search · God's Holy Word`;
  const box = document.getElementById('q'); if (document.activeElement !== box) box.value = q;
  const sc = GHW.scope(q), tail = sc ? ' in ' + sc.name : '';
  const inside = x => !sc || V.b[x[0]] === sc.b && (!sc.c || x[1] >= sc.c && x[1] <= sc.to);
  const typed = sc ? sc.words : q;
  let ts = terms(typed), sq = typed, spell = '';
  const top = '<div class="read search"><h1 class="book">Search</h1>';
  if (!ts.length) { app.innerHTML = top + '<p class="sum">Type words to find in Scripture and the articles, or a reference like Joshua 24:19. Words match partly (vessel also finds vessels); put a word or phrase in quotes to find exactly that ("vessel"). To search one book or chapter, add it: faith in Hebrews, or faith in Hebrews 11.</p></div>'; return; }
  app.innerHTML = top + '<p class="loading">Searching…</p></div>';
  window.scrollTo(0, 0);
  let V, A;
  try { [V, A] = await loadSearch(); } catch (e) { app.innerHTML = top + '<p class="loading">Could not load the search data.</p></div>'; return; }
  if (asked() !== q) return; // a newer search has started
  // a word found nowhere is likely misspelled: search the nearest word instead, and say so (Daniel 2026-12-20, "shepard")
  const fx = await spellFix(V, A, ts, typed);
  if (asked() !== q) return;
  if (fx) {
    sq = fx.q; ts = terms(sq);
    spell = `<p class="spell">Showing results for <a href="?q=${encodeURIComponent(sq + tail)}">${fx.html}${tail}</a>. Search instead for <a href="?q=${encodeURIComponent(fx.orig + tail)}">${esc(fx.orig + tail)}</a>.</p>`;
  }
  // Scripture results, closest first (Daniel 2026-12-20): the words as typed, then the longest run of them standing
  // together in order, then Bible order
  const qw = fold(sq.replace(/["“”„]/g, ' ')).trim().split(' '), phr = ' ' + qw.join(' ') + ' ';
  const vh = V.v.filter(x => inside(x) && ts.every(t => has(x[4], t)));
  if (qw.length > 1) vh.splice(0, vh.length, ...vh.map((x, i) => ({x, i, p: x[4].includes(phr) ? 1 : 0, r: run(x[4], qw)}))
    .sort((a, b) => b.p - a.p || b.r - a.r || a.i - b.i).map(o => o.x));
  const ah = sc ? [] : A.filter(a => ts.every(t => has(a.ft, t) || has(a.fx, t)))
    .map(a => ({a, ...closeness(a, ts, sq), s: ts.reduce((n, t) => n + count(a.fx, t) + 20 * count(a.ft, t), 0)}))
    .sort((p, q) => q.is - p.is || q.ph - p.ph || q.near - p.near || q.ti - p.ti || p.pos - q.pos || p.w - q.w || q.s - p.s).map(p => p.a);
  const skip = new Set(vh.map(x => V.v.indexOf(x)));
  let dh = [], near = null;
  if (vh.length < (sc ? 1 : ALT_UNDER)) { // in one book or chapter a few verses are no sign that something is missing
    try { const ALT = await loadAlt(); if (asked() !== q) return; dh = altHits(V, ALT, ts, skip, sq, inside); } catch (e) { dh = []; }
    if (vh.length + dh.length < NEAR_UNDER) near = nearHits(V, ts, sq, new Set([...skip, ...dh.map(h => h.i)]), inside).catch(() => []);
  }
  const list = n => n.length < 3 ? n.join(' and ') : n.slice(0, -1).join(', ') + ' and ' + n[n.length - 1];
  const verse = (x, names, at) => { const s = V.b[x[0]], [name, , his] = GHW.BOOKS[s], d = his || (V.his || []).includes(`${s} ${x[1]}:${x[2]}`);
    return `<li><a class="vref" href="${GHW.ROOT}${GHW.page(s, x[1], x[2])}"><span class="dot ${d ? 'd' : 'c'}" title="${d ? "Darwin Fish's translation" : "Claude's rendering"}"></span>${esc(name)} ${x[1]}:${x[2]}</a><span class="vt">${at ? marks(x[3], ts.filter(t => t.q), at) : marks(x[3], ts)}</span>${names ? `<span class="alt">Your words match this verse in the ${list(names)}.</span>` : ''}</li>`; };
  const dverse = h => verse(V.v[h.i], h.names), nverse = h => verse(V.v[h.i], null, h.at);
  const hits = (k, all, html) => { lists[k] = [all, html];
    return `<ol class="hits" id="h${k}">${all.slice(0, SHOW[k]).map(x => html(x)).join('')}</ol>${all.length > SHOW[k] ? `<button type="button" class="btn more" data-more="${k}">${k === 'n' ? `Show ${all.length - SHOW.n} more` : `Show all ${all.length.toLocaleString()}`}</button>` : ''}`; };
  const few = `${vh.length ? 'Few verses' : 'No verses'} in ${sc ? sc.name : 'this translation'} have ${ts.length > 1 ? 'all of those words' : ts[0].t.includes(' ') ? 'those words' : 'that word'}`;
  const dym = dh.length ? `<div class="dym"><h3>Did you mean ${dh.length === 1 ? 'this verse' : 'one of these verses'}?</h3><p class="dsum">${few}, but ${dh.length === 1 ? 'this one has' : 'these have'} ${ts.length > 1 || ts[0].t.includes(' ') ? 'them' : 'it'} in another translation's wording. Shown here as this translation reads.</p>${hits('d', dh, dverse)}</div>` : '';
  const art = a => { const sn = snippet(a.x, ts);
    return `<li><a class="at" href="${GHW.ROOT}${a.u}${sn.word ? '#:~:text=' + encodeURIComponent(sn.word) : ''}">${marks(a.t, ts)}</a>${a.u.startsWith('claude/') ? ' <span class="by">(by Claude)</span>' : ''}<span class="vt">${sn.html}</span></li>`; };
  const plural = (n, w) => `${n.toLocaleString()} ${w}${n === 1 ? '' : 's'}`;
  const what = `${ts.length > 1 ? 'all of ' : ''}${ts.map(t => `“${esc(t.t)}”${t.w ? ' (whole word' + (t.t.includes(' ') ? 's' : '') + ')' : ''}`).join(', ')}`;
  if (sc) {
    // the way back to a search of everything; and "faith in acts" may have been meant as words, if a verse has them
    const all = GHW.ref(sq) ? `"${sq}"` : sq, asWords = sc.typed && `${sc.words} in "${sc.typed}"`, wn = asWords ? V.v.filter(x => terms(asWords).every(t => has(x[4], t))).length : 0;
    const over = sc.over ? `<p class="sum">${GHW.BOOKS[sc.b][0]} has ${GHW.BOOKS[sc.b][1]} chapters, not ${sc.over}, so this is the whole book.</p>` : '';
    app.innerHTML = top + spell + over + `<p class="sum">${plural(vh.length, 'verse')} in ${sc.name} with ${what}</p>
  <p class="sum wide"><a href="?q=${encodeURIComponent(all)}">Search all of Scripture and the articles for ${esc(sq)}</a>${wn ? `<br><a href="?q=${encodeURIComponent(asWords)}">${wn === 1 ? '1 verse has' : wn.toLocaleString() + ' verses have'} the words “${esc(q.trim())}”</a>` : ''}</p>
  <h2 class="t" id="s-scripture"><a href="${GHW.ROOT}${GHW.page(sc.b, sc.c)}">${sc.name}</a></h2>${vh.length ? hits('v', vh, x => verse(x)) : `<p class="none">No verses found${dh.length ? ' in this translation' : ''}.</p>`}${dym}${near ? '<p class="none" id="near" role="status">Looking for the verses closest in meaning…</p>' : ''}</div>`;
  } else app.innerHTML = top + spell + `<p class="sum"><a href="#" data-jump="s-scripture">${plural(vh.length, 'verse')}</a> and <a href="#" data-jump="s-articles">${plural(ah.length, 'article')}</a> with ${what}</p>${vh.length > SHOW.v ? `<p class="sum tip">To search one book or chapter, add it: <a href="?q=${encodeURIComponent(sq + ' in Hebrews')}">${esc(sq)} in Hebrews</a></p>` : ''}
  <h2 class="t" id="s-scripture">Scripture</h2>${vh.length ? hits('v', vh, x => verse(x)) : `<p class="none">No verses found${dh.length ? ' in this translation' : ''}.</p>`}${dym}${near ? '<p class="none" id="near" role="status">Looking for the verses closest in meaning…</p>' : ''}
  <h2 class="t" id="s-articles">Articles</h2>${ah.length ? hits('a', ah, art) : '<p class="none">No articles found.</p>'}</div>`;
  app.querySelectorAll('[data-jump]').forEach(l => l.addEventListener('click', e => { e.preventDefault(); document.getElementById(l.dataset.jump).scrollIntoView({block: 'start'}); }));
  if (!near) return;
  // the closest in meaning come in when they are ready, so that nothing above waits for them
  const nh = await near, line = document.getElementById('near');
  if (asked() !== q || !line) return;
  if (nh.length) {
    const one = nh.length === 1, box = app.querySelector('.dym');
    const html = `<p class="dsum">${box ? 'And ' + (one ? 'this one comes' : 'these come') : few + '. ' + (one ? 'This one comes' : 'These come')} closest in meaning${one ? '' : ', nearest first'}.</p>${hits('n', nh, nverse)}`;
    if (box) { box.querySelector('h3').textContent = 'Did you mean one of these verses?'; box.insertAdjacentHTML('beforeend', html); }
    else line.insertAdjacentHTML('beforebegin', `<div class="dym"><h3>Did you mean ${one ? 'this verse' : 'one of these verses'}?</h3>${html}</div>`);
  }
  line.remove();
}
app.addEventListener('click', e => {
  const btn = e.target.closest('button[data-more]'); if (!btn) return;
  const k = btn.dataset.more, [all, html] = lists[k];
  document.getElementById('h' + k).insertAdjacentHTML('beforeend', all.slice(SHOW[k]).map(x => html(x)).join(''));
  btn.remove();
});
// A new search from this page's own box keeps the search data that is already loaded
function find(q) {
  q = q.trim(); if (!q) return;
  const to = GHW.ref(q); if (to) { location.href = GHW.ROOT + to; return; }
  document.getElementById('q').blur();
  if (q !== asked()) history.pushState(null, '', '?q=' + encodeURIComponent(q));
  show();
}
document.querySelector('header.top form').addEventListener('submit', e => { e.preventDefault(); find(document.getElementById('q').value); });
app.addEventListener('click', e => {
  const a = e.target.closest('.spell a, .wide a, .tip a'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
  e.preventDefault(); find(new URLSearchParams(a.search).get('q'));
});
addEventListener('popstate', () => { if (asked() !== shown) show(); });
show();
})();
