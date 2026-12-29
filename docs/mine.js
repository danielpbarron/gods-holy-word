// Personal bookmarks, highlights and notes (Daniel 2026-12-20). Everything a reader saves stays in their own
// browser (localStorage "ghw-mine"); nothing is sent anywhere, and no one else can see it, unless the reader shares a group.
// - Select words in Scripture or an article: highlight them (four colors), add a note, or bookmark that line. The same
//   bar copies the words ("Copy text") or a link to them.
// - Two of the icons above a page's title (tools/page_buttons.py) bookmark the whole page and copy its address.
// - The home page lists everything saved (.mine-home, Daniel 2026-12-24), with a backup download and
//   restore (Daniel 2026-12-20: no My Notes link in the header).
// - Named groups (Daniel 2026-12-27: "a new group called dec 27 bible study"): while a group is chosen, everything saved goes
//   into it. The groups are in "ghw-mine-groups" ([{id, name, about, t}]; about is a short description, if it has one), the chosen one's id in "ghw-mine-group", and an item
//   has the ids of its groups in g, so it can be in several or none.
// - A group can be turned off (Daniel 2026-12-28: "so that i can turn off seeing them"): it has off: 1 then, and what is only in
//   groups that are off does not show on the pages (seen()). It stays in My Notes. Off is this reader's own choice and is never shared.
//   Choosing a group to save in turns it on, and turning that group off ends the choice, so nothing vanishes as it is saved.
// - One group can be sent to someone else as a file, who adds it to their own notes (Daniel 2026-12-27). The file is like a
//   backup of that group alone, with share: 1; it never tells of the sender's other groups. Adding it changes nothing that the
//   reader already has: a group of another person with a name already taken gets a number, and only the very same group
//   (its id) is added to, so a newer file of it brings what is new.
// - A group can also be put on the website and opened by its link, holygods.org/notes/<id>, without accounts (Daniel 2026-12-27).
//   worker/index.js keeps it. Only the copy made at that moment is there: later changes go up when the reader says so. The
//   group then has link (the id), key (needed to change or remove it; never put it into anything that is shared) and sent
//   (a mark of what was last put there).
// - A group on the website can be one of questions (ask: 1; Daniel 2026-12-28, for Claude's questions to Darwin). Its page has a box under
//   each question and a "Send answers" button (renderAsk()), and nothing of it goes into the reader's own notes. What is typed is kept in
//   "ghw-answers" ({the link's id: {the question's id: {a: the answer, s: what was last sent of it}}}). Only the site's makers can make such
//   a group and read what was sent (worker/index.js).
// - Whatever is deleted can be had back (Daniel 2026-12-27, who had deleted his notes by accident): an Undo button shows for a
//   while, and "Recently deleted" at the end of My Notes keeps it for 30 days, in "ghw-mine-gone" ([{id, at, x: the item}]).
// Saved places are found again by their words (with the words around them), like share.js's links.
(() => {
  const KEY = 'ghw-mine';
  const t = (s, ...x) => ((window.GHW_T || {})[s] || s).replace(/\{(\d)\}/g, (m, i) => x[i]);      // the phrase in the page's language (docs/es.js)
  const BASE = new URL('.', document.currentScript ? document.currentScript.src : location.href);
  const COLORS = [['y', t('Yellow')], ['p', t('Pink')], ['b', t('Blue')], ['o', t('Orange')]];
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
  const RIBBON = '<svg viewBox="0 0 12 16" aria-hidden="true"><path d="M1.5 1h9v14L6 11.2 1.5 15z" fill="currentColor"/></svg>';
  const PEN = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 14h3l8.5-8.5-3-3L2 11v3zm9.9-12.3 3 3 .8-.8a1 1 0 0 0 0-1.4L14.1.9a1 1 0 0 0-1.4 0l-.8.8z" fill="currentColor"/></svg>';

  const TICK = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  // the selection bar's icons: the bookmark and the link are the ones above the title (tools/page_buttons.py),
  // the note a pencil and the copy one page over another (Daniel 2026-12-25)
  const svgOf = d => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`;
  const ACTS = [
    ['note', t('Add a note'), svgOf('M4 20l1-4.5L16.2 4.3a1.8 1.8 0 0 1 2.5 0l1 1a1.8 1.8 0 0 1 0 2.5L8.5 19zM14 6.5l3.5 3.5')],
    ['bm', t('Bookmark'), svgOf('M6.5 4h11v16L12 15.8 6.5 20z')],
    ['copy', t('Copy text'), svgOf('M9 8.5h10.5V21H9zM15 8.5V3.5H4.5V16H9')],
    ['link', t('Copy link'), svgOf('M10 13.5a4 4 0 0 0 5.7 0l3.6-3.6a4 4 0 0 0-5.7-5.7l-1.4 1.4M14 10.5a4 4 0 0 0-5.7 0l-3.6 3.6a4 4 0 0 0 5.7 5.7l1.4-1.4')]];

  // ---------- storage ----------
  function all() { try { const a = JSON.parse(localStorage.getItem(KEY) || '[]'); return Array.isArray(a) ? a : []; } catch (e) { return []; } }
  function save(a, key = KEY) {
    try { localStorage.setItem(key, JSON.stringify(a)); if (localStorage.getItem(key) !== null) return true; } catch (e) {}
    toast(t('This browser did not let the site save it. Private browsing or a storage setting may be blocking it.')); return false;
  }
  function toast(msg) {
    const t = document.createElement('div'); t.className = 'mine-toast mine-ui'; t.setAttribute('role', 'alert'); t.textContent = msg;
    document.body.appendChild(t); setTimeout(() => t.remove(), 6000);
  }
  function put(it) { const a = all().filter(x => x.id !== it.id); a.push(it); return save(a); }
  function drop(id) { return save(all().filter(x => x.id !== id)); }
  const newId = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);

  // ---------- named groups ----------
  const GROUPS = 'ghw-mine-groups', CUR = 'ghw-mine-group';
  function groups() {      // the newest first
    let a = []; try { a = JSON.parse(localStorage.getItem(GROUPS) || '[]'); } catch (e) {}
    return (Array.isArray(a) ? a : []).filter(g => g && g.id && g.name).sort((x, y) => y.t - x.t);
  }
  const groupOf = id => groups().find(g => g.id === id);
  // the group new things go into, if one is chosen
  function cur() { let id = null; try { id = localStorage.getItem(CUR); } catch (e) {} return (id && groupOf(id)) || null; }
  function setCur(id) { if (id && (groupOf(id) || {}).off) setGroup(id, {off: null}); try { if (id) localStorage.setItem(CUR, id); else localStorage.removeItem(CUR); } catch (e) {} }
  const sameName = (a, b) => a.trim().toLowerCase() === b.trim().toLowerCase();
  // a new group, or the one that already has that name; null when there is no name or it could not be saved
  function addGroup(name) {
    name = name.replace(/\s+/g, ' ').trim(); if (!name) return null;
    const a = groups(), had = a.find(g => sameName(g.name, name)); if (had) return had;
    const g = {id: newId(), name, t: Date.now()};
    return save(a.concat(g), GROUPS) ? g : null;
  }
  const inGroup = (it, id) => (it.g || []).includes(id);
  // whether a thing shows on the pages: it is in no group, or also the reader's own apart from its groups, or one of its groups is on
  function seen(it, gs = groups()) { const mine = gs.filter(g => inGroup(it, g.id)); return !mine.length || !!it.own || mine.some(g => !g.off); }
  function turn(g, on) { if (!on && cur() && cur().id === g.id) setCur(''); setGroup(g.id, {off: on ? null : 1}); }
  // whether the reader saved it, and did not get it with a group someone made. got: 1 marks the latter since 2026-12-29; before that
  // only the id tells: newId() begins with the time it was saved, and the ids in Claude's groups don't
  const byMe = it => !it.got && /^[a-z0-9]{9,13}$/.test(it.id) && Math.abs(parseInt(it.id.slice(0, 8), 36) - it.t) < 6e4;
  const offName = g => g.off ? t('{0} (off)', g.name) : g.name;
  function setIn(it, id, on) {
    const g = (it.g || []).filter(x => x !== id); if (on) g.push(id);
    if (g.length) it.g = g; else delete it.g;
    put(it);
  }
  const example = () => t('Name, such as {0} Bible study', new Date().toLocaleDateString(document.documentElement.lang || undefined, {month: 'short', day: 'numeric'}));
  const ABOUT = 300, aboutOf = s => s.replace(/\s+/g, ' ').trim().slice(0, ABOUT);
  // the name and the description together, on the home page (Daniel 2026-12-28)
  const groupForm = (act, g, label) => `<div class="gnew"><input type="text" maxlength="80" aria-label="Name of the group" placeholder="${esc(example())}" value="${esc(g ? g.name : '')}" autocomplete="off" enterkeyhint="done"></div>` +
    `<textarea class="ga" rows="2" maxlength="${ABOUT}" aria-label="Description of the group" placeholder="Short description, if you like">${esc(g && g.about || '')}</textarea><button type="button" class="btn sv" data-act="${act}">${label}</button>`;
  const nameForm = (act, value, label) => `<div class="gnew"><input type="text" maxlength="80" aria-label="${t('Name of the group')}" placeholder="${esc(example())}" value="${esc(value)}" autocomplete="off" enterkeyhint="done"><button type="button" class="btn sv" data-act="${act}">${label}</button></div>`;

  // ---------- deleted things, kept for a while ----------
  const GONE = 'ghw-mine-gone', DAYS = 30;
  // the bookmark of a whole page (the book list was at books/ until December 24, 2026)
  const pageMark = u => all().find(x => (x.u === 'books/' ? 'english/' : x.u) === (u === 'books/' ? 'english/' : u) && x.k === 'p');
  function bin() {      // the last deleted first
    let a = []; try { a = JSON.parse(localStorage.getItem(GONE) || '[]'); } catch (e) {}
    return (Array.isArray(a) ? a : []).filter(d => d && d.id && d.x && d.x.id && d.at > Date.now() - DAYS * 864e5).sort((x, y) => y.at - x.at);
  }
  // quietly: when there is no room for it, the thing is still deleted, and the Undo button still has it
  function setBin(a) { try { if (a.length) localStorage.setItem(GONE, JSON.stringify(a)); else localStorage.removeItem(GONE); } catch (e) {} }
  // those not back already some other way (the page bookmarked again, or a backup restored)
  function gone() {
    const have = new Map(all().map(x => [x.id, x]));
    return bin().filter(({x}) => have.has(x.id) ? x.n && !(have.get(x.id).n || '').includes(x.n) : !(x.k === 'p' && pageMark(x.u)));
  }
  function toBin(x) { const d = {id: newId(), at: Date.now(), x}; setBin([d].concat(bin())); return d; }
  function remove(id) { const x = all().find(i => i.id === id); return x && drop(id) ? toBin(x) : null; }
  function putBack(d) {
    const x = Object.assign({}, d.x), now = all().find(i => i.id === x.id), same = !now && x.k === 'p' && pageMark(x.u);
    const g = (x.g || []).filter(groupOf); if (g.length) x.g = g; else delete x.g;      // a group may have been deleted since
    let to = x;
    if (now) { to = now; if (!(now.n || '').includes(x.n || '')) now.n = [now.n, x.n].filter(Boolean).join('\n\n'); }      // only its note was deleted
    else if (same) { to = same; const both = [...new Set((same.g || []).concat(g))]; if (both.length) same.g = both; }
    if (!put(to)) return false;
    setBin(bin().filter(i => i.id !== d.id)); return true;
  }
  let undo = null;
  function hideUndo() { if (undo) { clearTimeout(undo.timer); undo.remove(); undo = null; } }
  function offerUndo(d) {
    hideUndo(); if (!d) return;
    const x = d.x, what = x.c === 'n' || all().some(i => i.id === x.id) ? 'Note deleted' : x.k === 'h' ? 'Highlight deleted' : 'Bookmark deleted';
    const box = undo = document.createElement('div'), at = Date.now(); box.className = 'mine-toast mine-undo mine-ui'; box.setAttribute('role', 'status');
    box.innerHTML = `<span>${t(what)}</span><button type="button">${t('Undo')}</button>`;
    // (the click of the tap that deleted it can land here, when the button that was tapped is gone)
    box.querySelector('button').addEventListener('click', () => { if (Date.now() - at < 400) return; hideUndo(); if (putBack(d)) redraw(); });
    document.body.appendChild(box); box.timer = setTimeout(hideUndo, 12000);
  }

  // ---------- which page is this ----------
  // Chapters and books are kept as "#john-3" and "#john", their addresses when the first notes were saved; articles by their path
  // (none on the home page, the book list and the search page, which are lists of links)
  function page() {
    const s = document.querySelector('main [data-page]');
    if (s) return '#' + s.dataset.page;
    let path = decodeURI(location.pathname);
    const bp = decodeURI(BASE.pathname);
    path = path.startsWith(bp) ? path.slice(bp.length) : path.replace(/^\//, '');
    path = path.replace(/index\.html$/, '').replace(/^tracts\/$/, 'tract/');      // (kept under its address until December 28, 2026)
    return path === '404.html' || /^((home|english|search)\/|notes\/.*)?$/.test(path) ? null : path;
  }
  const root = () => document.querySelector('main .read');
  const title = () => document.title.replace(/ · (A True Church · )?God's Holy Word$/, '').replace(/^God's Holy Word$/, 'Home');
  // (the Spanish pages are kept as "#spanish/john-3" and are at espanol/juan/3/: tools/spanish.py keeps this line)
  const MOVED = {"spanish/genesis":"espanol/genesis","spanish/exodus":"espanol/exodo","spanish/leviticus":"espanol/levitico","spanish/numbers":"espanol/numeros","spanish/deuteronomy":"espanol/deuteronomio","spanish/joshua":"espanol/josue","spanish/judges":"espanol/jueces","spanish/ruth":"espanol/rut","spanish/1-samuel":"espanol/1-samuel","spanish/2-samuel":"espanol/2-samuel","spanish/1-kings":"espanol/1-reyes","spanish/2-kings":"espanol/2-reyes","spanish/1-chronicles":"espanol/1-cronicas","spanish/2-chronicles":"espanol/2-cronicas","spanish/ezra":"espanol/esdras","spanish/nehemiah":"espanol/nehemias","spanish/esther":"espanol/ester","spanish/job":"espanol/job","spanish/psalms":"espanol/salmos","spanish/proverbs":"espanol/proverbios","spanish/ecclesiastes":"espanol/eclesiastes","spanish/song-of-songs":"espanol/cantares","spanish/isaiah":"espanol/isaias","spanish/jeremiah":"espanol/jeremias","spanish/lamentations":"espanol/lamentaciones","spanish/ezekiel":"espanol/ezequiel","spanish/daniel":"espanol/daniel","spanish/hosea":"espanol/oseas","spanish/joel":"espanol/joel","spanish/amos":"espanol/amos","spanish/obadiah":"espanol/abdias","spanish/jonah":"espanol/jonas","spanish/micah":"espanol/miqueas","spanish/nahum":"espanol/nahum","spanish/habakkuk":"espanol/habacuc","spanish/zephaniah":"espanol/sofonias","spanish/haggai":"espanol/hageo","spanish/zechariah":"espanol/zacarias","spanish/malachi":"espanol/malaquias","spanish/matthew":"espanol/mateo","spanish/mark":"espanol/marcos","spanish/luke":"espanol/lucas","spanish/john":"espanol/juan","spanish/acts":"espanol/hechos","spanish/romans":"espanol/romanos","spanish/1-corinthians":"espanol/1-corintios","spanish/2-corinthians":"espanol/2-corintios","spanish/galatians":"espanol/galatas","spanish/ephesians":"espanol/efesios","spanish/philippians":"espanol/filipenses","spanish/colossians":"espanol/colosenses","spanish/1-thessalonians":"espanol/1-tesalonicenses","spanish/2-thessalonians":"espanol/2-tesalonicenses","spanish/1-timothy":"espanol/1-timoteo","spanish/2-timothy":"espanol/2-timoteo","spanish/titus":"espanol/tito","spanish/philemon":"espanol/filemon","spanish/hebrews":"espanol/hebreos","spanish/james":"espanol/santiago","spanish/1-peter":"espanol/1-pedro","spanish/2-peter":"espanol/2-pedro","spanish/1-john":"espanol/1-juan","spanish/2-john":"espanol/2-juan","spanish/3-john":"espanol/3-juan","spanish/jude":"espanol/judas","spanish/revelation":"espanol/apocalipsis"};
  const href = (u, v) => BASE.href + (u.startsWith('#') ? u.slice(1).replace(/^(.+?)(?:-(\d+))?$/, (m, b, c) => (MOVED[b] || b) + (c ? '/' + c : '')) + '/' + (v ? '#' + v : '') : u);

  // ---------- text of the page and positions in it ----------
  // Footnote markers (sup) are left out of the text that saved places are found by: they are renumbered
  // whenever a chapter's notes change, which would lose every highlight that crossed one.
  // The "We love correction" box on chapter pages is left out too: it isn't part of the text.
  // So is the chapter's copy beside the Hebrew or Greek (orig.js), which gets what is drawn on the chapter. With og, the text
  // is that of the Hebrew or Greek alone: items saved there have og: 1.
  const SKIP = 'script, style, .toggles, .mine-x, .pop, sup, .chapter ~ .correction, .pairs';
  function textIndex(r, og) {
    const w = document.createTreeWalker(r, NodeFilter.SHOW_TEXT, {acceptNode: n => (og ? !n.parentNode.closest('.og:not(.none)') || n.parentNode.closest('.mine-x') : n.parentNode.closest(SKIP)) ? 2 : 1});
    const nodes = []; let full = '', n;
    while ((n = w.nextNode())) { nodes.push([n, full.length]); full += n.data; }
    return {full, nodes};
  }
  function rangeOffsets(range, r, og) {
    const ix = textIndex(r, og); let s = null, e = null;
    for (const [n, at] of ix.nodes) {
      if (!range.intersectsNode(n)) continue;
      const a = n === range.startContainer ? range.startOffset : 0;
      const b = n === range.endContainer ? range.endOffset : n.data.length;
      if (b <= a && n !== range.startContainer) continue;
      if (s === null) s = at + a;
      e = at + b;
    }
    if (s === null || e <= s) return null;
    const x = ix.full.slice(s, e);
    s += x.length - x.trimStart().length; e -= x.length - x.trimEnd().length;
    if (e - s < 1) return null;
    return {s, e, ix};
  }
  function anchorOf(range, r, og) {
    const o = rangeOffsets(range, r, og); if (!o) return null;
    const f = o.ix.full;
    return {x: f.slice(o.s, o.e), pre: f.slice(Math.max(0, o.s - 40), o.s), suf: f.slice(o.e, o.e + 40), o: o.s};
  }
  function locate(q, ix) {
    if (!q || !q.x) return null;
    const f = ix.full; let best = null, i = -1;
    while ((i = f.indexOf(q.x, i + 1)) >= 0) {
      let sc = 0;
      const before = f.slice(Math.max(0, i - q.pre.length), i), after = f.slice(i + q.x.length, i + q.x.length + q.suf.length);
      for (let k = 1; k <= Math.min(before.length, q.pre.length) && before[before.length - k] === q.pre[q.pre.length - k]; k++) sc++;
      for (let k = 0; k < Math.min(after.length, q.suf.length) && after[k] === q.suf[k]; k++) sc++;
      sc -= Math.abs(i - (q.o || 0)) / 1e6;
      if (!best || sc > best.sc) best = {s: i, e: i + q.x.length, sc};
    }
    return best;
  }
  // when the exact words are gone (saved before footnote markers were left out, or the text changed a
  // little), look for the words with any spacing, nearest to where they were
  function loose(words, ix, o) {
    const w = (words || '').replace(/\s+/g, ' ').trim().split(' ').filter(Boolean);
    if (!w.length) return null;
    const re = new RegExp(w.map(x => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('\\s*'), 'g');
    let best = null, m;
    while ((m = re.exec(ix.full))) { const d = Math.abs(m.index - (o || 0)); if (!best || d < best.d) best = {s: m.index, e: m.index + m[0].length, d}; if (!m[0].length) re.lastIndex++; }
    return best;
  }
  // the verse a position is in (chapters only): the last verse number before it
  function verseAt(range) {
    let v = null; const at = range.cloneRange(); at.collapse(true);
    document.querySelectorAll('main .chapter span.v').forEach(el => {
      if (at.comparePoint(el, 0) <= 0) v = el.textContent;
    });
    return v;
  }
  function refLabel(range) {
    const r = root(); if (!r) return '';
    if (!r.querySelector('.chapter')) return '';
    if (range.startContainer.parentElement && range.startContainer.parentElement.closest('.notes')) return title() + t(', footnotes');
    const v = verseAt(range);
    return v ? title() + ':' + v : title();
  }

  // ---------- "Copy text" (Daniel 2026-12-23) ----------
  // The selected words without verse numbers, footnote markers or anything else that is not the text, with poetry
  // lines and paragraphs kept, and then where they are from: (John 3:16-17). Articles get the words alone.
  const NOTTEXT = 'script, style, .toggles, .mine-x, .pop, sup.fn, span.v, .chnum, .fnback, .notes a.n';
  const BLOCK = 'p, div, li, h1, h2, h3, h4, h5, h6, blockquote, td, th, section, article';
  function copyText(range, r) {
    const start = range.startContainer.nodeType === 1 ? range.startContainer : range.startContainer.parentElement;
    const chapter = r.querySelector('.chapter'), notes = !!(chapter && start.closest('.notes'));
    // on a chapter page only the chapter itself, or only its footnotes when the selection starts in them
    const part = chapter ? (notes ? start.closest('.notes') : chapter) : r;
    const w = document.createTreeWalker(part, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
    let out = '', block = null, v = chapter ? verseAt(range) : null, first = null, last = null, n;
    const used = new Set();
    while ((n = w.nextNode())) {
      if (!range.intersectsNode(n)) continue;
      if (n.nodeType === 1) {
        if (n.matches('.chapter span.v')) v = n.textContent;
        else if (n.nodeName === 'BR') out += '\n';
        continue;
      }
      const el = n.parentElement, sup = el.closest('sup');
      // (some quoted works in the articles keep their own footnote numbers, which are plain raised numbers)
      if (el.closest(NOTTEXT) || (sup && /^[\s\d,]*$/.test(sup.textContent))) continue;
      const t = n.data.slice(n === range.startContainer ? range.startOffset : 0, n === range.endContainer ? range.endOffset : undefined).replace(/\s+/g, ' ');
      if (!t.trim()) { out += t; continue; }
      const b = el.closest(BLOCK);
      if (block && b !== block) {
        // lines of one poem, and a poem and the words that lead into it, are a line apart; the rest a blank line
        const p = block.closest('.poem'), q = b.closest('.poem');
        out += p === q ? (p ? '\n' : '\n\n') : p && q ? '\n\n' : '\n';
      }
      block = b; out += t;
      if (notes) used.add(el.closest('li'));
      else if (chapter && /[\p{L}\p{N}]/u.test(t) && !el.closest('p.h')) { if (first === null) first = v; last = v; }
    }
    out = out.replace(/ *\n */g, '\n').replace(/ +/g, ' ').replace(/\n{3,}/g, '\n\n').trim();
    if (!chapter || !out) return out;
    const ch = title().replace(/^Psalms /, 'Psalm ');
    let ref = ch;
    if (notes) {
      const li = used.size === 1 ? [...used][0] : null;
      const at = li ? [...new Set([...li.querySelectorAll('.fnback a')].map(a => (/^\d+:(\d+(?:-\d+)?)/.exec(a.textContent) || [])[1]).filter(Boolean))] : [];
      ref = li ? 'footnote for ' + ch + (at.length ? ':' + at.join(', ') : '') : ch + ', footnotes';
    } else if (first) ref += ':' + first + (last !== first ? '-' + last : '');
    return out + ' (' + ref + ')';
  }

  // ---------- Bookmark and Copy link above the title ----------
  // They work on every page that has them, also the book list, where nothing else can be saved (see page()).
  const btns = document.querySelector('.pagebtns'), pbMark = btns && btns.querySelector('.pb-mark');
  const key = () => page() || 'english/';
  const marked = () => { const x = pageMark(key()); return x && seen(x) ? x : null; };
  const showMark = () => { if (pbMark) pbMark.setAttribute('aria-pressed', String(!!marked())); };
  if (pbMark) {
    const tip = document.createElement('span'); tip.className = 'pb-tip'; tip.setAttribute('role', 'status'); btns.appendChild(tip);
    let told = 0;
    const tell = t => { tip.textContent = t; clearTimeout(told); told = setTimeout(() => { tip.textContent = ''; }, 1800); };
    // the address without a verse, section or highlight; ' is written %27 so chat apps keep the whole link
    btns.querySelector('.pb-link').addEventListener('click', () => toClipboard(new URL(href(key())).href.replace(/'/g, '%27'), ok => tell(t(ok ? 'Link copied' : 'Could not copy'))));
    pbMark.addEventListener('click', () => {
      const had = marked(), g = cur(), off = !had && pageMark(key());
      // it is bookmarked in a group that is off: that bookmark is also made the reader's own, or no longer
      if (off) { if (g) setIn(off, g.id, true); else put(Object.assign(off, {own: 1})); showMark(); if (marked()) tell(t('Bookmarked')); return; }
      if (had && had.own && had.g && !seen(Object.assign({}, had, {own: 0}))) { delete had.own; put(had); showMark(); if (!marked()) tell(t('Bookmark removed')); return; }
      // with a group chosen, the button is about that group: a bookmark that is also elsewhere is kept there
      if (had && g && !inGroup(had, g.id)) { setIn(had, g.id, true); tell(t('Added to the group')); return; }
      if (had && g && had.g.length > 1) { setIn(had, g.id, false); tell(t('Taken out of the group')); return; }
      if (had) remove(had.id); else put(Object.assign({id: newId(), k: 'p', u: key(), ti: title(), t: Date.now()}, g ? {g: [g.id]} : {}));
      showMark();
      if (!!marked() === !had) tell(t(had ? 'Bookmark removed' : 'Bookmarked'));   // if it could not be saved, save() has said so
    });
  }

  // ---------- passages mentioned in a note ----------
  // They are links (Daniel 2026-12-27). refs.js knows the books; pages that don't have it get it when a note may need it.
  const known = () => typeof GHW !== 'undefined' && !!GHW.mentions;
  let fetching = null;
  function needRefs(then) {
    if (known()) return;
    fetching = fetching || new Promise(ok => { const s = document.createElement('script'); s.src = new URL('refs.js', BASE).href; s.onload = ok; s.onerror = () => { fetching = null; }; document.head.appendChild(s); });
    fetching.then(() => { if (known()) then(); });
  }
  const mentioned = n => known() && /\d/.test(n || '') ? GHW.mentions(n) : [];
  function noteHtml(n) {
    let out = '', i = 0;
    for (const [a, b, to] of mentioned(n)) { out += esc(n.slice(i, a)) + `<a href="${esc(BASE.href + to)}">${esc(n.slice(a, b))}</a>`; i = b; }
    return out + esc(n.slice(i));
  }

  // ---------- drawing saved things on the page ----------
  let busy = false;
  function wrap(ix, s, e, make) {
    const out = [];
    for (const [n, at] of ix.nodes) {
      const a = Math.max(s, at), b = Math.min(e, at + n.data.length);
      if (b <= a) continue;
      if (!n.data.slice(a - at, b - at).trim() && n.parentNode.closest('ol, ul, table, tr, tbody')) continue;
      let t = n;
      if (a - at > 0) t = t.splitText(a - at);
      if (b - a < t.data.length) t.splitText(b - a);
      const m = make(); t.parentNode.insertBefore(m, t); m.appendChild(t); out.push(m);
    }
    return out;
  }
  function clear(r) {
    r.querySelectorAll('.mine-x').forEach(x => x.remove());
    r.querySelectorAll('mark.mine-hl').forEach(m => { const p = m.parentNode; while (m.firstChild) p.insertBefore(m.firstChild, m); m.remove(); p.normalize(); });
  }
  // one saved thing in the list. where: '' in the list of everything, a group's id in that group, 'pick' while choosing what goes into one,
  // 'gone' among what was deleted (more is then the entry it is in, and in 'pick' whether it is picked)
  function row(x, where, more) {
    const icon = x.k === 'p' || x.k === 'b' ? `<span class="ic bm">${RIBBON}</span>` : x.c === 'n' ? `<span class="ic nt">${PEN}</span>` : `<span class="ic sw mine-c-${esc(x.c)}"></span>`;
    const what = x.k === 'p' ? 'Whole page' : esc(x.ref || '');
    const names = where && where !== 'pick' && where !== 'gone' ? [] : groups().filter(g => inGroup(x, g.id)).map(g => g.name);
    const date = `<span class="dt">${[(where === 'gone' ? 'Deleted ' : '') + new Date(where === 'gone' ? more.at : x.t).toLocaleDateString(undefined, {month: 'short', day: 'numeric', year: 'numeric'}), ...names.map(esc), ...(where === 'pick' && !byMe(x) ? ['Came with a group'] : [])].join(' · ')}</span>`;
    const inside = `${icon}<span class="tx">${what ? `<span class="rf">${what}</span>` : ''}${x.q ? `<q>${esc(snippet(x.d || x.q.x, 160))}</q>` : ''}${where === 'gone' && x.n ? `<span class="nt">${noteHtml(x.n)}</span>` : x.n ? `<span class="nt">${esc(x.n)}</span>` : ''}${date}</span>`;
    // a note with links in it stands beside the row's own link, since a link can't be inside another
    const place = data => mentioned(x.n).length
      ? `<div class="two"><a href="${esc(href(x.u, x.v))}"${data}>${icon}<span class="tx">${what ? `<span class="rf">${what}</span>` : ''}${x.q ? `<q>${esc(snippet(x.d || x.q.x, 160))}</q>` : ''}</span></a><div class="tx"><span class="nt">${noteHtml(x.n)}</span>${date}</div></div>`
      : `<a href="${esc(href(x.u, x.v))}"${data}>${inside}</a>`;
    if (where === 'pick') return `<li><button type="button" class="pk" data-pick="${esc(x.id)}" aria-pressed="${more}"><span class="ck">${more ? TICK : ''}</span>${inside}</button></li>`;
    if (where === 'gone') return `<li><div class="was">${inside}</div><button type="button" class="btn" data-back="${esc(more.id)}">Put back</button></li>`;
    if (where === 'look') return `<li>${place('')}</li>`;
    return `<li>${place(` data-go="${esc(x.id)}"`)}<button type="button" class="x" data-drop="${esc(x.id)}" aria-label="${where ? 'Take out of this group' : 'Remove'}" title="${where ? 'Take out of this group' : 'Remove'}">×</button></li>`;
  }
  let visit = null;
  function draw() {
    showMark();
    const r = root(); const u = page();
    if (!r || !u) { draw.n = (draw.n || 0) + 1; return; }
    busy = true; draw.n = (draw.n || 0) + 1;
    clear(r);
    // what was opened from My Notes shows on that visit, even if its group is off
    let go = null; try { go = sessionStorage.getItem('ghw-mine-go'); } catch (e) {}
    if (go) visit = go;
    const gs = groups(), items = all().filter(x => x.u === u && (x.id === visit || seen(x, gs)));
    for (const it of items.filter(x => x.k !== 'p').sort((a, b) => (a.q.o || 0) - (b.q.o || 0))) {
      if (it.og && !r.querySelector('.pairs')) continue;
      const ix = textIndex(r, it.og); let at = locate(it.q, ix);
      if (!at) {
        at = loose(it.d, ix, it.q.o) || loose(it.q.x, ix, it.q.o);
        if (!at) continue;
        // keep the words as they are now, so it is found directly next time
        const f = ix.full; it.q = {x: f.slice(at.s, at.e), pre: f.slice(Math.max(0, at.s - 40), at.s), suf: f.slice(at.e, at.e + 40), o: at.s}; put(it);
      }
      if (it.k === 'h') {
        const ms = wrap(ix, at.s, at.e, () => { const m = document.createElement('mark'); m.className = 'mine-hl mine-c-' + (it.c || 'y'); m.dataset.mine = it.id; return m; });
        if (ms.length && it.n) {
          const pin = document.createElement('button'); pin.type = 'button'; pin.className = 'mine-x mine-pin'; pin.dataset.mine = it.id;
          pin.setAttribute('aria-label', t('Your note')); pin.innerHTML = PEN; const m = ms[ms.length - 1]; (m.closest('.pr .o') || m).after(pin);
        }
      } else if (it.k === 'b') {
        const rib = document.createElement('button'); rib.type = 'button'; rib.className = 'mine-x mine-bm'; rib.dataset.mine = it.id;
        rib.setAttribute('aria-label', t('Your bookmark') + (it.n ? t(' with a note') : '')); rib.innerHTML = RIBBON;
        const node = ix.nodes.find(([n, p]) => p <= at.s && at.s < p + n.data.length);
        if (node && it.og) node[0].parentNode.closest('.o, .og > *').before(rib);
        else if (node) { let t = node[0]; if (at.s - node[1] > 0) t = t.splitText(at.s - node[1]); t.parentNode.insertBefore(rib, t); }
      }
    }
    if (window.beside) window.beside.mirror();
    mo.takeRecords(); busy = false;
    goPending();
  }
  // an item as it is seen: the chapter is hidden while its copy stands beside the Hebrew or Greek
  const drawn = id => [...document.querySelectorAll(`[data-mine="${CSS.escape(id)}"]`)].filter(x => x.getClientRects().length);
  function goPending() {
    let id = null; try { id = sessionStorage.getItem('ghw-mine-go'); } catch (e) {}
    if (!id) return;
    const el = drawn(id)[0] || (all().some(x => x.id === id && x.k === 'p') ? root() : null);
    if (!el) return;
    try { sessionStorage.removeItem('ghw-mine-go'); } catch (e) {}
    if (el !== root()) bring(id);
  }
  // Bring a saved place to the middle of the screen. It is looked up again each time, because the page may have been drawn
  // anew since (articles are, when their footnotes get their back links). Letters and pictures that arrive late move the
  // text, so it is done again after them, unless the reader has begun to move about the page.
  function bring(id) {
    let moved = false;
    const EV = ['pointerdown', 'touchstart', 'wheel', 'keydown'], stop = () => { moved = true; EV.forEach(t => removeEventListener(t, stop, true)); };
    EV.forEach(t => addEventListener(t, stop, {capture: true, passive: true}));
    const to = () => { const el = !moved && drawn(id)[0]; if (el) el.scrollIntoView({block: 'center'}); };
    setTimeout(() => {
      to();
      document.querySelectorAll(`[data-mine="${CSS.escape(id)}"]`).forEach(m => { m.classList.add('mine-flash'); setTimeout(() => m.classList.remove('mine-flash'), 1800); });
    }, 60);
    const loaded = document.readyState === 'complete' ? Promise.resolve() : new Promise(ok => addEventListener('load', ok, {once: true}));
    const fonts = document.fonts ? document.fonts.ready : Promise.resolve();
    fonts.then(() => setTimeout(to, 80));
    loaded.then(() => fonts).then(() => setTimeout(() => { to(); stop(); }, 120));
  }
  let pend = null;
  const mo = new MutationObserver(ms => { if (busy || ms.every(m => m.target.closest('.pagerow'))) return; clearTimeout(pend); pend = setTimeout(draw, 40); });
  function watch() { const m = document.querySelector('main'); if (m) mo.observe(m, {childList: true, subtree: true}); }

  // ---------- floating bits: selection bar and item popover ----------
  let bar = null, sel = null, card = null;
  // iPhone: the first tap after selecting text can be eaten (it closes the system's copy menu, and no click
  // follows), and the selection can collapse before the click. So the bar's and card's buttons act on the
  // pointer being lifted from the same button, with the selection taken when it was pressed (Daniel 2026-12-20).
  let press = null, pressSel = null, tapped = 0, tapAt = null;
  function place(el, rect) {
    document.body.appendChild(el);
    const w = el.offsetWidth, vw = document.documentElement.clientWidth;
    el.style.left = Math.max(8, Math.min(window.scrollX + rect.left + rect.width / 2 - w / 2, window.scrollX + vw - w - 8)) + 'px';
    // below the words, or above them when there is no room below
    const h = el.offsetHeight, below = rect.bottom + 10 + h <= window.innerHeight || rect.top - 10 - h < 0;
    el.style.top = (window.scrollY + (below ? rect.bottom + 10 : rect.top - 10 - h)) + 'px';
  }
  // Phones and tablets show their own copy menu right beside the selected words (above or below them), over the
  // page, so there the bar keeps away from the words: at the bottom of the screen, or at the top, under the row of icons
  // if that is in view, when the selection ends down there (Daniel 2026-12-22).
  let touch = matchMedia('(pointer: coarse)').matches;
  function dock() {
    const s = getSelection(); if (!bar || !s.rangeCount || s.isCollapsed) return;
    if (!bar.isConnected) document.body.appendChild(bar);
    bar.classList.add('dock');
    const vv = window.visualViewport || {offsetTop: 0, offsetLeft: 0, width: innerWidth, height: innerHeight};
    const rects = s.getRangeAt(0).getClientRects(); if (!rects.length) return;
    const h = bar.offsetHeight, row = document.querySelector('.pagerow.on'), head = document.querySelector('header.top');
    const start = rects[0].top, end = rects[rects.length - 1].bottom;
    // (the row's height, not where it is this moment: it may still be sliding in)
    const top = Math.max(vv.offsetTop, row ? (row.classList.contains('away') ? 0 : row.offsetHeight) : head ? head.getBoundingClientRect().bottom : 0) + 8;
    const bottom = vv.offsetTop + vv.height - h - 14;
    const MENU = 80, HANDLE = 24; // room for the phone's menu above the words, and for the drag handle below them
    const up = end + HANDLE > bottom && start - MENU > top + h;
    bar.style.top = (up ? top : bottom) + 'px';
    bar.style.left = Math.max(vv.offsetLeft + 8, vv.offsetLeft + (vv.width - bar.offsetWidth) / 2) + 'px';
  }
  let docking = 0;
  const redock = () => { if (bar && bar.classList.contains('dock') && !docking) docking = requestAnimationFrame(() => { docking = 0; dock(); }); };
  window.addEventListener('scroll', redock, {passive: true});
  window.addEventListener('resize', redock);
  if (window.visualViewport) { visualViewport.addEventListener('resize', redock); visualViewport.addEventListener('scroll', redock); }
  function hideBar() { if (bar) { bar.remove(); bar = null; sel = null; } }
  function closeCard() {
    if (!card) return;
    const ta = card.querySelector('textarea'), {id, orig} = card.dataset;
    card.remove(); card = null;
    if (ta) commitNote(id, ta.value, orig);
  }
  // a card that is left: what was put only into groups that are off goes from the page
  function leaveCard() { const id = card && card.dataset.id; closeCard(); const it = id && all().find(x => x.id === id); if (it && !seen(it)) draw(); }
  // a note is kept as it is typed, so leaving the card any way at all never loses it
  // (was: what it said when the card was opened. A note whose words were all taken out can be had back like a deleted one)
  function commitNote(id, text, was) {
    const it = all().find(x => x.id === id); if (!it) return null;
    it.n = text.trim();
    const old = !it.n && was ? Object.assign({}, it, {n: was}) : null;
    if (!it.n && it.c === 'n') { if (drop(id) && old) offerUndo(toBin(old)); draw(); return null; }
    if (it.n) delete it.fresh;
    if (put(it) && old) offerUndo(toBin(old));
    draw(); return it;
  }
  function showBar() {
    if (press) return;
    const s = getSelection();
    if (!s.rangeCount || s.isCollapsed) { if (!(bar && bar.matches(':hover'))) hideBar(); return; }
    hideUndo();      // it would lie over the bar on a phone
    const chosen = s.getRangeAt(0); let range = chosen; const r = root(); const u = page();
    if (!r || !u || !r.contains(range.commonAncestorContainer)) { hideBar(); return; }
    const host = range.commonAncestorContainer.nodeType === 1 ? range.commonAncestorContainer : range.commonAncestorContainer.parentNode;
    if (host.closest('input, textarea, .toggles, .mine-x')) return;
    // beside the Hebrew or Greek: the same words in the chapter itself, or those of the original
    const side = window.beside && window.beside.pick(range), og = side && side.og ? 1 : 0;
    if (side) { if (!side.range) { hideBar(); return; } range = side.range; }
    const q = anchorOf(range, r, og); if (!q) { hideBar(); return; }
    // the verse is found from the first selected letter (a selection can start in the space before a verse number)
    const ix = textIndex(r, og); const nd = ix.nodes.find(([n, p]) => p <= q.o && q.o < p + n.data.length);
    const st = document.createRange(); if (nd) st.setStart(nd[0], q.o - nd[1]); else st.setStart(range.startContainer, range.startOffset);
    // the words as shown in My Notes: without verse numbers and footnote markers
    const cl = range.cloneContents(); cl.querySelectorAll('sup, span.v, .chnum, .mine-x').forEach(x => x.remove());
    const d = cl.textContent.replace(/\s+/g, ' ').trim();
    sel = {q, d, ref: refLabel(st), v: r.querySelector('.chapter') ? verseAt(st) : null, copy: og ? '' : copyText(range, r) || d, range: chosen.cloneRange(),
      link: location.href};      // share.js has put the link to this selection in the address bar (#...~hl=...)
    if (og) {
      const ch = title(), v = side.v || null;      // 0 is a psalm's title
      Object.assign(sel, {og, v, d: q.x.replace(/\s+/g, ' '), ref: ch + (v ? ':' + v : '') + ', ' + side.lang});
      sel.copy = sel.d + ' (' + ch.replace(/^Psalms /, 'Psalm ') + (v ? ':' + v + (side.to > v ? '-' + side.to : '') : '') + ')';
    }
    if (!bar) {
      bar = document.createElement('div'); bar.className = 'mine-bar mine-ui'; bar.setAttribute('role', 'toolbar'); bar.setAttribute('aria-label', t('Save the selected words'));
      bar.innerHTML = COLORS.map(([c, n]) => `<button type="button" class="sw mine-c-${c}" data-hl="${c}" title="${t('Highlight {0}', n.toLowerCase())}" aria-label="${t('Highlight {0}', n.toLowerCase())}"></button>`).join('') +
        ACTS.map(([a, n, svg]) => `<button type="button" class="ib" data-act="${a}" title="${n}" aria-label="${n}">${svg}</button>`).join('') + '<button type="button" class="gb" data-act="group"></button><span class="pb-tip" role="status"></span>';
    }
    // which group it will be saved in; a tap chooses another. Not there until the reader has made a group
    const g = cur(), gb = bar.querySelector('.gb');
    gb.hidden = !groups().length; gb.textContent = g ? t('Saving in: {0}', g.name) : t('Not saving in a group');
    if (touch) { dock(); return; }
    bar.classList.remove('dock');
    const rects = chosen.getClientRects(); const last = rects[rects.length - 1] || chosen.getBoundingClientRect();
    place(bar, last);
  }
  function make(k, extra) {
    const it = Object.assign({id: newId(), k, u: page(), ti: title(), t: Date.now()}, extra, sel && sel.og ? {og: 1} : {}, cur() ? {g: [cur().id]} : {});
    put(it); return it;
  }
  const choice = (id, name, on) => `<button type="button" class="gc" data-group="${esc(id)}" aria-pressed="${on}"><span class="ck">${on ? TICK : ''}</span><span>${esc(name)}</span></button>`;
  // from the selection bar: the group that new things go into. The words are selected again afterwards.
  let after = null;
  function chooseGroup(range) {
    const rects = range.getClientRects(), at = rects[rects.length - 1] || range.getBoundingClientRect();
    closeCard(); hideBar(); after = range;
    card = document.createElement('div'); card.className = 'mine-card mine-ui'; card.dataset.choose = '1';
    const g = cur();
    card.innerHTML = `<div class="hd"><b>${t('Save in which group?')}</b><button type="button" class="x" data-act="close" aria-label="${t('Close')}">×</button></div>` +
      `<div class="gl">${choice('', t('No group'), !g)}${groups().map(x => choice(x.id, offName(x), !!g && g.id === x.id)).join('')}</div>${nameForm('newgroup', '', t('New group'))}`;
    place(card, at);
  }
  function groupChosen() {
    const range = after; after = null; closeCard();
    if (!range || !range.startContainer.isConnected) return;
    const s = getSelection(); s.removeAllRanges(); s.addRange(range); showBar();
  }
  function cardFor(id, edit) {      // edit: true to write the note, 'groups' to choose the item's groups
    const it = all().find(x => x.id === id); if (!it) return;
    closeCard(); hideBar();
    const at = drawn(id), anchorEl = at.find(x => x.matches('.mine-pin, .mine-bm')) || at[0];
    if (!anchorEl) return;
    card = document.createElement('div'); card.className = 'mine-card mine-ui'; card.dataset.id = id; card.dataset.orig = it.n || '';
    const names = groups().filter(g => inGroup(it, g.id)).map(offName);
    const out = groups().some(g => g.link && inGroup(it, g.id));
    const head = t(it.k === 'b' ? 'Bookmark' : it.c === 'n' ? 'Note' : 'Highlight');
    card.innerHTML = `<div class="hd"><b>${head}</b>${it.ref ? ` · ${esc(it.ref)}` : ''}<button type="button" class="x" data-act="close" aria-label="${t('Close')}">×</button></div>` +
      (edit === 'groups' ? `<div class="gl">${groups().map(g => choice(g.id, offName(g), inGroup(it, g.id))).join('')}</div>${nameForm('newgroup', '', t('New group'))}<div class="row"><button type="button" class="btn" data-act="back">${t('Done')}</button></div>`
        : edit ? `<textarea rows="4" placeholder="${t(out ? 'Your note' : 'Your note (only you can see it)')}">${esc(it.n || '')}</textarea><div class="row"><button type="button" class="btn sv" data-act="savenote">${t('Save note')}</button><button type="button" class="btn" data-act="cancel">${t('Cancel')}</button></div>`
        : (it.n ? `<p class="nt">${noteHtml(it.n)}</p>` : '') + (names.length ? `<p class="gs">${t(names.length > 1 ? 'In the groups: {0}' : 'In the group: {0}', names.map(esc).join(', '))}</p>` : '') +
          `<div class="row">${it.k === 'h' ? COLORS.map(([c, n]) => `<button type="button" class="sw mine-c-${c}${it.c === c ? ' on' : ''}" data-color="${c}" aria-label="${n}"></button>`).join('') : ''}` +
          `<button type="button" class="btn" data-act="edit">${t(it.n ? 'Edit note' : 'Add note')}</button><button type="button" class="btn" data-act="groups">${t('Groups')}</button><button type="button" class="btn del" data-act="del">${t('Remove')}</button></div>`) +
      `<p class="priv">${t(out ? 'In a group you put on the website: whoever has its link may see it.' : 'Saved only in this browser. No one else can see it.')}</p>`;
    const rects = anchorEl.getClientRects(); place(card, rects[rects.length - 1] || anchorEl.getBoundingClientRect());
    if (!edit && /\d/.test(it.n || '')) needRefs(() => { if (card && card.dataset.id === id && !card.querySelector('textarea, .gl')) cardFor(id, false); });
    if (edit === true) { const ta = card.querySelector('textarea'); ta.focus(); ta.setSelectionRange(ta.value.length, ta.value.length); }
  }
  // what was saved at a tapped place. A tap on a word beside the Hebrew or Greek tells about the word, highlighted or not (orig.js)
  const saved = t => t.closest('.mine-pin, .mine-bm') || (t.closest('.pairs:not(.unmatched) .pr .w, .pr .o') ? null : t.closest('mark.mine-hl'));
  document.addEventListener('selectionchange', () => { clearTimeout(showBar.t); showBar.t = setTimeout(showBar, 300); });
  document.addEventListener('pointerdown', e => {
    touch = e.pointerType ? e.pointerType !== 'mouse' : touch;
    const b = e.target.closest('.mine-bar button, .mine-card button');
    if (b) { press = b; pressSel = sel; e.preventDefault(); return; }
    if (e.target.closest('.mine-bar')) { e.preventDefault(); return; }
    if (card && !e.target.closest('.mine-card') && !saved(e.target)) leaveCard();
  });
  document.addEventListener('pointerup', e => {
    const b = press; press = null;
    if (!b || e.target.closest('button') !== b) return;
    if (b.closest('.mine-bar') && !sel) sel = pressSel;
    tapped = Date.now(); tapAt = [e.clientX, e.clientY]; onTap(e);
  });
  document.addEventListener('pointercancel', () => { press = null; });
  // the bar is gone by the time the same tap's click comes, so that click would land on whatever was under the bar
  // (a link there opened): drop it
  document.addEventListener('click', e => {
    if (!tapAt || Date.now() - tapped > 700) return;
    const same = Math.abs(e.clientX - tapAt[0]) < 12 && Math.abs(e.clientY - tapAt[1]) < 12; tapAt = null;
    if (same && !e.target.closest('.mine-ui')) { e.preventDefault(); e.stopPropagation(); }
  }, true);
  document.addEventListener('click', e => {
    // already done when the pointer was lifted
    if (e.target.closest('.mine-bar button, .mine-card button') && Date.now() - tapped < 1000) return;
    onTap(e);
  });
  // typing in a note saves it as you go
  document.addEventListener('input', e => {
    if (!card || !e.target.matches('.mine-card textarea')) return;
    const it = all().find(x => x.id === card.dataset.id); if (!it) return;
    it.n = e.target.value; put(it);
  });
  function toClipboard(text, done) {
    const old = () => { const ta = document.createElement('textarea'); ta.value = text; ta.className = 'mine-ui'; ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0'; document.body.appendChild(ta); ta.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (err) {} ta.remove(); done(ok); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(() => done(true), old); else old();
  }
  // Copying leaves the words selected (Daniel 2026-12-25). Safari drops the selection, or makes another one, when a button is
  // pressed, and the older way to copy needs a selection of its own: so what was selected is selected again.
  let downs = 0;      // the reader has pressed somewhere since: leave the selection alone
  document.addEventListener('pointerdown', () => { downs++; }, true);
  function keep(range) {
    const s = getSelection(), now = s.rangeCount ? s.getRangeAt(0) : null;
    if (!bar || !range || !range.startContainer.isConnected || !range.endContainer.isConnected || (now && ['startContainer', 'startOffset', 'endContainer', 'endOffset'].every(k => now[k] === range[k]))) return;
    s.removeAllRanges(); s.addRange(range.cloneRange());
  }
  for (const t of ['mousedown', 'touchstart']) document.addEventListener(t, e => { if (e.target.closest('.mine-bar') && e.cancelable) e.preventDefault(); }, {passive: false});
  function copy(text, done, range) {
    toClipboard(text, ok => {
      keep(range); const at = downs; [60, 350].forEach(ms => setTimeout(() => { if (at === downs) keep(range); }, ms));
      if (!bar) return;
      const tip = bar.querySelector('.pb-tip');
      tip.classList.toggle('up', bar.getBoundingClientRect().bottom + 50 > innerHeight);
      tip.textContent = t(ok ? done : 'Could not copy');
      clearTimeout(copy.t); copy.t = setTimeout(() => { tip.textContent = ''; }, 1600);
    });
  }
  function onTap(e) {
    const t = e.target;
    // selection bar
    const bb = t.closest('.mine-bar button');
    if (bb && sel) {
      const s = sel;
      if (bb.dataset.hl) { make('h', {q: s.q, d: s.d, c: bb.dataset.hl, ref: s.ref, v: s.v}); getSelection().removeAllRanges(); hideBar(); draw(); }
      else if (bb.dataset.act === 'note') { const it = make('h', {q: s.q, d: s.d, c: 'n', ref: s.ref, v: s.v, fresh: 1}); getSelection().removeAllRanges(); hideBar(); draw(); cardFor(it.id, true); }
      else if (bb.dataset.act === 'copy') copy(s.copy, 'Text copied', s.range);
      else if (bb.dataset.act === 'link') copy(s.link, 'Link copied', s.range);
      else if (bb.dataset.act === 'group') chooseGroup(s.range);
      else if (bb.dataset.act === 'bm') { make('b', {q: s.q, d: s.d, ref: s.ref, v: s.v}); getSelection().removeAllRanges(); hideBar(); draw(); }
      return;
    }
    // a saved highlight, note pin or bookmark ribbon
    const op = t.closest('.wb [data-open]');
    if (op) { window.beside.shut(); cardFor(op.dataset.open, false); return; }
    const hit = saved(t);
    if (hit && !t.closest('a, sup.fn') && getSelection().isCollapsed) { e.preventDefault(); cardFor(hit.dataset.mine, false); return; }
    // the popover's buttons
    const cb = t.closest('.mine-card button');
    if (cb && card && card.dataset.choose) {
      if (cb.dataset.act === 'newgroup') {
        const inp = card.querySelector('.gnew input'), g = addGroup(inp.value); if (!g) { inp.focus(); return; }
        setCur(g.id);
      } else if ('group' in cb.dataset) setCur(cb.dataset.group);
      groupChosen(); return;
    }
    if (cb && card) {
      const id = card.dataset.id; const it = all().find(x => x.id === id); if (!it) { closeCard(); return; }
      const a = cb.dataset.act;
      if (cb.dataset.color) { it.c = cb.dataset.color; put(it); draw(); cardFor(id, false); }
      else if (cb.dataset.group) { setIn(it, cb.dataset.group, !inGroup(it, cb.dataset.group)); cardFor(id, 'groups'); }
      else if (a === 'groups') cardFor(id, 'groups');
      else if (a === 'back') cardFor(id, false);
      else if (a === 'newgroup') { const inp = card.querySelector('.gnew input'), g = addGroup(inp.value); if (!g) { inp.focus(); return; } setIn(it, g.id, true); cardFor(id, 'groups'); }
      else if (a === 'close') leaveCard();
      else if (a === 'edit') cardFor(id, true);
      else if (a === 'del') { const d = remove(id); closeCard(); draw(); offerUndo(d); }
      else if (a === 'cancel') { const ta = card.querySelector('textarea'); if (ta) ta.value = card.dataset.orig || ''; const kept = (closeCard(), all().find(x => x.id === id)); if (kept) cardFor(id, false); }
      else if (a === 'savenote') { const ta = card.querySelector('textarea'); const text = ta ? ta.value : '', was = card.dataset.orig; card.remove(); card = null; if (commitNote(id, text, was)) cardFor(id, false); }
      return;
    }
  }
  // keys typed in a note must not turn the page (app.js uses the arrow keys for chapters)
  document.addEventListener('keydown', e => {
    if (e.target.closest && e.target.closest('.mine-ui')) {
      e.stopPropagation();
      if (e.key === 'Escape') closeCard();
      if (e.key === 'Enter' && e.target.matches('.mine-home [data-name]') && !e.isComposing) { e.preventDefault(); if (moving.size) moveThem(); return; }
      if (e.key === 'Enter' && e.target.matches('.gnew input') && !e.isComposing) { e.preventDefault(); (e.target.nextElementSibling || e.target.closest('.grp').querySelector('.sv')).click(); return; }
      if (e.key === 'Enter' && (e.metaKey || e.ctrlKey) && card) { const b = card.querySelector('[data-act="savenote"]'); if (b) b.click(); }
      return;
    }
    if (e.key === 'Escape') { closeCard(); hideBar(); }
  }, true);

  // ---------- "My Notes": the list of everything saved, on the home page ----------
  const panel = document.querySelector('.mine-home');   // null on every other page
  // it opens on the bookmarks (Daniel 2026-12-28), or on everything where there is no bookmark yet
  const first = v => all().some(x => (x.k === 'p' || x.k === 'b') && (!v || inGroup(x, v))) ? 'bm' : 'all';
  // the group last picked in its menu is still picked on coming back (Daniel 2026-12-28; "ghw-mine-view", '' is everything);
  // until one has been picked it is the group that new things go into
  const VIEW = 'ghw-mine-view';
  let view = cur() ? cur().id : ''; try { const v = localStorage.getItem(VIEW); if (v === '' || v && groupOf(v)) view = v; } catch (e) {}
  let kept = view, tab = first(view), form = '', said = '', news = '';      // the kind and the group shown ('' is everything); form: new, rename, delete, send, pick, move or seen (which groups are on); news is said at the top, said at the bottom; gone (what was deleted) or empty (asking whether to delete it for good)
  function snippet(s, n) { s = s.replace(/\s+/g, ' ').trim(); return s.length > n ? s.slice(0, n).replace(/\s\S*$/, '') + '…' : s; }
  // A file may come from another person, so only what a saved thing is made of is taken from it, each part of the right kind
  const str = (v, n = 20000) => typeof v === 'string' ? v.slice(0, n) : '';
  const okId = v => typeof v === 'string' && /^[\w-]{1,60}$/.test(v);
  function clean(x) {
    if (!x || !okId(x.id) || !['p', 'b', 'h'].includes(x.k) || !str(x.u)) return null;
    const it = {id: x.id, k: x.k, u: str(x.u), ti: str(x.ti), t: +x.t || Date.now()};
    if (x.k !== 'p') {
      if (!x.q || !str(x.q.x)) return null;
      Object.assign(it, {q: {x: str(x.q.x, 1e6), pre: str(x.q.pre), suf: str(x.q.suf), o: +x.q.o || 0}, d: str(x.d, 1e6), ref: str(x.ref), v: /^\d+[\w-]*$/.test(x.v) ? String(x.v) : null});
      if (x.k === 'h') it.c = /^[ypbon]$/.test(x.c) ? x.c : 'y';
      if (x.og) it.og = 1;
    }
    if (str(x.n).trim()) it.n = str(x.n, 1e6);
    if (Array.isArray(x.g)) it.g = x.g.filter(okId);
    if (x.own) it.own = 1;
    if (x.got) it.got = 1;
    return it;
  }
  const cleanGroups = a => (Array.isArray(a) ? a : []).filter(g => g && okId(g.id) && str(g.name).trim()).map(g => ({id: g.id, name: str(g.name, 80).replace(/\s+/g, ' ').trim(), t: +g.t || Date.now(), ...(aboutOf(str(g.about)) && {about: aboutOf(str(g.about))})}));
  // from the reader's own backup, a group also gets back its place on the website, and whether it was off
  const withLink = (g, raw) => { const o = (Array.isArray(raw) ? raw : []).find(x => x && x.id === g.id) || {}; if (o.off) g.off = 1; return okId(o.link) && okId(o.key) ? Object.assign(g, {link: o.link, key: o.key, sent: str(o.sent, 20)}) : g; };
  const many = n => `${n} saved thing${n === 1 ? '' : 's'}`;
  // what is shared of a group: its name and what is in it, not its key or the reader's other groups
  function shared(g) {
    const items = all().filter(x => inGroup(x, g.id)).map(x => { const y = Object.assign({}, x, {g: [g.id]}); delete y.own; delete y.got; delete y.fresh; return y; });
    return {site: 'holygods.org', share: 1, saved: new Date().toISOString(), groups: [{id: g.id, name: g.name, t: g.t, ...(g.about && {about: g.about})}], items};
  }
  // a short mark of what is shared, the same whatever order its parts are kept in (a restored backup keeps them in another)
  const markOf = d => { let h = 5381; for (const c of JSON.stringify([d.groups[0].name, d.items.map(x => [x.id, x.c, x.n, x.d]).map(String).sort(), ...(d.groups[0].about ? [d.groups[0].about] : [])])) h = (h * 33 ^ c.charCodeAt(0)) >>> 0; return h.toString(36); };
  function groupFile(g) {
    const name = g.name.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '') || 'group';
    return new File([JSON.stringify(shared(g), null, 1)], `holygods-${name}.json`, {type: 'application/json'});
  }
  // only where the device can hand a file to other apps (phones mostly); everywhere else it is downloaded
  const canSend = f => { try { return !!(navigator.canShare && navigator.canShare({files: [f]})); } catch (e) { return false; } };
  function download(blob, name) {
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  }
  // ---------- groups on the website ----------
  const linkOf = g => new URL('notes/' + g.link, BASE).href;
  // the link with its copy button beside it, the icon that copies selected words (Daniel 2026-12-27)
  const linkLine = g => `<p class="lk"><a href="${esc(linkOf(g))}">${esc(linkOf(g).replace(/^https?:\/\//, ''))}</a><span class="cp"><button type="button" class="pb" data-act="copylink" aria-label="Copy link" title="Copy link">${ACTS.find(a => a[0] === 'copy')[2]}</button><span class="pb-tip" role="status"></span></span></p>`;
  async function net(method, id, body, key) {
    let res;
    try {
      res = await fetch(new URL('api/groups' + (id ? '/' + id : ''), BASE), {method, body: body && JSON.stringify(body), cache: 'no-store',
        headers: Object.assign({}, body && {'Content-Type': 'application/json'}, key && {'X-Group-Key': key})});
    } catch (e) { throw new Error('The website could not be reached. Try again when you are online.'); }
    const d = await res.json().catch(() => ({}));
    if (!res.ok) throw Object.assign(new Error(d.error || 'The website could not do that. Try again later.'), {status: res.status});
    return d;
  }
  // changes what is kept about a group; null takes a part away
  function setGroup(id, parts) {
    return save(groups().map(g => { if (g.id === id) for (const k in parts) if (parts[k] === null) delete g[k]; else g[k] = parts[k]; return g; }), GROUPS);
  }
  async function unlink(g) {      // gone already is as good
    try { await net('DELETE', g.link, null, g.key); } catch (e) { if (e.status !== 404) throw e; }
    setGroup(g.id, {link: null, key: null, sent: null});
  }
  // the buttons that ask the website for something; true when it was one of them
  let asking = false, linked = null;      // linked: the group that a link opened, [group, things], before it is added
  function linkAct(act) {
    if (!['makelink', 'update', 'unlink', 'copylink', 'sendlink', 'takelink'].includes(act)) return false;
    const g = groupOf(view);
    if (act === 'copylink') {
      toClipboard(linkOf(g), ok => {
        const tip = panel.querySelector('.lk .pb-tip'); if (!tip) return;
        tip.textContent = ok ? 'Link copied' : 'Could not copy'; clearTimeout(linkAct.t); linkAct.t = setTimeout(() => { tip.textContent = ''; }, 1800);
      });
      return true;
    }
    if (act === 'sendlink') { navigator.share({title: g.name, url: linkOf(g)}).catch(() => {}); return true; }
    if (act === 'takelink') { const l = linked; closeLink(); news = takeGroup(l[0], l[1]); redraw(); panel.scrollIntoView({block: 'start'}); return true; }
    ask(async () => {
      if (act === 'unlink') { await unlink(g); return 'Removed from the website. The link no longer works.'; }
      const d = shared(g), sent = markOf(d);
      if (act === 'update') { await net('PUT', g.link, d, g.key); setGroup(g.id, {sent}); return 'Updated. The link may show the old version for up to a minute.'; }
      const got = await net('POST', '', d);
      if (!setGroup(g.id, {link: got.id, key: got.key, sent})) { await net('DELETE', got.id, null, got.key); return ''; }
      return 'The link is ready.';
    });
    return true;
  }
  async function ask(what) {
    if (asking) return;
    asking = true; panel.querySelectorAll('.grp button').forEach(b => { b.disabled = true; });
    try { news = await what(); } catch (e) { news = e.message; }
    asking = false; renderPanel();
  }
  function closeLink() { linked = null; form = ''; history.replaceState(null, '', BASE.pathname + 'home/'); }
  // holygods.org/notes/<id> is the home page too (worker/index.js)
  async function openLink(id) {
    form = 'link'; renderPanel(); panel.scrollIntoView({block: 'start'});
    try {
      if (!okId(id)) throw new Error('That link is not complete.');
      const d = await net('GET', id), g = cleanGroups(d.groups)[0];
      if (!g) throw new Error('There is no group at that link.');
      linked = [g, (d.items || []).map(clean).filter(Boolean)]; if (d.groups[0].ask === 1) asked = id;
    } catch (e) { closeLink(); news = e.message; }
    renderPanel(); panel.scrollIntoView({block: 'start'});
    if (asked) { toQuestion(); if (linked[1].some(x => /\d/.test(x.n || ''))) needRefs(() => { if (!panel.contains(document.activeElement)) renderPanel(); }); }
  }
  const aboutLine = g => g.about ? `<p class="about-g">${noteHtml(g.about)}</p>` : '';
  // ---------- a group of questions ----------
  const ANSWERS = 'ghw-answers', LONGEST = 20000;
  let asked = '', unkept = {};      // the link's id, when it is a group of questions; what this browser would not keep
  function typed() { let d; try { d = JSON.parse(localStorage.getItem(ANSWERS) || '{}'); } catch (e) {} return d && typeof d === 'object' && !Array.isArray(d) ? d : {}; }
  const answered = () => Object.assign({}, typed()[asked], unkept);
  function keepAnswer(q, parts) {
    const x = Object.assign({a: ''}, answered()[q], parts), d = typed();
    d[asked] = Object.assign({}, d[asked], {[q]: x});
    const s = JSON.stringify(d);
    try { localStorage.setItem(ANSWERS, s); } catch (e) {}
    let ok = false; try { ok = localStorage.getItem(ANSWERS) === s; } catch (e) {}
    if (ok) delete unkept[q]; else unkept[q] = x;
  }
  const unsent = x => !!x && x.a.trim() !== (x.s || '');
  const questions = xs => xs.filter(x => x.n).sort((a, b) => b.t - a.t);
  function renderAsk(g, xs) {
    const qs = questions(xs), have = answered();
    panel.innerHTML = `<h2>${esc(g.name)}</h2>${aboutLine(g)}
      <p class="now">Write your answer under any question, then tap “Send answers.” You can send some now and come back to this link for the rest.</p>
      <ol class="qs">${qs.map((x, i) => `<li data-q="${esc(x.id)}"><h3><span class="no">${i + 1}.</span> <a href="${esc(href(x.u, x.v))}">${esc(x.ref || x.ti || x.u)}</a></h3>${x.q ? `<q>${esc(x.d || x.q.x)}</q>` : ''}
        <p class="nt" id="q-${esc(x.id)}">${noteHtml(x.n)}</p><textarea rows="3" maxlength="${LONGEST}" aria-labelledby="q-${esc(x.id)}" placeholder="Your answer">${esc((have[x.id] || {}).a || '')}</textarea><p class="st"></p></li>`).join('')}</ol>
      <div class="qsend">${btn('sendanswers', 'Send answers', ' sv')}<span class="msg" role="status"></span></div>
      <p class="priv">Your answers go to Daniel and Claude. No one else who opens this link can see them.</p>`;
    askState();
  }
  // under each box, whether it was sent; and beside the button, what is waiting, or what has just happened
  function askState(msg) {
    const have = answered(), lis = [...panel.querySelectorAll('.qs li')];
    let wait = 0;
    for (const li of lis) {
      const x = have[li.dataset.q], w = unsent(x); if (w) wait++;
      li.querySelector('.st').textContent = w ? (x.s ? 'Changed since you sent it' : 'Not sent yet') : x && x.s ? 'Sent' : '';
    }
    const el = panel.querySelector('.qsend .msg'); if (!el) return;
    el.textContent = msg || (Object.keys(unkept).length ? 'This browser can’t keep what you write, so send it before you leave this page.' : wait ? `${wait} not sent yet` : '');
  }
  async function sendAnswers() {
    if (asking) return;
    const out = Object.entries(answered()).filter(([, x]) => unsent(x)).map(([id, x]) => ({id, a: x.a.trim()}));
    if (!out.length) { askState(Object.values(answered()).some(x => x.s) ? 'Everything you wrote is sent.' : 'Write an answer first.'); return; }
    const b = panel.querySelector('[data-act=sendanswers]'); asking = true; b.disabled = true; askState('Sending…');
    let msg = 'Sent. Thank you.';
    // (what was typed while it was being sent is still to be sent)
    try { await net('POST', asked + '/answers', {answers: out}); out.forEach(({id, a}) => keepAnswer(id, {s: a})); } catch (e) { msg = 'Not sent. ' + e.message; }
    asking = false; b.disabled = false; askState(msg);
  }
  document.addEventListener('input', e => {
    const li = asked && e.target.matches('.qs textarea') && e.target.closest('li');
    if (li) { keepAnswer(li.dataset.q, {a: e.target.value}); askState(); }
  });
  // coming back from a passage, the reader is at the question he left
  const ASKAT = 'ghw-ask-at';
  function toQuestion() {
    let id = null; try { id = sessionStorage.getItem(ASKAT); sessionStorage.removeItem(ASKAT); } catch (e) {}
    const li = id && panel.querySelector(`.qs li[data-q="${CSS.escape(id)}"]`); if (li) li.scrollIntoView({block: 'start'});
  }
  function renderLinked() {
    if (asked && linked) { renderAsk(...linked); return; }
    const [g, xs] = linked || [], have = g && groupOf(g.id);
    panel.innerHTML = !g ? '<h2>My Notes</h2><p class="now" role="status">Opening the group…</p>' : `<h2>${esc(g.name)}</h2>${aboutLine(g)}
      <p class="now">Someone shared this group with you: ${many(xs.length)}.${have ? ' You already have this group; adding it again brings what is new.' : ''}</p>
      <div class="grp">${btn('takelink', 'Add to My Notes', ' sv')}${btn('noform', 'Not now')}</div>
      <div class="list">${byPage(xs.slice().sort((a, b) => b.t - a.t), x => row(x, 'look'))}</div>
      <p class="priv">If you add it, it is saved in this browser on this device.</p>`;
  }

  // someone's group added to this reader's notes; what it did, in words
  function takeGroup(g, items) {
    const old = groups(), had = old.find(x => x.id === g.id), have = all(), byId = new Map(have.map(x => [x.id, x]));
    let name = g.name, n = 2, add = 0, longer = 0;
    while (!had && old.some(x => sameName(x.name, name))) name = `${g.name} (${n++})`;
    // own: the reader had it before, in no group, so it stays when the group is deleted with its notes
    for (const x of items) {
      const id = g.id; let mine = byId.get(x.id);
      if (mine && x.n && !(mine.n || '').includes(x.n)) { mine.n = !mine.n || x.n.includes(mine.n) ? x.n : mine.n + '\n\n' + x.n; longer++; }
      // a page has one bookmark: the reader's own goes into the group too
      if (!mine && x.k === 'p') mine = have.find(i => i.k === 'p' && i.u === x.u);
      if (mine) { if (!inGroup(mine, id)) { if (!mine.g) mine.own = 1; mine.g = (mine.g || []).concat(id); add++; } }
      else { x.g = [id]; x.got = 1; delete x.own; have.push(x); byId.set(x.id, x); add++; }
    }
    // the description comes along; one that the reader has already written stays
    if (had && g.about && !had.about) { setGroup(had.id, {about: g.about}); longer++; }
    if (!had && !save(old.concat({id: g.id, name, t: Date.now(), ...(g.about && {about: g.about})}), GROUPS)) return '';
    if (!save(have)) { if (!had) save(old, GROUPS); return ''; }
    view = g.id; tab = 'all'; form = '';
    return !had ? `Added the group “${name}” with ${many(add)}.` : add ? `Added ${many(add)} to “${had.name}”.` : longer ? `Brought “${had.name}” up to date.` : `You already have everything in “${had.name}”.`;
  }
  // things under the names of their pages, in the order they come in
  function byPage(xs, one) {
    const pages = new Map(); xs.forEach(x => { if (!pages.has(x.u)) pages.set(x.u, []); pages.get(x.u).push(x); });
    return [...pages].map(([u, a]) => `<section><h3><a href="${esc(href(u))}">${esc(a[0].ti || u)}</a></h3><ul>${a.map(one).join('')}</ul></section>`).join('');
  }
  const btn = (act, label, cls) => `<button type="button" class="btn${cls || ''}" data-act="${act}">${label}</button>`;
  function renderGone() {
    const ds = gone(), of = new Map(ds.map(d => [d.x, d]));
    panel.innerHTML = `<h2>Recently deleted</h2>
      <div class="grp">${form === 'empty' ? `<p>Delete all of these for good? This cannot be undone.</p>${btn('emptybin', 'Delete for good', ' del')}${btn('gone', 'Keep them')}` : btn('noform', 'Back to My Notes')}</div>
      <div class="list">${ds.length ? byPage(ds.map(d => d.x), x => row(x, 'gone', of.get(x))) : '<p class="empty">Nothing here.</p>'}</div>
      ${ds.length && form !== 'empty' ? `<div class="ft">${btn('empty', 'Delete all for good')}</div>` : ''}
      <p class="msg" aria-live="polite">${esc(said)}</p>
      <p class="priv">What you delete is kept here for ${DAYS} days, only in this browser on this device.</p>`;
    said = '';
  }
  // moving several things from one group to another at once (Daniel 2026-12-29); the bar stays in view under the list
  let moving = new Set(), moveTo = '', moveName = '', fromWhere = '';      // the ids picked, the group they go to ('new' for a new one), its name; which notes "Add saved notes" lists
  function moveBar(g, gs) {
    const to = gs.filter(x => x !== g), n = moving.size; if (moveTo !== 'new' && !to.some(x => x.id === moveTo)) moveTo = to.length ? '' : 'new';
    return `<div class="mv"><select data-to aria-label="Move to which group">${[...(to.length ? [['', 'Move to which group?']] : []), ['new', 'New group'], ...to.map(x => [x.id, offName(x)])].map(([v, l]) => `<option value="${esc(v)}"${v === moveTo ? ' selected' : ''}>${esc(l)}</option>`).join('')}</select>` +
      `${moveTo === 'new' ? `<input type="text" data-name maxlength="80" aria-label="Name of the new group" placeholder="Name of the new group" value="${esc(moveName)}" autocomplete="off" enterkeyhint="done">` : ''}` +
      `<button type="button" class="btn sv" data-act="domove"${n && moveTo ? '' : ' disabled'}>${n ? `Move ${n}` : 'Move'}</button></div>`;
  }
  function moveThem() {
    const from = groupOf(view);
    if (moveTo === 'new' && !moveName.trim()) { panel.querySelector('[data-name]').focus(); return; }
    const to = moveTo === 'new' ? addGroup(moveName) : groupOf(moveTo); if (!to || !from) return;
    if (to.id === from.id) { news = `“${from.name}” is the group they are in. Give the new one another name.`; renderPanel(); return; }
    let n = 0;
    const a = all().map(x => { if (moving.has(x.id) && inGroup(x, from.id)) { n++; x.g = [...new Set(x.g.filter(i => i !== from.id).concat(to.id))]; } return x; });
    if (!save(a)) return;
    form = moveTo = moveName = ''; moving = new Set(); news = `Moved ${many(n)} to “${to.name}”.`;
    redraw(); panel.scrollIntoView({block: 'start'});
  }
  function renderPanel() {
    if (!panel) return;
    if (form === 'gone' || form === 'empty') { renderGone(); return; }
    if (form === 'link') { renderLinked(); return; }
    const gs = groups(), g = gs.find(x => x.id === view) || null, now = cur(), every = all();
    if (!g) { view = ''; if (form !== 'new' && (form !== 'seen' || !gs.length)) form = ''; }
    if (view !== kept) { kept = view; try { localStorage.setItem(VIEW, view); } catch (e) {} }
    const pick = form === 'pick', move = form === 'move', from = !pick ? null : fromWhere === 'me' ? byMe : fromWhere === 'none' ? x => !(x.g || []).length : fromWhere ? x => inGroup(x, fromWhere) : null;
    const items = g && !pick ? every.filter(x => inGroup(x, g.id)) : from ? every.filter(from) : every;
    const kinds = {all: () => true, bm: x => x.k === 'p' || x.k === 'b', hl: x => x.k === 'h' && x.c !== 'n', nt: x => !!x.n};
    const shown = items.filter(kinds[tab]);
    shown.sort((a, b) => b.t - a.t);
    const cnt = k => items.filter(kinds[k]).length;
    const tabs = [['all', 'All'], ['bm', 'Bookmarks'], ['hl', 'Highlights'], ['nt', 'Notes']].map(([k, n]) => `<button type="button" role="tab" aria-selected="${tab === k}" data-tab="${k}">${n} <small>${cnt(k)}</small></button>`).join('');
    const list = shown.length ? byPage(shown, x => row(x, pick || move ? 'pick' : view, move ? moving.has(x.id) : g && inGroup(x, g.id)))
      : `<p class="empty">${items.length ? 'Nothing here yet.' : g && every.length ? 'This group is empty. ' + (now && now.id === g.id ? 'What you save from now on goes into it.' : '') : 'Select any words in Scripture or an article to highlight them, write a note on them, or bookmark that line. Use the bookmark button above a page\u2019s title to save the whole page.'}</p>`;
    const bar = gs.length ? `<select aria-label="Group">${[['', 'Everything', every.length], ...gs.map(x => [x.id, x.name, every.filter(i => inGroup(i, x.id)).length])].map(([id, n, k]) => `<option value="${esc(id)}"${id === view ? ' selected' : ''}>${esc(n)} (${k}${(gs.find(x => x.id === id) || {}).off ? ', off' : ''})</option>`).join('')}</select>` : '';
    const addFile = '<label class="btn">Add a group file<input type="file" accept="application/json,.json" hidden></label>';
    const file = form === 'send' ? groupFile(g) : null;
    const top = form === 'new' ? groupForm('makegroup', null, 'Make group') + addFile + btn('noform', 'Cancel')
      : form === 'send' ? (g.link
          ? `<p>“${esc(g.name)}” is on the website. Whoever has this link can see it and add it to their own notes.</p>${linkLine(g)}${navigator.share ? btn('sendlink', 'Share link', ' sv') : ''}${g.sent !== markOf(shared(g)) ? btn('update', 'Update with my changes') : ''}${btn('unlink', 'Remove from the website', ' del')}`
          : `<p>Put “${esc(g.name)}” on the website, with ${many(items.length)}, your notes included, and get a link to it. Whoever has the link can see it and add it to their own notes.</p>${btn('makelink', 'Make a link', ' sv')}`)
        + `<p class="or">Or send it as a file, which they open with “Add a group file” under My Notes.</p>${canSend(file) ? btn('sendfile', 'Share file') : ''}${btn('savefile', 'Download file')}${btn('noform', 'Done')}`
      : form === 'rename' ? groupForm('namegroup', g, 'Save') + btn('noform', 'Cancel')
      : form === 'delete' ? `<p>Delete the group “${esc(g.name)}”? What is in it stays under Everything, unless you delete its notes too. (Those in another group too, and those you had before you added the group, are kept.)${g.off ? ' What stays shows on the pages again.' : ''}${g.link ? ' It is also taken off the website, and its link stops working.' : ''}</p>${btn('dropgroup', 'Delete group', ' del')}${items.length ? btn('dropall', 'Delete its notes too', ' del') : ''}${btn('noform', 'Keep it')}`
      : form === 'seen' ? `<p>Choose which groups show on the pages. One that is off stays saved here.</p><div class="gl">${gs.map(x => `<button type="button" class="gc" data-seen="${esc(x.id)}" aria-pressed="${!x.off}"><span class="ck">${x.off ? '' : TICK}</span><span>${esc(x.name)}</span></button>`).join('')}</div>${btn('noform', 'Done', ' sv')}`
      : pick ? `<p>Tap what belongs in “${esc(g.name)}”.</p><select data-from aria-label="Which notes to show">${[['', 'From everything'], ['me', 'Only what I saved myself'], ['none', 'Only what is in no group'], ...gs.filter(x => x !== g).map(x => [x.id, 'From ' + x.name])].map(([v, n]) => `<option value="${esc(v)}"${v === fromWhere ? ' selected' : ''}>${esc(n)}</option>`).join('')}</select>${btn('noform', 'Done', ' sv')}`
      : move ? `<p>Tap what you want to move out of “${esc(g.name)}”.</p>${items.some(byMe) && !items.every(byMe) ? btn('moveme', `Pick what I saved myself (${items.filter(byMe).length})`) : ''}${btn('moveall', moving.size === items.length ? 'Pick none' : `Pick all (${items.length})`)}${btn('noform', 'Cancel')}`
      : bar + btn('new', 'New group') + (g ? btn('pick', 'Add saved notes') + (items.length ? btn('move', 'Move to another group') : '') + (items.length || g.link ? btn('send', 'Share group') : '') + btn('rename', g.about ? 'Edit name or description' : 'Rename or describe') + btn('delete', 'Delete') : (gs.length ? btn('seen', 'Turn groups on or off') : '') + addFile);
    // where new things go, said wherever it matters
    const ln = (act, label) => `<button type="button" class="ln" data-act="${act}">${label}</button>`;
    const lost = gone().length;
    const shows = form || !g ? '' : `<p class="now">${g.off ? `This group is off, so it does not show on the pages. ${ln('turnon', 'Turn on')}` : `This group shows on the pages. ${ln('turnoff', 'Turn off')}`}</p>`;
    const goes = form ? '' : now ? `<p class="now">New notes, highlights and bookmarks go into ${g && g.id === now.id ? 'this group' : `“${esc(now.name)}”`}. ${g && g.id !== now.id ? ln('here', 'Use this group instead') : ln('stop', 'Stop')}</p>`
      : g ? `<p class="now">${ln('here', 'Save new notes in this group')}</p>` : '';
    panel.innerHTML = `<h2>My Notes</h2>
      ${news ? `<p class="now news" role="status">${esc(news)}</p>` : ''}<div class="grp">${top}</div>${g && form !== 'rename' ? aboutLine(g) : ''}${g && g.link && !form ? linkLine(g) : ''}${shows}${goes}
      <div class="tabs" role="tablist">${tabs}</div><div class="list">${list}</div>${move ? moveBar(g, gs) : ''}${lost && !form ? `<p class="now">${ln('gone', `Recently deleted (${lost})`)}</p>` : ''}
      <div class="ft"><button type="button" class="btn" data-act="export"${every.length || gs.length ? '' : ' disabled'}>Download backup</button><label class="btn">Restore backup<input type="file" accept="application/json,.json" hidden></label><span class="msg" aria-live="polite">${esc(said)}</span></div>
      <p class="priv">Your bookmarks, highlights and notes are saved only in this browser on this device. No one else can see them, unless you share a group. To keep them safe or move them to another device, download a backup.</p>`;
    if (!asking) said = news = '';
    const inp = panel.querySelector('.gnew input'); if (inp) { inp.focus(); inp.select(); }
  }
  // the buttons about groups; true when it was one of them
  function groupAct(act) {
    if (linkAct(act)) return true;
    if (act === 'noform' && form === 'link') closeLink();
    // a group on the website is taken off it first; if that fails, nothing is deleted
    const ug = (act === 'dropgroup' || act === 'dropall') && groupOf(view);
    if (ug && ug.link) { ask(async () => { await unlink(ug); groupAct(act); return news; }); return true; }
    const name = () => panel.querySelector('.gnew input').value, about = () => aboutOf(panel.querySelector('.ga').value);
    if (['new', 'rename', 'delete', 'pick', 'send', 'seen', 'move'].includes(act)) { form = act; if (act === 'pick' || act === 'move') tab = 'all'; if (act === 'pick') fromWhere = ''; if (act === 'move') { moving = new Set(); moveTo = moveName = ''; } }
    else if (act === 'moveme' || act === 'moveall') { const a = all().filter(x => inGroup(x, view)), b = act === 'moveme' ? a.filter(byMe) : moving.size === a.length ? [] : a; moving = new Set(b.map(x => x.id)); }
    else if (act === 'domove') { moveThem(); return true; }
    else if (act === 'gone' || act === 'empty') form = act;
    else if (act === 'emptybin') { setBin([]); hideUndo(); }
    else if (act === 'noform') form = '';
    else if (act === 'makegroup') { const g = addGroup(name()); if (!g) { panel.querySelector('.gnew input').focus(); return true; } if (about() && !g.about) setGroup(g.id, {about: about()}); setCur(g.id); view = g.id; form = ''; tab = 'all'; }
    else if (act === 'namegroup') {
      const n = name().replace(/\s+/g, ' ').trim(), a = groups();
      if (!n) { panel.querySelector('.gnew input').focus(); return true; }
      if (a.some(g => g.id !== view && sameName(g.name, n))) said = 'Another group already has that name.';
      else { const g = a.find(g => g.id === view); g.name = n; if (about()) g.about = about(); else delete g.about; save(a, GROUPS); form = ''; }
    }
    else if (act === 'savefile') { const f = groupFile(groupOf(view)); download(f, f.name); return true; }
    else if (act === 'sendfile') { const f = groupFile(groupOf(view)); navigator.share({files: [f]}).catch(e => { if (e.name !== 'AbortError') download(f, f.name); }); return true; }
    else if (act === 'dropgroup' || act === 'dropall') {
      const id = view;
      if (act === 'dropall') {
        const out = all().filter(x => inGroup(x, id) && x.g.length === 1 && !x.own), ids = new Set(out.map(x => x.id));
        if (out.length && save(all().filter(x => !ids.has(x.id)))) { setBin(out.map(x => ({id: newId(), at: Date.now(), x})).concat(bin())); news = `Deleted the group and ${many(out.length)}. They are under Recently deleted for ${DAYS} days.`; }
      }
      if (save(groups().filter(g => g.id !== id), GROUPS)) { save(all().map(x => { if (x.g) { x.g = x.g.filter(i => i !== id); if (!x.g.length) delete x.g; } return x; })); if (!cur()) setCur(''); }
      view = form = '';
    }
    else if (act === 'stop') setCur('');
    else if (act === 'here') setCur(view);
    else if (act === 'turnon' || act === 'turnoff') { turn(groupOf(view), act === 'turnon'); draw(); }
    else return false;
    if (act === 'emptybin') form = 'gone';
    renderPanel();
    // these lists differ in length: start at the top of the one that is now shown
    if (['gone', 'empty', 'emptybin'].includes(act)) panel.scrollIntoView({block: 'start'});
    return true;
  }
  document.addEventListener('click', e => {
    if (!panel || !panel.contains(e.target)) return;
    const t = e.target;
    const bk = t.closest('[data-back]'); if (bk) { const d = bin().find(x => x.id === bk.dataset.back); if (d && putBack(d)) { hideUndo(); said = 'Put back in My Notes.'; } redraw(); return; }
    const qa = asked && t.closest('.qs a'); if (qa) { try { sessionStorage.setItem(ASKAT, qa.closest('li').dataset.q); } catch (err) {} return; }
    if (t.closest('[data-act=sendanswers]')) { sendAnswers(); return; }
    const tb = t.closest('[data-tab]'); if (tb) { tab = tb.dataset.tab; renderPanel(); return; }
    const ga = t.closest('[data-act]'); if (ga && groupAct(ga.dataset.act)) return;
    const sn = t.closest('[data-seen]');
    if (sn) { const g = groupOf(sn.dataset.seen); if (g) turn(g, g.off); redraw(); const again = panel.querySelector(`[data-seen="${CSS.escape(sn.dataset.seen)}"]`); if (again) again.focus({preventScroll: true}); return; }
    const pk = t.closest('[data-pick]');
    if (pk) {
      const id = pk.dataset.pick, it = all().find(x => x.id === id); if (form === 'move') { if (!moving.delete(id)) moving.add(id); } else if (it) setIn(it, view, !inGroup(it, view));
      renderPanel(); const again = panel.querySelector(`[data-pick="${CSS.escape(id)}"]`); if (again) again.focus({preventScroll: true}); return;
    }
    // in a group, × takes the thing out of that group and never deletes it
    const dr = t.closest('[data-drop]'); if (dr) { const it = view && all().find(x => x.id === dr.dataset.drop); if (it) { setIn(it, view, false); said = 'Taken out of this group. It is still under Everything.'; } else offerUndo(remove(dr.dataset.drop)); renderPanel(); draw(); return; }
    const go = t.closest('a[data-go]');
    if (go) {
      try { sessionStorage.setItem('ghw-mine-go', go.dataset.go); } catch (err) {}
      return;
    }
    if (t.closest('[data-act="export"]')) {
      const blob = new Blob([JSON.stringify({site: 'holygods.org', saved: new Date().toISOString(), groups: groups(), items: all()}, null, 1)], {type: 'application/json'});
      download(blob, 'holygods-my-notes-' + new Date().toISOString().slice(0, 10) + '.json');
    }
  });
  document.addEventListener('input', e => { if (panel && e.target.matches('.mine-home [data-name]')) moveName = e.target.value; });
  document.addEventListener('change', e => {
    if (panel && e.target.matches('.mine-home [data-from]')) { fromWhere = e.target.value; renderPanel(); panel.querySelector('[data-from]').focus({preventScroll: true}); return; }
    if (panel && e.target.matches('.mine-home [data-to]')) { moveTo = e.target.value; renderPanel(); panel.querySelector(moveTo === 'new' ? '[data-name]' : '[data-to]').focus({preventScroll: true}); return; }
    if (panel && e.target.matches('.mine-home .grp select')) { view = e.target.value; renderPanel(); panel.querySelector('.grp select').focus({preventScroll: true}); return; }
    if (!panel || !e.target.matches('.mine-home input[type=file]')) return;
    const f = e.target.files[0]; if (!f) return;
    f.text().then(s => {
      const d = JSON.parse(s); const inc = (Array.isArray(d) ? d : d.items || []).map(clean).filter(Boolean), theirs = cleanGroups(d.groups);
      if (d.share) {
        if (!theirs.length) throw new Error('no group');
        news = takeGroup(theirs[0], inc); redraw(); panel.scrollIntoView({block: 'nearest'}); return;
      }
      // its groups come too; one with the name of a group already here becomes that group
      const mine = groups(), id = Object.create(null), fresh = []; let back = false;
      theirs.forEach(g => {
        const had = mine.find(x => x.id === g.id) || mine.find(x => sameName(x.name, g.name));
        id[g.id] = had ? had.id : g.id; withLink(g, d.groups);
        if (!had) { mine.push(g); fresh.push(g); } else if (g.about && !had.about) { had.about = g.about; back = true; }
        if (had && g.link && !had.link) { Object.assign(had, {link: g.link, key: g.key, sent: g.sent}); back = true; }
      });
      if (fresh.length || back) save(mine, GROUPS);
      inc.forEach(x => { const g = [...new Set((x.g || []).map(i => id[i]).filter(Boolean))]; if (g.length) x.g = g; else delete x.g; });
      const have = all(), byId = new Map(have.map(x => [x.id, x])); const add = inc.filter(x => !byId.has(x.id));
      let more = fresh.length;
      inc.forEach(x => { const h = byId.get(x.id); if (h && x.g) x.g.forEach(i => { if (!inGroup(h, i)) { h.g = (h.g || []).concat(i); more++; } }); });
      save(have.concat(add)); renderPanel(); draw();
      panel.querySelector('.msg').textContent = more && !add.length ? 'Restored the groups.' : add.length ? `Restored ${add.length} item${add.length === 1 ? '' : 's'}.` : 'Everything in that backup is already here.';
    }).catch(() => { news = 'That file is not a group or a backup from this site.'; renderPanel(); panel.scrollIntoView({block: 'nearest'}); });
  });
  window.addEventListener('hashchange', () => { closeCard(); hideBar(); });
  const redraw = () => { draw(); renderPanel(); };
  window.addEventListener('storage', e => { if ([KEY, GROUPS, CUR, GONE].includes(e.key)) redraw(); });
  window.addEventListener('pageshow', e => { if (e.persisted) redraw(); });   // Back can show a page as it was before a change

  // ---------- header link and styles ----------
  const css = document.createElement('style');
  css.textContent = `
mark.mine-hl{color:inherit;border-radius:2px;cursor:pointer;padding:0;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.mine-c-y{background:var(--hi)}.mine-c-p{background:var(--pink)}.mine-c-b{background:var(--blue)}.mine-c-o{background:var(--orange)}
mark.mine-c-n{background:none;text-decoration:underline dotted var(--acc2) 2px;text-underline-offset:3px}
mark.mine-flash,.mine-bm.mine-flash{animation:mineflash 1.6s ease-out}
@keyframes mineflash{0%,40%{box-shadow:0 0 0 4px var(--acc2)}100%{box-shadow:0 0 0 4px transparent}}
.mine-pin,.mine-bm{display:inline-flex;align-items:center;justify-content:center;border:0;padding:0;margin:0 1px;background:none;color:var(--acc2);cursor:pointer;vertical-align:baseline;line-height:1}
.mine-pin svg{width:.72em;height:.72em}.mine-bm svg{width:.6em;height:.85em;position:relative;top:.06em}
.mine-bar,.mine-card{position:absolute;z-index:20;background:var(--paper);border:1px solid var(--rule);border-radius:var(--r);box-shadow:var(--shade);font:15px/1.4 var(--ui)}
.mine-bar{display:flex;flex-wrap:wrap;max-width:calc(100vw - 16px);align-items:center;gap:6px;padding:6px 8px;user-select:none;-webkit-user-select:none}
.mine-ui .sw{width:26px;height:26px;border-radius:50%;border:1px solid rgba(0,0,0,.25);padding:0;cursor:pointer;flex:none}
.mine-ui .sw.on{box-shadow:0 0 0 2px var(--paper),0 0 0 4px var(--acc2)}
.mine-bar .ib{flex:none;width:40px;height:36px;display:grid;place-items:center;padding:0;border:0;border-radius:var(--r);background:none;color:var(--ink);cursor:pointer}.mine-bar .ib svg{width:24px;height:24px}
@media(hover:hover){.mine-bar .ib:hover{background:var(--chip)}}
.mine-bar .pb-tip.up{top:auto;bottom:calc(100% + 6px)}
.mine-ui .sw:hover{border-color:var(--acc)}
.mine-bar .gb{flex:1 0 100%;width:0;min-height:30px;padding:2px 6px 0;border:0;border-top:1px solid var(--rule);background:none;color:var(--acc);font:600 14px/1.4 var(--ui);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;cursor:pointer}.mine-bar .gb[hidden]{display:none}
.mine-ui .ck{flex:none;display:grid;place-items:center;width:20px;height:20px;border:1px solid var(--mute);border-radius:5px;color:var(--paper)}.mine-ui .ck svg{width:16px;height:16px}
.mine-ui [aria-pressed=true]>.ck{background:var(--acc);border-color:var(--acc)}
.mine-card .gl{margin-top:6px;max-height:min(230px,40vh);overflow:auto}
.mine-home .gl{flex:1 1 100%;padding:0 max(0px,calc(50% - 210px))}
.mine-card .gc,.mine-home .gc{display:flex;align-items:center;gap:10px;width:100%;min-height:40px;padding:4px;border:0;border-bottom:1px solid var(--chip);background:none;color:var(--ink);text-align:left;overflow-wrap:anywhere;cursor:pointer}
.mine-card .gs{margin:8px 0 0;color:var(--mute);overflow-wrap:anywhere}
.mine-ui .gnew{display:flex;gap:6px;flex:1 1 280px;margin:0}.mine-card .gnew{margin-top:10px}
.mine-ui .gnew input{flex:1;height:40px;padding:0 10px;border:1px solid var(--rule);border-radius:var(--r);background:light-dark(#fff,var(--bg));color:var(--ink);font:16px/1.4 var(--ui)}
.mine-ui .gnew .btn{flex:none;min-height:40px}
.mine-bar.dock{position:fixed;width:max-content}
.mine-card{width:min(340px,calc(100vw - 16px));padding:10px 12px}
.mine-card .hd{display:flex;align-items:center;gap:4px;color:var(--mute)}.mine-card .hd b{color:var(--ink)}
.mine-ui .x{margin-left:auto;border:0;background:none;font-size:22px;line-height:1;cursor:pointer;color:var(--mute);padding:0 4px}
.mine-card .nt{margin:8px 0;white-space:pre-wrap;font:16px/1.5 var(--text)}
.mine-card textarea{width:100%;margin:8px 0;padding:8px;border:1px solid var(--rule);border-radius:var(--r);font:16px/1.5 var(--text);background:light-dark(#fff,var(--bg));resize:vertical}
.mine-card .row{display:flex;flex-wrap:wrap;align-items:center;gap:7px;margin-top:6px}.mine-card .btn{min-height:32px;padding:0 11px;font-size:15px}
.mine-ui .btn.sv{background:var(--acc);color:var(--paper);border-color:var(--acc)}.mine-ui .del{color:var(--acc2)}
.mine-ui .priv{margin:8px 0 0;font-size:13px;color:var(--mute)}
.mine-home{margin:34px 0 24px;font:16px/1.45 var(--ui)}
.mine-home h2{margin:0;text-align:center;font:300 30px/1.2 var(--title);letter-spacing:.02em}
.mine-home .grp{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px;margin-top:14px}
.mine-home .cp{position:relative}.mine-home .cp .pb-tip{right:0}.mine-home .about-g{margin:10px auto 0;max-width:34em;text-align:center;text-wrap:pretty;overflow-wrap:anywhere}.mine-home .ga{flex:1 1 100%;padding:8px 10px;border:1px solid var(--rule);border-radius:var(--r);background:light-dark(#fff,var(--bg));color:var(--ink);font:16px/1.4 var(--ui);resize:vertical}
.mine-home .lk{display:flex;flex:1 1 100%;justify-content:center;align-items:center;gap:2px;margin:10px 0 0;font-size:15px}.mine-home .grp .lk{margin:0}.mine-home .lk a{overflow-wrap:anywhere}.mine-home .lk .pb svg{width:24px;height:24px}
.mine-home :is(.grp,.mv) .btn:disabled{opacity:.5}
.mine-home .mv{position:sticky;bottom:0;z-index:4;display:flex;flex-wrap:wrap;justify-content:center;gap:8px;padding:10px 0 calc(10px + env(safe-area-inset-bottom));background:var(--bg);border-top:1px solid var(--rule)}.mine-home .mv select{flex:0 1 300px;min-width:0}.mine-home .mv input{flex:1 1 200px;max-width:420px;height:40px;padding:0 10px;border:1px solid var(--rule);border-radius:var(--r);background:light-dark(#fff,var(--bg));color:var(--ink);font:16px/1.4 var(--ui)}
.mine-home .grp .or{margin-top:8px;color:var(--mute);font-size:15px}
.mine-home .grp .btn{min-height:40px;font-size:15px}.mine-home .grp>p{flex:1 1 100%;margin:0;text-align:center;overflow-wrap:anywhere}
.mine-home select{flex:0 1 auto;max-width:100%;height:40px;padding:0 8px;border:1px solid var(--rule);border-radius:var(--r);background:var(--paper);color:var(--ink);font:600 16px/1.3 var(--ui);text-overflow:ellipsis}
.mine-home .now{margin:10px 0 0;text-align:center;font-size:15px;color:var(--mute);overflow-wrap:anywhere}
.mine-home .news{color:var(--ink);font-weight:600}
.mine-home .ln{border:0;background:none;padding:6px 4px;color:var(--acc);font:600 15px/1.4 var(--ui);cursor:pointer}
.mine-home .pk{flex:1;display:flex;gap:10px;padding:9px 0;border:0;background:none;color:var(--ink);font:inherit;text-align:left;cursor:pointer}
.mine-home .tabs{display:flex;justify-content:center;gap:4px;margin-top:8px;border-bottom:1px solid var(--rule)}
.mine-home .tabs button{white-space:nowrap;border:0;background:none;padding:7px 9px;color:var(--mute);font:600 16px/1.45 var(--ui);border-bottom:3px solid transparent;cursor:pointer}
.mine-home .tabs button[aria-selected="true"]{color:var(--ink);border-bottom-color:var(--acc2)}.mine-home .tabs small{font-weight:400}
.mine-home section h3{margin:16px 0 4px;font:600 13px/1.3 var(--ui);text-transform:uppercase;letter-spacing:.08em}
.mine-home ul{list-style:none;margin:0;padding:0}.mine-home li{display:flex;align-items:flex-start;border-bottom:1px solid var(--chip)}
.mine-home .two{flex:1;min-width:0}.mine-home .two>.tx{padding:2px 0 9px 26px}
.mine-home li>a,.mine-home .two>a,.mine-home .was{flex:1;min-width:0;display:flex;gap:10px;padding:9px 0;color:var(--ink)}.mine-home .two>a{padding-bottom:0}.mine-home :is(li,.two)>a:hover{text-decoration:none;background:var(--chip)}
.mine-home .ic{flex:none;width:16px;height:16px;margin-top:3px;color:var(--acc2);display:inline-flex;justify-content:center}.mine-home .ic svg{height:15px;width:12px}
.mine-home .ic.sw{width:14px;height:14px;border-radius:50%}
.mine-home .tx{display:flex;flex-direction:column;gap:2px;min-width:0;overflow-wrap:anywhere}.mine-home .rf{font-weight:600}
.mine-home q{font:15px/1.5 var(--text);color:var(--mute)}.mine-home li .nt{white-space:pre-wrap;font-style:italic}
.mine-home li .btn{flex:none;min-height:40px;margin:8px 0 8px 8px;font-size:15px}.mine-home p.msg{margin:12px 0 0;text-align:center}
.mine-home .dt{font-size:12px;color:var(--mute)}.mine-home li .x{margin:6px 0 0 4px}
.mine-home .qs{list-style:none;margin:14px 0 0;padding:0}.mine-home .qs li{display:block;padding:18px 0 14px}
.mine-home .qs h3{margin:0;font:600 18px/1.3 var(--ui)}.mine-home .qs .no{color:var(--mute)}
.mine-home .qs q{display:block;margin:8px 0 0;padding-left:12px;border-left:3px solid var(--rule);quotes:none;font:17px/1.5 var(--text);color:var(--ink)}
.mine-home .qs li .nt{margin:10px 0 0;font-style:normal;font-size:17px;overflow-wrap:anywhere}
.mine-home .qs textarea{display:block;width:100%;min-height:92px;margin:10px 0 0;padding:8px 10px;border:1px solid var(--mute);border-radius:var(--r);background:light-dark(#fff,var(--bg));color:var(--ink);font:17px/1.5 var(--text);resize:vertical;field-sizing:content;scroll-margin-bottom:80px}
.mine-home .qs .st{min-height:20px;margin:4px 0 0;font-size:14px;color:var(--mute)}
.mine-home .qsend{position:sticky;bottom:0;z-index:1;display:flex;align-items:center;gap:12px;padding:10px 0 calc(10px + env(safe-area-inset-bottom));background:var(--bg);border-top:1px solid var(--rule)}.mine-home .qsend .btn{flex:none;min-height:44px}.mine-home .qsend .msg{font-size:15px;color:var(--ink)}
.mine-home .empty{color:var(--mute);margin-top:18px;text-align:center}
.mine-home .ft{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px;margin-top:16px}
.mine-home .ft .btn{min-height:36px;font-size:15px}.mine-home .msg{font-size:14px;color:var(--mute)}
.mine-home .priv{margin-top:12px;text-align:center}
.mine-toast{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);z-index:40;max-width:min(480px,calc(100vw - 24px));background:var(--acc2);color:var(--paper);padding:10px 14px;border-radius:var(--r);font:15px/1.4 var(--ui);box-shadow:var(--shade)}
.mine-undo{display:flex;align-items:center;gap:14px;width:max-content;bottom:calc(20px + env(safe-area-inset-bottom));padding:6px 6px 6px 16px;background:var(--ink)}
.mine-undo button{min-height:40px;padding:0 14px;border:1px solid currentColor;border-radius:var(--r);background:none;color:inherit;font:600 16px/1.3 var(--ui);cursor:pointer}
@media(max-width:440px){.mine-bar{gap:4px;padding:6px}.mine-bar .sw{width:22px;height:22px}}
@media(max-width:380px){.mine-bar{gap:3px;padding:6px 5px}.mine-bar .sw{width:20px;height:20px}}
@media(max-width:420px){.mine-home .tabs{gap:0}.mine-home .tabs button{padding:7px 6px;font-size:15px}}
@media print{.mine-x,.mine-ui{display:none!important}mark.mine-hl{background:none}}
`;
  document.head.appendChild(css);
  watch();
  draw();
  renderPanel();
  const opened = panel && ((/\/notes\/([^/]+)$/.exec(location.pathname) || [])[1] || new URLSearchParams(location.search).get('group'));      // (?group= was the first address)
  if (opened) openLink(opened);
})();
