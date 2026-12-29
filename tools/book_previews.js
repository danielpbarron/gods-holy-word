// Draws the link preview images of the books, /genesis/ and /espanol/genesis/, for tools/link_previews.py: an open Bible at the
// start of the book, its name and second title filling the left page and its chapters on the right (Daniel 2026-12-29); in a book
// of one chapter, the chapter's first verses. The
// Bible is open as far as the book is into it (open_bible.js), as on the chapters' cards.
//   node book_previews.js <docs folder>    jobs on stdin: [{"path": "/genesis/index.html", "out": "/…/x.jpg", "was": "/…/x.jpg", "at": 0}]
// Changing this file redraws every book's image (it is part of each image's hash).
const { run, ready } = require('./preview_run.js');
const { W, H, PAGE, FONTS, FLAT, NAME, bible } = require('./open_bible.js');

const CSS = FLAT + `
#two .name{position:absolute;left:36px;top:48px;width:${PAGE.w - 78}px;height:434px;display:flex;flex-direction:column;justify-content:center;text-align:center;box-sizing:border-box;padding-bottom:14px}
#two h1{font:300 120px/1.04 "Josefin Sans";margin:0;padding:0;color:#17130e;text-transform:none;letter-spacing:0}
#two h1 span{display:block;white-space:nowrap}#two h1 span+span{margin-top:.02em}
#two .name p{font:300 36px/44px "Josefin Sans";margin:0;color:#5b4a38;text-wrap:balance}
#two .name i{display:block;width:90px;height:2px;margin:14px auto 22px;background:#b98d36}
#two .rows{position:absolute;left:${PAGE.w + 42}px;top:58px;width:${PAGE.w - 78}px;height:426px;overflow:hidden}
#two .row{display:flex;align-items:baseline;gap:14px;height:var(--row);font-family:"Source Serif 4";font-size:21px;line-height:var(--row)}
#two .row b{flex:none;width:34px;text-align:right;font:300 29px/1 "Josefin Sans";color:var(--acc)}
#two .row span{flex:1;min-width:0;overflow:hidden;white-space:nowrap}
#two .rows.few .row{height:auto;margin-bottom:16px;font-size:24px;line-height:33px}#two .rows.few .row span{white-space:normal;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3}
#two .rows.few.four .row span{-webkit-line-clamp:2}
#two .rows.only{height:434px;top:48px;font-size:23px;line-height:31px}#two .rows.only .chapter{font-size:inherit;line-height:inherit;margin:0;padding:0;visibility:visible;animation:none}
#two .rows.only .chapter p,#two .rows.only .chapter .poem{margin-bottom:0}#two .rows.only .chapter .poem{margin-top:0}
#two .rows.few .row b{font-size:40px;width:28px}`;

run({
  width: W, height: H, scale: 2,
  draw: async (page, job, base) => {
    const res = await page.goto(base + job.path, { waitUntil: 'load' });
    if (!res.ok()) throw new Error(`answered ${res.status()}`);
    await page.addStyleTag({ content: CSS });
    await page.evaluate(async NAME => {
      const el = (tag, cls, ...inside) => { const e = document.createElement(tag); e.className = cls; e.append(...inside); return e; };
      document.querySelectorAll('.bookpg sup').forEach(x => x.remove());
      const words = s => document.querySelector(s)?.textContent.trim() || '', name = words('h1.book'), sub = words('p.sub');
      const h1 = el('h1', ''), left = el('div', 'name', h1), rows = el('div', 'rows'), two = el('div', '');
      // "1" and "Corinthians" on lines of their own; Song / of Songs
      const m = name.match(/^(\d) (.+)$/) || name.match(/^(\S+) (.+)$/);
      for (const l of m ? m.slice(1) : [name]) h1.append(el('span', '', l));
      if (sub) left.append(el('i', ''), el('p', '', sub));
      const list = [...document.querySelectorAll('.chs a')];
      if (list.length === 1) {
        const d = new DOMParser().parseFromString(await (await fetch(list[0].href + 'index.html')).text(), 'text/html'), verses = d.querySelector('article.chapter');
        verses.querySelectorAll('sup.fn, p.h').forEach(x => x.remove()); rows.classList.add('only'); rows.append(verses);
      } else for (const a of list.slice(0, 12)) rows.append(el('div', 'row', el('b', '', a.querySelector('span').textContent), el('span', '', a.querySelector('em').textContent)));
      if (list.length > 1 && list.length < 6) rows.classList.add('few');
      if (list.length === 4 || list.length === 5) rows.classList.add('four');
      if (list.length > 5) rows.style.setProperty('--row', Math.min(46, 426 / Math.min(12, list.length)) + 'px');
      two.id = 'two'; two.append(el('div', 'head l', NAME[document.documentElement.lang]), el('div', 'head r', name), left, rows);
      document.body.replaceChildren(two);
    }, NAME);
    await ready(page, FONTS);
    await page.evaluate(() => {
      const h = document.querySelector('#two h1'), box = h.clientWidth;
      for (let s = 120; s > 40 && [...h.children].some(x => x.scrollWidth > box); s -= 2) h.style.fontSize = s + 'px';
      // each line as many whole words as fit
      for (const s of document.querySelectorAll('.rows .row span')) {
        const w = s.textContent.replace(/…$/, '').split(' ');
        while ((s.scrollWidth > s.clientWidth || s.scrollHeight > s.clientHeight + 4) && w.length > 1) { w.pop(); s.textContent = w.join(' ').replace(/[\s,;:.–—“‘«¿¡]+$/, '') + '…'; }
      }
    });
    return bible(page, job.at);
  },
});
