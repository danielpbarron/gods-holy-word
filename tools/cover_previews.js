// Draws the link preview images of the lists of books, /english/ and /espanol/, for tools/link_previews.py: the closed Bible of
// the note groups' card (tools/note_card.html) without its sticky note (Daniel 2026-12-29). The cover has the site's name in
// the page's language.
//   node cover_previews.js <docs folder>    jobs on stdin: [{"path": "/english/index.html", "out": "/…/x.jpg", "was": "/…/x.jpg"}]
// Changing this file or note_card.html redraws them (both are part of each image's hash).
const fs = require('fs'), path = require('path');
const { run, ready } = require('./preview_run.js');
const NAME = { en: 'God’s Holy Word', es: 'La Santa Palabra de Dios' };
const card = fs.readFileSync(path.join(__dirname, 'note_card.html'), 'utf8');

run({
  width: 1200, height: 630, scale: 2,
  draw: async (page, job, base, plain) => {
    await page.goto(base + job.path);
    const name = NAME[await page.evaluate(() => document.documentElement.lang)];
    if (!name) throw new Error('no name for the cover in this page\'s language');
    await page.goto(base + plain);
    await page.setContent(card, { waitUntil: 'load' });
    await ready(page, ['600 66px "Cormorant SC"']);
    await page.evaluate(name => {
      document.getElementById('sticky').remove();
      const t = document.getElementById('title'), fits = s => { t.textContent = s; return t.getComputedTextLength() <= 580; };
      if (fits(name)) return;
      // two lines, as even as they can be
      const w = name.split(' '), wide = s => { t.textContent = s; return t.getComputedTextLength(); };
      const cuts = w.slice(1).map((_, i) => [w.slice(0, i + 1).join(' '), w.slice(i + 1).join(' ')]);
      const lines = cuts.sort((a, b) => Math.max(...a.map(wide)) - Math.max(...b.map(wide)))[0];
      t.textContent = '';
      lines.forEach((s, i) => {
        const l = document.createElementNS('http://www.w3.org/2000/svg', 'tspan');
        l.setAttribute('x', t.getAttribute('x')); l.setAttribute('dy', i ? 70 : 0); l.textContent = s; t.append(l);
      });
    }, name);
    return page.screenshot({ type: 'jpeg', quality: 86, scale: 'css' });
  },
});
