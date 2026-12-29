"""Check, and with --write set, where the Scripture references in the footnotes link.

    python3 tools/note_refs.py [docs/data] [book ...]            list what would change
    python3 tools/note_refs.py --write [docs/data] [book ...]    change it

Only <a class="ref"> tags are added, moved to another address or taken off; the words of a note never change.
Run it after refs.py has linked new or rebuilt notes, and read the list before writing: a note can always
mean something the rules below don't foresee, and then it goes in FIX, DROP, HERE or THERE.

refs.py reads a bare "11:7" as the book the note is in as soon as anything longer than a few words stands between
it and the reference before it. This reads the whole note instead:
- In Darwin's books a bare "11:7" goes on with the last book named, whatever quotes, Greek or bracketed remarks
  stand between; a book named only inside brackets is forgotten when they close. If that book has no such verse,
  the last one named that does is taken, and if none does the reference is left as it is.
- In Claude's books a bare "11:7" is the book the note is in ("see 2:4"), unless it only continues a list:
  'TT Romans 4:6 ("..."), 4:9'.
- "verse 14" is the chapter the note is in for Claude's books, and for Darwin's the chapter last named, except HERE.
- "[Hebrew 69:13]" after a reference is the same verse in the Hebrew numbering, so it links to the English number.
Numbers of the LXX, and books outside the Bible, are not linked.
"""
import collections, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refs

# Book names as misprinted in the notes. The printed words stay; only the link needs to know the book.
MISPRINT = {
    '1 Chronciles': '1 Chronicles', '2 Chronciles': '2 Chronicles', '1 Chroncles': '1 Chronicles', '1 Chronicle': '1 Chronicles',
    '2 Chronicle': '2 Chronicles', 'Levitucus': 'Leviticus', 'Lamentation': 'Lamentations', 'Lamatations': 'Lamentations',
    'Number': 'Numbers', 'Numberbs': 'Numbers', 'Dueteronomy': 'Deuteronomy', 'Eccesiastes': 'Ecclesiastes', 'Ezeliel': 'Ezekiel',
    'Exekiel': 'Ezekiel', 'Zachariah': 'Zechariah', 'Exodos': 'Exodus', 'Geneis': 'Genesis', 'Jerermiah': 'Jeremiah',
    'Zepheniah': 'Zephaniah', 'Colossian': 'Colossians', 'Proverb': 'Proverbs', 'Naham': 'Nahum', 'Judge': 'Judges',
    'I Kings': '1 Kings', 'II Kings': '2 Kings', 'I Samuel': '1 Samuel', 'II Samuel': '2 Samuel', '1 King': '1 Kings', '2 King': '2 Kings',
    'I Chronicles': '1 Chronicles', 'II Chronicles': '2 Chronicles', '1Kings': '1 Kings', '2Kings': '2 Kings', '1Chronicles': '1 Chronicles',
    '2 Samuekl': '2 Samuel', 'Nehmiah': 'Nehemiah', 'Johsua': 'Joshua', 'Mattthew': 'Matthew', 'Galations': 'Galatians',
    '1 Thessonlians': '1 Thessalonians', '2 Thesslonians': '2 Thessalonians', 'Song of Soloman': 'Song of Songs',
}
# (book, chapter, note): {where the rules would link: where it belongs, or None for no link}
S1 = lambda *vs: {f'judges-{v}': f'1-samuel-{v}' for v in vs}
FIX = {
    ('exodus', 22, 465): {'exodus-22-1': None},                            # "verse 1 ... in the Hebrew"
    ('leviticus', 5, 89): {'numbers-30-7': 'numbers-30-6', 'numbers-30-9': 'numbers-30-8'},
    ('leviticus', 1, 9): {'psalms-89-4': 'psalms-106-4'},                  # "106; 4", the chapter and then its verse
    ('deuteronomy', 4, 94): {'ezekiel-8-10': 'ezekiel-10'},                # a chapter in a list of verses
    ('deuteronomy', 10, 186): {'psalms-81-6': None},                       # LXX number
    ('deuteronomy', 24, 341): {'ezekiel-24-16': 'deuteronomy-24-16'},
    ('joshua', 3, 19): {'psalms-41-3': None},                              # LXX number
    # "1 [Greek]Samuel 5:8, 11; ...": the Greek word stands inside the book's name
    ('joshua', 13, 169): S1('5-8', '5-11', '6-4', '6-12', '6-16', '6-18', '7-7', '29-2', '29-6'),
    ('judges', 8, 179): {'jeremiah-18-15': '1-kings-18-15'},               # "in Kings 18:15"
    ('matthew', 3, 65): {'acts-7-19': 'hebrews-7-19', 'acts-10-25': 'hebrews-10-25'},  # printed without "Hebrews"
    ('matthew', 6, 214): {'psalms-39-9': 'psalms-52-9'},                   # "52 (verse 9 ...)"
    ('matthew', 15, 493): {'galatians-6-11': '1-timothy-6-11', 'galatians-6-20': '1-timothy-6-20'},  # "Timothy 6:11"
    ('matthew', 27, 884): {'matthew-24-10': None},
    ('luke', 1, 23): {'1-kings-2-11': '2-kings-2-11'},                     # "1 Kings 17:1-2 Kings 2:11"
    ('john', 2, 72): {'romans-3-3': '1-corinthians-3-3'},
    ('john', 7, 220): {'proverbs-23-26': '1-samuel-23-26', 'proverbs-24-1': '1-samuel-24-1', 'proverbs-26-21': '1-samuel-26-21'},
    ('acts', 8, 278): {'isaiah-9-6': 'zechariah-9-6'},
    ('acts', 13, 399): {'acts-1-20': 'john-1-20'},
    ('acts', 13, 382): {'john-3-10': '1-john-3-10'},
    ('romans', 3, 54): {'psalms-13-1': 'psalms-14-1', 'psalms-13-3': 'psalms-14-3', 'psalms-52-1': 'psalms-53-1', 'psalms-52-4': 'psalms-53-3'},  # LXX numbers
    ('romans', 11, 168): {'psalms-68-24': 'psalms-69-23'},
    ('romans', 15, 218): {'matthew-18-49': 'psalms-18-49'},
    ('jeremiah', 33, 318): {'genesis-31-35': 'jeremiah-31-35'}, ('ezekiel', 9, 104): {'numbers-11-13': 'ezekiel-11-13'},
    ('ezekiel', 10, 106): {'ezekiel-1-22': 'ezekiel-1-22~fn'},             # "see the footnote at 1:22"
    ('hebrews', 1, 8): {'hebrews-7-26': None}, ('hebrews', 2, 71): {'hebrews-8-6': None},   # Wisdom of Solomon; LXX number
    ('hebrews', 1, 25): {'psalms-96-7': None}, ('hebrews', 1, 27): {'psalms-103-4': None}, ('hebrews', 10, 306): {'psalms-39-7': None},
}
# Links that are on something that isn't a reference (a count, a number in a list), or in no book of the Bible.
# "joshua-11-3 3" is only the link on the word "3".
DROP = {
    ('genesis', 31, 894): ['joshua-11-3 3', 'nehemiah-3-4 4'], ('numbers', 1, 34): ['numbers-26-601', 'numbers-26-730'],
    ('deuteronomy', 25, 356): ['1-kings-6-480'], ('1-kings', 13, 198): ['2-kings-21-2'],
    ('joshua', 13, 169): ['judges-16-1'], ('matthew', 18, 561): ['matthew-6-3'], ('john', 2, 72): ['romans-13-1'],
    ('john', 10, 365): ['john-4-36', 'john-10-1'], ('acts', 5, 153): ['acts-28-1'], ('acts', 13, 365): ['jonah-3-2'],
    ('ezra', 1, 13): ['ezra-2-13'], ('ezra', 10, 244): ['ezra-9-36'], ('daniel', 11, 239): ['daniel-1-20'],
    ('daniel', 11, 241): ['daniel-1-54'], ('1-corinthians', 7, 142): ['1-corinthians-1-15'], ('hebrews', 3, 109): ['hebrews-9-2'],
}
# Links right on the words but wrong in the address, which the rules can't work out
MOVE = {
    ('genesis', 14, 501): {'2-kings-6-10': '2-kings-16-10'}, ('exodus', 4, 59): {'exodus-27-43': '1-samuel-14-27'},   # "14:27:43"
    ('exodus', 20, 414): {'exodus-18-33': '2-samuel-18-33'}, ('acts', 13, 399): {'acts-3-28': 'john-3-28'},
    ('exodus', 20, 411): {'2-timothy-4-91': 'psalms-91', '2-timothy-4-121': 'psalms-121'},
    ('exodus', 31, 695): {'leviticus-26-8': 'leviticus-25-8'}, ('exodus', 33, 735): {'leviticus-16-12': 'hebrews-13-12'},
    ('hebrews', 13, 504): {'leviticus-16-12': 'hebrews-13-12'}, ('joshua', 15, 215): {'nehemiah-11-0': 'nehemiah-11-30', 'nehemiah-11-3': 'nehemiah-11-30'},
    ('deuteronomy', 3, 63): {'1-chronicles-4-9': '1-chronicles-4-19', '1-chronicles-4-1': '1-chronicles-4-19'},
    ('matthew', 26, 820): {'matthew-14-31': 'john-14-31'}, ('luke', 12, 566): {'john-13-27': 'john-14-27'},
}
# Notes in Darwin's books whose "verse N" is the chapter the note is in, though another passage was named before it
HERE = {
    ('genesis', 14, 470), ('genesis', 18, 588), ('genesis', 18, 597), ('genesis', 36, 983), ('genesis', 36, 984), ('genesis', 36, 985),
    ('genesis', 36, 993), ('genesis', 48, 1313), ('exodus', 15, 287), ('exodus', 25, 566), ('exodus', 32, 704), ('exodus', 38, 832),
    ('leviticus', 7, 128), ('leviticus', 11, 243), ('leviticus', 13, 285), ('leviticus', 16, 352), ('leviticus', 18, 384),
    ('leviticus', 23, 560), ('judges', 15, 276), ('1-samuel', 6, 65), ('1-samuel', 6, 72), ('1-samuel', 21, 274), ('2-kings', 15, 120),
    ('mark', 1, 4), ('luke', 12, 534), ('john', 1, 64), ('john', 3, 95), ('john', 5, 170), ('john', 12, 430),
}
# Notes in Claude's books whose "verse N" is another chapter: {(book, chapter, note): {verse: address}}
THERE = {
    ('2-chronicles', 26, 235): {v: f'2-kings-15-{v}' for v in (13, 30, 32, 34)}, ('jeremiah', 52, 487): {22: '2-kings-25-22'},
    ('zechariah', 6, 56): {12: 'genesis-31-12'}, ('malachi', 3, 28): {2: 'mark-1-2'}, ('hebrews', 9, 268): {10: 'numbers-17-10'},
}

NAMES = dict(refs.UPPER); NAMES.update({k.upper(): v for k, v in MISPRINT.items()})
SHORT = {k for k in NAMES if len(k.replace(' ', '')) <= 3 and not k[0].isdigit()}
WS = r'[ \x00\u00a0\n\t\r]'
def _alt():
    names = set()
    for k in list(refs.ALIAS) + list(refs.ABB) + list(MISPRINT): names |= {k} if k.upper() in ('IS', 'AM') else {k, k.upper()}
    return '|'.join(re.escape(n).replace('\\ ', WS + '+') for n in sorted(names, key=len, reverse=True))
TOKEN = re.compile(
    r'(?:(?<![A-Za-z\d])(?P<book>' + _alt() + r')(?![A-Za-z])\.?' + WS + r'*(?P<par>\()?' + WS + r'*(?=\d))?'
    r'(?:(?<![A-Za-z\d:.,])|(?<=\D[,.])|(?<=[A-Za-z])(?=\d+:))(?P<a>\d+)(?::' + WS + r'?(?P<v>\d+))?(?:[a-c](?![a-z]))?'
    r'(?:[-–—]\d+(?::\d+)?)?(?![\d:]*\d)(?!,\d{3})')
# A book named in the text before a bare "4:8": "only found in the book of Revelation in 4:8"
NAMED = re.compile(r'\b((?:[12] ?)?(?:Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Judges|Kings|Chronicles|Psalms?|Proverbs|Ecclesiastes|'
                   r'Lamentations|Isaiah|Jeremiah|Ezekiel|Acts|Romans|Corinthians|Hebrews|Revelation))\b')
GOES_ON = re.compile(r'^(?:[\s,;&/?]|and\b|also\b|note\b|see\b|compare\b|e\.g\.|f\b|[a-c]\b)*$')
LIST = re.compile(r'^[\s,;&]*(?:and footnotes?|and|with)?[\s,;]*$')
AFTER_VERSE = re.compile(r'[\x00 ]*(?:$|[,;.)&/(\[\]“"?–—-]|and\b|or\b|f\b|NKJV|KJV|NAS|H\d)')
# Psalms whose title is counted as verse 1 (or 1 and 2) in the Hebrew
TITLED = dict.fromkeys([*range(3, 10), 12, *range(18, 23), 30, 31, 34, 36, *range(38, 43), *range(44, 50), 53, *range(55, 60), *range(61, 66),
                        *range(67, 71), 75, 76, 77, 80, 81, 83, 84, 85, 88, 89, 92, 102, 108, 140, 142], 1)
TITLED.update({51: 2, 52: 2, 54: 2, 60: 2})
REF = re.compile(r'<a class="ref" href="#([^"]+)">(.*?)</a>', re.S)

class Site:
    def __init__(self, folder):
        self.folder = folder
        books = json.load(open(f'{folder}/books.json', encoding='utf-8'))
        self.darwin = {b['s']: bool(b.get('d')) for b in books}
        self.data = {b['s']: json.load(open(f"{folder}/{b['s']}.json", encoding='utf-8')) for b in books}
        self.last, self.english = {}, {}   # last verse of a chapter; Hebrew number -> English number
        for s, d in self.data.items():
            for ch in d['chapters']:
                text = ' '.join(p if isinstance(p, str) else p.get('h') or ' '.join(p.get('l', [])) for p in ch['paras'])
                cur, top, at = 0, 0, {}
                for m in re.finditer(r'id="v(\d+)"|\[(\d+),H[\d:]+\]|data-n="(\d+)"', text):
                    if m.group(3): at.setdefault(int(m.group(3)), cur)
                    else: cur = int(m.group(1) or m.group(2)); top = max(top, cur)
                self.last[s, ch['n']] = top
                for n, h in ch['notes']:
                    m = re.match(r'In the Hebrew manuscripts this is (\d+):(\d+)\.', h)
                    if m: self.english[s, int(m.group(1)), int(m.group(2))] = (ch['n'], at.get(n, 0))
    def has(self, book, ch, v=None):
        return (book, ch) in self.last and (v is None or 1 <= v <= self.last[book, ch])
    def from_hebrew(self, book, ch, v):
        if book == 'psalms' and v: return ch, max(1, v - TITLED.get(ch, 0))
        return self.english.get((book, ch, v), (ch, v))

def unlink(h):
    """The note without its reference links, and where they were: [(start, end, address)]"""
    out, pos, links = '', 0, []
    for m in REF.finditer(h):
        out += h[pos:m.start()]; start = len(out); out += m.group(2); links.append((start, len(out), m.group(1))); pos = m.end()
    return out + h[pos:], links
def masked(t):
    """Same length as t, tags and other links blanked, so places in it are places in t"""
    blank = lambda m: '\x00' * len(m.group())
    t = re.sub(r'<a .*?</a>|<[^>]+>', blank, t, flags=re.S)
    t = re.sub(r'&(?:nbsp|#160);', lambda m: ' ' * len(m.group()), t)
    return re.sub(r'&amp;', '&    ', t)
def words(s): return re.sub(r'\s+', ' ', html.unescape(s.replace('\x00', ''))).strip()
def outside(s):
    """s without what stands in brackets or quotes"""
    was = None
    while was != s: was, s = s, re.sub(r'\([^()\[\]]*\)|\[[^()\[\]]*\]|“[^“”]*”|"[^"]*"', ' ', s)
    return s

Ref = collections.namedtuple('Ref', 'start end book ch v')
def find(site, t, key):
    """Every reference in a note's (unlinked) html"""
    cur, cur_ch, n = key; darwin = site.darwin[cur]; m1 = masked(t); found = []
    book = ch = whole = None; hebrew = False; last = 0; opened = []; named = []; verse_in = None
    for m in TOKEN.finditer(m1):
        start, end = m.start(), m.end(); a = int(m.group('a')); v = int(m.group('v')) if m.group('v') else None
        before = words(m1[max(0, m.start('a') - 25):m.start('a')]); gap = words(m1[last:start])
        for q in m1[last:start]:
            if q in '([': opened.append((book, ch, hebrew, last))
            elif q in ')]' and opened:
                o = opened.pop()
                if o[0] or not darwin and found: book, ch, hebrew = o[:3]; gap = words(m1[o[3]:start])
        if m1[max(0, start - 1):start] == 'H': last = end; continue
        in_hebrew = v is not None and not m.group('book') and re.search(r'(?:\bin|[(\[,]) ?(?:the )?(?:Hebrew|Aramaic)(?: text)?,?$', before)
        if in_hebrew and not re.match(r'^[\s,;]*(?:\(\d*x\))?[\s,;]*[(\[,]\s*(?:in )?(?:the )?(?:Hebrew|Aramaic)', words(m1[last:start])): in_hebrew = None
        if m.group('book'):
            if m.group('book').upper() in SHORT and v is None: continue
            if v is None and m.group('par'): continue
            b = refs.slug(NAMES[words(m.group('book')).upper()])
            if v is None and site.has(b, 1) and not site.has(b, 2): a, v = 1, a
            tail = re.match(r'\x00*:\s*(\d+)', m1[end:end + 12]) if v is None else None   # "Isaiah 40</em>:1"
            named.append(b); book, ch, hebrew, verse_in = b, a, False, None
            whole = a   # "Psalm 82 ... (verse 1)", while in "Acts 10 & 11" the 11 is no verse
            if v is None and not tail: ch = None
            if m.group('par'): start = m.start('a')
            found.append(Ref(start, end, b, a, int(tail.group(1)) if tail else v)); last = end; continue
        if v is not None:
            if re.search(r'\b(?:LXX|Esdras|Maccabees|BDB|RT|p\.)$', before): last = end; continue
            if in_hebrew:
                p = found[-1] if found and (book, a, v) not in site.english else None
                if p and p.v and re.fullmatch(r'[\s(\[,]*(?:in )?(?:the )?(?:Hebrew|Aramaic)(?: text)?[ ,]*', words(m1[p.end:start])):
                    found.append(Ref(start, end, p.book, p.ch, p.v)); last = end; hebrew = True; ch = a; continue
                book, hebrew = book or cur, True
            elif before.endswith('Hebrew') and darwin: book, hebrew = 'hebrews', False    # "Hebrew 13:4", the book
            elif darwin:
                name = NAMED.findall(re.sub(r'\(.*?\)|\[.*?\]', '', gap))
                if name and name[-1].upper() in NAMES: book = refs.slug(NAMES[name[-1].upper()])
            elif not (book and LIST.match(outside(gap))):
                name = re.search(r'\b(Revelation) \($', gap + ' (') if before.endswith('(') else None
                if name: book = 'revelation'
                elif site.has(cur, a, v) or 'LXX' in gap: book = None
            if book and not in_hebrew and not hebrew and not site.has(book, a, v):
                book = next((b for b in [o[0] for o in reversed(opened) if o[0]] + named[::-1] + [cur] if site.has(b, a, v)), book)
            b, ch, verse_in = book or cur, a, None
        elif re.search(r'(?:^|[^A-Za-z])(?:verses?|vss?\.?|vv\.?)$', before, re.I):
            if re.search(r'Hebrew,? (?:text goes up to )?(?:verses?|vs\.?)$', words(m1[max(0, start - 60):start])): last = end; continue
            here = not darwin or key in HERE or not (book and (ch or whole))
            verse_in = (cur, cur_ch) if here else (book, ch or whole)
            if not darwin: book = None
            if a in THERE.get(key, {}): found.append(Ref(start, end, *re.fullmatch(r'(.+)-(\d+)-(\d+)', THERE[key][a]).groups()))
            else: found.append(Ref(start, end, *verse_in, a))
            last = end; continue
        else:
            if ch is None and not verse_in or not found: continue
            if not GOES_ON.match(outside(gap)) or not AFTER_VERSE.match(m1[end:end + 12]): continue
            if a in THERE.get(key, {}): found.append(Ref(start, end, *re.fullmatch(r'(.+)-(\d+)-(\d+)', THERE[key][a]).groups())); last = end; continue
            b, c = verse_in or (book or cur, ch)
            if hebrew and not verse_in: c, a = site.from_hebrew(b, c, a)
            found.append(Ref(start, end, b, c, a)); last = end; continue
        c = a
        if hebrew: c, v = site.from_hebrew(b, a, v)
        found.append(Ref(start, end, b, c, v)); last = end
    return found

def relink(site, h, key):
    """The note's html with its links set, and what changed: [(words, old address, new address)]"""
    t, old = unlink(h); links, changes, taken = [], [], set()
    for r in find(site, t, key):
        if r.v and not site.has(r.book, int(r.ch), int(r.v)):   # "Malachi 3:24", the Hebrew number of 4:6
            c, v = site.from_hebrew(r.book, int(r.ch), int(r.v))
            if site.has(r.book, c, v): r = r._replace(ch=c, v=v)
        to = f'{r.book}-{r.ch}' + (f'-{r.v}' if r.v else ''); fix = FIX.get(key, {})
        if to in fix:
            to = fix[to]
            if to: r = r._replace(book='', ch=0)
        elif not site.has(r.book, int(r.ch), r.v and int(r.v)): to = None
        over = [o for o in old if o[0] < r.end and r.start < o[1]]
        if over and over[0][2] == to: continue
        text = t[r.start:r.end]
        if to is None: continue
        start = r.start
        if '<' in re.sub(r'<(\w+)[^>]*>[^<]*</\1>|<br>', '', text):   # a tag opens or closes inside: link what follows it
            start += text.rindex('>') + 1; text = t[start:r.end]
        taken |= set(over); links.append((start, r.end, to)); changes.append((start, text, ', '.join(o[2] for o in over), to))
    for o in old:
        if o in taken: continue
        to = MOVE.get(key, {}).get(o[2], o[2])
        if {o[2], f'{o[2]} {t[o[0]:o[1]]}'} & set(DROP.get(key, [])): to = None
        if to != o[2]: changes.append((o[0], t[o[0]:o[1]], o[2], to))
        if to: links.append((o[0], o[1], to))
    out, pos = '', 0
    for a, b, to in sorted(links):
        assert a >= pos, (key, t[a:b])
        out += t[pos:a] + f'<a class="ref" href="#{to}">{t[a:b]}</a>'; pos = b
    return out + t[pos:], sorted(changes), t

def main():
    args = [a for a in sys.argv[1:] if a != '--write']
    folder = args.pop(0) if args and os.path.isdir(args[0]) else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'data')
    site = Site(folder); count = collections.Counter()
    for s, d in site.data.items():
        if args and s not in args: continue
        touched = False
        for ch in d['chapters']:
            for i, (n, h) in enumerate(ch['notes']):
                if n >= 700000: continue
                new, changes, t = relink(site, h, (s, ch['n'], n))
                assert unlink(new)[0] == unlink(h)[0], (s, ch['n'], n)
                m = masked(t)
                for at, text, was, to in changes:
                    count['moved' if was and to else 'added' if to else 'taken off'] += 1
                    print(f"{s} {ch['n']} n{n}\t{words(m[max(0, at - 70):at])}«{words(re.sub('<[^>]+>', '', text))}»{words(m[at + len(text):at + len(text) + 20])}\t{was or '-'} -> {to or '-'}")
                if new != h: ch['notes'][i][1] = new; touched = True
        if touched and '--write' in sys.argv:
            json.dump(d, open(f'{folder}/{s}.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print(dict(count), file=sys.stderr)

if __name__ == '__main__': main()
