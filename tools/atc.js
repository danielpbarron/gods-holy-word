// Footnote popovers for the mirrored articles, like the Bible chapters
(() => {
  let pop = null;
  const close = () => { if (pop) { pop.remove(); pop = null; } };
  document.addEventListener('click', e => {
    const a = e.target.closest('sup.fn a[href^="#n-"]');
    if (a) {
      const n = a.getAttribute('href').slice(1), note = document.getElementById(n);
      if (!note) return;
      e.preventDefault(); close();
      const body = note.matches('li') ? note.querySelector(':scope > div').cloneNode(true) : note.cloneNode(true);
      body.querySelectorAll('a.n').forEach(x => x.remove());
      body.querySelectorAll('[id]').forEach(x => x.removeAttribute('id'));
      pop = document.createElement('div'); pop.className = 'pop';
      const lab = document.createElement('span'); lab.className = 'n'; lab.textContent = a.textContent;
      const go = document.createElement('a'); go.href = '#' + n; go.className = 'go'; go.textContent = 'Show in notes';
      pop.append(...body.childNodes);
      const first = pop.firstElementChild;
      if (first && first.matches('p')) first.prepend(lab, ' '); else pop.prepend(lab);
      const last = pop.lastElementChild;
      if (last && last.matches('p')) last.append(' ', go); else pop.append(' ', go);
      document.body.appendChild(pop);
      const r = a.getBoundingClientRect(), w = pop.offsetWidth;
      pop.style.left = Math.max(8, Math.min(scrollX + r.left - w / 2, scrollX + document.documentElement.clientWidth - w - 8)) + 'px';
      pop.style.top = (scrollY + r.bottom + 8) + 'px';
      return;
    }
    if (pop && (!e.target.closest('.pop') || e.target.closest('.pop a'))) close();
  });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
})();
