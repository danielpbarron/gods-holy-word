// Site header (Daniel 2026-12-22): the magnifying glass opens the search box across the bar, the menu button opens a
// short list of pages. The markup is written into every page by tools/searchbox.py; the state is the classes
// "searching" and "menu-open" on header.top. On the search page the box is open from the start, with what was searched.
(() => {
  const head = document.querySelector('header.top'); if (!head) return;
  const $ = s => head.querySelector(s), q = $('#q'), find = $('.hfind'), menu = $('.hmenu');
  function setMenu(open) { head.classList.toggle('menu-open', open); menu.setAttribute('aria-expanded', String(open)); }
  function setSearch(open) {
    setMenu(false);
    head.classList.toggle('searching', open);
    if (open) { q.focus({preventScroll: true}); q.select(); } else find.focus({preventScroll: true});
  }
  if (document.documentElement.classList.contains('search-page')) {
    head.classList.add('searching'); q.value = new URLSearchParams(location.search).get('q') || '';
  }
  find.addEventListener('click', () => setSearch(true));
  $('.hclose').addEventListener('click', () => setSearch(false));
  menu.addEventListener('click', () => setMenu(!head.classList.contains('menu-open')));
  $('.hlist').addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('pointerdown', e => { if (!e.target.closest('.hlist, .hmenu')) setMenu(false); });
  head.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    if (head.classList.contains('menu-open')) { setMenu(false); menu.focus(); }
    else if (head.classList.contains('searching')) { e.preventDefault(); setSearch(false); }
  });
  // tabbing past the last link closes the list
  head.addEventListener('focusout', e => { if (e.relatedTarget && !e.relatedTarget.closest('.hlist, .hmenu')) setMenu(false); });
})();
