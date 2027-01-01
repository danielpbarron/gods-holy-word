# Writes the Scripture pages, with the whole text and its footnotes in the page itself, so that search engines and AI
# tools can read them and they open without waiting for a script (Daniel 2026-12-22):
#
#   docs/<book>/<chapter>/index.html   a chapter, https://holygods.org/john/3/ (a verse is /john/3/#16, its footnotes #16~fn)
#   docs/<book>/index.html             a book: its chapters, and a note on how it was translated (tools/how_translated.py)
#   docs/english/                      only the list of books inside it (between <!--books--> marks); the rest is by hand
#   docs/refs.js                       only its BOOKS line
#
# The text comes from docs/data/<book>.json, so change the text there, never in the pages. Run through tools/cachebust.py
# (or on its own); a page whose text didn't change is left alone. What a page does when it is used (footnote popovers,
# marking a verse, the settings) is docs/app.js.
#
# My Notes finds saved words again by the text of the page, so there must be no spaces or line breaks between the elements
# of <div class="read">, and the order of its parts must stay as it is.
#
# The pages of another language are written by the same functions (Daniel 2026-12-25: Spanish, now at /espanol/, tools/spanish.py).
# What differs is in Lang below: the words around the text, the folder, and where a link to a verse goes.
import glob, html, json, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import addresses, correction, heb_shift, hostmove, how_translated, searchbox
from his_verse import listed

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
SITE = 'https://holygods.org/'
NAME = "God's Holy Word"

# Book list subtitles for books without one (Daniel 2026-12-19): shown only in the book list, never on Darwin's pages
LIST_SUB = {"Judges": "Those Who Judged", "Ruth": "In the Days the Judges Judged", "1 Samuel": "Kingdoms, First", "2 Samuel": "Kingdoms, Second", "1 Kings": "Kingdoms, Third", "2 Kings": "Kingdoms, Fourth", "Ezra": "In Year One of Cyrus", "Nehemiah": "Words of Nehemiah", "Esther": "In the Days of Ahasuerus", "Job": "A Man Was in the Land of Uz", "Psalms": "Praises", "Proverbs": "Proverbs of Solomon", "Ecclesiastes": "Words of the Preacher", "Song of Songs": "Which Is Solomon's", "Isaiah": "The Vision of Isaiah", "Jeremiah": "Words of Jeremiah", "Lamentations": "How", "Ezekiel": "Visions of Gods", "Daniel": "In Babylon", "Hosea": "Take a Wife of Harlotry", "Joel": "Hear This, You Elders", "Amos": "Among the Herdsmen of Tekoa", "Obadiah": "The Vision of Obadiah", "Jonah": "Arise, Go to Nineveh", "Micah": "Hear, All You Peoples", "Nahum": "The Burden of Nineveh", "Habakkuk": "The Burden Habakkuk Saw", "Zephaniah": "The Day of Yehvah Is Near", "Haggai": "Build the House", "Zechariah": "Return to Me", "Malachi": "My Messenger", "Romans": "To Romans", "1 Corinthians": "To Corinthians, First", "2 Corinthians": "To Corinthians, Second", "Galatians": "To Galatians", "Ephesians": "To Ephesians", "Philippians": "To Philippians", "Colossians": "To Colossians", "1 Thessalonians": "To Thessalonians, First", "2 Thessalonians": "To Thessalonians, Second", "1 Timothy": "To Timothy, First", "2 Timothy": "To Timothy, Second", "Titus": "To Titus", "Philemon": "To Philemon", "Hebrews": "To Hebrews", "James": "Letter of James", "1 Peter": "Letter of Peter, First", "2 Peter": "Letter of Peter, Second", "1 John": "Letter of John, First", "2 John": "Letter of John, Second", "3 John": "Letter of John, Third", "Jude": "Letter of Jude", "Revelation": "Revelation of Joshua Christ"}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=Noto+Serif+Hebrew:wght@400&family=Source+Sans+3:ital,wght@0,400;0,600;1,400;1,600&family=Josefin+Sans:wght@300;600&display=swap" rel="stylesheet">')
# Darwin allows his translation to be reproduced as long as his contact information is included, so it is on every page.
# His copyright notice, dated 2026, covers the whole translation, his books and Claude's (Darwin, 2026-12-25). The hand-made
# pages (welcome, home, Books, About, search, 404, translations) have a copy of this footer.
FOOTER = ('<footer class="site">God\'s Holy Word, a translation with footnotes, by Darwin Fish · P. O. Box 130, Moodys, OK 74444, USA · 1-800-HOW-TRUE · '
          '<a href="https://www.atruechurch.info">atruechurch.info</a> · <a href="https://www.800howtrue.com">800howtrue.com</a><br>'
          'Copyright © 2026 by Darwin Fish. This book or parts thereof may be reproduced in any form so long as it is faithful to the text, '
          'and author and his contact information are included in accordance with United States of America copyright law.<br>'
          "Books marked as Claude's renderings are not Darwin Fish's translation.</footer>")
LABEL = ('<div class="claude-label">Claude\'s rendering in the style of Darwin Fish\'s <i>God\'s Holy Word</i>. '
         "This is not Darwin Fish's translation%s.</div>")
esc = lambda s: html.escape(str(s), quote=False)


def label(b, d, n=None):
    """The label on Claude's books. "his" in a book's data lists the verses that Darwin Fish has translated in it himself
    or gone over and approved (tools/his_verse.py adds one or takes it off). Each also has a footnote
    that says so, and its number is in a box (span.v.his, Darwin 2027-01-01). n: only those of this chapter"""
    if b['d']: return ''
    his = [v if n is None else f'verse {v.split(":")[1]}' for v in d.get('his', []) if n is None or v.split(':')[0] == str(n)]
    if not his: return LABEL % ''
    one = len(his) == 1
    box = '' if n is None else f'; {"its number is" if one else "their numbers are"} in a box'
    return LABEL % f', except {listed(his)}, which {"is" if one else "are"} his{box}'
VERSE = re.compile(r'<span class="v" id="v(\d+)">')
MARKER = re.compile(r'<a data-n="(\d+)">[^<]*</a>')
# a note of the translator into another language, told from Darwin's by its letter: <sup class="fn tn"><a data-t="a">a</a></sup>
LETTERED = re.compile(r'<sup class="fn tn"><a data-t="([a-z])">[^<]*</a></sup>')
FOOTNOTE_WORD = re.compile(r'\b(footnotes?)((?:\s+(?:for|on|in|at|to))?\s+(?:<b>\s*)?(?:(?:[1-3] )?[A-Z][a-z]+ )?'
                           r'<a class="ref" href="#([a-z0-9-]+-\d+-\d+)")', re.I)


class Lang:
    """What the pages of a language say around the text. This one is English; tools/spanish.py has the Spanish one."""
    code = 'en'
    folder = ''                 # where its pages are under docs/: '' or 'espanol/'
    key = ''                    # what stands before the book in data-page ("spanish/john-3"): the name a reader's notes and the scripts know a page by
    head = ''                   # more lines for <head>
    first = ()                  # scripts loaded before the others
    footer = FOOTER
    books = ('english/', 'English')     # the book list: its folder under docs/, and its name in the path above the title
    back, title, text = 'back to', 'title', 'text'
    footnotes, all_chapters, chapters = 'Footnotes', 'All chapters', 'Chapters'
    footnote_word = FOOTNOTE_WORD
    book_heading = r'Book [A-Z][a-z]+'      # a heading that is not a chapter's own words: "Book One" in the Psalms
    numbers = False             # whether each marker also carries Darwin's own number (data-k): docs/orig.js puts a verse's markers in his order by it

    def near(self, short, here): return addresses.near(short, here)
    def slug(self, s): return s      # a book's folder in the address: "john", or "juan" in Spanish
    def label(self, b, d, n=None): return label(b, d, n)
    def notes_title(self, b, n): return f'Footnotes to {esc(b["n"])} {n}' + ('' if b['d'] else " (Claude's notes)")
    def lettered_title(self, b, n): return ''
    def correction(self, root, verse, b): return correction.note(root, verse, 'in this ' + ('translation' if b['d'] else 'rendering'))
    def about_chapter(self, b, words):
        whose = "Darwin Fish's translation, with footnotes" if b['d'] else "Claude's rendering in the style of Darwin Fish's translation, with footnotes"
        return f'{whose}: {words}'
    def about_book(self, b):
        n = f'{b["c"]} chapter' + ('' if b['c'] == 1 else 's')
        return (f"Darwin Fish's translation of {b['n']}, with footnotes. {n}." if b['d'] else
                f"Claude's rendering of {b['n']} in the style of Darwin Fish's translation, with footnotes. {n}. It is not Darwin Fish's translation.")
    def how(self, b, d): return how_translated.note(b, d)
    def verses(self, n): return f'{n} v.'


EN = Lang()


def roman(n):
    out = ''
    for v, t in ((1000, 'm'), (900, 'cm'), (500, 'd'), (400, 'cd'), (100, 'c'), (90, 'xc'), (50, 'l'), (40, 'xl'), (10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')):
        while n >= v: out += t; n -= v
    return out


def plain(h):
    """The words of a piece of text, without verse numbers and footnote markers."""
    h = re.sub(r'<sup\b.*?</sup>|<span class="v"[^>]*>.*?</span>', '', h, flags=re.S)
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', '', h)).split())


def para(p):
    """A paragraph's text as one piece; poems are kept line by line in the data."""
    return ' '.join(p['l']) if p['t'] == 'poem' else p['h']


def opening(ch, L=EN):
    """The start of a chapter's text, past headings like "Book One" in the Psalms."""
    ps = [p for p in ch['paras'] if not (p['t'] == 'h' and re.fullmatch(L.book_heading, p['h']))]
    return plain(' '.join(para(p) for p in ps[:3]))


def cut(s, n):
    """At most n characters, ending at a word."""
    return s if len(s) <= n else re.sub(r'\s+\S*$', '', s[:n + 1]).rstrip(' ,;:.–—-“‘(') + '…'


def links(h, here, L=EN):
    """The data writes a link to a verse as "#john-3-16" and to an article as "atc/lordisaman/"; here: (book, chapter) or (book,)."""
    root = '../' * (len(here) + L.folder.count('/'))
    def one(m):
        if m.group(1) != '#': return f'href="{root}{m.group(2)}"'
        return f'href="{L.near(m.group(2), here)}"'
    return re.sub(r'href="(#|(?=atc/))([^"]*)"', one, h)


def page(path, title, description, main, scripts, head='', L=EN):
    """A whole page. path: its folder under docs/, like "john/3"."""
    root = '../' * (path.count('/') + 1)
    tail = '\n'.join(f'<script src="{root}{x}"></script>' for x in (*L.first, *scripts))
    s = f'''<!DOCTYPE html>
<html lang="{L.code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · {NAME}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{SITE}{path}/">
{head}{L.head}<link rel="icon" href="data:,">
{FONTS}
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
{searchbox.header(root)}
<main id="app">{main}</main>
{L.footer}
{tail}
</body>
</html>
'''
    return hostmove.add(s)


def once(notes):
    """A note with the same text as an earlier one in the chapter is listed once and its markers point to the first
    (Daniel 2026-12-20; its "back to" then lists every verse that points to it): {note: the earlier one}, [notes listed]"""
    same, first, shown = {}, {}, []
    for k, h in notes:
        t = ' '.join(re.sub(r'<[^>]+>', '', h).split())
        if t in first: same[k] = first[t]
        else: first[t] = k; shown.append((k, h))
    return same, shown


# The path above the title: "English / Genesis 1" on a chapter, "English / Genesis" on a book; it ends with the page one is on
# (the span: what stays when a narrow phone has no room for all of it, style.css). The site name in
# the header is the way to the home page (Daniel 2026-12-24).
def chapter(b, d, ch, prev, next_, L=EN):
    s, n = b['s'], ch['n']
    here = (s, n)
    same, shown = once(ch['notes'])
    # Darwin numbers his notes through the whole book; the page shows them from i in each chapter (Daniel 2026-12-15)
    num = {k: roman(i + 1) for i, (k, _) in enumerate(shown)}
    verse, shift = 0, ch.get('shift') or (0, {})   # shift: the note shared by the verses that the Hebrew numbers differently
    seen = {}   # note -> how many markers so far; the first is #r-<note>, then #r-<note>-2 ...
    def marker(k):
        own = f' data-k="{k}"' if L.numbers else ''
        k = same.get(k, k)
        seen[k] = seen.get(k, 0) + 1
        i = f'r-{k}' + (f'-{seen[k]}' if seen[k] > 1 else '')
        more = ''
        if k == shift[0]:   # app.js says in the popover what this verse is in the Hebrew, and lets the note go back to it
            more = f' data-at="{f"{n}:{verse}" if verse else "title"}"' + (f' data-h="{shift[1][verse]}"' if shift[1][verse] else '')
        return i, f'<a id="{i}" href="#fn-{k}" data-n="{k}"{own}{more}>{num[k]}</a>'
    sups = lambda ks: ''.join(f'<sup class="fn">{marker(k)[1]}</sup>' for k in ks)

    if n == 1:
        head = f'<h1 class="book">{esc(b["n"])}{sups(d.get("title_refs") or [])}</h1>'
        if d.get('sub'): head += f'<p class="sub">{esc(d["sub"][0])}{sups(d["sub"][1] or [])}</p>'
    else:
        head = f'<h1 class="book">{esc(b["n"])} {n}</h1>'

    at = {}     # note -> [(verse its marker is in, the marker's id)]
    ids = set()
    his = {int(x.split(':')[1]) for x in d.get('his', []) if x.split(':')[0] == str(n)} if L is EN else ()     # Darwin's own verses in a book of Claude's; his English only
    def text(h):
        def token(m):
            nonlocal verse
            if m.group(3):      # a lettered note: its marker is #r-t<letter>, its note #fn-t<letter>
                k = 't' + m.group(3)
                at.setdefault(k, []).append((verse, f'r-{k}'))
                return f'<sup class="fn tn"><a id="r-{k}" href="#fn-{k}" data-n="{k}">{m.group(3)}</a></sup>'
            if m.group(1):
                verse = int(m.group(1))
                # a few verse numbers stand twice in Darwin's printed text (Matthew 21:26); the first is the one links go to
                i = '' if verse in ids else f' id="{verse}"'
                ids.add(verse)
                return f'<span class="v{" his" if verse in his else ""}"{i}>'
            i, a = marker(int(m.group(2)))
            at.setdefault(same.get(int(m.group(2)), int(m.group(2))), []).append((verse, i))
            return a
        return re.sub(f'{VERSE.pattern}|{MARKER.pattern}|{LETTERED.pattern}', token, h)
    body, big = '', False
    for p in ch['paras']:
        if p['t'] == 'h': body += f'<p class="h">{text(p["h"])}</p>'; continue
        if not big:
            # a chapter that opens with poetry gets the big number too (class "pc" makes room for the poem's hanging indent)
            body += f'<span class="chnum{" pc" if p["t"] == "poem" else ""}" aria-hidden="true">{n}</span>'; big = True
        if p['t'] == 'poem': body += '<div class="poem">' + ''.join(f'<div>{text(l)}</div>' for l in p['l']) + '</div>'
        else: body += f'<p>{text(p["h"])}</p>'

    def note(k, h, mark=None):
        # "footnote for <Leviticus 17:7>": the word "footnote" links to that verse's footnotes, the reference to the verse
        h = L.footnote_word.sub(lambda m: f'<a class="ref" href="#{m.group(3)}~fn">{m.group(1)}</a>{m.group(2)}', h)
        h = links(h, here, L)
        # "back to 2:16" at the end of each note (Daniel 2026-12-20): the verse of every marker that points to it. Two in
        # one verse are told apart by letter: "4:1a, 4:1b"
        ms = at.get(k)
        if ms and k == shift[0]:   # one link for all of them; it becomes the verse the reader came from (app.js)
            h += (f' <span class="fnback">{L.back} <a class="fb" href="#{ms[0][1]}" data-back="{k}" data-all>'
                  f'{n}:{heb_shift.span([v for v, _ in ms if v])}</a></span>')
        elif ms:
            vs = [v for v, _ in ms]; out = []
            for j, (v, i) in enumerate(ms):
                lab = f'{n}:{v}' if v else L.title if s == 'psalms' else L.text
                if vs.count(v) > 1: lab += 'abcdefghij'[vs[:j].count(v)]
                out.append(f'<a class="fb" href="#{i}" data-back="{k}" data-i="{j}">{lab}</a>')
            h += f' <span class="fnback">{L.back} {", ".join(out)}</span>'
        return f'<li id="fn-{k}"><a class="n" href="#r-{k}" data-back="{k}">{mark or num[k]}</a><div>{h}</div></li>'
    notes = ''
    if shown or ch.get('tnotes'):
        notes = f'<section class="notes" aria-label="{L.footnotes}">'
        if shown: notes += f'<h3>{L.notes_title(b, n)}</h3><ol>' + ''.join(note(k, h) for k, h in shown) + '</ol>'
        # the translator's own notes, under their letters, after Darwin's
        if ch.get('tnotes'):
            notes += (f'<h3 class="tn">{L.lettered_title(b, n)}</h3><ol class="tn">'
                      + ''.join(note('t' + k, h, k) for k, h in ch['tnotes']) + '</ol>')
        notes += '</section>'

    to = lambda x: L.near(f'{x[0]["s"]}-{x[1]}', here)
    nav = ('<nav class="pn">' + (f'<a href="{to(prev)}">← {esc(prev[0]["n"])} {prev[1]}</a>' if prev else '<span></span>')
           + f'<a href="../">{L.all_chapters}</a>'
           + (f'<a href="{to(next_)}">{esc(next_[0]["n"])} {next_[1]} →</a>' if next_ else '<span></span>') + '</nav>')
    # "We love correction", as at the end of the articles (Daniel 2026-12-23); My Notes leaves it out of the page's text
    root = '../../' + '../' * L.folder.count('/')
    love = L.correction(root, L.near('proverbs-12-1', here), b).strip()
    main = (f'<div class="read"><p class="crumbs"><a href="{root}{L.books[0]}">{L.books[1]}</a> / <span><a href="../">{esc(b["n"])}</a> {n}</span></p>'
            f'{L.label(b, d, n)}{head}<article class="chapter" data-page="{L.key}{s}-{n}">{body}</article>{nav}{love}{notes}</div>')
    rel = ''.join(f'<link rel="{r}" href="{to(x)}">\n' for r, x in (('prev', prev), ('next', next_)) if x)
    return page(f'{L.folder}{L.slug(s)}/{n}', f'{b["n"]} {n}', L.about_chapter(b, cut(opening(ch, L), 190)), main, ('app.js', 'share.js', 'mine.js'), rel, L)


def book(b, d, L=EN):
    s = b['s']
    sub = re.sub(r'\d+$', '', b.get('sub') or '')
    if sub: sub = f'<p class="sub">{esc(sub)}</p>'
    rows = ''
    # Chapter list (Daniel 2026-12-19): number, the chapter's first words, verse count
    for ch in d['chapters']:
        w = opening(ch, L).split(' ')
        words = re.sub(r'[,;:.]$', '', ' '.join(w[:16])) + '…' if len(w) > 16 else ' '.join(w)
        last = max([int(v) for p in ch['paras'] for v in VERSE.findall(para(p))], default=0)
        rows += f'<a href="{ch["n"]}/"><span>{ch["n"]}</span><em>{esc(words)}</em><small>{L.verses(last) if last else ""}</small></a>'
    root = '../' + '../' * L.folder.count('/')
    main = (f'<div class="read bookpg" data-page="{L.key}{s}"><p class="crumbs"><a href="{root}{L.books[0]}">{L.books[1]}</a> / <span>{esc(b["n"])}</span></p>'
            f'<h1 class="book">{esc(b["n"])}</h1>{sub}{L.label(b, d)}'
            f'<nav class="chs chrows" aria-label="{L.chapters}">{rows}</nav><div class="intro">{links(L.how(b, d), (s,), L)}</div></div>')
    return page(f'{L.folder}{L.slug(s)}', b['n'], L.about_book(b), main, ('share.js', 'mine.js'), L=L)


def book_list(books):
    def row(b):
        sub = re.sub(r'\d+$', '', b.get('sub') or '') or LIST_SUB.get(b['n'], '')
        return (f'<a class="bk {"d" if b["d"] else "c"}" href="../{b["s"]}/"><span class="n">{esc(b["n"])}</span><em>{esc(sub)}</em><i></i>'
                f'<small>{"" if b["d"] else "Claude · "}{b["c"]} ch.</small></a>')
    part = lambda t: ''.join(row(b) for b in books if b['t'] == t)
    return (f'<h2 class="t" id="ot">Old Testament</h2><div class="blist">{part("ot")}</div>'
            f'<h2 class="t" id="nt">New Testament</h2><div class="blist">{part("nt")}</div>')


KEPT = re.compile(r'<!--lp-->.*?<!--/lp-->\n?', re.S)   # link preview tags, written by tools/link_previews.py
def write(path, s):
    """Write a page unless it already says the same; the link preview tags and ?v= stamps other tools add are kept."""
    f = os.path.join(D, path, 'index.html')
    old = open(f, encoding='utf-8').read() if os.path.isfile(f) else ''
    if re.sub(r'\?v=[0-9a-f]+', '', KEPT.sub('', old)) == s: return 0
    m = KEPT.search(old)
    if m: s = s.replace('</head>', m.group(0) + '</head>', 1)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf-8').write(s)
    return 1


def fill(path, pattern, new):
    """Replace the generated part of a file kept by hand."""
    f = os.path.join(D, path); s = open(f, encoding='utf-8').read()
    t, k = re.subn(pattern, lambda m: new, s, flags=re.S)
    if k != 1: sys.exit(f'{path}: the part tools/pages.py writes is missing')
    if t == s: return 0
    open(f, 'w', encoding='utf-8').write(t)
    return 1


def build():
    """Returns the number of pages written."""
    books = json.load(open(f'{D}/data/books.json', encoding='utf-8'))
    order = [(b, n) for b in books for n in range(1, b['c'] + 1)]
    k = i = 0
    for b in books:
        d = heb_shift.shared(json.load(open(f'{D}/data/{b["s"]}.json', encoding='utf-8')), b['d'])
        assert [c['n'] for c in d['chapters']] == list(range(1, b['c'] + 1)), b['s']
        k += write(b['s'], book(b, d))
        for ch in d['chapters']:
            k += write(f'{b["s"]}/{ch["n"]}', chapter(b, d, ch, order[i - 1] if i else None, order[i + 1] if i + 1 < len(order) else None))
            i += 1
    k += fill('english/index.html', r'<!--books-->.*?<!--/books-->', f'<!--books-->{book_list(books)}<!--/books-->')
    names = json.dumps({b['s']: [b['n'], b['c'], int(b['d'])] for b in books}, ensure_ascii=False, separators=(',', ':'))
    k += fill('refs.js', r'const BOOKS = \{.*?\};', f'const BOOKS = {names};')
    return k


if __name__ == '__main__':
    print('Scripture pages written:', build())
