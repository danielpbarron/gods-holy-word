# The picture a phone shows when a reader adds the site to the home screen (docs/apple-touch-icon.png, the same one as the
# Discord bot's; Daniel 2026-12-25). Without it a phone makes up its own from the page. The steps for readers are on the
# About page. Safe to run again. Run on its own or through tools/cachebust.py.
import glob, os, re
import exact

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
TAG = '<link rel="apple-touch-icon" href="/apple-touch-icon.png">'
ICON = re.compile(r'<link (?:rel="icon" href="data:,"|href="data:," rel="icon")\s*/?>')


def add(html):
    return html if TAG in html else ICON.sub(lambda m: m.group(0) + '\n' + TAG, html, count=1)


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
    print('pages with the home screen picture added:', apply_all())
