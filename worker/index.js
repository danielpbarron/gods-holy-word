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
// It also forwards the first addresses of the Spanish pages (see spanish() below).
// Every other request is served from docs/ as before (wrangler.jsonc sends only these paths here).

const SITE = 'https://holygods.org';
const HOSTS = new Set(['holygods.org', 'www.holygods.org']);
const MAX_PENDING = 300;
const MAX_FETCH = 1_500_000;

export default {
  async fetch(req, env) {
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
      if (p === '/admin/trackbacks' || p === '/admin/trackbacks/') return await admin(req, url, env);
    } catch (e) {
      return new Response('Server error: ' + (e && e.message || e), { status: 500 });
    }
    return env.ASSETS.fetch(req);
  },
};

// ---------- the Spanish pages' first addresses ----------

// For a day the Spanish pages were at /spanish/<the book's English name>/ (holygods.org/spanish/john/3/). Daniel had them
// moved to Spanish addresses, /espanol/juan/3/, with the old ones still leading there (2026-12-26): links to them were
// already posted. A browser keeps the #verse of the link through the redirect. Only John's folder had another name.
const SPANISH_BOOKS = { john: 'juan' };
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

async function admin(req, url, env) {
  if (!env.ADMIN_PASSWORD) {
    return new Response('The approval page is not set up yet: add a secret named ADMIN_PASSWORD to the Worker in Cloudflare.\n',
      { status: 503, headers: { 'Content-Type': 'text/plain' } });
  }
  if (!authorized(req, env)) {
    return new Response('Password needed.\n', { status: 401, headers: { 'WWW-Authenticate': 'Basic realm="holygods.org trackbacks", charset="UTF-8"' } });
  }
  if (req.method === 'POST') {
    const origin = req.headers.get('Origin');
    if (origin && !HOSTS.has(new URL(origin).hostname) && new URL(origin).host !== url.host) return new Response('Bad origin', { status: 403 });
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
