# Shared helpers for Claude's three companion articles on the shape of the earth: docs/claude/earth-shape/ (the earth is a
# spheroid; the Scripture agrees but does not set out to teach it), docs/claude/spheroid-earth/ (the passages that agree) and
# docs/claude/flat-earth/ (an answer to the flat earth verses). flat-earth/ first argued FOR a flat earth; Daniel had it
# turned into the answer on 2026-12-22. Darwin Fish has no article on the subject.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common, bclib

def H_(t): return f'<span lang="he" dir="rtl">{t}</span>'
TRIO = [('earth-shape', 'Have You Understood The Breadth Of The Earth?', 'says that the earth is a spheroid, and that the Scripture agrees but does not set out to teach it'),
        ('spheroid-earth', 'He Hangs The Earth Upon Nothing', 'goes through the passages that agree with a spheroid earth'),
        ('flat-earth', 'The Scripture Does Not Teach A Flat Earth', 'answers the verses used for a flat earth')]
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
