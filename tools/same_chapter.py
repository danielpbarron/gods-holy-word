"""Within one paragraph of our own, a reference to the chapter that the reference just before it names reads "verse 27".

Daniel, 2026-12-31, on "(Genesis 18:27)" standing two sentences after "(Genesis 18:25)" in one paragraph of
claude/basedcamp/being-tested: "since it's the same chapter as the last quote, and since it is in the same paragraph,
you can say 'verse 27'".

tools/cachebust.py runs apply_all() over docs/claude/ each time (references are made into links only when a page is
written, so this is done afterwards, on the finished page, like tools/scripture_bold.py), and

    python3 tools/same_chapter.py          does the same by itself (run again: no change)
    python3 tools/same_chapter.py --list   prints every place, changing nothing

The rule. A reference written in full, "Genesis 18:27" or "Genesis 18:27-28", becomes "verse 27" or "verses 27-28"
when the reference before it IN THE SAME PARAGRAPH is to the same book and chapter. The link stays as it was, so the
words still lead to the verse. The full reference is kept
  - at the first reference of every paragraph (a new paragraph or a quote block begins anew),
  - when a reference to another chapter stands between,
  - inside quotation marks (somebody's words are not ours to shorten),
  - in a list of references ("Leviticus 18:3; Leviticus 18:22": nothing but a comma, a semicolon or "and" between),
  - when a book and chapter are named in plain words between the two ("... and Malachi 1: ..."), since "verse 13"
    could then be read of that chapter,
  - when a chapter and verse of the same book follow it without the book's name ("Genesis 18:22; 19:1"), which lean
    on the name,
  - in block quotes, headings, tables, lists and the notes that come with a verse from the translation.
A paragraph here is a plain <p> of the article's body, or a note of our own (<p data-own="1">).
Further verses of the chapter that follow it make it "verses": "(verses 8, 19-22)".
Only the words inside <a class="ref"> change, between a full reference and "verse(s) n". The words are worked out
anew from the link each time, so a place that an earlier run shortened and that should be full is made full again.
"""
import glob, html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(HERE, '..', 'docs')
sys.path.insert(0, HERE)
import scripture_bold                        # stretches(): the article's body and each note of our own

TAG = re.compile(r'(<[^>]+>)')
HREF = re.compile(r'/([a-z0-9-]+)/(\d+)/(?:#(\d+))?(?:~[a-z]+)?$')
FULL = re.compile(r'^(?:[1-3] )?[A-Z][A-Za-z]+(?: of [A-Z][a-z]+)? (\d+):(\d+)(?:([-\u2013])(\d+))?$')
ONE_CHAPTER = re.compile(r'^(?:Obadiah|Philemon|Jude|2 John|3 John) (\d+)(?:([-\u2013])(\d+))?$')
SHORT = re.compile(r'^[Vv]erses? (\d+)(?:([-\u2013])(\d+))?$')
ONE = {'obadiah', 'philemon', 'jude', '2-john', '3-john'}
SEP = re.compile(r'^\s*(?:[;,]|,?\s+and)\s+$')
SKIP = re.compile(r'<(/?)(blockquote|h[1-6]|figure|table|ul|ol|aside|script|style|svg|sup)\b')
BOOKS = ("Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|Samuel|Kings|Chronicles|Ezra|Nehemiah|Esther|Job|"
         "Psalms?|Proverbs|Ecclesiastes|Song of Songs|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|"
         "Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|Corinthians|"
         "Galatians|Ephesians|Philippians|Colossians|Thessalonians|Timothy|Titus|Philemon|Hebrews|James|Peter|Jude|Revelation")
NAMED = re.compile(r'\b(?:' + BOOKS + r')\s+\d')              # a chapter named in plain words, not as a link
LIST = re.compile(r'^\s*(?:[;,]|,?\s*(?:and|or)|[;,]\s*(?:see also|see|compare|cf\.))\s*$')
NO_CAP = ('cf.', 'e.g.', 'i.e.', 'viz.', 'vs.', 'v.', 'vv.', 'Cf.', 'etc.')


def _inside_quote(text):
    """Does this text (of the paragraph so far) end inside quotation marks?"""
    return text.count('"') % 2 == 1 or text.count('\u201c') > text.count('\u201d')


def _starts_sentence(text):
    t = text.rstrip()
    if not t: return True
    if t.endswith(NO_CAP): return False
    return t[-1] in '.?!' or t[-2:] in ('."', '?"', '!"', '.)', '.\u201d', '?\u201d', '!\u201d')


def _name(slug):
    """The book's name as a reference has it, from its folder on the site."""
    if slug == 'psalms': return 'Psalm'
    return ' '.join(w if w in ('of',) or w.isdigit() else w.capitalize() for w in slug.split('-'))


def shorten(s, whole=False, found=None):
    """One stretch of a page. whole=True: the stretch is one paragraph (a note of our own)."""
    out, skip, in_p, last, sofar, since, i = [], 0, whole, None, '', '', 0
    toks = TAG.split(s)
    while i < len(toks):
        tok = toks[i]
        if not tok.startswith('<'):
            out.append(tok)
            if in_p and not skip: sofar += html.unescape(tok); since += html.unescape(tok)
            i += 1; continue
        m = SKIP.match(tok)
        if m:
            skip += -1 if m.group(1) else 1
            out.append(tok); i += 1; continue
        if not whole and re.match(r'<p>$', tok) and not skip:
            in_p, last, sofar, since = True, None, '', ''
        elif not whole and re.match(r'</?(p|li|td|th|div|section|dd|dt|tr)\b', tok):
            in_p, last, sofar, since = False, None, '', ''
        a = re.match(r'<a class="ref" href="([^"]*)"[^>]*>$', tok)
        if a and i + 2 < len(toks) and toks[i + 2] == '</a>' and not toks[i + 1].startswith('<'):
            h = HREF.search(a.group(1)); text = toks[i + 1]; new = text
            if '~fn' in a.group(1):          # the word "footnote", linked to a verse's notes: not a reference
                out += [tok, text, '</a>']
                if in_p and not skip: sofar += html.unescape(text); since += html.unescape(text)
                i += 3; continue
            where = (h.group(1), h.group(2)) if h else None
            plain = html.unescape(text); v = None      # v: (verse, dash, end) when the words are a plain reference to this verse
            if h and h.group(3):
                f = FULL.match(plain); o = ONE_CHAPTER.match(plain); sh = SHORT.match(plain)
                if f and f.group(1) == h.group(2) and f.group(2) == h.group(3): v = f.group(2), f.group(3), f.group(4)
                elif o and h.group(1) in ONE and o.group(1) == h.group(3): v = o.group(1), o.group(2), o.group(3)
                elif sh and sh.group(1) == h.group(3): v = sh.group(1), sh.group(2), sh.group(3)
            if v and in_p and not skip:
                sep, nxt, nxt_text = (toks[i + 3:i + 6] + ['', '', ''])[:3]
                na = re.match(r'<a class="ref" href="([^"]*)"[^>]*>$', nxt); nh = HREF.search(na.group(1)) if na else None
                follows = bool(nh and SEP.match(html.unescape(sep)) and nh.group(1) == h.group(1))
                chapter_tail = follows and re.match(r'\d+:\d+', nxt_text)                       # "; 19:1"
                verse_tail = follows and nh.group(2) == h.group(2) and re.match(r'\d+(?:[-\u2013]\d+)?$', nxt_text)   # ", 14"
                if (where == last and not _inside_quote(sofar) and not LIST.match(since) and not NAMED.search(since)
                        and not chapter_tail):
                    word = 'verses ' if (v[2] or verse_tail) else 'verse '
                    if _starts_sentence(sofar): word = word.capitalize()
                    new = word + v[0] + ((v[1] + v[2]) if v[2] else '')
                elif SHORT.match(plain):      # shortened by an earlier run, and it should be full
                    new = (_name(h.group(1)) + ' ' + (v[0] if h.group(1) in ONE else h.group(2) + ':' + v[0])
                           + ((v[1] + v[2]) if v[2] else ''))
                if new != text and found is not None: found.append((plain, new, sofar[-110:]))
            if in_p and not skip: last = where; since = ''
            out += [tok, new, '</a>']
            if in_p and not skip: sofar += html.unescape(text)
            i += 3; continue
        out.append(tok); i += 1
    return ''.join(out)


def mark(page, found=None):
    st = scripture_bold.stretches(page)
    for k in range(len(st) - 1, -1, -1):
        a, b = st[k]
        page = page[:a] + shorten(page[a:b], whole=k > 0, found=found) + page[b:]
    return page


def _words(page):
    """The page with the words of every reference link left out: what must not change."""
    return re.sub(r'(<a class="ref" [^>]*>)[^<]*(</a>)', r'\1\2', page)


def apply_all(say=False, write=True):
    n = 0
    for p in sorted(glob.glob(os.path.join(DOCS, 'claude', '**', 'index.html'), recursive=True)):
        old = open(p, encoding='utf-8').read(); found = []
        new = mark(old, found)
        if new != old:
            assert _words(new) == _words(old), p
            n += 1
            if write: open(p, 'w', encoding='utf-8').write(new)
            if say:
                print('==', scripture_bold.slug_of(p), len(found))
                for was, now, before in found: print('   ', was, '=>', now, '|', before.replace('\n', ' ')[-90:])
    return n


if __name__ == '__main__':
    print(apply_all(say=True, write='--list' not in sys.argv), 'pages', 'would change' if '--list' in sys.argv else 'changed')
