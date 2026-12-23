// Draws the link preview images for tools/link_previews.py: opens each built page in light mode, photographs the top of it,
// and lays the picture on an empty desk as a printed sheet that runs off the bottom edge (Daniel's style, 2026-12-22).
//   node link_previews_shoot.js <docs folder>     jobs on stdin: [{"path": "/atc/lordisaman/index.html", "out": "/…/x.jpg", "was": "/…/old.jpg"}]
// "was" is the page's last picture, if it has one.
// Changing this file redraws every image (it is part of each image's hash).
const fs = require('fs'), http = require('http'), path = require('path');
const { chromium } = require('playwright');

const W = 1200, H = 630;
const SHEET = { left: 90, top: 56, border: 22 };        // desk to the left/right and above; white paper around the page
// Width a page is opened at: 840 keeps the full-width layout and is large enough to read in a chat. The welcome page, at the
// bare address, is opened wider, so that the photo, the title and the whole subtitle fit; "#welcome" keeps it from going on
// to the home page.
const pageW = p => p === '/index.html' ? 1240 : 840, opened = p => p === '/index.html' ? p + '#welcome' : p;
const shotW = W - 2 * SHEET.left - 2 * SHEET.border, shotH = H - SHEET.top - SHEET.border;
const FONTS = ['600 16px "Source Sans 3"', '400 16px "Source Sans 3"', '400 16px "Source Serif 4"', '600 24px "Josefin Sans"', '300 40px "Josefin Sans"'];

const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json',
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.gif': 'image/gif', '.webp': 'image/webp',
  '.svg': 'image/svg+xml', '.ttf': 'font/ttf' };

const sheet = png => `<!DOCTYPE html><style>
body{margin:0;width:${W}px;height:${H}px;overflow:hidden;background:#f0f0ee;position:relative}
div{position:absolute;left:${SHEET.left}px;top:${SHEET.top}px;width:${shotW}px;height:${H}px;padding:${SHEET.border}px;background:#fff;
 box-shadow:0 1px 3px rgba(0,0,0,.14),0 6px 26px rgba(0,0,0,.13)}
img{display:block;width:${shotW}px;height:auto}
</style><div><img src="data:image/png;base64,${png.toString('base64')}"></div>`;

(async () => {
  const docs = path.resolve(process.argv[2]), jobs = JSON.parse(fs.readFileSync(0, 'utf8'));
  const server = http.createServer((q, r) => {
    const f = path.join(docs, decodeURIComponent(q.url.split('?')[0]));
    if (!f.startsWith(docs + path.sep) || !fs.existsSync(f) || !fs.statSync(f).isFile()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(r);
  });
  await new Promise(ok => server.listen(0, '127.0.0.1', ok));
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch({
    args: ['--font-render-hinting=none', '--disable-lcd-text', '--disable-partial-raster', '--disable-skia-runtime-opts'] });
  const contexts = {};   // one per page width; each keeps its own font cache
  const context = w => contexts[w] = contexts[w] || (async () => {
    const c = await browser.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: shotW / w, colorScheme: 'light', reducedMotion: 'reduce' });
    // Only our own files and the site's fonts: embedded players and the like would make pictures differ from run to run
    await c.route(u => u.origin !== base && !/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname), r => r.abort());
    return c;
  })();
  const desk = await (await browser.newContext({ viewport: { width: W, height: H } })).newPage();
  let next = 0, done = 0, deskFree = Promise.resolve(); const failed = [];

  // Now and then the letters' edges come out a hair different for no reason. A picture that isn't the same as the page's last
  // one is therefore drawn a second time, so that git doesn't fill up with copies that look alike.
  const draw = async job => {
    const w = pageW(job.path), was = job.was && fs.readFileSync(job.was);
    let jpg;
    for (let i = 0; i < 2 && !(jpg && (!was || jpg.equals(was))); i++) {
      const page = await (await context(w)).newPage();
      try { jpg = await drawOn(page, job, w); } finally { await page.close(); }
    }
    fs.writeFileSync(job.out, jpg);
  };
  const drawOn = async (page, job, w) => {
    const res = await page.goto(base + opened(job.path), { waitUntil: 'load' });
    if (!res.ok()) throw new Error(`answered ${res.status()}`);
    const missing = await page.evaluate(async fonts => {
      const bad = [];
      for (const f of fonts) { const got = await document.fonts.load(f).catch(() => []); if (!got.length) bad.push(f); }
      await document.fonts.ready;
      // draw the page afresh, so nothing painted before the fonts came is reused
      document.documentElement.style.display = 'none'; document.body.offsetHeight; document.documentElement.style.display = '';
      await new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok)));
      return bad;
    }, FONTS);
    if (missing.length) throw new Error('fonts did not load: ' + missing.join(', '));
    const png = await page.screenshot({ clip: { x: 0, y: 0, width: w, height: Math.ceil(shotH * w / shotW) }, animations: 'disabled' });
    const turn = deskFree.then(async () => {
      await desk.setContent(sheet(png));
      await desk.evaluate(() => document.querySelector('img').decode());
      return desk.screenshot({ type: 'jpeg', quality: 82 });
    });
    deskFree = turn.catch(() => {});
    return turn;
  };
  const worker = async () => {
    while (next < jobs.length) {
      const job = jobs[next++];
      try { await draw(job); } catch (e) {
        try { await draw(job); } catch (e2) { failed.push(`${job.path}: ${e2.message.split('\n')[0]}`); }
      }
      if (++done % 25 === 0 || done === jobs.length) console.log(`drawn ${done} of ${jobs.length}`);
    }
  };
  await Promise.all(Array.from({ length: Math.min(4, jobs.length) }, worker));
  await browser.close(); server.close();
  if (failed.length) { console.error('Not drawn:\n' + failed.join('\n')); process.exit(1); }
})();
