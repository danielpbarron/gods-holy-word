// For tools/note_card.py: photographs tools/note_card.html (the Bible with the empty note) and draws every letter of the
// handwriting once, large. Writes art.png, font.json and font.gray (one byte a pixel) into the folder given.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2], browser = await chromium.launch();
  const page = await (await browser.newContext({ viewport: { width: 1200, height: 630 }, ignoreHTTPSErrors: true })).newPage();
  await page.goto('file://' + path.join(__dirname, 'note_card.html'));
  await page.evaluate(() => Promise.all([document.fonts.load('66px "Cormorant SC"', 'God’s'), document.fonts.ready]));
  await page.screenshot({ path: path.join(out, 'art.png') });
  // Caveat has Latin and Russian letters, Mynerve Greek, Playpen Sans Hebrew Hebrew; all are handwriting (Google Fonts, OFL)
  await page.setContent('<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&family=Mynerve&family=Playpen+Sans+Hebrew:wght@400&display=block" rel="stylesheet">', { waitUntil: 'load' });
  const font = await page.evaluate(async () => {
    const SIZE = 84, range = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => String.fromCodePoint(a + i)).join('');
    const sets = [['600 84px Caveat', range(0x21, 0x7e) + range(0xa1, 0xac) + range(0xae, 0x17f) + '–—‘’“”„…•' + range(0x410, 0x44f) + 'Ёё'],
      ['84px Mynerve', 'ΆΈΉΊΌΎΏ' + range(0x391, 0x3a1) + range(0x3a3, 0x3ce) + 'ΐ'], ['66px "Playpen Sans Hebrew"', range(0x5d0, 0x5ea)]];
    const c = document.createElement('canvas'); c.width = c.height = 260;
    const x = c.getContext('2d', { willReadFrequently: true }), glyphs = {}, bytes = [];
    for (const [f, chars] of sets) {
      if (!(await document.fonts.load(f, chars)).length) throw new Error('font not loaded: ' + f);
      x.font = f; x.fillStyle = '#000';
      for (const ch of chars) {
        x.clearRect(0, 0, 260, 260); x.fillText(ch, 80, 160);
        const d = x.getImageData(0, 0, 260, 260).data; let l = 260, r = -1, t = 260, b = -1;
        for (let i = 0; i < 260 * 260; i++) if (d[i * 4 + 3] > 8) { const px = i % 260, py = (i / 260) | 0; l = Math.min(l, px); r = Math.max(r, px); t = Math.min(t, py); b = Math.max(b, py); }
        if (r < 0) continue;
        const w = r - l + 1 + ((r - l + 1) & 1), h = b - t + 1;      // an even width: two pixels go into one byte
        glyphs[ch] = [bytes.length / 2, w, h, l - 80, t - 160, Math.round(x.measureText(ch).width * 10) / 10];
        for (let py = t; py <= b; py++) for (let px = l; px < l + w; px++) bytes.push(d[(py * 260 + px) * 4 + 3]);
      }
    }
    return { size: SIZE, glyphs, bytes };
  });
  fs.writeFileSync(path.join(out, 'font.gray'), Buffer.from(font.bytes)); delete font.bytes;
  fs.writeFileSync(path.join(out, 'font.json'), JSON.stringify(font));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
