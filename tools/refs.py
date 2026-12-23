# Link Scripture references in note HTML to in-site routes (#book-chapter-verse).
# In long notes this can take a bare "11:7" for the wrong book: run note_refs.py afterwards, which reads the whole note.
import re
CANON = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings","1 Chronicles","2 Chronicles","Ezra","Nehemiah","Esther","Job","Psalms","Proverbs","Ecclesiastes","Song of Songs","Isaiah","Jeremiah","Lamentations","Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum","Habakkuk","Zephaniah","Haggai","Zechariah","Malachi","Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians","2 Corinthians","Galatians","Ephesians","Philippians","Colossians","1 Thessalonians","2 Thessalonians","1 Timothy","2 Timothy","Titus","Philemon","Hebrews","James","1 Peter","2 Peter","1 John","2 John","3 John","Jude","Revelation"]
def slug(name): return name.lower().replace(' ', '-')
ALIAS = {b: b for b in CANON}
ALIAS.update({"Psalm": "Psalms", "Song of Solomon": "Song of Songs", "Revelations": "Revelation", "Canticles": "Song of Songs"})
ONECH = {"Obadiah", "Philemon", "2 John", "3 John", "Jude"}
ABBR = {
 "Genesis": "Gen Gn Ge", "Exodus": "Ex Exo Exod", "Leviticus": "Lev Lv Le", "Numbers": "Num Nu Nm Nb",
 "Deuteronomy": "Deut Dt Deu", "Joshua": "Josh Jos Jsh", "Judges": "Judg Jdg Jg Jdgs", "Ruth": "Ru Rth",
 "1 Samuel": "1Sa 1Sam 1Sm", "2 Samuel": "2Sa 2Sam 2Sm", "1 Kings": "1Ki 1Kgs 1Kin", "2 Kings": "2Ki 2Kgs 2Kin",
 "1 Chronicles": "1Ch 1Chr 1Chron", "2 Chronicles": "2Ch 2Chr 2Chron", "Ezra": "Ezr", "Nehemiah": "Neh Ne",
 "Esther": "Est Esth", "Job": "Jb", "Psalms": "Ps Psa Pss Psm", "Proverbs": "Prov Prv Pro Pr",
 "Ecclesiastes": "Eccl Eccles Ecc Ec Qoh", "Song of Songs": "Song SoS Sg Cant", "Isaiah": "Isa Is", "Jeremiah": "Jer Jr",
 "Lamentations": "Lam", "Ezekiel": "Ezek Eze Ezk", "Daniel": "Dan Dn", "Hosea": "Hos", "Joel": "Jl",
 "Amos": "Amo", "Obadiah": "Obad", "Jonah": "Jon Jnh", "Micah": "Mic", "Nahum": "Nah", "Habakkuk": "Hab Hb",
 "Zephaniah": "Zeph Zep Zp", "Haggai": "Hag Hg", "Zechariah": "Zech Zec Zc", "Malachi": "Mal Ml",
 "Matthew": "Matt Mt Mat", "Mark": "Mk Mrk Mr", "Luke": "Lk Luk", "John": "Jn Jhn Joh", "Acts": "Act",
 "Romans": "Rom Rm", "1 Corinthians": "1Co 1Cor", "2 Corinthians": "2Co 2Cor", "Galatians": "Gal Ga",
 "Ephesians": "Eph Ephes", "Philippians": "Phil Php", "Colossians": "Col", "1 Thessalonians": "1Th 1Thess 1Thes",
 "2 Thessalonians": "2Th 2Thess 2Thes", "1 Timothy": "1Ti 1Tim", "2 Timothy": "2Ti 2Tim", "Titus": "Tit",
 "Philemon": "Phlm Philem Phm", "Hebrews": "Heb", "James": "Jas Jm", "1 Peter": "1Pe 1Pet 1Pt", "2 Peter": "2Pe 2Pet 2Pt",
 "1 John": "1Jn 1Jo 1Joh", "2 John": "2Jn 2Jo", "3 John": "3Jn 3Jo", "Jude": "Jud Jd", "Revelation": "Rev Rv",
}
ABB = {}
for full, ab in ABBR.items():
    for a in ab.split():
        ABB[a] = full
        if a[0].isdigit(): ABB[a[0] + ' ' + a[1:]] = full
UPPER = {k.upper(): v for k, v in list(ALIAS.items()) + list(ABB.items())}
def book_of(name):
    name = re.sub(r'\s+', ' ', name.replace('\u00a0', ' ')).rstrip('.')
    return ALIAS.get(name) or ABB.get(name) or UPPER[name]
def trie_re(words):
    """Regex alternation as a trie, so matching stays fast with hundreds of book names."""
    t = {}
    for w in words:
        d = t
        for ch in w: d = d.setdefault(ch, {})
        d[''] = True
    def build(d):
        end = '' in d
        alts = [(r'[ \u00a0\t\n\r]+' if ch == ' ' else re.escape(ch)) + build(sub) for ch, sub in sorted(d.items()) if ch != '']
        if not alts: return ''
        body = alts[0] if len(alts) == 1 else '(?:' + '|'.join(alts) + ')'
        return '(?:' + body + ')?' if end else body
    return build(t)
_names = set(ALIAS) | set(ABB) | {k.upper() for k in ALIAS} | {k.upper() for k in ABB}
_abbr = set(ABB) | {k.upper() for k in ABB}
BA = '(?:' + trie_re(_names) + ')' + '\\.?'
B = '|'.join(sorted(map(re.escape, ALIAS), key=len, reverse=True)).replace('\\ ', r'[ \u00a0\t\n\r]+')
NBSP = r'(?:[ \u00a0\n\t\r]+)'
PAT = re.compile(r'(?P<full>(?:(?P<book>(?<![\w])(?:' + BA + r'))' + NBSP + r')?(?<![A-Za-z\d])(?P<c>\d+):' + NBSP + r'?(?P<v>\d+)(?:[a-c])?(?:[-–](?P<e>\d+(?::\d+)?))?(?![\d:]))'
                 r'|(?P<onech>(?<![\w])(?:Obadiah|Philemon|2 John|3 John|Jude)' + NBSP + r')(?P<ov>\d+)(?![\d:])'
                 r'|(?P<chonly>(?<![\w])(?:' + B + r')' + NBSP + r')(?P<cc>\d+)(?![\d:])'
                 r'|(?<![\w.:\-–/])(?P<n>\d+)(?:[-–](?P<ne>\d+))?(?![\w:])')
SEP = re.compile(r'^(?:[\s,;&\x00]|and\b|also\b|\((?:[^()]{0,40})\)|\(|\))*$')
import json as _j, os as _o
VALID = None
if _o.path.exists('/tmp/site/data/books.json'):
    VALID = {(b['s'], c) for b in _j.load(open('/tmp/site/data/books.json')) for c in range(1, b['c'] + 1)}

def mask(t):
    out = list(t)
    for m in re.finditer(r'<[^>]+>', t):
        for i in range(m.start(), m.end()): out[i] = '\x00'
    return ''.join(out)

def link(t, cur_book, cur_ch):
    """t is html; returns html with refs linked"""
    if '<a ' in t: pass
    m_t = mask(t); res = []; pos = 0
    ctx_book = None; ctx_ch = None; last_end = None
    for m in PAT.finditer(m_t):
        gap_ok = last_end is not None and SEP.match(re.sub(r'&(?:amp|nbsp|#160);', ' ', re.sub(r'\x00+', '', m_t[last_end:m.start()])))
        if m.group('full'):
            if m.group('book'): bk = book_of(m.group('book'))
            elif gap_ok and ctx_book: bk = ctx_book
            else:
                # bare c:v with no book: current book (none given: leave unlinked)
                if cur_book is None:
                    last_end = None; ctx_book = None; continue
                bk = cur_book
            ch, v = m.group('c'), m.group('v')
            ctx_book, ctx_ch = bk, ch
        elif m.group('onech'):
            bk = book_of(m.group('onech').strip()); ch = '1'; v = m.group('ov'); ctx_book, ctx_ch = bk, ch
        elif m.group('chonly'):
            bk = book_of(m.group('chonly').strip()); ch = m.group('cc'); v = None
            if bk in ONECH: ch, v = '1', m.group('cc')
            ctx_book, ctx_ch = bk, None
            if not ctx_ch: ctx_book = bk
        else:
            if not (gap_ok and ctx_book and ctx_ch):
                last_end = None if not gap_ok else last_end
                continue
            bk, ch, v = ctx_book, ctx_ch, m.group('n')
        if VALID is not None and (slug(bk), int(ch)) not in VALID:
            continue
        res.append(t[pos:m.start()])
        href = f'#{slug(bk)}-{ch}' + (f'-{v}' if v else '')
        res.append(f'<a class="ref" href="{href}">{t[m.start():m.end()]}</a>')
        pos = m.end(); last_end = m.end()
    res.append(t[pos:])
    return ''.join(res)

if __name__ == '__main__':
    for s in ['See also Genesis 1:26; 3:5, 22; 11:5-9; Exodus 15:11 and Psalm 90:2. Also 1 Thessalonians 5:23)', 'Psalm 51:10(H12); 89:12(H13), 47(H48); 102:18(H19)', 'Jude 9 and Ruth 4:18-19', 'see verse 5 and 1 Chronicles 1', '(Romans 9: 11-23; Ephesians 1:3-5']:
        print(link(s, 'Genesis', 1))
