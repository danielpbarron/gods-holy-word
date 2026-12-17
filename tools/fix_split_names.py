# One-time repair of an extraction error in Darwin's footnotes (docs/data): where the PDF has a stray glyph inside a
# book name ("Levi ticus 17:7"), the name was split around a tiny sprite and the references after it were linked
# to the wrong book. Joins the name and re-links the references. Darwin's wording is not changed.
import json, re, glob, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'data')
BOOKS = json.load(open(f'{ROOT}/books.json'))
BY = {b['n']: b for b in BOOKS}; BY['Psalm'] = BY['Psalms']
NUMBERED = {'Samuel', 'Kings', 'Chronicles', 'Corinthians', 'Thessalonians', 'Timothy', 'Peter', 'John'}
names = set(n.split()[-1] for n in BY) | {'Psalm'}
pairs = {(n[:i], n[i:]): n for n in names for i in range(1, len(n))}
SPLIT = re.compile(r'([A-Za-z]+)\s*<span class="hx"[^>]*></span>\s*([a-z]+)')
LINK = re.compile(r'(\s*(?:\(H[\d:]+\))?[,;]?\s*(?:and\s+)?)<a class="ref" href="#([a-z0-9-]+)">(\d[^<]*)</a>')
log = []
def fix(h, cur):
    out, pos = '', 0
    for m in SPLIT.finditer(h):
        key = (m.group(1), m.group(2))
        if key not in pairs or m.start() < pos: continue
        name = pairs[key]
        pre = h[:m.start()]
        num = re.search(r'([123])\s*$', pre) if name in NUMBERED else None
        if name in NUMBERED and not num and name != 'John': book = None
        else: book = BY.get((num.group(1) + ' ' if num else '') + name)
        seg = h[pos:m.start()]
        if name in NUMBERED and not num:
            # the book's number was itself mis-linked as a verse of the previous book: "<a ...>2</a> Chronic les"
            am = re.search(r'<a class="ref" href="#[a-z0-9-]+">([123])</a>(\s*)$', seg)
            if am: seg = seg[:am.start()] + am.group(1) + ' '; book = BY.get(am.group(1) + ' ' + name)
        out += seg + name; pos = m.end()
        n_re, ch = 0, None
        while book:
            lm = LINK.match(h, pos)
            if not lm or not lm.group(2).startswith(cur + '-'): break
            t = lm.group(3); mm = re.match(r'(?:(\d+):)?(\d+)', t)
            if mm.group(1): ch = int(mm.group(1))
            elif book['c'] == 1: ch = 1
            if ch is None or ch > book['c']: break
            out += f'{lm.group(1)}<a class="ref" href="#{book["s"]}-{ch}-{mm.group(2)}">{t}</a>'; pos = lm.end(); n_re += 1
        log.append((cur, (book or {}).get('n', name + '?'), n_re))
    return out + h[pos:]
def walk(x, cur):
    if isinstance(x, str): return fix(x, cur) if 'class="hx"' in x else x
    if isinstance(x, list): return [walk(y, cur) for y in x]
    if isinstance(x, dict): return {k: walk(v, cur) for k, v in x.items()}
    return x
for b in BOOKS:
    p = f'{ROOT}/{b["s"]}.json'
    raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
    d2 = walk(d, b['s'])
    if d2 != d:
        # keep the file's own formatting
        compact = json.dumps(d, ensure_ascii=False, separators=(',', ':')) == raw.strip()
        open(p, 'w', encoding='utf-8').write(json.dumps(d2, ensure_ascii=False, separators=(',', ':')) if compact else json.dumps(d2, ensure_ascii=False))
for l in log: print(l)
print(len(log))
