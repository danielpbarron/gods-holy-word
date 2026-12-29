// The search box in the row above a page's title (Daniel 2026-12-29; its markup is form() in tools/searchbox.py). The
// magnifying glass opens it over the row, which then stays in view. What is typed is looked for on the page at once: every
// place is marked, the page goes to the nearest one, and two small buttons on the word itself go to the one before it and to
// the next, round and round. Closing the box takes the marks away. Search, or Enter, looks through the whole site (docs/search/).
// - Words are found in the order they are typed, also as parts of longer words, whatever stands between them and without
//   regard to capitals, accents and Hebrew points. In quotes they are whole words. When they don't stand together like that
//   anywhere, the verses that have all of them, or words that begin with them, are found (outside Scripture the paragraphs).
//   A number finds its verse too.
// - Footnotes are text like the rest. Their markers, verse numbers, buttons and saved notes are not.
// - "Nearest" is counted from where the reader was when he opened the box or last scrolled by himself, not from where the
//   letters typed so far have led.
(() => {
const page = document.documentElement, head = document.querySelector('header.top'), bar = document.querySelector('.pagerow'), main = document.querySelector('main');
const form = bar && bar.querySelector('.sf'), glass = bar && bar.querySelector('.pb-find'); if (!form || !glass || !main) return;
const q = form.querySelector('input'), count = form.querySelector('.qn');
const tx = (s, ...x) => ((window.GHW_T || {})[s] || s).replace(/\{(\d)\}/g, (m, i) => x[i]);      // the phrase in the page's language (docs/es.js)
const el = (tag, cls) => { const e = document.createElement(tag); e.className = cls; return e; };
const HL = window.CSS && CSS.highlights && window.Highlight && window.StaticRange;      // without it (before iOS 17.2) only the place the reader is at is marked, with a line around it

// ---------- the page as one line of letters ----------
// a letter as it is compared: small, without its accents; '' when it is only an accent or a hidden sign; ' ' for anything
// that stands between words. An apostrophe is kept inside a word: "God's" is not "gods"
const known = new Map();
function plain(ch) {
  let p = known.get(ch);
  if (p === undefined) known.set(ch, p = /['’‘ʼ]/.test(ch) ? "'" : /[\p{M}\u00ad\u200b-\u200f\u202a-\u202e\u2060\ufeff]/u.test(ch) ? ''
    : /[\p{L}\p{N}]/u.test(ch) ? ch.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace('ς', 'σ') : ' ');
  return p;
}
// letters are collected in c, with the number of the text they are from in n and their place in it in o
function line() {
  const c = [], n = [], o = [];
  const put = (l, k, i) => {
    const last = c[c.length - 1];
    if (l === ' ' || l === "'") { if (last === "'") c[c.length - 1] = ' '; if (last === "'" || last === ' ' || last === undefined) return; }
    c.push(l); n.push(k); o.push(i);
  };
  const add = (s, k) => { let i = 0; for (const ch of s) { const p = plain(ch); for (let j = 0; j < p.length; j++) put(p[j], k, i); i += ch.length; } };
  return {c, n, o, add, gap: () => put(' ', -1, 0)};
}
const SKIP = 'script, style, noscript, template, svg, audio, video, iframe, select, textarea, [aria-hidden=true], .toggles, .mine-x, .pop, .pn, .fnback, .say, sup.fn, a.n';
// what is on the page: s its letters, nodes its texts, units where a verse or paragraph starts, verses the verse numbers; null when
// the page has changed since it was read
let text = null;
function read() {
  const l = line(), nodes = [], units = [0], verses = [], later = []; let scripture = false;
  const unit = () => { l.gap(); if (units[units.length - 1] !== l.c.length) units.push(l.c.length); };
  const walk = from => {
    for (const x of from.childNodes) {
      if (x.nodeType === 3) { l.add(x.data, nodes.push(x) - 1); continue; }
      if (x.nodeType !== 1) continue;
      if (x.matches('span.v')) { unit(); verses.push(x); continue; }
      if (x.matches(SKIP)) continue;
      const show = x.localName === 'br' ? 'block' : getComputedStyle(x).display; if (show === 'none') continue;
      if (x.matches('.og')) { later.push(x); continue; }      // the Hebrew or Greek beside the English is read after it, so that words in either stand together from verse to verse
      const was = scripture, block = !/^(inline|contents|ruby)/.test(show), end = () => block && (scripture ? l.gap() : unit());
      if (x.matches('.chapter, .pairs')) { unit(); scripture = true; }
      end(); walk(x); end(); scripture = was; end();
    }
  };
  walk(main);
  if (later.length) { l.gap(); l.c.push('\n'); l.n.push(-1); l.o.push(0); units.push(l.c.length); later.forEach(x => { walk(x); unit(); }); }
  l.gap();
  return {s: l.c.join(''), n: l.n, o: l.o, nodes, units, verses, mixed: later.length > 0};
}

// ---------- looking for what was typed ----------
const between = c => c === undefined || c === ' ' || c === '\n' || c === "'";
// every place of w between a and b: [from, to]; first, last: a word starts, or ends, there
function spots(w, a, b, first, last) {
  const out = [], s = text.s;
  for (let i = s.indexOf(w, a); i >= 0 && i + w.length <= b; ) {
    if ((first && !between(s[i - 1])) || (last && !between(s[i + w.length]))) i = s.indexOf(w, i + 1);
    else { out.push([i, i + w.length]); i = s.indexOf(w, i + w.length); }
  }
  return out;
}
// the places on the page, in its order; a place is {at: [[from, to], ...]} or {v: a verse number}. null: too little was typed
function find(typed) {
  const l = line(); l.add(typed, 0);
  const w = l.c.join('').replace(/[ ']+$/, ''), number = /^\d+$/.test(w); if (w.length < 2 && !number) return null;
  const quoted = /^\s*["“”„«]/.test(typed), closed = quoted && /\S.*["“”„»]\s*$/.test(typed.trim().slice(1)), size = text.s.length;
  let out = spots(w, 0, size, quoted || number, closed || number).map(x => ({at: [x]}));
  if (number && !page.classList.contains('hide-v')) out.push(...text.verses.filter(v => v.textContent === w).map(v => ({v})));
  if (!out.length && !quoted && w.includes(' ')) {
    const words = [...new Set(w.split(' '))].sort((a, b) => b.length - a.length);
    text.units.forEach((a, i) => {
      const b = text.units[i + 1] ?? size, all = [];
      for (const x of words) { const s = spots(x, a, b, true, x.length < 2); if (!s.length) return; all.push(...s.filter(p => !all.some(o => p[0] < o[1] && o[0] < p[1]))); }
      out.push({at: all.sort((p, r) => p[0] - r[0])});
    });
  }
  if (number || text.mixed) {
    const node = h => h.v || text.nodes[text.n[h.at[0][0]]];
    out = out.map(h => [node(h), h]).sort((a, b) => a[0] === b[0] ? a[1].at[0][0] - b[1].at[0][0] : a[0].compareDocumentPosition(b[0]) & 4 ? -1 : 1).map(x => x[1]);
  }
  return out;
}
const ends = ([a, b]) => {
  const x = text.nodes[text.n[a]], y = text.nodes[text.n[b - 1]]; let e = text.o[b - 1] + 1;
  while (/[\p{M}\udc00-\udfff]/u.test(y.data[e] || '')) e++;      // the accents on the last letter are marked with it
  return {startContainer: x, startOffset: text.o[a], endContainer: y, endOffset: e};
};
const probe = document.createRange();
function boxes(h) {      // where a place is in the window
  if (h.v) return [h.v.getBoundingClientRect()];
  const out = [];
  for (const p of h.at) { const r = ends(p); probe.setStart(r.startContainer, r.startOffset); probe.setEnd(r.endContainer, r.endOffset); out.push(...probe.getClientRects()); }
  return out.filter(r => r.width && r.height);
}
const box = h => boxes(h)[0] || (h.v || text.nodes[text.n[h.at[0][0]]].parentNode).getBoundingClientRect();

// ---------- marks, and the two buttons on the word ----------
let hits = [], cur = -1, spot = 0, rings = [];      // cur: which of the places the reader is at; spot: how far down the page it is
const ranges = h => h.v ? [new StaticRange({startContainer: h.v, startOffset: 0, endContainer: h.v, endOffset: h.v.childNodes.length})] : h.at.map(p => new StaticRange(ends(p)));
const pill = el('div', 'finder toggles'), tip = el('p', 'qtip');
pill.setAttribute('role', 'group'); pill.setAttribute('aria-label', tx('Matches on this page'));
for (const [name, d, step] of [['Previous match', 'M6 14.5l6-6 6 6', -1], ['Next match', 'M6 9.5l6 6 6-6', 1]]) {
  const b = el('button', ''); b.type = 'button'; b.title = tx(name); b.setAttribute('aria-label', tx(name));
  b.innerHTML = `<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`;
  b.addEventListener('click', () => move(step)); pill.append(b);
}
function clear() {
  if (HL) { CSS.highlights.delete('ghw-found'); CSS.highlights.delete('ghw-found-now'); }
  pill.remove(); rings.forEach(x => x.remove()); rings = [];
}
// the buttons go above the word, or below it when the row would cover them. rise: how far the page is about to move up
function attach(rise = 0) {
  if (!hits[cur] || !text) return;
  const r = box(hits[cur]), X = scrollX, Y = scrollY; spot = r.top + Y;
  if (hits.length > 1 && !pill.isConnected) document.body.append(pill);      // the only match has nowhere to go to
  const w = pill.offsetWidth, h = pill.offsetHeight, up = r.top - rise - h - 5 > edge(Y + rise) + 2;
  pill.style.left = X + Math.max(6, Math.min(r.left + r.width / 2 - w / 2, page.clientWidth - w - 6)) + 'px';
  pill.style.top = Y + (up ? r.top - h - 5 : r.bottom + 5) + 'px';
  if (HL) return;
  rings.forEach(x => x.remove());
  rings = boxes(hits[cur]).map(b => { const x = el('div', 'finder-box'); Object.assign(x.style, {left: X + b.left + 'px', top: Y + b.top + 'px', width: b.width + 'px', height: b.height + 'px'}); document.body.append(x); return x; });
}
function mark(i) {
  cur = i;
  if (HL) { const now = new Highlight(...ranges(hits[i])); now.priority = 1; CSS.highlights.set('ghw-found-now', now); }
  count.textContent = tx('{0} of {1}', (i + 1).toLocaleString(), hits.length.toLocaleString());
}

// ---------- going to a place ----------
const calm = matchMedia('(prefers-reduced-motion: reduce)'), ROW = 41;
// the lower edge of the row when the page is scrolled to y: stuck to the top of the screen, or in its own place under the site header
const edge = y => Math.max(ROW, head.offsetTop + head.offsetHeight + (parseFloat(getComputedStyle(bar).marginTop) || 0) + ROW - y);
// the lowest line in view: above the phone's keyboard
const bottom = () => { const v = window.visualViewport; return v ? Math.min(innerHeight, v.offsetTop + v.height) : innerHeight; };
let home = 0, ours = 0, his = false;      // where the reader is by his own doing. The page moves by ours until then, unless he has begun to scroll since
function go(y, smooth) {
  const most = page.scrollHeight - innerHeight;
  if (y > most && bottom() < innerHeight) document.body.style.paddingBottom = Math.ceil(y - most + (parseFloat(document.body.style.paddingBottom) || 0)) + 'px';      // room to bring the end of the page above the keyboard
  y = Math.round(Math.max(0, Math.min(y, page.scrollHeight - innerHeight)));
  if (y === Math.round(scrollY)) return y;
  smooth = smooth && !calm.matches && Math.abs(y - scrollY) < innerHeight * 1.5;
  ours = Date.now() + 1500; his = false;
  scrollTo({left: scrollX, top: y, behavior: smooth ? 'smooth' : 'instant'});
  q.dispatchEvent(new CustomEvent('moved', {detail: smooth}));      // share.js
  return y;
}
// to the place, unless it is in view already; gives back where the page is, or is going
function reach(i, smooth) {
  mark(i);
  let r = box(hits[i]); const low = bottom(); let y = scrollY;
  if (r.right < 0 || r.left > page.clientWidth) { (hits[i].v || text.nodes[text.n[hits[i].at[0][0]]].parentNode).scrollIntoView({block: 'nearest', inline: 'center', behavior: 'instant'}); r = box(hits[i]); }      // in a wide table
  if (r.top < edge(y) + 3 || r.bottom > low - 10) y = go(scrollY + r.top - ROW - (low - ROW) * .3, smooth);
  attach(y - scrollY);
  return y;
}
function nearest() {
  const top = home + edge(home), low = home + bottom(), at = i => { const r = box(hits[i]); return [r.top + scrollY, r.bottom + scrollY]; };
  let a = 0, b = hits.length;      // the first that is not above what the reader has before him
  while (a < b) { const m = (a + b) >> 1; if (at(m)[1] <= top + 2) a = m + 1; else b = m; }
  if (a === hits.length) return a - 1;
  if (at(a)[0] < low - 10) { go(home); return a; }
  return a > 0 && top - at(a - 1)[1] < at(a)[0] - low ? a - 1 : a;
}
// stay: the page's text has changed, not what was typed
function look(stay) {
  clearTimeout(timer); if (!bar.classList.contains('searching')) return;
  const was = stay && q.value === asked ? cur : -1, many = hits.length; asked = q.value;
  text ??= read(); cur = -1; clear();
  const found = find(q.value); hits = found || [];
  count.textContent = found && !hits.length ? '0' : '';
  tip.textContent = found && !hits.length ? tx('Not on this page. Press Search for the whole site.') : ''; tip.hidden = !tip.textContent;
  if (!hits.length) { if (!stay) go(home); return; }
  if (HL) { const all = new Highlight(); for (const h of hits) for (const r of ranges(h)) all.add(r); CSS.highlights.set('ghw-found', all); }
  if (was < 0) return reach(nearest());
  const far = h => Math.abs(box(h).top + scrollY - spot);
  mark(hits.length === many ? was : hits.reduce((n, h, i) => far(h) < far(hits[n]) ? i : n, 0)); attach();
}
function move(by) {
  if (!text) look(true);
  if (hits.length) home = reach((cur + by + hits.length) % hits.length, true);
}

// ---------- the box ----------
let timer = 0, touch = false, asked = '';
const changed = new MutationObserver(list => {
  if (list.every(m => (m.target.nodeType === 1 ? m.target : m.target.parentNode)?.closest(SKIP))) return;
  text = null; clearTimeout(timer); timer = setTimeout(look, 120, true);
});
const size = window.ResizeObserver && new ResizeObserver(() => attach());
function open() {
  bar.classList.remove('away'); bar.classList.add('searching'); glass.setAttribute('aria-expanded', 'true');
  home = scrollY; text = null; form.append(tip); tip.hidden = true;
  q.focus({preventScroll: true}); q.select();
  changed.observe(main, {childList: true, characterData: true, subtree: true}); size?.observe(main);
  look();
}
function close(key) {
  bar.classList.remove('searching'); glass.setAttribute('aria-expanded', 'false');
  changed.disconnect(); size?.disconnect(); clearTimeout(timer); clear(); hits = []; cur = -1; text = null; count.textContent = ''; tip.remove();
  document.body.style.paddingBottom = '';
  q.blur(); if (key) glass.focus({preventScroll: true});
}
glass.setAttribute('aria-expanded', 'false');
glass.addEventListener('click', open);
form.querySelector('.hclose').addEventListener('click', e => close(!e.detail));
q.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(look, q.value.trim().length < 3 ? 280 : 130); });
bar.addEventListener('keydown', e => {
  if (!bar.classList.contains('searching')) return;
  if (e.key === 'Escape') { e.preventDefault(); close(true); }
  else if (e.target === q && (e.key === 'ArrowDown' || e.key === 'ArrowUp')) { e.preventDefault(); move(e.key === 'ArrowDown' ? 1 : -1); }
});
// With a mouse the buttons leave the cursor in the box; on a phone they put the keyboard away, and so does scrolling, so that
// more of the page is seen
pill.addEventListener('pointerdown', e => { touch = e.pointerType !== 'mouse'; });
pill.addEventListener('mousedown', e => { if (!touch) e.preventDefault(); });
pill.addEventListener('click', () => { if (touch) q.blur(); });
addEventListener('touchmove', e => { if (document.activeElement === q && !bar.contains(e.target)) q.blur(); }, {passive: true});
for (const t of ['wheel', 'touchmove', 'keydown']) addEventListener(t, e => { if (e.target !== q || /^Page/.test(e.key)) his = true; }, {passive: true});
addEventListener('scroll', () => { if (his || Date.now() > ours) home = scrollY; }, {passive: true});
addEventListener('resize', () => attach());
window.visualViewport?.addEventListener('resize', () => { if (cur >= 0 && text && document.activeElement === q) reach(cur); });      // the keyboard has come up
})();
