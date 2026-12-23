# Addresses of the Scripture pages: https://holygods.org/john/3/#16 (Daniel 2026-12-22). Until then a verse was
# https://holygods.org/#john-3-16, a # address on the home page. Those still work (docs/refs.js forwards them), and the
# text files (docs/data) and the tools that write articles still use the short "#john-3-16" for a verse.
#
#   page('john-3-16')           'john/3/#16'
#   near('john-3-16', here)     the same as a link from the Scripture page here, ('john', 3) or ('john',)
#   is_scripture(url)           whether a whole address is one of a chapter or verse, in either form
#   apply_all()                 turns the Scripture links in every article into links to the pages: ../../#john-3-16 -> ../../john/3/#16
#
# Safe to run again. Run on its own (python3 tools/addresses.py) or through tools/cachebust.py;
# tools/claude_articles/common.py calls fix() when it writes an article.
import glob, json, os, re

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
CHAPTERS = {b['s']: b['c'] for b in json.load(open(f'{D}/data/books.json', encoding='utf-8'))}
BOOK = r'(?:[1-3]-)?[a-z]+(?:-[a-z]+)*'
SHORT = re.compile(rf'({BOOK})(?:-(\d+))?(?:-(\d+))?(~fn)?')


def parts(short):
    """'john-3-16~fn' -> ('john', 3, '16~fn'); None if it isn't a book or chapter of ours."""
    m = SHORT.fullmatch(short)
    if not m or m.group(1) not in CHAPTERS: return None
    b, c, v = m.group(1), int(m.group(2) or 0), m.group(3)
    if c > CHAPTERS[b]: c, v = 0, None   # no such chapter: its book
    return b, c, v + (m.group(4) or '') if v else ''


def page(short):
    p = parts(short)
    if not p: return None
    b, c, v = p
    return f'{b}/' + (f'{c}/' if c else '') + (f'#{v}' if v else '')


def near(short, here):
    p = parts(short)
    if not p: raise ValueError(f'not a Scripture address: #{short}')
    b, c, v = p
    v = f'#{v}' if v else ''
    if b == here[0]:
        if c == (here[1] if len(here) > 1 else 0): return v or './'
        up = '../' * (len(here) - 1)
        return (up + (f'{c}/' if c else '') or './') + v
    return '../' * len(here) + page(short)


WHOLE = re.compile(rf'https://holygods\.org/(?:#({BOOK})-\d+|({BOOK})/\d+/)')


def is_scripture(url):
    m = WHOLE.match(url)
    return bool(m) and (m.group(1) or m.group(2)) in CHAPTERS


LINK = re.compile(rf'(href="(?:(?:\.\./)+|https://holygods\.org/))(?:index\.html)?#({BOOK}(?:-\d+){{0,2}}(?:~fn)?)(~hl=[^"]*)?"')


def fix(html):
    """The Scripture links of a page outside the Scripture pages."""
    def one(m):
        p = page(m.group(2))
        if not p: return m.group(0)
        hl = m.group(3) or ''   # a link to words in the chapter
        return m.group(1) + p + ('#' if hl and '#' not in p else '') + hl + '"'
    return LINK.sub(one, html)


def apply_all():
    import exact
    n = 0
    for f in exact.skip(glob.glob(f'{D}/atc/**/*.htm*', recursive=True) + glob.glob(f'{D}/claude/**/*.html', recursive=True)
                        + glob.glob(f'{D}/review/**/*.html', recursive=True)):
        s = open(f, encoding='utf-8').read(); t = fix(s)
        if t != s: open(f, 'w', encoding='utf-8').write(t); n += 1
    return n


if __name__ == '__main__':
    print('pages with Scripture links updated:', apply_all())
