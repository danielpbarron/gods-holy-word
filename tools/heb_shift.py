"""One footnote for each stretch of verses that the Hebrew text numbers differently (Daniel 2026-12-23).

docs/data keeps the Hebrew number of every such verse in a note of its own (ids 700001 and up, "In the Hebrew manuscripts
this is verse 5."), from eng_numbers.py and heb_verse_notes.py. The Discord bot and the PDF copies read those, so they
stay. On the pages and in the files for AI each stretch has one note instead, that says where it starts and ends, with its
marker on every verse of it, because a reader may come into the middle:

    The Hebrew text numbers 31:55 through 32:32 differently: 31:55 is 32:1, and 32:1-32 are 32:2-33.
    The numbers agree again at 33:1.

pages.py and ai_text.py read a book through shared(d, darwin), which makes that change to the book's data:
- all those markers on a page point to one note, listed once
- ch['shift'] = (that note's id, {verse: "This is 32:10"}); verse 0 is a psalm's title

Darwin's own notes on the numbering (Genesis 31:55, Exodus 8:1 and 22:1, Leviticus 6:1) stay as he wrote them, and those
verses don't get the shared note as well.

    python3 tools/heb_shift.py     list every stretch and its note
"""
import json, os, re

FIRST, LAST = 700000, 900000    # the notes that give one verse's Hebrew number
WHO = " (Note by Claude, from the Hebrew numbers printed in Darwin's book.)"
RANGE = re.compile(r'[\d:]+-\d+')      # "32:2-33" stays on one line
VERSE_OR_MARK = re.compile(r'<span class="v" id="v(\d+)">\d+</span>|(<sup class="fn"><a data-n=")(\d+)(">)\d+(</a></sup>)')
# Where the verses are also divided differently, the words for it. None: said with the verse before it.
DIVIDED = {
    ('1-samuel', 20, 42): 'the last sentence of 20:42 is 21:1', ('1-kings', 22, 43): 'the last two sentences of 22:43 are 22:44',
    ('1-chronicles', 12, 4): '12:4 is two verses, 12:4-5', ('nehemiah', 7, 68): '7:68 is left out by the Leningrad Codex',
    ('psalms', 13, 5): 'verses 5-6 are verse 6', ('psalms', 13, 6): None, ('isaiah', 64, 1): '64:1 is the second half of 63:19',
}


def pieces(ch):
    """Every piece of a chapter's text, as (what holds it, its key there)."""
    for p in ch['paras']:
        if p['t'] == 'poem': yield from ((p['l'], i) for i in range(len(p['l'])))
        else: yield p, 'h'


def marked(ch):
    """(verse, None) for every verse number and (verse, note) for every footnote marker of a chapter, in order."""
    v = 0
    for box, k in pieces(ch):
        for m in VERSE_OR_MARK.finditer(box[k]):
            if m.group(1): v = int(m.group(1))
            yield v, int(m.group(3)) if m.group(3) else None


def number(note, c):
    """((Hebrew chapter, first verse, last verse), 'first half', 'second half', 'begins here' or '') of a note, or None."""
    t = re.sub(r'<[^>]+>', '', note)
    m = re.match(r'In the Hebrew text, this is verse (\d+) of chapter (\d+)', t)    # Darwin's note at Exodus 22:1
    if m: return (int(m.group(2)), int(m.group(1)), int(m.group(1))), ''
    m = re.match(r'In the Hebrew (?:manuscripts|text),? (?:this is |the title is )?(?:the (first half|second half) of )?(?:verses? )?'
                 r'(?:(\d+):)?(\d+)(?:-(\d+))?( begins here)?\b', t)
    if not m: return None
    return (int(m.group(2) or c), int(m.group(3)), int(m.group(4) or m.group(3))), m.group(1) or (m.group(5) or '').strip()


def span(verses):
    """'1-32', or '1' for one verse."""
    return f'{verses[0]}-{verses[-1]}' if verses[-1] != verses[0] else f'{verses[0]}'


def stretches(d):
    """The verses in a row that the Hebrew numbers differently: [[(chapter, verse, number()'s two answers)...]...]"""
    out, run = [], None
    for ch in d['chapters']:
        notes, found = dict(map(tuple, ch['notes'])), {}
        for v, n in marked(ch):
            found.setdefault(v, None)
            if n and (FIRST < n < LAST or re.match(r'In the Hebrew text,? this is ', notes[n])): found[v] = number(notes[n], ch['n']) or (None, '')
        if d['slug'] == 'psalms': run = None    # each psalm by itself
        for v, heb in found.items():
            if heb:
                if run is None: run = []; out.append(run)
                run.append((ch['n'], v, *heb))
            elif v: run = None
    return out


def words(run, d):
    """What the shared note says."""
    slug = d['slug']; psalm = slug == 'psalms'
    def ref(c, a, b):
        return (f'verse{"" if a == b else "s"} ' if psalm else f'{c}:') + span((a, b))
    said, last = [], None      # last: [chapter, first, last, Hebrew chapter, first, last], still growing
    for c, v, heb, _ in run:
        if (slug, c, v) in DIVIDED:
            said.append(DIVIDED[slug, c, v]); last = None; continue
        h, a, b = heb
        if last and v > 1 and last[0] == c and last[3] == h and last[2] + 1 == v and last[5] + 1 == a == b: last[2], last[5] = v, b
        else: last = [c, v, v, h, a, b]; said.append(last)
    said = [x if isinstance(x, str) else f'{ref(*x[:3]) if x[1] else "the title"} {"is" if x[1] == x[2] else "are"} {ref(*x[3:])}'
            for x in said if x]
    c, v = run[-1][:2]
    more = v < max(w for w, _ in marked(d['chapters'][c - 1]))
    ends = not more and c == len(d['chapters'])
    which = 'this psalm' if psalm else f'{run[0][0]}:{run[0][1]} ' + ('to the end of the book' if ends else f'through {c}:{v}')
    return (f'The {"Aramaic" if slug == "daniel" else "Hebrew"} text numbers {which} differently: '
            + (', and '.join(said) if len(said) < 3 else ', '.join(said[:-1]) + ', and ' + said[-1]) + '.'
            + ('' if psalm or ends else f' The numbers agree again at {f"{c}:{v + 1}" if more else f"{c + 1}:1"}.'))


def shared(d, darwin):
    """The book's data with one note for each stretch; darwin: it is a book of his, so the note says that it isn't his."""
    psalm = d['slug'] == 'psalms'
    def what(v, heb, part):
        if not heb: return ''
        h, a, b = heb
        s = f'verse{"" if a == b else "s"} {span((a, b))}' if psalm else f'{h}:{span((a, b))}'
        return f'{s} begins here' if part == 'begins here' else f'{"This" if v else "The title"} is {f"the {part} of " if part else ""}{s}'
    for run in stretches(d):
        note = RANGE.sub(r'<span style="white-space:nowrap">\g<0></span>', words(run, d)) + (WHO if darwin else '')
        for ch in d['chapters']:
            here = {v: what(v, heb, part) for c, v, heb, part in run if c == ch['n']}
            ids = [n for n, _ in ch['notes'] if FIRST < n < LAST]
            if not here or not ids: continue        # no ids: Genesis 31, where the only verse has Darwin's own note
            def one(m):
                return f'{m.group(2)}{ids[0]}{m.group(4)}{ids[0]}{m.group(5)}' if m.group(3) and int(m.group(3)) in ids else m.group(0)
            for box, k in pieces(ch): box[k] = VERSE_OR_MARK.sub(one, box[k])
            ch['notes'] = [[n, note if n == ids[0] else h] for n, h in ch['notes'] if n not in ids[1:]]
            ch['shift'] = ids[0], here
    return d


if __name__ == '__main__':
    D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'data')
    for b in json.load(open(f'{D}/books.json', encoding='utf-8')):
        d = json.load(open(f'{D}/{b["s"]}.json', encoding='utf-8'))
        for r in stretches(d): print(f'{b["n"]} {r[0][0]}: {len(r)} verses. {words(r, d)}')
