# Pages of docs/atc/ kept as exact copies of Darwin's originals, not restyled (Daniel 2026-12-20, falsewine3 2026-12-22):
# mostly other groups' pages he saved to quote. They aren't on the Articles list. Site-wide tools must leave them alone
# (falsewine3.html is also not UTF-8), so tools that go over docs/atc/*.html pass their file list through skip().
import os

EXACT = {'catholicparable1.htm', 'catholicparable2.htm', 'elohim3.htm', 'falsewine2.htm', 'falsewine3.html',
         'lutheransuicide.htm', 'macsuicide.htm', 'stinkychick.htm'}

# docs/mirror/ holds exact copies of other people's pages about Darwin Fish or A True Church, mostly written against him
# (Daniel 2027-01-01). They are not Darwin's and not approved by him: off the Articles list, the search, the downloads, the RSS
# file and the sitemap, with no link preview. tools/outside_copy.py puts one there. Other pages he asks to have mirrored the
# same way are there too (2027-01-02: the gospel page of www.dontperish2.com).
OUTSIDE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs', 'mirror')

def is_exact(path):
    if os.path.abspath(path).startswith(OUTSIDE + os.sep): return True
    return os.path.basename(path) in EXACT and os.path.basename(os.path.dirname(path)) == 'atc'

def skip(paths):
    return [p for p in paths if not is_exact(p)]
