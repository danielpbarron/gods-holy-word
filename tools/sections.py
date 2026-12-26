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


# Unnumbered headings Darwin set as a big bold line of their own (Daniel 2026-12-20: the
# Christmas article's "Introduction" is a section heading). Numbered ones without an id too.
BIG = re.compile(r'<p((?:\s+[a-z-]+="[^"]*")*)>(\s*(?:<(?:b|strong|font|u)[^>]*>\s*)*<span class="(big|mid)">((?:(?!</p>).)*?)</span>(?:\s*(?:</?[a-z]+[^>]*>))*\s*</p>)', re.S)
HEADWORDS = re.compile(r'^(?:Introduction|Conclusion|POST SCRIPT|Email Exchange On Christmas):?$|^(?:[IVX]+\.?|[A-H]\.)\s+\S')
WORDHEAD = re.compile(r'^(?:Introduction|Conclusion):?$')  # Daniel 2026-12-20: Father's Love Letter's "Introduction"
APOCRYPHA_TITLE = 'Apocrypha'


def _big(m, apoc):
    attrs, text = m.group(1), re.sub(r'<[^>]+>', '', m.group(4)).strip()
    if m.group(3) == 'mid' and not WORDHEAD.match(text):  # smaller type: only "Introduction" and the like (lettered A./B. lines are sub-points)
        return m.group(0)
    if re.search(r'\bclass="[^"]*\bsec\b', attrs) or not text:
        return m.group(0)
    if not (HEADWORDS.search(text) or (apoc and not re.match(r'Endnotes?:?$', text))):
        return m.group(0)
    c = re.search(r'\sclass="([^"]*)"', attrs)
    attrs = attrs.replace(c.group(0), f' class="{c.group(1)} sec"') if c else attrs + ' class="sec"'
    return f'<p{attrs}>{m.group(2)}'


def mark(html):
    if '<div class="read art">' not in html:
        return html
    html = SEC.sub(_sec, html)
    apoc = '<title>The Apocrypha' in html or '<title>Apocrypha' in html
    html = BIG.sub(lambda m: _big(m, apoc), html)
    return GROUP.sub(r'<h2 id="\1" class="sec">', html)


# Lettered sub-points that something links to get an address of their own (Daniel 2026-12-26: the tract designs, tools/tracts.py).
# An id must not start like a Roman numeral and a dash, or the line would be taken for a section heading.
ANCHORS = {'hell': {'B. Hell Is Eternal?': 'hell-is-eternal'},
           'women': {'C. Submission In The Church': 'submission-in-the-church'}}


def anchor(html, article):
    for words, i in ANCHORS.get(article, {}).items():
        html = html.replace(f'<p><b><span class="mid">{words}</span>', f'<p id="{i}"><b><span class="mid">{words}</span>')
    return html


def apply_all():
    k = 0
    for page in glob.glob(f'{D}/atc/*/index.html') + glob.glob(f'{D}/claude/**/index.html', recursive=True):
        s = open(page, encoding='utf-8').read()
        t = mark(s)
        if '/atc/' in page: t = anchor(t, os.path.basename(os.path.dirname(page)))
        if t != s:
            open(page, 'w', encoding='utf-8').write(t); k += 1
    return k


if __name__ == '__main__':
    print('pages with section headings marked:', apply_all())
