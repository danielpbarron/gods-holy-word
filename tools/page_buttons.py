# The row of icon buttons above a page's title (Daniel 2026-12-23): bookmark, copy link, and, where the page has them, show or
# hide verse numbers and footnote markers; on a chapter page also the Hebrew or Greek beside the English (docs/orig.js runs
# it); last, always in the same place, the magnifying glass that opens the search box over the row (Daniel 2026-12-29;
# docs/find.js, the box itself is form() in tools/searchbox.py). Every page with a title gets the row except the home,
# welcome, search and 404 pages and the exact copies of Darwin's files (tools/exact.py). docs/pagebar.js runs the verse
# number and footnote buttons, and takes the row out of view and back as the page is scrolled; docs/mine.js runs the first two.
# The icons that look like text are drawn by style.css. The way back stands in the row too, left of the icons, from the
# start: "English / Proverbs 3" on a chapter, "English / Proverbs" on a book, "Articles / <its title>" on an article
# (Daniel 2026-12-23 and 2026-12-24). Safe to run again. Run by tools/cachebust.py and tools/claude_articles/common.py;
# tools/pages.py runs before it and writes its pages without the row.
import glob, os, re
import exact

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
NONE = {'index.html', 'home/index.html', 'search/index.html', '404.html'}
# The reader's settings take effect before the text is drawn
SETTINGS = ("<script>try{for(const k of['v','fn'])if(localStorage.getItem('ghw-hide-'+k)==='1')"
            "document.documentElement.classList.add('hide-'+k)}catch(e){}</script>\n")
# the same for the original beside the English: the chapter isn't shown alone first (style.css, .wait-orig)
WAIT = "<script>try{if(localStorage.getItem('ghw-orig')==='1')document.documentElement.classList.add('wait-orig')}catch(e){}</script>\n"
SVG = ('<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
       'stroke-linejoin="round" aria-hidden="true"><path d="{}"/></svg>')
MARK = SVG.format('M6.5 4h11v16L12 15.8 6.5 20z')
LINK = SVG.format('M10 13.5a4 4 0 0 0 5.7 0l3.6-3.6a4 4 0 0 0-5.7-5.7l-1.4 1.4M14 10.5a4 4 0 0 0-5.7 0l-3.6 3.6a4 4 0 0 0 5.7 5.7l1.4-1.4')
ROW = re.compile(r'<div class="pagerow toggles">.*?</div></div>', re.S)
TITLE = re.compile(r'(<div class="read(?: [^"]*)?"[^>]*>\s*(?:<p class="crumbs">.*?</p>\s*)?)((?:<div class="claude-label">.*?</div>)?<h1 class="book)', re.S)
CRUMB = re.compile(r'<p class="crumbs">.*?</p>', re.S)
MINE = re.compile(r'<script src="((?:\.\./)*)mine\.js')


# the labels on the pages of another language (tools/spanish.py)
SPANISH = {'This page': 'Esta página', 'Bookmark this page': 'Marcar esta página', 'Copy link': 'Copiar el enlace', 'Verse numbers': 'Números de versículo',
           'Footnote markers': 'Marcas de las notas', 'Greek': 'Griego', 'Hebrew': 'Hebreo', 'Aramaic': 'Arameo', 'Hebrew and Aramaic': 'Hebreo y arameo',
           '{} beside the English': '{} junto al español', 'Search': 'Buscar', 'Close search': 'Cerrar la búsqueda',
           'Search, or Joshua 24:19': 'Buscar', 'Search this page, Scripture and the articles': 'Buscar en esta página, o en todo el sitio en inglés'}


def button(cls, name, icon='', pref=''):
    p = f' data-pref="{pref}" aria-pressed="true"' if pref else ''
    return f'<button type="button" class="pb {cls}"{p} aria-label="{name}" title="{name}">{icon}</button>'


def original(html, say=lambda s: s):
    """The button for the Hebrew or Greek beside the English (docs/orig.js), on the chapters that have a file for it.
    A chapter in another language (data-page "spanish/john-3") has the file of the English one."""
    m = re.search(r'<article class="chapter" data-page="(?:[^"/]+/)?([^"/]+)-(\d+)"', html)
    f = m and f'{D}/data/orig/{m[1]}/{m[2]}.json'
    if not f or not os.path.exists(f):
        return ''
    lang = {'el': 'Greek', 'he': 'Hebrew', 'arc': 'Aramaic', 'both': 'Hebrew and Aramaic'}[re.match(r'\{"l":"(\w+)"', open(f, encoding='utf-8').read(20))[1]]
    name = say('{} beside the English').format(say(lang))
    return f'<button type="button" class="pb pb-o{" gk" if lang == "Greek" else ""}" aria-pressed="false" aria-label="{name}" title="{name}"></button>'


UP = re.compile(r'<h1 class="book" data-up="([^"|]*)\|([^"|]*)(?:\|([^"]*))?"')


def path(html, root):
    """An article's "Articles / Title", for the row. The title is a button: it goes back to the top (docs/pagebar.js).
    An article that isn't reached from the Articles list says so in its h1, data-up="address|name of the page above|name of this one":
    "What has changed / January 2, 2027" (tools/claude_articles/changeslib.py). The last part may be left out."""
    h1 = re.search(r'<h1 class="book[^>]*>(.*?)</h1>', html, re.S)[1]
    up = UP.search(html)
    alt = re.search(r'<img[^>]*\balt="([^"]*)"', h1)
    title = ' '.join(re.sub(r'<[^>]+>', '', re.sub(r'<sup\b.*?</sup>', '', re.sub(r'<br\s*/?>', ' ', h1), flags=re.S)).split()) or (alt[1] if alt else '')
    if up and up[3]: title = up[3]
    here = f'<span>/</span><button type="button" class="here" title="Back to the top">{title}</button>' if title else ''
    return f'<p class="path"><a href="{up[1] if up else root + "atc/articles/"}">{up[2] if up else "Articles"}</a>{here}</p>'


def row(root, verses, notes, crumb='', orig='', say=lambda s: s):
    import searchbox
    box = searchbox.form(root, 'Search this page, Scripture and the articles', say=say)
    # ROW finds the row again by its end, two closing divs: nothing inside it may end like that
    return (f'<div class="pagerow toggles">{crumb}{box}<div class="pagebtns" role="group" aria-label="{say("This page")}">'
            + button('pb-mark', say('Bookmark this page'), MARK) + button('pb-link', say('Copy link'), LINK)
            + (button('pb-v', say('Verse numbers'), '<i></i>', 'v') if verses else '')
            + (button('pb-fn', say('Footnote markers'), '<i></i>', 'fn') if notes else '') + orig
            + button('pb-find', say('Search'), searchbox.FIND) + '</div></div>')


def has_row(html):
    """whether add() gives this page the row"""
    return bool(ROW.search(html) or MINE.search(html) and TITLE.search(html))


def add(html, listing=False):
    """listing: this is the Articles list itself"""
    html = ROW.sub(lambda r: ''.join(CRUMB.findall(r[0])), html)
    m = MINE.search(html)
    if not m or not TITLE.search(html):
        return html
    say = (lambda s: SPANISH[s]) if '<html lang="es">' in html else (lambda s: s)
    verses, notes, orig = '<span class="v" id=' in html, '<sup class="fn' in html, original(html, say)
    def put(t):
        if '<div class="read art">' in t[1] and not listing:   # its byline (p.crumbs) comes after the row
            div = re.match(r'<div[^>]*>\s*', t[1])[0]
            return div + row(m[1], verses, notes, path(html, m[1]), say=say) + t[1][len(div):] + t[2]
        crumb = CRUMB.search(t[1])
        if crumb:
            return t[1].replace(crumb[0], '') + row(m[1], verses, notes, crumb[0], orig, say) + t[2]
        return t[1] + row(m[1], verses, notes, say=say) + t[2]
    html = TITLE.sub(put, html, count=1)
    if (verses or notes) and SETTINGS not in html:
        html = html.replace('<title>', SETTINGS + '<title>', 1)
    if orig and WAIT not in html:
        html = html.replace('<title>', WAIT + '<title>', 1)
    if orig and 'orig.js' not in html:
        m = MINE.search(html)
        html = html[:m.start()] + f'<script src="{m[1]}orig.js"></script>\n' + html[m.start():]
    for js in ('pagebar.js', 'find.js'):
        if js not in html:
            m = MINE.search(html)
            html = html[:m.start()] + f'<script src="{m[1]}{js}"></script>\n' + html[m.start():]
    return html


def apply_all():
    k = 0
    for page in exact.skip(glob.glob(f'{D}/**/*.html', recursive=True)):
        if os.path.relpath(page, D) in NONE:
            continue
        s = open(page, encoding='utf-8').read()
        t = add(s, os.path.relpath(page, D) == 'atc/articles/index.html')
        if t != s:
            open(page, 'w', encoding='utf-8').write(t)
            k += 1
    return k


if __name__ == '__main__':
    print('pages with the button row updated:', apply_all())
