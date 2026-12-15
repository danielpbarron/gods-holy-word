# Post-process the restyled atruechurch.info mirror (docs/atc):
#  - footnote markers and endnote labels shown as lowercase roman numerals, linked both ways
#  - Scripture references linked to the site's chapters (../index.html#book-ch-v)
import re, sys, glob, os
sys.path.insert(0, '/home/user/gods-holy-word/tools')
import refs
from bs4 import BeautifulSoup, NavigableString

OUT = '/home/user/gods-holy-word/docs/atc'

def roman(n):
    out = ''
    for v, s in ((1000,'m'),(900,'cm'),(500,'d'),(400,'cd'),(100,'c'),(90,'xc'),(50,'l'),(40,'xl'),(10,'x'),(9,'ix'),(5,'v'),(4,'iv'),(1,'i')):
        while n >= v: out += s; n -= v
    return out

XREF = re.compile(r'(\bsee (?:also )?(?:the )?(?:end|foot)notes? )(#?\d{1,3}(?:(?:\s*(?:,|&|and)\s*)#?\d{1,3})*)', re.I)
LABEL = re.compile(r'^\s*(\d{1,3})\s*\.\s*')

def footnotes(body, soup):
    sups = [s for s in body.find_all('sup') if re.fullmatch(r'\s*\d{1,3}\s*', s.get_text()) and not s.find_parent('a')]
    xrefs = [t for t in body.find_all(string=XREF) if not t.find_parent('a')]
    xnums = {int(n) for t in xrefs for m in XREF.finditer(t) for n in re.findall(r'\d+', m.group(2))}
    if not sups and not xnums: return 0, 0
    nums = {int(s.get_text()) for s in sups} | xnums
    if not sups: sups_last = xrefs[-1]
    else: sups_last = sups[-1]
    # endnote paragraphs: after the last marker, numbered 1, 2, 3... in order
    last = sups_last
    found = {}
    expect = 1
    for p in last.find_all_next(['p', 'li']):
        if expect not in nums: break
        m = LABEL.match(p.get_text())
        if m and int(m.group(1)) == expect:
            found[expect] = p; expect += 1
    # fall back: notes may sit before the last marker (e.g. a marker inside a note); try from the first marker
    if len(found) < max(nums) and len(found) < len(nums):
        found2 = {}; expect = 1
        start = None
        for p in body.find_all(['p', 'li']):
            m = LABEL.match(p.get_text())
            if m and int(m.group(1)) == 1 and expect == 1:
                # candidate start: paragraph 1 must come after marker 1
                mk = [s for s in sups if int(s.get_text()) == 1] or xrefs
                if mk and p in mk[0].find_all_next(['p', 'li']):
                    start = p; break
        if start is not None:
            for p in [start] + start.find_all_next(['p', 'li']):
                m = LABEL.match(p.get_text())
                if m and int(m.group(1)) == expect:
                    found2[expect] = p; expect += 1
        if len(found2) > len(found): found = found2
    # rewrite labels
    for n, p in found.items():
        p['class'] = (p.get('class') or []) + ['endnote']
        p['id'] = f'n-{n}'
        # remove the leading "N." text (it may be inside <b>)
        for t in p.find_all(string=True):
            if not t.strip(): continue
            m = LABEL.match(t)
            if m:
                rest = t[m.end():]
                a = soup.new_tag('a', attrs={'class': 'n', 'href': f'#r-{n}'}); a.string = roman(n) + '.'
                t.replace_with(a); a.insert_after(NavigableString(' ' + rest if rest else ' '))
                par = a.parent
                if par is not p and par.name in ('b', 'strong') and not par.get_text().strip(' .'+roman(n)):
                    par.unwrap()
            else:
                # label split across nodes, e.g. "19" + "." ; handle the simple "N" then "." case
                mm = re.match(r'^\s*(\d{1,3})\s*$', t)
                if mm and int(mm.group(1)) == n:
                    a = soup.new_tag('a', attrs={'class': 'n', 'href': f'#r-{n}'}); a.string = roman(n) + '.'
                    t.replace_with(a)
                    nxt = a.find_next(string=True)
                    if nxt is not None: nxt.replace_with(re.sub(r'^\s*\.\s*', ' ', nxt))
            break
    seen = set()
    for s in sups:
        n = int(s.get_text())
        if n not in found:
            continue  # quoted material whose notes aren't on the page: keep the original number
        s.clear(); s['class'] = ['fn']
        if n in found:
            a = soup.new_tag('a', attrs={'href': f'#n-{n}'})
            if n not in seen: a['id'] = f'r-{n}'; seen.add(n)
            a.string = roman(n); s.append(a)
        else:
            s.string = roman(n)
    # "see endnote 28" / "see footnote #1 above": roman numeral linked to the note
    for t in xrefs:
        if t.find_parent(class_='endnote') is None and not any(int(n) in found for m in XREF.finditer(t) for n in re.findall(r'\d+', m.group(2))):
            continue
        parts = []; pos = 0; txt = str(t)
        for m in XREF.finditer(txt):
            ns = re.findall(r'\d+', m.group(2))
            if not all(int(n) in found for n in ns): continue
            parts.append(NavigableString(txt[pos:m.start(2)]))
            for piece in re.split(r'(#?\d+)', m.group(2)):
                mm = re.fullmatch(r'#?(\d+)', piece)
                if mm:
                    a = soup.new_tag('a', attrs={'class': 'xn', 'href': f'#n-{int(mm.group(1))}'}); a.string = roman(int(mm.group(1))); parts.append(a)
                elif piece: parts.append(NavigableString(piece))
            pos = m.end(2)
        if not parts: continue
        parts.append(NavigableString(txt[pos:]))
        first = parts[0]; t.replace_with(first)
        for p in parts[1:]: first.insert_after(p); first = p
    return len(found), max(nums)

def verses(body):
    html = body.decode_contents()
    linked = refs.link(html, None, None)
    linked = linked.replace('<a class="ref" href="#', '<a class="ref" href="../index.html#')
    return linked

def main():
    report = []
    for f in sorted(glob.glob(f'{OUT}/*.html')):
        name = os.path.basename(f)
        if name == 'articles.html': continue
        s = open(f, encoding='utf-8').read()
        soup = BeautifulSoup(s, 'html.parser')
        body = soup.select_one('div.body')
        if body is None: continue
        for t in body.find_all(string=lambda x: x and '<!DOCTYPE' in x): t.extract()
        got, mx = footnotes(body, soup)
        if mx: report.append((name, got, mx))
        new = BeautifulSoup(verses(body), 'html.parser')
        # no links inside links
        for a in new.select('a a.ref'): a.unwrap()
        body.clear()
        for c in list(new.contents): body.append(c)
        open(f, 'w', encoding='utf-8').write(str(soup))
    for r in report: print(*r)

if __name__ == '__main__':
    main()
