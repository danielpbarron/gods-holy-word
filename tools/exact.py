# Pages of docs/atc/ kept as exact copies of Darwin's originals, not restyled (Daniel 2026-12-20, falsewine3 2026-12-22):
# mostly other groups' pages he saved to quote. They aren't on the Articles list. Site-wide tools must leave them alone
# (falsewine3.html is also not UTF-8), so tools that go over docs/atc/*.html pass their file list through skip().
import os

EXACT = {'catholicparable1.htm', 'catholicparable2.htm', 'elohim3.htm', 'falsewine2.htm', 'falsewine3.html',
         'lutheransuicide.htm', 'macsuicide.htm', 'stinkychick.htm'}

def is_exact(path):
    return os.path.basename(path) in EXACT and os.path.basename(os.path.dirname(path)) == 'atc'

def skip(paths):
    return [p for p in paths if not is_exact(p)]
