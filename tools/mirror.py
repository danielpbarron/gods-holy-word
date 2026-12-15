import os, re, json, html, urllib.parse, shutil
RAW = '/tmp/atc/raw'; AS = '/tmp/atc/assets'; OUT = '/home/user/gods-holy-word/docs/atc'
pages = set(os.listdir(RAW)); assets = {f.replace('__', '/') for f in os.listdir(AS)}
ORIG = 'https://www.atruechurch.info/'
def dec(b):
    try: return b.decode('utf-8')
    except UnicodeDecodeError: return b.decode('cp1252', errors='replace')
def fix_url(u, page):
    u0 = u.strip()
    if re.match(r'^(mailto:|javascript:|#|data:)', u0, re.I): return u0
    full = urllib.parse.urljoin(ORIG + page, u0)
    pu = urllib.parse.urlparse(full)
    if pu.netloc.lower() not in ('www.atruechurch.info', 'atruechurch.info'): return u0
    path = urllib.parse.unquote(pu.path.lstrip('/'))
    frag = ('#' + pu.fragment) if pu.fragment else ''
    if path in pages or path in assets:
        return urllib.parse.quote(path) + frag
    if path == '': return 'home.html'
    return full  # not mirrored: keep pointing at the original site
BANNER = ('<div style="font:14px/1.4 Georgia,serif;background:#fbf8f2;color:#1d1a16;border-bottom:1px solid #e4ddd0;padding:8px 12px;text-align:center">'
          'Mirror of <a href="{orig}" style="color:#7a1f1f">{origshort}</a> by Darwin Fish · '
          '<a href="home.html" style="color:#7a1f1f">A True Church home</a> · <a href="../index.html#home" style="color:#7a1f1f">God\'s Holy Word</a></div>')
n = 0
for p in sorted(pages):
    h = dec(open(f'{RAW}/{p}', 'rb').read())
    h = re.sub(r'<meta[^>]+charset=[^>]*>', '', h, flags=re.I)
    h = re.sub(r'(<head[^>]*>)', r'\1<meta charset="utf-8">', h, count=1, flags=re.I)
    h = re.sub(r'((?:href|src|action|background)\s*=\s*)(["\'])(.*?)\2', lambda m: m.group(1) + m.group(2) + html.escape(fix_url(html.unescape(m.group(3)), p), quote=True) + m.group(2), h, flags=re.I | re.S)
    orig = ORIG + urllib.parse.quote(p)
    ban = BANNER.format(orig=orig, origshort='atruechurch.info/' + html.escape(p))
    if re.search(r'<body[^>]*>', h, re.I): h = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + ban, h, count=1, flags=re.I)
    else: h = ban + h
    open(f'{OUT}/{p}', 'w', encoding='utf-8').write(h); n += 1
for a in assets:
    dst = f'{OUT}/{a}'; os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy(f'{AS}/{a.replace("/", "__")}', dst)
print(n, 'pages', len(assets), 'assets')
