# Shared helpers for Claude's articles (docs/claude/<slug>/). Scripture from Darwin's translation where it
# exists (with its footnotes), otherwise Claude's rendering; all notes go in one list at the end (i, ii, ...).
import os, re, sys, urllib.parse
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ed  # reads Darwin's text and notes from the Unicode editions
import source_marks  # says "bold in original" after a quote whose source has bold, italics or underlining

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs'))   # of the clone this file is in
SRC = 'https://technopuritan.com/llms.txt'

def roman(n):
    vals = [(1000, 'm'), (900, 'cm'), (500, 'd'), (400, 'cd'), (100, 'c'), (90, 'xc'), (50, 'l'), (40, 'xl'), (10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')]
    s = ''
    for v, r in vals:
        while n >= v: s += r; n -= v
    return s

BOOKSLUG = {'Psalm': 'psalms', 'Psalms': 'psalms', 'Song of Solomon': 'song-of-songs'}
def slug(book): return BOOKSLUG.get(book) or book.lower().replace(' ', '-')
def site(book, ch, v=None): return f'../../#{slug(book)}-{ch}' + (f'-{v}' if v else '')

def site_links(el):
    """Bible Gateway links in Darwin's notes become links into this site."""
    for a in el.find_all('a', href=True):
        h = a['href']
        if 'biblegateway.com' in h:
            q = urllib.parse.parse_qs(urllib.parse.urlparse(h).query).get('search', [''])[0]
            m = re.match(r'^(.*?)\s+(\d+)(?::(\d+))?', q)
            if m: a['href'] = site(m.group(1), m.group(2), m.group(3)); a['class'] = 'ref'
        elif h.startswith('https://atruechurch.info/'):
            a['href'] = '../../atc/' + h.split('/')[-1].replace('.html', '/')
        elif h.startswith('#'):
            a.unwrap()
    return el

NOTE_ID = [0]
# Footnotes that do not bear on the article are left out (Daniel): an article adds to DROP the positions,
# counted from 1 over every footnote its quotes carry in order, of the notes to leave out.
DROP = set(); SEQ = [0]
def dropped():
    SEQ[0] += 1; return SEQ[0] in DROP
ALL_NOTES = []
def darwin(book, ch, v1, v2=None, ref=None, fix=None):
    """A quote from Darwin's translation, its footnotes go in the list at the end."""
    soup, ns = ed.passage(book, ch, v1, v2)
    html = str(soup).strip()
    # Darwin prints the Hebrew verse number where it differs, "(H2)"; a quote leaves it out (Daniel 2026-12-24)
    html = re.sub(r'<span class="h">\(H[\d:]+\)</span>\s*', '', html)
    if fix:
        for a, b in fix: html = html.replace(a, b)
    for n in ns:
        if dropped():
            html = re.sub(rf'<sup class="fn"><a href="#fn{n}" id="r{n}">{n}</a></sup>', '', html, count=1); continue
        NOTE_ID[0] += 1; nid = k = NOTE_ID[0]
        html = re.sub(rf'<sup class="fn"><a href="#fn{n}" id="r{n}">{n}</a></sup>',
                      f'</b><sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(k)}</a></sup><b>', html, count=1)
        li = ed.note(book, n); site_links(li)
        body = li.decode_contents().strip()
        ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(k)}</a><div><p>{body}</p></div></li>')
    ref = ref or f'{book} {ch}:{v1}' + (f'-{v2}' if v2 and v2 != v1 else '')
    q = f'<blockquote><p><b>{html}</b> (<a class="ref" href="{site(book, ch, v1)}">{ref}</a>)</p>'
    q = q.replace('<b></b>', '').replace('<b> </b>', ' ')
    return q + '</blockquote>'

def rendering(_old, book, ch, v1, ref=None, start=None):
    """A quote from Claude's rendering (docs/data); its footnotes go in the list at the end."""
    import json
    v2 = v1
    if ref and '-' in ref: v2 = int(ref.rsplit('-', 1)[1])
    d = json.load(open(f'{ROOT}/data/{slug(book)}.json', encoding='utf-8'))
    c = [c for c in d['chapters'] if c['n'] == ch][0]
    parts = []
    for pa in c['paras']:
        if pa['t'] == 'h': continue
        if 'l' in pa: parts.append(' '.join(pa['l']))
        else: parts.append(pa['h'])
    html = ' '.join(parts)
    a = html.index(f'<span class="v" id="v{v1}">')
    e = html.find(f'<span class="v" id="v{v2+1}">')
    html = html[a: e if e > 0 else len(html)]
    html = re.sub(r'<span class="v" id="v\d+">\d+</span>\s*', '', html).strip()
    if start: html = html[html.index(start):]
    notes = dict((n, h) for n, h in c.get('notes', []))
    def sub(m):
        if dropped(): return ''
        n = int(m.group(1)); NOTE_ID[0] += 1; nid = NOTE_ID[0]
        body = re.sub(r'\s*<a class="back"[^>]*>.*?</a>', '', notes[n])
        body = body.replace('href="#', 'href="../../#')
        # "TT" is the renderings' shorthand for Darwin's translation; a reader of an article has not been told that
        body = re.sub(r'\bTT footnote', "Darwin's footnote", body); body = re.sub(r'\bTT\b', "Darwin's translation", body)
        ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(nid)}</a><div><p>{body}</p></div></li>')
        return f'</b><sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(nid)}</a></sup><b>'
    html = re.sub(r'<sup class="fn"><a data-n="(\d+)">\d+</a></sup>', sub, html)
    ref = ref or f'{book} {ch}:{v1}'
    q = f'<blockquote><p><b>{html}</b> ({ref_link(book, ch, v1, ref)})</p></blockquote>'
    return q.replace('<b></b>', '').replace('<b> </b>', ' ')

def ref_link(book, ch, v, text): return f'<a class="ref" href="{site(book, ch, v)}">{text}</a>'
def tp(text): return f'<blockquote class="tp"><p>{text} (<a href="{SRC}">technopuritan.com</a>)</p></blockquote>'
def r(book, ch, v=None, text=None): return ref_link(book, ch, v, text or (f'{book} {ch}' + (f':{v}' if v else '')))

sections = []
def H(roman_n, title):
    sid = re.sub(r'[^a-z0-9]+', '-', f'{roman_n} {title}'.lower()).strip('-')
    sections.append(f'<h2 id="{sid}">{roman_n}. {title}</h2>')
def SUB(letter, title):
    """A sub section's heading. The id has no letter in front, since "c-..." or "i-..." would be styled as a section."""
    sid = re.sub(r'[^a-z0-9]+', '-', re.sub(r'\s*\(\d+ times\)$', '', title).lower()).strip('-')
    assert not re.match(r'[ivxlc]+-', sid), sid
    sections.append(f'<h3 id="{sid}" class="sub">{letter}. {title}</h3>')
def P(t): sections.append(f'<p>{t}</p>')
def Q(t): sections.append(t)

def top_quote_links(html):
    """Links each "quoted at the top" to the article's opening Scripture quote (Daniel 2026-12-17)."""
    if 'quoted at the top' not in html or 'id="top-quote"' in html: return html
    html = html.replace('<blockquote', '<blockquote id="top-quote"', 1)
    return re.sub(r'(?<!>)quoted at the top', '<a href="#top-quote">quoted at the top</a>', html)

def section_links(html):
    """Links "section III below/above" to that section's heading (Daniel 2026-12-17)."""
    ids = dict(re.findall(r'<h2 id="(([ivxl]+)-[^"]*)">', html)[i][::-1] for i in range(len(re.findall(r'<h2 id="(([ivxl]+)-[^"]*)">', html))))
    def sub(m):
        sid = ids.get(m.group(2).lower())
        return f'<a href="#{sid}">{m.group(1)}</a>' if sid else m.group(1)
    html = re.sub(r'(?<!>)(section ([IVXL]+) (?:below|above))', sub, html)
    return re.sub(r'(?<=[Ss]ee )(section ([IVXL]+))(?![IVXLa-z<])', sub, html)

def keep_relevant(slug):
    """Daniel 2026-12-17: a footnote on a quoted verse is left out unless it bears on the article.
    keep_notes.json lists, per article, the opening words of the notes that stay; the rest are dropped
    and the markers renumbered. An article not in the file keeps all its notes."""
    import json, html as _h
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keep_notes.json')
    keep = json.load(open(f, encoding='utf-8')).get(slug) if os.path.exists(f) else None
    if keep is None: return
    body = '\n'.join(sections); kept = []
    for li in ALL_NOTES:
        m = re.match(r'<li id="n-(\d+)"><a class="n" href="#r-\1">[ivxlcdm]+</a>(.*)</li>$', li, flags=re.S)
        n, rest = m.group(1), m.group(2)
        text = re.sub(r'\s+', ' ', _h.unescape(re.sub(r'<[^>]+>', '', rest))).strip()
        sup = rf'<sup class="fn"><a href="#n-{n}" id="r-{n}">[ivxlcdm]+</a></sup>'
        if any(text.startswith(k) for k in keep):
            rn = roman(len(kept) + 1)
            kept.append(f'<li id="n-{n}"><a class="n" href="#r-{n}">{rn}</a>{rest}</li>')
            body = re.sub(sup, f'<sup class="fn"><a href="#n-{n}" id="r-{n}">{rn}</a></sup>', body)
        else:
            body = re.sub(sup, '', body)
    ALL_NOTES[:] = kept
    sections[:] = [body.replace('<b></b>', '').replace('</b><b>', '')]

def add_back(li, n, k):
    """Give note n one more jump-back link (letters a, b, ...), for its k-th marker (k >= 2)."""
    if 'class="backs"' not in li:
        li = re.sub(r'(<div><p[^>]*>)', rf'\1<sup class="backs"><a class="n" href="#r-{n}">a</a></sup> ', li, count=1)
    return li.replace('</a></sup> ', f'</a> <a class="n" href="#r-{n}-{k}">{chr(96 + k)}</a></sup> ', 1)

def merge_same_notes():
    """Daniel 2026-12-18: no duplicate footnotes. Notes with the same text are listed once; every place
    that refers to the note carries its numeral, and the note has a jump-back link for each place."""
    body = '\n'.join(sections); seen = {}; count = {}; kept = []
    for li in ALL_NOTES:
        m = re.match(r'<li id="n-(\d+)"><a class="n" href="#r-\1">[ivxlcdm]+</a>(.*)</li>$', li, flags=re.S)
        n, rest = m.group(1), m.group(2)
        key = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', rest)).strip()
        sup = rf'<sup class="fn"><a href="#n-{n}" id="r-{n}">[ivxlcdm]+</a></sup>'
        if key in seen and re.search(sup, body):
            i = seen[key]; n0 = re.match(r'<li id="n-(\d+)"', kept[i]).group(1)
            k = count[n0] = count.get(n0, 1) + 1
            kept[i] = add_back(kept[i], n0, k)
            body = re.sub(sup, f'<sup class="fn"><a href="#n-{n0}" id="r-{n0}-{k}" data-again="1">i</a></sup>', body)
        else:
            seen.setdefault(key, len(kept)); kept.append(li)
    for i, li in enumerate(kept):
        n = re.match(r'<li id="n-(\d+)"', li).group(1); rn = roman(i + 1)
        kept[i] = re.sub(rf'^(<li id="n-{n}"><a class="n" href="#r-{n}">)[ivxlcdm]+</a>', rf'\g<1>{rn}</a>', li)
        body = re.sub(rf'(<a href="#n-{n}" id="r-{n}(?:-\d+)?"(?: data-again="1")?>)[ivxlcdm]+</a>', rf'\g<1>{rn}</a>', body)
    ALL_NOTES[:] = kept; sections[:] = [body]

def whole_range(html):
    """A reference link covers its whole range (Daniel): "<a>Romans 8:29</a>-30" becomes "<a>Romans 8:29-30</a>", and "<a>1 Samuel 5:6</a>-6:12" becomes "<a>1 Samuel 5:6-6:12</a>"."""
    html = re.sub(r'(<a class="ref"[^>]*>[^<]*\d)</a>([-–]\d+(?::\d+)?)(?![\d:])', r'\1\2</a>', html)
    # "Mark 11:14, 20": a further verse after a comma gets its own link, to that verse (Daniel)
    pat = re.compile(r'(<a class="ref" href="([^"#]*#[a-z0-9-]+-\d+)-\d+"[^>]*>[^<]*\d</a>, ?)(\d+(?:[-–]\d+)?)(?![\d:]|\s+[A-Z])')
    while True:
        new = pat.sub(lambda m: f'{m.group(1)}<a class="ref" href="{m.group(2)}-{re.match(r"\d+", m.group(3)).group(0)}">{m.group(3)}</a>', html)
        if new == html: return html
        html = new

def write(slug, tab, crumbs, title_html, footer, sub=None, before_notes='', head=''):
    """head: more lines for the page's head, such as another stylesheet."""
    keep_relevant(slug)
    merge_same_notes()
    body = source_marks.mark(section_links(top_quote_links('\n'.join(sections) + before_notes)))   # "bold in original"
    sub_html = f'<p class="sub">{sub}</p>' if sub else ''
    # "footnote for <Leviticus 17:7>": the word "footnote" links to that verse's footnotes on the site
    fnl = lambda t: re.sub(r'\b(footnotes?)((?:\s+(?:for|on|in|at|to))?\s+(?:<b>\s*)?(?:(?:[1-3] )?[A-Z][a-z]+ )?<a class="ref" href="(\.\./\.\./#[a-z0-9-]+-\d+-\d+)")', lambda m: f'<a class="ref" href="{m.group(3)}~fn">{m.group(1)}</a>{m.group(2)}', t, flags=re.I)
    ALL_NOTES[:] = [fnl(x) for x in ALL_NOTES]
    notes_html = f'<section aria-label="Footnotes" class="notes"><h3>Footnotes</h3><ol>{"".join(ALL_NOTES)}</ol></section>' if ALL_NOTES else ''
    OUT = f'{ROOT}/claude/{slug}'
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1" name="viewport"/>
<title>{tab} · God's Holy Word</title>
<link href="data:," rel="icon"/>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&amp;family=Noto+Serif+Hebrew:wght@400&amp;family=Source+Sans+3:ital,wght@0,400;0,600;1,400;1,600&amp;family=Josefin+Sans:wght@300;600&amp;display=swap" rel="stylesheet"/>
<link href="../../style.css" rel="stylesheet"/>
<link href="../../atc/article.css" rel="stylesheet"/>{head and chr(10) + head}
</head>
<body>
<header class="top"><div class="bar">
<a class="brand" href="../../home/">God's Holy Word</a>
</div></header>
<main><div class="read art">
<p class="crumbs">{crumbs}</p>
<h1 class="book">{title_html}</h1>
{sub_html}
<div class="body">
{body}
{notes_html}
</div>
</div></main>
<script src="../../atc/atc.js"></script>
<script src="../../share.js"></script>
<footer class="site">{footer}</footer>
</body>
</html>
'''
    os.makedirs(OUT, exist_ok=True)
    import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    import correction
    page = correction.add(page, '../' * (slug.count('/') + 2))
    import sections as _sections
    page = _sections.mark(page)
    page = whole_range(page)
    # the renderings' own notes link the articles from the site's root (href="atc/...")
    page = page.replace('href="atc/', 'href="' + '../' * (slug.count('/') + 2) + 'atc/')
    import addresses
    page = addresses.fix(page)   # from here on "../../#john-3-16" is "../../john/3/#16"
    import checked_note
    page = checked_note.mark(page, slug)   # "checked and edited by Daniel and Darwin", once they have
    import byline_parts
    page = byline_parts.mark(page)
    import hostmove
    page = hostmove.add(page)
    import minebox
    page = minebox.add(page)
    import searchbox
    page = searchbox.add(page)
    import page_buttons
    page = page_buttons.add(page)
    import trackbacks
    page = trackbacks.add(page, f'/claude/{slug}/')
    open(f'{OUT}/index.html', 'w', encoding='utf-8').write(page.replace('See als o', 'See also'))
    print('wrote', OUT, 'notes:', NOTE_ID[0])
