// Draws the link preview images of the chapters for tools/link_previews.py: an open Bible turned to the page the chapter begins
// on (Daniel 2026-12-28). It is open as far as the chapter is into the Bible: hardly any pages on the left at Genesis 1,
// hardly any on the right at Revelation 22.
//   node chapter_previews.js <docs folder>    jobs on stdin: [{"path": "/john/3/index.html", "out": "/…/x.jpg", "was": "/…/x.jpg",
//                                             "at": 0.86, "then": ["/john/4/index.html"]}]
// "at" is how far into the Bible the chapter is, 0 to 1; "then" the chapters after it, for a chapter too short to fill both pages.
// Changing this file redraws every chapter's image (it is part of each image's hash).
const { run, ready } = require('./preview_run.js');
const W = 1200, H = 630, PAGE = { w: 540, h: 520, top: 76 };      // one page of the book, and where its top is when it lies flat
const FONTS = ['400 16px "Source Sans 3"', '600 16px "Source Sans 3"', '400 16px "Source Serif 4"', '300 40px "Josefin Sans"', '600 40px "Josefin Sans"'];

const CSS = `
html,body{margin:0;padding:0;background:none!important}
#two{position:relative;width:${2 * PAGE.w}px;height:${PAGE.h}px;overflow:hidden;background:#fdf9ee;color:#17130e;--acc:#1f4597;--mute:#5b4a38}
#two .head{position:absolute;top:19px;font:600 15px/1 "Josefin Sans";letter-spacing:.08em;color:#6b5a45}
#two .head.l{left:36px}#two .head.r{right:36px}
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
    await page.evaluate(async then => {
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
      two.append(el('div', 'head l', document.querySelector('.brand').textContent), el('div', 'head r', title), flow);
      document.body.replaceChildren(two);
    }, job.then || []);
    await ready(page, FONTS);
    await page.evaluate(() => { for (const h of document.querySelectorAll('.flow h1')) for (let s = 58; s > 30 && h.scrollWidth > h.clientWidth; s -= 2) h.style.fontSize = s + 'px'; });
    const flat = await page.locator('#two').screenshot({ animations: 'disabled' });
    await page.evaluate(paint, { png: flat.toString('base64'), at: job.at, W, H, PAGE });
    return page.screenshot({ type: 'jpeg', quality: 84, scale: 'css' });
  },
});

// Runs in the browser: bends the flat pages into an open book, one narrow strip at a time, and draws the rest of it around them.
async function paint({ png, at, W, H, PAGE }) {
  const img = new Image(); img.src = 'data:image/png;base64,' + png; await img.decode();
  const S = 2, c = document.createElement('canvas'); c.width = W * S; c.height = H * S; c.style.cssText = `display:block;width:${W}px;height:${H}px`;
  const g = c.getContext('2d'); g.scale(S, S); g.imageSmoothingQuality = 'high';
  const mid = W / 2, { w, h, top } = PAGE;
  const thick = [6 + 32 * at, 6 + 32 * (1 - at)];                       // the pages under the left and the right side
  // how high the paper stands u of the way from the middle of the book to its outer edge
  const high = (side, u) => (thick[side] + 13) * (1 - Math.exp(-u * 13)) - 9 * u * u;
  const X = (side, u, out = 0) => mid + (side ? 1 : -1) * (u * w + out * u);
  const sheet = (side, down, out) => {                                 // the outline of one sheet, "down" of the way to the bottom of the pile
    const p = new Path2D(), N = 60, y = u => -high(side, u) * (1 - down);
    for (let i = 0; i <= N; i++) p.lineTo(X(side, i / N, out), top + y(i / N));
    for (let i = N; i >= 0; i--) p.lineTo(X(side, i / N, out), top + h + y(i / N));
    p.closePath(); return p;
  };
  const line = (x0, y0, x1, y1, stops) => { const l = g.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, k]) => l.addColorStop(o, k)); return l; };

  g.fillStyle = line(0, 0, 0, H, [[0, '#e3ebf5'], [1, '#d3deec']]); g.fillRect(0, 0, W, H);      // the desk of the note card (note_card.html)
  // the cover, lying open
  const fan = thick.map(t => t * .55), L = mid - w - fan[0] - 13, R = mid + w + fan[1] + 13, T = top - 13, B = top + h + 13;
  g.save(); g.shadowColor = 'rgba(35,48,70,.5)'; g.shadowBlur = 34 * S; g.shadowOffsetY = 12 * S;
  g.fillStyle = line(L, T, R, B, [[0, '#4f281b'], [.5, '#3a1a11'], [1, '#2a110a']]); g.beginPath(); g.roundRect(L, T, R - L, B - T, 12); g.fill(); g.restore();
  g.strokeStyle = 'rgba(214,168,82,.55)'; g.lineWidth = 1.2; g.beginPath(); g.roundRect(L + 5, T + 5, R - L - 10, B - T - 10, 8); g.stroke();
  g.fillStyle = line(mid - 34, 0, mid + 34, 0, [[0, 'rgba(0,0,0,0)'], [.5, 'rgba(0,0,0,.55)'], [1, 'rgba(0,0,0,0)']]); g.fillRect(mid - 34, T, 68, B - T);

  for (const side of [0, 1]) {
    const n = Math.max(3, Math.round(thick[side] / 1.7));              // the gilt edges of the pages underneath
    for (let i = n; i > 0; i--) {
      const p = sheet(side, i / n, fan[side] * i / n);
      if (i === n) { g.save(); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 9 * S; g.shadowOffsetY = 3 * S; g.fillStyle = '#a97f34'; g.fill(p); g.restore(); }
      g.fillStyle = i % 2 ? '#e2c47a' : '#c29a48'; g.fill(p); g.strokeStyle = 'rgba(110,76,22,.45)'; g.lineWidth = .5; g.stroke(p);
    }
    const page = sheet(side, 0, 0);
    g.save(); g.clip(page);
    g.fillStyle = '#fdf9ee'; g.fill(page);
    const k = img.width / (2 * w);
    for (let x = 0; x < w; x += .5) {                                  // strips one canvas pixel wide
      const u = (side ? x + .25 : w - x - .25) / w, from = (side ? w + x : x) * k;
      g.drawImage(img, from, 0, .5 * k, img.height, (side ? mid : mid - w) + x, top - high(side, u), .5, h);
    }
    // light and shadow: dark in the fold, bright where the paper rises to the light, a little darker toward the outer edge
    const s = side ? 1 : -1, d = side ? 1 : 1.12;
    g.fillStyle = line(mid, 0, mid + s * w, 0, [[0, `rgba(66,42,16,${.6 * d})`], [.018, `rgba(76,50,20,${.36 * d})`], [.05, `rgba(92,64,28,${.17 * d})`], [.11, `rgba(110,80,40,${.06 * d})`],
      [.2, 'rgba(120,90,50,0)'], [.62, 'rgba(120,90,50,0)'], [1, 'rgba(112,82,42,.15)']]);
    g.fillRect(mid - w, 0, 2 * w, H);
    g.restore();
    g.strokeStyle = 'rgba(120,92,50,.55)'; g.lineWidth = .7; g.stroke(page);
  }
  document.body.replaceChildren(c);
}
