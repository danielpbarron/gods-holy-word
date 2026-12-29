# Writes the site header into every page: one slim plain bar with the site's name and three icons, an open book (Books), a
# newspaper (Articles) and an i in a circle (About), which took the place of a menu button (Daniel 2026-12-29).
# Also the search box, form(), and where it stands (Daniel 2026-12-29):
#   - 'row': in the row of icons above a page's title, behind a magnifying glass (tools/page_buttons.py puts it there). It
#     looks through the page itself while one types (docs/find.js), and Search looks through the whole site.
#   - 'bar': on the search page, in a bar of its own under the header, always open.
#   - 'own': the home page has a box in the page.
#   - 'head': a page with none of these (the welcome page) has it in the header, behind a magnifying glass (docs/header.js).
# The box opens docs/search/, which shows the results (search.js); a reference like "John 3:16" goes straight to the verse.
# Safe to run again: an existing header is replaced with the current markup.
# Run on its own (python3 tools/searchbox.py) or through tools/cachebust.py, which calls it;
# tools/claude_articles/common.py calls add() when it writes an article.
import glob, os, re
import exact, page_buttons

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
HEADER_RE = re.compile(r'<header class="top">.*?</header>(?:\s*<script src="[^"]*header\.js(?:\?v=[0-9a-f]*)?"></script>)?'
                       r'(?:\s*<div class="pagerow sbar toggles">.*?</form></div>)?', re.S)
STAMP = re.compile(r'header\.js(\?v=[0-9a-f]*)"')
BRAND_RE = re.compile(r'<a class="brand" href="([^"#]*?)(?:(?:index\.html)?#home|home/)"')


def icon(shapes):
    """shapes: the d of a path, or svg elements"""
    return ('<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{shapes if shapes.startswith("<") else f"""<path d="{shapes}"/>"""}</svg>')


BOOK = icon('M12 6.4C10 5 7.2 4.4 3.5 4.6v13.2c3.7-.2 6.5.4 8.5 1.8M12 6.4c2-1.4 4.8-2 8.5-1.8v13.2c-3.7-.2-6.5.4-8.5 1.8M12 6.4v13.2')
NEWS = icon('M17.5 9.5h3v8a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2v-13h14v13a2 2 0 0 0 1 1.7M6.8 8.3h7.4v3.9H6.8zM6.8 15.8h7.4')
ABOUT = icon('<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.3"/><circle cx="12" cy="7.9" r="1.15" fill="currentColor" stroke="none"/>')
FIND = icon('M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13M15.3 15.3 20.5 20.5')
CLOSE = icon('M6 6l12 12M18 6 6 18')
LINKS = [('english/', 'Books', BOOK), ('atc/articles/', 'Articles', NEWS), ('about/', 'About', ABOUT)]


def form(root, label='Search Scripture and articles', close=True, say=lambda s: s):
    """The search box. The empty span is where docs/find.js says how many places it found on the page."""
    x = f'<button type="button" class="hbtn hclose" aria-label="{say("Close search")}" title="{say("Close search")}">{CLOSE}</button>' if close else ''
    return (f'<form class="sf" role="search" action="{root}search/" method="get"><span class="qbox"><input id="q" name="q" type="search" '
            f'placeholder="{say("Search, or Joshua 24:19")}" aria-label="{say(label)}" autocomplete="off" enterkeyhint="search">'
            f'<span class="qn" role="status"></span></span><button type="submit">{say("Search")}</button>{x}</form>')


def header(root, place='row', v=''):
    """root: relative path from the page to docs/ ('' or '../../'). place: where the search box is (above).
    v: the ?v= stamp already on the script (tools/cachebust.py keeps it current)."""
    nav = ''.join(f'<a class="hbtn" href="{root}{to}" aria-label="{name}" title="{name}">{pic}</a>' for to, name, pic in LINKS)
    s = f'''<header class="top"><div class="bar">
<a class="brand" href="{root}home/">God's Holy Word</a>
'''
    if place == 'head':
        s += f'<button type="button" class="hbtn hfind" aria-label="Search" title="Search">{FIND}</button>\n'
    s += f'<nav aria-label="Site">{nav}</nav>\n'
    if place == 'head':
        s += form(root) + '\n'
    s += '</div></header>'
    if place == 'head':
        s += f'\n<script src="{root}header.js{v}"></script>'
    if place == 'bar':
        s += f'\n<div class="pagerow sbar toggles">{form(root, close=False)}</div>'
    return s


def place(html):
    """Where a page's search box is"""
    if 'class="search-page"' in html:
        return 'bar'
    if '<form class="find"' in html:
        return 'own'
    return 'row' if page_buttons.has_row(html) else 'head'


def add(html, root=None):
    m = HEADER_RE.search(html)
    if not m:
        return html
    if root is None:
        b = BRAND_RE.search(m.group(0))
        if not b:
            return html
        root = b.group(1)
    v = STAMP.search(m.group(0))
    return html[:m.start()] + header(root, place(html), v.group(1) if v else '') + html[m.end():]


def apply_all():
    k = 0
    for page in exact.skip(glob.glob(f'{D}/**/*.html', recursive=True)):
        s = open(page, encoding='utf-8').read()
        t = add(s)
        if t != s:
            open(page, 'w', encoding='utf-8').write(t)
            k += 1
    return k


if __name__ == '__main__':
    print('pages with the header updated:', apply_all())
