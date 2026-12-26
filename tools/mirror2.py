# Rebuild the atruechurch.info mirror in the God's Holy Word site style
import os, re, json, html, urllib.parse, shutil
from bs4 import BeautifulSoup, NavigableString, Comment
RAW = '/tmp/atc/raw'; AS = '/tmp/atc/assets'; OUT = '/home/user/gods-holy-word/docs/atc'
ORIG = 'https://www.atruechurch.info/'
pages = set(os.listdir(RAW)) if os.path.isdir(RAW) else set(); assets = {f.replace('__', '/') for f in os.listdir(AS)} if os.path.isdir(AS) else set()
HEADER_IMGS = {'greenbluenew.png', 'images/New/atcbannerbackhome.jpg', 'images/smallatcbanner.gif'}

def dec(b):
    try: return b.decode('utf-8')
    except UnicodeDecodeError: return b.decode('cp1252', errors='replace')

def fix_url(u, page):
    u0 = (u or '').strip()
    if re.match(r'^(mailto:|javascript:|#|data:|tel:)', u0, re.I): return u0
    full = urllib.parse.urljoin(ORIG + page, u0)
    pu = urllib.parse.urlparse(full)
    if pu.netloc.lower() not in ('www.atruechurch.info', 'atruechurch.info'): return u0
    path = urllib.parse.unquote(pu.path.lstrip('/'))
    frag = ('#' + pu.fragment) if pu.fragment else ''
    # links the original site wrote without "http://" (so they resolve inside atruechurch.info by mistake)
    m = re.match(r'^(?:atruechurch website/|atruechurch\.info/)(.+)$', path)
    if m: path = m.group(1)
    m = re.match(r'^((?:www\d?\.)?[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|org|net|info))/(.*)$', path, re.I)
    if m and not path.endswith('.html') or m and m.group(1).lower() not in ('atruechurch.info', 'www.atruechurch.info'):
        if m: return 'https://' + m.group(1) + '/' + urllib.parse.quote(m.group(2), safe="/%#?=&;'") + (('?' + pu.query) if pu.query else '') + frag
    path = {'hermaneutics.html': 'hermeneutics.html', 'blog14': 'blog14.html'}.get(path, path)
    if path in ('', 'index.html'): return 'articles.html'
    if path in pages or path in assets: return urllib.parse.quote(path) + frag
    return full

def clean_title(t):
    t = html.unescape(re.sub(r'\s+', ' ', t or '')).strip()
    t = re.sub(r'^A True Church\s*-\s*', '', t)
    return t or 'A True Church'

HEB = re.compile(r'([֐-׿יִ-ﭏ][֐-׿יִ-ﭏ\s־־.,]*[֐-׿יִ-ﭏ]|[א-ת])')
GRK = re.compile(r'([Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿\s]*[Ͱ-Ͽἀ-῿])')

def restyle(p, h, titles):
    soup = BeautifulSoup(h, 'lxml')
    title = clean_title(soup.title.get_text() if soup.title else p)
    body = soup.body or soup
    for c in body.find_all(string=lambda s: isinstance(s, Comment)): c.extract()
    for t in body.find_all(['script', 'style', 'map', 'noscript', 'iframe', 'object', 'embed']):
        if t.name in ('iframe', 'object', 'embed'):
            src = t.get('src') or t.get('data') or ''
            if 'youtube' in src or 'vimeo' in src:
                a = soup.new_tag('a', href=src.replace('/embed/', '/watch?v=') if 'youtube.com/embed/' in src else src); a.string = 'Watch the video'
                pp = soup.new_tag('p'); pp.append(a); t.replace_with(pp); continue
        t.decompose()
    for img in body.find_all('img'):
        src = img.get('src', '')
        if src in HEADER_IMGS or 'archive.org' in src:
            par = img.parent; img.decompose()
            if par and par.name in ('p', 'a', 'div') and not par.get_text(strip=True) and not par.find('img'): par.decompose()
    for t in body.find_all(string=re.compile(r'All graphics and images are copyright of A True Church')):
        par = t.find_parent('p')
        (par or t).extract()
    for f in body.find_all('font'):
        size = (f.get('size') or '').strip()
        if size in ('+2', '+3', '+4', '5', '6', '7'):
            f.name = 'span'; f.attrs = {'class': 'big'}
        elif size in ('+1', '4'):
            f.name = 'span'; f.attrs = {'class': 'mid'}
        else:
            f.unwrap()
    for t in body.find_all(True):
        keep = {}
        a = t.attrs
        if t.name == 'a':
            if a.get('href'): keep['href'] = fix_url(a['href'], p)
            if a.get('name'): keep['id'] = a['name']
            if a.get('id'): keep['id'] = a['id']
        elif t.name == 'img':
            keep['src'] = fix_url(a.get('src', ''), p); keep['alt'] = a.get('alt', '')
            keep['loading'] = 'lazy'
        elif t.name in ('td', 'th') and a.get('colspan'): keep['colspan'] = a['colspan']
        elif t.name == 'span' and a.get('class'): keep['class'] = a['class']
        if a.get('id') and 'id' not in keep: keep['id'] = a['id']
        if (a.get('align') or '').lower() == 'center' or 'text-align: center' in (a.get('style') or '').replace('text-align:center', 'text-align: center'):
            keep['class'] = (keep.get('class') or []) + ['c'] if isinstance(keep.get('class'), list) else ['c']
        elif (a.get('align') or '').lower() in ('left', 'justify') or re.search(r'text-align:\s*(left|justify)', a.get('style') or ''):
            # a left-aligned block inside a centered one (the original pages do this a lot)
            keep['class'] = (keep.get('class') or []) + ['l'] if isinstance(keep.get('class'), list) else ['l']
        t.attrs = keep
    # drop now-empty wrappers at the very top
    inner = ''.join(str(x) for x in body.contents)
    # wrap Hebrew/Greek runs in text (not inside tags)
    parts = re.split(r'(<[^>]+>)', inner)
    for i, s in enumerate(parts):
        if s.startswith('<'): continue
        s = HEB.sub(r'<span class="he" lang="he" dir="rtl">\1</span>', s)
        s = GRK.sub(r'<span class="gr" lang="grc">\1</span>', s)
        parts[i] = s
    inner = ''.join(parts)
    inner = re.sub(r'(<p[^>]*>\s*(&nbsp;|\xa0|\s)*</p>\s*)+', '', inner)
    inner = re.sub(r'<h2[^>]*>\s*(&nbsp;|\xa0)?\s*</h2>', '', inner)
    return title, inner

TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · A True Church · God's Holy Word</title>
<link rel="icon" href="data:,">
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=Noto+Serif+Hebrew:wght@400&family=Source+Sans+3:ital,wght@0,400;0,600;1,400;1,600&family=Josefin+Sans:wght@300;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../style.css">
<link rel="stylesheet" href="article.css">
</head>
<body>
<header class="top"><div class="bar">
  <a class="brand" href="../index.html#home">God's Holy Word</a>
  <a href="../index.html#books">Books</a>
  <a href="../index.html#about">About</a>
  <a href="articles.html">Articles</a>
</div></header>
<main><div class="read art">
<p class="crumbs">by <a href="darwin.html">Darwin Fish</a>, <a href="{orig}">A True Church</a></p>
<h1 class="book">{title}</h1>
<div class="body">{body}</div>
</div></main>
<script src="atc.js"></script>
<script src="../share.js"></script>
<footer class="site">Darwin Fish, A True Church · P. O. Box 130, Moodys, OK 74444, USA · 1-800-HOW-TRUE · <a href="https://www.atruechurch.info">atruechurch.info</a> · <a href="https://www.800howtrue.com">800howtrue.com</a><br>Mirrored from <a href="{orig}">{origshort}</a>. All graphics and images are copyright of A True Church.</footer>
</body>
</html>
'''
CSS = '''.art .body p.endnote a.n{font-family:var(--ui);font-size:14px;font-weight:600;color:var(--acc2);margin-right:4px;text-decoration:none}
.art .notes li:target,.art .body p.endnote:target,.art .body sup.fn a:target{background:var(--hi);border-radius:4px}
.art .body sup.fn a{text-decoration:none}\n.art .body p.endnote,.art .notes li,.art .body sup.fn a{scroll-margin-top:80px}\n.art .notes li>div>:first-child{margin-top:0}.art .notes li>div>:last-child{margin-bottom:0}.art .notes{font-size:15px;text-align:left}.art .body .notes .c,.art .body .notes p,.pop .c{text-align:left}.art .body .notes ol{padding:0;margin:0}.pop p{margin:0 0 8px}.pop p:last-child{margin:0}.pop blockquote{margin:0 0 8px 12px}.art .notes li>div p{margin:0 0 8px}\n.art .notes li>a.n{text-decoration:none}
.art .body{font-size:17px;line-height:1.7}
.art .body p{margin:0 0 14px}
.art .body .c{text-align:center}
.art .body .l{text-align:left}
.art .body .big{display:block;font-family:var(--title);font-size:30px;line-height:1.15;font-weight:700;margin:24px 0 8px}
.art .body .big .he,.art .body .he.big{font-family:'SBL Hebrew web','SBL Hebrew','Noto Serif Hebrew',serif;font-weight:400}
.art .body .mid{font-size:19px;font-weight:600}
.art .body h1,.art .body h2,.art .body h3{font-family:var(--title);line-height:1.15;margin:28px 0 10px}
.art .body h1{font-size:34px}.art .body h2{font-size:28px}.art .body h3{font-size:23px}
.art h1.book a.ref,.art p.sub a.ref{white-space:nowrap}
.art .body .bigblock{font-family:var(--title);font-size:30px;line-height:1.2;font-weight:700}.art .body .small{font-family:inherit;font-size:16px;font-weight:400}
.art p.sub{text-align:left;font-size:22px;margin:-4px 0 16px;font-style:italic;color:var(--mute)}.art p.sub .he,.art p.sub .gr{font-style:normal}
.art h1.book.img{text-align:center;margin-bottom:8px}.art h1.book.img img{max-width:100%;height:auto}
.art .body blockquote{margin:12px 0 16px;padding:4px 0 4px 18px;border-left:3px solid var(--acc)}
.art .body .c blockquote,.art .body blockquote.c{border-left:0;padding-left:0;margin-left:24px;margin-right:24px}
.art .body .c blockquote.v{border-left:3px solid var(--acc);padding-left:18px;margin-left:0;margin-right:0;text-align:left}
.art .body blockquote blockquote{border-left:0;padding-left:0}
/* the quote's last paragraph adds no space of its own: the gap above and below the words is the same (Daniel 2026-12-26) */
.art .body blockquote>:last-child,.art .body blockquote>div:last-child>:last-child{margin-bottom:0}
.art .body img{max-width:100%;height:auto;border-radius:4px}
.art .body table{border-collapse:collapse;max-width:100%;display:block;overflow-x:auto;margin:12px 0}
.art .body td,.art .body th{padding:6px 8px;border:1px solid var(--rule);vertical-align:top}
.art .body ul,.art .body ol{padding-left:1.4em}
.art .body hr{border:0;border-top:1px solid var(--rule);margin:24px 0}
.art .body sup{font-size:12px;line-height:0}
.toc{font-size:15px;line-height:1.9}
.art .body [id]{scroll-margin-top:80px}
.list{columns:2 300px;column-gap:32px;padding:0;list-style:none}
.list li{break-inside:avoid;margin:0 0 6px}
.list small{color:var(--mute)}
'''

def main():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    open(f'{OUT}/article.css', 'w').write(CSS)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'atc.js'), f'{OUT}/atc.js')
    titles = {}
    for p in sorted(pages):
        h = dec(open(f'{RAW}/{p}', 'rb').read())
        title, body = restyle(p, h, titles)
        titles[p] = title
        orig = ORIG + urllib.parse.quote(p)
        out = TEMPLATE.format(title=html.escape(title), body=body, orig=orig, origshort='atruechurch.info/' + html.escape(p))
        open(f'{OUT}/{p}', 'w', encoding='utf-8').write(out)
    for a in assets:
        dst = f'{OUT}/{a}'; os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(f'{AS}/{a.replace("/", "__")}', dst)
    # article list
    items = sorted(((t, p) for p, t in titles.items() if p != 'index.html'), key=lambda x: x[0].lower().lstrip('"\''))
    li = ''.join(f'<li><a href="{urllib.parse.quote(p)}">{html.escape(t)}</a></li>' for t, p in items)
    body = (f'<p>Articles by Darwin Fish from <a href="https://www.atruechurch.info">atruechurch.info</a>, mirrored here on December 15, 2026. '
            f'Start with <a href="home.html">the A True Church home page</a>, <a href="whatmustido.html">What Must I Do To Be Saved?</a> '
            f'or <a href="heisholygods.html">He Is Holy Gods</a>.</p><ul class="list">{li}</ul>')
    open(f'{OUT}/articles.html', 'w').write(TEMPLATE.format(title='Articles', body=body, orig=ORIG, origshort='atruechurch.info'))
    json.dump(titles, open('/tmp/atc/titles_clean.json', 'w'), indent=0)
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import atc_post; atc_post.main()
    import sections; sections.link_all()
    import articles_index; articles_index.build()
    print(len(titles), 'pages')
if __name__ == '__main__': main()  # rebuilds all of docs/atc from a full crawl (tools/mirror_sync.py adds or updates one page)
