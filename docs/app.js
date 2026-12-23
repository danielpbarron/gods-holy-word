// Chapter pages (john/3/). The text and its footnotes are in the page itself, written by tools/pages.py; this is what
// happens as a chapter is read: the verse an address names is marked, a footnote opens beside its marker, and verse
// numbers and footnote markers can be hidden.
(() => {
const app = document.getElementById('app'), text = app.querySelector('.chapter');
// "Continue at" on the home page (refs.js) opens the last chapter that was read on this device
const reading = () => { try { localStorage.setItem('ghw-last', '#' + text.dataset.page); } catch (e) {} };
reading();

// ---------- settings: show or hide verse numbers and footnote markers, remembered on this device ----------
// (a line in the page's head hides them before the text is drawn)
const page = document.documentElement, buttons = app.querySelectorAll('.tg'), hidden = b => page.classList.contains('hide-' + b.dataset.pref);
function set(b, hide) { page.classList.toggle('hide-' + b.dataset.pref, hide); b.setAttribute('aria-pressed', String(!hide)); }
buttons.forEach(b => {
  set(b, hidden(b));
  b.addEventListener('click', () => {
    set(b, !hidden(b));
    try { localStorage.setItem('ghw-hide-' + b.dataset.pref, hidden(b) ? '1' : '0'); } catch (e) {}
  });
});
// Back can show a page just as the browser kept it: bring it up to date
addEventListener('pageshow', e => {
  if (!e.persisted) return;
  reading();
  try { buttons.forEach(b => set(b, localStorage.getItem('ghw-hide-' + b.dataset.pref) === '1')); } catch (err) {}
});

// ---------- footnotes ----------
// every marker of a note, in the order of the text (several markers can point to one note)
const marks = {};
text.querySelectorAll('sup.fn a').forEach(a => (marks[a.dataset.n] = marks[a.dataset.n] || []).push(a));
const noteOf = a => document.getElementById('fn-' + a.dataset.n);
// bold the "back to" entry of the marker the reader came from (only when a note has more than one)
function setCur(a) {
  const ms = marks[a.dataset.n] || [];
  noteOf(a).querySelectorAll('.fnback a').forEach(x => x.classList.toggle('cur', ms.length > 1 && ms[x.dataset.i] === a));
}
let pop = null, popFrom = null;
function closePop() { if (pop) { pop.remove(); pop = null; } }
app.addEventListener('click', e => {
  if (e.ctrlKey || e.metaKey || e.shiftKey) return;
  const a = e.target.closest('sup.fn a');
  if (a) {
    e.preventDefault();
    closePop(); popFrom = a;
    const note = noteOf(a).querySelector('div').cloneNode(true);
    note.querySelectorAll('.fnback').forEach(x => x.remove());
    pop = document.createElement('div'); pop.className = 'pop';
    pop.innerHTML = `<span class="n">${a.textContent}</span>${note.innerHTML.replace(/\s+$/, '')} <a href="#fn-${a.dataset.n}" class="go">Show in notes</a>`;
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
    const s = document.getElementById(back.hash.slice(1));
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
  v.classList.add('on');
  let to = v;
  if (m[2]) {
    // the markers between this verse's number and the next
    const all = [...text.querySelectorAll('span.v, sup.fn a')], from = all.indexOf(v) + 1;
    let end = all.findIndex((x, i) => i >= from && x.matches('span.v')); if (end < 0) end = all.length;
    all.slice(from, end).forEach((a, i) => { const li = noteOf(a); li.classList.add('on'); setCur(a); if (!i) to = li; });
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

// Book and chapter bar (Daniel 2026-12-22): once the chapter's title has scrolled up behind the site header, a slim line with
// the book and chapter stays under the header; tapping it goes back to the top. It hangs from the header itself, so it
// follows whatever height the header has.
const head = document.querySelector('header.top'), title = app.querySelector('h1.book'), where = document.createElement('button');
where.type = 'button'; where.className = 'where'; where.title = 'Back to the top of the chapter';
where.append(document.createElement('span')); where.firstChild.textContent = document.title.split(' · ')[0];
where.addEventListener('click', () => scrollTo({top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'}));
page.classList.add('has-where');
head.appendChild(where);
const whereShow = () => where.classList.toggle('on', title.getBoundingClientRect().bottom < head.getBoundingClientRect().bottom);
addEventListener('scroll', whereShow, {passive: true});
addEventListener('resize', whereShow);
whereShow();
})();
