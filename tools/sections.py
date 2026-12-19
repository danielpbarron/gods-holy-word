# Marks real section headings with class "sec" so only they get the section-heading style
# (Daniel 2026-12-19: Josefin Sans spaced capitals, centered, short line under).
# Darwin's mirrored articles: the numbered section paragraphs <p id="i-...">, not their h1/h2/h3
# tags (those are intro quotes, dates and the like). Claude's articles: <h2 id="i-...">.
# Articles list: the group headings (<h2 id=...> followed by a link list).
# Safe to run again. Called by tools/cachebust.py and tools/claude_articles/common.py.
import glob, os, re

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
SEC = re.compile(r'<(p|h2|h3) id="([ivxlc]+-[^"]*)"( class="([^"]*)")?>')
GROUP = re.compile(r'<h2 id="([^"]+)">(?=[^<]*</h2><ul class="list">)')


def _sec(m):
    tag, i, cls = m.group(1), m.group(2), (m.group(4) or '').split()
    if 'sec' not in cls:
        cls.append('sec')
    return f'<{tag} id="{i}" class="{" ".join(cls)}">'


def mark(html):
    if '<div class="read art">' not in html:
        return html
    html = SEC.sub(_sec, html)
    return GROUP.sub(r'<h2 id="\1" class="sec">', html)


def apply_all():
    k = 0
    for page in glob.glob(f'{D}/atc/*/index.html') + glob.glob(f'{D}/claude/**/index.html', recursive=True):
        s = open(page, encoding='utf-8').read()
        t = mark(s)
        if t != s:
            open(page, 'w', encoding='utf-8').write(t); k += 1
    return k


if __name__ == '__main__':
    print('pages with section headings marked:', apply_all())
