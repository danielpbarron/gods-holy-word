// The row of icon buttons above a page's title, the bar under the site header (written into the page by tools/page_buttons.py;
// on the search page it holds only the search box, tools/searchbox.py).
// - Scrolling down takes it out of view together with the site header. Scrolling up, from anywhere, brings it back, stuck to
//   the top of the screen, and at the top of the page the site header comes back and stands above it (Daniel 2026-12-29).
// - Verse numbers and footnote markers can be hidden; the choice is remembered on this device for the whole site.
// - On chapters, books and articles it holds the way back ("English / Proverbs 3", "English / Proverbs", "Articles / <title>";
//   Daniel 2026-12-24). On other pages the title shows in it, left of the icons, once the big one has gone up behind it
//   (Daniel 2026-12-22 and 2026-12-23). Tapping the title there goes back to the top.
// Bookmark and Copy link are run by mine.js, the magnifying glass by find.js.
(() => {
const page = document.documentElement, bar = document.querySelector('.pagerow'), head = document.querySelector('header.top');
if (!bar || !head) return;
const read = bar.closest('.read'), title = read && read.querySelector('h1.book');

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
    rest();
    requestAnimationFrame(() => requestAnimationFrame(() => { page.style.overflowAnchor = ''; }));
    try { localStorage.setItem('ghw-hide-' + b.dataset.pref, hidden(b) ? '1' : '0'); } catch (e) {}
  });
});
// Back can show a page just as the browser kept it: bring it up to date
addEventListener('pageshow', e => {
  if (e.persisted) try { buttons.forEach(b => set(b, localStorage.getItem('ghw-hide-' + b.dataset.pref) === '1')); } catch (err) {}
});

// ---------- the title in the row ----------
const toTop = () => scrollTo({top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
bar.querySelector('.here')?.addEventListener('click', toTop);
if (title && !bar.querySelector('.crumbs, .path')) {
  const up = document.createElement('button');
  up.className = 'where'; up.type = 'button'; up.title = (window.GHW_T || {})['Back to the top'] || 'Back to the top';      // docs/es.js
  const words = title.cloneNode(true); words.querySelectorAll('sup').forEach(x => x.remove());
  up.textContent = words.textContent.replace(/\s+/g, ' ').trim() || title.querySelector('img')?.alt || document.title.split(' · ')[0];
  up.addEventListener('click', toTop);
  bar.prepend(up);
}

// ---------- out of view on the way down, back on the way up ----------
// Its own place is right under the site header, which goes with the page. style.css holds it at the top of the screen, or just
// above it with the class "away"; near the top of the page both come to the same, its own place.
const gap = parseFloat(getComputedStyle(bar).marginTop) || 0;
function show() {
  const at = bar.getBoundingClientRect();
  bar.classList.toggle('on', at.top > head.getBoundingClientRect().bottom + gap + .5);
  if (title) bar.classList.toggle('named', title.getBoundingClientRect().bottom < at.bottom);
}
const place = () => Math.max(0, Math.min(scrollY, page.scrollHeight - innerHeight));      // without the bounce past either end
let last, turn, down = false, tall, own = false;
const rest = () => { last = turn = place(); tall = page.scrollHeight; };      // counted from here on
rest();
// A page opened at a verse, or gone back to, starts partway down: the row is there and says what page it is until the reader
// himself scrolls (own)
const mine = () => { own = true; };
for (const t of ['wheel', 'touchmove', 'keydown', 'pointerdown']) addEventListener(t, mine, {capture: true, passive: true, once: true});
addEventListener('load', () => setTimeout(mine, 1500));
addEventListener('scroll', () => {
  const y = place();
  if (!own || page.scrollHeight !== tall) rest();      // text that comes or goes above moves the page too, not only the reader
  else if (y !== last) {
    if (y > last !== down) { down = !down; turn = last; }
    if (Math.abs(y - turn) > 8) bar.classList.toggle('away', down && !bar.classList.contains('searching') && document.activeElement?.id !== 'q');
  }
  last = y; show();
}, {passive: true});
addEventListener('resize', () => { rest(); show(); });
if (window.ResizeObserver) new ResizeObserver(rest).observe(document.body);
bar.addEventListener('focusin', () => bar.classList.remove('away'));      // reached with the Tab key
show();
})();
