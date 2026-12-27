// Footnote popovers for the mirrored articles, like the Bible chapters
(() => {
  // Web and email addresses written out in the text are never split with a hyphen (class addr, see article.css)
  const ADDR = /(?:https?:\/\/|www\.)[^\s<>"“”]+|[\w.+-]+@[\w-]+(?:\.[\w-]+)+|\b[\w-]+(?:\.[\w-]+)*\.(?:com|org|net|info|edu|gov)\b(?:\/[^\s<>"“”]*)?/gi;
  const body = document.querySelector('.art .body');
  if (body) {
    const w = document.createTreeWalker(body, NodeFilter.SHOW_TEXT), found = [];
    while (w.nextNode()) if (w.currentNode.data.search(ADDR) >= 0 && !w.currentNode.parentElement.closest('script,style,textarea')) found.push(w.currentNode);
    for (const t of found) for (const m of [...t.data.matchAll(ADDR)].reverse()) {
      const s = document.createElement('span'); s.className = m[0].length > 30 ? 'addr long' : 'addr';
      const r = document.createRange(); r.setStart(t, m.index); r.setEnd(t, m.index + m[0].length); r.surroundContents(s);
    }
  }
})();
(() => {
  let pop = null, from = null;
  const close = () => { if (pop) { pop.remove(); pop = null; } };
  document.addEventListener('click', e => {
    const a = e.target.closest('sup.fn a[href^="#n-"]');
    if (a) {
      const n = a.getAttribute('href').slice(1), note = document.getElementById(n);
      if (!note) return;
      e.preventDefault(); close(); from = a;
      const body = note.matches('li') ? note.querySelector(':scope > div').cloneNode(true) : note.cloneNode(true);
      body.querySelectorAll('a.n, .fnback').forEach(x => x.remove());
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
    const go = e.target.closest('.pop a.go');
    if (go && from) setCur(go.getAttribute('href').slice(1), from);
    if (pop && (!e.target.closest('.pop') || e.target.closest('.pop a'))) close();
  });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
  // "↩ back to II. Two Men?" at the end of each footnote (Daniel 2026-12-20): the section heading each marker sits in
  // ("text" before the first heading or in articles without sections). A note several markers point to lists them all,
  // comma-separated, each going back to its own marker; the one the reader came from is bold.
  const marks = id => [...document.querySelectorAll(`sup.fn a[href="#${id}"]`)];
  const setCur = (id, el) => {
    const ms = marks(id), i = ms.indexOf(el);
    document.querySelectorAll(`[id="${id}"] .fnback a`).forEach((x, k) => x.classList.toggle('cur', ms.length > 1 && k === i));
  };
  const addBacks = () => document.querySelectorAll('.notes li[id^="n-"], p.endnote').forEach(note => {
    const n = note.querySelector(':scope > a.n[href^="#r-"]');
    if (!n || note.querySelector('.fnback') || !document.getElementById(n.getAttribute('href').slice(1))) return;
    const ms = marks(note.id);
    ms.forEach((m, k) => { if (!m.id) m.id = n.getAttribute('href').slice(1) + '-' + (k + 1); });
    const secs = [...document.querySelectorAll('.sec')].filter(h => !h.closest('.notes'));
    const secOf = m => { let h = null; for (const x of secs) { if (x.compareDocumentPosition(m) & Node.DOCUMENT_POSITION_FOLLOWING) h = x; else break; } return h; };
    const labs = ms.map(m => { const h = secOf(m); return h ? h.textContent.replace(/\s+/g, ' ').trim() : 'text'; });
    // repeated labels get numbers ("text 1, text 2"; "II. Two Men? 1, II. Two Men? 2")
    const cnt = {}, k2 = {}; labs.forEach(l => cnt[l] = (cnt[l] || 0) + 1);
    const out = labs.map(l => cnt[l] > 1 ? `${l} ${k2[l] = (k2[l] || 0) + 1}` : l);
    // a run of one label reads "text 1, 2" / "III. Washer's Bad Hermeneutics 1, 2, 3"
    const shown = out.map((l, k) => k && labs[k] === labs[k - 1] ? l.slice(labs[k].length + 1) : l);
    const bk = document.createElement('span'); bk.className = 'fnback';
    const esc = t => t.replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'})[c]);
    bk.innerHTML = 'back to ' + ms.map((m, k) => `<a href="#${m.id}">${esc(shown[k])}</a>`).join(', ');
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
