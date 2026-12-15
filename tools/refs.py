# Link Scripture references in note HTML to in-site routes (#book-chapter-verse)
import re
CANON = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings","1 Chronicles","2 Chronicles","Ezra","Nehemiah","Esther","Job","Psalms","Proverbs","Ecclesiastes","Song of Songs","Isaiah","Jeremiah","Lamentations","Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum","Habakkuk","Zephaniah","Haggai","Zechariah","Malachi","Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians","2 Corinthians","Galatians","Ephesians","Philippians","Colossians","1 Thessalonians","2 Thessalonians","1 Timothy","2 Timothy","Titus","Philemon","Hebrews","James","1 Peter","2 Peter","1 John","2 John","3 John","Jude","Revelation"]
def slug(name): return name.lower().replace(' ', '-')
ALIAS = {b: b for b in CANON}
ALIAS.update({"Psalm": "Psalms", "Song of Solomon": "Song of Songs", "Revelations": "Revelation", "Canticles": "Song of Songs"})
ONECH = {"Obadiah", "Philemon", "2 John", "3 John", "Jude"}
B = '|'.join(sorted(map(re.escape, ALIAS), key=len, reverse=True))
NBSP = r'(?:(?:[ \u00a0]|\n\s*)+)'
PAT = re.compile(r'(?P<full>(?:(?P<book>(?<![\w])(?:' + B + r'))' + NBSP + r')?(?<![A-Za-z\d])(?P<c>\d+):' + NBSP + r'?(?P<v>\d+)(?:[a-c])?(?:[-–](?P<e>\d+(?::\d+)?))?(?![\d:]))'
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
        gap_ok = last_end is not None and SEP.match(re.sub(r'\x00+', '', m_t[last_end:m.start()]))
        if m.group('full'):
            if m.group('book'): bk = ALIAS[m.group('book')]
            elif gap_ok and ctx_book: bk = ctx_book
            else:
                # bare c:v with no book: current book (none given: leave unlinked)
                if cur_book is None:
                    last_end = None; ctx_book = None; continue
                bk = cur_book
            ch, v = m.group('c'), m.group('v')
            ctx_book, ctx_ch = bk, ch
        elif m.group('onech'):
            bk = ALIAS[m.group('onech').strip()]; ch = '1'; v = m.group('ov'); ctx_book, ctx_ch = bk, ch
        elif m.group('chonly'):
            bk = ALIAS[m.group('chonly').strip()]; ch = m.group('cc'); v = None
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
