// Select text and the address bar gets a link to it: whoever opens that link sees the text highlighted
// and scrolled into view (john/3/#~hl=...). The syntax follows browser text fragments, but browsers hide those
// from the address bar, so the site reads its own marker.
(() => {
  if (!window.getSelection || !history.replaceState) return;
  const enc = s => encodeURIComponent(s).replace(/[-,&]/g, c => '%' + c.charCodeAt(0).toString(16).toUpperCase());
  const M = '~hl=';
  let set = false, timer = null;
  const clean = () => location.href.split(M)[0].replace(/#$/, '');
  const isWord = c => /[\p{L}\p{N}]/u.test(c || '');
  function textOf(range) { return range.toString().replace(/\s+/g, ' ').trim(); }
  function frag(sel) {
    if (sel.isCollapsed || !sel.rangeCount) return null;
    let r = sel.getRangeAt(0).cloneRange();
    // beside the Hebrew or Greek: the same words in the chapter itself, or the original's own ("~hl=og:", docs/orig.js)
    const side = window.beside && window.beside.pick(r);
    if (side) { if (!side.range) return null; r = side.range; }
    const og = side && side.og;
    const host = r.commonAncestorContainer.nodeType === 1 ? r.commonAncestorContainer : r.commonAncestorContainer.parentNode;
    if (host.closest('input, textarea, header, .toggles, .pop, .wb')) return null;
    // text fragments match whole words: drop a word cut at either end of the selection
    let text = og ? side.full.slice(side.s, side.e).replace(/\s+/g, ' ').trim() : textOf(r);
    const sc = r.startContainer, ec = r.endContainer;
    if (sc.nodeType === 3 && r.startOffset > 0 && isWord(sc.data[r.startOffset - 1]) && isWord(sc.data[r.startOffset])) text = text.replace(/^\S+\s*/, '');
    if (ec.nodeType === 3 && r.endOffset < ec.data.length && isWord(ec.data[r.endOffset]) && isWord(ec.data[r.endOffset - 1])) text = text.replace(/\s*\S+$/, '');
    if (text.length < 2) return null;
    const words = text.split(' ');
    const long = words.length > 10;
    const start = long ? words.slice(0, 5).join(' ') : text;
    let d = enc(start) + (long ? ',' + enc(words.slice(-5).join(' ')) : '');
    // when the start text also occurs earlier on the page, name the words just before it
    const page = (og ? side.full : side ? document.querySelector('.chapter').textContent : (document.querySelector('main') || document.body).innerText).replace(/\s+/g, ' ');
    if (page.indexOf(start) !== page.lastIndexOf(start)) {
      const before = document.createRange();
      before.setStart(document.querySelector('main') || document.body, 0);
      before.setEnd(r.startContainer, r.startOffset);
      const pw = (og ? side.full.slice(0, side.s).replace(/\s+/g, ' ').trim() : textOf(before)).split(' ');
      if (r.startOffset > 0 && sc.nodeType === 3 && isWord(sc.data[r.startOffset - 1])) pw.pop();
      const pre = pw.slice(-3).join(' ');
      if (pre) d = enc(pre) + '-,' + d;
    }
    return '#' + location.hash.split(M)[0].slice(1) + M + (og ? 'og:' : '') + d;
  }
  document.addEventListener('selectionchange', () => {
    clearTimeout(timer);
    timer = setTimeout(() => {
      const f = frag(getSelection());
      if (f) { history.replaceState(history.state, '', location.href.split('#')[0] + f); set = true; }
      else if (set) { history.replaceState(history.state, '', clean()); set = false; }
    }, 250);
  });
  // Opening such a link: find the text, highlight it and scroll to it (search results are drawn after the page loads,
  // so keep looking for a few seconds).
  let dir = location.hash.split(M)[1];
  if (dir) {
    const og = dir.startsWith('og:'); if (og) dir = dir.slice(3);
    const dec = x => decodeURIComponent(x);
    const tk = dir.split(',');
    const prefix = tk[0].endsWith('-') ? dec(tk.shift().slice(0, -1)) : '';
    if (tk.length && tk[tk.length - 1].startsWith('-')) tk.pop();
    const start = dec(tk[0] || ''), end = tk[1] ? dec(tk[1]) : '';
    const esc = (s, gap) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\s+/g, gap);
    // first with the spaces as written, so "A True Church" isn't found in www.atruechurch.info; then without them
    // (there are none on the page between one paragraph and the next)
    const locate = prefix => seek(prefix, '\\s+') || seek(prefix, '\\s*');
    function seek(prefix, gap) {
      const root = document.querySelector('main') || document.body;
      const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: n => n.parentNode.closest(og ? '.mine-x' : 'script, style, .toggles, .pairs') || (og && !n.parentNode.closest('.sbs .og')) ? 2 : 1 });
      let full = '', map = [], n;
      while ((n = w.nextNode())) { for (let i = 0; i < n.data.length; i++) { full += n.data[i]; map.push([n, i]); } }
      const re = new RegExp((prefix ? esc(prefix, gap) + '\\s*' : '') + '(' + esc(start, gap) + ')' + (end ? '[\\s\\S]*?(' + esc(end, gap) + ')' : ''), 'i');
      const m = re.exec(full);
      if (!m) return null;
      const s0 = m.index + m[0].indexOf(m[1], prefix ? prefix.length : 0);
      const e0 = end ? m.index + m[0].lastIndexOf(m[2]) + m[2].length : s0 + m[1].length;
      const r = document.createRange();
      r.setStart(map[s0][0], map[s0][1]); r.setEnd(map[e0 - 1][0], map[e0 - 1][1] + 1);
      return r;
    }
    let tries = 0;
    (function look() {
      // the words just before may have changed since the link was made (the top of the page has): then go by the text alone
      const r = locate(prefix) || (prefix && tries > 2 ? locate('') : null);
      if (!r) { if (++tries < 40) setTimeout(look, 150); return; }
      if (window.CSS && CSS.highlights && window.Highlight) {
        CSS.highlights.set('ghw-share', new Highlight(r));
        const st = document.createElement('style'); st.textContent = '::highlight(ghw-share){background:var(--linked);color:inherit}'; document.head.appendChild(st);
      }
      const el = r.startContainer.parentElement;
      setTimeout(() => el.scrollIntoView({ block: 'center' }), 50);
    })();
  }
})();
// iPhone (Daniel 2026-12-20): typing in the search box on a scrolled-down page nudged the page up about half a line per
// letter. The box sits in a bar stuck to the top of the screen, and the phone's browser keeps "scrolling it into view" on each
// keystroke although it is already in view. Undo such small scrolls that come right after a keystroke. When find.js itself
// takes the page to a place it says so ("moved"; detail: the page is still on its way there).
(() => {
  const q = document.getElementById('q'); if (!q) return;
  let y = null, until = 0;
  const mark = () => { y = scrollY; until = Date.now() + 500; };
  q.addEventListener('beforeinput', mark);
  q.addEventListener('keydown', mark);
  q.addEventListener('pointerdown', mark); // tapping into the box did the same once
  q.addEventListener('moved', e => { if (e.detail) y = null; else mark(); });
  q.addEventListener('blur', () => { y = null; });
  addEventListener('scroll', () => {
    if (y !== null && Date.now() < until && scrollY !== y && Math.abs(scrollY - y) < 120) scrollTo(scrollX, y);
  }, {passive: true});
})();
