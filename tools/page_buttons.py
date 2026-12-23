# The row of icon buttons above a page's title (Daniel 2026-12-23): bookmark, copy link, and, where the page has them, show or
# hide verse numbers and footnote markers. Every page with a title gets it except the home, welcome, search and 404 pages and
# the exact copies of Darwin's files (tools/exact.py). docs/pagebar.js runs the last two buttons and carries the row into the
# title bar when the page is scrolled; docs/mine.js runs the first two. The icons that look like text are drawn by style.css,
# so the row adds no words to the page. On a chapter page the "Home / Proverbs 3" line is part of the row, left of the icons, and
# stays in the bar with them (Daniel 2026-12-23). Safe to run again. Run by tools/cachebust.py and tools/claude_articles/common.py;
# tools/pages.py runs before it and writes its pages without the row.
import glob, os, re
import exact

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
NONE = {'index.html', 'home/index.html', 'search/index.html', '404.html'}
# The reader's settings take effect before the text is drawn
SETTINGS = ("<script>try{for(const k of['v','fn'])if(localStorage.getItem('ghw-hide-'+k)==='1')"
            "document.documentElement.classList.add('hide-'+k)}catch(e){}</script>\n")
SVG = ('<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
       'stroke-linejoin="round" aria-hidden="true"><path d="{}"/></svg>')
MARK = SVG.format('M6.5 4h11v16L12 15.8 6.5 20z')
LINK = SVG.format('M10 13.5a4 4 0 0 0 5.7 0l3.6-3.6a4 4 0 0 0-5.7-5.7l-1.4 1.4M14 10.5a4 4 0 0 0-5.7 0l-3.6 3.6a4 4 0 0 0 5.7 5.7l1.4-1.4')
ROW = re.compile(r'<div class="pagerow toggles">.*?</div></div>', re.S)
TITLE = re.compile(r'(<div class="read(?: [^"]*)?"[^>]*>\s*(?:<p class="crumbs">.*?</p>\s*)?)((?:<div class="claude-label">.*?</div>)?<h1 class="book)', re.S)
CRUMB = re.compile(r'<p class="crumbs">.*?</p>', re.S)
MINE = re.compile(r'<script src="((?:\.\./)*)mine\.js')


def button(cls, name, icon='', pref=''):
    p = f' data-pref="{pref}" aria-pressed="true"' if pref else ''
    return f'<button type="button" class="pb {cls}"{p} aria-label="{name}" title="{name}">{icon}</button>'


def row(verses, notes, crumb=''):
    return (f'<div class="pagerow toggles">{crumb}<div class="pagebtns" role="group" aria-label="This page">'
            + button('pb-mark', 'Bookmark this page', MARK) + button('pb-link', 'Copy link', LINK)
            + (button('pb-v', 'Verse numbers', '<i></i>', 'v') if verses else '')
            + (button('pb-fn', 'Footnote markers', '<i></i>', 'fn') if notes else '') + '</div></div>')


def add(html):
    html = ROW.sub(lambda r: ''.join(CRUMB.findall(r[0])), html)
    m = MINE.search(html)
    if not m or not TITLE.search(html):
        return html
    verses, notes = '<span class="v" id=' in html, '<sup class="fn' in html
    def put(t):
        crumb = CRUMB.search(t[1]) if '<article class="chapter"' in html else None
        if crumb:
            return t[1].replace(crumb[0], '') + row(verses, notes, crumb[0]) + t[2]
        return t[1] + row(verses, notes) + t[2]
    html = TITLE.sub(put, html, count=1)
    if (verses or notes) and SETTINGS not in html:
        html = html.replace('<title>', SETTINGS + '<title>', 1)
    if 'pagebar.js' not in html:
        m = MINE.search(html)
        html = html[:m.start()] + f'<script src="{m[1]}pagebar.js"></script>\n' + html[m.start():]
    return html


def apply_all():
    k = 0
    for page in exact.skip(glob.glob(f'{D}/**/*.html', recursive=True)):
        if os.path.relpath(page, D) in NONE:
            continue
        s = open(page, encoding='utf-8').read()
        t = add(s)
        if t != s:
            open(page, 'w', encoding='utf-8').write(t)
            k += 1
    return k


if __name__ == '__main__':
    print('pages with the button row updated:', apply_all())
