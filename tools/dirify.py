# Serve each mirrored article from a folder: atc/hank.html becomes atc/hank/index.html, so its address is
# atc/hank/ (Daniel's ask). atc/hank.html stays as a small page that forwards to atc/hank/ (old links keep working).
# Run after mirror2.py and data_sections.py; running it again changes nothing.
import glob, hashlib, json, os, re, urllib.parse
import exact
from bs4 import BeautifulSoup

D = '/home/user/gods-holy-word/docs'
A = f'{D}/atc'
MARK = 'data-dirify'

def stub(target):
    t = json.dumps(target)
    return (f'<!DOCTYPE html><html lang="en" {MARK}><head><meta charset="utf-8"><title>Moved</title>'
            f'<link rel="canonical" href="{target}"><meta http-equiv="refresh" content="0; url={target}">'
            f'<script>location.replace({t} + location.hash)</script></head>'
            f'<body><p><a href="{target}">Continue</a></p></body></html>\n')

def is_stub(path):
    with open(path, encoding='utf-8') as f: head = f.read(400)
    return MARK in head or 'http-equiv="refresh"' in head

pages = sorted(os.path.basename(p) for p in exact.skip(glob.glob(f'{A}/*.html')))
# pages that only forward somewhere (home.html, index.html -> articles.html) forward to that page's folder
fwd = {}
for p in pages:
    if is_stub(f'{A}/{p}'):
        s = open(f'{A}/{p}', encoding='utf-8').read()
        m = re.search(r'url=([^"\'>\s]+)', s)
        fwd[p] = m.group(1) if m else 'articles/'
real = [p for p in pages if p not in fwd]
names = set(real)

def folder_of(page):  # 'hank.html' -> 'hank/'
    return page[:-5] + '/'

def to_folder(url):
    """An article link 'hank.html#x' as a folder link 'hank/#x' (None if it isn't an article link)."""
    m = re.match(r'^([^#?:/]+\.html)([?#].*)?$', url)
    if not m: return None
    page = urllib.parse.unquote(m.group(1)); rest = m.group(2) or ''
    if page in names: return urllib.parse.quote(page[:-5], safe='') + '/' + rest
    if page in fwd:
        t = fwd[page]; t = t if t.endswith('/') else folder_of(t)
        return t + rest
    return None

def ver(url, base):
    """Stylesheets and scripts get ?v=<content hash>, so browsers fetch the new file after a change."""
    u = url.split('?')[0]
    if not re.search(r'\.(css|js)$', u) or re.match(r'^[a-z]+:', u): return url
    f = os.path.normpath(os.path.join(base, u))
    if not os.path.exists(f): return url
    return u + '?v=' + hashlib.md5(open(f, 'rb').read()).hexdigest()[:8]

def rewrite(url):
    """A link written for atc/x.html, rewritten for atc/x/index.html (one folder deeper)."""
    if not url or url.startswith(('#', '/', 'mailto:', 'tel:', 'data:', 'javascript:')) or re.match(r'^[a-z][a-z0-9+.-]*:', url, re.I):
        return url
    if url.startswith('../'):
        rest = url[3:]
        rest = re.sub(r'^index\.html(?=$|[#?])', '', rest)
        return '../../' + rest
    f = to_folder(url)
    if f is not None: return '../' + f
    return '../' + url

def main():
    global n, k
    n = 0
    for p in real:
        src = f'{A}/{p}'
        soup = BeautifulSoup(open(src, encoding='utf-8').read(), 'html.parser')
        for el in soup.find_all(True):
            for at in ('href', 'src'):
                if el.has_attr(at): el[at] = rewrite(el[at])
        out = f'{A}/{p[:-5]}'
        os.makedirs(out, exist_ok=True)
        for el in soup.find_all(['link', 'script']):
            at = 'href' if el.name == 'link' else 'src'
            if el.has_attr(at): el[at] = ver(el[at], out)
        open(f'{out}/index.html', 'w', encoding='utf-8').write(str(soup))
        open(src, 'w', encoding='utf-8').write(stub(urllib.parse.quote(p[:-5], safe='') + '/'))
        n += 1
    for p, t in fwd.items():
        t = t if t.endswith('/') else folder_of(t)
        open(f'{A}/{p}', 'w', encoding='utf-8').write(stub(t))

    # links into the articles from the Bible pages and the app
    def fix_text(s):
        def r(m):
            f = to_folder(m.group(2))
            return m.group(1) + 'atc/' + f if f is not None else m.group(0)
        return re.sub(r'(["(=\s])atc/([^"\\\s)<>]+)', r, s)
    k = 0
    for f in glob.glob(f'{D}/data/*.json') + [f'{D}/app.js', f'{D}/index.html']:
        s = open(f, encoding='utf-8').read(); t = fix_text(s)
        if t != s: open(f, 'w', encoding='utf-8').write(t); k += 1
    # the Bible pages' own stylesheet and scripts
    ix = open(f'{D}/index.html', encoding='utf-8').read()
    ix2 = re.sub(r'(<(?:link|script)[^>]*(?:href|src)=")([^"]+\.(?:css|js))(?:\?v=[0-9a-f]+)?(")', lambda m: m.group(1) + ver(m.group(2), D) + m.group(3), ix)
    if ix2 != ix: open(f'{D}/index.html', 'w', encoding='utf-8').write(ix2)
    print(f'articles moved to folders: {n}; files with links updated: {k}')

if __name__ == '__main__': main()
