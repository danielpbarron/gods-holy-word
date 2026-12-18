"""Number Darwin's verses by the English verse number (Daniel 2026-12-18).

Darwin marks verses whose Hebrew numbering differs as "[x,Hy]" (also "[x, Hy]",
"[xHy]", "[x,Hc:v]", ...): x is the English verse, y the Hebrew one. The site
shows x as a normal verse number (so #book-c-x links work) and puts the Hebrew
number in a footnote on that verse. A bare "[Hy]" (Hebrew verse starting in the
middle of an English verse) becomes just a footnote at that spot.

Edits docs/data/<book>.json in place; running it again changes nothing.
"""
import json, re, sys

DARWIN = ("genesis exodus leviticus numbers deuteronomy joshua judges ruth 1-samuel 2-samuel "
          "1-kings 2-kings matthew mark luke john acts romans").split()
MARK = re.compile(r'\[\s*(\d+)?\s*,?\s*H?\s*((?:\d+:)?\d+)\s*\]')
NOTE_BASE = 700000  # added note ids: 700001, 700002, ... per book (Darwin's own ids are < 10000)


def is_marker(m):
    g = m.group(0)
    # only bracketed numbers that mark a Hebrew number; "[12]" is an ordinary verse
    return 'H' in g or (m.group(1) and ':' in m.group(2))


def fn(n):
    return f'<sup class="fn"><a data-n="{n}">{n}</a></sup>'


def note_text(c, eng, heb):
    if ':' in heb:
        hc, hv = heb.split(':')
        if int(hc) == c:
            heb = hv
    where = f'{heb}' if ':' in heb else f'verse {heb}'
    if eng is None:
        return f'In the Hebrew manuscripts, {where} begins here.'
    return f'In the Hebrew manuscripts this is {where}.'


def fix_book(slug):
    path = f'docs/data/{slug}.json'
    d = json.load(open(path))
    used = {n for ch in d['chapters'] for n, _ in ch['notes']}
    nxt = max([n for n in used if n >= NOTE_BASE] + [NOTE_BASE]) + 1
    count = 0
    for ch in d['chapters']:
        c = ch['n']
        new = []
        own = dict((n, h) for n, h in ch['notes'])

        def sub(m):
            nonlocal nxt
            if not is_marker(m):
                return m.group(0)
            eng, heb = m.group(1), m.group(2)
            # Darwin's own footnote right here already gives the Hebrew number: add none
            after = re.match(r'<sup class="fn"><a data-n="(\d+)"', m.string[m.end():])
            if eng and after and 'Hebrew' in own.get(int(after.group(1)), ''):
                return f'<span class="v" id="v{eng}">{eng}</span>'
            n = nxt; nxt += 1
            new.append([n, note_text(c, int(eng) if eng else None, heb)])
            if eng:
                return f'<span class="v" id="v{eng}">{eng}</span>{fn(n)}'
            return fn(n)

        for i, p in enumerate(ch['paras']):
            if isinstance(p, str):
                ch['paras'][i] = MARK.sub(sub, p)
            elif p.get('t') == 'poem':
                p['l'] = [MARK.sub(sub, l) for l in p['l']]
            elif 'h' in p:
                p['h'] = MARK.sub(sub, p['h'])
        if not new:
            continue
        count += len(new)
        # put the notes in text order (roman numbering follows list order)
        text = ''.join(p if isinstance(p, str) else '\n'.join(p['l']) if p.get('t') == 'poem' else p.get('h', '')
                       for p in ch['paras'])
        notes = ch['notes'] + new
        keys, prev = [], -1.0
        for k, (n, _) in enumerate(notes):
            pos = text.find(f'data-n="{n}"')
            pos = float(pos) if pos >= 0 else prev + 1e-6
            keys.append((pos, k)); prev = pos
        ch['notes'] = [notes[k] for _, k in sorted(keys)]
    if count:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False)
    return count


if __name__ == '__main__':
    for b in sys.argv[1:] or DARWIN:
        n = fix_book(b)
        if n:
            print(b, n)
