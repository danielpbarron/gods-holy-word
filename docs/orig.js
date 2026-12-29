// The Hebrew, Aramaic or Greek beside the English (Daniel's list, no. 13): the א or α button above a chapter.
// - Turned on, every verse stands beside its original (under it on a phone). The choice is remembered on this device. The
//   chapter itself (.chapter) stays in the page, only hidden, so links, highlights and My Notes keep working by its text;
//   what is shown (.pairs) is a copy of it. data-twin names the element that a copied verse number or footnote marker is from.
// - A word that is tapped, in either language, lights up with the words that belong to it, and a box tells about it: how it is
//   read, its form, its dictionary form, how it is translated elsewhere, and the footnotes on it.
// - Selected words get the same bar as anywhere else (docs/mine.js, Daniel 2026-12-25). What is selected in the English copy is
//   looked up in the chapter itself (window.beside.pick), and what is saved on the chapter is shown in the copy too (.mirror);
//   every text node of the copy knows its place in the chapter's text (.at). The original's words are saved by their own text.
// The files are data/orig/<book>/<chapter>.json, loaded when the button is on, and data/orig/words/, loaded when a box opens;
// what is in them, and how they are made, is in tools/orig.py. The matching of the words is Claude's, not Darwin Fish's.
// - A chapter in another language (data-page "spanish/john-3", tools/spanish.py) gets the same file, and with it its own
//   matching, data/spanish/orig/<book>/<chapter>.json (tools/spanish_orig.py): for each verse the entries of its own words, in
//   the place of the English ones, and a number made from those words ("h"). A verse whose words no longer give that number,
//   or a chapter without such a file, stands beside the original unmatched: a word of the original still opens its box, but
//   the words of the translation say nothing when they are tapped. What the box says is in docs/es.js: its phrases, the
//   form of a word put into that language (GHW_FORM), the names of the books (GHW_BOOKS) and which of them the language
//   has, with the address of each (GHW_HAVE: its pages are at espanol/juan/3/, not at the name in data-page). How the language's own books translate a word is data/spanish/orig/words/, "s" in the word list.
(() => {
const button = document.querySelector('.pb-o'), text = document.querySelector('.chapter'); if (!button || !text) return;
const page = document.documentElement, read = text.closest('.read'), bar = read.querySelector('.pagerow');
const [, other, book, chapter] = text.dataset.page.match(/^(.*\/)?(.+)-(\d+)$/), DATA = new URL('data/orig/', document.currentScript.src);
let matched = !other;      // another language: once its own matching has come
const BOOKS = 'Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|1 Samuel|2 Samuel|1 Kings|2 Kings|1 Chronicles|2 Chronicles|Ezra|Nehemiah|Esther|Job|Psalms|Proverbs|Ecclesiastes|Song of Songs|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|1 Corinthians|2 Corinthians|Galatians|Ephesians|Philippians|Colossians|1 Thessalonians|2 Thessalonians|1 Timothy|2 Timothy|Titus|Philemon|Hebrews|James|1 Peter|2 Peter|1 John|2 John|3 John|Jude|Revelation'.split('|');
const NAMES = other && window.GHW_BOOKS ? window.GHW_BOOKS.split('|') : BOOKS, HAVE = other && window.GHW_HAVE || {};
const slug = i => BOOKS[i].toLowerCase().replace(/ /g, '-'), short = i => NAMES[i].replace(/^(Psalm|Salmo)s$/, '$1');
const tx = (s, ...x) => ((window.GHW_T || {})[s] || s).replace(/\{(\d)\}/g, (m, i) => x[i]);      // the phrase in the page's language (docs/es.js)
const LOC = tx('en-US'), [QL, QR] = tx('“”'), say = other && window.GHW_FORM || (s => s);      // numbers, quotation marks and a word's form, as the page's language has them
const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
const memory = {get: k => { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} }};
const WORD = /\d+(?:,\d{3})*(?:st|nd|rd|th)?\b|[A-Za-zÀ-ɏ]+(?:['’][A-Za-z]+)*(?:-[A-Za-zÀ-ɏ]+)*/g;      // as tools/orig.py counts the words
let D = null, V = {}, he = true, pairs = null;

// ---------- the chapter's file ----------
let loading = null;
const get = u => fetch(u).then(r => { if (!r.ok) throw r.status; return r.json(); });
const load = () => loading ??= Promise.all([get(new URL(`${book}/${chapter}.json`, DATA)), other ? get(new URL(`../${other}orig/${book}/${chapter}.json`, DATA)).catch(() => null) : null])
  .then(([d, mine]) => build(d, mine)).catch(e => { loading = null; throw e; });
// the number that stands for a verse's words (crc32, as tools/orig.py makes it)
const crc = s => { let c = -1; for (const b of new TextEncoder().encode(s)) { c ^= b; for (let k = 0; k < 8; k++) c = c >>> 1 ^ (c & 1 ? 0xEDB88320 : 0); } return ((c ^ -1) >>> 0).toString(16); };

// ---------- a row for each verse ----------
function build(d, mine) {
  D = d; he = d.l !== 'el'; matched = !other || !!mine; pairs = el('div', 'pairs' + (he ? '' : ' gk') + (matched ? '' : ' unmatched'));
  pairs.append(el('p', 'say', tx(matched ? 'Tap a word in either language to see which words belong together.' : 'Tap a word of the {0} to learn about it.', tx(he ? 'Hebrew' : 'Greek'))));
  const rows = {}; let row = null, titled = false;
  for (const v of d.v) {
    const own = mine?.v[v.v]; if (own?.o) v.o = own.o; if (own?.n) v.n = own.n;      // a verse that the translation divides otherwise
    // a word is [reading, what follows it, then text, key and grammar for each of its parts]; parts are counted through the verse
    v.words = v.o.map(([reading, after, ...x]) => ({reading, after, parts: []})); v.parts = [];
    v.o.forEach((x, w) => { for (let i = 2; i < x.length; i += 3) { const p = {w, i: v.parts.length, t: x[i], key: x[i + 1], form: d.g[x[i + 2]]}; v.words[w].parts.push(p); v.parts.push(p); } });
    v.h = own?.h; v.e = (other ? own?.e || [] : v.e).map(x => x === null ? {p: []} : Array.isArray(x) ? {p: x.slice(1), own: !!x[0]} : x < 0 ? {p: [-1 - x]} : {p: [x], own: true});
    V[v.v] = v;
    const r = el('div', 'pr'), en = el('div', 'en'), og = el('p', 'og'); r.dataset.v = v.v; r.append(en, og);
    og.lang = he ? 'he' : 'grc'; if (he) og.dir = 'rtl';
    for (const w of v.words) {
      const o = el('span', 'o');
      for (const p of w.parts) { const x = el('span', 'op', p.t); x.dataset.p = p.i; o.append(x); }
      og.append(o); if (w.after) og.append(w.after.replace('׀', ' ׀')); if (!w.after.includes('־')) og.append(' ');
    }
    if (!v.words.length) { og.removeAttribute('dir'); og.lang = 'en'; og.className = 'og none'; og.textContent = tx('This verse isn’t in the {0} text used here.', tx(he ? 'Hebrew' : 'Greek')); }
    rows[v.v] = r;
  }
  const from = text.cloneNode(true); from.querySelectorAll('.mine-x').forEach(x => x.remove()); from.querySelectorAll('mark').forEach(x => x.replaceWith(...x.childNodes)); from.normalize();
  for (const [n, at] of textOf(from)) n.at = at;
  const piece = (node, a, b) => { const t = document.createTextNode(node.data.slice(a, b)); if (node.at != null) t.at = node.at + a; return t; };
  const whole = x => { const c = x.cloneNode(true), a = textOf(x), b = textOf(c); a.forEach(([n], i) => { b[i][0].at = n.at; }); return c; };
  // a copy of the verses' words, each in an element of its own, in the order in which the file counts them
  const copy = (node, to) => {
    if (node.nodeType === 3) {
      let at = 0;
      for (const m of node.data.matchAll(WORD)) {
        to.append(piece(node, at, m.index)); const w = el('span', 'w'); w.append(piece(node, m.index, m.index + m[0].length)); w.dataset.e = row.n++; to.append(w); at = m.index + m[0].length;
      }
      return to.append(piece(node, at));
    }
    if (node.nodeType !== 1) return;
    if (node.matches('sup:not(.fn)') && row.n) return [...row.querySelectorAll('.w')].pop().append(node.cloneNode(true));      // the "th" of "15th"
    const c = node.cloneNode(node.matches('sup.fn')), id = c.id || c.firstElementChild?.id;
    (c.id ? c : c.firstElementChild || c).removeAttribute('id'); if (id) (c.matches('sup') ? c.firstElementChild : c).dataset.twin = id;
    to.append(c); if (!node.matches('sup.fn')) node.childNodes.forEach(x => copy(x, c));
  };
  const start = (n, first) => { row = rows[n] ||= el('div', 'pr'); V[n] ||= {words: [], parts: [], e: []}; row.n ??= 0; if (!row.isConnected && row.parentNode !== pairs) { pairs.append(row); row.classList.toggle('par', first); } };
  for (const p of from.children) {
    if (p.matches('.chnum')) continue;
    if (p.matches('.h')) {
      if (row && !titled || !V[0] || /^(Book|Libro) /.test(p.textContent)) { pairs.append(whole(p)); continue; }      // a heading, not a verse
      titled = true; start(0, true); const h = el('p', 'h'); p.childNodes.forEach(x => copy(x, h)); row.firstChild.append(h); continue;
    }
    titled = false;
    (p.matches('.poem') ? [...p.children] : [p]).forEach((line, k) => {
      let to = null;
      line.childNodes.forEach((x, i) => {
        if (x.nodeType === 1 && x.matches('span.v')) { start(x.textContent, !k && !i); to = null; }
        if (!row) return;
        if (!to) row.firstChild.append(to = el('p', p.matches('.poem') ? 'line' : ''));
        if (x.nodeType === 1 && x.matches('span.v')) { const c = whole(x); if (x.id) c.dataset.twin = x.id; c.removeAttribute('id'); to.append(c); } else copy(x, to);
      });
    });
  }
  // a verse of the translation that has changed since its words were matched stands unmatched
  if (other) for (const n in rows) if (V[n].e.length && V[n].h !== crc([...rows[n].querySelectorAll('.w')].map(x => x.textContent).join(' '))) V[n].e = [];
  const src = el('p', 'say src'), darwin = !read.querySelector('.claude-label');
  if (he) {
    const a = el('a', '', 'Open Scriptures Hebrew Bible'); a.href = 'https://github.com/openscriptures/morphhb'; a.target = '_blank'; a.rel = 'noopener';
    src.append(tx('The {0} is the Westminster Leningrad text. What is said here about the form of each word is from the ', tx({he: 'Hebrew', arc: 'Aramaic', both: 'Hebrew and Aramaic'}[d.l])), a, ' (CC BY 4.0). ');
  } else src.append(tx('The Greek is the Majority Text edited by Maurice Robinson and William Pierpont (2018). ') + (darwin ? tx('Darwin Fish translated from the one edited by Zane Hodges and Arthur Farstad, which differs from it here and there. ') : ['hebrews', 'revelation'].includes(book) ? tx('Claude translated from the one edited by Zane Hodges and Arthur Farstad, which differs from it here and there. ') : ''));
  src.append(tx(matched ? 'The matching of the words is by Claude, not by Darwin Fish.' : 'The words of this translation are not matched with the original yet.')); pairs.append(src);
  text.after(pairs);
}

// ---------- selected words, highlights, notes and bookmarks (docs/mine.js, docs/share.js) ----------
// the text nodes in x (footnote markers and what a reader saved are not text), each with its place in the text as a whole
function textOf(x, only) {
  const w = document.createTreeWalker(x, NodeFilter.SHOW_TEXT, {acceptNode: n => n.parentNode.closest('sup, .mine-x') || (only && !n.parentNode.closest(only)) ? 2 : 1}), out = []; let at = 0, n;
  while ((n = w.nextNode())) { out.push([n, at]); at += n.data.length; }
  return out;
}
const original = () => textOf(pairs, '.og:not(.none)'), copied = () => textOf(pairs).filter(([n]) => n.at != null).map(([n]) => [n, n.at]);
// from where to where a selection goes in those nodes
function span(range, nodes) {
  let s = Infinity, e = -1;
  for (const [n, at] of nodes) {
    if (!range.intersectsNode(n)) continue;
    const a = n === range.startContainer ? range.startOffset : 0, b = n === range.endContainer ? range.endOffset : n.data.length;
    if (b > a) { s = Math.min(s, at + a); e = Math.max(e, at + b); }
  }
  return e < 0 ? null : [s, e];
}
function rangeAt([s, e], nodes) {
  const r = document.createRange(), a = nodes.find(([n, at]) => s >= at && s < at + n.data.length), b = nodes.find(([n, at]) => e > at && e <= at + n.data.length);
  if (!a || !b) return null; r.setStart(a[0], s - a[1]); r.setEnd(b[0], e - b[1]); return r;
}
// What a selection in the side by side view stands for: null when it isn't in it, {range} in the chapter itself for the English, or
// {og: true, range, ...} for the original. The verses follow each other in both languages, so a selection over several verses
// has both in it: the language it starts in counts.
function pick(range) {
  if (!pairs || !on() || !range.intersectsNode(pairs)) return null;
  const c = range.startContainer, og = (c.nodeType === 1 ? c : c.parentNode).closest('.pairs .og');
  if (og && span(range, textOf(og, '.og:not(.none)'))) {
    const nodes = original(), at = span(range, nodes), r = rangeAt(at, nodes), full = nodes.map(([n]) => n.data).join('');
    const verse = n => +n.parentNode.closest('.pr').dataset.v, v = verse(r.startContainer);
    return {og: true, range: r, full, s: at[0], e: at[1], v, to: verse(r.endContainer), lang: langOf(V[v])};
  }
  const at = span(range, copied()); return {range: at && rangeAt(at, textOf(text))};
}
// what docs/mine.js has drawn on the chapter, drawn on the copy too
function mirror() {
  if (!pairs) return;
  const w = document.createTreeWalker(text, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT), marks = [], pins = []; let at = 0, n;
  while ((n = w.nextNode())) {
    if (n.nodeType === 1) { if (n.matches('.mine-x')) pins.push([at, n]); continue; }
    if (n.parentNode.closest('sup, .mine-x')) continue;
    const over = []; for (let p = n.parentNode; p !== text; p = p.parentNode) if (p.matches('mark.mine-hl')) over.unshift(p);
    over.forEach(m => marks.push([at, at + n.data.length, m])); at += n.data.length;
  }
  for (const [s, e, m] of marks) for (const [node, from] of copied()) {
    const a = Math.max(s, from) - from, b = Math.min(e, from + node.data.length) - from; if (b <= a) continue;
    let t = node; if (a) { t = t.splitText(a); t.at = from + a; }
    if (b - a < t.data.length) t.splitText(b - a).at = from + b;
    const c = m.cloneNode(false); t.replaceWith(c); c.append(t);
  }
  for (const [p, x] of pins) {      // a bookmark stands before its word, a note's pencil after it
    const first = x.matches('.mine-bm'), hit = copied().find(([t, from]) => first ? p >= from && p < from + t.data.length : p > from && p <= from + t.data.length); if (!hit) continue;
    let t = hit[0]; const word = t.parentNode.closest('.w'), k = p - hit[1];
    if (!word && k > 0 && k < t.data.length) { const rest = t.splitText(k); rest.at = p; if (first) t = rest; }
    const by = word || t.parentNode.closest('mark.mine-hl') || t; by[first ? 'before' : 'after'](x.cloneNode(true));
  }
}
window.beside = {pick, mirror, shut: () => shut()};
// with a mouse, the other language stays out of a selection
document.addEventListener('pointerdown', e => {
  if (!pairs || e.pointerType !== 'mouse' || e.button) return; const t = e.target.closest('.en, .og');
  pairs.classList.toggle('pick-en', !!t && t.matches('.en')); pairs.classList.toggle('pick-og', !!t && t.matches('.og'));
});

// ---------- which words belong together ----------
const verseOf = t => V[t.closest('.pr').dataset.v], langOf = v => tx(!he ? 'Greek' : v.a ? 'Aramaic' : 'Hebrew');
function mark(r, parts) {
  const v = V[r.dataset.v];
  r.querySelectorAll('.o').forEach((o, w) => {
    const all = v.words[w].parts, hit = all.filter(p => parts.includes(p.i));
    if (hit.length === all.length) o.classList.add('hit'); else hit.forEach(p => o.children[p.i - all[0].i].classList.add('hit'));
  });
  r.querySelectorAll('.w').forEach(x => { const e = v.e[x.dataset.e]; if (e?.p.some(p => parts.includes(p))) x.classList.add(e.own ? 'hit' : 'near'); });
}
const clear = () => pairs.querySelectorAll('.hit, .near').forEach(x => x.classList.remove('hit', 'near'));
const partsOf = t => t.matches('.w') ? verseOf(t).e[t.dataset.e]?.p || [] : verseOf(t).words[[...t.parentNode.querySelectorAll('.o')].indexOf(t)].parts.map(p => p.i);

// ---------- the word list ----------
const lists = {}, L = {};
const file = k => { const m = /^([HG])(\d+)$/.exec(k); return m ? m[1].toLowerCase() + Math.floor(m[2] / 40) : 'x'; };
const words = keys => Promise.all([...new Set(keys.map(file))].map(f => lists[f] ??= Promise.all([fetch(new URL(`words/${f}.json`, DATA)).then(r => r.json()), other ? get(new URL(`../${other}orig/words/${f}.json`, DATA)).catch(() => ({})) : {}])
  .then(([x, own]) => { Object.assign(L, x); for (const k in own) (L[k] ??= {}).s = own[k]; lists[f].done = true; }).catch(() => { delete lists[f]; })));
const refs = s => s.split('|').flatMap(x => { const [, b, rest] = x.match(/^(\d+) (.*)/); return rest.split(';').flatMap(y => { const [c, vs] = y.split(':'); return vs.split(',').map(n => [+b, +c, +n]); }); });

// ---------- the word box ----------
let box = null, from = null;
function shut() { if (box) { box.remove(); box = null; } from = null; if (pairs) clear(); }
const plain = w => w.normalize('NFD').replace(/[\u0591-\u05AF\u05BD\u05C0\u05C3]/g, '').normalize('NFC').replace(/[.,;·:!?⸀-⸏]+$/, '');
const bdi = t => { const b = el('bdi', he ? '' : 'gk', t); b.lang = he ? 'he' : 'grc'; return b; };
function list(at, total, fn) {
  const s = el('span');
  at.forEach(([b, c, v], i) => {
    const same = i && at[i - 1][0] === b, a = el('a', '', (same ? '' : short(b) + ' ') + (v ? c + ':' + v : c));
    a.href = new URL(`../../${HAVE[slug(b)] || slug(b)}/${c}/${v ? '#' + v + (fn ? '~fn' : '') : ''}`, DATA); s.append(i ? same ? ', ' : '; ' : '', a);
  });
  if (total > at.length) s.append(tx(' and {0} more', (total - at.length).toLocaleString(LOC)));
  return s;
}
function used(label, [total, ...ways]) {      // "In Darwin's books: created 12, cut 2 ..."
  const p = el('p'), more = el('p', 'refs'); p.append(el('span', 'wb-t', label)); let rest = total;
  const items = ways.map(([w, k, at]) => {
    rest -= k; const n = el('small', '', k.toLocaleString(LOC));
    if (!w) { const s = el('span', 'nt', tx('no word of its own')); s.append(n); return s; }
    const b = el('button', 'rd', w); b.type = 'button'; b.append(n);
    b.addEventListener('click', () => {      // the verses that have it so
      const was = b.classList.contains('on'); p.querySelectorAll('.rd.on').forEach(y => y.classList.remove('on')); more.remove(); if (was) return;
      b.classList.add('on'); more.replaceChildren(list(refs(at), k)); p.after(more);
    });
    return b;
  });
  if (rest > 0) { const o = el('span', 'nt', tx('other ways')); o.append(el('small', '', rest.toLocaleString(LOC))); items.push(o); }
  items.forEach((x, i) => { const one = el('span', 'it'); one.append(x, i < items.length - 1 ? ',' : ''); p.append(one, ' '); });
  return p;
}
function about(t) {      // the box for a word, without its place
  const r = t.closest('.pr'), v = verseOf(t), parts = partsOf(t), eng = t.matches('.w'), lang = langOf(v), W = [...r.querySelectorAll('.w')], b = el('div', 'wb' + (he ? '' : ' gk'));
  b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', tx('About this word'));
  const x = el('button', 'wb-x'); x.type = 'button'; x.setAttribute('aria-label', tx('Close')); x.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'; x.addEventListener('click', shut); b.append(x);
  if (!parts.length) { b.append(el('p', 'wb-only', tx('“{0}” has no word of its own in the {1} here.', t.textContent, lang))); return b; }
  // the footnotes that explain a word: v.n has the marker's place among the verse's own and the parts of the original
  // (in another language the markers of a verse can stand in another order: data-k is Darwin's number, which rises through his verse)
  const marks = [...r.querySelectorAll('sup.fn:not(.tn) a:not([data-at])')].sort((a, c) => (a.dataset.k || 0) - (c.dataset.k || 0)), notes = marks.length === v.m ? v.n || [] : [], told = new Set();
  [...new Set(parts.map(p => v.parts[p].w))].forEach((w, k) => {
    const o = v.words[w], own = o.parts.map(p => p.i), top = el('div', 'wb-top' + (k ? ' next' : ''));
    top.append(bdi(plain(o.parts.map(p => p.t).join(''))), el('i', '', o.reading)); b.append(top);
    const at = v.e.map((e, i) => e.p.some(p => own.includes(p)) ? i : -1).filter(i => i >= 0 && W[i]), en = el('p', 'wb-en');
    at.forEach((i, j) => en.append(j ? at[j - 1] === i - 1 ? ' ' : ' … ' : QL, W[i].textContent));
    if (at.length) en.append(QR); else { en.textContent = tx('Not translated here'); en.className = 'wb-only'; }
    if (matched) b.append(en);
    const e = eng && v.e[t.dataset.e], word = QL + t.textContent + QR;
    if (e && !e.own) b.append(el('p', 'wb-only', tx(new RegExp(`^(${tx('I|he|she|it|we|you|they|there')})$`, 'i').test(t.textContent) && o.parts.some(p => p.form.startsWith('verb: ')) ? '{0} isn’t a separate word in the {1}. It’s in the form of this verb.' : '{0} has no word of its own in the {1}. It goes with this one.', word, lang)));
    // the word's parts, the main one first
    const main = p => /^[HG]\d/.test(p.key);
    [...o.parts].sort((a, c) => main(c) - main(a) || a.i - c.i).forEach(p => {
      const l = L[p.key] || {}, d = el('div', 'wb-part'), h = el('p'), full = main(p) || (eng && parts.includes(p.i));
      if (o.parts.length > 1) {
        const mine = v.e.flatMap((e, i) => e.own && e.p.includes(p.i) && W[i] ? [W[i].textContent] : []);
        h.append(bdi(plain(p.t)), ' '); if (mine.length) h.append(el('span', 'wb-o', QL + mine.join(' ') + QR), ' ');
      }
      h.append(el('span', 'wb-g', say(p.form))); d.append(h);
      if (l.w && main(p)) {
        const f = el('p'), bare = x => plain(x).normalize('NFD').replace(/\u05BC/g, '').replace(/\u0300/g, '\u0301').toLowerCase(); f.append(el('span', 'wb-t', tx('Dictionary form: ')));
        if (bare(p.t) === bare(l.w)) f.append(tx('the same')); else f.append(bdi(l.w), ' ', el('i', '', l.t));
        f.append(el('span', 'wb-g', tx(' (Strong’s {0}{1})', p.key.slice(1), v.a ? tx(', Aramaic') : ''))); d.append(f);
      }
      if (other) { if (full && l.s) d.append(used(tx('In this translation: '), l.s)); }      // how the page's own language puts it
      else {
        if (full && l.d) d.append(used(tx('In {0} books: ', tx('Darwin’s')), l.d));
        if (full && l.c) d.append(used(tx('In {0} books: ', tx('Claude’s')), l.c));
      }
      notes.filter(([j, ...at]) => at.includes(p.i) && !told.has(j)).forEach(([j]) => {
        told.add(j); const n = document.getElementById('fn-' + marks[j].dataset.n)?.querySelector('div').cloneNode(true); if (!n) return;
        n.querySelectorAll('.fnback').forEach(x => x.remove()); const q = el('p', 'wb-n'); q.append(el('b', 'n', tx('Footnote {0}', marks[j].textContent)), ...n.childNodes); d.append(q);
      });
      if (full && l.f) {
        const all = refs(l.f[1]), others = all.filter(([a, c, n]) => !(slug(a) === book && c === +chapter && n === v.v)), few = others.slice(0, 5), left = l.f[0] - (all.length - others.length) - few.length;
        if (few.length) {
          const q = el('p'), say = at => q.replaceChildren(el('span', 'wb-t', tx('Footnotes on this word: ')), list(at, at === few ? at.length : l.f[0] - (all.length - others.length), true)); say(few);
          if (left > 0) { const m = el('button', 'rd', tx('and {0} more', left.toLocaleString(LOC))); m.type = 'button'; m.addEventListener('click', () => { say(others); q.querySelectorAll('a')[few.length]?.focus({preventScroll: true}); }); q.append(' ', m); }
          d.append(q);
        }
      }
      b.append(d);
    });
  });
  return b;
}
const BAR = 50;      // the row of icons at the top of the screen (41), and some air
function place(t, move) {
  const q = t.getBoundingClientRect(), smooth = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
  if (innerWidth >= 720) {
    const W = box.offsetWidth, H = box.offsetHeight, up = q.bottom + H + 14 > innerHeight && q.top - H - 10 > BAR;
    box.style.left = Math.max(8, Math.min(scrollX + q.left + q.width / 2 - W / 2, scrollX + page.clientWidth - W - 8)) + 'px';
    box.style.top = scrollY + (up ? q.top - H - 10 : q.bottom + 10) + 'px';
    const low = q.bottom + 10 + H + 10 - innerHeight; if (move && !up && low > 0) scrollBy({top: Math.min(low, q.top - BAR), behavior: smooth});      // the whole box in view, if the window is tall enough
  } else if (move) {      // on a phone: the word and the one it belongs to above the box, below the row of icons
    const at = [t, ...t.closest('.pr').querySelectorAll('.hit')].map(x => x.getBoundingClientRect()), low = Math.max(...at.map(x => x.bottom)) + 14 - box.getBoundingClientRect().top, high = Math.min(...at.map(x => x.top)) - BAR;
    const by = low > 0 ? Math.min(low, high) : high < 0 ? high : 0; if (by) scrollBy({top: by, behavior: smooth});
  }
}
// a tap on a highlighted word opens this box, so the way to the highlight or note is in it
function mine(t) {
  const m = t.querySelector('mark.mine-hl'); if (!m) return;
  const p = el('p', 'wb-mine'), b = el('button', 'rd', tx(m.matches('.mine-c-n') ? 'Your note' : 'Your highlight')); b.type = 'button'; b.dataset.open = m.dataset.mine; p.append(b); box.append(p);
}
async function open(t) {
  shut(); from = t; const parts = partsOf(t), v = verseOf(t);
  if (parts.length) mark(t.closest('.pr'), parts); else t.classList.add('near');
  const need = words(parts.flatMap(p => v.words[v.parts[p].w].parts.map(x => x.key))); let whole = false; need.then(() => { whole = true; });
  const put = first => { if (from !== t) return; const at = box?.scrollTop; box?.remove(); document.body.append(box = about(t)); mine(t); if (at) box.scrollTop = at; place(t, first); };
  await Promise.race([need, new Promise(r => setTimeout(r, 300))]); put(true);      // a slow connection: what is known at once, then the rest
  if (!whole) { await need; put(false); }
}
// a word that can be tapped: any word of the original, and a word of the text if its verse is matched
const tied = e => { const t = e.target.closest(matched ? '.pairs .w, .pairs .o' : '.pairs .o'); return t && other && t.matches('.w') && !verseOf(t).e.length ? null : t; };
document.addEventListener('click', e => {
  const t = tied(e);
  if (t && !e.target.closest('sup.fn, .mine-x') && getSelection().isCollapsed) { if (t === from) shut(); else open(t); }
  else if (from && !e.composedPath().includes(box)) shut();      // not closest(): a tapped button may have left the box since ("and 34 more")
});
document.addEventListener('keydown', e => { if (e.key === 'Escape') shut(); });
if (matchMedia('(hover:hover)').matches) {      // with a mouse the words light up before they are clicked
  read.addEventListener('mouseover', e => { if (from || !pairs) return; const t = tied(e); clear(); if (t) mark(t.closest('.pr'), partsOf(t)); });
  read.addEventListener('mouseleave', () => { if (!from && pairs) clear(); });
}

// ---------- the button ----------
const on = () => read.classList.contains('sbs'), wait = () => page.classList.remove('wait-orig');
// What is being read, found in the view that is shown: a footnote (an element), or a place in the chapter's text, which both views
// know (.at). It is the verse, or the note, that a link opened, else the first verse that begins in the upper half of the screen,
// else (a long verse) the first word on it, else, further down, the first footnote. A verse is found by its first word, not by its
// number, which can be hidden (Daniel 2026-12-26).
const shown = () => on() ? copied() : textOf(text);
const topAt = (p, nodes) => { const r = rangeAt([p, p + 1], nodes); return r && r.getBoundingClientRect().top; };
function reading() {
  const low = bar.getBoundingClientRect().bottom - 4, nodes = shown(), inside = (y, end) => y != null && y >= low && y < end;
  const li = [...read.querySelectorAll('.notes li')], note = li.find(x => x.matches('.on') && inside(x.getBoundingClientRect().top, innerHeight)); if (note) return note;
  const verses = nodes.flatMap(([n], i) => {
    const v = n.parentNode.closest('span.v'), next = v && nodes.slice(i + 1, i + 9).find(([x]) => !v.contains(x) && /\S/.test(x.data)); if (!next) return [];
    const p = next[1] + next[0].data.search(/\S/), y = topAt(p, [next]); return inside(y, innerHeight) ? [{p, y, on: v.matches('.on')}] : [];
  });
  const verse = verses.find(x => x.on) || verses.find(x => x.y < (low + innerHeight) / 2); if (verse) return verse.p;
  for (const [n, at] of nodes) {
    if (n.parentNode.closest('span.v, .chnum') || !/\S/.test(n.data)) continue;
    const r = document.createRange(); r.selectNodeContents(n); if (r.getBoundingClientRect().bottom < low) continue;
    for (const m of n.data.matchAll(/\S+/g)) { const y = topAt(at + m.index, [[n, at]]); if (inside(y, innerHeight)) return at + m.index; }
  }
  return li.find(x => inside(x.getBoundingClientRect().top, innerHeight)) || li.find(x => { const r = x.getBoundingClientRect(); return r.top < low && r.bottom > low; });
}
let kept = null;      // what was kept in its place the last time; it is kept again if the page hasn't been scrolled or resized since
function show(yes) {
  // the words that are being read stay where they were
  const same = kept && Math.abs(scrollY - kept.y) < 1 && innerWidth === kept.w && kept;
  const at = same ? same.at : scrollY > 0 ? reading() : null, note = at instanceof Element && at.getBoundingClientRect();
  const into = same ? same.into : note && note.top < 0 ? -note.top / note.height : 0;      // a long note that began above the screen: as far into it as before
  const top = () => { if (!note) return topAt(at, shown()); const r = at.getBoundingClientRect(); return r.top + into * r.height; }, was = same ? same.was : at != null && top();
  shut(); page.style.overflowAnchor = 'none'; read.classList.toggle('sbs', yes); button.setAttribute('aria-pressed', String(yes));
  const now = at != null && top(); if (typeof now === 'number') scrollBy({top: now - was, behavior: 'instant'});
  kept = at != null ? {at, into, was, y: scrollY, w: innerWidth} : null;
  requestAnimationFrame(() => requestAnimationFrame(() => { page.style.overflowAnchor = ''; }));
}
async function turn(yes) {
  if (yes) try { await load(); } catch (e) { return false; }
  if (yes !== on()) show(yes);
  return true;
}
button.addEventListener('click', async () => {
  const yes = !on(); button.classList.add('busy'); const ok = await turn(yes); button.classList.remove('busy');
  if (ok) memory.set('ghw-orig', yes ? '1' : '0'); else { button.title = 'Could not load it. Try again.'; }
});
// Back and refresh return to the verse that was being read; the browser only knows how far down the page it was
const PLACE = 'ghw-orig-place';
addEventListener('pagehide', () => {
  try {
    const low = bar.getBoundingClientRect().bottom, v = on() && scrollY > 0 && [...pairs.querySelectorAll('span.v')].find(x => x.getBoundingClientRect().top >= low);
    if (v) sessionStorage.setItem(PLACE, JSON.stringify([text.dataset.page, v.dataset.twin, v.getBoundingClientRect().top])); else sessionStorage.removeItem(PLACE);
  } catch (e) {}
});
// a link to certain words, and My Notes, go to a place in the chapter itself, or, for words of the original, open it beside
let go = location.hash.includes('~hl='), back = null, og = location.hash.includes('~hl=og:');
try { const id = sessionStorage.getItem('ghw-mine-go'); if (id) { go = true; og = !!JSON.parse(localStorage.getItem('ghw-mine')).find(x => x.id === id)?.og; } } catch (e) {}
try { back = JSON.parse(sessionStorage.getItem(PLACE)); } catch (e) {}
if (og) turn(true).then(wait);
else if (memory.get('ghw-orig') === '1' && !go) turn(true).then(ok => {
  wait(); const nav = performance.getEntriesByType('navigation')[0];
  if (ok && back && back[0] === text.dataset.page && /reload|back/.test(nav?.type)) { const v = pairs.querySelector(`[data-twin="${back[1]}"]`); if (v) scrollBy({top: v.getBoundingClientRect().top - back[2], behavior: 'instant'}); }
}); else wait();
addEventListener('pageshow', e => { if (e.persisted) turn(memory.get('ghw-orig') === '1'); });
})();
