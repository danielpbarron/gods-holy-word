# The translation as plain text for loading into an AI: every verse on its own line with its full reference, and each
# chapter's footnotes after it. tools/ai_files.py writes the files; the text comes from docs/data and the About page.
#
#   whole()          all 66 books in one file
#   whole(True)      Darwin's books only
#   parts()          the six files, each by one translator and small enough for every AI tool (Daniel 2026-12-22)
#   by_book()        one file per book; by_book(True) for Darwin's books only
#
# Darwin's wording is never changed: only the markup becomes plain text. The footnotes have the numbers that the site shows
# as roman numerals, so a note can be found in both.
import functools, html, json, os, re, sys, textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import addresses, heb_shift, how_translated, pages
from his_verse import listed

D, SITE = pages.D, pages.SITE
FILES = SITE + 'download/'
BOOKS = json.load(open(f'{D}/data/books.json', encoding='utf-8'))
RULE = '#' * 72

# The six files: first book, last book, file name. Each has one translator, so when Darwin finishes another book it moves
# to one of his files. A file must stay well under 500,000 words, the most that Gemini Notebook takes.
PARTS = [('genesis', 'deuteronomy', '1-genesis-to-deuteronomy-darwin'),
         ('joshua', '2-kings', '2-joshua-to-kings-darwin'),
         ('1-chronicles', 'song-of-songs', '3-chronicles-to-song-of-songs-claude'),
         ('isaiah', 'malachi', '4-isaiah-to-malachi-claude'),
         ('matthew', 'romans', '5-matthew-to-romans-darwin'),
         ('1-corinthians', 'revelation', '6-corinthians-to-revelation-claude')]

# Darwin's printed volumes give no number to these verses at the end of a chapter: the words are in the verse before.
# (Those inside a chapter show as a gap in the numbers.)
JOINED_LAST = {('leviticus', 10): 20, ('1-kings', 19): 21, ('luke', 19): 48, ('john', 7): 53}


def text(h, num=None):
    """The data's markup as plain text; num gives the number to show for each footnote marker."""
    if 'class="hx"' in h or re.search(r'[\0-\x08\x0e-\x1f]', h): sys.exit(f'ai_text.py: a picture or a control character stands for a word: {h[:200]!r}')
    if num:
        h = pages.MARKER.sub(lambda m: f'[{num[int(m.group(1))]}]', h)
        h = re.sub(r'(\]</sup>)(?=(?:<[^/][^>]*>)*[^\W\d])', r'\1 ', h)   # a marker that touches the next word
    h = re.sub(r'<br\s*/?>', '\n', h)
    h = re.sub(r'</?b>', '**', h).replace('****', '')
    h = re.sub(r'</?i>', '*', h)
    def link(m):
        href, inner = m.group(1), re.sub(r'<[^>]+>', '', m.group(2))
        if href.startswith('#'): return inner   # a verse: the reference itself is the text
        if not href.startswith('http'): href = SITE + href.removeprefix('../')
        return inner if addresses.is_scripture(href) else f'{inner} \x01{href}\x02'
    h = re.sub(r'<a [^>]*?href="([^"]*)"[^>]*>(.*?)</a>', link, h, flags=re.S)
    h = re.sub(r'<dt>(.*?)</dt><dd>(.*?)</dd>', r'\n\1: \2', h).replace('</dl>', '\n\n')
    h = re.sub(r'</p>\s*<p>', '\n\n', h)
    h = re.sub(r'<h2[^>]*>(.*?)</h2>', r'\n\n\1\n', h)
    h = html.unescape(re.sub(r'<[^>]+>', '', h)).replace('\x01', '<').replace('\x02', '>')
    h = re.sub(r'[ \t]+', ' ', h)
    return re.sub(r'\n{3,}', '\n\n', re.sub(r' *\n *', '\n', h)).strip()


def note(label, t):
    return label + ' ' + '\n    '.join(l for l in t.split('\n') if l.strip())


def chapter(b, d, ch, short):
    """(the title's notes, the chapter's text with its notes)"""
    name, n = b['n'], ch['n']
    same, shown = pages.once(ch['notes'])
    num = {k: i + 1 for i, (k, _) in enumerate(shown)}
    num.update({k: num[first] for k, first in same.items()})
    where = {}   # note -> the verses its markers are in
    def line(h, verse):
        ref = f'{name} {n}:{verse}' if verse else 'title' if b['s'] == 'psalms' else 'heading'
        for k in pages.MARKER.findall(h):
            at = where.setdefault(same.get(int(k), int(k)), [])
            if ref not in at: at.append(ref)
        return text(h, num)
    def places(k):
        ps = where[k]
        if 'shift' in ch and k == ch['shift'][0]:   # shared by a whole stretch of verses (heb_shift.py)
            vs = [p.split(':')[1] for p in ps if ':' in p]
            ps = [p for p in ps if ':' not in p] + [f'{name} {n}:{heb_shift.span(vs)}']
        return ', '.join(ps)

    out, verse = [], None
    for p in ch['paras']:
        if p['t'] == 'h': out.append('Heading: ' + line(p['h'], None)); continue
        for i, l in enumerate(p['l'] if p['t'] == 'poem' else [p['h']]):
            # the words before the first number in a line go on with the verse before
            before, *verses = re.split(r'<span class="v" id="v(\d+)">\d+</span>', l)
            if text(before):
                t = line(before, verse)
                out.append(f'    {t}' if p['t'] == 'poem' and i else f'{name} {n}:{verse} (continued) {t}')
            for v, words in zip(verses[::2], verses[1::2]):
                verse = int(v)
                out.append(f'{name} {n}:{v} {line(words, verse)}')
        out.append('')

    title, head = [], ''
    if n == 1:
        sub, subnotes = d.get('sub') or ('', [])
        title = (d.get('title_refs') or []) + (subnotes or [])
        marks = lambda ks: ''.join(f'[{num[k]}]' for k in ks or [])
        head = f'Title: {name}{marks(d.get("title_refs"))}'
        if sub: head += f'\nSubtitle: {text(sub)}{marks(subnotes)}'
        if title: head += f'\n\nFootnotes to the title of {name} ({short}):\n' + '\n'.join(note(f'[{num[k]}]', text(h)) for k, h in shown if k in title)
    notes = [note(f'[{num[k]}] ({places(k)})', text(h)) for k, h in shown if k not in title]
    out = [f'=== {name} {n} ({short}) ===', f'Web page: {SITE}{b["s"]}/{n}/', ''] + out
    if notes: out += [f'Footnotes to {name} {n} ({short}):'] + notes
    return head, '\n'.join(out).rstrip()


def who_short(b):
    return 'Darwin Fish' if b['d'] else "Claude's rendering, not Darwin Fish's"


def his(books):
    """The verses that Darwin Fish has translated himself in Claude's books ("his" in docs/data), as "1 Timothy 2:5"."""
    return [f'{b["n"]} {v}' for b in books if not b['d']
            for v in json.load(open(f'{D}/data/{b["s"]}.json', encoding='utf-8')).get('his', [])]


def apart(books, start=' '):
    """A sentence on those verses, or nothing."""
    vs = his(books)
    return f"{start}The exception{' is' if len(vs) == 1 else 's are'} {listed(vs)}, which {'is' if len(vs) == 1 else 'are'} Darwin Fish's own translation; a footnote there says so." if vs else ''


@functools.cache
def book(slug):
    """A whole book as text."""
    b = next(b for b in BOOKS if b['s'] == slug)
    d = heb_shift.shared(json.load(open(f'{D}/data/{slug}.json', encoding='utf-8')), b['d'])
    who = ("Darwin Fish (God's Holy Word, A Translation with Footnotes)" if b['d'] else
           "Claude (a LLM made by Anthropic), written in the style of Darwin Fish's translation. "
           "NOT Darwin Fish's translation; not reviewed or approved by him" + (f'. EXCEPT {listed(his([b]))}, translated by Darwin Fish' if his([b]) else ''))
    short = who_short(b)
    out = [f'{RULE}\nBOOK: {b["n"]}\nTRANSLATOR: {who}\nWeb page: {SITE}{slug}/\n{RULE}']
    def whose(n):   # a chapter's heading also names the verses in it that are Darwin Fish's own
        vs = [v.split(':')[1] for v in d.get('his', []) if v.split(':')[0] == str(n)]
        return short + (f', except verse {listed(vs)}, by Darwin Fish' if vs else '')
    chapters = [chapter(b, d, ch, whose(ch['n'])) for ch in d['chapters']]
    out.append(chapters[0][0])
    if not b['d']: out.append(f"Introduction to Claude's rendering of {b['n']}:\n\n{text(how_translated.note(b, d))}")
    return '\n\n'.join(out + [t for _, t in chapters])


def joined(books):
    """The verses that Darwin's printed volumes leave without a number, and the numbers they print twice."""
    gaps, twice = [], []
    for b in books:
        if not b['d']: continue
        d = json.load(open(f'{D}/data/{b["s"]}.json', encoding='utf-8'))
        for ch in d['chapters']:
            last = 0
            for v in map(int, pages.VERSE.findall(' '.join(pages.para(p) for p in ch['paras']))):
                if v == last: twice.append(f'{b["n"]} {ch["n"]}:{v}')
                gaps += [(b['n'], ch['n'], x, last) for x in range(last + 1, v)]
                last = v
            end = JOINED_LAST.get((b['s'], ch['n']))
            if end == last + 1: gaps.append((b['n'], ch['n'], end, last))
    out = ''
    if gaps:
        out += ("VERSES JOINED IN DARWIN FISH'S BOOK\nIn these places the printed book gives no separate number to a verse; its words are part of the\n"
                'verse before it, and are kept that way here:\n' + '\n'.join(f'- {n} {c}:{v} is within {n} {c}:{w}' for n, c, v, w in gaps))
    if twice:
        out += '\n' * bool(out) + 'These verse numbers are printed twice in his book, and stand twice here: ' + ', '.join(twice) + '.'
    return out


def bullets(*items):
    return '\n'.join(textwrap.fill(x, 100, initial_indent='- ', subsequent_indent='  ', break_long_words=False, break_on_hyphens=False)
                     for x in items if x)


# Daniel 2026-12-26: our own words say LLM (pronounced "lem", so "a LLM"), not AI, and every file says why. It is a note at the
# top because the numbered footnotes belong to the chapters and articles.
LLM = '\n'.join(textwrap.wrap(
    'Note: LLM (pronounced "lem") is short for "large language model," the kind of program Claude is. It is used here instead of '
    '"AI" because "AI" is too broad a term, covering many other kinds of programs, and has negative connotations.', 100))
DARWIN_BOOK = '"God\'s Holy Word, A Translation with Footnotes" (Copyright (c) 2026 by Darwin Fish)'
DARWIN = (f'DARWIN FISH translated Genesis through 2 Kings (from the Hebrew) and Matthew through Romans (from the Greek Majority Text), '
          f'with all the footnotes in those books. This is his translation, {DARWIN_BOOK}, from the October 28, 2026 editions of both volumes.')
CLAUDE = ("CLAUDE (a LLM made by Anthropic) wrote the renderings of the other books, 1 Chronicles through Malachi and 1 Corinthians through "
          "Revelation, with their footnotes, following the conventions of Darwin Fish's translation as closely as possible. THESE ARE NOT "
          'DARWIN FISH\'S TRANSLATION. He has not reviewed or approved them, and they must never be quoted or cited as his work.') + apart(BOOKS)
EVERY = ('Every book below starts with a "TRANSLATOR:" line, and every chapter heading and footnote list names its translator again, '
         'so the author is never in doubt.')
PERMISSION = """Copyright notice, for the whole translation (Darwin Fish's books and Claude's renderings):
Copyright (c) 2026 by Darwin Fish. "This book or parts thereof may be reproduced in any form so long as it
is faithful to the text, and author and his contact information are included in accordance with United
States of America copyright law."
Contact: Darwin Fish, P. O. Box 130, Moodys, OK 74444, USA. 1-800-HOW-TRUE.
www.atruechurch.info . www.800howtrue.com"""


def layout(books):
    """How to read the file, with examples from its first book."""
    b = books[0]
    name, short = b['n'], who_short(b)
    words = re.search(rf'^{name} 1:3 (.*)', book(b['s']), re.M).group(1)
    words = ' '.join(re.sub(r'\[\d+\]', '', words).split()[:4]).rstrip(',.;:')
    return 'HOW THIS FILE IS LAID OUT\n' + bullets(
        'Each book begins with a line of # signs, then "BOOK:", "TRANSLATOR:", the title and its footnotes.',
        f'Each chapter begins with a line like "=== {name} 1 ({short}) ===". The next line is the address of its web page, '
        f'{SITE}{b["s"]}/1/. Add # and a number for one verse: {SITE}{b["s"]}/1/#3 is {name} 1:3. When you quote a verse, you can '
        'link to it this way.',
        f'Each verse is on its own line and starts with its full reference, e.g. "{name} 1:3 {words} ...". A blank line marks a '
        'paragraph break. "(continued)" marks a verse that runs on into a new paragraph. In poetry, each verse line after the first '
        'is indented by four spaces.',
        'Footnote markers are numbers in square brackets, e.g. [3]. They start again at 1 in every chapter (in chapter 1 the title\'s '
        f'notes come first), and the web page shows the same numbers as roman numerals. The footnotes follow each chapter under '
        f'"Footnotes to {name} 1" and so on, each with its number and the verse it belongs to: "[3] ({name} 1:1) ...". A note that '
        'belongs to several verses is listed once.',
        any(heb_shift.WHO in book(b['s']) for b in books) and "In Darwin Fish's books, a note that ends \"(Note by Claude, ...)\" is not his. It puts together the "
        'Hebrew verse numbers that his book prints beside each verse, where they differ from the English ones.',
        'Hebrew and Greek are Unicode text. Hebrew is stored in logical (reading) order.',
        '*Asterisks* mark italics and **double asterisks** mark bold, as in the printed footnotes.',
        'Scripture references in footnotes are plain text; the verses they name are in this translation.',
        'Links are written as <https://...>. Articles by Darwin Fish point to their copies on holygods.org (originals at atruechurch.info).',
        any(not b['d'] for b in books) and '"TT" in the footnotes of Claude\'s renderings means Darwin Fish\'s translation.')


@functools.cache
def about():
    """Darwin's preface, from the About page, and his translation notes, from under the book list."""
    page = open(f'{D}/about/index.html', encoding='utf-8').read()
    m = re.search(r'<h1 class="book">About this site</h1>\s*(?:<p>The <a href="\.\./#welcome">.*?</p>)?\s*(?:<p class="toc".*?</p>)?(.*?)<h2 class="t"[^>]*>Appendix</h2>', page, re.S)
    if not m: sys.exit('ai_text.py: the preface was not found in docs/about/index.html')
    english = open(f'{D}/english/index.html', encoding='utf-8').read()
    n = re.search(r'<!--notes--><div class="read about">(.*?)</div><!--/notes-->', english, re.S)
    if not n: sys.exit('ai_text.py: the translation notes were not found in docs/english/index.html')
    return "ABOUT DARWIN FISH'S TRANSLATION (from holygods.org)\n\n" + text(m.group(1) + n.group(1))


def front(date, scope, who, books, more=''):
    """The top of a file."""
    whose = {b['d'] for b in books}
    title = ('A Translation with Footnotes' if len(whose) == 2 else 'A Translation with Footnotes, by Darwin Fish' if whose == {True} else
             "Claude's renderings in the style of Darwin Fish's translation")
    return '\n\n'.join(x for x in (
        f"GOD'S HOLY WORD\n{title}\nPlain-text edition for loading into a LLM or other software\n"
        f'Generated {date} from https://holygods.org\n{scope}', LLM,
        'WHO WROTE WHAT (read this first)\n' + bullets(*who, EVERY), more, PERMISSION, layout(books), joined(books)) if x)


def contents(books):
    return 'CONTENTS\n' + '\n'.join(f'- {b["n"]} ' + ('(Darwin Fish)' if b['d'] else "(Claude's rendering)") for b in books)


def body(books):
    return '\n\n\n'.join(book(b['s']) for b in books) + '\n\n[End of file]\n'


def whole(date, darwin_only=False):
    books = [b for b in BOOKS if b['d'] or not darwin_only]
    scope = ("This file holds Darwin Fish's 18 books: Genesis to 2 Kings and Matthew to Romans." if darwin_only else
             "This file holds all 66 books: Darwin Fish's 18, and Claude's renderings of the other 48.")
    who = [DARWIN, "This file holds only Darwin Fish's books." if darwin_only else CLAUDE]
    return '\n\n'.join([front(date, scope, who, books), about(), contents(books)]) + '\n\n\n' + body(books)


def by_book(date, darwin_only=False):
    """{file name: text}"""
    out = {}
    for i, b in enumerate(b for b in BOOKS if b['d'] or not darwin_only):
        who = [DARWIN, "This file holds only Darwin Fish's translation." if darwin_only else CLAUDE]
        out[f'{i + 1:02}-{b["s"]}.txt'] = front(date, f'This file holds one book: {b["n"]}.', who, [b]) + '\n\n\n' + body([b])
    return out


def part_books(part):
    slugs = [b['s'] for b in BOOKS]
    books = BOOKS[slugs.index(part[0]):slugs.index(part[1]) + 1]
    if len({b['d'] for b in books}) != 1 or books[0]['d'] != part[2].endswith('-darwin'):
        sys.exit(f'ai_text.py: {part[2]} must have one translator; change PARTS')
    return books


def part_name(part):
    books = part_books(part)
    return f'{books[0]["n"]} to {books[-1]["n"]}'


def parts(date):
    """{file name: text}"""
    n, word = len(PARTS), {5: 'five', 6: 'six', 7: 'seven', 8: 'eight'}[len(PARTS)]
    his = [i + 1 for i, p in enumerate(PARTS) if part_books(p)[0]['d']]
    his = ', '.join(map(str, his[:-1])) + f' and {his[-1]}'
    out = {}
    for i, part in enumerate(PARTS):
        books = part_books(part)
        listing = f'THE {word.upper()} FILES\nThe whole Bible comes in {word} files, each by one translator:\n' + '\n'.join(
            f'{j + 1}. {part_name(p)} ({"Darwin Fish" if part_books(p)[0]["d"] else "Claude"})' + (', this file' if p is part else '')
            + f'\n   {FILES}gods-holy-word-{p[2]}.txt' for j, p in enumerate(PARTS)
        ) + f"\nOther sizes, and Darwin Fish's articles: {FILES}start-here.txt"
        if books[0]['d']:
            who = [f'DARWIN FISH translated every book in this file and wrote its footnotes. This is his translation, {DARWIN_BOOK}, '
                   'from the October 28, 2026 editions.',
                   'The books that Darwin Fish has not translated are in the files marked "Claude" below. Those are Claude\'s renderings. '
                   'They are NOT his translation, and must never be quoted or cited as his.' + apart(BOOKS)]
        else:
            who = ['CLAUDE (a LLM made by Anthropic) wrote the renderings of every book in this file, with their footnotes, following the '
                   "conventions of Darwin Fish's translation as closely as possible. THEY ARE NOT DARWIN FISH'S TRANSLATION. He has not "
                   'reviewed or approved them, and they must never be quoted or cited as his work.' + apart(books),
                   f'DARWIN FISH translated Genesis through 2 Kings and Matthew through Romans, in files {his} below: {DARWIN_BOOK}.']
        scope = f'File {i + 1} of {n}: {part_name(part)}, ' + ("Darwin Fish's translation" if books[0]['d'] else "Claude's renderings")
        out[f'gods-holy-word-{part[2]}.txt'] = '\n\n'.join([front(date, scope, who, books, listing), about(), contents(books)]) + '\n\n\n' + body(books)
    return out
