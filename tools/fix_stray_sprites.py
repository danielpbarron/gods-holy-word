"""Remove stray Hebrew-image scraps from Darwin's footnotes (docs/data).

The Hebrew extraction (hebfrag.py) sometimes made a fragment out of a lone
vowel point hanging below a Hebrew word into the next printed line. Those
scraps (tiny dot or curve images, ~6x5 px) were placed inline in the next
line's English text, often splitting a word ("A bat [img] h is"). The PDF
shows nothing there. This drops each scrap and rejoins the text the way
Darwin's PDF prints it (checked against the PDF's own text layer).
A second kind: a raised yod plus dot ("יו", ~8x10 px) cropped separately and
shown again beside a word that already contains it (e.g. Joshua 24:2 note).
Usage: python3 tools/fix_stray_sprites.py PDF_TEXT.txt [--write]
PDF_TEXT.txt: both PDFs' text (pdfium), line breaks and runs of space -> one space.
"""
import json, re, glob, sys, html
pdf = open(sys.argv[1]).read()
WRITE = '--write' in sys.argv
SPAN = re.compile(r'<span class="hx"[^>]*?width:([\d.]+)px;height:([\d.]+)px[^>]*></span>')
HEBNEXT = re.compile(r'\s*(<span class="h[xe]"|\(|\[)')

def plain(s):
    s = s.replace('<br>', ' ')
    s = re.sub(r'<span class="h[xe]".*?</span>', '\x00', s)
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s)

def is_stray(s, m):
    w, h = float(m.group(1)), float(m.group(2))
    if 7.5 <= w <= 9 and 9 <= h <= 10.5:
        return True   # a raised yod with a dot ("יו"), cropped again beside a word that already has it
    if h >= 9: return False
    before = s[:m.start()].rstrip(); after = s[m.end():]
    if not (before.endswith('</span>') or HEBNEXT.match(after)):
        return True                                   # alone inside English text
    if w >= 11: return False                          # row of vowel points under a word: leave
    if 9 <= w <= 10 and h <= 6.2 and before.endswith('</span>'): return False  # maqaf
    return True

# Checked by hand against the PDF where the 14-character context was too short
# or broken by the next scrap (e.g. "Th[x]is is me[x]ntioned").
JOIN = {('Th', 'is is me '), ('H', 'ere (as in Deu'), ('m', 'ore literally,'),
        (' (vêyt hâ`ar', 'âvâh) NKJV “Be'), (' (me', 'nuch '), (') is a wo', 'rd for “man” ('),
        (' ) KJV “a Beth', 'shemite” - see')}
log = []
def fix(s, where):
    while True:
        m = next((m for m in SPAN.finditer(s) if is_stray(s, m)), None)
        if not m: return s
        lt = s[:m.start()].rstrip(' '); rt = s[m.end():].lstrip(' ')
        L = plain(lt).split('\x00')[-1][-14:]; R = plain(rt).split('\x00')[0][:14]
        if not lt or not rt or lt.endswith('<br>') or rt.startswith('<br>'):
            sep, how = '', 'edge'
        elif (L, R) in JOIN:
            sep, how = '', 'join'
        elif len(L.strip()) >= 2 and len(R.strip()) >= 1 and (L + R) in pdf and (L + ' ' + R) not in pdf:
            sep, how = '', 'join'
        else:
            sep, how = ' ', ('space' if (L + ' ' + R) in pdf else 'space?')
        log.append((where, how, L, R))
        s = lt + sep + rt

def walk(o, where):
    if isinstance(o, str): return fix(o, where) if 'class="hx"' in o else o
    if isinstance(o, list): return [walk(v, where) for v in o]
    if isinstance(o, dict): return {k: walk(v, where) for k, v in o.items()}
    return o

for f in sorted(glob.glob('docs/data/*.json')):
    if 'search-' in f: continue
    d = json.load(open(f)); n0 = len(log)
    d2 = walk(d, f)
    if len(log) > n0 and WRITE:
        open(f, 'w').write(json.dumps(d2, ensure_ascii=False))
for w, how, L, R in log: print(how, w[10:], repr(L), '|', repr(R))
print(len(log), 'scraps', {k: sum(1 for x in log if x[1] == k) for k in ('edge', 'join', 'space', 'space?')})
