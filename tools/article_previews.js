// Draws the link preview images of the articles, and of the Articles page, for tools/link_previews.py: the front page of a
// newspaper with the article's title as its headline (Daniel 2026-12-28). The words under it are the article's own opening.
//   node article_previews.js <docs folder>    jobs on stdin: [{"path": "/atc/lordisaman/index.html", "out": "/…/x.jpg", "was": "/…/x.jpg"}]
// Changing this file redraws every article's image (it is part of each image's hash).
const { run, ready } = require('./preview_run.js');
const W = 1200, H = 630;
const FONTS = ['700 60px "UnifrakturCook"', '900 60px "Playfair Display"', '400 20px "Source Serif 4"', '700 20px "Source Serif 4"', '600 16px "Source Sans 3"'];
const LINK = 'https://fonts.googleapis.com/css2?family=UnifrakturCook:wght@700&family=Playfair+Display:ital,wght@0,700;0,900;1,400&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,700;1,8..60,400&family=Source+Sans+3:wght@600&family=Noto+Serif+Hebrew:wght@400;700&display=block';

const CSS = `*{box-sizing:border-box;margin:0;padding:0}
body{width:${W}px;height:${H}px;overflow:hidden;position:relative;background:linear-gradient(#e3ebf5,#d3deec);color:#1b1916;font-family:"Source Serif 4","Noto Serif Hebrew",serif}
.sheet{position:absolute;left:56px;top:28px;width:1088px;height:760px;transform:rotate(-1deg);transform-origin:50% 40%;background:#f3efe4;box-shadow:0 1px 2px #0004,0 10px 34px #23304680}
.sheet.b{transform:rotate(.5deg);background:#e6e1d3}.sheet.c{transform:rotate(-1.9deg);background:#ebe6d9}
.sheet.a{padding:14px 34px 0;background:linear-gradient(90deg,#0000 49.2%,#5a4a2a1c 49.9%,#fff8 50.2%,#0000 51.5%),linear-gradient(100deg,#f6f2e8,#efeadd)}
.name{font:700 60px/66px UnifrakturCook;text-align:center;white-space:nowrap}
.line{display:flex;justify-content:space-between;gap:20px;border-top:3px solid;border-bottom:1px solid;margin-top:5px;padding:4px 2px 5px;font:600 16px/20px "Source Sans 3";white-space:nowrap}
h1{font:900 100px/1.04 "Playfair Display","Noto Serif Hebrew",serif;text-align:center;text-wrap:balance;margin:9px 0 0;letter-spacing:-.01em}
.deck{font:italic 400 29px/34px "Playfair Display","Noto Serif Hebrew",serif;text-align:center;text-wrap:balance;margin-top:5px}
.flow{margin-top:14px;padding-top:12px;border-top:1px solid;height:460px;columns:3;column-gap:32px;column-rule:1px solid #1b191666;column-fill:auto;font-size:20px;line-height:26px;text-align:justify;hyphens:auto;hyphenate-limit-chars:6 3 3;overflow-wrap:anywhere;overflow:hidden}
.flow p{text-indent:1.2em}.flow p.first,.flow h2+p{text-indent:0}
.flow p.first.cap::first-letter{float:left;font:900 74px/60px "Playfair Display";padding:5px 7px 0 0}
.flow .q{text-indent:0;margin:6px 0 6px;padding-left:12px;border-left:3px solid #1b191699}
.flow h2{font:900 23px/27px "Playfair Display","Noto Serif Hebrew",serif;text-align:left;margin:9px 0 5px;hyphens:manual;break-after:avoid}
.flow .from{font-weight:700;text-indent:0;margin-top:6px}
.flow .li{text-indent:-.9em;padding-left:.9em;text-align:left}
.flow img{display:block;width:100%;max-height:270px;object-fit:cover;object-position:50% 25%;filter:grayscale(1) contrast(1.08);margin-bottom:9px}
.few .flow{columns:1;text-align:center;font-size:27px;line-height:36px;padding-top:18px}.few .flow p{text-indent:0}.few .flow h2{text-align:center;font-size:29px;line-height:36px}
.few .flow img{width:auto;max-width:100%;max-height:300px;margin:0 auto 9px}`;

run({
  width: W, height: H, scale: 1.5,
  draw: async (page, job, base, plain) => {
    await page.goto(base + plain);
    await page.evaluate(build, { path: job.path, LINK, CSS });
    await ready(page, FONTS);
    await page.evaluate(fit);
    return page.screenshot({ type: 'jpeg', quality: 84, scale: 'css', animations: 'disabled' });
  },
});

// Runs in the browser: reads the article and lays its beginning out as a front page
async function build({ path, LINK, CSS }) {
  const res = await fetch(path); if (!res.ok) throw new Error(`answered ${res.status}`);
  const d = new DOMParser().parseFromString(await res.text(), 'text/html');
  document.documentElement.lang = d.documentElement.lang || 'en';
  const at = document.createElement('base'); at.href = path;
  const css = document.createElement('style'); css.textContent = CSS;
  const font = document.createElement('link'); font.rel = 'stylesheet'; font.href = LINK;
  document.head.append(at, css, font);
  await new Promise((ok, no) => { font.onload = ok; font.onerror = () => no(new Error('the fonts did not load')); });

  const clean = s => s.replace(/\s+/g, ' ').trim(), el = (tag, cls, text) => { const e = document.createElement(tag); e.className = cls; if (text) e.textContent = text; return e; };
  const main = d.querySelector('main'); main.querySelectorAll('sup, script, style, audio, video, iframe, form, button, .notes, .toc, .correction, .trackbacks, .endnote, .tl').forEach(x => x.remove());
  const h1 = main.querySelector('h1.book'), title = clean(h1.textContent) || clean(d.title).split(' · ')[0];
  const by = clean(main.querySelector('.crumbs')?.textContent || ''), sub = clean(main.querySelector('p.sub')?.textContent || '');
  // the byline as it stands, with a date at its end set apart on the right
  const parts = by.split(' · '), date = parts.length > 1 && /\d{4}$/.test(parts.at(-1)) ? parts.pop() : '';
  const body = main.querySelector('.body') || main, blocks = [];
  const few = clean(body.textContent).length < 900;      // a page of videos, a song: hardly any words
  const BLOCK = 'address,article,blockquote,center,div,dd,dl,dt,figure,h1,h2,h3,h4,h5,h6,hr,li,ol,p,pre,section,table,tbody,td,th,tr,ul';
  let run = null;
  // the top lines of a printed e-mail: only who wrote it stays, so nobody takes the words for Darwin's; the addresses go
  const MAIL = /^(from|sent|to|cc|date|subject):/i;
  const close = () => {
    const t = run ? clean(run.textContent) : '';
    if (MAIL.test(t) && (t.length < 60 || t.includes('@'))) {
      const from = t.match(/\bfrom:(.*?)(?=\b(?:sent|to|cc|date|subject):|$)/i);
      if (from) blocks.push(el('p', 'from', 'From: ' + (clean(from[1].replace(/\S*@\S*/g, '').replace(/[<>"“”()[\]]|mailto:/g, '')) || 'a reader')));
    } else if (t) blocks.push(run);
    run = null;
  };
  const add = (node, kind, wrap) => {      // the words of a block, keeping only what is bold or italic
    if (!run) run = el(kind === 'h2' ? 'h2' : 'p', kind === 'h2' ? '' : kind);
    let to = run; if (wrap && kind !== 'h2') to = run.appendChild(document.createElement(wrap));
    to.append(node.data.replace(/\s+/g, ' '));
  };
  const walk = (n, kind, wrap) => {
    for (const x of n.childNodes) {
      if (x.nodeType === 3) { add(x, kind, wrap); continue; }
      if (x.nodeType !== 1) continue;
      if (x.matches('br')) { if (few || x.nextElementSibling?.matches('br') && !clean(x.nextSibling?.data || '')) close(); else if (run) run.append(' '); continue; }
      const block = x.matches(BLOCK) || x.matches('.big,.bigblock'), head = x.matches('h1,h2,h3,h4,h5,.sec,.big,.bigblock');
      if (block) close();
      walk(x, head ? 'h2' : x.matches('blockquote') ? 'q' : x.matches('li') ? 'li' : kind, x.matches('b,strong') ? 'b' : x.matches('i,em') ? 'i' : wrap);
      if (block) close();
    }
  };
  walk(body, ''); close();
  // a photograph of the article's own, if it has one of some size
  let photo = null;
  for (const i of [...body.querySelectorAll('img')].slice(0, 6)) {
    const p = new Image(); p.src = new URL(i.getAttribute('src'), new URL(path, location.href)).href;
    if (await p.decode().then(() => p.naturalWidth >= 180 && p.naturalHeight >= 130 && p.naturalWidth / p.naturalHeight < 2.6, () => false)) { photo = p; break; }
  }
  const a = el('div', 'sheet a'), line = el('div', 'line'), flow = el('div', 'flow');
  line.append(el('span', '', parts.join(' · ') || 'holygods.org'), el('span', '', date || (by ? 'holygods.org' : '')));
  a.append(el('div', 'name', "God's Holy Word"), line, el('h1', '', title)); if (sub) a.append(el('p', 'deck', sub));
  if (photo) flow.append(photo);
  let n = 0; for (const b of blocks) { flow.append(b); if ((n += b.textContent.length) > 3000) break; }
  const first = blocks[0]; if (first?.tagName === 'P' && !first.className) { first.className = 'first'; if (!few && first.textContent.trim().length > 140 && /^\s*[A-Z][a-z ]/.test(first.textContent)) first.classList.add('cap'); }
  if (blocks.length || photo) a.append(flow);
  document.body.className = blocks.length || photo ? few ? 'few' : '' : 'few bare';
  document.body.append(el('div', 'sheet b'), el('div', 'sheet c'), a);
}

// The headline as large as fits: one line if it can be large there, else two or three
function fit() {
  const h = document.querySelector('h1'), few = document.body.classList.contains('few'), bare = document.body.classList.contains('bare'), box = h.parentElement.clientWidth - 68;
  const lines = s => { h.style.fontSize = s + 'px'; return Math.round(h.offsetHeight / (s * 1.04)); };
  const wide = () => { const r = document.createRange(); r.selectNodeContents(h); return h.scrollWidth <= box + 1; };
  const largest = (n, max, min) => { for (let s = max; s >= min; s -= 2) if (lines(s) <= n && wide()) return s; };
  const one = bare ? 0 : largest(1, few ? 150 : 118, 66), two = one ? 0 : largest(2, bare ? 210 : few ? 112 : 84, 50);
  if (!one && !two) largest(3, 60, 30) || lines(30);
  const line = document.querySelector('.line'); for (let s = 16; s > 11 && line.scrollWidth > line.clientWidth; s -= .5) line.style.fontSize = s + 'px';
}
