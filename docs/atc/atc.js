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
      body.querySelectorAll('a.n, a.fnback').forEach(x => x.remove());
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
  // "back to text" at the end of each footnote (Daniel 2026-12-20), going to the note's marker like its number does
  const addBacks = () => document.querySelectorAll('.notes li[id^="n-"], p.endnote').forEach(note => {
    const n = note.querySelector(':scope > a.n[href^="#r-"]');
    if (!n || note.querySelector('a.fnback') || !document.getElementById(n.getAttribute('href').slice(1))) return;
    const bk = document.createElement('a'); bk.className = 'fnback'; bk.href = n.getAttribute('href'); bk.textContent = 'back to text';
    const box = note.matches('li') ? note.querySelector(':scope > div') : note;
    const last = box && box.lastElementChild;
    const at = last && last.matches('p') ? last : box;
    if (at) at.append(' ', bk);
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', addBacks); else addBacks();
})();
// Trackbacks: other sites that linked to this article, shown once Daniel approved them (worker/index.js)
(() => {
  const sec = document.querySelector('section.trackbacks[data-trackbacks]');
  if (!sec || !/(^|\.)holygods\.org$/.test(location.hostname)) return;
  const box = sec.querySelector('.tblist');
  fetch('/api/trackbacks?path=' + encodeURIComponent(sec.dataset.trackbacks))
    .then(r => r.ok ? r.json() : [])
    .then(list => {
      if (!Array.isArray(list) || !list.length) return;  // stays hidden when there are none
      const ul = document.createElement('ul');
      for (const t of list) {
        let u; try { u = new URL(t.source); } catch { continue; }
        if (!/^https?:$/.test(u.protocol)) continue;
        const li = document.createElement('li');
        const a = document.createElement('a'); a.href = u.href; a.rel = 'nofollow ugc noopener'; a.textContent = t.title || u.hostname;
        const who = document.createElement('span'); who.className = 'who';
        who.textContent = [t.blog, (t.at || '').slice(0, 10)].filter(Boolean).join(' · ');
        li.append(a, ' ', who);
        if (t.excerpt) { const p = document.createElement('p'); p.textContent = t.excerpt; li.append(p); }
        ul.append(li);
      }
      if (!ul.children.length) return;
      box.replaceChildren(ul);
      sec.hidden = false;
    })
    .catch(() => {});
})();
