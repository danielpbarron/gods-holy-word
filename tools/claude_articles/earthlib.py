# Shared helpers for Claude's two companion articles on the shape of the earth (docs/claude/flat-earth/ and
# docs/claude/spheroid-earth/), written at Daniel's request (2026-12-17). One argues from Scripture that the earth is
# flat, the other that it is a spheroid. Darwin Fish has no article on the subject. Daniel says
# (2026-12-22) that he would argue for a spheroid earth, on points similar to the spheroid article's: see darwin_note().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common, bclib

def H_(t): return f'<span lang="he" dir="rtl">{t}</span>'
TRIO = [('flat-earth', 'argues from Scripture that the earth is flat'),
        ('spheroid-earth', 'argues from Scripture that the earth is a spheroid'),
        ('earth-shape', 'concedes that the Scripture does not settle the exact shape of the earth')]
def darwin_note(this_slug):
    """Footnote on Darwin's own view (Daniel 2026-12-22). Its opening words are in keep_notes.json so it stays."""
    where = 'here' if this_slug == 'spheroid-earth' else 'in <a href="../spheroid-earth/">He Hangs The Earth Upon Nothing</a>'
    NOTE_ID[0] += 1; nid = NOTE_ID[0]
    ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(nid)}</a><div><p>Darwin would argue for a spheroid earth, '
                     f'on points similar to those made {where}.</p></div></li>')
    return f'<sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(nid)}</a></sup>'
def pair_note(this_slug, *_):
    others = [f'<a href="../{s}/">another</a> {d}' for s, d in TRIO if s != this_slug]
    this = dict(TRIO)[this_slug]
    sections.append(f'<p class="note-box">This is one of three companion articles. This one {this}; ' + ', and '.join(others) +
                    '. Darwin Fish has written no article on the shape of the earth, and none of the three speaks for him.' + darwin_note(this_slug) + '</p>')

def finish(slug, title, short, sub):
    common.write(slug, title, "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish", short,
                 "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, "
                 "otherwise Claude's rendering; a footnote is kept only where it bears on the point.", sub=sub)
    p = f'{common.ROOT}/claude/{slug}/index.html'
    s = common.whole_range(bclib.linkify(open(p, encoding='utf-8').read()))
    open(p, 'w', encoding='utf-8').write(s)
