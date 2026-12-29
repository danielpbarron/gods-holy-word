#!/usr/bin/env python3
# The Spanish words matched to the Hebrew and Greek (Daniel 2026-12-25): docs/data/spanish/orig/<book>/<chapter>.json.
#
#   {"v": {"16": {"h": crc of the verse's Spanish words, "e": one entry for each Spanish word}}}
#
# An entry is as in docs/data/orig (tools/orig.py): x = the word is part x of the original, -1-x = it goes with part x,
# [1, x, y] = it is parts x and y, [0, x, y] = it goes with them, null = nothing. The parts are those of the same verse in
# docs/data/orig/<book>/<chapter>.json, which a Spanish chapter loads too (docs/orig.js). A verse that the Spanish divides
# otherwise than that file does (John 18:31-32, where Darwin's English has the number 32 twice) also has "o", its own words
# of the original in that file's form, and "n", its footnotes' parts.
#
# These files are not made here. They come from the translation's working files (the project's spanish/full/ folder,
# tools/match/ there: a program matches the Spanish to the original by way of the English matching, and Claude read the
# doubtful words; m5_site.py writes the files). This script only checks them against the Spanish text, and tools/cachebust.py
# runs it. A verse whose Spanish has changed since it was matched is "out of step": on the page its words are shown without
# their partners (docs/orig.js compares "h" too) until the matching is made again. A book without a folder there has not been
# matched yet: its pages show the original without the partners, and say so. The matching is Claude's.
#
# The word box of a Spanish page is in Spanish (Daniel 2026-12-26), and this script writes and checks two things for it:
# - docs/data/spanish/orig/words/<file>.json: how the Spanish books translate each word of the original, counted from the
#   matches above: {"H1254": [how often, [Spanish words, how often, where], ...]}, in the form of "d" and "c" in
#   docs/data/orig/words/ (tools/orig_words.py) and split into the same files. docs/orig.js shows it as "En esta traducción".
# - forms(): that docs/es.js can say every form description ("noun, masculine, singular") in Spanish (tools/spanish_forms.js).
#
#   python3 tools/spanish_orig.py          checks the matches, writes the word counts, checks the form descriptions
import collections, glob, json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orig

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'docs', 'data')


def parts(x):
    return [] if x is None else x[1:] if isinstance(x, list) else [-1 - x] if x < 0 else [x]


def check():
    books = verses = words = 0
    wrong, later = [], []
    for path in sorted(glob.glob(os.path.join(DATA, 'spanish', '*.json'))):
        slug = os.path.basename(path)[:-5]
        if not os.path.isdir(os.path.join(DATA, 'spanish', 'orig', slug)):
            later.append(slug); continue
        text = orig.english(json.load(open(path, encoding='utf-8')), slug)
        books += 1
        for c in sorted({k[0] for k in text}):
            try:
                mine = json.load(open(os.path.join(DATA, 'spanish', 'orig', slug, f'{c}.json'), encoding='utf-8'))['v']
                og = {v['v']: v for v in json.load(open(os.path.join(DATA, 'orig', slug, f'{c}.json'), encoding='utf-8'))['v']}
            except FileNotFoundError:
                wrong.append(f'{slug} {c}: no file'); continue
            for (_, v), w in sorted((k, w) for k, w in text.items() if k[0] == c):
                m = mine.get(str(v))
                o = (m or {}).get('o') or og.get(v, {}).get('o', [])
                n = sum((len(x) - 2) // 3 for x in o)
                if not m:
                    wrong.append(f'{slug} {c}:{v}: not matched')
                elif m['h'] != orig.crc(w) or len(m['e']) != len(w):
                    wrong.append(f'{slug} {c}:{v}: out of step')
                elif any(not 0 <= p < n for e in m['e'] for p in parts(e)):
                    wrong.append(f'{slug} {c}:{v}: a part that the original does not have')
                else:
                    verses += 1; words += len(w)
    for x in wrong[:20]:
        print('  ', x)
    return (f'{books} books, {verses} verses, {words} words in step' + (f'; {len(wrong)} NOT in step' if wrong else '')
            + (f'; not matched yet: {", ".join(later)}' if later else ''))


# words that begin a sentence with a capital and are otherwise small: the word box shows them small
SMALL = set('y e o u ni el la los las lo un una al del en a de que con por para sobre desde entre hasta sin tras ante bajo hacia contra según '
            'entonces pero mas sino porque pues así ahora luego después también cuando si no ya aun aunque como donde mientras '
            'yo tú él ella nosotros vosotros ellos ellas me te se le les nos os mi mis tu tus su sus este esta esto estos estas ese esa eso '
            'aquel aquella aquello quien quienes todo toda todos todas he aquí allí'.split())


def renderings():
    """{key of a word of the original: {Spanish words: [(book, (chapter, verse)), ...]}}, from the verses that are in step"""
    import orig_words as OW
    R = collections.defaultdict(lambda: collections.defaultdict(list))
    for path in sorted(glob.glob(os.path.join(DATA, 'spanish', '*.json')), key=lambda p: OW.SL.index(os.path.basename(p)[:-5])):
        slug = os.path.basename(path)[:-5]
        text = orig.english(json.load(open(path, encoding='utf-8')), slug)
        for c in sorted({k[0] for k in text}):
            try:
                mine = json.load(open(os.path.join(DATA, 'spanish', 'orig', slug, f'{c}.json'), encoding='utf-8'))['v']
                og = {v['v']: v for v in json.load(open(os.path.join(DATA, 'orig', slug, f'{c}.json'), encoding='utf-8'))['v']}
            except FileNotFoundError:
                continue
            for (_, v), E in sorted((k, w) for k, w in text.items() if k[0] == c):
                m = mine.get(str(v))
                if not m or m['h'] != orig.crc(E) or len(m['e']) != len(E):
                    continue
                o = m.get('o') or og.get(v, {}).get('o', [])
                keys = [w[i + 1] for w in o for i in range(2, len(w), 3)]
                out = [OW.norm(x) for x in m['e']]
                by = collections.defaultdict(list)
                for j, e in enumerate(out):
                    if e and e[0]:
                        for i in e[1]:
                            if 0 <= i < len(keys): by[i].append(j)
                for i, key in enumerate(keys):
                    js = by.get(i, [])      # "dio a luz": the small words between belong to it too
                    if len(js) > 1:
                        js = [j for j in range(js[0], js[-1] + 1) if j in js or out[j] and not out[j][0] and i in out[j][1]]
                    R[key][' '.join(E[j] for j in js)].append((slug, (c, v)))
    return R


def count(write=True):
    """Writes docs/data/spanish/orig/words/: how the Spanish books translate each word of the original."""
    import orig_words as OW
    R = renderings()
    files = collections.defaultdict(dict)
    was, OW.SMALLCAPS = OW.SMALLCAPS, SMALL
    try:
        for k in sorted(R):
            top, tot = OW.grouped(R[k], k in OW.EXACT)
            if tot:
                m = re.match(r'([HG])(\d+)$', k)      # the same files as docs/data/orig/words/ (file() in docs/orig.js)
                files[m.group(1).lower() + str(int(m.group(2)) // 40) if m else 'x'][k] = [tot] + [[a, b, OW.refs(r)] for a, b, r in top]
    finally:
        OW.SMALLCAPS = was
    out = os.path.join(DATA, 'spanish', 'orig', 'words')
    changed = 0
    if write:
        os.makedirs(out, exist_ok=True)
        for old in set(os.listdir(out)) - {f + '.json' for f in files}:
            os.remove(os.path.join(out, old)); changed += 1
    for f, d in files.items():
        s = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        p = os.path.join(out, f + '.json')
        if not os.path.isfile(p) or open(p, encoding='utf-8').read() != s:
            changed += 1
            if write: open(p, 'w', encoding='utf-8').write(s)
    return f'{sum(len(d) for d in files.values())} words of the original in {len(files)} files, {changed} files changed'


def forms():
    """Whether docs/es.js says every form description of the word box in Spanish (needs node; says so if there is none)."""
    try:
        r = subprocess.run(['node', os.path.join(ROOT, 'tools', 'spanish_forms.js')], capture_output=True, text=True)
    except FileNotFoundError:
        return 'not checked (no node here)'
    return r.stdout.strip().replace('\n', '; ')


if __name__ == '__main__':
    print(check())
    print('how the Spanish books translate each word:', count())
    print('form descriptions:', forms())
