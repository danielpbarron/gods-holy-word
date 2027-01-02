// Draws frames: node render.js jobs.json   (jobs: {html, w, h, frames: [[file, {group: svg}], ...]}); several pages at once
const { chromium } = require('playwright'), fs = require('fs');
(async () => {
  const j = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), n = Math.min(4, j.frames.length), b = await chromium.launch();
  const html = `<link rel="stylesheet" href="${j.fonts}"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="${j.w}" height="${j.h}" viewBox="${j.box}" preserveAspectRatio="none" style="display:block">${j.svg}</svg>`;
  let i = 0;
  await Promise.all(Array.from({ length: n }, async () => {
    const p = await b.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: 1 });
    await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
    const bad = await p.evaluate(f => f.filter(x => !document.fonts.check(x)), j.faces); if (bad.length) throw new Error('font missing: ' + bad);
    while (i < j.frames.length) {
      const [file, parts] = j.frames[i++];
      await p.evaluate(parts => { for (const k in parts) document.getElementById(k).innerHTML = parts[k]; }, parts);
      await p.screenshot({ path: file, animations: 'disabled', omitBackground: !!j.clear });
    }
  }));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
