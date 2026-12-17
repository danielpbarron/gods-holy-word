# Claude's renderings marked a differing Hebrew verse number beside each verse as (H7:12).
# Daniel (2026-12-17): keep those out of the text. This moves them into one footnote per chapter,
# placed where the numbering first differs (the psalm title, or the first such verse).
# Run once over docs/data/*.json (only src == 'claude' books); idempotent (no markers left afterwards).
import json, re, glob, sys
H = re.compile(r'<span class="h">\((?:H(\d+):(\d+)(?:-(\d+))?|(not in H))\)</span>\s*')
V = re.compile(r'<span class="v" id="v(\d+)">\d+</span>')
SUP = re.compile(r'<sup class="fn"><a data-n="(\d+)">')

def rng(a, b, word=True):
    if a == b: return (f'verse {a}' if word else f'{a}')
    return (f'verses {a}-{b}' if word else f'{a}-{b}')

def describe(ch, title, verses):
    """title = (hch, v1, v2) or None; verses = [(eng v, hch, hv)] in order."""
    parts = []
    if title:
        hch, a, b = title
        if verses and verses[0][0] == 1 and verses[0][1] == hch and verses[0][2] > b: b = verses[0][2] - 1
        if not verses: parts.append('the title is the beginning of verse 1')
        else: parts.append('the title is ' + (rng(a, b) if hch == ch else f'{hch}:{rng(a, b, False)}'))
    runs = []
    for v, hch, hv in verses:
        if hch is None: runs.append([v, v, None, None, None]); continue
        if runs and runs[-1][1] == v - 1 and runs[-1][2] == hch and runs[-1][4] == hv - 1:
            runs[-1][1] = v; runs[-1][4] = hv
        else: runs.append([v, v, hch, hv, hv])
    for a, b, hch, ha, hb in runs:
        if hch is None: parts.append(f'verse {a} is not found'); continue
        is_are = 'is' if a == b else 'are'
        parts.append(f'{rng(a, b)} {is_are} ' + (rng(ha, hb) if hch == ch else f'{hch}:{rng(ha, hb, False)}'))
    if len(parts) > 1: s = ', '.join(parts[:-1]) + (',' if len(parts) > 2 else '') + ' and ' + parts[-1]
    else: s = parts[0]
    return f'In the Hebrew text {s}.'

def do_chapter(c):
    ch = c['n']; title = None; verses = []; cur = [None]; seen = set()
    first = [None]   # (para index, line index or None) of the first marker
    def strip(text, pi, li):
        out = []; pos = 0
        for m in re.finditer(V.pattern + '|' + H.pattern, text):
            if m.group(1): cur[0] = int(m.group(1)); continue
            out.append(text[pos:m.start()]); pos = m.end()
            if first[0] is None: first[0] = (pi, li)
            if m.group(5):
                if cur[0] not in seen: seen.add(cur[0]); verses.append((cur[0], None, None))
                continue
            hch, a, b = int(m.group(2)), int(m.group(3)), int(m.group(4) or m.group(3))
            if cur[0] is None:
                nonlocal_title.append((hch, a, b))
            elif cur[0] not in seen:
                seen.add(cur[0]); verses.append((cur[0], hch, a))
        out.append(text[pos:]); return ''.join(out)
    nonlocal_title = []
    for pi, p in enumerate(c['paras']):
        if 'l' in p: p['l'] = [strip(l, pi, li) for li, l in enumerate(p['l'])]
        elif 'h' in p: p['h'] = strip(p['h'], pi, None)
    if first[0] is None: return False
    if nonlocal_title: title = (nonlocal_title[0][0], min(t[1] for t in nonlocal_title), max(t[2] for t in nonlocal_title))
    text = describe(ch, title, verses)
    nid = 900000 + ch
    sup = f'<sup class="fn"><a data-n="{nid}">{nid}</a></sup>'
    pi, li = first[0]; p = c['paras'][pi]
    def place(s):
        if title: return s + sup            # end of the title
        v0 = verses[0][0]
        return re.sub(rf'(<span class="v" id="v{v0}">\d+</span>)', lambda m: m.group(1) + sup, s, count=1)
    if li is None: p['h'] = place(p['h'])
    else: p['l'][li] = place(p['l'][li])
    # insert the note in order of appearance
    flat = ''.join((' '.join(q['l']) if 'l' in q else q.get('h', '')) + ' ' for q in c['paras'])
    order = [int(n) for n in SUP.findall(flat)]
    k = order.index(nid); before = set(order[:k])
    notes = c.setdefault('notes', [])
    idx = max([i + 1 for i, (n, _) in enumerate(notes) if n in before], default=0)
    notes.insert(idx, [nid, text + f' <a class="back" href="#r{nid}">↩</a>'])
    return True

n = 0
for f in sorted(glob.glob('/home/user/gods-holy-word/docs/data/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    if not isinstance(d, dict) or d.get('src') != 'claude' or not isinstance(d.get('chapters'), list): continue
    k = sum(do_chapter(c) for c in d['chapters'])
    if 'intro' in d:
        d['intro'] = d['intro'].replace(' Where the Hebrew numbering differs from the English, the Hebrew is shown beside the verse number as (H…).', ' Where the Hebrew numbering differs from the English, a footnote in that chapter gives the Hebrew numbers.')
        d['intro'] = d['intro'].replace('The titles are printed in italics before verse 1, with the Hebrew verse number. The verses follow the English numbering, with the Hebrew number beside it where they differ.', 'The titles are printed in italics before verse 1. The verses follow the English numbering, and a footnote on the title gives the Hebrew numbers where they differ.')
    if k:
        json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
        n += k; print(f.split('/')[-1], k)
print('chapters changed', n)
