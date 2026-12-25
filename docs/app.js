// Chapter pages (john/3/). The text and its footnotes are in the page itself, written by tools/pages.py; this is what
// happens as a chapter is read: the verse an address names is marked, and a footnote opens beside its marker. The buttons
// above the title and the title bar are in pagebar.js.
(() => {
const app = document.getElementById('app'), text = app.querySelector('.chapter');
const t = (s, ...x) => ((window.GHW_T || {})[s] || s).replace(/\{(\d)\}/g, (m, i) => x[i]);      // the phrase in the page's language (docs/es.js)
// "Continue at" on the home page (refs.js) opens the last chapter that was read on this device
const reading = () => { try { localStorage.setItem('ghw-last', '#' + text.dataset.page); } catch (e) {} };
reading();

// Back can show a page just as the browser kept it
addEventListener('pageshow', e => { if (e.persisted) reading(); });

// ---------- footnotes ----------
// every marker of a note, in the order of the text (several markers can point to one note)
const marks = {};
text.querySelectorAll('sup.fn a').forEach(a => (marks[a.dataset.n] = marks[a.dataset.n] || []).push(a));
const noteOf = a => document.getElementById('fn-' + a.dataset.n);
// bold the "back to" entry of the marker the reader came from (only when a note has more than one)
function setCur(a) {
  const ms = marks[a.dataset.n] || [], all = noteOf(a).querySelector('a[data-all]');
  // the note on the Hebrew verse numbers is on every verse of a long stretch: its one link goes to the one the reader came from
  if (all) { all.setAttribute('href', '#' + a.id); all.textContent = a.dataset.at; all.classList.add('cur'); return; }
  noteOf(a).querySelectorAll('.fnback a').forEach(x => x.classList.toggle('cur', ms.length > 1 && ms[x.dataset.i] === a));
}
// with the Hebrew or Greek beside the English (orig.js) the reader sees a copy of the text: the copy of a verse number or marker, and
// the one that a copy is from
const seen = x => (text.offsetParent ? null : app.querySelector(`.pairs [data-twin="${x.id}"]`)) || x;
const real = x => x.dataset.twin ? document.getElementById(x.dataset.twin) : x;
let pop = null, popFrom = null;
function closePop() { if (pop) { pop.remove(); pop = null; } }
app.addEventListener('click', e => {
  if (e.ctrlKey || e.metaKey || e.shiftKey) return;
  const a = e.target.closest('sup.fn a');
  if (a) {
    e.preventDefault();
    closePop(); popFrom = real(a);
    const note = noteOf(a).querySelector('div').cloneNode(true);
    note.querySelectorAll('.fnback').forEach(x => x.remove());
    // "This is 32:10 in the Hebrew text, which numbers ..."
    // (Spanish: "Este es 32:10 en el texto hebreo, que numera ...")
    if (a.dataset.h) note.innerHTML = note.innerHTML.replace(/^The (\w+ text) /, `${a.dataset.h.replace(/(verses? )?\d[\d:-]*/, '<b>$&</b>')} in the $1, which `)
      .replace(/^El (texto \w+) /, `${a.dataset.h.replace(/\d[\d:-]*/, '<b>$&</b>')} en el $1, que `);
    pop = document.createElement('div'); pop.className = 'pop';
    pop.innerHTML = `<span class="n">${a.textContent}</span>${note.innerHTML.replace(/\s+$/, '')} <a href="#fn-${a.dataset.n}" class="go">${t('Show in notes')}</a>`;
    document.body.appendChild(pop);
    const r = a.getBoundingClientRect(), w = pop.offsetWidth;
    pop.style.left = Math.max(8, Math.min(scrollX + r.left - w / 2, scrollX + document.documentElement.clientWidth - w - 8)) + 'px';
    pop.style.top = (scrollY + r.bottom + 8) + 'px';
    return;
  }
  // a note's number, and "back to 3:16" at its end, go back to the marker and mark it (it shows even when markers are hidden)
  const back = e.target.closest('.notes a[data-back]');
  if (back) {
    e.preventDefault();
    const s = seen(document.getElementById(back.hash.slice(1)));
    app.querySelectorAll('sup.fn.on').forEach(x => x.classList.remove('on'));
    s.parentNode.classList.add('on');
    s.scrollIntoView({block: 'center'});
  }
});
document.addEventListener('click', e => {
  if (!pop) return;
  if (e.target.closest('.pop a.go')) {
    e.preventDefault(); closePop();
    const li = noteOf(popFrom); setCur(popFrom);
    app.querySelectorAll('.notes li.on').forEach(x => x.classList.remove('on'));
    li.classList.add('on'); li.scrollIntoView({block: 'center'});
  } else if (!e.target.closest('.pop, sup.fn') || e.target.closest('.pop a.ref')) closePop();
});

// ---------- the verse an address names ----------
// "#16" marks verse 16 and brings it to the middle of the screen; "#16~fn" goes to that verse's footnotes. share.js finds
// the words of a "~hl=" that follows.
function verse(scroll) {
  closePop();
  app.querySelectorAll('span.v.on, .notes li.on').forEach(x => x.classList.remove('on'));
  const m = location.hash.split('~hl=')[0].match(/^#(\d+)(~fn)?$/), v = m && document.getElementById(m[1]);
  if (!v) return;
  v.classList.add('on'); seen(v).classList.add('on');
  let to = seen(v);
  if (m[2]) {
    // the markers between this verse's number and the next
    const all = [...text.querySelectorAll('span.v, sup.fn a')], from = all.indexOf(v) + 1;
    let end = all.findIndex((x, i) => i >= from && x.matches('span.v')); if (end < 0) end = all.length;
    const own = all.slice(from, end), first = own.find(a => !a.dataset.at) || own[0];   // a note of its own before a shared one
    own.forEach(a => { noteOf(a).classList.add('on'); setCur(a); });
    if (first) to = noteOf(first);
  }
  if (scroll) to.scrollIntoView({block: 'center'});
}
// Back and refresh return to where the reader was; the browser does that itself
const came = performance.getEntriesByType('navigation')[0];
verse(!came || came.type === 'navigate' || came.type === 'prerender');
addEventListener('hashchange', () => verse(true));

// ---------- the arrow keys turn the page ----------
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') closePop();
  if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || e.target.closest('input, textarea')) return;
  const to = {ArrowLeft: 'prev', ArrowRight: 'next'}[e.key], l = to && document.querySelector(`link[rel=${to}]`);
  if (l) location.href = l.href;
});
})();
