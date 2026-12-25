// The row of icon buttons above a page's title (written into the page by tools/page_buttons.py) and the title bar.
// - Verse numbers and footnote markers can be hidden; the choice is remembered on this device for the whole site.
// - As the page is scrolled the row comes to rest under the site header and stays there (position:sticky in style.css), so
//   the icons never jump. It becomes the title bar: the title shows in it, left of the icons, once the big one has gone
//   up behind it (Daniel 2026-12-22 and 2026-12-23). Tapping the title there goes back to the top.
// - On chapters, books and articles the row holds the way back instead ("English / Proverbs 3", "English / Proverbs", "Articles / <title>"), in its
//   place from the start, so nothing appears on scrolling (Daniel 2026-12-24).
// Bookmark and Copy link are run by mine.js.
(() => {
const page = document.documentElement, bar = document.querySelector('.pagerow'), head = document.querySelector('header.top');
if (!bar || !head) return;
const read = bar.closest('.read'), title = read.querySelector('h1.book');

// ---------- show or hide verse numbers and footnote markers ----------
// (a line in the page's head hides them before the text is drawn)
const buttons = bar.querySelectorAll('[data-pref]'), hidden = b => page.classList.contains('hide-' + b.dataset.pref);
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
const under = document.createElement('div');
under.className = 'toggles underbar'; bar.after(under);
const toTop = () => scrollTo({top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
bar.querySelector('.here')?.addEventListener('click', toTop);
if (!bar.querySelector('.crumbs, .path')) {
  const up = document.createElement('button');
  up.className = 'where'; up.type = 'button'; up.title = (window.GHW_T || {})['Back to the top'] || 'Back to the top';      // docs/es.js
  const words = title.cloneNode(true); words.querySelectorAll('sup').forEach(x => x.remove());
  up.textContent = words.textContent.replace(/\s+/g, ' ').trim() || title.querySelector('img')?.alt || document.title.split(' · ')[0];
  up.addEventListener('click', toTop);
  bar.prepend(up);
}
function show() {
  bar.classList.toggle('on', scrollY > 0 && bar.getBoundingClientRect().top < head.getBoundingClientRect().bottom + 1);
  bar.classList.toggle('named', title.getBoundingClientRect().bottom < bar.getBoundingClientRect().bottom);
}
addEventListener('scroll', show, {passive: true});
addEventListener('resize', show);
show();
})();
