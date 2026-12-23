# Shared helpers for Claude's two companion articles on the shape of the earth (docs/claude/flat-earth/ and
# docs/claude/spheroid-earth/), written at Daniel's request (2026-12-17). One argues from Scripture that the earth is
# flat, the other that it is a spheroid. Darwin Fish has no article on the subject.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common, bclib

def H_(t): return f'<span lang="he" dir="rtl">{t}</span>'
TRIO = [('flat-earth', 'He Spread Out The Earth', 'argues from Scripture that the earth is flat'),
        ('spheroid-earth', 'He Hangs The Earth Upon Nothing', 'argues from Scripture that the earth is a spheroid'),
        ('earth-shape', 'Have You Understood The Breadth Of The Earth?', 'concedes that the Scripture does not settle the exact shape of the earth')]
def note_text(this_slug):
    """The note at the top of each article. Darwin's view is from Daniel (2026-12-22), who asked for it in the text, not a footnote."""
    this = [d for s, _, d in TRIO if s == this_slug][0]
    others = [f'<a href="../{s}/">{t}</a> {d}' for s, t, d in TRIO if s != this_slug]
    where = 'made here' if this_slug == 'spheroid-earth' else 'in the spheroid article'
    return (f'<p class="note-box">This is one of three companion articles. This one {this}. ' + ', and '.join(others) +
            '. Darwin Fish has written no article on the shape of the earth, but he would argue for a spheroid earth, '
            f'on points similar to those {where}.</p>')
def pair_note(this_slug, *_): sections.append(note_text(this_slug))

def finish(slug, title, short, sub):
    common.write(slug, title, "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish", short,
                 "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, "
                 "otherwise Claude's rendering; a footnote is kept only where it bears on the point.", sub=sub)
    p = f'{common.ROOT}/claude/{slug}/index.html'
    s = common.whole_range(bclib.linkify(open(p, encoding='utf-8').read()))
    open(p, 'w', encoding='utf-8').write(s)
