# Writes the site header into every page (Daniel 2026-12-22: one slim plain bar, with the site name, a magnifying glass
# that opens the search box, and a menu button listing Books, Articles and About). Behavior: docs/header.js.
# The box (Daniel 2026-12-19) searches Scripture and the articles; a reference like "John 3:16" goes straight to the
# verse. Pages outside the reader send the query to the reader (docs/index.html?q=...), which shows the results (app.js).
# Safe to run again: an existing header is replaced with the current markup.
# Run on its own (python3 tools/searchbox.py) or through tools/cachebust.py, which calls it;
# tools/claude_articles/common.py calls add() when it writes an article.
import glob, os, re
import exact

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
PLACEHOLDER = 'Search, or Joshua 24:19'
HEADER_RE = re.compile(r'<header class="top">.*?</header>(?:\s*<script src="[^"]*header\.js(\?v=[0-9a-f]*)?"></script>)?', re.S)
BRAND_RE = re.compile(r'<a class="brand" href="([^"#]*?)(?:index\.html)?#home"')


def icon(path):
    return ('<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" aria-hidden="true"><path d="{path}"/></svg>')


FIND = icon('M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13M15.3 15.3 20.5 20.5')
MENU = icon('M4 8h16M4 16h16')
CLOSE = icon('M6 6l12 12M18 6 6 18')


def header(root, reader=False, v=''):
    """root: relative path from the page to docs/ ('' or '../../'). reader: the page is docs/index.html.
    v: the ?v= stamp already on the script (tools/cachebust.py keeps it current)."""
    return f'''<header class="top"><div class="bar">
<a class="brand" href="{root}#home">God's Holy Word</a>
<button type="button" class="hbtn hfind" aria-label="Search" title="Search">{FIND}</button>
<button type="button" class="hbtn hmenu" aria-label="Menu" title="Menu" aria-expanded="false" aria-controls="hlist">{MENU}</button>
<nav class="hlist" id="hlist" aria-label="Site"><a href="{root}#books">Books</a><a href="{root}atc/articles/">Articles</a><a href="{root}#about">About</a></nav>
<form {'id="go" ' if reader else ''}class="sf" role="search" action="{root or './'}" method="get"><input id="q" name="q" type="search" placeholder="{PLACEHOLDER}" aria-label="Search Scripture and articles" autocomplete="off" enterkeyhint="search"><button type="submit">Search</button><button type="button" class="hbtn hclose" aria-label="Close search" title="Close search">{CLOSE}</button></form>
</div></header>
<script src="{root}header.js{v}"></script>'''


def add(html, root=None, reader=False):
    m = HEADER_RE.search(html)
    if not m:
        return html
    if root is None:
        b = BRAND_RE.search(m.group(0))
        if not b:
            return html
        root = b.group(1)
    return html[:m.start()] + header(root, reader, m.group(1) or '') + html[m.end():]


def apply_all():
    k = 0
    for page in exact.skip(glob.glob(f'{D}/**/*.html', recursive=True)):
        s = open(page, encoding='utf-8').read()
        t = add(s, reader=os.path.relpath(page, D) == 'index.html')
        if t != s:
            open(page, 'w', encoding='utf-8').write(t)
            k += 1
    return k


if __name__ == '__main__':
    print('pages with the header updated:', apply_all())
