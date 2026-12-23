"""Build one plain-text file of the articles on holygods.org, for loading into an AI.

Usage: python3 -I tools/ai_articles.py <website clone> <out.txt>

Takes every article on the Articles list (docs/atc/articles/), grouped as there, plus Darwin's articles
that are left off the list only because they are reached from another article (a person's second article,
"Where Do We Stand?" parts 2-3, ...). Claude's articles are included only when they are on the Articles list
(CLAUDE_LIST in tools/articles_index.py); the unlisted ones stay out. Each article names its author.
"""
import re, sys, os, html, datetime, urllib.parse
from bs4 import BeautifulSoup, NavigableString, Comment

ARGS = [a for a in sys.argv[1:] if not a.startswith('--')]
DARWIN_ONLY = '--darwin-only' in sys.argv
REPO, OUT = ARGS[0], ARGS[1]
DOCS = os.path.join(REPO, 'docs')
SITE = 'https://holygods.org/'
sys.path.insert(0, os.path.join(REPO, 'tools'))
import addresses

# Darwin's articles not on the list because another article leads to them (tools/articles_index.py skip/extra)
UNLISTED = {
    'God': ['wordsforthefearofgod'],
    'Controversy': ['falsewine1'],
    'Various': ['stand2', 'stand3'],
    'False Teachers': ['macsonship', 'macshypocrisy', 'macarthuronsuicide', 'praiseshayford', 'macstudybible', 'macletter1',
                       'macresponse', 'hunt2', 'saulssuicide', 'wolveswhoteachgoddoesnotsendpeopletohell',
                       'AndersonCorrectingtheKJVB', "anderson'stwistedeternalsecurity"],
}
BLOCK = {'p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'ul', 'ol', 'table', 'tr', 'section', 'center', 'dl', 'dt', 'dd', 'figure', 'hr'}

def absu(base, href):
    u = urllib.parse.urljoin(base, href)
    return u

def walk(el, base, fnmap, out):
    for c in el.children:
        if isinstance(c, Comment): continue
        if isinstance(c, NavigableString):
            out.append(re.sub(r'\s*\n\s*', ' ', str(c))); continue
        n = c.name
        cls = c.get('class') or []
        if n in ('script', 'style', 'noscript', 'nav', 'button', 'form', 'input'): continue
        if 'trackbacks' in cls or 'correction' in cls or 'crumbs' in cls: continue
        if c.get('hidden') is not None: continue
        if n == 'sup' and 'fn' in cls:
            a = c.find('a'); m = re.search(r'r-(\d+)', a.get('id', '') if a else '')
            if m and int(m.group(1)) in fnmap: out.append('[%d]' % fnmap[int(m.group(1))]); continue
        if n == 'br': out.append('\n'); continue
        if n == 'img':
            alt = (c.get('alt') or '').strip()
            if alt and not re.match(r'^(image|img|photo|picture)?\d*$', alt, re.I): out.append(' [Image: %s] ' % alt)
            continue
        if n == 'iframe':
            src = c.get('src') or ''
            if src: out.append('\n[Embedded video: <%s>]\n' % absu(base, src))
            continue
        if n == 'a' and c.get('href') and 'ref' not in cls and 'n' not in cls:
            inner = []; walk(c, base, fnmap, inner); t = ''.join(inner)
            href = c['href']
            if href.startswith('#') or href.startswith('javascript'): out.append(t); continue
            if href.startswith('mailto:'):
                addr = href[7:]
                out.append(t if addr in t else '%s <%s>' % (t, addr)); continue
            u = absu(base, href)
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
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip()

def article(path, url):
    s = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser')
    root = s.select_one('div.read') or s.body
    title = s.select_one('h1.book')
    t = ' '.join(title.get_text().split()) if title else os.path.basename(os.path.dirname(path))
    if title and not t:
        im = title.find('img'); t = (im.get('alt') if im else '') or t
    sub = s.select_one('p.sub')
    crumbs = s.select_one('p.crumbs')
    by = ' '.join(crumbs.get_text().split()) if crumbs else ''
    by = re.sub(r'^Articles\s*·\s*', '', by)
    notes = s.select('section.notes ol > li')
    fnmap = {}
    for i, li in enumerate(notes):
        m = re.match(r'n-(\d+)', li.get('id', ''))
        if m: fnmap[int(m.group(1))] = i + 1
    body = s.select_one('div.body') or root
    out = []; walk(body, url, fnmap, out)
    text = clean(''.join(out))
    nt = []
    for li in notes:
        m = re.match(r'n-(\d+)', li.get('id', ''))
        d = li.find('div') or li
        o = []; walk(d, url, fnmap, o)
        nt.append('[%d] %s' % (fnmap.get(int(m.group(1)), 0) if m else 0, clean(''.join(o)).replace('\n', '\n    ')))
    return t, (' '.join(sub.get_text().split()) if sub else ''), by, text, nt

def fix(t):
    return t.replace('\x01', '<').replace('\x02', '>')

def main():
    lst = BeautifulSoup(open(os.path.join(DOCS, 'atc', 'articles', 'index.html'), encoding='utf-8').read(), 'html.parser')
    groups = []
    for h in lst.select('h2.sec'):
        ul = h.find_next_sibling('ul')
        items = [a['href'] for a in ul.select('li > a')]
        groups.append((h.get_text().strip(), items))
    seen = set(); parts = []; contents = []; counts = {'darwin': 0, 'claude': 0}
    for cat, items in groups:
        hrefs = list(items) + ['../%s/' % x for x in UNLISTED.get(cat, [])]
        arts = []
        for href in hrefs:
            url = urllib.parse.urljoin(SITE + 'atc/articles/', href)
            rel = urllib.parse.unquote(url[len(SITE):])
            path = os.path.join(DOCS, rel, 'index.html')
            if rel in seen or not os.path.exists(path): continue
            if DARWIN_ONLY and rel.startswith('claude/'): continue
            seen.add(rel)
            t, sub, by, text, nt = article(path, url)
            who = 'Claude' if rel.startswith('claude/') else 'Darwin Fish'
            counts['claude' if who == 'Claude' else 'darwin'] += 1
            src = ''
            if who == 'Darwin Fish':
                name = rel.split('/')[1]
                src = 'Original: https://www.atruechurch.info/%s.html' % name
            head = ['=' * 72, 'ARTICLE: %s' % t]
            if sub: head.append('SUBTITLE: %s' % sub)
            head.append('AUTHOR: %s' % ("Claude (an AI made by Anthropic), written in the manner of Darwin Fish's articles. NOT written by Darwin Fish" if who == 'Claude' else 'Darwin Fish (A True Church)'))
            if by: head.append('Byline: %s' % by)
            head.append('Section: %s' % cat)
            head.append('Web page: %s' % url)
            if src: head.append(src)
            head.append('=' * 72)
            block = '\n'.join(head) + '\n\n' + text
            if nt: block += '\n\nFootnotes to "%s" (%s):\n' % (t, who) + '\n'.join(nt)
            arts.append(block)
            contents.append('- %s: %s (%s)' % (cat, t, who))
        if arts:
            parts.append('\n\n' + '#' * 72 + '\nSECTION: %s\n' % cat + '#' * 72 + '\n\n' + '\n\n\n'.join(arts))
    claude_part = ("- This file holds only Darwin Fish's articles." if DARWIN_ONLY else
        f"""- {counts['claude']} article(s) were written by CLAUDE (an AI made by Anthropic) in the manner of Darwin Fish's
  articles. Each one says "AUTHOR: Claude". They are NOT Darwin Fish's work and must not be quoted as his.""")
    header = f"""ARTICLES FROM HOLYGODS.ORG
Plain-text edition for loading into an AI or other software
Generated {datetime.date.today().isoformat()} from https://holygods.org/atc/articles/

WHO WROTE WHAT (read this first)
- {counts['darwin']} articles are by DARWIN FISH of A True Church (www.atruechurch.info, www.800howtrue.com),
  mirrored on holygods.org. Each one says "AUTHOR: Darwin Fish" and gives the address of the original.
{claude_part}

Contact: Darwin Fish, P. O. Box 130, Moodys, OK 74444, USA. 1-800-HOW-TRUE.
We love correction (Proverbs 12:1). If anything here is wrong, please tell us: feedback@atruechurch.info.

HOW THIS FILE IS LAID OUT
- Articles are grouped in the sections of the Articles list on holygods.org. Each section starts with a line
  of # signs and "SECTION:". Each article starts with a line of = signs, then ARTICLE, AUTHOR and its web page.
- "## " marks a heading inside an article. Lines starting with "> " are quotations (often Scripture).
- Footnote markers are numbers in square brackets, e.g. [3]. They start at 1 in each article, and the
  footnotes follow the article.
- *Asterisks* mark italics and **double asterisks** mark bold. Links are written as <https://...>.
- Scripture is quoted as each article's author wrote it (Darwin's articles often quote the NKJV). Scripture
  references are plain text; Darwin Fish's translation "God's Holy Word" is in the companion file
  gods-holy-word.txt (or gods-holy-word-darwin.txt for his books only).
- Pictures are not included; where a picture has a caption it appears as [Image: ...].

CONTENTS
"""
    text = header + '\n'.join(contents) + '\n' + ''.join(parts) + '\n\n[End of file]\n'
    text = fix(re.sub(r'\n{4,}', '\n\n\n', text))
    open(OUT, 'w', encoding='utf-8').write(text)
    # one file per section (for tools that limit a file's size), each with the header
    d = os.path.splitext(OUT)[0] + '-by-section'
    os.makedirs(d, exist_ok=True)
    short = fix(header.split('CONTENTS')[0].rstrip())
    for i, part in enumerate(parts):
        name = re.search(r'SECTION: (.*)', part).group(1)
        slug = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
        body = fix(re.sub(r'\n{4,}', '\n\n\n', part))
        open(os.path.join(d, '%02d-%s.txt' % (i + 1, slug)), 'w', encoding='utf-8').write(
            short + '\n\nThis file holds one section of the articles: %s.\n' % name + body + '\n\n[End of file]\n')
    print(counts, len(text.encode()), 'bytes', len(text.split()), 'words')

main()
