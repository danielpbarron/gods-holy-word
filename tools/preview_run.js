// What tools/chapter_previews.js and tools/article_previews.js share: serve docs/, open a browser, and draw every job, a few at a time.
// Jobs come on stdin: [{"path": "/john/3/index.html", "out": "/…/x.jpg", "was": "/…/x.jpg", …}]; "was" is the page's last picture, if it has one.
// Changing this file redraws both kinds of picture (it is part of their hash).
const fs = require('fs'), http = require('http'), path = require('path');
const { chromium } = require('playwright');
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.json': 'application/json', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
  '.png': 'image/png', '.gif': 'image/gif', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.ttf': 'font/ttf' };
const PLAIN = '/a-plain-page';      // an empty page of our own address, to build a picture on

// draw(page, job, base, plain) gives back a JPEG; page is a new page of the size and scale asked for
exports.run = async ({ width, height, scale, draw }) => {
  const docs = path.resolve(process.argv[2]), jobs = JSON.parse(fs.readFileSync(0, 'utf8')), failed = [];
  const server = http.createServer((q, r) => {
    const url = q.url.split('?')[0], f = path.join(docs, decodeURIComponent(url));
    if (url === PLAIN) { r.writeHead(200, { 'Content-Type': TYPES['.html'] }); return r.end('<!DOCTYPE html><title></title><body>'); }
    if (!f.startsWith(docs + path.sep) || !fs.existsSync(f) || !fs.statSync(f).isFile()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(r);
  });
  await new Promise(ok => server.listen(0, '127.0.0.1', ok));
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch({ args: ['--font-render-hinting=none', '--disable-lcd-text', '--disable-partial-raster', '--disable-skia-runtime-opts'] });
  const context = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: scale, colorScheme: 'light', reducedMotion: 'reduce' });
  // Our own files, without the scripts, and the fonts: nothing else can make a picture differ from run to run
  await context.route(u => /\.js$/.test(u.pathname) || u.origin !== base && !/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname), r => r.abort());
  const once = async job => {
    const page = await context.newPage();
    try { return await draw(page, job, base, PLAIN); } finally { await page.close(); }
  };
  let next = 0, done = 0;
  const worker = async () => {
    while (next < jobs.length) {
      const job = jobs[next++], was = job.was && fs.readFileSync(job.was); let jpg, wrong;
      // twice when it isn't the same as the last picture: now and then the letters' edges come out a hair different (link_previews_shoot.js)
      for (let i = 0; i < 2 && !(jpg && (!was || jpg.equals(was))); i++) try { jpg = await once(job); } catch (e) { wrong = e; }
      if (jpg) fs.writeFileSync(job.out, jpg); else failed.push(`${job.path}: ${wrong.message.split('\n')[0]}`);
      if (++done % 50 === 0 || done === jobs.length) console.log(`drawn ${done} of ${jobs.length}`);
    }
  };
  await Promise.all(Array.from({ length: Math.min(4, jobs.length) }, worker));
  await browser.close(); server.close();
  if (failed.length) { console.error('Not drawn:\n' + failed.join('\n')); process.exit(1); }
};

// Waits for the fonts (as in CSS: '400 16px "Source Serif 4"') and for the pictures of the page; an error if a font doesn't come.
exports.ready = async (page, fonts) => {
  const missing = await page.evaluate(async fonts => {
    const bad = [];
    for (const f of fonts) { const got = await document.fonts.load(f).catch(() => []); if (!got.length) bad.push(f); }
    await document.fonts.ready;
    await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
    await new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok)));
    return bad;
  }, fonts);
  if (missing.length) throw new Error('fonts did not load: ' + missing.join(', '));
};
