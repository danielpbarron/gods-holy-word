# Link preview images: the picture chat apps show when a link to one of our pages is pasted (Daniel 2026-12-22).
#
#   python3 tools/link_previews.py                draw every missing or out-of-date image, delete the old ones, write the tags
#   python3 tools/link_previews.py --all          draw every image again
#   python3 tools/link_previews.py --only welcome,john/3,atc/lordisaman    just these pages
#   python3 tools/link_previews.py --check        change nothing; list pages whose image or tags are missing or out of date
#                                                 (exit code 1 if there are any). Needs no browser.
#
# Run it after tools/cachebust.py whenever a page was added or changed, and commit docs/img/previews/ in the same push
# (README, "Publishing"). Drawing needs node, Playwright and the network (for the fonts). What each kind of page looks like:
#   chapters    an open Bible turned to the chapter (Daniel 2026-12-28)               tools/chapter_previews.js
#   articles    the front page of a newspaper, the title its headline (the same day)  tools/article_previews.js
#   books       an open Bible at the start of the book (Daniel 2026-12-29)            tools/book_previews.js
#   book lists  a closed Bible, for english/ and espanol/ (Daniel 2026-12-29)           tools/cover_previews.js
#   tracts      the design itself                                                     tools/tract_previews.js
#   the rest    a printed sheet on a desk                                             tools/link_previews_shoot.js
#
# Each image is docs/img/previews/<page>.jpg, and the page names it <page>.jpg?v=<hash>. The name stays the same, so that
# a preview a chat app made or kept before a change still finds its picture (Daniel 2026-12-24: one posted just after a change
# had none). Until then the hash was part of the name; worker/index.js answers those addresses with today's picture.
# The hash covers the page's HTML (without these tags), its stylesheets
# and the pictures they use, its own pictures, and the script that draws it. So a change to style.css redraws every image. Most pictures
# that look the same come out as the same bytes, which git stores once.
import glob, hashlib, html, json, os, re, subprocess, sys, urllib.parse
from bs4 import BeautifulSoup
import addresses, changes, exact, feed, home_icon
from articles_index import CLAUDE_HELD

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.normpath(os.path.join(HERE, '..', 'docs'))
OUT = os.path.join(D, 'img', 'previews')
SHOOT = os.path.join(HERE, 'link_previews_shoot.js')
SHOOT_TRACTS = os.path.join(HERE, 'tract_previews.js')
SHOOT_CHAPTERS = os.path.join(HERE, 'chapter_previews.js')
SHOOT_BOOKS = os.path.join(HERE, 'book_previews.js')
OPEN = os.path.join(HERE, 'open_bible.js')      # the open Bible of the chapters and books
SHOOT_ARTICLES = os.path.join(HERE, 'article_previews.js')
SHOOT_COVERS = os.path.join(HERE, 'cover_previews.js')
COVER = os.path.join(HERE, 'note_card.html')    # the Bible it draws
SHARED = os.path.join(HERE, 'preview_run.js')   # used by these scripts
SITE = 'https://holygods.org/'
W, H = 1200, 630
ARTICLES = 'atc/articles/index.html'

# Public pages that aren't on the Articles list: the home page, the book list, About, and every book and chapter
EXTRA = ['home/index.html', 'english/index.html', 'about/index.html'] + [
    f'{book}/{c}index.html' for book, n in addresses.CHAPTERS.items() for c in ['', *(f'{i}/' for i in range(1, n + 1))]]

# Pages that are shared by hand but linked from nowhere yet: the Spanish pages (Daniel 2026-12-26: a link he pasted had no
# preview) and the tract designs (tools/tracts.py; shared by QR code, their list linked from About). They get a picture and tags like any public page, and stay out of pages(), so out of the sitemap.
UNLINKED = ['espanol', 'tract', 'tracts', 'thanks',
            'voices',      # the plan to have Scripture read aloud, for the believers Daniel sends it to (2026-12-29)
            # From Creation To Eternity and its five parts, until Daniel puts them on the Articles list
            'claude/timeline', 'claude/creation-to-babel', 'claude/abram-to-joshua', 'claude/judges-to-christ', 'claude/christ-until-now', 'claude/end-times']
# Claude's articles taken off the Articles list until Daniel has checked them (articles_index.py) keep their pictures too.

BLOCK = re.compile(r'<!--lp-->.*?<!--/lp-->\n?', re.S)
OLD_TAGS = re.compile(r'<meta (?:property="og:|name="twitter:)[^>]*>\n?')
REFRESH = re.compile(r'http-equiv=["\']?refresh', re.I)


def read(page):
    return open(os.path.join(D, page), encoding='utf-8').read()


def pages():
    """The public pages: the welcome page, the Articles list, everything it links to on this site, EXTRA, and the articles on what
    has changed that have come out (tools/changes.py). Redirects,
    the 404 page, Darwin's exact copies and anything unlisted stay out. tools/sitemap.py lists these pages for search engines.
    The unlinked Spanish pages are not here (see unlinked()), so they are not in the sitemap."""
    found = ['index.html', ARTICLES]
    main = BeautifulSoup(read(ARTICLES), 'html.parser').select_one('main')
    for a in main.select('a[href]'):
        u = urllib.parse.urlparse(a['href'])
        if u.scheme or u.netloc or not u.path: continue
        p = os.path.normpath(os.path.join(os.path.dirname(ARTICLES), urllib.parse.unquote(u.path)))
        if os.path.isdir(os.path.join(D, p)): p = os.path.join(p, 'index.html')
        found.append(p)
    out = []
    for p in dict.fromkeys(found + EXTRA + changes.public()):
        f = os.path.join(D, p)
        if not p.endswith('.html') or p == '404.html' or exact.is_exact(f): continue
        if not os.path.isfile(f):
            print('public page missing:', p); continue
        if REFRESH.search(read(p)[:3000]): continue
        out.append(p)
    return out


def unlinked():
    """The built pages under UNLINKED: they get a preview and are in no list for search engines."""
    num = lambda p: [(0, int(x), '') if x.isdigit() else (1, 0, x) for x in p.split('/')[:-1]]   # book page, then 1, 2, 3 …
    out = []
    for top in UNLINKED:
        found = [os.path.relpath(f, D) for f in glob.glob(f'{D}/{top}/**/index.html', recursive=True)]
        out += [p for p in sorted(found, key=num) if not REFRESH.search(read(p)[:3000])]
    held = [os.path.normpath(os.path.join('atc', u, 'index.html')) for arts in CLAUDE_HELD.values() for u, _ in arts]
    return out + changes.drafts() + [p for p in held if p not in pages()]


def previewed():
    """Every page that gets a preview: the public ones and the unlinked ones."""
    return list(dict.fromkeys(pages() + unlinked()))


def name(page):
    """atc/lordisaman/index.html -> atc/lordisaman; index.html, the bare address -> welcome"""
    return re.sub(r'(?:^|/)index\.html$', '', page) or 'welcome'


def address(page):
    path = '' if page == 'index.html' else name(page) + '/' if page.endswith('/index.html') else page
    return SITE + urllib.parse.quote(path)


def strip(s):
    return BLOCK.sub('', s)


_files = {}
def file_hash(path):
    """Hash of a file; for a stylesheet, of the pictures it uses too."""
    if path not in _files:
        if not os.path.isfile(path): return 'missing'
        b = open(path, 'rb').read(); h = hashlib.md5(b)
        if path.endswith('.css'):
            for u in re.findall(r'url\(["\']?([^"\')]+)', b.decode('utf-8')):
                if not re.match(r'data:|https?:|//', u):
                    h.update(file_hash(os.path.normpath(os.path.join(os.path.dirname(path), u.split('?')[0]))).encode())
        _files[path] = h.hexdigest()
    return _files[path]


def page_hash(page):
    s = re.sub(r'\?v=[0-9a-f]+', '', feed.without(home_icon.without(strip(read(page)))))
    h = hashlib.md5(s.encode())
    script = script_for(page)
    h.update(file_hash(script).encode())   # the drawing's own style
    if script in (SHOOT_CHAPTERS, SHOOT_BOOKS, SHOOT_ARTICLES, SHOOT_COVERS): h.update(file_hash(SHARED).encode())
    if script == SHOOT_COVERS: h.update(file_hash(COVER).encode())
    if script in (SHOOT_CHAPTERS, SHOOT_BOOKS): h.update((file_hash(OPEN) + str(how_far(page))).encode())
    if script == SHOOT_CHAPTERS:
        for p in then(page): h.update(verses(p).encode())
    if script == SHOOT_BOOKS and not os.path.isfile(os.path.join(D, os.path.dirname(page), '2', 'index.html')):
        h.update(verses(os.path.dirname(page) + '/1/index.html').encode())   # a book of one chapter shows its verses
    here = os.path.dirname(os.path.join(D, page))
    refs = re.findall(r'<link[^>]*href="([^"]+\.css)"', s) + re.findall(r'<img[^>]*src="([^"]+)"', s)
    deps = [os.path.normpath(os.path.join(here, urllib.parse.unquote(html.unescape(u)).split('?')[0])) for u in refs
            if not re.match(r'data:|https?:|//', u)]
    for f in deps: h.update(file_hash(f).encode())
    return h.hexdigest()[:10]


def slug(page):
    return re.sub(r'[^A-Za-z0-9]+', '-', name(page)).strip('-')


def image(page):
    return f'{slug(page)}.jpg'


def words(el):
    return ' '.join(el.get_text().split())


def describe(soup):
    """The page's own description if it has one, else the start of its first real paragraph."""
    m = soup.select_one('meta[name="description"]')
    if m: return m['content']
    body = soup.select_one('main .body') or soup.select_one('main')
    for x in body.select('sup, .notes, .toc, .note-box, script, style'): x.decompose()
    best = ''
    for p in body.select('p, blockquote, li, div'):
        if p.name == 'div' and p.find(['p', 'div', 'blockquote', 'ul', 'ol', 'table']): continue
        t = words(p)
        if '@' in t or re.match(r'[(\[]?see also|from:|sent:|to:|subject:', t, re.I): continue
        if len(t) >= 60: best = t; break
        if len(t) > len(best): best = t
    if len(best) < 45:   # video and picture pages with hardly any text: say whose page it is instead
        by = soup.select_one('main .crumbs')
        by = re.search(r'(?:^|· )(by [^·]+)', words(by)) if by else None
        if by: best = by.group(1).strip()[0].upper() + by.group(1).strip()[1:]
    if len(best) > 200:
        best = re.sub(r'\s+\S*$', '', best[:200])
        if best.rfind('(') > best.rfind(')'): best = best[:best.rfind('(')]   # don't stop inside a reference
        best = best.rstrip(' ,;:–—-') + '…'
    return best


def tags(page):
    s = strip(read(page)); head = s.split('</head>')[0]
    soup = BeautifulSoup(head if '<meta name="description"' in head else s, 'html.parser')
    title = ' '.join(soup.title.get_text().split()).split(' · ')[0]
    rows = [('property', 'og:title', title), ('property', 'og:description', describe(soup)),
            ('property', 'og:url', address(page)),
            ('property', 'og:image', f'{SITE}img/previews/{image(page)}?v={page_hash(page)}'),
            ('property', 'og:image:width', W), ('property', 'og:image:height', H),
            ('name', 'twitter:card', 'summary_large_image')]
    return '<!--lp-->' + '\n'.join(f'<meta {k}="{n}" content="{html.escape(str(v))}">' for k, n, v in rows if v != '') + '<!--/lp-->\n'


def with_tags(page):
    s = strip(read(page))
    return s.replace('</head>', tags(page) + '</head>', 1)


def drop_old_tags(page):
    """Preview tags written by hand before this script."""
    s = read(page); t = strip(s)
    if OLD_TAGS.search(t.split('</head>')[0]):
        head, rest = t.split('</head>', 1)
        write(page, OLD_TAGS.sub('', head) + '</head>' + rest)


def write(page, s):
    open(os.path.join(D, page), 'w', encoding='utf-8').write(s)


def untag_others(public):
    """Tags left on pages that are no longer public."""
    n = 0
    for f in exact.skip(glob.glob(f'{D}/**/*.html', recursive=True)):
        p = os.path.relpath(f, D)
        if p in public: continue
        s = read(p); t = strip(s)
        if t != s: write(p, t); n += 1
    return n


def check():
    """[(page, what is wrong)] for every page with a preview that isn't up to date, plus images no page uses."""
    bad = []; used = set(); have = set(os.listdir(OUT)) if os.path.isdir(OUT) else set()
    for p in previewed():
        img = image(p); used.add(img)
        if img not in have:
            bad.append((name(p), 'image missing'))
        elif read(p) != with_tags(p):
            bad.append((name(p), 'image or tags out of date'))
    return bad + [(x, 'image no page uses') for x in sorted(have - used)]


def reminder():
    """For cachebust.py: one line saying whether this script has to be run."""
    n = len(check())
    return f'{n} out of date: now run python3 tools/link_previews.py' if n else 'all up to date'


def shoot(script, jobs):
    if jobs: subprocess.run(['node', script, D], input=json.dumps(jobs), text=True, check=True)


def is_tract(page):
    """The tract designs have looks and fonts of their own: tract_previews.js draws them, filling the picture. It also draws
    the card of their list page, which shows five of them."""
    return bool(re.match(r'(?:tract/[^/]+|tracts)/index\.html$', page))


CHAPTER = re.compile(r'(espanol/)?([^/]+)/(\d+)/index\.html$')
BOOK = re.compile(r'(espanol/)?([^/]+)/index\.html$')
ORDER = [(b, n) for b, last in addresses.CHAPTERS.items() for n in range(1, last + 1)]   # every chapter, Genesis 1 to Revelation 22


def script_for(page):
    """The script that draws this page's picture."""
    if is_tract(page): return SHOOT_TRACTS
    if page in ('english/index.html', 'espanol/index.html'): return SHOOT_COVERS
    if CHAPTER.match(page): return SHOOT_CHAPTERS
    if is_book(page): return SHOOT_BOOKS
    if page.startswith(('atc/', 'claude/')): return SHOOT_ARTICLES
    return SHOOT


def is_book(page):
    m = BOOK.match(page)
    return bool(m) and (m.group(2) in addresses.CHAPTERS if not m.group(1) else 'data-page="spanish/' in read(page))


# How far into the Bible each chapter begins, 0 to 1, by the length of the text before it, so that the Bible of the picture has
# the right number of pages turned (Daniel 2026-12-29). Written down once, so that a changed word doesn't move every chapter.
FAR = json.load(open(os.path.join(HERE, 'how_far.json'), encoding='utf-8'))

def how_far(page):
    """The place of a chapter, or of a book's first chapter."""
    m = CHAPTER.match(page); es, book, n = m.groups() if m else (*BOOK.match(page).groups(), 1)
    if es: book = re.search(r'data-page="spanish/([a-z0-9-]+?)(?:-\d+)?"', read(page)).group(1)
    return FAR[book][int(n) - 1]


_verses = {}
def verses(page):
    if page not in _verses: _verses[page] = re.search(r'<article class="chapter".*?</article>', read(page), re.S).group(0)
    return _verses[page]


def then(page):
    """The chapters after a short one that show beside it on the open pages (which hold about 1,150 letters)."""
    room = lambda p: len(re.sub(r'<sup.*?</sup>|<[^>]+>', '', verses(p))) + 15 * verses(p).count('<div>')   # poems have short lines
    es, book, n = CHAPTER.match(page).groups(); out = []; full = room(page)
    after = [f'{es}{book}/{i}/index.html' for i in range(int(n) + 1, int(n) + 9)] if es else [f'{b}/{i}/index.html' for b, i in ORDER[ORDER.index((book, int(n))) + 1:][:8]]
    for p in after:
        if full >= 1500 or not os.path.isfile(os.path.join(D, p)): break
        out.append(p); full += room(p)
    return out


def job(page, was):
    j = {'path': '/' + urllib.parse.quote(page), 'out': os.path.join(OUT, image(page)), 'was': was}
    if script_for(page) == SHOOT_BOOKS: j['at'] = how_far(page)
    if script_for(page) == SHOOT_CHAPTERS: j |= {'at': how_far(page), 'then': ['/' + p for p in then(page)]}
    return j


def build(redraw=False, only=None):
    public = previewed()
    slugs = [slug(p) for p in public]
    assert len(set(s.lower() for s in slugs)) == len(slugs), 'two pages share an image name'
    if only:
        unknown = set(only) - {name(p) for p in public}
        if unknown: sys.exit('not a page with a preview: ' + ', '.join(sorted(unknown)))
    chosen = [p for p in public if not only or name(p) in only]
    os.makedirs(OUT, exist_ok=True)
    for p in chosen: drop_old_tags(p)
    have = lambda p: os.path.join(OUT, image(p)) if os.path.isfile(os.path.join(OUT, image(p))) else None
    # a page whose tags don't name today's hash gets its picture drawn again
    draw = [p for p in chosen if redraw or not have(p) or read(p) != with_tags(p)]
    print(f'{len(public)} pages with a preview, {len(draw)} images to draw')
    for script in (SHOOT, SHOOT_TRACTS, SHOOT_ARTICLES, SHOOT_COVERS, SHOOT_BOOKS, SHOOT_CHAPTERS):
        shoot(script, [job(p, have(p)) for p in draw if script_for(p) == script])
    for p in chosen:
        t = with_tags(p)
        if t != read(p): write(p, t)
    if not only:
        print('tags removed from pages that no longer get a preview:', untag_others(set(public)))
        keep = {image(p) for p in public}
        for x in set(os.listdir(OUT)) - keep: os.remove(os.path.join(OUT, x))


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--check' in args:
        bad = check()
        for b in bad: print(f'{b[0]}: {b[1]}')
        print(f'{len(bad)} to fix; run python3 tools/link_previews.py' if bad else 'Every public page has an up-to-date link preview (and every unlinked Spanish page).')
        sys.exit(1 if bad else 0)
    only = args[args.index('--only') + 1].split(',') if '--only' in args else None
    build(redraw='--all' in args, only=only)
