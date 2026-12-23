# Builds docs/data/search-alt.json for the "Did you mean this verse?" part of the site search
# (Daniel 2026-12-20: he may remember a verse in another translation's wording, so a search that finds
# nothing or little in this translation also looks at other translations, then shows the verse in
# this translation's own text).
#
# Only public domain translations are used: KJV, BSB, YLT, BLB, plus the KJV's words with likely modern words added
# (tools/kjv_modern.py, Daniel 2026-12-20; shown to readers as "KJV (in modern words)") (see /mnt/project-files/sources/README.md).
# Not the NKJV (copyrighted, and Bible Gateway forbids bulk copying), not the ESV or Jubilee 2000
# (Daniel's personal copies), not the Douay-Rheims (Vulgate numbering, so its verses don't line up).
# The reader never sees these translations' text. The KJV column (public domain) is the whole verse's words in order,
# folded, so a quoted phrase can be matched in KJV word order ("the Lord is a man" -> Exodus 15:3). For the others
# the file keeps only
# the words that translation uses there and this site's verse doesn't, folded like the search does
# (lowercase, no accents or punctuation), each word once, in alphabetical order. That's enough to
# tell which verse a reader means, not something you can read the verse from.
#
#   {"t": ["KJV", "KJV (in modern words)", "BSB", "YLT", "BLB"], "v": [[extra KJV words, extra BSB words, ...], ...]}
#   "KJV (in modern words)" holds only the modern words it adds; the site adds the KJV column to it.
#   "v" lines up with search-verses.json "v" (same order, same length).
#
# Needs the source files in /mnt/project-files/sources/english/ (not in this repo), so it isn't run by
# cachebust.py. Run it again after search_index.py whenever verse text or numbering changes:
#   python3 tools/search_alt.py [sources/english folder]
import json, os, re, sys, unicodedata

T = os.path.dirname(os.path.abspath(__file__))
D = os.path.normpath(os.path.join(T, '..', 'docs'))
SRC = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/sources/english'
# eBible one-verse-per-line files: line N is the verse on line N of ebible-vref.txt. (The eBible KJV file is
# off by a verse in some psalms, e.g. its Psalm 46:10 is the KJV's 46:9, so the KJV comes from the OSIS file.)
EBIBLE = [('BSB', 'bsb/eng-engbsb.txt'), ('YLT', 'ylt/eng-engylt.txt')]
# Those two leave out 136 verses that the Hebrew Bible numbers otherwise (Joel 2:28-32 and 3:6-21, Malachi 4 ...), so these
# come from complete copies, "Book C:V<TAB>text".
COMPLETE = [('BSB', 'bsb/bsb-verses.tsv'), ('YLT', 'ylt/ylt-verses.tsv')]
OSIS_KJV = 'kjv/eng-kjv.osis.xml'
OSIS_BOOKS = ('Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song '
              'Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal Matt Mark Luke John Acts Rom '
              '1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev').split()
NONWORD = re.compile(r'[^\w]+|_')


def fold(s):
    # same as fold() in docs/app.js
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.category(c).startswith('M'))
    return NONWORD.sub(' ', s.lower()).split()


def load(books):
    codes = []  # the 66 book codes in eBible order, matched to books.json (same canonical order)
    out = {}
    vref = [l.split() for l in open(f'{SRC}/ebible-vref.txt', encoding='utf-8').read().splitlines()]
    for b, _ in vref:
        if b not in codes and len(codes) < 66:
            codes.append(b)
    slug = dict(zip(codes, [b['s'] for b in books]))
    for name, path in EBIBLE:
        lines = open(f'{SRC}/{path}', encoding='utf-8').read().split('\n')
        m = out[name] = {}
        for (b, cv), t in zip(vref, lines):
            if b in slug and t.strip():
                c, v = cv.split(':')
                m[(slug[b], int(c), int(v))] = t
    by_name = {b['n']: b['s'] for b in books}
    for name, path in COMPLETE:
        for line in open(f'{SRC}/{path}', encoding='utf-8'):
            ref, _, t = line.rstrip('\n').partition('\t')
            b, _, cv = ref.rpartition(' ')
            c, v = cv.split(':')
            out[name].setdefault((by_name[b], int(c), int(v)), t)
    # KJV: OSIS milestones <verse sID .../> text <verse eID .../>; translators' notes left out
    x = re.sub(r'<note\b.*?</note>', '', open(f'{SRC}/{OSIS_KJV}', encoding='utf-8').read(), flags=re.S)
    oslug = dict(zip(OSIS_BOOKS, [b['s'] for b in books]))
    m = out['KJV'] = {}
    for r in re.finditer(r'<verse osisID="([^".]+)\.(\d+)\.(\d+)" sID="[^"]+"[^>]*/>(.*?)<verse eID=', x, re.S):
        if r.group(1) in oslug:
            m[(oslug[r.group(1)], int(r.group(2)), int(r.group(3)))] = re.sub(r'<[^>]+>', ' ', r.group(4))
    # BLB: "Book C:V<TAB>text", three header lines, books named as in books.json except two
    names = {b['n']: b['s'] for b in books}
    names.update({'Psalm': 'psalms', 'Song of Solomon': 'song-of-songs'})
    m = out['BLB'] = {}
    for line in open(f'{SRC}/blb/blb.txt', encoding='utf-8-sig').read().split('\n')[3:]:
        ref, _, t = line.partition('\t')
        r = re.match(r'(.+) (\d+):(\d+)$', ref)
        if r and t.strip():
            m[(names[r.group(1)], int(r.group(2)), int(r.group(3)))] = t
    return out


def build():
    sv = json.load(open(f'{D}/data/search-verses.json', encoding='utf-8'))
    books = json.load(open(f'{D}/data/books.json', encoding='utf-8'))
    tr = load(books)
    sys.path.insert(0, T)
    from kjv_modern import modern
    names = ['KJV', 'KJV (in modern words)', 'BSB', 'YLT', 'BLB']
    tr[names[1]] = tr['KJV']
    rows, found = [], {n: 0 for n in names}
    for bi, c, v, text in sv['v']:
        own = set(fold(text))
        key = (sv['b'][bi], c, v)
        row = []
        for n in names:
            t = tr[n].get(key)
            if t is not None:
                found[n] += 1
            if n == 'KJV':  # the whole verse, in order, so the site can match a phrase as the KJV words it
                row.append(' '.join(fold(t)) if t else '')
                continue
            ws = set(fold(t)) if t else set()
            if n == names[1]:  # stored as only the words it adds to the KJV's (the site puts the two together)
                ws = modern(ws) - ws
            row.append(' '.join(sorted(ws - own)))
        rows.append(row)
    json.dump({'t': names, 'v': rows}, open(f'{D}/data/search-alt.json', 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))
    return len(rows), found


if __name__ == '__main__':
    print('verses, matched per translation:', build())
