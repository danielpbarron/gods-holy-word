"""Mark a verse in one of Claude's books as Darwin Fish's own translation.

Darwin goes over verses of Claude's books and edits or approves them; each one counts as his translation, and he asked that
its number look different (January 1, 2027). His wording goes into docs/data/<book>.json first; then

    python3 tools/his_verse.py "1 Timothy 2:5"

adds the verse to the book's "his" list, gives it the footnote that says so, and says it in the book's introduction. From
"his" come, on the English pages, the number in a box and the label (tools/pages.py), the dot in the search and the files for LLMs.
Then the steps under "Publishing" in README.md. Running it again changes nothing.

    python3 tools/his_verse.py --off "Jeremiah 42:20"

takes the mark off again. Mark a verse only when Darwin approved all of it: Jeremiah 42:20 was marked as his from December 25,
2026 until January 1, 2027, when he said that he hadn't approved the whole verse.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from heb_shift import VERSE_OR_MARK, pieces

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'data'))
SAYS = ("This verse is Darwin Fish's translation. ",)
SAYS_ES = ('Este versículo es la traducción de Darwin Fish. ', 'Este versículo es traducción de Darwin Fish. ')


def listed(xs, last='and'):
    """'a', 'a and b', 'a, b and c'"""
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + f' {last} ' + xs[-1]


def add_note(ch, verse, k, words):
    """A marker at the end of the verse, after those it has, and the note in its place in the chapter's list."""
    v, place, last = 0, None, None      # place: (what holds the verse's last words, its key, where they end); last: the note before
    for box, key in pieces(ch):
        cuts = [(m.start(), int(m.group(1))) for m in VERSE_OR_MARK.finditer(box[key]) if m.group(1)]
        starts = [(0, v)] + cuts
        for (a, n), b in zip(starts, [c[0] for c in cuts] + [len(box[key])]):
            t = box[key][a:b]
            heading = isinstance(box, dict) and box['t'] == 'h'
            if n == verse and t.strip() and not heading:
                place = (box, key, a + len(t.rstrip()))
            for m in VERSE_OR_MARK.finditer(t):
                if m.group(3) and n <= verse: last = int(m.group(3))
            v = n
    if not place: sys.exit(f'there is no verse {verse}')
    box, key, at = place
    box[key] = box[key][:at] + f'<sup class="fn"><a data-n="{k}">{k}</a></sup>' + box[key][at:]
    order = [n for n, _ in ch['notes']]
    ch['notes'].insert(order.index(last) + 1 if last in order else 0, [k, words])


def take_note(ch, verse, says):
    """Takes the note that says whose the verse is, and its marker, off the verse."""
    v = 0
    for box, key in pieces(ch):
        for m in VERSE_OR_MARK.finditer(box[key]):
            if m.group(1): v = int(m.group(1))
            elif v == verse:
                note = next(x for x in ch['notes'] if x[0] == int(m.group(3)))
                if note[1].startswith(says):
                    box[key] = box[key][:m.start()] + box[key][m.end():]
                    ch['notes'].remove(note)
                    return
    sys.exit(f'verse {verse} has no note to take off')


def write(path, raw, d):
    new = json.dumps(d, ensure_ascii=False, separators=None if raw.startswith('{"slug": ') else (',', ':'))
    open(path, 'w', encoding='utf-8').write(new + ('\n' if raw.endswith('\n') else ''))


def marked(path, b, ref, c, v, spanish=False, off=False):
    """The book's text and its data with the verse marked (off: with its mark taken off), or nothing if it is so already. The Spanish verse is Claude's from
    the Hebrew or Greek, so its number gets no box; the page says that he translated the verse into English."""
    raw = open(path, encoding='utf-8').read(); d = json.loads(raw); name = d['name']
    his = d.get('his', [])
    if (f'{c}:{v}' in his) != off: return
    says = SAYS_ES if spanish else SAYS
    chapter = next(ch for ch in d['chapters'] if ch['n'] == int(c))
    if off: take_note(chapter, int(v), says)
    his = sorted([x for x in his if x != f'{c}:{v}'] if off else his + [f'{c}:{v}'], key=lambda x: [int(n) for n in x.split(':')]); one = len(his) == 1
    if not his: del d['his']
    elif 'his' in d: d['his'] = his
    else: d = {k: x for key, val in d.items() for k, x in ([(key, val), ('his', his)] if key == 'src' else [(key, val)])}
    if spanish: words = says[0] + (f'El resto de {name} es versión de Claude.' if one else f'Aparte de los versículos marcados como suyos, {name} es versión de Claude.')
    else: words = says[0] + (f"The rest of {name} is Claude's rendering." if one else f"Apart from the verses marked as his, {name} is Claude's rendering.")
    ids = [n for ch in d['chapters'] for n, _ in ch['notes'] if n < 700000] + (d.get('title_refs') or [])
    if not off: add_note(chapter, int(v), max(ids) + 1, words)
    for ch in d['chapters']:
        for note in ch['notes']:
            if note[1].startswith(says): note[1] = words
    links = listed([f'<a class="ref" href="#{b["s"]}-{x.replace(":", "-")}">{x}</a>' for x in his], 'y' if spanish else 'and') if his else ''
    if spanish:
        changes = [(r'<b>Esta no es una traducción de Darwin Fish(?:\.</b>|</b>, aunque .*? al inglés\.)',
                    f'<b>Esta no es una traducción de Darwin Fish</b>, aunque {links} sí {"lo" if one else "los"} tradujo él al inglés.' if his else '<b>Esta no es una traducción de Darwin Fish.</b>')]
    else:
        changes = [(r"<b>This is not Darwin Fish's translation(?:\.|, except .*?)</b>",
                    f"<b>This is not Darwin Fish's translation, except {links}, which {'is' if one else 'are'} his.</b>" if his else "<b>This is not Darwin Fish's translation.</b>"),
                   (r'(?:It|Apart from (?:that verse|those verses), it) has not been reviewed or approved',
                    f'Apart from {"that verse" if one else "those verses"}, it has not been reviewed or approved' if his else 'It has not been reviewed or approved')]
    for old, new in changes:
        d['intro'], n = re.subn(old, lambda m: new, d['intro'], count=1)
        if n != 1: sys.exit(f"{path}: the introduction doesn't say whose translation it is in the usual words; nothing was changed")
    return raw, d


def mark(ref, off=False):
    m = re.fullmatch(r'(.+?) (\d+):(\d+)', ref.strip())
    if not m: sys.exit(f'not a verse: {ref}')
    name, c, v = m.groups()
    b = next((b for b in json.load(open(f'{D}/books.json', encoding='utf-8')) if b['n'] == name), None)
    if not b: sys.exit(f'there is no book "{name}"')
    if b['d']: sys.exit(f"{name} is Darwin's own book")
    paths = [(f'{D}/{b["s"]}.json', False), (f'{D}/spanish/{b["s"]}.json', True)]
    done = [(p, marked(p, b, ref, c, v, es, off)) for p, es in paths]
    for p, x in done:
        if x: write(p, *x)
        print(os.path.relpath(p, D), f'{ref}: mark {"taken off" if off else "added"}' if x else f'{ref}: nothing to do')


if __name__ == '__main__':
    args = sys.argv[1:]; off = '--off' in args
    for ref in args:
        if ref != '--off': mark(ref, off)
