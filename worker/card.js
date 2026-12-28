// The preview card of a shared group of notes: writes the group's name, by hand, on the sticky note of the picture that
// tools/note_card.py made (docs/img/note-card/). A PNG of 1200 x 630.

const W = 1200, H = 630;
// the note in tools/note_card.html: its middle, its angle, and the room for writing around the middle
const NOTE = { x: 608, y: 405, turn: -5 * Math.PI / 180, w: 404, h: 340 };
const LARGE = 146, SMALL = 30;      // the sizes a name may be written in

let parts = null;      // kept between requests
async function load(env, origin) {
  if (parts) return parts;
  const get = async f => { const r = await env.ASSETS.fetch(new Request(`${origin}/img/note-card/${f}`)); if (!r.ok) throw new Error('no ' + f); return r; };
  const [base, bits, font] = await Promise.all([get('base.bin').then(r => r.arrayBuffer()), get('font.bin').then(r => r.arrayBuffer()), get('font.json').then(r => r.json())]);
  return parts = { base: new Uint8Array(base), bits: new Uint8Array(bits), font };
}

// the words of a name as they can be written: letters there are no pictures of (emoji) are left out
function words(name, glyphs) {
  const has = c => Object.hasOwn(glyphs, c), plain = c => c.normalize('NFD').replace(/\p{M}/gu, '');
  const out = name.normalize('NFC').split(/\s+/).map(w => [...w].map(c => has(c) ? c : [...plain(c)].filter(has).join('')).join('')).filter(Boolean);
  return out.length ? out : ['Notes'];
}

// The largest size at which the words fit on the note, and their lines. A word too long for a line at a readable size is cut.
function layout(list, font) {
  const wide = s => { let n = 0; for (const c of s) n += font.glyphs[c][5]; return n / font.size; }, GAP = 0.24, LINE = 0.86;
  for (let size = LARGE; ; size -= 4) {
    const max = NOTE.w / size, last = size <= SMALL; let fits = true;
    const lines = []; let line = [], n = 0;
    for (let w of list) {
      while (wide(w) > max && size <= 54) {      // (cut only once the writing is small)
        const cs = [...w]; let k = cs.length - 1; while (k > 1 && wide(cs.slice(0, k).join('')) > max) k--;
        if (line.length) { lines.push(line); line = []; n = 0; }
        lines.push([cs.slice(0, k).join('')]); w = cs.slice(k).join('');
      }
      const l = wide(w); if (l > max) fits = false;
      if (line.length && n + GAP + l > max) { lines.push(line); line = []; n = 0; }
      n += (line.length ? GAP : 0) + l; line.push(w);
    }
    if (line.length) lines.push(line);
    if ((fits && lines.length * LINE * size <= NOTE.h) || last) return { size, gap: GAP * size, step: LINE * size, lines: lines.slice(0, Math.floor(NOTE.h / (LINE * size))).map(l => ({ words: l, wide: (l.reduce((a, w) => a + wide(w), 0) + GAP * (l.length - 1)) * size })) };
  }
}

const HEBREW = /[\u05d0-\u05ea]/;
function write(px, name, { base, bits, font }) {
  const { size, gap, step, lines } = layout(words(name, font.glyphs), font), k = size / font.size, under = base.subarray(768, 768 + 4096);
  const cos = Math.cos(NOTE.turn), sin = Math.sin(NOTE.turn);
  let seed = 7; const wobble = () => { seed = (seed * 16807) % 2147483647; return (seed / 2147483647 - 0.5) * size; };      // no two letters stand quite alike
  lines.forEach((line, i) => {
    let x = -line.wide / 2;
    const y = (i - (lines.length - 1) / 2) * step + size * 0.24, rtl = line.words.some(w => HEBREW.test(w));
    for (const w of rtl ? line.words.slice().reverse() : line.words) {
      for (const c of HEBREW.test(w) ? [...w].reverse() : w) {
        const g = font.glyphs[c];
        letter(g, x + g[3] * k, y + g[4] * k + wobble() * 0.035);
        x += g[5] * k;
      }
      x += gap;
    }
  });
  // one letter, its top left corner at x, y from the note's middle: each pixel of the card looks up its place in the letter
  function letter([at, w, h], x, y) {
    const xs = [], ys = [];
    for (const [a, b] of [[x, y], [x + w * k, y], [x, y + h * k], [x + w * k, y + h * k]]) { xs.push(NOTE.x + a * cos - b * sin); ys.push(NOTE.y + a * sin + b * cos); }
    const x0 = Math.max(0, Math.floor(Math.min(...xs)) - 1), x1 = Math.min(W - 1, Math.ceil(Math.max(...xs)) + 1), y1 = Math.min(H - 1, Math.ceil(Math.max(...ys)) + 1);
    const dot = (u, v) => { if (u < 0 || v < 0 || u >= w || v >= h) return 0; const n = v * w + u, b = bits[at + (n >> 1)]; return n & 1 ? b & 15 : b >> 4; };
    const many = Math.max(1, Math.round(0.7 / k));      // small writing is averaged, so that thin lines stay whole
    for (let py = Math.max(0, Math.floor(Math.min(...ys)) - 1); py <= y1; py++) for (let p = x0; p <= x1; p++) {
      const dx = p + 0.5 - NOTE.x, dy = py + 0.5 - NOTE.y;
      const u0 = (dx * cos + dy * sin - x) / k - 0.5, v0 = (dy * cos - dx * sin - y) / k - 0.5;
      if (u0 < -many || v0 < -many || u0 > w + many || v0 > h + many) continue;
      let sum = 0;
      for (let a = 0; a < many; a++) for (let b = 0; b < many; b++) {
        const u = u0 + (many > 1 ? (a - (many - 1) / 2) / (k * many) : 0), v = v0 + (many > 1 ? (b - (many - 1) / 2) / (k * many) : 0);
        const iu = Math.floor(u), iv = Math.floor(v), fu = u - iu, fv = v - iv;
        sum += (dot(iu, iv) * (1 - fu) + dot(iu + 1, iv) * fu) * (1 - fv) + (dot(iu, iv + 1) * (1 - fu) + dot(iu + 1, iv + 1) * fu) * fv;
      }
      const ink = Math.round(sum / (many * many)), i = py * (W + 1) + 1 + p;
      if (ink) px[i] = under[px[i] * 16 + ink];
    }
  }
}

const CRC = new Uint32Array(256).map((_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1; return n; });
function chunk(type, data) {
  const out = new Uint8Array(data.length + 12), v = new DataView(out.buffer);
  v.setUint32(0, data.length); for (let i = 0; i < 4; i++) out[4 + i] = type.charCodeAt(i);
  out.set(data, 8);
  let c = 0xffffffff; for (let i = 4; i < data.length + 8; i++) c = CRC[(c ^ out[i]) & 255] ^ (c >>> 8);
  v.setUint32(data.length + 8, ~c >>> 0);
  return out;
}

export async function card(name, env, origin) {
  const p = await load(env, origin), px = p.base.slice(768 + 4096);
  write(px, name, p);
  const head = new Uint8Array(13), v = new DataView(head.buffer); v.setUint32(0, W); v.setUint32(4, H); head[8] = 8; head[9] = 3;
  const data = new Uint8Array(await new Response(new Blob([px]).stream().pipeThrough(new CompressionStream('deflate'))).arrayBuffer());
  return new Blob([new Uint8Array([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', head), chunk('PLTE', p.base.subarray(0, 768)), chunk('IDAT', data), chunk('IEND', new Uint8Array(0))]);
}
