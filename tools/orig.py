# The Hebrew, Aramaic and Greek beside the English (docs/orig.js, the א or α button above a chapter): keeps docs/data/orig/ in step
# with the text in docs/data/. Run by cachebust.py. A verse whose English was changed keeps the matches of the words that stayed, and
# its new words are left without one until somebody matches them. python3 tools/orig.py says what it did; --check changes nothing.
#
# docs/data/orig/<book>/<chapter>.json: {l: language (he, arc, both, el), g: [descriptions of word forms], v: [verse]}
#   verse: v its number (0 = a psalm's title), o the words of the original, e one entry for each English word, h a check on the English
#          words, n which words the footnotes are about, m how many footnote markers the verse has, a: 1 if it is in Aramaic
#   o:     [how it is read, what stands after it, text, key, number in g, text, key, number, ...]: a Hebrew word has up to a few parts
#          (prefix, word, suffix), a Greek word one. Parts are counted through the verse, from 0. Keys: H or G and Strong's number, or p...
#          for a prefix or suffix.
#   e:     x = this English word is part x; -1-x = it has no word of its own and goes with part x; [1 or 0, x, y] = the same with several
#          parts; null = nothing in the original
#   n:     [which footnote marker of the verse, counted from 0, part, part, ...]
# docs/data/orig/words/<h or g><number / 40, rounded down>.json and x.json (prefixes and suffixes), by key: {w the word, t how it is
#   read, d and c how Darwin's books and Claude's books translate it: [total, [English, times, places], ...], f the footnotes on it:
#   [how many, places]}. Places: "0 1:1,3;2:4|1 3:4" = book number, chapter, verses.
#
# Both were made on Dec 24, 2026 (Daniel's site change 13) by the scripts in the project files, website-changes/item-13/, from the
# Westminster Leningrad text with the word information of the Open Scriptures Hebrew Bible (CC BY 4.0: the credit line under the
# chapter must stay) and the Robinson-Pierpont Greek text of 2018. The matching of the words is Claude's, not Darwin Fish's; the page
# says so. Run those scripts again only to make everything anew: the corrections made by eye are in their fix/ folder.
import binascii, difflib, glob, html, json, os, re, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
D = f'{ROOT}/docs/data'
WORD = re.compile(r"\d+(?:,\d{3})*(?:st|nd|rd|th)?\b|[A-Za-zÀ-ɏ]+(?:['’][A-Za-z]+)*(?:-[A-Za-zÀ-ɏ]+)*")      # the same in docs/orig.js


def english(book, slug):
    """{(chapter, verse): its English words}, without the footnote markers; a psalm's title is verse 0"""
    out = {}
    for c in book['chapters']:
        v = 0
        for p in c['paras']:
            if p['t'] == 'h' and (v or slug != 'psalms' or c['n'] == 119 or re.fullmatch(r'(?:Book|Libro) \w+', p['h'])):
                continue      # a heading, not a verse
            for h in (p['l'] if p['t'] == 'poem' else [p['h']]):
                h = re.sub(r'<sup class="fn[^"]*">.*?</sup>', '\x00', h)      # also the lettered markers of a translation (class "fn tn")
                h = re.sub(r'(?<=[A-Za-z])\x00+(?=[A-Za-z])', ' ', h).replace('\x00', '')
                for part in re.split(r'(<span class="v" id="v\d+">.*?</span>)', h):
                    m = re.match(r'<span class="v" id="v(\d+)">', part)
                    if m:
                        v = int(m[1])
                    else:
                        out.setdefault((c['n'], v), []).append(re.sub(r'<[^>]+>', '', part))
                out.setdefault((c['n'], v), []).append(' ')
    words = {k: WORD.findall(re.sub(r'\s+', ' ', html.unescape(''.join(x)))) for k, x in out.items()}
    return {k: w for k, w in words.items() if w}


def crc(words):
    return format(binascii.crc32(' '.join(words).encode()), 'x')


def before(slug, n=12):
    """The book's text as it was at the last commits that changed it, newest first"""
    f = f'docs/data/{slug}.json'
    git = lambda *a: subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True).stdout
    for c in ['HEAD', *git('log', f'-{n}', '--format=%H', '--', f).split()]:
        t = git('show', f'{c}:{f}')
        if t:
            yield english(json.loads(t), slug)


def carry(old, new, e):
    """The matches of a verse's old words, for its new words"""
    out = [None] * len(new)
    for op, a, b, c, d in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if op == 'equal' or op == 'replace' and b - a == d - c:
            out[c:d] = e[a:b]
    return out


def apply_all(write=True):
    changed, lost = [], []
    for slug in sorted(os.path.basename(p) for p in glob.glob(f'{D}/orig/*') if os.path.basename(p) != 'words'):
        now = english(json.load(open(f'{D}/{slug}.json', encoding='utf-8')), slug)
        olds, seen = None, set()
        for f in sorted(glob.glob(f'{D}/orig/{slug}/*.json')):
            d, c, dirty = json.load(open(f, encoding='utf-8')), int(os.path.basename(f)[:-5]), False
            for v in d['v']:
                k = (c, v['v'])
                seen.add(k)
                if k not in now:
                    lost.append(f'{slug} {c}:{v["v"]} is no longer in the text')
                    continue
                if v['h'] == crc(now[k]):
                    continue
                if olds is None:
                    olds = list(before(slug))
                old = next((t[k] for t in olds if k in t and crc(t[k]) == v['h']), None)
                if old is None or len(old) != len(v['e']):
                    lost.append(f'{slug} {c}:{v["v"]}: its former words were not found')
                    v['e'] = [None] * len(now[k])
                else:
                    v['e'] = carry(old, now[k], v['e'])
                v['h'], dirty = crc(now[k]), True
                changed.append(f'{slug} {c}:{v["v"]}')
            if dirty and write:
                open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
        lost += [f'{slug} {c}:{v} is new and has no original beside it' for c, v in sorted(set(now) - seen)]
    out = 'in step' if not changed else f'{len(changed)} verses with changed words: ' + ', '.join(changed[:20]) + (' ...' if len(changed) > 20 else '')
    return out + ('; TO MATCH AGAIN: ' + '; '.join(lost[:20]) if lost else '')


if __name__ == '__main__':
    print(apply_all('--check' not in sys.argv))
