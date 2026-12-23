// The row of icon buttons above a page's title (written into the page by tools/page_buttons.py) and the title bar.
// - Verse numbers and footnote markers can be hidden; the choice is remembered on this device for the whole site.
// - Once the title has scrolled up behind the site header, a slim bar with the title stays under the header, and the row
//   moves into it (Daniel 2026-12-22 and 2026-12-23). Tapping the title there goes back to the top.
// Bookmark and Copy link are run by mine.js.
(() => {
const page = document.documentElement, slot = document.querySelector('.pagerow'), head = document.querySelector('header.top');
if (!slot || !head) return;
const row = slot.firstElementChild, read = slot.closest('.read'), title = read.querySelector('h1.book');

// ---------- show or hide verse numbers and footnote markers ----------
// (a line in the page's head hides them before the text is drawn)
const buttons = row.querySelectorAll('[data-pref]'), hidden = b => page.classList.contains('hide-' + b.dataset.pref);
function set(b, hide) { page.classList.toggle('hide-' + b.dataset.pref, hide); b.setAttribute('aria-pressed', String(!hide)); }
buttons.forEach(b => {
  set(b, hidden(b));
  b.addEventListener('click', () => {
    // lines wrap differently afterwards, so the words at the top of the screen are kept where they were
    const top = bar.getBoundingClientRect().bottom, stuck = bar.classList.contains('on');
    const el = stuck && [...read.querySelectorAll('span.v, p, li')].find(x => x.getBoundingClientRect().top >= top);
    const was = el && el.getBoundingClientRect().top;
    page.style.overflowAnchor = 'none';
    set(b, !hidden(b));
    if (el) scrollBy({top: el.getBoundingClientRect().top - was, behavior: 'instant'});
    requestAnimationFrame(() => requestAnimationFrame(() => { page.style.overflowAnchor = ''; }));
    try { localStorage.setItem('ghw-hide-' + b.dataset.pref, hidden(b) ? '1' : '0'); } catch (e) {}
  });
});
// Back can show a page just as the browser kept it: bring it up to date
addEventListener('pageshow', e => {
  if (e.persisted) try { buttons.forEach(b => set(b, localStorage.getItem('ghw-hide-' + b.dataset.pref) === '1')); } catch (err) {}
});

// ---------- the title bar ----------
const bar = document.createElement('div'), inner = document.createElement('div'), up = document.createElement('button');
bar.className = 'where'; up.type = 'button'; up.title = 'Back to the top';
const words = title.cloneNode(true); words.querySelectorAll('sup').forEach(x => x.remove());
up.textContent = read.querySelector('.chapter') ? document.title.split(' · ')[0]
  : words.textContent.replace(/\s+/g, ' ').trim() || title.querySelector('img')?.alt || document.title.split(' · ')[0];
up.addEventListener('click', () => scrollTo({top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'}));
inner.append(up); bar.append(inner); head.append(bar);   // it hangs from the header, whatever height that has
function show() {
  const on = title.getBoundingClientRect().bottom < head.getBoundingClientRect().bottom;
  if (on === bar.classList.contains('on')) return;
  const had = row.contains(document.activeElement) ? document.activeElement : null;
  bar.classList.toggle('on', on);
  (on ? inner : slot).append(row);
  if (had) had.focus({preventScroll: true});
}
addEventListener('scroll', show, {passive: true});
addEventListener('resize', show);
show();
})();
