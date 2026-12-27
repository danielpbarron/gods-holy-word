import re as _re_mod
# Shared helpers for Claude's articles answering Based Camp episodes (docs/claude/basedcamp/<name>/).
# Each episode quote is copied from the episode's Substack transcript and links to the place it is found there
# (a text-fragment link). Pages sit one folder deeper than other Claude articles, so links get one more ../.
import os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common
from bc_times import timed

EP = [None]
def episode(slug): EP[0] = 'https://basedcamppodcast.substack.com/p/' + slug; return EP[0]
def at(words):
    if isinstance(words, tuple): return timed(EP[0] + '#:~:text=' + ','.join(urllib.parse.quote(w, safe='') for w in words))
    return timed(EP[0] + '#:~:text=' + urllib.parse.quote(words, safe=''))
def bc(text, who=None, words=None):
    """A block quotation of the episode (who = the speaker, if named), linked to the place in its transcript."""
    label = f'{who}, Based Camp' if who else 'Based Camp'
    return f'<blockquote class="tp"><p>{text} (<a href="{at(words or text)}">{label}</a>)</p></blockquote>'
def bq(text, words=None):
    return f'"<a href="{at(words or text)}">{text}</a>"'
def A(page, name): return f'<a href="../../atc/{page}/">{name}</a>'
def C(page, name): return f'<a href="@@C/{page}/">{name}</a>'   # another Claude article
def BC(name, title): return f'<a href="@@BC/{name}/">{title}</a>'  # another Based Camp article


_BOOKS = "Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|1 Samuel|2 Samuel|1 Kings|2 Kings|1 Chronicles|2 Chronicles|Ezra|Nehemiah|Esther|Job|Psalms?|Proverbs|Ecclesiastes|Song of Songs|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|1 Corinthians|2 Corinthians|Galatians|Ephesians|Philippians|Colossians|1 Thessalonians|2 Thessalonians|1 Timothy|2 Timothy|Titus|Philemon|Hebrews|James|1 Peter|2 Peter|1 John|2 John|3 John|Jude|Revelation"
_REF = _re_mod.compile(r'(?<![\w-])(' + _BOOKS + r')\s+(\d+)(?::(\d+)(?:[-\u2013]\d+)?|([-\u2013])(\d+))?(?![\w:])')
_ONE_CH = {'Obadiah', 'Philemon', 'Jude', '2 John', '3 John'}

def _ref_sub(m):
    book, ch, v = m.group(1), m.group(2), m.group(3)
    if book == 'Psalm': book = 'Psalms'
    if book in _ONE_CH and not v:   # Jude 6, Jude 6-7: verses of the one chapter
        return f'<a class="ref" href="{common.site(book, 1, ch)}">{m.group(0)}</a>'
    if m.group(5):   # a chapter range such as Genesis 6-8: link each end
        first = m.group(0)[:m.start(4) - m.start(0)]
        return (f'<a class="ref" href="{common.site(book, ch)}">{first}</a>{m.group(4)}'
                f'<a class="ref" href="{common.site(book, m.group(5))}">{m.group(5)}</a>')
    return f'<a class="ref" href="{common.site(book, ch, v)}">{m.group(0)}</a>'

_TAIL = _re_mod.compile(r'(\s*(?:[;,]|,?\s+and)\s+)(\d+):(\d+)((?:[-–]\d+)?)(?![\w:])')

# A further verse of the same chapter ("Psalm 73:3, 12, 17"); a number that counts something ("13:23, 100 men") is left.
_VTAIL = _re_mod.compile(r'(\s*(?:,|,?\s+and)\s+)(\d{1,3})((?:[-\u2013]\d+)?)(?=\s*[),;.]|,?\s+and\s+\d)(?![\w:])')

_CTAIL = _re_mod.compile(r'(\s*(?:,|,?\s+and)\s+)(\d{1,3})(?![\w:])')

def _tails(text, sl, ch=None, last=None):
    """After a reference to book `sl` (chapter `ch`, ending at verse `last`), link the chapter:verse references that
    follow ("; 2:1, and 38:7") and the further verses of the same chapter (", 12, 17")."""
    out, pos = [], 0
    while sl:
        m = _TAIL.match(text, pos)
        if m:
            ch, v = m.group(2), m.group(3)
            out.append(m.group(1) + f'<a class="ref" href="../../#{sl}-{ch}-{v}">{ch}:{v}{m.group(4)}</a>')
            last = int(m.group(4)[1:] or v)
        else:
            m = _VTAIL.match(text, pos) if ch else None
            if not m or int(m.group(2)) <= last: break
            out.append(m.group(1) + f'<a class="ref" href="../../#{sl}-{ch}-{m.group(2)}">{m.group(2)}{m.group(3)}</a>')
            last = int(m.group(3)[1:] or m.group(2))
        pos = m.end()
    return ''.join(out), pos

def _linktext(text, sl):
    """Link references in a run of text; sl = book slug, chapter and last verse of a reference just before it, if any."""
    out, pos = [], 0
    head, pos = _tails(text, *(sl or (None,)))
    out.append(head)
    for m in _REF.finditer(text, pos):
        out.append(text[pos:m.start()]); out.append(_ref_sub(m)); pos = m.end()
        b = 'Psalms' if m.group(1) == 'Psalm' else m.group(1)
        if m.group(3) and b not in _ONE_CH:
            t, pos = _tails_from(text, pos, common.slug(b), m.group(2), int(_re_mod.search(r'\d+$', m.group(0)).group(0)))
            out.append(t)
        elif not m.group(3) and not m.group(5) and b not in _ONE_CH:   # Genesis 2 and 3
            while True:
                c = _CTAIL.match(text, pos)
                if not c or int(c.group(2)) > 150: break
                out.append(c.group(1) + f'<a class="ref" href="../../#{common.slug(b)}-{c.group(2)}">{c.group(2)}</a>'); pos = c.end()
    out.append(text[pos:])
    return ''.join(out)

def _tails_from(text, pos, *after):
    t, p = _tails(text[pos:], *after)
    return t, pos + p

def linkify(html):
    """Link plain Scripture references in the article's own prose (not inside links, quotes, headings or notes)."""
    out, skip, sl = [], 0, None
    for tok in _re_mod.split(r'(<[^>]+>)', html):
        if tok.startswith('<'):
            m = _re_mod.match(r'<(/?)(a|blockquote|h1|h2|h3|section|script|style|title|head)\b', tok)
            if m: skip += -1 if m.group(1) else 1
            r = _re_mod.match(r'<a class="ref" href="[^"]*#([a-z0-9-]+?)-(\d+)-(\d+)"', tok)
            if r: sl = r.group(1), r.group(2), int(r.group(3))
            elif not (m and m.group(1) and m.group(2) == 'a'): sl = None
            out.append(tok)
        else:
            out.append(tok if skip else _linktext(tok, sl))
            if not skip: sl = None
    return ''.join(out)

def finish(name, title, short, sub):
    common.write('basedcamp/' + name, title, "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish",
                 short, f'''Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; a footnote is kept only where it bears on the point. Quotations of the episode from its <a href="{EP[0]}">transcript</a>.''', sub=sub)
    p = f'{common.ROOT}/claude/basedcamp/{name}/index.html'
    s = linkify(open(p, encoding='utf-8').read()).replace('"../../', '"../../../').replace('"@@C/', '"../../').replace('"@@BC/', '"../')
    open(p, 'w', encoding='utf-8').write(s)

def darwin_text(book, ch, v, start, end, ref):
    """Darwin's text from `start` up to (not including) `end`, for passages the edition HTML gives no verse ids
    (e.g. chapters with [1H2] English/Hebrew verse markers). Footnotes go in the end list like darwin()."""
    import re as _re
    from bs4 import BeautifulSoup
    s = ed.doc(ed.SLUG[book]); a = s.index(start); b = s.index(end, a)
    soup = BeautifulSoup(s[a:b], 'html.parser')
    html = _re.sub(r'\s*\[\d+H\d+\]\s*', ' ', str(soup)).strip()
    for sup in soup.find_all('sup'):
        n = _re.sub(r'\D', '', sup.find('a').get('href', ''))
        common.NOTE_ID[0] += 1; nid = k = common.NOTE_ID[0]
        html = _re.sub(rf'<sup class="fn"><a href="#fn{n}" id="r{n}">{n}</a></sup>',
                       f'</b><sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(k)}</a></sup><b>', html, count=1)
        li = ed.note(book, n); site_links(li)
        common.ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(k)}</a><div><p>{li.decode_contents().strip()}</p></div></li>')
    q = f'<blockquote><p><b>{html}</b> (<a class="ref" href="{site(book, ch, v)}">{ref}</a>)</p>'
    return q.replace('<b></b>', '').replace('<b> </b>', ' ') + '</blockquote>'
