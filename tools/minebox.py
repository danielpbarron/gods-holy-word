# Adds docs/mine.js (personal bookmarks, highlights and notes, saved in the reader's own browser;
# Daniel 2026-12-20) to every page that has share.js, right after it. Safe to run again.
# Run on its own or through tools/cachebust.py; tools/claude_articles/common.py calls add().
import glob, os, re
import exact

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
SHARE = re.compile(r'<script src="((?:\.\./)*)share\.js(?:\?v=[0-9a-f]*)?"></script>')


def add(html):
    if 'mine.js' in html:
        return html
    m = SHARE.search(html)
    if not m:
        return html
    return html[:m.end()] + f'\n<script src="{m.group(1)}mine.js"></script>' + html[m.end():]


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
    print('pages with mine.js added:', apply_all())
