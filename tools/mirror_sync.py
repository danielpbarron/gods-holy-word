"""Keep the atruechurch.info mirror (docs/atc) in step with Darwin's sites.

  python3 tools/mirror_sync.py crawl     fetch atruechurch.info pages + 800howtrue.com's home page into /tmp/mirror-sync/raw
  python3 tools/mirror_sync.py check     compare the fresh crawl with mirror-src/ (what the mirror was built from) and write
                                         /tmp/mirror-sync/report.json + report.md (new pages, changed pages with a word diff,
                                         pages gone, 800howtrue.com changes)
  python3 tools/mirror_sync.py add P..   mirror new page(s) P (e.g. newarticle.html) into docs/atc/<name>/ and the Articles list
  python3 tools/mirror_sync.py update P  rebuild an existing mirrored page from the fresh crawl (only after Daniel approves)
  python3 tools/mirror_sync.py accept P  record the fresh crawl of P as seen without changing the mirror (Daniel said leave it)

mirror-src/atc/<page> holds the original HTML each mirrored page was last built from (or last accepted), so the next
check shows only what changed since. mirror-src/state.json holds 800howtrue.com's PDF list (size/date) and page notes.
"""
import os, re, sys, json, time, html, difflib, hashlib, subprocess, urllib.parse, collections
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
SRC = f'{REPO}/mirror-src'; ATC = f'{REPO}/docs/atc'
TMP = '/tmp/mirror-sync'; RAW = f'{TMP}/raw'; ASSETS = f'{TMP}/assets'
BASE = 'https://www.atruechurch.info/'
B800 = 'http://www.800howtrue.com/'   # its https certificate doesn't match the name, so plain http
UA = 'Mozilla/5.0'
SKIP_DIRS = ('cathen/', 'utility/')

def fname(p): return p.replace('/', '__')
def stem(p): return os.path.splitext(p)[0]  # 'hank.html' -> 'hank' (the page's folder in docs/atc)

LASTMOD = {}

def curl(url, out=None, head=False):
    args = ['curl', '-sL', '-A', UA, '--max-time', '90', '-w', '%{http_code}\\n%header{last-modified}']
    if head: args += ['-I', '-o', '/dev/null'] if out is None else ['-D', out, '-o', '/dev/null']
    else: args += ['-o', out or '/dev/null']
    r = subprocess.run(args + [url], capture_output=True, text=True)
    code, _, lm = r.stdout.partition('\n')
    if code.strip() == '200' and lm.strip(): LASTMOD[url] = lm.strip()
    return code.strip()[-3:]

MISSING = set()

def get(url, out):
    """Fetch url to out; waits out the 'One moment, please' bot check. Returns bytes or None."""
    # the bot check answers a random share of requests; asking again a moment later usually gets the page
    for attempt in range(12):
        code = curl(url, out)
        if code != '200':
            if os.path.exists(out): os.remove(out)
            if code in ('404', '410'): MISSING.add(url); return None
            time.sleep(3 * (attempt + 1)); continue
        b = open(out, 'rb').read()
        if b'One moment, please' in b[:3000]:
            LASTMOD.pop(url, None); os.remove(out); time.sleep(1.5 + attempt * 0.5); continue
        return b
    return None

def links(h, base):
    for m in re.finditer(r'(?:href|src)\s*=\s*(?:"([^"#]+)|\'([^\'#]+))', h, re.I):
        yield urllib.parse.urljoin(base, (m.group(1) or m.group(2)).strip())

def crawl(resume=False):
    if not resume and os.path.isdir(RAW): import shutil; shutil.rmtree(RAW)
    os.makedirs(RAW, exist_ok=True)
    # a resumed run keeps the dates the interrupted one noted for the pages it already has
    dates = json.load(open(f'{TMP}/crawl.json')).get('modified', {}) if resume and os.path.exists(f'{TMP}/crawl.json') else {}
    seen, failed, missing, assets = set(), [], [], collections.Counter()
    q = collections.deque(['home.html', 'index.html', 'mischome.html', 'falseteachershome.html'])
    # every page the mirror already has is checked too, even if nothing links to it any more
    q.extend(sorted(p for p in mirrored_pages() if p != 'articles.html'))
    s800 = None
    b = get(B800, f'{TMP}/800home.html')
    if b:
        s800 = b.decode('utf-8', 'replace')
        for u in links(s800, B800):
            pu = urllib.parse.urlparse(u)
            if pu.netloc.lower() in ('www.atruechurch.info', 'atruechurch.info'):
                path = urllib.parse.unquote(pu.path.lstrip('/'))
                if path.lower().endswith(('.html', '.htm')): q.append(path)
    while q:
        p = q.popleft()
        if p in seen: continue
        seen.add(p)
        have = os.path.exists(f'{RAW}/{fname(p)}')
        if have:  # fetched by an earlier, interrupted run
            b = open(f'{RAW}/{fname(p)}', 'rb').read()
        else: b = get(BASE + urllib.parse.quote(p), f'{RAW}/{fname(p)}')
        if b is None:
            if BASE + urllib.parse.quote(p) in MISSING: missing.append(p)
            else: failed.append(p); print('FAIL', p, flush=True)
            continue
        h = b.decode('utf-8', 'replace')
        for u in links(h, BASE + p):
            pu = urllib.parse.urlparse(u)
            if pu.netloc.lower() not in ('www.atruechurch.info', 'atruechurch.info'): continue
            path = urllib.parse.unquote(pu.path.lstrip('/'))
            if not path or path.startswith(SKIP_DIRS) or ' ' in path: continue
            if path.lower().endswith(('.html', '.htm')): q.append(path)
            else: assets[path] += 1
        if not have: time.sleep(1)
    dates.update({p: LASTMOD[BASE + urllib.parse.quote(p)] for p in seen if BASE + urllib.parse.quote(p) in LASTMOD})
    json.dump({'when': time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime()), 'pages': sorted(seen), 'failed': failed, 'missing': missing,
               'assets': sorted(assets), 'home800': s800 is not None,
               'modified': dates}, open(f'{TMP}/crawl.json', 'w'), indent=1)
    print(len(seen) - len(failed) - len(missing), 'pages fetched,', len(failed), 'failed (bot check),', len(missing), 'not found')

# ---------- comparing Darwin's page with the mirrored one (by words, so markup changes don't count) ----------
ROMAN = re.compile(r'^[ivxlc]+$')
BOILER = [  # words the mirror leaves out or renames on purpose
    'all graphics and images are copyright of a true church',
    'a true church p o box moodys ok how true www atruechurch info', 'a true church p o box moodys ok',
    'how true www atruechurch info', 'www atruechurch info', 'www 800howtrue com',
]

def words(t):
    t = t.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\xa0', ' ')
    return [w for w in re.findall(r"[\w'\u0590-\u05ff\u0370-\u03ff\u1f00-\u1fff]+", t.lower()) if not w.isdigit() and not ROMAN.match(w)]

def clean_words(ws):
    s = ' ' + ' '.join(ws) + ' '
    for b in BOILER: s = s.replace(' ' + b + ' ', ' ')
    s = re.sub(r' see (?:the )?end ?notes? ', ' ', s).replace(' endnotes ', ' footnotes ').replace(' endnote ', ' footnote ')
    return s.split()

def orig_text_words(b):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(b, 'lxml')
    for t in soup(['script', 'style', 'map', 'noscript', 'head']): t.decompose()
    return clean_words(words(soup.get_text(' ')))

from exact import EXACT  # pages kept as exact copies of Darwin's originals

def exact_words(b):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(b, 'html.parser')
    for t in soup(['script', 'style', 'head']): t.decompose()
    return soup.get_text(' ').split()

def mirror_file(p):
    for f in (f'{ATC}/{stem(p)}/index.html', f'{ATC}/{p}'):
        if os.path.exists(f) and 'data-dirify' not in open(f, encoding='utf-8').read(400): return f
    return None

def page_words(page_html):
    """The page's text as words, as written (case and punctuation kept, for showing Daniel the change)."""
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(page_html, 'html.parser')
    r = soup.select_one('div.read')
    if r is None: return None
    for t in r.select('aside.correction, .pagerow, p.crumbs, section.trackbacks'): t.decompose()  # parts the site adds
    return r.get_text(' ').split()

def _key(w):
    return w.lower().replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')

def mirror_text_words(p):
    from bs4 import BeautifulSoup
    f = mirror_file(p)
    if f is None: return None
    soup = BeautifulSoup(open(f, encoding='utf-8').read(), 'html.parser')
    r = soup.select_one('div.read')
    if r is None: return None
    for t in r.select('aside.correction, .pagerow, p.crumbs, section.trackbacks'): t.decompose()  # parts the site adds
    return clean_words(words(r.get_text(' ')))

def hunks(old, new, ctx=10):
    """Word-level differences: [{'sig', 'before', 'removed', 'added', 'after'}]."""
    sm = difflib.SequenceMatcher(None, [_key(w) for w in old], [_key(w) for w in new], autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        rem, add = old[i1:i2], new[j1:j2]
        out.append({'sig': hashlib.md5((' '.join(rem) + '|' + ' '.join(add)).encode()).hexdigest()[:12],
                    'before': ' '.join(old[max(0, i1 - ctx):i1]), 'removed': ' '.join(rem), 'added': ' '.join(add),
                    'after': ' '.join(new[j2:j2 + ctx])})
    return out

def load_state():
    f = f'{SRC}/state.json'
    st = json.load(open(f)) if os.path.exists(f) else {}
    for k in ('accepted', 'ignored_new', 'pdf800', 'notes'): st.setdefault(k, {} if k in ('accepted', 'pdf800', 'notes') else [])
    return st

def save_state(st):
    os.makedirs(SRC, exist_ok=True)
    json.dump(st, open(f'{SRC}/state.json', 'w'), indent=1, sort_keys=True, ensure_ascii=False)

def mirrored_pages():
    """Pages the mirror has: docs/atc/<page> (a stub or a page)."""
    return {f for f in os.listdir(ATC) if f.endswith(('.html', '.htm')) and os.path.isfile(f'{ATC}/{f}')}

def title_of(b):
    m = re.search(rb'<title>(.*?)</title>', b, re.S | re.I)
    t = html.unescape(m.group(1).decode('utf-8', 'replace')) if m else ''
    return re.sub(r'^A True Church\s*-\s*', '', ' '.join(t.split())) or '(no title)'

def pdf_info(url):
    hd = f'{TMP}/pdfhead.txt'
    for attempt in range(6):
        code = curl(url, hd, head=True)
        h = open(hd, encoding='latin-1').read() if os.path.exists(hd) else ''
        if code == '200' and 'pdf' in h.lower():
            lm = re.search(r'(?im)^last-modified:\s*(.+?)\s*$', h); ln = re.search(r'(?im)^content-length:\s*(\d+)', h)
            return {'modified': lm.group(1) if lm else '', 'bytes': int(ln.group(1)) if ln else 0}
        if code in ('404', '410'): return None
        time.sleep(2 + attempt * 2)
    return {'error': 'could not check'}

def check():
    cr = json.load(open(f'{TMP}/crawl.json'))
    st = load_state(); have = mirrored_pages()
    rep = {'when': cr['when'], 'new': [], 'changed': [], 'gone': [], 'failed': [], 'pdf800': [], 'home800': None}
    for p in cr['pages']:
        f = f'{RAW}/{fname(p)}'
        if not os.path.exists(f):
            if p in have: (rep['gone'] if p in cr.get('missing', []) else rep['failed']).append(p)
            continue
        b = open(f, 'rb').read()
        if p not in have:
            if p not in st['ignored_new']:
                rep['new'].append({'page': p, 'title': title_of(b), 'url': BASE + urllib.parse.quote(p)})
            continue
        if p in EXACT:
            mine = open(f'{ATC}/{p}', 'rb').read()
            if mine != b:
                hs = [h for h in hunks(exact_words(mine), exact_words(b)) if h['sig'] not in st['accepted'].get(p, [])]
                if not hs: hs = [{'sig': 'markup', 'before': '', 'removed': '', 'added': '(only the page\'s markup changed, not its words)', 'after': ''}]
                if 'markup' not in st['accepted'].get(p, []) or hs[0]['sig'] != 'markup':
                    rep['changed'].append({'page': p, 'title': title_of(b), 'url': BASE + urllib.parse.quote(p),
                                           'mirror': 'https://holygods.org/atc/' + urllib.parse.quote(p), 'hunks': hs, 'exact': True})
            continue
        f = mirror_file(p)
        if f is None: continue  # a forwarding page (home.html, index.html)
        # the page as the mirror tools would build it today, compared with the page the site has: the differences are
        # Darwin's edits since it was mirrored (plus fixes made by hand on the site, which Daniel accepts once)
        try: built = build(p, assets=False, flat=not f.endswith('/index.html'))[0]
        except Exception as e: print('could not rebuild', p, e); continue
        import updated_date; built = updated_date.take_bare(updated_date.take_stamp(built)[0])[0]  # the site shows Darwin's date line on the byline
        mw, nw = page_words(open(f, encoding='utf-8').read()), page_words(built)
        if mw is None or nw is None: continue
        hs = [h for h in hunks(mw, nw) if h['sig'] not in st['accepted'].get(p, [])]
        if hs:
            rep['changed'].append({'page': p, 'title': title_of(b), 'url': BASE + urllib.parse.quote(p),
                                   'mirror': 'https://holygods.org/atc/' + urllib.parse.quote(p.rsplit('.', 1)[0]) + '/', 'hunks': hs})
    # 800howtrue.com: one home page (links to atruechurch.info articles) and PDFs
    if os.path.exists(f'{TMP}/800home.html'):
        b = open(f'{TMP}/800home.html', 'rb').read(); now = orig_text_words(b)
        old = st.get('home800_words')
        if old is not None and old != now: rep['home800'] = hunks(old, now)
        json.dump(now, open(f'{TMP}/home800_words.json', 'w'))
        for u in sorted(set(links(b.decode('utf-8', 'replace'), B800))):
            if urllib.parse.urlparse(u).netloc.lower().endswith('800howtrue.com') and u.lower().endswith('.pdf'):
                name = urllib.parse.unquote(u.rsplit('/', 1)[1]); info = pdf_info(u)
                if info is None or 'error' in info: continue
                was = st['pdf800'].get(name)
                if was != info: rep['pdf800'].append({'name': name, 'url': u, 'was': was, 'now': info})
    save_state(st)
    json.dump(rep, open(f'{TMP}/report.json', 'w'), indent=1, ensure_ascii=False)
    open(f'{TMP}/report.md', 'w').write(report_md(rep))
    print(f"new {len(rep['new'])}, changed {len(rep['changed'])}, gone {len(rep['gone'])}, failed {len(rep['failed'])}, "
          f"800 PDFs {len(rep['pdf800'])}, 800 home {'changed' if rep['home800'] else 'same'}")

def hunk_md(h):
    s = '…' + h['before'] + ' ' if h['before'] else ''
    if h['removed']: s += '~~' + h['removed'] + '~~ '
    if h['added']: s += '**' + h['added'] + '** '
    return s + h['after'] + '…'

def report_md(rep):
    L = [f"# Darwin's sites vs. the holygods.org mirror ({rep['when']})", '',
         'Words struck through are on the mirror but no longer on Darwin\'s page; bold words are new on his page.', '']
    if rep['new']:
        L += ['## New pages', ''] + [f"- [{x['title']}]({x['url']}) ({x['page']})" for x in rep['new']] + ['']
    for c in rep['changed']:
        L += [f"## Changed: [{c['title']}]({c['url']}) · [mirror]({c['mirror']})", '']
        L += [f"{i + 1}. {hunk_md(h)}" for i, h in enumerate(c['hunks'])] + ['']
    if rep['gone']: L += ['## Gone from atruechurch.info', ''] + [f'- {p}' for p in rep['gone']] + ['']
    if rep['home800']: L += ['## 800howtrue.com home page changed', ''] + [f'- {hunk_md(h)}' for h in rep['home800']] + ['']
    if rep['pdf800']: L += ['## 800howtrue.com PDFs', ''] + [f"- [{x['name']}]({x['url']}): was {x['was']}, now {x['now']}" for x in rep['pdf800']] + ['']
    if rep['failed']: L += ['Could not fetch (bot check), checked next time: ' + ', '.join(rep['failed']), '']
    if len(L) == 4: L.append('No changes.')
    return '\n'.join(L)

def accept(pages, all_hunks=True):
    """Record the current differences of these pages as Daniel's decision to keep the mirror as it is."""
    rep = json.load(open(f'{TMP}/report.json')); st = load_state()
    for c in rep['changed']:
        if c['page'] in pages: st['accepted'].setdefault(c['page'], []).extend(h['sig'] for h in c['hunks'])
    for x in rep['new']:
        if x['page'] in pages and x['page'] not in st['ignored_new']: st['ignored_new'].append(x['page'])
    save_state(st)

def accept_800():
    rep = json.load(open(f'{TMP}/report.json')); st = load_state()
    if os.path.exists(f'{TMP}/home800_words.json'): st['home800_words'] = json.load(open(f'{TMP}/home800_words.json'))
    for x in rep['pdf800']: st['pdf800'][x['name']] = x['now']
    save_state(st)

# ---------- mirroring one page the way tools/mirror2.py + atc_post.py + dirify.py + cachebust.py did ----------
CATS = [('Salvation', 'mischome.html', 'salvationtitle.png'), ('God', 'mischome.html', 'godtitle.png'),
        ('Controversy', 'mischome.html', 'controversytitle.png'), ('Various', 'mischome.html', 'varioustitle.png'),
        ('Family', 'mischome.html', 'familytitle.png'), ('False Churches', 'falseteachershome.html', 'falseministriesnew.png'),
        ('False Teachers', 'falseteachershome.html', 'falseteachersnew.png'),
        ('False Books, Films & Doctrines', 'falseteachershome.html', 'falsenew.png')]

def _tools():
    sys.path.insert(0, HERE)
    import refs
    if refs.VALID is None and os.path.exists(f'{REPO}/docs/data/books.json'):
        refs.VALID = {(b['s'], c) for b in json.load(open(f'{REPO}/docs/data/books.json')) for c in range(1, b['c'] + 1)}
    import mirror2, atc_post, dirify, articles_index
    return mirror2, atc_post, dirify, articles_index

def fetch_assets(p, h):
    """Images and files the page uses that the mirror doesn't have yet: fetched into docs/atc/<path>."""
    got = []
    for m in re.finditer(r'<img[^>]*\bsrc\s*=\s*["\']([^"\']+)', h, re.I):
        u = urllib.parse.urljoin(BASE + p, m.group(1).strip()); pu = urllib.parse.urlparse(u)
        if pu.netloc.lower() not in ('www.atruechurch.info', 'atruechurch.info'): continue
        path = urllib.parse.unquote(pu.path.lstrip('/'))
        dst = f'{ATC}/{path}'
        if not path or os.path.exists(dst): continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if get(BASE + urllib.parse.quote(path), dst) is not None: got.append(path)
    return got

def build(p, assets=True, flat=False):
    """The mirrored page for p (from the fresh crawl), as HTML for docs/atc/<name>/index.html."""
    mirror2, atc_post, dirify, _ = _tools()
    b = open(f'{RAW}/{fname(p)}', 'rb').read(); h = mirror2.dec(b)
    new_assets = fetch_assets(p, h) if assets else []
    mirror2.pages = mirrored_pages() | {p} | set(json.load(open(f'{TMP}/crawl.json'))['pages'] if os.path.exists(f'{TMP}/crawl.json') else [])
    mirror2.assets = {os.path.relpath(os.path.join(r, f), ATC) for r, _, fs in os.walk(ATC) for f in fs if not f.endswith('.html')}
    title, body = mirror2.restyle(p, h, {})
    flat_only = flat
    os.makedirs(f'{TMP}/build', exist_ok=True); flat = f'{TMP}/build/{stem(p)}.html'
    open(flat, 'w', encoding='utf-8').write(mirror2.TEMPLATE.format(title=html.escape(title), body=body, orig=BASE + urllib.parse.quote(p),
                                                                     origshort='atruechurch.info/' + html.escape(p)))
    if flat_only: return open(flat, encoding='utf-8').read(), new_assets  # how the 7 old .htm pages were mirrored (no post-processing)
    atc_post.process_file(flat)
    import section_anchors; section_anchors.link_one(flat)
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(open(flat, encoding='utf-8').read(), 'html.parser')
    dirify.fwd[p] = stem(p) + '/'
    for el in soup.find_all(True):
        for at in ('href', 'src'):
            if el.has_attr(at): el[at] = dirify.rewrite(el[at])
    return str(soup), new_assets

def category(p):
    _, _, _, ai = _tools(); ai.RAW = RAW
    secs = {}
    for name, idx, img in CATS:
        if idx not in secs and os.path.exists(f'{RAW}/{idx}'): secs[idx] = ai.sections(idx)
        if p in secs.get(idx, {}).get(img, []): return name
    if re.match(r'blog\d*\.html$', p): return 'Blog'
    return None

def list_add(p, title, cat):
    f = f'{ATC}/articles/index.html'; s = open(f, encoding='utf-8').read()
    slug = re.sub(r'[^a-z]+', '-', cat.lower()).strip('-')
    m = re.search(r'(<h2 id="' + slug + r'"[^>]*>.*?</h2><ul class="list">)(.*?)(</ul>)', s, re.S)
    if not m: return False
    href = '../' + urllib.parse.quote(stem(p), safe='') + '/'
    if f'href="{href}"' in m.group(2): return True
    key = lambda t: re.sub(r'^(the|a)\s+', '', html.unescape(re.sub(r'<[^>]+>', '', t)).lower().lstrip('"\'\u201c'))
    items = re.findall(r'<li>.*?</li>', m.group(2), re.S)
    items.append(f'<li><a href="{href}">{html.escape(title)}</a></li>')
    if cat != 'Blog': items.sort(key=key)
    s = s[:m.start(2)] + ''.join(items) + s[m.end(2):]
    open(f, 'w', encoding='utf-8').write(s)
    return True

def h1_title(page_html):
    m = re.search(r'<h1 class="book[^"]*"[^>]*>(.*?)</h1>', page_html, re.S)
    return ' '.join(html.unescape(re.sub(r'<sup.*?</sup>|<[^>]+>', '', m.group(1))).split()) if m else ''

def write_page(p, page_html):
    _, _, dirify, _ = _tools()
    d = f'{ATC}/{stem(p)}'; os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(page_html)
    open(f'{ATC}/{p}', 'w', encoding='utf-8').write(dirify.stub(urllib.parse.quote(stem(p), safe='') + '/'))

def finish():
    """What tools/cachebust.py does for every page: correction note, section headings, search box, search data, ?v= hashes."""
    subprocess.run([sys.executable, f'{HERE}/cachebust.py'], check=True)

def add(pages):
    done = []
    for p in pages:
        page_html, assets = build(p)
        write_page(p, page_html)
        t = h1_title(page_html); cat = category(p)
        _, _, _, ai = _tools()
        lt = ai.LIST_TITLE.get(p) or t
        if cat == 'False Teachers' and p not in ai.LIST_TITLE: lt = re.split(r',| [-\u2013\u2014] ', t)[0].strip()  # Daniel: just the name
        listed = list_add(p, lt, cat) if cat else False
        done.append({'page': p, 'title': t, 'list_title': lt, 'category': cat if listed else None, 'assets': assets,
                     'url': 'https://holygods.org/atc/' + urllib.parse.quote(stem(p)) + '/'})
    finish()
    json.dump(done, open(f'{TMP}/added.json', 'w'), indent=1)
    for d in done: print(d)

def update(pages):
    """Rebuild mirrored pages from the fresh crawl. Writes the new page next to the old one first (…/index.new.html) and
    prints the difference in the mirror's own words, so hand-made fixes on the old page can be carried over."""
    for p in pages:
        if p in EXACT:  # an exact copy: Darwin's file as it is now
            open(f'{ATC}/{p}', 'wb').write(open(f'{RAW}/{fname(p)}', 'rb').read()); print(p, 'copied'); continue
        page_html, assets = build(p)
        old = mirror_file(p)
        write_page(p, page_html)
        print(p, 'rebuilt', '(new images: ' + ', '.join(assets) + ')' if assets else '')
    st = load_state()
    for p in pages: st['accepted'].pop(p, None)
    # "Updated <date>" on the byline (Daniel 2026-12-20): the date Darwin's server gives for the page, else today
    import email.utils
    mod = json.load(open(f'{TMP}/crawl.json')).get('modified', {}) if os.path.exists(f'{TMP}/crawl.json') else {}
    for p in pages:
        try: st.setdefault('updated', {})[p] = email.utils.parsedate_to_datetime(mod[p]).date().isoformat()
        except Exception: st.setdefault('updated', {})[p] = time.strftime('%Y-%m-%d')
    save_state(st)
    finish()

if __name__ == '__main__':
    cmd, args = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ('', [])
    if cmd == 'crawl': crawl(resume='--resume' in args)
    elif cmd == 'check': check()
    elif cmd == 'add': add(args)
    elif cmd == 'update': update(args)
    elif cmd == 'accept': accept(args)
    elif cmd == 'accept800': accept_800()
    elif cmd == 'build':  # preview only: write the page as it would be mirrored to /tmp/mirror-sync/build/<name>.html
        for p in args:
            h, _ = build(p); open(f'{TMP}/build/{stem(p)}.out.html', 'w', encoding='utf-8').write(h); print(f'{TMP}/build/{stem(p)}.out.html')
    else: print(__doc__)
