# Shared helpers for Claude's two companion articles on the shape of the earth (docs/claude/flat-earth/ and
# docs/claude/spheroid-earth/), written at Daniel's request (2026-12-17). One argues from Scripture that the earth is
# flat, the other that it is a spheroid. Darwin Fish has no article on the subject; neither states his view.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common, bclib

def H_(t): return f'<span lang="he" dir="rtl">{t}</span>'
TRIO = [('flat-earth', 'argues from Scripture that the earth is flat'),
        ('spheroid-earth', 'argues from Scripture that the earth is a spheroid'),
        ('earth-shape', 'concedes that the Scripture does not settle the exact shape of the earth')]
def pair_note(this_slug, *_):
    others = [f'<a href="../{s}/">another</a> {d}' for s, d in TRIO if s != this_slug]
    this = dict(TRIO)[this_slug]
    sections.append(f'<p class="note-box">This is one of three companion articles. This one {this}; ' + ', and '.join(others) +
                    '. Darwin Fish has written no article on the shape of the earth, and none of the three states his view.</p>')

def finish(slug, title, short, sub):
    common.write(slug, title, "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish", short,
                 "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, "
                 "otherwise Claude's rendering; a footnote is kept only where it bears on the point.", sub=sub)
    p = f'{common.ROOT}/claude/{slug}/index.html'
    s = bclib.linkify(open(p, encoding='utf-8').read())
    open(p, 'w', encoding='utf-8').write(s)
