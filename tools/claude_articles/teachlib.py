# Helpers shared by the articles on teachers and networks the printed tract names: swindoll.py, tbn.py and cbn.py
# (Daniel 2026-12-26: "let's make articles for the missing false teachers"). `from teachlib import *` brings common.py's too.
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common, fslib
from fslib import sq

SOURCES = []   # (address, quotation) of everything quoted; `python3 swindoll.py --sources` prints them for checking against the page

def A(page, name, anchor=''): return f'<a href="../../atc/{page}/{anchor}">{name}</a>'
def S(book, ch, v1, v2=None):
    if book in fslib.DARWIN: return darwin(book, ch, v1, v2)
    return rendering('', book, ch, v1, ref=f'{book} {ch}:{v1}' + (f'-{v2}' if v2 and v2 != v1 else ''))
def V(*a): Q(S(*a))
def said(text, url, cite):
    """A block quotation of the teacher, linked to the page it stands on. [...] marks words left out."""
    SOURCES.append((url, text))
    Q(f'<blockquote class="tp"><p>{text} (<a href="{url}">{cite}</a>)</p></blockquote>')
def il(text, url):
    """The same inside a sentence."""
    SOURCES.append((url, text))
    return f'"<a href="{url}">{text}</a>"'
def own_note(html):
    """A footnote of the article's own (not on a quoted verse); it joins the list at the end."""
    common.NOTE_ID[0] += 1; nid = common.NOTE_ID[0]
    common.ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(nid)}</a><div><p data-own="1">{html}</p></div></li>')
    return f'<sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(nid)}</a></sup>'
def publish(slug, title, updated, quotes_from):
    if '--sources' in sys.argv:
        import json; print(json.dumps(SOURCES)); return
    common.sections[:] = [re.sub(r'</a>"([.,])(?=[ <])', r'</a>\1"', s) for s in common.sections]   # the period inside the closing quotation mark
    write(slug, title, f"by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish · {updated}", title,
          "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; "
          'a footnote is kept only where it bears on the point. ' + quotes_from)
    p = f'{common.ROOT}/claude/{slug}/index.html'
    s = fslib.linkify(open(p, encoding='utf-8').read())
    open(p, 'w', encoding='utf-8').write(s)
