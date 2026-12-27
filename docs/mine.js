// Personal bookmarks, highlights and notes (Daniel 2026-12-20). Everything a reader saves stays in their own
// browser (localStorage "ghw-mine"); nothing is sent anywhere, and no one else can see it.
// - Select words in Scripture or an article: highlight them (four colors), add a note, or bookmark that line. The same
//   bar copies the words ("Copy text") or a link to them.
// - Two of the icons above a page's title (tools/page_buttons.py) bookmark the whole page and copy its address.
// - The home page lists everything saved (.mine-home, Daniel 2026-12-24), with a backup download and
//   restore (Daniel 2026-12-20: no My Notes link in the header).
// Saved places are found again by their words (with the words around them), like share.js's links.
(() => {
  const KEY = 'ghw-mine';
  const t = (s, ...x) => ((window.GHW_T || {})[s] || s).replace(/\{(\d)\}/g, (m, i) => x[i]);      // the phrase in the page's language (docs/es.js)
  const BASE = new URL('.', document.currentScript ? document.currentScript.src : location.href);
  const COLORS = [['y', t('Yellow')], ['p', t('Pink')], ['b', t('Blue')], ['o', t('Orange')]];
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
  const RIBBON = '<svg viewBox="0 0 12 16" aria-hidden="true"><path d="M1.5 1h9v14L6 11.2 1.5 15z" fill="currentColor"/></svg>';
  const PEN = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 14h3l8.5-8.5-3-3L2 11v3zm9.9-12.3 3 3 .8-.8a1 1 0 0 0 0-1.4L14.1.9a1 1 0 0 0-1.4 0l-.8.8z" fill="currentColor"/></svg>';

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
  function save(a) {
    try { localStorage.setItem(KEY, JSON.stringify(a)); if (localStorage.getItem(KEY) !== null) return true; } catch (e) {}
    toast(t('This browser did not let the site save it. Private browsing or a storage setting may be blocking it.')); return false;
  }
  function toast(msg) {
    const t = document.createElement('div'); t.className = 'mine-toast mine-ui'; t.setAttribute('role', 'alert'); t.textContent = msg;
    document.body.appendChild(t); setTimeout(() => t.remove(), 6000);
  }
  function put(it) { const a = all().filter(x => x.id !== it.id); a.push(it); save(a); }
  function drop(id) { save(all().filter(x => x.id !== id)); }
  const newId = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);

  // ---------- which page is this ----------
  // Chapters and books are kept as "#john-3" and "#john", their addresses when the first notes were saved; articles by their path
  // (none on the home page, the book list and the search page, which are lists of links)
  function page() {
    const s = document.querySelector('main [data-page]');
    if (s) return '#' + s.dataset.page;
    let path = decodeURI(location.pathname);
    const bp = decodeURI(BASE.pathname);
    path = path.startsWith(bp) ? path.slice(bp.length) : path.replace(/^\//, '');
    path = path.replace(/index\.html$/, '');
    return path === '404.html' || /^((home|english|search)\/)?$/.test(path) ? null : path;
  }
  const root = () => document.querySelector('main .read');
  const title = () => document.title.replace(/ · (A True Church · )?God's Holy Word$/, '').replace(/^God's Holy Word$/, 'Home');
  // (the Spanish pages are kept as "#spanish/john-3" and are at espanol/juan/3/: tools/spanish.py keeps this line)
  const MOVED = {"spanish/genesis":"espanol/genesis","spanish/john":"espanol/juan"};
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
  // the book list was at books/ until December 24, 2026
  const marked = () => all().find(x => (x.u === 'books/' ? 'english/' : x.u) === key() && x.k === 'p');
  const showMark = () => { if (pbMark) pbMark.setAttribute('aria-pressed', String(!!marked())); };
  if (pbMark) {
    const tip = document.createElement('span'); tip.className = 'pb-tip'; tip.setAttribute('role', 'status'); btns.appendChild(tip);
    let told = 0;
    const tell = t => { tip.textContent = t; clearTimeout(told); told = setTimeout(() => { tip.textContent = ''; }, 1800); };
    // the address without a verse, section or highlight; ' is written %27 so chat apps keep the whole link
    btns.querySelector('.pb-link').addEventListener('click', () => toClipboard(new URL(href(key())).href.replace(/'/g, '%27'), ok => tell(t(ok ? 'Link copied' : 'Could not copy'))));
    pbMark.addEventListener('click', () => {
      const had = marked();
      if (had) drop(had.id); else put({id: newId(), k: 'p', u: key(), ti: title(), t: Date.now()});
      showMark();
      if (!!marked() === !had) tell(t(had ? 'Bookmark removed' : 'Bookmarked'));   // if it could not be saved, save() has said so
    });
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
  function row(x) {
    const icon = x.k === 'p' || x.k === 'b' ? `<span class="ic bm">${RIBBON}</span>` : x.c === 'n' ? `<span class="ic nt">${PEN}</span>` : `<span class="ic sw mine-c-${esc(x.c)}"></span>`;
    const what = x.k === 'p' ? 'Whole page' : esc(x.ref || '');
    return `<li><a href="${esc(href(x.u, x.v))}" data-go="${esc(x.id)}">${icon}<span class="tx">${what ? `<span class="rf">${what}</span>` : ''}${x.q ? `<q>${esc(snippet(x.d || x.q.x, 160))}</q>` : ''}${x.n ? `<span class="nt">${esc(x.n)}</span>` : ''}<span class="dt">${new Date(x.t).toLocaleDateString(undefined, {month: 'short', day: 'numeric', year: 'numeric'})}</span></span></a><button type="button" class="x" data-drop="${esc(x.id)}" aria-label="Remove">×</button></li>`;
  }
  function draw() {
    showMark();
    const r = root(); const u = page();
    if (!r || !u) { draw.n = (draw.n || 0) + 1; return; }
    busy = true; draw.n = (draw.n || 0) + 1;
    clear(r);
    const items = all().filter(x => x.u === u);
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
  // page, so there the bar keeps away from the words: at the bottom of the screen, or under the header when the
  // selection ends down there (Daniel 2026-12-22).
  let touch = matchMedia('(pointer: coarse)').matches;
  function dock() {
    const s = getSelection(); if (!bar || !s.rangeCount || s.isCollapsed) return;
    if (!bar.isConnected) document.body.appendChild(bar);
    bar.classList.add('dock');
    const vv = window.visualViewport || {offsetTop: 0, offsetLeft: 0, width: innerWidth, height: innerHeight};
    const rects = s.getRangeAt(0).getClientRects(); if (!rects.length) return;
    const h = bar.offsetHeight, head = document.querySelector('.pagerow.on') || document.querySelector('header.top');
    const start = rects[0].top, end = rects[rects.length - 1].bottom;
    const top = Math.max(vv.offsetTop, head ? head.getBoundingClientRect().bottom : 0) + 8;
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
    const ta = card.querySelector('textarea'), id = card.dataset.id;
    card.remove(); card = null;
    if (ta) commitNote(id, ta.value);
  }
  // a note is kept as it is typed, so leaving the card any way at all never loses it
  function commitNote(id, text) {
    const it = all().find(x => x.id === id); if (!it) return null;
    it.n = text.trim();
    if (!it.n && it.c === 'n') { drop(id); draw(); return null; }
    if (it.n) delete it.fresh;
    put(it); draw(); return it;
  }
  function showBar() {
    if (press) return;
    const s = getSelection();
    if (!s.rangeCount || s.isCollapsed) { if (!(bar && bar.matches(':hover'))) hideBar(); return; }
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
        ACTS.map(([a, n, svg]) => `<button type="button" class="ib" data-act="${a}" title="${n}" aria-label="${n}">${svg}</button>`).join('') + '<span class="pb-tip" role="status"></span>';
    }
    if (touch) { dock(); return; }
    bar.classList.remove('dock');
    const rects = chosen.getClientRects(); const last = rects[rects.length - 1] || chosen.getBoundingClientRect();
    place(bar, last);
  }
  function make(k, extra) {
    const it = Object.assign({id: newId(), k, u: page(), ti: title(), t: Date.now()}, extra, sel && sel.og ? {og: 1} : {});
    put(it); return it;
  }
  function cardFor(id, edit) {
    const it = all().find(x => x.id === id); if (!it) return;
    closeCard(); hideBar();
    const at = drawn(id), anchorEl = at.find(x => x.matches('.mine-pin, .mine-bm')) || at[0];
    if (!anchorEl) return;
    card = document.createElement('div'); card.className = 'mine-card mine-ui'; card.dataset.id = id; card.dataset.orig = it.n || '';
    const head = t(it.k === 'b' ? 'Bookmark' : it.c === 'n' ? 'Note' : 'Highlight');
    card.innerHTML = `<div class="hd"><b>${head}</b>${it.ref ? ` · ${esc(it.ref)}` : ''}<button type="button" class="x" data-act="close" aria-label="${t('Close')}">×</button></div>` +
      (edit ? `<textarea rows="4" placeholder="${t('Your note (only you can see it)')}">${esc(it.n || '')}</textarea><div class="row"><button type="button" class="btn sv" data-act="savenote">${t('Save note')}</button><button type="button" class="btn" data-act="cancel">${t('Cancel')}</button></div>`
        : (it.n ? `<p class="nt">${esc(it.n)}</p>` : '') +
          `<div class="row">${it.k === 'h' ? COLORS.map(([c, n]) => `<button type="button" class="sw mine-c-${c}${it.c === c ? ' on' : ''}" data-color="${c}" aria-label="${n}"></button>`).join('') : ''}` +
          `<button type="button" class="btn" data-act="edit">${t(it.n ? 'Edit note' : 'Add note')}</button><button type="button" class="btn del" data-act="del">${t('Remove')}</button></div>`) +
      `<p class="priv">${t('Saved only in this browser. No one else can see it.')}</p>`;
    const rects = anchorEl.getClientRects(); place(card, rects[rects.length - 1] || anchorEl.getBoundingClientRect());
    if (edit) { const ta = card.querySelector('textarea'); ta.focus(); ta.setSelectionRange(ta.value.length, ta.value.length); }
  }
  // what was saved at a tapped place. A tap on a word beside the Hebrew or Greek tells about the word, highlighted or not (orig.js)
  const saved = t => t.closest('.mine-pin, .mine-bm') || (t.closest('.pairs:not(.unmatched) .pr .w, .pr .o') ? null : t.closest('mark.mine-hl'));
  document.addEventListener('selectionchange', () => { clearTimeout(showBar.t); showBar.t = setTimeout(showBar, 300); });
  document.addEventListener('pointerdown', e => {
    touch = e.pointerType ? e.pointerType !== 'mouse' : touch;
    const b = e.target.closest('.mine-bar button, .mine-card button');
    if (b) { press = b; pressSel = sel; e.preventDefault(); return; }
    if (e.target.closest('.mine-bar')) { e.preventDefault(); return; }
    if (card && !e.target.closest('.mine-card') && !saved(e.target)) closeCard();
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
    if (cb && card) {
      const id = card.dataset.id; const it = all().find(x => x.id === id); if (!it) { closeCard(); return; }
      const a = cb.dataset.act;
      if (cb.dataset.color) { it.c = cb.dataset.color; put(it); draw(); cardFor(id, false); }
      else if (a === 'close') closeCard();
      else if (a === 'edit') cardFor(id, true);
      else if (a === 'del') { drop(id); closeCard(); draw(); }
      else if (a === 'cancel') { const ta = card.querySelector('textarea'); if (ta) ta.value = card.dataset.orig || ''; const kept = (closeCard(), all().find(x => x.id === id)); if (kept) cardFor(id, false); }
      else if (a === 'savenote') { const ta = card.querySelector('textarea'); const text = ta ? ta.value : ''; card.remove(); card = null; if (commitNote(id, text)) cardFor(id, false); }
      return;
    }
  }
  // keys typed in a note must not turn the page (app.js uses the arrow keys for chapters)
  document.addEventListener('keydown', e => {
    if (e.target.closest && e.target.closest('.mine-ui')) {
      e.stopPropagation();
      if (e.key === 'Escape') closeCard();
      if (e.key === 'Enter' && (e.metaKey || e.ctrlKey) && card) { const b = card.querySelector('[data-act="savenote"]'); if (b) b.click(); }
      return;
    }
    if (e.key === 'Escape') { closeCard(); hideBar(); }
  }, true);

  // ---------- "My Notes": the list of everything saved, on the home page ----------
  const panel = document.querySelector('.mine-home');   // null on every other page
  let tab = 'all';
  function snippet(s, n) { s = s.replace(/\s+/g, ' ').trim(); return s.length > n ? s.slice(0, n).replace(/\s\S*$/, '') + '…' : s; }
  function renderPanel() {
    if (!panel) return;
    const items = all();
    const kinds = {all: () => true, bm: x => x.k === 'p' || x.k === 'b', hl: x => x.k === 'h' && x.c !== 'n', nt: x => !!x.n};
    const shown = items.filter(kinds[tab]);
    const groups = new Map();
    shown.sort((a, b) => b.t - a.t).forEach(x => { if (!groups.has(x.u)) groups.set(x.u, []); groups.get(x.u).push(x); });
    const cnt = k => items.filter(kinds[k]).length;
    const tabs = [['all', 'All'], ['bm', 'Bookmarks'], ['hl', 'Highlights'], ['nt', 'Notes']].map(([k, n]) => `<button type="button" role="tab" aria-selected="${tab === k}" data-tab="${k}">${n} <small>${cnt(k)}</small></button>`).join('');
    const list = groups.size ? [...groups].map(([u, xs]) => `<section><h3><a href="${esc(href(u))}">${esc(xs[0].ti || u)}</a></h3><ul>${xs.map(x => row(x)).join('')}</ul></section>`).join('')
      : `<p class="empty">${items.length ? 'Nothing here yet.' : 'Select any words in Scripture or an article to highlight them, write a note on them, or bookmark that line. Use the bookmark button above a page\u2019s title to save the whole page.'}</p>`;
    panel.innerHTML = `<h2>My Notes</h2>
      <div class="tabs" role="tablist">${tabs}</div><div class="list">${list}</div>
      <div class="ft"><button type="button" class="btn" data-act="export"${items.length ? '' : ' disabled'}>Download backup</button><label class="btn">Restore backup<input type="file" accept="application/json,.json" hidden></label><span class="msg" aria-live="polite"></span></div>
      <p class="priv">Your bookmarks, highlights and notes are saved only in this browser on this device. No one else can see them. To keep them safe or move them to another device, download a backup.</p>`;
  }
  document.addEventListener('click', e => {
    if (!panel || !panel.contains(e.target)) return;
    const t = e.target;
    const tb = t.closest('[data-tab]'); if (tb) { tab = tb.dataset.tab; renderPanel(); return; }
    const dr = t.closest('[data-drop]'); if (dr) { drop(dr.dataset.drop); renderPanel(); draw(); return; }
    const go = t.closest('a[data-go]');
    if (go) {
      try { sessionStorage.setItem('ghw-mine-go', go.dataset.go); } catch (err) {}
      return;
    }
    if (t.closest('[data-act="export"]')) {
      const blob = new Blob([JSON.stringify({site: 'holygods.org', saved: new Date().toISOString(), items: all()}, null, 1)], {type: 'application/json'});
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'holygods-my-notes-' + new Date().toISOString().slice(0, 10) + '.json';
      document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    }
  });
  document.addEventListener('change', e => {
    if (!panel || !e.target.matches('.mine-home input[type=file]')) return;
    const f = e.target.files[0]; if (!f) return;
    f.text().then(s => {
      const d = JSON.parse(s); const inc = (Array.isArray(d) ? d : d.items || []).filter(x => x && x.id && x.k && x.u);
      const have = all(); const ids = new Set(have.map(x => x.id)); const add = inc.filter(x => !ids.has(x.id));
      save(have.concat(add)); renderPanel(); draw();
      panel.querySelector('.msg').textContent = add.length ? `Restored ${add.length} item${add.length === 1 ? '' : 's'}.` : 'Everything in that backup is already here.';
    }).catch(() => { panel.querySelector('.msg').textContent = 'That file is not a backup from this site.'; });
  });
  window.addEventListener('hashchange', () => { closeCard(); hideBar(); });
  const redraw = () => { draw(); renderPanel(); };
  window.addEventListener('storage', e => { if (e.key === KEY) redraw(); });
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
.mine-bar.dock{position:fixed;width:max-content}
.mine-card{width:min(340px,calc(100vw - 16px));padding:10px 12px}
.mine-card .hd{display:flex;align-items:center;gap:4px;color:var(--mute)}.mine-card .hd b{color:var(--ink)}
.mine-ui .x{margin-left:auto;border:0;background:none;font-size:22px;line-height:1;cursor:pointer;color:var(--mute);padding:0 4px}
.mine-card .nt{margin:8px 0;white-space:pre-wrap;font:16px/1.5 var(--text)}
.mine-card textarea{width:100%;margin:8px 0;padding:8px;border:1px solid var(--rule);border-radius:var(--r);font:16px/1.5 var(--text);background:light-dark(#fff,var(--bg));resize:vertical}
.mine-card .row{display:flex;flex-wrap:wrap;align-items:center;gap:7px;margin-top:6px}.mine-card .btn{min-height:32px;padding:0 11px;font-size:15px}
.mine-card .btn.sv{background:var(--acc);color:var(--paper);border-color:var(--acc)}.mine-card .del{color:var(--acc2)}
.mine-ui .priv{margin:8px 0 0;font-size:13px;color:var(--mute)}
.mine-home{margin:34px 0 24px;font:16px/1.45 var(--ui)}
.mine-home h2{margin:0;text-align:center;font:300 30px/1.2 var(--title);letter-spacing:.02em}
.mine-home .tabs{display:flex;justify-content:center;gap:4px;margin-top:8px;border-bottom:1px solid var(--rule)}
.mine-home .tabs button{white-space:nowrap;border:0;background:none;padding:7px 9px;color:var(--mute);font:600 16px/1.45 var(--ui);border-bottom:3px solid transparent;cursor:pointer}
.mine-home .tabs button[aria-selected="true"]{color:var(--ink);border-bottom-color:var(--acc2)}.mine-home .tabs small{font-weight:400}
.mine-home section h3{margin:16px 0 4px;font:600 13px/1.3 var(--ui);text-transform:uppercase;letter-spacing:.08em}
.mine-home ul{list-style:none;margin:0;padding:0}.mine-home li{display:flex;align-items:flex-start;border-bottom:1px solid var(--chip)}
.mine-home li>a{flex:1;min-width:0;display:flex;gap:10px;padding:9px 0;color:var(--ink)}.mine-home li>a:hover{text-decoration:none;background:var(--chip)}
.mine-home .ic{flex:none;width:16px;height:16px;margin-top:3px;color:var(--acc2);display:inline-flex;justify-content:center}.mine-home .ic svg{height:15px;width:12px}
.mine-home .ic.sw{width:14px;height:14px;border-radius:50%}
.mine-home .tx{display:flex;flex-direction:column;gap:2px;min-width:0;overflow-wrap:anywhere}.mine-home .rf{font-weight:600}
.mine-home q{font:15px/1.5 var(--text);color:var(--mute)}.mine-home li .nt{white-space:pre-wrap;font-style:italic}
.mine-home .dt{font-size:12px;color:var(--mute)}.mine-home li .x{margin:6px 0 0 4px}
.mine-home .empty{color:var(--mute);margin-top:18px;text-align:center}
.mine-home .ft{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px;margin-top:16px}
.mine-home .ft .btn{min-height:36px;font-size:15px}.mine-home .msg{font-size:14px;color:var(--mute)}
.mine-home .priv{margin-top:12px;text-align:center}
.mine-toast{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);z-index:40;max-width:min(480px,calc(100vw - 24px));background:var(--acc2);color:var(--paper);padding:10px 14px;border-radius:var(--r);font:15px/1.4 var(--ui);box-shadow:var(--shade)}
@media(max-width:440px){.mine-bar{gap:4px;padding:6px}.mine-bar .sw{width:22px;height:22px}}
@media(max-width:380px){.mine-bar{gap:3px;padding:6px 5px}.mine-bar .sw{width:20px;height:20px}}
@media(max-width:420px){.mine-home .tabs{gap:0}.mine-home .tabs button{padding:7px 6px;font-size:15px}}
@media print{.mine-x,.mine-ui{display:none!important}mark.mine-hl{background:none}}
`;
  document.head.appendChild(css);
  watch();
  draw();
  renderPanel();
})();
