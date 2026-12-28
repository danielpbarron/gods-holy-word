# The articles on holygods.org as plain text for loading into an AI, each with its author, its web page and its footnotes.
# tools/ai_files.py writes the files.
#
#   whole()          every article in one file; whole(date, True) for Darwin's only
#   by_section()     one file per section of the Articles list
#
# Takes every article on the Articles list (docs/atc/articles/), grouped as there, plus Darwin's articles that are left off
# the list only because they are reached from another article (a person's second article, "Where Do We Stand?" parts 2-3, ...).
# Claude's articles are included only when they are on the list (CLAUDE_LIST in tools/articles_index.py).
import functools, multiprocessing, os, re, sys, urllib.parse
from bs4 import BeautifulSoup, NavigableString, Comment

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import addresses, pages
from ai_text import LLM, bullets

D, SITE = pages.D, pages.SITE

# Darwin's articles not on the list because another article leads to them (tools/articles_index.py skip/extra)
UNLISTED = {
    'God': ['wordsforthefearofgod'],
    'Controversy': ['falsewine1'],
    'Various': ['stand2', 'stand3'],
    'False Teachers': ['macsonship', 'macshypocrisy', 'macarthuronsuicide', 'praiseshayford', 'macstudybible', 'macletter1',
                       'macresponse', 'hunt2', 'saulssuicide', 'wolveswhoteachgoddoesnotsendpeopletohell',
                       'AndersonCorrectingtheKJVB', "anderson'stwistedeternalsecurity"],
}
ROMAN = {pages.roman(n): n for n in range(1, 1000)}
BLOCK = {'p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'ul', 'ol', 'table', 'tr', 'section', 'center', 'dl', 'dt', 'dd', 'figure', 'hr'}

def walk(el, base, fnmap, out):
    for c in el.children:
        if isinstance(c, Comment): continue
        if isinstance(c, NavigableString):
            out.append(re.sub(r'\s*\n\s*', ' ', str(c))); continue
        n = c.name
        cls = c.get('class') or []
        if n in ('script', 'style', 'noscript', 'nav', 'button', 'form', 'input'): continue
        if 'trackbacks' in cls or 'correction' in cls or 'crumbs' in cls: continue
        if n == 'section' and 'notes' in cls: continue   # the footnotes are listed on their own after the article
        if c.get('hidden') is not None: continue
        if n == 'sup' and 'fn' in cls:   # two markers have no link, because Darwin's article has no note with that number
            out.append(f"[{fnmap[c.a['href']] if c.a else ROMAN[c.get_text().strip()]}]"); continue
        if n == 'br': out.append('\n'); continue
        if n == 'img':
            alt = (c.get('alt') or '').strip()
            if alt and not re.match(r'^(image|img|photo|picture)?\d*$', alt, re.I): out.append(' [Image: %s] ' % alt)
            continue
        if n == 'iframe':
            src = c.get('src') or ''
            if src: out.append('\n[Embedded video: <%s>]\n' % urllib.parse.urljoin(base, src))
            continue
        if n == 'a' and c.get('href') and 'ref' not in cls and 'n' not in cls:
            inner = []; walk(c, base, fnmap, inner); t = ''.join(inner)
            href = c['href']
            if href.startswith('#') or href.startswith('javascript'): out.append(t); continue
            if href.startswith('mailto:'):
                addr = href[7:]
                out.append(t if addr in t else '%s <%s>' % (t, addr)); continue
            u = urllib.parse.urljoin(base, href)
            if addresses.is_scripture(u):
                out.append(t); continue                       # Scripture link: the reference is the text
            tt = t.strip()
            out.append(t if (not tt or tt.rstrip('/') == u.rstrip('/') or tt in u) and tt.startswith('http') else '%s \x01%s\x02' % (t, u))
            continue
        if n in ('b', 'strong'):
            inner = []; walk(c, base, fnmap, inner); t = ''.join(inner)
            out.append('**%s**' % t if t.strip() else t); continue
        if n in ('i', 'em'):
            inner = []; walk(c, base, fnmap, inner); t = ''.join(inner)
            out.append('*%s*' % t if t.strip() else t); continue
        if n == 'blockquote':
            inner = []; walk(c, base, fnmap, inner)
            t = clean(''.join(inner))
            out.append('\n\n' + '\n'.join(('> ' + l) if l.strip() else '>' for l in t.split('\n')) + '\n\n'); continue
        if n in ('h1', 'h2', 'h3', 'h4') or (n == 'p' and 'sec' in cls):
            inner = []; walk(c, base, fnmap, inner); t = clean(''.join(inner)).replace('\n', ' ')
            if t: out.append('\n\n## %s\n\n' % t.replace('**', ''))
            continue
        if n == 'li':
            inner = []; walk(c, base, fnmap, inner); out.append('\n- ' + clean(''.join(inner)).replace('\n', '\n  ') + '\n'); continue
        if n in ('td', 'th'):
            inner = []; walk(c, base, fnmap, inner); out.append(' ' + clean(''.join(inner)).replace('\n', ' ') + ' |'); continue
        if n in BLOCK: out.append('\n\n')
        walk(c, base, fnmap, out)
        if n in BLOCK: out.append('\n\n')

def clean(t):
    t = t.replace('\xa0', ' ')
    t = re.sub(r'[ \t\r\f\v]+', ' ', t)
    t = re.sub(r' *\n *', '\n', t)
    t = re.sub(r'\*\*(\s*)\*\*', r'\1', t)
    t = re.sub(r'(\[\d+\])(?=[^\W\d_])', r'\1 ', t)   # a footnote marker that touches the next word
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip()

def article(path, url):
    """(title, subtitle, byline, text, [footnotes])"""
    s = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser')
    notes = s.select('section.notes > ol > li')
    fnmap = {'#' + li['id']: ROMAN[li.select_one('a.n').get_text().strip()] for li in notes}   # '#n-12' -> 6 when the page shows vi
    def line(el):
        if not el: return ''
        for sup in el.select('sup.fn'): sup.replace_with(f"[{fnmap[sup.a['href']]}]")   # a footnote on the title
        return ' '.join(el.get_text().split())
    h1 = s.select_one('h1.book')
    title = line(h1) or (h1 and h1.img and h1.img.get('alt')) or os.path.basename(os.path.dirname(path))
    by = line(s.select_one('p.crumbs'))
    out = []; walk(s.select_one('div.body') or s.select_one('div.read') or s.body, url, fnmap, out)
    text = re.sub(r'(?m)^[ |]*\|[ |]*$', '', clean(''.join(out)))   # table rows of pictures
    nt = []
    for li in notes:
        o = []; walk(li.find('div') or li, url, fnmap, o)
        nt.append(f"[{fnmap['#' + li['id']]}] " + clean(''.join(o)).replace('\n', '\n    '))
    return title, line(s.select_one('p.sub')), by, clean(text) or '(This page holds only pictures. See its web page.)', nt

def fix(t):
    return re.sub(r'\n{4,}', '\n\n\n', t).replace('\x01', '<').replace('\x02', '>')

def entry(job):
    """An article as text: (its place, title, author, the text)"""
    section, rel = job
    path, url = os.path.join(D, rel, 'index.html'), SITE + urllib.parse.quote(rel, safe="/'")
    title, sub, by, text, notes = article(path, url)
    claude = rel.startswith('claude/')
    head = ['=' * 72, f'ARTICLE: {title}']
    if sub: head.append(f'SUBTITLE: {sub}')
    head.append('AUTHOR: ' + ("Claude (a LLM made by Anthropic), written in the manner of Darwin Fish's articles. NOT written by Darwin Fish"
                              if claude else 'Darwin Fish (A True Church)'))
    if by: head.append(f'Byline: {by}')
    head += [f'Section: {section}', f'Web page: {url}']
    if not claude: head.append(f'Original: https://www.atruechurch.info/{rel.split("/")[1]}.html')
    who = 'Claude' if claude else 'Darwin Fish'
    title = re.sub(r'\[\d+\]', '', title)
    block = '\n'.join(head + ['=' * 72]) + '\n\n' + text
    if notes: block += f'\n\nFootnotes to "{title}" ({who}):\n' + '\n'.join(notes)
    return section, title, who, fix(block)

@functools.cache
def entries():
    """Every article, in the order of the Articles list."""
    lst = BeautifulSoup(open(f'{D}/atc/articles/index.html', encoding='utf-8').read(), 'html.parser')
    jobs, seen = [], set()
    for h in lst.select('h2.sec'):
        section = h.get_text().strip()
        for href in [a['href'] for a in h.find_next_sibling('ul').select('li > a')] + [f'../{x}/' for x in UNLISTED.get(section, [])]:
            rel = urllib.parse.unquote(urllib.parse.urljoin(SITE + 'atc/articles/', href)[len(SITE):])
            if rel in seen or not os.path.exists(os.path.join(D, rel, 'index.html')): continue
            seen.add(rel); jobs.append((section, rel))
    with multiprocessing.get_context('fork').Pool() as pool: return pool.map(entry, jobs, chunksize=8)

def front(date, darwin_only):
    es = entries()
    his, claudes = (sum(e[2] == w for e in es) for w in ('Darwin Fish', 'Claude'))
    return f"""ARTICLES FROM HOLYGODS.ORG
Plain-text edition for loading into a LLM or other software
Generated {date} from https://holygods.org/atc/articles/

{LLM}

WHO WROTE WHAT (read this first)
""" + bullets(
        f'{his} articles are by DARWIN FISH of A True Church (www.atruechurch.info, www.800howtrue.com), mirrored on holygods.org. '
        'Each one says "AUTHOR: Darwin Fish" and gives the address of the original.',
        "This file holds only Darwin Fish's articles." if darwin_only or not claudes else
        (f"{claudes} articles were" if claudes > 1 else "One article was") + " written by CLAUDE (a LLM made by Anthropic) in the manner of "
        "Darwin Fish's articles. " + ("Each one says" if claudes > 1 else "It says") + ' "AUTHOR: Claude". ' +
        ("They are" if claudes > 1 else "It is") + " NOT Darwin Fish's work and must not be quoted as his.") + """

Contact: Darwin Fish, P. O. Box 130, Moodys, OK 74444, USA. 1-800-HOW-TRUE.
We love correction (Proverbs 12:1). If anything here is wrong, please tell us: feedback@atruechurch.info.

HOW THIS FILE IS LAID OUT
""" + bullets(
        'Articles are grouped in the sections of the Articles list on holygods.org. Each section starts with a line of # signs and '
        '"SECTION:". Each article starts with a line of = signs, then ARTICLE, AUTHOR and its web page.',
        '"## " marks a heading inside an article. Lines starting with "> " are quotations (often Scripture).',
        'Footnote markers are numbers in square brackets, e.g. [3], the same numbers that the web page shows as roman numerals. The '
        'footnotes follow each article.',
        '*Asterisks* mark italics and **double asterisks** mark bold. Links are written as <https://...>.',
        "Scripture is quoted as each article's author wrote it (Darwin's articles often quote the NKJV). Scripture references are plain "
        'text; Darwin Fish\'s translation "God\'s Holy Word" is in the companion files listed in https://holygods.org/download/start-here.txt.',
        'Pictures are not included; where a picture has a caption it appears as [Image: ...].')

def sections(darwin_only):
    """[(section, its articles as text)]"""
    out = {}
    for section, title, who, block in entries():
        if who == 'Claude' and darwin_only: continue
        out.setdefault(section, []).append(block)
    return [(s, '#' * 72 + f'\nSECTION: {s}\n' + '#' * 72 + '\n\n' + '\n\n\n'.join(blocks)) for s, blocks in out.items()]

def whole(date, darwin_only=False):
    listed = '\n'.join(f'- {section}: {title} ({who})' for section, title, who, _ in entries() if who != 'Claude' or not darwin_only)
    return '\n\n\n'.join([f'{front(date, darwin_only)}\n\nCONTENTS\n{listed}'] + [t for _, t in sections(darwin_only)]) + '\n\n[End of file]\n'

def by_section(date, darwin_only=False):
    """{file name: text}"""
    slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
    return {f'{i + 1:02}-{slug(s)}.txt': f'{front(date, darwin_only)}\n\nThis file holds one section of the articles: {s}.\n\n\n{t}\n\n[End of file]\n'
            for i, (s, t) in enumerate(sections(darwin_only))}
