# The site's icon in every page: the small one in browser tabs (docs/favicon.ico and favicon.png) and the picture a phone shows
# when a reader adds the site to the home screen (docs/apple-touch-icon.png). All three are the Discord icon with God's bow in
# rings (Daniel 2026-12-28), drawn by tools/icon_files.py. The page templates only hold an empty icon (href="data:,"), which this
# fills in. The steps for readers are on the About page. Safe to run again. Run on its own or through tools/cachebust.py.
import glob, os, re
import exact

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
TAB = ('<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">\n'
       '<link rel="icon" type="image/png" href="/favicon.png" sizes="192x192">')
TAG = '<link rel="apple-touch-icon" href="/apple-touch-icon.png">'
ICON = re.compile(r'<link (?:rel="icon" href="data:,"|href="data:," rel="icon")\s*/?>')


def add(html):
    return ICON.sub(lambda m: TAB if TAG in html else TAB + '\n' + TAG, html, count=1)


def without(html):
    """The page as it was with an empty icon: link_previews.py uses it, since the icon doesn't show in a page's preview image."""
    return html.replace(TAB, '<link rel="icon" href="data:,">')


def apply_all():
    n = 0
    for page in exact.skip(glob.glob(f'{D}/**/*.html', recursive=True)):
        s = open(page, encoding='utf-8').read()
        t = add(s)
        if t != s:
            open(page, 'w', encoding='utf-8').write(t)
            n += 1
    return n


if __name__ == '__main__':
    print('pages with the icon added:', apply_all())
