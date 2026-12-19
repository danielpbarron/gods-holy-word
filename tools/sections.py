# Marks real section headings with class "sec" so only they get the section-heading style
# (Daniel 2026-12-19: Josefin Sans spaced capitals, centered, short line under).
# Darwin's mirrored articles: the numbered section paragraphs <p id="i-...">, not their h1/h2/h3
# tags (those are intro quotes, dates and the like). Claude's articles: <h2 id="i-...">.
# Articles list: the group headings (<h2 id=...> followed by a link list).
# Safe to run again. Called by tools/cachebust.py and tools/claude_articles/common.py.
import glob, os, re

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
SEC = re.compile(r'<(p|h2|h3)((?:\s+[a-z-]+="[^"]*")*)>')
GROUP = re.compile(r'<h2 id="([^"]+)">(?=[^<]*</h2><ul class="list">)')


def _sec(m):
    tag, attrs = m.group(1), m.group(2)
    if not re.search(r'\bid="[ivxlc]+-[^"]*"', attrs):
        return m.group(0)
    c = re.search(r'\sclass="([^"]*)"', attrs)
    if c:
        if 'sec' in c.group(1).split():
            return m.group(0)
        attrs = attrs.replace(c.group(0), f' class="{c.group(1)} sec"')
    else:
        attrs += ' class="sec"'
    return f'<{tag}{attrs}>'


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
