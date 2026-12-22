# Give the articles' numbered section headings ("II. Two Men?") anchors, and link mentions of them:
# "points X & XI", "see point V below", 'under "II. Washer's Traditional False God"'.
# This ran over the whole flat mirror on 2026-12-15/16 (then it was tools/sections.py). tools/mirror_sync.py now calls
# link_one() for a page it adds or rebuilds; links to sections of other articles use the headings those pages have.
import re, glob, os
import exact
from bs4 import BeautifulSoup, NavigableString

OUT = '/home/user/gods-holy-word/docs/atc'
ROMAN = r'(?:X{0,3})(?:IX|IV|V?I{0,3})'
HEAD = re.compile(r'^(' + ROMAN + r')\.\s+(\S.*)$')
POINTS = re.compile(r'\b(points?|sections?)\s+(' + ROMAN + r')\b((?:\s*(?:,|&|and)\s*' + ROMAN + r'\b)*)')

def norm(t): return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()
def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:60]

def find_heads(body):
    heads = {}
    for el in body.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'div']):
        if el.find_parent(class_='notes') or el.find(['p', 'div', 'blockquote', 'li']): continue
        t = ' '.join(el.get_text().split())
        m = HEAD.match(t)
        if not m or not m.group(1) or len(t) > 120: continue
        if not (el.name.startswith('h') or el.find(['b', 'strong']) or el.select_one('.big, .mid')): continue
        r = m.group(1)
        if r in heads: continue
        el['id'] = slug(t); heads[r] = (el['id'], norm(t))
    return heads

def target_page(node, here):
    block = node.find_parent(['p', 'li', 'blockquote', 'div'])
    for a in node.find_all_previous('a', href=True):
        if block is not None and block not in a.parents: break
        h = a['href']
        if a.get('class') and ({'ref', 'n', 'xn'} & set(a['class'])): continue
        if h.endswith('.html') and '/' not in h: return h
    return here

def heads_of(path):
    """{roman: (id, normalized text)} of a mirrored page already built (docs/atc/<name>/index.html)."""
    if not os.path.exists(path): return {}
    body = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser').select_one('div.body')
    out = {}
    for el in (body.select('[id]') if body else []):
        t = ' '.join(el.get_text().split()); m = HEAD.match(t)
        if m and m.group(1) and m.group(1) not in out and el['id'] == slug(t): out[m.group(1)] = (el['id'], norm(t))
    return out

class _Lazy(dict):
    def __init__(self, here, pages): super().__init__(pages); self.here = here
    def get(self, k, d=None):
        if k not in self and k.endswith('.html'): self[k] = heads_of(f'{OUT}/{k[:-5]}/index.html')
        return dict.get(self, k, d)

def link_one(f):
    """Anchors and section links for one flat page f (atc/<name>.html, before it moves to its folder)."""
    return link_all([f])

def link_all(files=None):
    pages = {}
    soups = {}
    for f in (files or sorted(exact.skip(glob.glob(f'{OUT}/*.html')))):
        name = os.path.basename(f)
        soup = BeautifulSoup(open(f, encoding='utf-8').read(), 'html.parser')
        body = soup.select_one('div.body')
        if body is None: continue
        soups[name] = (f, soup, body)
        pages[name] = find_heads(body)
    if files: pages = _Lazy(None, pages)
    count = 0
    for name, (f, soup, body) in soups.items():
        for t in list(body.find_all(string=True)):
            if t.find_parent('a') or t.find_parent(id=True) is not None and t.find_parent(id=True).get('id', '').startswith(tuple(x[0] for x in pages[name].values()) or ('\0',)):
                continue
            s = str(t)
            # 'under "II. Washer's Traditional False God"' : the quoted heading text itself
            m = HEAD.match(s.strip())
            if m and m.group(1):
                prev = t.find_previous(string=True)
                pg = target_page(t, name)
                h = pages.get(pg, {}).get(m.group(1))
                if prev is not None and re.search(r'(["“]|\bunder)\s*$', str(prev)) and h and norm(s) and h[1].startswith(norm(s)[:20]):
                    a = soup.new_tag('a', attrs={'href': (f'#{h[0]}' if pg == name else f'{pg}#{h[0]}')})
                    t.replace_with(a); a.append(NavigableString(s)); count += 1
                    continue
            if not POINTS.search(s): continue
            pg = target_page(t, name)
            heads = pages.get(pg, {})
            parts = []; pos = 0
            for m in POINTS.finditer(s):
                romans = [m.group(2)] + re.findall(ROMAN + r'\b', m.group(3) or '')
                romans = [r for r in romans if r]
                if not romans or not all(r in heads for r in romans): continue
                seg_start = m.start(2)
                parts.append(NavigableString(s[pos:seg_start]))
                for piece in re.split(r'(\b' + ROMAN + r'\b)', s[seg_start:m.end()]):
                    if piece in heads:
                        a = soup.new_tag('a', attrs={'href': (f'#{heads[piece][0]}' if pg == name else f'{pg}#{heads[piece][0]}')}); a.string = piece
                        parts.append(a); count += 1
                    elif piece: parts.append(NavigableString(piece))
                pos = m.end()
            if not parts: continue
            parts.append(NavigableString(s[pos:]))
            first = parts[0]; t.replace_with(first)
            for p in parts[1:]: first.insert_after(p); first = p
        open(f, 'w', encoding='utf-8').write(str(soup))
    print('section links:', count, '| pages with numbered sections:', sum(1 for h in pages.values() if h))
    return pages

if __name__ == '__main__':
    link_all()
