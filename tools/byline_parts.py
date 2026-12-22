# The byline of a Claude article breaks between its parts (after a "·"), not inside one, so "not" stays with
# "written" (Daniel 2026-12-22). Each part is a span.bp (style.css: inline-block; a part wider than the screen can
# still wrap). Mirrored articles need only their date kept whole (span.upd, styled the same way).
# Safe to run again. Called by tools/cachebust.py and tools/claude_articles/common.py.
import glob, os, re

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
CRUMB = re.compile(r'(<p class="crumbs">)(.*?)(</p>)', re.S)


def _split(m):
    if 'class="bp"' in m.group(2): return m.group(0)
    parts = m.group(2).split(' · ')
    spans = [f'<span class="bp">{p}{" ·" if i < len(parts) - 1 else ""}</span>' for i, p in enumerate(parts)]
    return m.group(1) + ' '.join(spans) + m.group(3)


def mark(page):
    return CRUMB.sub(_split, page, count=1)


def apply_all():
    k = 0
    for f in glob.glob(f'{D}/claude/**/index.html', recursive=True):
        s = open(f, encoding='utf-8').read()
        t = mark(s)
        if t != s:
            open(f, 'w', encoding='utf-8').write(t); k += 1
    return k


if __name__ == '__main__':
    print('bylines split into parts:', apply_all())
