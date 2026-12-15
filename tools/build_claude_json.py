import json, re, os, sys, glob
from bs4 import BeautifulSoup
sys.path.insert(0, '/tmp/site/scripts')
import refs
OUT = '/tmp/site/data'
SRC = {}
for f in glob.glob('/mnt/project-files/ot-renderings/*.html') + glob.glob('/mnt/project-files/nt-renderings/*.html'):
    SRC[os.path.basename(f)[:-5]] = f
SRC['hebrews'] = '/tmp/site/claude/hebrews.html'
NAME = {refs.slug(b): b for b in refs.CANON}
NAME['song-of-songs'] = 'Song of Songs'

def unlink(h):
    h = re.sub(r'<a class="ref"[^>]*>(.*?)</a>', r'\1', h, flags=re.S)
    return h

def inner(el):
    return ''.join(str(c) for c in el.contents)

def fix_body(h, slug, ch, seen):
    h = re.sub(r'<b class="ch">\d+</b>', '', h)
    def v(m):
        c, n = m.group(1), m.group(2)
        if (c, n) in seen: return ''
        seen.add((c, n))
        return f'<span class="v" id="v{n}">{n}</span>'
    h = re.sub(r'<span class="v" id="v(\d+)-(\d+)">\[\d+\]</span>\s?', lambda m: (lambda r: r + ' ' if r else '')(v(m)), h)
    h = re.sub(r'<sup class="fn"><a href="#fn(\d+)" id="r\d+">\d+</a></sup>', r'<sup class="fn"><a data-n="\1">\1</a></sup>', h)
    h = re.sub(r'\s+', ' ', h).strip()
    h = h.replace('  ', ' ')
    return h

def fix_note(h, book, ch):
    h = re.sub(r'\s*<a href="#r\d+" class="back">↩</a>', '', h)
    h = unlink(h)
    h = refs.link(h, book, ch)
    h = re.sub(r'<span class="he"', '<span class="he" dir="rtl"', h)
    return h.strip()

def build(slug):
    path = SRC[slug]
    soup = BeautifulSoup(open(path, encoding='utf-8').read(), 'lxml')
    book = NAME[slug]
    intro = soup.select_one('section.intro')
    intro_h = unlink(inner(intro)).strip() if intro else ''
    art = soup.select_one('article.book') or soup.select_one('main')
    notes_all = {}
    for li in soup.select('ol.notes li'):
        n = int(li['id'][2:])
        notes_all[n] = li
    h1 = soup.find('h1')
    title_refs = [int(a['href'][3:]) for a in h1.select('sup.fn a')] if h1 else []
    sub = soup.select_one('.sub')
    if sub: title_refs += [int(a['href'][3:]) for a in sub.select('sup.fn a')]
    chapters = []
    for sec in soup.select('section.chapter'):
        n = int(sec['id'][1:])
        seen = set()
        paras = []
        refs_in = []
        for el in sec.children:
            if getattr(el, 'name', None) is None: continue
            if el.name == 'ol': continue
            cls = el.get('class') or []
            refs_in += [int(a['href'][3:]) for a in el.select('sup.fn a')]
            if el.name == 'p' and 'title' in cls:
                paras.append({'t': 'h', 'h': fix_body(inner(el), slug, n, seen)})
            elif el.name == 'p':
                paras.append({'t': 'p', 'h': fix_body(inner(el), slug, n, seen)})
            elif el.name == 'div' and 'poem' in cls:
                lines = [fix_body(inner(l), slug, n, seen) for l in el.select('.l')]
                paras.append({'t': 'poem', 'l': lines})
            elif el.name in ('h2', 'h3', 'h4'):
                paras.append({'t': 'h', 'h': fix_body(inner(el), slug, n, seen)})
            else:
                paras.append({'t': 'p', 'h': fix_body(str(el), slug, n, seen)})
        chapters.append({'n': n, 'paras': paras, 'refs': refs_in})
    if not chapters:
        raise SystemExit('no chapters ' + slug)
    chapters[0]['refs'] = title_refs + chapters[0]['refs']
    # headings between chapters (e.g., Psalms books) that sit outside sections are rare; ignore
    used = set()
    for c in chapters:
        c['notes'] = []
        for r in c.pop('refs'):
            if r in notes_all and r not in used:
                used.add(r)
                c['notes'].append([r, fix_note(inner(notes_all[r]), book, c['n'])])
    missing = [n for n in notes_all if n not in used]
    data = {'slug': slug, 'name': book, 'src': 'claude', 'intro': intro_h,
            'title_refs': title_refs, 'sub': [sub.get_text(), []] if sub else None, 'chapters': chapters}
    json.dump(data, open(f'{OUT}/{slug}.json', 'w'), ensure_ascii=False)
    return len(chapters), sum(len(c['notes']) for c in chapters), missing

if __name__ == '__main__':
    for slug in sorted(SRC):
        print(slug, *build(slug))
