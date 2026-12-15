import json, glob, re, html
T = json.load(open('/tmp/atc/titles.json'))
SMALL = {'is','of','a','an','the','for','and','in','to','on','by','are'}
titles = {}
for f, t in T.items():
    t = html.unescape(t).replace('A True Church - ', '').strip()
    if len(t.split()) >= 3 and not t.lower().startswith(('archived', 'blog', 'a true church')): titles[t] = f
titles['The Three Men In Genesis 18 Are God'] = 'gen18.html'
titles['Words Used for the Fear of God'] = 'wordsforthefearofgod.html'
def capsok(s):
    return all(w[0].isupper() or w.lower() in SMALL or not w[0].isalpha() for w in s.split())
PAT = re.compile('|'.join(sorted((re.escape(t) for t in titles), key=len, reverse=True)), re.I)
LOOK = {t.lower(): f for t, f in titles.items()}
def link_text(seg):
    def r(m):
        s = m.group(0)
        if not capsok(s): return s
        return f'<a class="art" href="atc/{LOOK[s.lower()]}">{s}</a>'
    return PAT.sub(r, seg)
def process(h):
    h = re.sub(r'href="https?://(?:www\.)?atruechurch\.info/([^"#]*)', lambda m: f'class="art" href="atc/{m.group(1) or "home.html"}', h)
    h = re.sub(r'class="art" ([^>]*?)class="[^"]*"', r'class="art" \1', h)
    out = []; depth = 0
    for part in re.split(r'(<[^>]+>)', h):
        if part.startswith('<'):
            if re.match(r'<a\b', part): depth += 1
            elif part.startswith('</a'): depth -= 1
            out.append(part)
        else:
            out.append(part if depth else link_text(part))
    return ''.join(out)
cnt = 0
for fn in glob.glob('/home/user/gods-holy-word/docs/data/*.json'):
    if fn.endswith('books.json'): continue
    b = json.load(open(fn)); ch = False
    for c in b['chapters']:
        for note in c['notes']:
            new = process(note[1])
            if new != note[1]: note[1] = new; ch = True; cnt += new.count('href="atc/')
    if b.get('intro'):
        b['intro'] = process(b['intro'])
    json.dump(b, open(fn, 'w'), ensure_ascii=False)
print('article links', cnt)
