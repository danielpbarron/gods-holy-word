# Quoting Darwin's own articles (the mirror in docs/atc/) in one of Claude's. The words are taken from the mirrored page
# itself, so they are exactly his: his bold, italics and underlining and his Scripture links stay, his footnote numbers are left out,
# and the place after the words says "italics in original" and the like (source_marks.py).
#   D('statement', 'viii-the-end', 'There is yet to occur ...')      a block quotation, linked to that section
#   D('blog7', None, 'There is no such thing ...')                   his blogs have no sections: the link goes to the words
#   D('hell', 'i-the-place', ['first piece', 'second piece'])        pieces with " ... " between them
#   D('hank', 'sdfootnote15', '...')                                 one of his footnotes
# Give enough of the words to be the only place on the page; the whole quotation must be given, and it stops where it stops.
import html as _h, os, re
from urllib.parse import quote as _enc
from bs4 import BeautifulSoup
from source_marks import label

ATC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'atc')
NAMES = {'archivedblog': 'Archived Blog'}   # where the page's own title is only a file name
_KEEP = {'b', 'strong', 'i', 'em', 'u', 'a'}
_pages = {}


def _same(c): return {'\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"', '\xa0': ' '}.get(c, c)


def _page(slug, notes=False):
    """(html of the page's text, its words with one space between, the place in the html of each of their letters)"""
    if (slug, notes) not in _pages:
        t = open(f'{ATC}/{slug}/index.html', encoding='utf-8').read()
        a = t.index('<div class="body">'); z = t.find('<section aria-label="Footnotes"', a)
        if notes: a = z
        else: t = t[:z if z > 0 else len(t)]
        text, at, note = [], [], 0
        for m in re.finditer(r'<[^>]+>|&[#\w]+;|[^<&]|&', t[a:]):
            s, i = m.group(0), a + m.start()
            if s[0] == '<':
                if re.match(r'<sup class="fn"', s): note = 1
                elif s == '</sup>': note = 0
                elif re.match(r'</?(p|div|blockquote|br|li|h\d|td|tr)\b', s) and text and text[-1] != ' ': text.append(' '); at.append((i, i))
                continue
            if note: continue
            for c in _h.unescape(s):
                c = ' ' if _same(c).isspace() else _same(c)
                if c == ' ' and (not text or text[-1] == ' '): continue
                text.append(c); at.append((i, a + m.end()))
        _pages[slug, notes] = t, ''.join(text), at
    return _pages[slug, notes]


def _words(slug, piece, notes=False):
    t, text, at = _page(slug, notes)
    want = re.sub(r'\s+', ' ', ''.join(_same(c) for c in piece)).strip()
    n = text.count(want)
    assert n == 1, f'{slug}: {n} places say: {want}'
    k = text.index(want); a, z = at[k][0], at[k + len(want) - 1][1]
    open_ = []   # the bold, italics or link the words stand in
    for m in re.finditer(r'<(/?)(\w+)[^>]*>', t[t.index('<div class="body">'):a]):
        if m.group(2) not in _KEEP: continue
        if m.group(1):
            for i in range(len(open_) - 1, -1, -1):
                if open_[i][0] == m.group(2): del open_[i]; break
        else: open_.append((m.group(2), m.group(0)))
    soup = BeautifulSoup(''.join(x for _, x in open_) + t[a:z], 'html.parser')
    for x in soup.find_all('sup', class_='fn'): x.decompose()
    for x in soup.find_all(True):
        if x.name not in _KEEP: x.unwrap(); continue
        x.name = {'strong': 'b', 'em': 'i'}.get(x.name, x.name)
        if x.name == 'a':
            href = x.get('href', '')
            if href.startswith('#'): href = f'../../atc/{slug}/{href}'
            elif re.match(r'\.\./[^.]', href): href = '../../atc/' + href[3:]
            elif href.startswith('http') or not href: x.unwrap(); continue
            x.attrs = {'class': 'ref', 'href': href} if 'ref' in x.get('class', []) else {'href': href}
        else: x.attrs = {}
    out = re.sub(r'\s+', ' ', str(soup)).strip()
    return re.sub(r'<(b|i|u)>([^\w<>]*)</\1>', r'\2', out)   # not where only a space or a parenthesis is bold


def _hl(words):
    """The site's own link to words on a page (docs/share.js): #~hl=first words,last words"""
    enc = lambda s: _enc(s, safe="!*'()").replace('-', '%2D')
    w = re.sub(r'<[^>]+>', '', words); w = re.sub(r'\s+', ' ', _h.unescape(w)).strip().split(' ')
    return '#~hl=' + (enc(' '.join(w)) if len(w) <= 10 else enc(' '.join(w[:5])) + ',' + enc(' '.join(w[-5:])))


def cite(slug, sec=None, words=None, name=None):
    """"Statement of Faith, VIII. The End", linked to the section, or to the words where the page has no sections."""
    t = open(f'{ATC}/{slug}/index.html', encoding='utf-8').read()
    clean = lambda x: re.sub(r'\s+', ' ', _h.unescape(re.sub(r'<sup.*?</sup>|<[^>]+>', '', x, flags=re.S))).strip()
    title = name or NAMES.get(slug) or clean(re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S).group(1))
    if sec and re.match(r'(sdfootnote|n-)\d+$', sec): title += ', footnote ' + re.sub(r'\D', '', sec); at = '#' + sec
    elif sec:
        m = re.search(rf'<(\w+)[^>]*\bid="{re.escape(sec)}"[^>]*>(.*?)</\1>', t, re.S); assert m, f'{slug}: no section {sec}'
        big = re.match(r'\s*<(b|strong)>(.*?)</\1>', m.group(2), re.S)   # calvinarmin: more words stand after the heading, in the same paragraph
        title += ', ' + clean(big.group(2) if big and 'class="big"' in big.group(2) else m.group(2)).removesuffix('.'); at = '#' + sec
    else: at = _hl(words) if words else ''
    return f'<a href="../../atc/{slug}/{at}">{_h.escape(title, quote=False)}</a>'


def _said(words):
    said = label(words)
    return f', {said}' if said else ''


def D(slug, sec, words, name=None):
    """A block quotation of one of Darwin's articles."""
    pieces = [words] if isinstance(words, str) else words
    body = ' ... '.join(_words(slug, x, bool(sec and re.match(r'(sdfootnote|n-)\d+$', sec))) for x in pieces)
    return f'<blockquote class="df"><p>{body} (Darwin Fish, {cite(slug, sec, pieces[0], name)}{_said(body)})</p></blockquote>'


def DI(slug, sec, words, name=None):
    """His words inside a sentence, with their place after them: "..." (Statement of Faith, VIII. The End)"""
    his = _words(slug, words)
    return f'"{his}" ({cite(slug, sec, words, name)}{_said(his)})'
