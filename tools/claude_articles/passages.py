# The lists of passages that close the timeline articles (Daniel 2026-12-26: "compile a list of all passages of Scripture pertaining to
# these events and time periods"). A list is a text file in timeline_passages/, one line for each thing that Scripture says:
#   ## The Flood
#   Eight souls were saved | Genesis 7:21-23; 8:15-9:17; 1 Peter 3:20; Jude 5
# load('creation-to-babel')  the file as [(section, [(what, references), ...]), ...]
# html(references)           the references as links to the verses
# Every reference is checked against the site's own text, and they must stand in the order of the Bible.
#   python3 passages.py creation-to-babel     how many references a list has
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'docs', 'data')
BOOKS = ('Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|1 Samuel|2 Samuel|1 Kings|2 Kings|1 Chronicles|2 Chronicles|Ezra|Nehemiah|Esther|Job|Psalms|Proverbs|Ecclesiastes|'
         'Song of Songs|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|'
         '1 Corinthians|2 Corinthians|Galatians|Ephesians|Philippians|Colossians|1 Thessalonians|2 Thessalonians|1 Timothy|2 Timothy|Titus|Philemon|Hebrews|James|1 Peter|2 Peter|1 John|2 John|3 John|Jude|Revelation').split('|')
ONE = {'Obadiah', 'Philemon', '2 John', '3 John', 'Jude'}   # books of one chapter: "Jude 5" is a verse
_verses = {}


def slug(book): return book.lower().replace(' ', '-')


def verses(book):
    """{chapter: the numbers of its verses}, from docs/data."""
    if book not in _verses:
        d = json.load(open(f'{DATA}/{slug(book)}.json', encoding='utf-8'))
        _verses[book] = {c['n']: {int(v) for v in re.findall(r'<span class="v" id="v(\d+)">', json.dumps(c['paras'], ensure_ascii=False).replace('\\"', '"'))} for c in d['chapters']}
    return _verses[book]


def parse(spec):
    """[(book, (chapter, verse), (chapter, verse)), ...]: where each passage begins and ends; the verse is None for whole chapters."""
    out, book = [], None
    for part in spec.split(';'):
        part = part.strip(); named = next((b for b in sorted(BOOKS, key=len, reverse=True) if part.startswith(b + ' ')), None)
        if named:
            assert not book or BOOKS.index(book) < BOOKS.index(named), f'books out of order: {spec}'
            book, part = named, part[len(named) + 1:]
        assert book, f'no book: {spec}'
        if book in ONE and ':' not in part: part = '1:' + part
        chapter = None
        for piece in part.split(','):
            m = re.fullmatch(r'(?:(\d+):)?(\d+)(?:-(?:(\d+):)?(\d+))?', piece.strip()); assert m, f'cannot read "{piece}" in: {spec}'
            c1, a, c2, z = (int(x) if x else None for x in m.groups())
            if c1 is None and chapter is None:   # whole chapters: "Genesis 1", "Genesis 6-8"
                assert c2 is None, spec; one, two = (a, None), (z or a, None)
            else:
                chapter = c1 or chapter; one = (chapter, a); chapter = c2 or chapter; two = (chapter, z or a)
            for c, v in (one, two): assert c in verses(book) and (v is None or v in verses(book)[c]), f'no such verse: {book} {c}:{v}'
            assert (one[0], one[1] or 0) <= (two[0], two[1] or 0), f'runs backwards: {book} {part}'
            assert not out or out[-1][0] != book or (out[-1][2][0], out[-1][2][1] or 999) < (one[0], one[1] or 0), f'passages out of order: {book} {part}'
            out.append((book, one, two))
    return out


def html(spec, base='../../'):
    """The passages as links: "Psalm 90:1-2; 93:2; Jude 14-15"."""
    out, last = '', None   # last: the book and chapter the reference before ended in, None for whole chapters
    for book, (c1, a), (c2, z) in parse(spec):
        same = last and last[0] == book
        if a is None: text = f'{c1}' + (f'-{c2}' if c2 > c1 else '')
        else:
            text = f'{a}' if book in ONE or (same and last[1] == c1) else f'{c1}:{a}'
            if (c2, z) != (c1, a): text += f'-{z}' if c2 == c1 else f'-{c2}:{z}'
        name = '' if same else ('Psalm' if book == 'Psalms' and (a or c1 == c2) else book) + ' '
        out += ('' if not last else ', ' if same and a and last[1] == c1 else '; ')
        out += f'<a class="ref" href="{base}#{slug(book)}-{c1}' + (f'-{a}' if a else '') + f'">{name}{text}</a>'
        last = (book, c2 if a else None)
    return out


def load(name):
    out = []
    for line in open(f'{HERE}/timeline_passages/{name}.txt', encoding='utf-8'):
        line = line.strip()
        if line.startswith('## '): out.append((line[3:], []))
        elif line:
            what, spec = line.split(' | '); parse(spec); out[-1][1].append((what, spec))
    return out


if __name__ == '__main__':
    import sys
    for name in sys.argv[1:]:
        lists = load(name); print(name, sum(len(rows) for _, rows in lists), 'lines,', sum(len(parse(spec)) for _, rows in lists for _, spec in rows), 'references')
