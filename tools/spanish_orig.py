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
# their partners (docs/orig.js compares "h" too) until the matching is made again. The matching is Claude's.
import glob, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orig

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'docs', 'data')


def parts(x):
    return [] if x is None else x[1:] if isinstance(x, list) else [-1 - x] if x < 0 else [x]


def check():
    books = verses = words = 0
    wrong = []
    for path in sorted(glob.glob(os.path.join(DATA, 'spanish', '*.json'))):
        slug = os.path.basename(path)[:-5]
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
    return f'{books} books, {verses} verses, {words} words in step' + (f'; {len(wrong)} NOT in step' if wrong else '')


if __name__ == '__main__':
    print(check())
