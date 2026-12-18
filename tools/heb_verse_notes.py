"""Claude's renderings: Hebrew verse numbers as a footnote on each verse (Daniel 2026-12-18).

Same convention as Darwin's books (tools/eng_numbers.py): verses are numbered by
the English Bibles, and each verse whose number differs in the Hebrew
manuscripts gets its own footnote giving the Hebrew number. This replaces the
one-note-per-chapter summary from tools/heb_numbers.py (note ids 900000+chapter).

The per-verse Hebrew numbers come from the "(H7:12)" markers in the data before
heb_numbers.py removed them (git commit 068f759^).

Also puts Isaiah 64:1 back where English Bibles have it (it was printed as the
second half of 63:19, as in the Hebrew).

  python3 tools/heb_verse_notes.py
"""
import json, re, subprocess

OLD_COMMIT = '068f759^'
BOOKS = ("1-chronicles 2-chronicles daniel ecclesiastes ezekiel hosea isaiah jeremiah job joel jonah "
         "malachi micah nahum nehemiah psalms song-of-songs zechariah").split()
H = re.compile(r'<span class="h">\((?:H(\d+):(\d+)(?:-(\d+))?|(not in H))\)</span>')
V = re.compile(r'<span class="v" id="v(\d+)">\d+</span>')
SUP = '<sup class="fn"><a data-n="{n}">{n}</a></sup>'
BASE = 700000


def old_map(slug):
    """{chapter: {'title': [(hch, hv)...], verse: [(hch, hv)...] or 'none'}}"""
    d = json.loads(subprocess.check_output(['git', 'show', f'{OLD_COMMIT}:docs/data/{slug}.json']))
    out = {}
    for ch in d['chapters']:
        m = {}
        cur = None
        for p in ch['paras']:
            for t in (p['l'] if p['t'] == 'poem' else [p.get('h', '')]):
                for x in re.finditer(V.pattern + '|' + H.pattern, t):
                    if x.group(1):
                        cur = int(x.group(1)); continue
                    key = cur if (cur is not None and p['t'] != 'h') else 'title'
                    if x.group(5):
                        m[key] = 'none'; continue
                    hch, a, b = int(x.group(2)), int(x.group(3)), int(x.group(4) or x.group(3))
                    lst = m.setdefault(key, [])
                    for hv in (a, b):
                        if (hch, hv) not in lst:
                            lst.append((hch, hv))
        if m:
            out[ch['n']] = m
    return out


def ref(c, refs, word):
    """'verse 3', 'verses 3-4', '51:3', '3:19-20' (chapter given only when it differs)."""
    hch = refs[0][0]
    a, b = refs[0][1], refs[-1][1]
    same = all(r[0] == hch for r in refs)
    if not same:
        return ', '.join(f'{r[0]}:{r[1]}' for r in refs)
    nums = str(a) if a == b else f'{a}-{b}'
    if hch != c:
        return f'{hch}:{nums}'
    return (f'verse {nums}' if a == b else f'verses {nums}') if word else nums


def note_text(c, key, val, first_verse_refs):
    back = ''
    if val == 'none':
        return 'This verse is not in the Hebrew manuscripts.'
    if key == 'title':
        hch, a = val[0]
        b = val[-1][1]
        if first_verse_refs and first_verse_refs != 'none' and first_verse_refs[0][0] == hch:
            b = max(b, first_verse_refs[0][1] - 1)
        refs = [(hch, a), (hch, b)] if b != a else [(hch, a)]
        return f'In the Hebrew manuscripts the title is {ref(c, refs, True)}.'
    return f'In the Hebrew manuscripts this is {ref(c, val, True)}.'


def order_notes(ch):
    text = ''.join('\n'.join(p['l']) if p['t'] == 'poem' else p.get('h', '') for p in ch['paras'])
    keys, prev = [], -1.0
    for k, (n, _) in enumerate(ch['notes']):
        pos = text.find(f'data-n="{n}"')
        pos = float(pos) if pos >= 0 else prev + 1e-6
        keys.append((pos, k)); prev = pos
    ch['notes'] = [ch['notes'][k] for _, k in sorted(keys)]


def fix_isaiah_64(d):
    c63, c64 = d['chapters'][62], d['chapters'][63]
    if any('id="v1"' in l for p in c64['paras'] for l in p.get('l', [])):
        return
    poem = c63['paras'][-1]
    tail = ['Oh that you would tear the heavens and come down,',
            'that the mountains might quake at your presence!<sup class="fn"><a data-n="267">267</a></sup>']
    assert poem['l'][-2:] == tail, poem['l'][-2:]
    poem['l'] = poem['l'][:-2]
    c63['notes'] = [x for x in c63['notes'] if x[0] != 267]
    first = c64['paras'][0]
    first['l'] = ['<span class="v" id="v1">1</span> ' + tail[0], 'that the mountains might quake at your presence!'] + first['l']


def fix_book(slug):
    path = f'docs/data/{slug}.json'
    d = json.load(open(path, encoding='utf-8'))
    if any(BASE < n < 900000 for ch in d['chapters'] for n, _ in ch['notes']):
        return 0   # already done
    if slug == 'isaiah':
        fix_isaiah_64(d)
    old = old_map(slug)
    if slug == 'isaiah':   # 64:1 is now its own verse: the end of Hebrew 63:19
        old.setdefault(64, {})[1] = 'isa63'
    nxt = BASE + 1 + max([0] + [n - BASE for ch in d['chapters'] for n, _ in ch['notes'] if BASE < n < 900000])
    count = 0
    for ch in d['chapters']:
        c = ch['n']
        # drop the old one-per-chapter note
        drop = [n for n, _ in ch['notes'] if n >= 900000]
        for n in drop:
            s = SUP.format(n=n)
            for p in ch['paras']:
                if p['t'] == 'poem':
                    p['l'] = [l.replace(s, '') for l in p['l']]
                elif 'h' in p:
                    p['h'] = p['h'].replace(s, '')
        ch['notes'] = [x for x in ch['notes'] if x[0] not in drop]
        m = old.get(c)
        if not m:
            continue
        done = set()
        for p in ch['paras']:
            def add_at(key, text_):
                nonlocal nxt, count
                val = m[key]
                if val == 'isa63':
                    t = 'In the Hebrew manuscripts this is the second half of 63:19.'
                else:
                    t = note_text(c, key, val, m.get(1))
                n = nxt; nxt += 1; count += 1
                ch['notes'].append([n, f'{t} <a class="back" href="#r{n}">↩</a>'])
                done.add(key)
                return SUP.format(n=n)
            def sub_verses(t):
                def r(x):
                    v = int(x.group(1))
                    if v in m and v not in done:
                        return x.group(0) + add_at(v, t)
                    return x.group(0)
                return V.sub(r, t)
            if p['t'] == 'h':
                if 'title' in m and 'title' not in done:
                    p['h'] = add_at('title', p['h']) + p['h']
            elif p['t'] == 'poem':
                p['l'] = [sub_verses(l) for l in p['l']]
            elif 'h' in p:
                p['h'] = sub_verses(p['h'])
        missing = [k for k in m if k not in done]
        if missing:
            print('NOT PLACED', slug, c, missing)
        order_notes(ch)
    json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False)
    return count


if __name__ == '__main__':
    for b in BOOKS:
        print(b, fix_book(b))
