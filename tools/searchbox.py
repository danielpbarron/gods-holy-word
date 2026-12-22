# Puts the search box in the header of every page (Daniel 2026-12-19). It searches Scripture and
# the articles; a reference like "John 3:16" goes straight to the verse. Pages outside the reader
# send the query to the reader (docs/index.html?q=...), which shows the results (app.js).
# Safe to run again: an existing box is replaced with the current markup.
# Run on its own (python3 tools/searchbox.py) or through tools/cachebust.py, which calls it;
# tools/claude_articles/common.py calls add() when it writes an article.
import glob, os, re
import exact

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
PLACEHOLDER = 'Search, or Joshua 24:19'
FORM_RE = re.compile(r'\s*<form\b[^>]*role="search".*?</form>', re.S)
BRAND_RE = re.compile(r'<a class="brand" href="([^"#]*?)(?:index\.html)?#home"')


def form(root, reader=False):
    """root: relative path from the page to docs/ ('' or '../../'). reader: the page is docs/index.html."""
    attrs = 'id="go" ' if reader else ''
    action = root or './'
    return (f'<form {attrs}class="sf" role="search" action="{action}" method="get">'
            f'<input id="q" name="q" type="search" placeholder="{PLACEHOLDER}" aria-label="Search Scripture and articles" autocomplete="off" enterkeyhint="search">'
            f'<button type="submit">Search</button></form>')


def add(html, root=None, reader=False):
    if '<header class="top">' not in html:
        return html
    if root is None:
        m = BRAND_RE.search(html)
        if not m:
            return html
        root = m.group(1)
    i = html.find('</div></header>')
    if i < 0:
        return html
    head, rest = html[:i], html[i:]
    head = FORM_RE.sub('', head).rstrip()
    return head + '\n' + form(root, reader) + '\n' + rest


def apply_all():
    k = 0
    for page in exact.skip(glob.glob(f'{D}/**/*.html', recursive=True)):
        s = open(page, encoding='utf-8').read()
        rel = os.path.relpath(page, D)
        t = add(s, reader=rel in ('index.html', '404.html'))
        if t != s:
            open(page, 'w', encoding='utf-8').write(t)
            k += 1
    return k


if __name__ == '__main__':
    print('pages with search box updated:', apply_all())
