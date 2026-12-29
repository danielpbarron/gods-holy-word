// Draws the link preview images of the chapters for tools/link_previews.py: an open Bible turned to the page the chapter begins
// on (Daniel 2026-12-28). It is open as far as the chapter is into the Bible: hardly any pages on the left at Genesis 1,
// hardly any on the right at Revelation 22.
//   node chapter_previews.js <docs folder>    jobs on stdin: [{"path": "/john/3/index.html", "out": "/…/x.jpg", "was": "/…/x.jpg",
//                                             "at": 0.86, "then": ["/john/4/index.html"]}]
// "at" is how far into the Bible the chapter is, 0 to 1; "then" the chapters after it, for a chapter too short to fill both pages.
// The book itself is drawn by open_bible.js. Changing either file redraws every chapter's image (it is part of each image's hash).
const { run, ready } = require('./preview_run.js');
const { W, H, PAGE, FONTS, FLAT, NAME, bible } = require('./open_bible.js');

const CSS = FLAT + `
#two .flow{position:absolute;left:36px;top:48px;width:${2 * PAGE.w - 72}px;height:434px;columns:2;column-gap:84px;column-fill:auto;font-size:23px;line-height:31px}
#two .flow h1{font:300 58px/62px "Josefin Sans";text-align:center;margin:4px 0 0;padding:0 0 12px;white-space:nowrap;color:#17130e;text-transform:none;letter-spacing:0}
#two .chapter{font-size:inherit;line-height:inherit;margin:0;padding:0;max-width:none;visibility:visible;animation:none}
#two .chapter+.chapter{margin-top:14px}
#two .chapter p{margin-bottom:7px;orphans:1;widows:1}
#two .chapter .poem{margin-bottom:8px}
#two .chapter .chnum.long{margin-right:18px}#two .chapter .chnum.long.pc{margin-right:44px}`;

run({
  width: W, height: H, scale: 2,
  draw: async (page, job, base) => {
    const res = await page.goto(base + job.path, { waitUntil: 'load' });
    if (!res.ok()) throw new Error(`answered ${res.status()}`);
    await page.addStyleTag({ content: CSS });
    await page.evaluate(async ({ then, NAME }) => {
      const el = (tag, cls, text) => { const e = document.createElement(tag); e.className = cls; if (text) e.textContent = text; return e; };
      const take = d => {
        d.querySelectorAll('h1.book sup, article.chapter sup.fn').forEach(x => x.remove());      // footnote markers: too small to read here
        const verses = d.querySelector('article.chapter'), n = verses.dataset.page.match(/\d+$/)[0];
        for (const v of verses.querySelectorAll('span.v')) if (v.nextSibling?.nodeType === 3) v.nextSibling.data = v.nextSibling.data.replace(/^ /, '\u00a0');      // no verse number alone at the end of a line
        if (n > 99) verses.querySelector('.chnum').classList.add('long');
        return { book: d.querySelector('h1.book').textContent.trim().replace(/\s\d+$/, ''), n, verses };
      };
      const list = [take(document)];
      for (const u of then) list.push(take(new DOMParser().parseFromString(await (await fetch(u)).text(), 'text/html')));
      const two = el('div', ''), flow = el('div', 'flow'), title = `${list[0].book} ${list[0].n}`; two.id = 'two';
      list.forEach((c, i) => {
        if (!i || c.book !== list[i - 1].book) flow.append(el('h1', '', i ? c.book : title));
        flow.append(c.verses);
      });
      two.append(el('div', 'head l', NAME[document.documentElement.lang]), el('div', 'head r', title), flow);
      document.body.replaceChildren(two);
    }, { then: job.then || [], NAME });
    await ready(page, FONTS);
    await page.evaluate(() => { for (const h of document.querySelectorAll('.flow h1')) for (let s = 58; s > 30 && h.scrollWidth > h.clientWidth; s -= 2) h.style.fontSize = s + 'px'; });
    return bible(page, job.at);
  },
});
