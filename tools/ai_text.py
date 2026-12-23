"""Build one plain-text file of all of God's Holy Word with its footnotes, for loading into an AI.

Usage: python3 -I tools/ai_text.py <website clone> <bible.json> <darwin-editions html dir> <out.txt> [--darwin-only]

Source of text and notes: the website's docs/data/<book>.json.
Hebrew that the website shows as images (sprites) in Darwin's notes is put back as Unicode
from the Discord bot's bible.json (glyph-recovered Hebrew), aligned with darwin-editions' align.py.
Darwin's wording is not changed: only markup is turned into plain text.
"""
import json, re, sys, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ai_align import align, SPRITE
import addresses

SITE_URL = 'https://holygods.org/'
args = [a for a in sys.argv[1:] if not a.startswith('--')]
DARWIN_ONLY = '--darwin-only' in sys.argv
REPO, BIBLE, EDHTML, OUT = args
DATA = os.path.join(REPO, 'docs', 'data')
BOOKS = json.load(open(os.path.join(DATA, 'books.json')))
BJ = json.load(open(BIBLE))
STATS = {'sprites_unicode': 0, 'sprites_left': 0, 'notes': 0, 'verses': 0}
LEFT = []

def edition_note(slug, n):
    p = os.path.join(EDHTML, slug + '.html')
    if not os.path.exists(p): return None
    m = re.search(r'<li id="fn%d" value="%d">(.*?)</li>' % (n, n), open(p, encoding='utf-8').read(), re.S)
    if not m: return None
    t = re.sub(r'<a href="#r\d+" class="back">.*?</a>', '', m.group(1))
    return html.unescape(re.sub(r'<[^>]+>', '', t))

def unsprite(h, book, slug, n):
    """Replace the sprite images in a Darwin note with Unicode Hebrew."""
    if 'class="hx"' not in h: return h
    cands = [BJ['notes'].get(book, {}).get(str(n)), edition_note(slug, n)]
    mp = None
    for mine in cands:
        if mine is None: continue
        mp = align(h, mine)
        if mp is not None and all(re.search('[\u0590-\u05ff]', mp[i]) for i, s in enumerate(SPRITE.findall(h)) if 'class="hx"' in s):
            break
    k = iter(range(10 ** 6))
    if mp is None or not all(re.search('[\u0590-\u05ff]', mp.get(i, '')) for i, s in enumerate(SPRITE.findall(h)) if 'class="hx"' in s):
        whole = BJ['notes'].get(book, {}).get(str(n))
        if whole is not None:
            strip = lambda t: re.sub(r'[\W_]+', '', re.sub(r'[\u0590-\u05ff]+', '', t))
            a = strip(re.sub(r'<[^>]+>', '', h)); bb = strip(re.sub(r'\]\([^)]*\)', '', whole))
            import difflib
            if difflib.SequenceMatcher(None, a, bb, autojunk=False).ratio() >= 0.97:
                STATS['whole_note_from_bot'] = STATS.get('whole_note_from_bot', 0) + 1
                STATS['sprites_unicode'] += h.count('class="hx"')
                return '\x03' + whole
    def sub(m):
        i = next(k); s = m.group(0)
        if 'class="hx"' not in s: return s
        if mp is not None and re.search('[\u0590-\u05ff]', mp.get(i, '')):
            STATS['sprites_unicode'] += 1
            return mp[i]
        STATS['sprites_left'] += 1; LEFT.append((book, n))
        return '[Hebrew word printed as an image in the book]'
    return SPRITE.sub(sub, h)

def site_link(href):
    if href.startswith('http'): return href
    return SITE_URL + href.lstrip('/')

def txt(h, fnmap=None):
    """Website HTML -> plain text. fnmap renumbers footnote markers."""
    if h.startswith('\x03'):   # a note taken whole from bible.json (markdown)
        t = re.sub(r'\\([*_~|`\\\[\]])', r'\1', h[1:])
        return re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'\1 <\2>', t).strip()
    h = re.sub(r'<a class="back"[^>]*>.*?</a>', '', h)
    if fnmap is not None:
        h = re.sub(r'<sup class="fn"><a data-n="(\d+)">\d+</a></sup>', lambda m: '[%d]' % fnmap[int(m.group(1))], h)
    h = re.sub(r'<span class="v"[^>]*>.*?</span>\s*', '', h)
    h = re.sub(r'<sup>(.*?)</sup>', r'\1', h)
    h = re.sub(r'<br\s*/?>', '\n', h)
    h = re.sub(r'</?b>', '**', h)
    h = re.sub(r'</?i>', '*', h)
    h = h.replace('****', '')
    def link(m):
        href, inner = m.group(1), re.sub(r'<[^>]+>', '', m.group(2))
        if href.startswith('../'): href = SITE_URL + href[3:]      # a link on the About page
        if href.startswith('#') or addresses.is_scripture(href): return inner   # Scripture reference: the reference itself is the text
        return '%s \x01%s\x02' % (inner, site_link(href))
    h = re.sub(r'<a [^>]*?href="([^"]*)"[^>]*>(.*?)</a>', link, h, flags=re.S)
    h = re.sub(r'<dt>(.*?)</dt><dd>(.*?)</dd>', r'\n\1: \2', h)
    h = re.sub(r'</p>\s*<p>', '\n\n', h)
    h = re.sub(r'<h2[^>]*>(.*?)</h2>', r'\n\n\1\n', h)
    h = re.sub(r'<[^>]+>', '', h)
    h = html.unescape(h).replace('\x01', '<').replace('\x02', '>')
    h = re.sub(r'[ \t]+', ' ', h)
    h = re.sub(r' *\n *', '\n', h)
    return h.strip()

def wrap_note(label, t):
    lines = t.split('\n')
    return '\n'.join([label + ' ' + lines[0]] + ['    ' + l for l in lines[1:] if l.strip()])

def about_text():
    """Darwin's preface and translation notes, from the About page."""
    page = open(os.path.join(REPO, 'docs', 'about', 'index.html'), encoding='utf-8').read()
    m = re.search(r'<h1 class="book">About this site</h1>\s*(?:<p>The <a href="\.\./#welcome">.*?</p>)?(.*?)<h2 class="t">Appendix</h2>', page, re.S)
    if not m: sys.exit('ai_text.py: the preface was not found in docs/about/index.html')
    return txt(m.group(1))

def verses_of(h):
    """Split paragraph/line HTML into [(verse or None, html)]; None = text before the first verse mark."""
    parts = re.split(r'(<span class="v" id="v\d+">\d+</span>)', h)
    out = [(None, parts[0])] if parts[0].strip() else []
    for i in range(1, len(parts), 2):
        out.append((int(re.search(r'>(\d+)<', parts[i]).group(1)), parts[i + 1]))
    return out

def render_book(b, out):
    d = json.load(open(os.path.join(DATA, b['s'] + '.json'), encoding='utf-8'))
    name, darwin = d['name'], d['src'] == 'darwin'
    who = ("Darwin Fish (God's Holy Word, A Translation with Footnotes)" if darwin else
           "Claude (an AI made by Anthropic), written in the style of Darwin Fish's translation. "
           "NOT Darwin Fish's translation; not reviewed or approved by him")
    short = 'Darwin Fish' if darwin else "Claude's rendering, not Darwin Fish's"
    out.append('\n\n' + '#' * 72)
    out.append('BOOK: %s' % name)
    out.append('TRANSLATOR: %s' % who)
    out.append('#' * 72 + '\n')
    allnotes = {}
    for ch in d['chapters']:
        for n, h in ch['notes']:
            allnotes[n] = unsprite(h, name, b['s'], n) if darwin else h
    # title and subtitle with their notes
    title_refs = list(d.get('title_refs') or [])
    sub = d.get('sub')
    sub_refs = list(sub[1]) if sub else []
    tnotes = title_refs + sub_refs
    tmap = {n: i + 1 for i, n in enumerate(tnotes)}
    line = 'Title: %s' % name + ''.join('[%d]' % tmap[n] for n in title_refs)
    out.append(line)
    if sub: out.append('Subtitle: %s' % txt(sub[0]) + ''.join('[%d]' % tmap[n] for n in sub_refs))
    if tnotes:
        out.append('\nFootnotes to the title of %s (%s):' % (name, short))
        for n in tnotes:
            out.append(wrap_note('[%d]' % tmap[n], txt(allnotes[n]))); STATS['notes'] += 1
    if d.get('intro'):
        out.append("\nIntroduction to Claude's rendering of %s:\n" % name)
        out.append(txt(d['intro']))
    for ch in d['chapters']:
        c = ch['n']
        notes = [n for n, _ in ch['notes'] if n not in tmap]
        fmap = {n: i + 1 for i, n in enumerate(notes)}
        fmap.update(tmap)
        out.append('\n=== %s %d (%s) ===\n' % (name, c, short))
        cur = None
        for p in ch['paras']:
            if p['t'] == 'h':
                out.append('[Heading: %s]' % txt(p['h'], fmap)); continue
            lines = p['l'] if p['t'] == 'poem' else [p['h']]
            for li, lh in enumerate(lines):
                for v, seg in verses_of(lh):
                    t = txt(seg, fmap)
                    if not t and v is None: continue
                    if v is not None:
                        cur = v; STATS['verses'] += 1
                        out.append('%s %d:%d %s' % (name, c, v, t))
                    elif p['t'] == 'poem' and li > 0:
                        out.append('    ' + t)
                    else:
                        out.append('%s %d:%d (continued) %s' % (name, c, cur, t))
            out.append('')
        if notes:
            out.append('Footnotes to %s %d (%s):' % (name, c, short))
            for n in notes:
                out.append(wrap_note('[%d]' % fmap[n], txt(allnotes[n]))); STATS['notes'] += 1

HEADER = """GOD'S HOLY WORD
A Translation with Footnotes
Plain-text edition for loading into an AI or other software
Generated {date} from https://holygods.org

WHO WROTE WHAT (read this first)
- DARWIN FISH translated Genesis through 2 Kings (from the Hebrew) and Matthew through Romans
  (from the Greek Majority Text), with all the footnotes in those books. This is his translation,
  "God's Holy Word, A Translation with Footnotes" (Copyright (c) 2024 by Darwin Fish), from the
  October 28, 2026 editions of both volumes.
{claude_line}
- Every book below starts with a "TRANSLATOR:" line, and every chapter heading and footnote list
  names its translator again, so the author is never in doubt.

Permission and contact (from Darwin Fish's book): "This book or parts thereof may be reproduced in
any form so long as it is faithful to the text, and author and his contact information are included."
Contact: Darwin Fish, P. O. Box 130, Moodys, OK 74444, USA. 1-800-HOW-TRUE.
www.atruechurch.info . www.800howtrue.com

HOW THIS FILE IS LAID OUT
- Each book begins with a line of # signs, then "BOOK:", "TRANSLATOR:", the title and its footnotes.
- Each chapter begins with a line like "=== Genesis 1 (Darwin Fish) ===".
- Each verse is on its own line and starts with its full reference, e.g. "Genesis 1:2 And the earth was formless[6] ...".
  A blank line marks a paragraph break. "(continued)" marks a verse that runs on into a new paragraph.
  In poetry, each verse line after the first is indented by four spaces.
- Footnote markers are numbers in square brackets, e.g. [3]. They start again at 1 in every chapter.
  The footnotes follow each chapter under "Footnotes to <Book> <chapter>".
- Hebrew and Greek are Unicode text. Hebrew is stored in logical (reading) order.
- *Asterisks* mark italics and **double asterisks** mark bold, as in the printed footnotes.
- Scripture references in footnotes are plain text; the verses they name are in this translation.
- Links are written as <https://...>. Articles by Darwin Fish point to their copies on holygods.org
  (originals at atruechurch.info).

VERSES JOINED IN DARWIN FISH'S BOOK
In these places the printed book gives no separate number to a verse; its words are part of the
verse before it, and are kept that way here:
{merged}

ABOUT DARWIN FISH'S TRANSLATION (from holygods.org)

{about}

{claude_about}
"""

CLAUDE_LINE = """- CLAUDE (an AI made by Anthropic) wrote the renderings of the other books, 1 Chronicles through
  Malachi and 1 Corinthians through Revelation, with their footnotes, following the conventions of
  Darwin Fish's translation as closely as possible. THESE ARE NOT DARWIN FISH'S TRANSLATION. He has
  not reviewed or approved them, and they must never be quoted or cited as his work."""
CLAUDE_ABOUT = """ABOUT CLAUDE'S RENDERINGS

The books Darwin has not yet translated (1 Chronicles through Malachi, and 1 Corinthians through
Revelation) are Claude's renderings, written to follow the conventions of his translation as closely as
possible: the Hebrew and Greek word order, "Gods" for אֱלֹהִים, "Yehvah," "Joshua," lowercase pronouns for
God, and footnotes on the original words in his manner. Each book opens with a note on how it was made.
They are not Darwin Fish's translation and should not be quoted as his work."""

def main():
    import datetime
    out = []
    books = [b for b in BOOKS if b.get('d') or not DARWIN_ONLY]
    per = {}
    for b in books:
        mark = len(out); render_book(b, out); per[b['s']] = (b, out[mark:])
    order = {b['n']: i for i, b in enumerate(BOOKS)}
    def key(k):
        bk, cv = k.rsplit(' ', 1); c, v = cv.split(':'); return (order[bk], int(c), int(v))
    merged = '\n'.join('- %s is within %s %s' % (k, k.rsplit(' ', 1)[0], v) for k, v in sorted(BJ['merged'].items(), key=lambda kv: key(kv[0])))
    head = HEADER.format(date=datetime.date.today().isoformat(),
                         claude_line=CLAUDE_LINE if not DARWIN_ONLY else
                         "- This file holds only Darwin Fish's books.",
                         about=about_text(), merged=merged, claude_about=CLAUDE_ABOUT if not DARWIN_ONLY else '')
    contents = 'CONTENTS\n' + '\n'.join('- %s (%s)' % (b['n'], 'Darwin Fish' if b.get('d') else "Claude's rendering") for b in books)
    text = head.rstrip() + '\n\n' + contents + '\n' + '\n'.join(out).rstrip() + '\n\n[End of file]\n'
    text = re.sub(r'\n{3,}', '\n\n', text)
    open(OUT, 'w', encoding='utf-8').write(text)
    # one file per book, each with the short header (who wrote what, permission, layout)
    bydir = os.path.splitext(OUT)[0] + '-by-book'
    os.makedirs(bydir, exist_ok=True)
    short = head.split('ABOUT DARWIN FISH')[0].split('VERSES JOINED')[0].rstrip()
    for i, b in enumerate(books):
        _, lines = per[b['s']]
        bt = short + '\n\nThis file holds one book: %s.\n' % b['n'] + '\n'.join(lines).rstrip() + '\n\n[End of file]\n'
        open(os.path.join(bydir, '%02d-%s.txt' % (i + 1, b['s'])), 'w', encoding='utf-8').write(re.sub(r'\n{3,}', '\n\n', bt))
    print(STATS, 'left:', LEFT[:20], 'bytes', len(text.encode()))

main()
