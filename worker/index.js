// Trackbacks for the articles (Daniel, 2026-12-20).
//
// Other sites tell us they linked to one of our articles in any of the three usual ways:
//   Trackback   POST /trackback/<article path>   (form fields url, title, excerpt, blog_name)
//   Pingback    POST /xmlrpc                     (XML-RPC pingback.ping(source, target))
//   Webmention  POST /webmention                 (form fields source, target)
// We fetch the other page and keep the ping only if it really links to the article.
// Nothing shows on the site until Daniel approves it at /admin/trackbacks (password: the
// ADMIN_PASSWORD secret on the Worker). Approved ones are served by GET /api/trackbacks?path=...
// and shown at the end of the article by atc/atc.js.
//
// Storage (KV namespace bound as TB):
//   q:<id>      a ping waiting for Daniel (JSON)
//   a:<path>    the approved pings of one article (JSON array, newest first)
//   s:<hash>    source+article already handled ("pending" / "approved" / "rejected"), stops repeats
//
//   g:<id>      a group of notes that a reader shared by link (see groups() below)
//   w:<id>:<time>-<random>   answers sent to a group of questions (see answers() below)
//
// It also forwards the first addresses of the Spanish pages (see spanish() below).
// Every other request is served from docs/ as before (wrangler.jsonc sends only these paths here).

import { card } from './card.js';

const SITE = 'https://holygods.org';
const HOSTS = new Set(['holygods.org', 'www.holygods.org']);
const MAX_PENDING = 300;
const MAX_FETCH = 1_500_000;

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    const p = url.pathname;
    try {
      if (p === '/spanish' || p.startsWith('/spanish/') || p.startsWith('/espanol/john/') || p === '/espanol/john') return spanish(url);
      if (p.startsWith('/img/previews/')) return await preview(req, url, env);
      if (p.startsWith('/claude/') && p.endsWith('.mp3')) return await sound(req, env);
      if (p === '/api/trackbacks') return await apiList(url, env);
      if (p.startsWith('/trackback/')) return await trackback(req, url, env);
      if (p === '/webmention') return await webmention(req, url, env);
      if (p === '/xmlrpc' || p === '/xmlrpc.php') return await pingback(req, env);
      if (p === '/api/groups' || p.startsWith('/api/groups/')) return await groups(req, url, env);
      if (p.startsWith('/notes/') || p.startsWith('/g/')) return await groupLink(req, url, env, ctx);
      if (p === '/admin/groups' || p === '/admin/groups/') return await adminGroups(req, url, env);
      if (p === '/admin/trackbacks' || p === '/admin/trackbacks/') return await admin(req, url, env);
    } catch (e) {
      return new Response('Server error: ' + (e && e.message || e), { status: 500 });
    }
    return env.ASSETS.fetch(req);
  },
};

// ---------- groups of notes shared by link ----------

// A reader's named group of notes, highlights and bookmarks, put here when they tap "Make a link" in My Notes (docs/mine.js;
// Daniel 2026-12-27: by link, no accounts). Whoever has the link can read it; the id is too long to guess. Changing or
// removing it takes the key, which only the maker's browser has; we keep only the key's hash.
//   POST   /api/groups        the group -> {id, key}
//   GET    /api/groups/<id>   the group
//   PUT    /api/groups/<id>   the group again, changed (header X-Group-Key)
//   DELETE /api/groups/<id>   (header X-Group-Key)
//   GET    /notes/<id>.png    its preview card for chat apps: a Bible with the group's name on a sticky note (card.js)
//   GET    /notes/<id>        the link people share: the home page, which opens the group (/g/<id> for its first minutes)
// The browser checks every part of what it gets, since anyone can put anything here.
const GROUP_BYTES = 500_000;
const GROUP_ID = /^[A-Za-z0-9]{12}$/;
const say = (status, d) => new Response(JSON.stringify(d), {
  status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex', 'X-Content-Type-Options': 'nosniff' },
});

function randomId(n) {
  const abc = 'ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789';      // without the look-alikes 0 O 1 I l
  let out = '';
  while (out.length < n) for (const b of crypto.getRandomValues(new Uint8Array(n))) if (b < abc.length * 4 && out.length < n) out += abc[b % abc.length];
  return out;
}

// The home page itself, so the address stays; its links ("../style.css") work from /notes/<id> as they do from /home/.
async function groupLink(req, url, env, ctx) {
  const [, id, more] = url.pathname.match(/^\/(?:notes|g)\/([^/.]*)(.*)/);
  if (!GROUP_ID.test(id) || !/^(\/|\.png)?$/.test(more)) return env.ASSETS.fetch(req);
  if (more === '/' || url.pathname.startsWith('/g/')) return Response.redirect(`${url.origin}/notes/${id}`, 301);
  const m = (await env.TB.getWithMetadata('g:' + id)).metadata;
  if (more) return m ? await cardOf(m.name, url, env, ctx) : new Response('Not found', { status: 404 });
  const page = await env.ASSETS.fetch(new Request(new URL('/home/', url)));
  const headers = new Headers(page.headers);
  headers.set('X-Robots-Tag', 'noindex'); headers.set('Cache-Control', 'no-cache'); headers.delete('ETag'); headers.delete('Content-Length');
  const html = await page.text();
  return new Response(m ? withCard(html, `${url.origin}/notes/${id}`, m, await hash(m.name)) : html, { status: page.status, headers });
}

// the home page's preview tags, changed to the group's
function withCard(html, link, { name, count, about, ask }, mark) {
  const tags = [['og:title', name], ['og:description', about || (ask ? 'Questions that you can answer on the page.' : '') || `${count} saved ${count === 1 ? 'highlight, note or bookmark' : 'highlights, notes and bookmarks'} in God's Holy Word. Open the group to read it or add it to your own notes.`],
    ['og:url', link], ['og:image', `${link}.png?v=${mark.slice(0, 10)}`], ['og:image:width', '1200'], ['og:image:height', '630'], ['og:image:alt', `A closed Bible with a sticky note on its cover: ${name}`]]
    .map(([k, v]) => `<meta property="${k}" content="${esc(v)}">`).join('\n') + '\n<meta name="twitter:card" content="summary_large_image">';
  return html.replace(/<!--lp-->[\s\S]*?<!--\/lp-->/, () => tags)
    .replace(/<title>[^<]*<\/title>/, () => `<title>${esc(name)} · God's Holy Word</title>`)
    .replace(/<link rel="canonical"[^>]*>/, () => `<link rel="canonical" href="${esc(link)}">`);
}

// The card is drawn once for a name and then kept for a while by Cloudflare; whether the group is still there is asked each time.
async function cardOf(name, url, env, ctx) {
  const store = globalThis.caches && caches.default, key = `${url.origin}/notes/card/2/${await hash(name)}.png`;      // (another number when the look changes)
  const kept = store && await store.match(key);
  const headers = { 'Content-Type': 'image/png', 'Cache-Control': 'public, max-age=3600', 'X-Robots-Tag': 'noindex' };
  if (kept) return new Response(kept.body, { headers });
  const png = await card(name, env, url.origin);
  if (store) ctx.waitUntil(store.put(key, new Response(png, { headers: { 'Content-Type': 'image/png', 'Cache-Control': 'public, max-age=2592000' } })));
  return new Response(png, { headers });
}

// the group in a request, as it is kept; or what is wrong with it
async function groupIn(req) {
  if (!/^application\/json\b/i.test(req.headers.get('Content-Type') || '')) return { status: 415, err: 'Not a group of notes.' };
  const big = { status: 413, err: 'This group is too big for the website. Send it as a file, or make smaller groups.' };
  if (Number(req.headers.get('Content-Length')) > GROUP_BYTES) return big;
  const raw = await req.text();
  if (new TextEncoder().encode(raw).length > GROUP_BYTES) return big;
  let d; try { d = JSON.parse(raw); } catch { d = null; }
  const g = d && Array.isArray(d.groups) && d.groups[0];
  if (!g || !d.share || typeof g.id !== 'string' || typeof g.name !== 'string' || !g.name.trim() || !Array.isArray(d.items)) return { status: 400, err: 'Not a group of notes.' };
  const name = g.name.slice(0, 80), about = typeof g.about === 'string' ? g.about.slice(0, 300) : '', ask = g.ask === 1;
  return { name, about, ask, count: d.items.length, text: JSON.stringify({ site: 'holygods.org', share: 1, saved: new Date().toISOString(), groups: [{ id: g.id.slice(0, 60), name, t: Number(g.t) || 0, ...(about && { about }), ...(ask && { ask: 1 }) }], items: d.items }) };
}

// what is kept beside a group has room for 1024 bytes in all, so only the beginning of a long description is there
function brief(s) {
  let out = clip(s, 200);
  while (new TextEncoder().encode(JSON.stringify(out)).length > 420) out = clip(out, out.length - 10);
  return out;
}

async function groups(req, url, env) {
  const to_answers = url.pathname.match(/^\/api\/groups\/([^/]*)\/answers$/);
  if (to_answers) return answers(req, to_answers[1], env);
  const id = url.pathname.slice('/api/groups/'.length);
  if (id && !GROUP_ID.test(id)) return say(404, { error: 'There is no group at that link.' });
  if (id && req.method === 'GET') {
    const v = await env.TB.get('g:' + id);
    return v ? say(200, JSON.parse(v)) : say(404, { error: 'There is no group at that link. It may have been removed.' });
  }
  if (!(id ? ['PUT', 'DELETE'] : ['POST']).includes(req.method)) return say(405, { error: 'Not allowed.' });
  if (env.GROUP_LIMIT && !(await env.GROUP_LIMIT.limit({ key: req.headers.get('CF-Connecting-IP') || '' })).success) return say(429, { error: 'Too many at once. Try again in a minute.' });
  let key = req.headers.get('X-Group-Key') || '', kept = null;
  if (id) {
    kept = (await env.TB.getWithMetadata('g:' + id)).metadata;
    if (!kept) return say(404, { error: 'This group is no longer on the website.' });
    if (await hash(key) !== kept.key) return say(403, { error: 'Only the browser that made this link can change it.' });
    if (req.method === 'DELETE') { await env.TB.delete('g:' + id); return say(200, {}); }
  }
  const g = await groupIn(req);
  if (g.err) return say(g.status, { error: g.err });
  if (g.ask && !(await mayAsk(req))) return say(403, { error: 'A group of questions can only be made by the makers of this site.' });
  const now = new Date().toISOString(), to = id || randomId(12);
  if (!id) key = randomId(24);
  await env.TB.put('g:' + to, g.text, { metadata: { key: await hash(key), name: g.name, count: g.count, ...(g.ask && { ask: 1 }), ...(g.about && { about: brief(g.about) }), made: kept ? kept.made : now, at: now } });
  return id ? say(200, {}) : say(201, { id: to, key });
}

// ---------- groups of questions, answered on the page ----------

// Claude's questions for Darwin (Daniel 2026-12-28: "maybe darwin could answer you via a note group"). Such a group has ask: 1, and its
// page has a box under each question (docs/mine.js). Only the makers of the site can make one: it takes the key whose hash is
// here, in the header X-Ask-Key. The same key reads the answers, which no one else can: the people with the link only send.
//   POST   /api/groups/<id>/answers   {answers: [{id: the question's, a: the answer}]}
//   GET    /api/groups/<id>/answers   everything sent, the oldest first (X-Ask-Key)
//   DELETE /api/groups/<id>/answers   (X-Ask-Key)
// Each sending is kept by itself and with the question as it was then, so nothing sent later can write over an answer, and
// the answers are still there when the group is changed or removed. An empty answer takes an earlier one back.
const ASK_HASH = 'bc8f26b7106b94d397bfcfaa';
const ANSWER_BYTES = 200_000, MAX_SENT = 300;
const mayAsk = async req => await hash(req.headers.get('X-Ask-Key') || '') === ASK_HASH;

async function sentTo(id, env) {
  const names = [];
  let cur;
  do {
    const l = await env.TB.list({ prefix: `w:${id}:`, cursor: cur });
    names.push(...l.keys.map(k => k.name));
    cur = l.list_complete ? null : l.cursor;
  } while (cur);
  return names.sort();
}
const readSent = async (id, env) => (await Promise.all((await sentTo(id, env)).map(n => env.TB.get(n)))).filter(Boolean).map(v => JSON.parse(v));

async function answers(req, id, env) {
  if (!GROUP_ID.test(id)) return say(404, { error: 'There is no group at that link.' });
  if (req.method === 'GET' || req.method === 'DELETE') {
    if (!(await mayAsk(req))) return say(403, { error: 'Not allowed.' });
    if (req.method === 'GET') return say(200, await readSent(id, env));
    for (const n of await sentTo(id, env)) await env.TB.delete(n);
    return say(200, {});
  }
  if (req.method !== 'POST') return say(405, { error: 'Not allowed.' });
  if (env.GROUP_LIMIT && !(await env.GROUP_LIMIT.limit({ key: req.headers.get('CF-Connecting-IP') || '' })).success) return say(429, { error: 'Too many at once. Try again in a minute.' });
  if (!/^application\/json\b/i.test(req.headers.get('Content-Type') || '')) return say(415, { error: 'Not answers.' });
  const big = { error: 'That is too much to send at once.' };
  if (Number(req.headers.get('Content-Length')) > ANSWER_BYTES) return say(413, big);
  const raw = await req.text();
  if (new TextEncoder().encode(raw).length > ANSWER_BYTES) return say(413, big);
  const v = await env.TB.get('g:' + id), g = v && JSON.parse(v);
  if (!g || !g.groups[0].ask) return say(404, { error: 'These questions are no longer on the website.' });
  let d; try { d = JSON.parse(raw); } catch { d = null; }
  const list = d && Array.isArray(d.answers) ? d.answers.filter(x => x && typeof x.id === 'string' && /^[\w-]{1,60}$/.test(x.id) && typeof x.a === 'string').slice(0, 200) : [];
  if (!list.length) return say(400, { error: 'There was no answer in it.' });
  if ((await sentTo(id, env)).length >= MAX_SENT) return say(409, { error: 'This group takes no more answers.' });
  const asked = new Map(g.items.filter(x => x && x.id).map(x => [x.id, x])), at = new Date().toISOString();
  const text = (s, n) => typeof s === 'string' ? s.slice(0, n) : '';
  await env.TB.put(`w:${id}:${at}-${randomId(6)}`, JSON.stringify({ at, answers: list.map(x => {
    const q = asked.get(x.id) || {};
    return { id: x.id, ref: text(q.ref || q.ti, 100), q: text(q.n, 3000), a: x.a.trim() };
  }) }));
  return say(201, {});
}

// For Daniel: what was answered, under each question, the last answer first
async function answersPage(id, env) {
  const by = new Map();
  for (const s of await readSent(id, env)) for (const x of s.answers) {
    if (!by.has(x.id)) by.set(x.id, []);
    by.get(x.id).unshift({ ...x, at: s.at });
  }
  const m = (await env.TB.getWithMetadata('g:' + id)).metadata;
  const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Answers · God's Holy Word</title>
<style>:root{color-scheme:light dark}body{font:17px/1.5 system-ui,sans-serif;max-width:46em;margin:0 auto;padding:1em}
h2{font-size:1.1em;margin:1.6em 0 .2em}p{margin:.3em 0;white-space:pre-wrap;overflow-wrap:anywhere}small{display:block;opacity:.75;margin-top:.8em}.old{opacity:.6}</style></head><body>
<p><a href="/admin/groups">All shared groups</a></p>
<h1>Answers${m ? ': ' + esc(m.name) : ''}</h1>
${[...by.values()].map(a => `<h2>${esc(a[0].ref)}</h2><p>${esc(a[0].q)}</p>${a.map((x, i) => `<div${i ? ' class="old"' : ''}><small>${i ? 'Before that, ' : 'Answer, '}${esc(x.at.slice(0, 16).replace('T', ' '))} UTC</small><p>${x.a ? esc(x.a) : '(taken back)'}</p></div>`).join('')}`).join('\n') || '<p>No answers yet. A new one can take a minute to show here.</p>'}
</body></html>`;
  return new Response(html, { headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' } });
}

// For Daniel: every shared group, to remove one that does not belong on the site. Same password as the trackbacks.
async function adminGroups(req, url, env) {
  const no = locked(req, env); if (no) return no;
  if (req.method === 'POST') {
    if (!fromHere(req, url)) return new Response('Bad origin', { status: 403 });
    const id = (await req.formData()).get('id');
    if (GROUP_ID.test(id || '')) await env.TB.delete('g:' + id);
    return Response.redirect(url.origin + '/admin/groups', 303);
  }
  const seen = url.searchParams.get('answers');
  if (GROUP_ID.test(seen || '')) return answersPage(seen, env);
  const all = [];
  let cur;
  do {
    const l = await env.TB.list({ prefix: 'g:', cursor: cur });
    all.push(...l.keys);
    cur = l.list_complete ? null : l.cursor;
  } while (cur);
  all.sort((a, b) => a.metadata.at < b.metadata.at ? 1 : -1);
  const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Shared groups · God's Holy Word</title>
<style>:root{color-scheme:light dark}body{font:17px/1.5 system-ui,sans-serif;max-width:46em;margin:0 auto;padding:1em}
li{margin:.8em 0}small{display:block;opacity:.75}button{font:inherit;padding:.3em 1em}</style></head><body>
<h1>Shared groups of notes (${all.length})</h1>
<p>Groups that readers put on the website. Removing one stops its link; whoever already added it keeps their copy. The list can be a minute behind.</p>
<ul>${all.map(({ name, metadata: m }) => `<li><a href="/notes/${esc(name.slice(2))}">${esc(m.name)}</a>
${m.about ? `<br>${esc(m.about)}` : ''}
${m.ask ? `<br><a href="/admin/groups?answers=${esc(name.slice(2))}">See the answers</a>` : ''}
<small>${esc(m.count)} saved · made ${esc(m.made.slice(0, 10))} · changed ${esc(m.at.slice(0, 10))}</small>
<form method="post"><input type="hidden" name="id" value="${esc(name.slice(2))}"><button>Remove</button></form></li>`).join('\n')}</ul>
</body></html>`;
  return new Response(html, { headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' } });
}

// ---------- the Spanish pages' first addresses ----------

// For a day the Spanish pages were at /spanish/<the book's English name>/ (holygods.org/spanish/john/3/). Daniel had them
// moved to Spanish addresses, /espanol/juan/3/, with the old ones still leading there (2026-12-26): links to them were
// already posted. A browser keeps the #verse of the link through the redirect. The books whose folder has another name in
// Spanish (SLUG in tools/spanish.py; the others are the same in both), so that /spanish/exodus/3/ leads to
// /espanol/exodo/3/ too.
const SPANISH_BOOKS = {
  __proto__: null,
  exodus: 'exodo', leviticus: 'levitico', numbers: 'numeros', deuteronomy: 'deuteronomio', joshua: 'josue',
  judges: 'jueces', ruth: 'rut', '1-kings': '1-reyes', '2-kings': '2-reyes', '1-chronicles': '1-cronicas',
  '2-chronicles': '2-cronicas', ezra: 'esdras', nehemiah: 'nehemias', esther: 'ester', psalms: 'salmos',
  proverbs: 'proverbios', ecclesiastes: 'eclesiastes', 'song-of-songs': 'cantares', isaiah: 'isaias',
  jeremiah: 'jeremias', lamentations: 'lamentaciones', ezekiel: 'ezequiel', hosea: 'oseas', obadiah: 'abdias',
  jonah: 'jonas', micah: 'miqueas', habakkuk: 'habacuc', zephaniah: 'sofonias', haggai: 'hageo',
  zechariah: 'zacarias', malachi: 'malaquias', matthew: 'mateo', mark: 'marcos', luke: 'lucas', john: 'juan',
  acts: 'hechos', romans: 'romanos', '1-corinthians': '1-corintios', '2-corinthians': '2-corintios',
  galatians: 'galatas', ephesians: 'efesios', philippians: 'filipenses', colossians: 'colosenses',
  '1-thessalonians': '1-tesalonicenses', '2-thessalonians': '2-tesalonicenses', '1-timothy': '1-timoteo',
  '2-timothy': '2-timoteo', titus: 'tito', philemon: 'filemon', hebrews: 'hebreos', james: 'santiago',
  '1-peter': '1-pedro', '2-peter': '2-pedro', '1-john': '1-juan', '2-john': '2-juan', '3-john': '3-juan',
  jude: 'judas', revelation: 'apocalipsis',
};
function spanishAddress(path) {
  const m = path.match(/^\/(?:spanish|espanol)(?:\/([^/]*)(\/.*)?)?$/);
  return '/espanol/' + (m && m[1] ? (SPANISH_BOOKS[m[1]] || m[1]) + (m[2] || (m[1].includes('.') ? '' : '/')) : '');
}
function spanish(url) {
  const to = new URL(url); to.pathname = spanishAddress(url.pathname);
  return Response.redirect(to.href, 301);
}

// ---------- link preview pictures ----------

// Until December 24, 2026 a picture's name changed with its page (john-3-0123456789.jpg), and chat apps still hold those
// addresses: they get the page's picture as it is today (tools/link_previews.py).
// The Spanish pages' pictures were spanish-john-3.jpg before the pages moved; they are espanol-juan-3.jpg.
async function preview(req, url, env) {
  const es = url.pathname.match(/^\/img\/previews\/spanish(?:-(john|genesis)(-\d+)?)?\.jpg$/);
  if (es) return env.ASSETS.fetch(new Request(new URL(`/img/previews/espanol${es[1] ? '-' + (SPANISH_BOOKS[es[1]] || es[1]) + (es[2] || '') : ''}.jpg`, url), req));
  if (url.pathname === '/img/previews/tract.jpg') return env.ASSETS.fetch(new Request(new URL('/img/previews/tracts.jpg', url), req));      // the list of tracts was at /tract/
  const res = await env.ASSETS.fetch(req);
  const old = url.pathname.match(/^(.+)-[0-9a-f]{10}\.jpg$/);
  if (res.status !== 404 || !old) return res;
  return env.ASSETS.fetch(new Request(new URL(old[1] + '.jpg', url), req));
}

// ---------- clips of quotes ----------

// iPhones, iPads and Safari play sound only from a server that answers requests for a part of the file ("Range"), and
// Cloudflare's plain files don't: they always come whole. The clips are short, so the part is cut out here.
async function sound(req, env) {
  const whole = new Headers(req.headers);
  whole.delete('range');
  const res = await env.ASSETS.fetch(new Request(req.url, { method: req.method, headers: whole }));
  if (res.status !== 200) return res;
  const headers = new Headers(res.headers);
  headers.set('accept-ranges', 'bytes');
  const want = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get('range') || '');
  if (req.method !== 'GET' || !want || (!want[1] && !want[2])) return new Response(res.body, { status: 200, headers });
  const all = await res.arrayBuffer(), size = all.byteLength;
  let from = want[1] ? Number(want[1]) : Math.max(0, size - Number(want[2]));      // "-500" is the last 500 bytes
  let to = want[1] && want[2] ? Math.min(Number(want[2]), size - 1) : size - 1;
  headers.delete('content-encoding');
  if (from >= size || to < from) {
    headers.set('content-range', `bytes */${size}`); headers.delete('content-length');
    return new Response(null, { status: 416, headers });
  }
  headers.set('content-range', `bytes ${from}-${to}/${size}`);
  headers.set('content-length', String(to - from + 1));
  return new Response(all.slice(from, to + 1), { status: 206, headers });
}

// ---------- the article a ping is about ----------

// Turn a link to one of our pages into the article's path, e.g. "/atc/lordisaman/"; null if it isn't one.
function articlePath(target) {
  let u;
  try { u = new URL(target, SITE); } catch { return null; }
  if (!/^https?:$/.test(u.protocol) || !HOSTS.has(u.hostname.toLowerCase())) return null;
  let p = decodeURIComponent(u.pathname).replace(/\/index\.html$/, '/').replace(/\/{2,}/g, '/');
  if (/\.html$/.test(p)) p = p.replace(/\.html$/, '/');     // old atc/<name>.html addresses
  if (!p.endsWith('/')) p += '/';
  if (!/^\/(atc|claude)\/[^<>"\s?#]+\/$/.test(p) || p.includes('..')) return null;
  return p;
}

// Is it really an article page on the site (not the Articles list, a redirect stub or a missing page)?
async function isArticle(env, path) {
  const r = await env.ASSETS.fetch(new Request(SITE + path));
  if (r.status !== 200) return false;
  const s = await r.text();
  return s.includes('<div class="read art">') && s.includes('data-trackbacks');
}

// ---------- checking the other site ----------

async function fetchSource(source) {
  let u;
  try { u = new URL(source); } catch { return { err: 'The source address is not a valid URL.' }; }
  if (!/^https?:$/.test(u.protocol)) return { err: 'The source must be an http or https address.' };
  if (HOSTS.has(u.hostname.toLowerCase())) return { err: 'The source is on this site.' };
  let r;
  try {
    r = await fetch(u.toString(), {
      redirect: 'follow',
      headers: { 'User-Agent': 'HolyGods-Trackback/1.0 (+https://holygods.org)', Accept: 'text/html,*/*;q=0.5' },
      signal: AbortSignal.timeout(10000),
    });
  } catch { return { err: 'Could not fetch the source page.' }; }
  if (!r.ok) return { err: `The source page answered ${r.status}.` };
  const reader = r.body.getReader();
  const chunks = []; let n = 0;
  while (n < MAX_FETCH) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks.push(value); n += value.length;
  }
  reader.cancel().catch(() => {});
  const buf = new Uint8Array(n); let o = 0;
  for (const c of chunks) { buf.set(c.subarray(0, Math.min(c.length, n - o)), o); o += c.length; if (o >= n) break; }
  return { html: new TextDecoder().decode(buf) };
}

// Find a link in the source page to the article; return the text around it (for the excerpt), or null.
function findLink(html, path) {
  const re = /<a\b[^>]*\bhref\s*=\s*["']?([^"'\s>]+)[^>]*>/gi;
  let m;
  while ((m = re.exec(html))) {
    const href = m[1].replace(/&amp;/g, '&');
    if (articlePath(href) === path) {
      const from = Math.max(0, m.index - 600), to = Math.min(html.length, m.index + 900);
      return { around: text(html.slice(from, to)) };
    }
  }
  return null;
}

function text(h) {
  return h.replace(/<(script|style)[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]*>?/g, ' ')
    .replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"').replace(/&#0*39;|&apos;/g, "'").replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(+d))
    .replace(/\s+/g, ' ').trim();
}

function titleOf(html) {
  const m = html.match(/<meta[^>]+property=["']og:title["'][^>]+content=["']([^"']+)/i) || html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  return m ? text(m[1]).slice(0, 200) : '';
}

function siteNameOf(html, source) {
  const m = html.match(/<meta[^>]+property=["']og:site_name["'][^>]+content=["']([^"']+)/i);
  if (m) return text(m[1]).slice(0, 120);
  try { return new URL(source).hostname.replace(/^www\./, ''); } catch { return ''; }
}

const clip = (s, n) => { s = (s || '').replace(/\s+/g, ' ').trim(); return s.length > n ? s.slice(0, n - 1).replace(/\s\S*$/, '') + '…' : s; };

async function hash(s) {
  const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(d)].slice(0, 12).map(b => b.toString(16).padStart(2, '0')).join('');
}

// ---------- taking a ping ----------

async function receive(env, kind, { source, target, title, excerpt, blog }) {
  const path = articlePath(target || '');
  if (!path || !(await isArticle(env, path))) return { err: 'That is not an article on holygods.org.', code: 'target' };
  if (!source) return { err: 'No source URL given.', code: 'source' };
  source = source.trim();
  const key = 's:' + await hash(source + '|' + path);
  const seen = await env.TB.get(key);
  if (seen === 'approved' || seen === 'pending') return { ok: true, already: true };
  if (seen === 'rejected') return { err: 'This ping was already declined.', code: 'declined' };
  const pending = await env.TB.list({ prefix: 'q:', limit: MAX_PENDING });
  if (pending.keys.length >= MAX_PENDING) return { err: 'Too many pings are waiting; try again later.', code: 'busy' };

  const got = await fetchSource(source);
  if (got.err) return { err: got.err, code: 'source' };
  const link = findLink(got.html, path);
  if (!link) return { err: 'The source page does not link to the article.', code: 'nolink' };

  const id = Date.now().toString(36) + (await hash(source + path + Math.random())).slice(0, 6);
  const item = {
    id, kind, path, source,
    title: clip(title || titleOf(got.html) || source, 200),
    blog: clip(blog || siteNameOf(got.html, source), 120),
    excerpt: clip(excerpt ? text(excerpt) : link.around, 400),
    at: new Date().toISOString(),
  };
  await env.TB.put('q:' + id, JSON.stringify(item));
  await env.TB.put(key, 'pending');
  return { ok: true };
}

async function trackback(req, url, env) {
  const path = '/' + url.pathname.slice('/trackback/'.length);
  if (req.method !== 'POST') {
    return new Response(`Trackback address for ${SITE}${path}\nSend a POST with url, title, excerpt and blog_name.\n`,
      { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
  }
  const f = await form(req);
  const r = await receive(env, 'trackback', {
    source: f.get('url'), target: SITE + path, title: f.get('title'), excerpt: f.get('excerpt'), blog: f.get('blog_name'),
  });
  const xml = r.ok ? '<?xml version="1.0" encoding="utf-8"?>\n<response>\n<error>0</error>\n</response>\n'
    : `<?xml version="1.0" encoding="utf-8"?>\n<response>\n<error>1</error>\n<message>${esc(r.err)}</message>\n</response>\n`;
  return new Response(xml, { headers: { 'Content-Type': 'text/xml; charset=utf-8' } });
}

async function webmention(req, url, env) {
  if (req.method !== 'POST') {
    return new Response('Webmention endpoint for holygods.org. POST source and target.\n', { headers: { 'Content-Type': 'text/plain' } });
  }
  const f = await form(req);
  const r = await receive(env, 'webmention', { source: f.get('source'), target: f.get('target') });
  if (r.ok) return new Response('Received; it will show once approved.\n', { status: 202, headers: { 'Content-Type': 'text/plain' } });
  return new Response(r.err + '\n', { status: 400, headers: { 'Content-Type': 'text/plain' } });
}

async function pingback(req, env) {
  if (req.method !== 'POST') return new Response('XML-RPC server accepts POST requests only.\n', { status: 405 });
  const body = await req.text();
  const method = (body.match(/<methodName>\s*([^<\s]+)\s*<\/methodName>/) || [])[1];
  if (method !== 'pingback.ping') return rpcFault(-32601, 'Only pingback.ping is supported.');
  const vals = [...body.matchAll(/<value>\s*(?:<string>)?([\s\S]*?)(?:<\/string>)?\s*<\/value>/g)].map(m => text(m[1]));
  if (vals.length < 2) return rpcFault(-32602, 'pingback.ping needs a source and a target.');
  const r = await receive(env, 'pingback', { source: vals[0], target: vals[1] });
  if (r.ok) {
    if (r.already) return rpcFault(48, 'The pingback has already been registered.');
    return new Response('<?xml version="1.0"?>\n<methodResponse><params><param><value><string>Received; it will show once approved.</string></value></param></params></methodResponse>\n',
      { headers: { 'Content-Type': 'text/xml; charset=utf-8' } });
  }
  const code = { target: 33, source: 16, nolink: 17, declined: 49, busy: 0 }[r.code] ?? 0;
  return rpcFault(code, r.err);
}

function rpcFault(code, msg) {
  return new Response(`<?xml version="1.0"?>\n<methodResponse><fault><value><struct>` +
    `<member><name>faultCode</name><value><int>${code}</int></value></member>` +
    `<member><name>faultString</name><value><string>${esc(msg)}</string></value></member>` +
    `</struct></value></fault></methodResponse>\n`, { headers: { 'Content-Type': 'text/xml; charset=utf-8' } });
}

async function form(req) {
  const ct = req.headers.get('Content-Type') || '';
  if (ct.includes('multipart/form-data') || ct.includes('application/x-www-form-urlencoded')) {
    try { return await req.formData(); } catch { /* fall through */ }
  }
  return new URLSearchParams(await req.text());
}

// ---------- showing approved ones ----------

async function apiList(url, env) {
  const path = articlePath(SITE + (url.searchParams.get('path') || ''));
  const list = path ? JSON.parse(await env.TB.get('a:' + path) || '[]') : [];
  const out = list.map(({ source, title, blog, excerpt, at, kind }) => ({ source, title, blog, excerpt, at, kind }));
  return new Response(JSON.stringify(out), {
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'public, max-age=60', 'Access-Control-Allow-Origin': '*' },
  });
}

// ---------- Daniel's approval page ----------

// the answer to someone without the password, or null
function locked(req, env) {
  if (!env.ADMIN_PASSWORD) {
    return new Response('The approval page is not set up yet: add a secret named ADMIN_PASSWORD to the Worker in Cloudflare.\n',
      { status: 503, headers: { 'Content-Type': 'text/plain' } });
  }
  if (!authorized(req, env)) {
    return new Response('Password needed.\n', { status: 401, headers: { 'WWW-Authenticate': 'Basic realm="holygods.org", charset="UTF-8"' } });
  }
  return null;
}

function fromHere(req, url) {
  const origin = req.headers.get('Origin');
  return !origin || HOSTS.has(new URL(origin).hostname) || new URL(origin).host === url.host;
}

async function admin(req, url, env) {
  const no = locked(req, env); if (no) return no;
  if (req.method === 'POST') {
    if (!fromHere(req, url)) return new Response('Bad origin', { status: 403 });
    const f = await req.formData();
    const act = f.get('do'), id = f.get('id'), path = f.get('path');
    if (act === 'approve' || act === 'reject') {
      const raw = await env.TB.get('q:' + id);
      if (raw) {
        const item = JSON.parse(raw);
        const key = 's:' + await hash(item.source + '|' + item.path);
        if (act === 'approve') {
          const list = JSON.parse(await env.TB.get('a:' + item.path) || '[]');
          list.unshift(item);
          await env.TB.put('a:' + item.path, JSON.stringify(list));
        }
        await env.TB.put(key, act === 'approve' ? 'approved' : 'rejected');
        await env.TB.delete('q:' + id);
      }
    } else if (act === 'remove' && path) {
      const list = JSON.parse(await env.TB.get('a:' + path) || '[]');
      const item = list.find(x => x.id === id);
      const rest = list.filter(x => x.id !== id);
      if (rest.length) await env.TB.put('a:' + path, JSON.stringify(rest)); else await env.TB.delete('a:' + path);
      if (item) await env.TB.put('s:' + await hash(item.source + '|' + item.path), 'rejected');
    }
    return Response.redirect(url.origin + '/admin/trackbacks', 303);
  }

  const pending = [];
  let cur;
  do {
    const l = await env.TB.list({ prefix: 'q:', cursor: cur });
    for (const k of l.keys) { const v = await env.TB.get(k.name); if (v) pending.push(JSON.parse(v)); }
    cur = l.list_complete ? null : l.cursor;
  } while (cur);
  pending.sort((a, b) => a.at < b.at ? -1 : 1);
  const approved = [];
  cur = undefined;
  do {
    const l = await env.TB.list({ prefix: 'a:', cursor: cur });
    for (const k of l.keys) { const v = await env.TB.get(k.name); if (v) approved.push(...JSON.parse(v)); }
    cur = l.list_complete ? null : l.cursor;
  } while (cur);
  approved.sort((a, b) => a.at < b.at ? 1 : -1);

  const card = (t, buttons) => `<div class="tb">
<div class="meta">${esc(t.kind)} · ${esc(t.at.slice(0, 16).replace('T', ' '))} UTC · for <a href="${esc(t.path)}">${esc(t.path)}</a></div>
<div class="t"><a href="${esc(t.source)}" rel="nofollow noopener" target="_blank">${esc(t.title)}</a> <span class="b">${esc(t.blog)}</span></div>
<div class="src">${esc(t.source)}</div>
<p>${esc(t.excerpt)}</p>
<form method="post">${buttons}<input type="hidden" name="id" value="${esc(t.id)}"><input type="hidden" name="path" value="${esc(t.path)}"></form>
</div>`;
  const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Trackbacks · God's Holy Word</title>
<style>body{font:16px/1.5 system-ui,sans-serif;background:#e7eef7;color:#111;max-width:46em;margin:0 auto;padding:1em}
h1{font-size:1.5em}h2{font-size:1.15em;margin-top:2em}a{color:#06114b}
.tb{background:#fff8ee;border-radius:8px;padding:.8em 1em;margin:.8em 0;box-shadow:0 1px 6px rgba(0,0,0,.15)}
.meta,.src{font-size:.85em;color:#555;word-break:break-all}.t{font-weight:600}.b{font-weight:400;color:#555}
p{margin:.4em 0 .6em}button{font:inherit;padding:.3em 1em;margin-right:.5em;border-radius:6px;border:1px solid #888;cursor:pointer}
.ok{background:#2e7d32;color:#fff;border-color:#2e7d32}.no{background:#fff}</style></head><body>
<h1>Trackbacks</h1>
<p>Other sites that linked to an article. Each one below was checked: the page really links to the article. Nothing shows on the site until you approve it.</p>
<h2>Waiting for you (${pending.length})</h2>
${pending.map(t => card(t, '<button class="ok" name="do" value="approve">Approve</button><button class="no" name="do" value="reject">Decline</button>')).join('\n') || '<p>None.</p>'}
<h2>Approved (${approved.length})</h2>
${approved.map(t => card(t, '<button class="no" name="do" value="remove">Take down</button>')).join('\n') || '<p>None yet.</p>'}
</body></html>`;
  return new Response(html, { headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' } });
}

function authorized(req, env) {
  const h = req.headers.get('Authorization') || '';
  if (!h.startsWith('Basic ')) return false;
  let pass;
  try { pass = atob(h.slice(6)).split(':').slice(1).join(':'); } catch { return false; }
  const a = new TextEncoder().encode(pass), b = new TextEncoder().encode(env.ADMIN_PASSWORD);
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a[i] ^ b[i];
  return d === 0;
}

function esc(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}
