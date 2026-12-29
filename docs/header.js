// The search box in the site header, on pages that have no other place for it (the welcome page): the magnifying glass opens
// it across the header (class "searching"). Everywhere else the box is in the row of icons above the title (find.js).
// The markup is written by tools/searchbox.py.
(() => {
  const head = document.querySelector('header.top'), q = head.querySelector('#q'), find = head.querySelector('.hfind');
  function set(open) {
    head.classList.toggle('searching', open);
    if (open) { q.focus({preventScroll: true}); q.select(); } else find.focus({preventScroll: true});
  }
  find.addEventListener('click', () => set(true));
  head.querySelector('.hclose').addEventListener('click', () => set(false));
  head.addEventListener('keydown', e => { if (e.key === 'Escape' && head.classList.contains('searching')) { e.preventDefault(); set(false); } });
})();
