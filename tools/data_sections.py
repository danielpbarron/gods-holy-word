# Point the Bible footnotes' links into mirrored articles at the section heading's anchor
# (atc/lordisaman.html#ii-two-men) instead of a browser text fragment.
import re, glob, json, urllib.parse
from bs4 import BeautifulSoup
D = '/home/user/gods-holy-word/docs'
def norm(t): return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()
cache = {}
def ids(page):
    if page not in cache:
        s = BeautifulSoup(open(f'{D}/atc/{page}', encoding='utf-8').read(), 'html.parser')
        cache[page] = [(e['id'], norm(e.get_text())) for e in s.select('div.body [id]') if not e['id'].startswith(('n-', 'r-', 'container', 'longbox'))]
    return cache[page]
def fix(m):
    page, frag = m.group(1), urllib.parse.unquote(m.group(2))
    nf = norm(frag)
    for i, t in ids(page):
        if nf and nf in t: return f'atc/{page}#{i}'
    return m.group(0)
n = 0
for f in glob.glob(f'{D}/data/*.json'):
    s = open(f, encoding='utf-8').read()
    new = re.sub(r'atc/([A-Za-z0-9._-]+\.html)#:~:text=([^"\\]+)', fix, s)
    if new != s:
        n += s.count('#:~:text=') - new.count('#:~:text='); open(f, 'w', encoding='utf-8').write(new)
print('footnote links pointed at section anchors:', n)
