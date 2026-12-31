# Shared helpers for Claude's articles answering episodes of The Fallen State (Jesse Lee Peterson),
# at docs/claude/fallenstate/<name>/. The show publishes no transcripts, so quotations come from Claude's own
# Whisper transcription of each episode's audio (/mnt/project-files/fallenstate/transcripts/<num>.json);
# each quotation links to that moment in the episode's audio (#t=seconds). Quotes are checked against the transcript.
import re as _re_mod
import os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common

TR_DIR = os.environ.get('FS_TRANSCRIPTS', '/mnt/project-files/fallenstate/transcripts/')
EP = [None, '', [], None]   # audio url, transcript text, [(offset, start seconds)], title
def episode(num):
    import json
    d = json.load(open(f'{TR_DIR}{num}.json'))
    text, offs = '', []
    for start, seg in d['segments']:
        if text: text += ' '
        offs.append((len(text), start)); text += seg
    EP[0] = d['url'].replace('http://', 'https://'); EP[1] = text; EP[2] = offs; EP[3] = d['title']
    return EP[0]
def at(words):
    i = EP[1].find(words)
    if i < 0: raise ValueError('not in transcript: ' + words)
    t = max(s for o, s in EP[2] if o <= i)
    return f'{EP[0]}#t={int(t)}'
def stamp(words):
    t = int(at(words).rsplit('=', 1)[1]); return f'{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}' if t >= 3600 else f'{t // 60}:{t % 60:02d}'
def fs(text, who=None, words=None):
    """A block quotation of the episode (who = the speaker, if named), linked to its moment in the audio."""
    label = f'{who}, The Fallen State' if who else 'The Fallen State'
    return f'<blockquote class="tp"><p>{text} (<a href="{at(words or text)}">{label}, {stamp(words or text)}</a>)</p></blockquote>'
def fq(text, words=None):
    return f'"<a href="{at(words or text)}">{text}</a>"'
def A(page, name): return f'<a href="../../atc/{page}/">{name}</a>'
def C(page, name): return f'<a href="@@C/{page}/">{name}</a>'   # another Claude article
def BC(name, title, sec=''): return f'<a href="@@C/basedcamp/{name}/{sec and "#" + sec}">{title}</a>'  # a Based Camp article
def FS(name, title): return f'<a href="@@FS/{name}/">{title}</a>'  # another Fallen State article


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

def updated(name):
    """Date the article's text last changed, for the byline (Daniel 2026-12-22: these articles need a date; like
    Piper's, it is the last update). Taken from the last commit of the article's own script, in Daniel's time zone;
    today when the script has changes not yet committed."""
    import subprocess, datetime, zoneinfo
    f = os.path.abspath(sys.argv[0]); d = os.path.dirname(f); tz = zoneinfo.ZoneInfo('America/Chicago')
    run = lambda *a: subprocess.run(['git', '-C', d, *a], capture_output=True, text=True).stdout.strip()
    ts = '' if run('status', '--porcelain', '--', f) else run('log', '-1', '--format=%ct', '--', f)
    t = datetime.datetime.fromtimestamp(int(ts), tz) if ts else datetime.datetime.now(tz)
    # not earlier than the date the page already has: a verse's wording can change without the script changing
    try: had = re.search(r'<span class="bp">([A-Z][a-z]+ \d+, \d{4})</span>', open(os.path.join(d, '../../docs/claude/fallenstate', name, 'index.html'), encoding='utf-8').read())
    except OSError: had = None
    if had: t = max(t.replace(tzinfo=None), datetime.datetime.strptime(had.group(1), '%B %d, %Y'))
    return f'{t:%B} {t.day}, {t.year}'

def finish(name, title, short, sub):
    common.write('fallenstate/' + name, title, "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish · " + updated(name),
                 short, f'''Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; a footnote is kept only where it bears on the point. Quotations of the episode are from Claude\'s own transcription of <a href="{EP[0]}">its audio</a> (the show publishes no transcript), each linked to its moment in the audio.''', sub=sub)
    p = f'{common.ROOT}/claude/fallenstate/{name}/index.html'
    s = linkify(open(p, encoding='utf-8').read()).replace('"../../', '"../../../').replace('"@@C/', '"../../').replace('"@@FS/', '"../')
    s = s.replace('href="atc/', 'href="../../../atc/')   # article links in Darwin's notes, written from the site's top page
    s = prune_notes(s)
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

DARWIN = set("Genesis Exodus Leviticus Numbers Deuteronomy Joshua Judges Ruth|1 Samuel|2 Samuel|1 Kings|2 Kings|Matthew Mark Luke John Acts Romans".replace('|', '~').replace(' ', '|').replace('~', '|').split('|')) | {'1 Samuel', '2 Samuel', '1 Kings', '2 Kings'}
def S(book, ch, v1, v2=None):
    """A block quotation of Scripture: Darwin's translation where it exists, otherwise Claude's rendering."""
    if book == 'Psalm': book = 'Psalms'
    if book in DARWIN: return darwin(book, ch, v1, v2)
    return rendering('', book, ch, v1, ref=f'{book} {ch}:{v1}' + (f'-{v2}' if v2 and v2 != v1 else ''))
def plain(book, ch, v1, v2=None):
    """The plain text of a passage (no notes registered)."""
    n, k = common.NOTE_ID[0], len(common.ALL_NOTES)
    h = S(book, ch, v1, v2)
    common.NOTE_ID[0] = n; del common.ALL_NOTES[k:]
    h = _re_mod.sub(r'<sup.*?</sup>', '', h); h = h[:h.rindex('(<a class="ref"')]
    return _re_mod.sub(r'\s+', ' ', _re_mod.sub(r'<[^>]+>', '', h)).strip()
def sq(phrase, book, ch, v1, v2=None, ref=None):
    """An inline quotation of Scripture, checked against the text: "phrase" (ref)."""
    # A sentence-ending period inside a closing quote mark may be left out, since the period follows the citation.
    txt = plain(book, ch, v1, v2); txt2 = re.sub(r'[.,;:](?=[\u2019\u201d\'"])', '', txt)
    parts = re.split(r'\.\.\.|\. \. \.', phrase)      # our cut inside one verse: ". . ." (Daniel 2026-12-31), or "..."
    if ''.join(parts).strip() and not all(p.strip() in txt or p.strip() in txt2 for p in parts):
        raise ValueError(f'not in {book} {ch}:{v1}: {phrase} | ' + plain(book, ch, v1, v2))
    return f'"{phrase}" ({r(book, ch, v1, ref or (f"{book} {ch}:{v1}" + (f"-{v2}" if v2 and v2 != v1 else "")))})'


# Daniel 2026-12-17: footnotes on Scripture quotes are left out of these articles unless they bear on the
# point being made. A note is kept when its text contains one of these phrases.
KEEP_NOTES = [
    'πετρα (petra)', 'Πετρος (petros)', 'Does the Old Testament teach that only God forgives',
    'ανωθεν (anôthen)', 'ελκυση (elkusê)', 'See our article, The Lord Is A Man', 'Yehvah is a man of war. This is illustrated',
    'Some might take this so far as to think photographs', 'Yet, 1 Corinthians 4:15', 'Mary is and was indeed blessed',
    'κωλυόντων γαμεῖν', 'καθορᾶται', 'ἀποκτεινάντων', 'ὁ νόμος λέγει', 'ἠπατήθη', 'This is the fate of all the wicked',
    'Yes indeed, everytime the Lord', 'נָבִ֙יא', '“Messiah” is', '“Cut off” is', 'Verses 31-34 are quoted in Hebrews',
    'Christ brought the new covenant', 'Τέλος (Telos)', 'Here mentions the blood of God', 'ἐπισκόπους (episkopous)',
    'He who is slow to anger', 'only place in the gospels where Joshua', 'εικη (eikê)', '“his soul” hates',
    'Jesus noted Himself as “I am”', 'For the queen of the heavens', 'ἐντυγχάνειν', 'There is no record of any conversation',
    'ὁ θεὸς τοῦ αἰῶνος τούτου', 'The “word” (λογος', '“God was the word”', 'καθηγητης', '“medium” = one who calls up the dead',
    '“demons” NKJV, NAS', '“demons,” as Darwin renders', 'δαιμονίοις', 'תִּרְצָח', '“bad,” the common word for evil',
    'ἐπιλαμβάνεται', 'when is “today”', 'Psalm 2:7, אֲנִי', '2 Samuel 7:14 - TT', 'While He hated us',
    '“only begotten son” begotten in eternity', '“there are no Gods”', 'φαρμακεία', 'you will be like Gods knowing” - this phrase',
    'σκιὰ (skia)', '"in the soul" – This is the same word', '“guilt offering,” as Leviticus', '“Son,” the Aramaic word',
    'Deuteronomy 24:16 (Darwin)', 'Israelites were commanded to do this themselves', "What's the narrow gate", 'Few find it',
    'Wide and broad makes room', 'σχοινιων', '“your man will be your desire, and he will rule over you”', 'TT Genesis 2:18',
    'salvation and forgiveness of sins is synonymous',
]
def prune_notes(s):
    lis = _re_mod.findall(r'<li id="n-(\d+)">.*?</li>(?=<li id="n-|</ol>)', s, flags=_re_mod.S)
    kept = 0
    for m in list(_re_mod.finditer(r'<li id="n-(\d+)"><a class="n" href="#r-\1">[ivxlcdm]+</a>(.*?)</li>(?=<li id="n-|</ol>)', s, flags=_re_mod.S)):
        n, body = m.group(1), m.group(2)
        text = _re_mod.sub(r'<[^>]+>', '', body)
        sup = _re_mod.search(rf'<sup class="fn"><a href="#n-{n}" id="r-{n}">[ivxlcdm]+</a></sup>', s)
        if 'data-own' in body or any(k in text for k in KEEP_NOTES):
            kept += 1; rn = common.roman(kept)
            s = s.replace(m.group(0), f'<li id="n-{n}"><a class="n" href="#r-{n}">{rn}</a>{body}</li>')
            if sup: s = s.replace(sup.group(0), f'<sup class="fn"><a href="#n-{n}" id="r-{n}">{rn}</a></sup>')
            s = _re_mod.sub(rf'(<a href="#n-{n}" id="r-{n}-\d+" data-again="1">)[ivxlcdm]+</a>', rf'\g<1>{rn}</a>', s)
        else:
            s = s.replace(m.group(0), '')
            if sup: s = s.replace(sup.group(0), '')
            s = _re_mod.sub(rf'<sup class="fn"><a href="#n-{n}" id="r-{n}-\d+" data-again="1">[ivxlcdm]+</a></sup>', '', s)
    if not kept:
        s = _re_mod.sub(r'<section aria-label="Footnotes" class="notes">.*?</section>', '', s, flags=_re_mod.S)
    return s.replace('<b></b>', '')

def fn(html):
    """A footnote of the article's own, placed inline; it joins the list at the end and is always kept."""
    common.NOTE_ID[0] += 1; nid = common.NOTE_ID[0]
    common.ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{common.roman(nid)}</a><div><p data-own="1">{linkify(html)}</p></div></li>')
    return f'<sup class="fn"><a href="#n-{nid}" id="r-{nid}">{common.roman(nid)}</a></sup>'


_AGAIN = {}
def again(marker):
    """A second marker for a footnote already placed with fn(): same note, same numeral, listed once
    (Daniel 2026-12-18: no duplicate footnotes). The note gets one jump-back link per marker (a, b, ...)."""
    n = _re_mod.search(r'#n-(\d+)', marker).group(1)
    k = _AGAIN[n] = _AGAIN.get(n, 1) + 1
    i = next(i for i, li in enumerate(common.ALL_NOTES) if li.startswith(f'<li id="n-{n}">'))
    common.ALL_NOTES[i] = common.add_back(common.ALL_NOTES[i], n, k)
    return f'<sup class="fn"><a href="#n-{n}" id="r-{n}-{k}" data-again="1">i</a></sup>'


def site(url, how):
    """Footnote for a link to a guest's church or website: how the guest was matched to it, plus an archived copy
    (Daniel 2026-12-18). Place the marker after the punctuation that follows the link."""
    return fn(how + f' An archived copy of the website is at <a href="https://archive.is/newest/{url}">archive.is</a>.')


SHOW_URL = 'https://thefallenstate.tv/'
SHOW_LINK = f'<a href="{SHOW_URL}"><i>The Fallen State</i></a>'
def show_note():
    """Footnote for the link to the show's own website (Daniel 2026-12-18)."""
    return site(SHOW_URL, 'The show\'s own podcast feed gives this address as its website, and its front page lists the latest guests to join Jesse Lee Peterson on the show.')
