# The word box of the side by side view (docs/orig.js) says how each Hebrew, Aramaic or Greek word is translated in Darwin Fish's books
# and in Claude's: docs/data/orig/words/*.json, "d" and "c" of every word (format: opening note of tools/orig.py). This counts them
# again from the matches in docs/data/orig/<book>/<chapter>.json. Run it after the matches were changed:
#     python3 tools/orig_words.py            writes the files; --check only says how many words would change
# "w", "t" (the word and how it is read) and "f" (the footnotes on it) are left as they are.
import collections, glob, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orig as O

D = O.D
BOOKS = json.load(open(f'{D}/books.json', encoding='utf-8'))
SL = [b['s'] for b in BOOKS]
DAR = {b['s'] for b in BOOKS if b.get('d')}
LABEL = {'in place': 'in place of', 'before face': 'before', 'behold there': 'behold'}      # said in full, or without the word that slipped in
SMALLCAPS = {'the', 'and', 'in', 'to', 'of', 'he', 'it', 'who', 'that', 'this', 'for', 'but', 'then', 'so', 'now', 'behold', 'with', 'upon',
             'from', 'they', 'you', 'we'}
EXACT = ('H430', 'H410', 'H433', 'H426', 'G2316')      # "God" and "Gods" are counted apart


def norm(x):
    """(has a word of its own, [parts]) or None"""
    if x is None:
        return None
    if isinstance(x, list):
        return bool(x[0]), x[1:]
    return (True, [x]) if x >= 0 else (False, [-1 - x])


def renderings():
    """{'d' or 'c': {key: {English: [(book, (chapter, verse)), ...]}}}; '' = not translated"""
    R = {'d': collections.defaultdict(lambda: collections.defaultdict(list)), 'c': collections.defaultdict(lambda: collections.defaultdict(list))}
    for s in SL:
        if not os.path.isdir(f'{D}/orig/{s}'):
            continue
        en = O.english(json.load(open(f'{D}/{s}.json', encoding='utf-8')), s)
        side = R['d' if s in DAR else 'c']
        for f in sorted(glob.glob(f'{D}/orig/{s}/*.json'), key=lambda f: int(os.path.basename(f)[:-5])):
            c = int(os.path.basename(f)[:-5])
            for v in json.load(open(f, encoding='utf-8'))['v']:
                E = en.get((c, v['v']), [])
                out = [norm(x) for x in v['e']]
                if len(out) != len(E) or v['h'] != O.crc(E):
                    continue      # the English was changed and tools/orig.py has not run yet
                keys = [w[i + 1] for w in v['o'] for i in range(2, len(w), 3)]
                by = collections.defaultdict(list)
                for j, e in enumerate(out):
                    if e and e[0]:
                        for i in e[1]:
                            by[i].append(j)
                for i, key in enumerate(keys):
                    js = by.get(i, [])      # "came to pass": the small words between belong to it too
                    if len(js) > 1:
                        js = [j for j in range(js[0], js[-1] + 1) if j in js or out[j] and not out[j][0] and i in out[j][1]]
                    side[key][' '.join(E[j] for j in js).replace('’', "'")].append((s, (c, v['v'])))
    return R


def grouped(x, exact=False, most=8, refs=30):
    """[(words, how often, first places)], and the total"""
    g = collections.defaultdict(list)
    for w, at in x.items():
        w = LABEL.get(w.lower(), w)
        g[w if exact else w.lower()].append((w, at))
    out = []
    for forms in g.values():
        c = collections.Counter()
        at = []
        for w, a in forms:
            c[w] += len(a)
            at += a
        low = collections.Counter()
        for w, n in c.items():
            low[w.lower()] += n
        top = low.most_common(1)[0][0]
        best = max((w for w in c if w.lower() == top), key=lambda w: (c[w] * (1.6 if w != w.lower() and w[:1].isupper() and top not in SMALLCAPS else 1)))
        if best.lower() != best and sum(n for w, n in c.items() if w == w.lower()) * 2 > c[best]:
            best = best.lower()
        if best.split(' ')[0].lower() in SMALLCAPS:
            best = best[:1].lower() + best[1:]
        order = {b: i for i, b in enumerate(SL)}
        at = sorted(set(at), key=lambda r: (order[r[0]], r[1]))
        out.append((best, sum(c.values()), [[a, b[0], b[1]] for a, b in at[:refs]]))
    tot = sum(r[1] for r in out)      # a lone pair of words is more likely a slip of the matching
    out = [r for r in out if not (' ' in r[0] and (tot >= 10 and r[1] == 1 or tot >= 20 and r[1] <= 3 or r[0].lower() in ('who what', 'in the place')))
           and not (' ' in r[0] and (re.search(r'\b(\w+) \1\b', r[0], re.I) or re.search(r'^of\b|\bof$', r[0])
                                     and r[0] not in ('because of', 'out of', 'instead of', 'ahead of', 'in front of')))]
    out.sort(key=lambda r: -r[1])
    return out[:most], tot


def refs(at):
    """'0 1:1,3;2:4|1 3:4': book number, chapter, verses"""
    o = collections.OrderedDict()
    for b, c, v in at:
        o.setdefault(SL.index(b), collections.OrderedDict()).setdefault(c, []).append(str(v))
    return '|'.join(f'{b} ' + ';'.join(f'{c}:' + ','.join(dict.fromkeys(vs)) for c, vs in cs.items()) for b, cs in o.items())


def main(write=True):
    R = renderings()
    changed = total = 0
    for f in sorted(glob.glob(f'{D}/orig/words/*.json')):
        before = open(f, encoding='utf-8').read()
        d = json.loads(before)
        for k, e in d.items():
            total += 1
            was = (e.get('d'), e.get('c'))
            for side in 'dc':
                top, tot = grouped(R[side].get(k, {}), k in EXACT)
                e.pop(side, None)
                if tot:
                    e[side] = [tot] + [[a, b, refs(r if b <= 400 else r[:12])] for a, b, r in top]
            changed += was != (e.get('d'), e.get('c'))
            d[k] = {x: e[x] for x in ('w', 't', 'd', 'c', 'f') if x in e}
        after = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        if write and after != before:
            open(f, 'w', encoding='utf-8').write(after)
    return f'{changed} of {total} words with other counts'


if __name__ == '__main__':
    print(main('--check' not in sys.argv))
