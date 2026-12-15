import re, os, time, urllib.parse, subprocess, collections, json
BASE = 'https://www.atruechurch.info/'
blocked = []; seen = set(); q = collections.deque(['home.html', 'index.html']); assets = collections.Counter(); ext = collections.Counter()
os.makedirs('/tmp/atc/raw', exist_ok=True)
def fetch(p):
    out = '/tmp/atc/raw/' + p.replace('/', '__')
    if not os.path.exists(out):
        r = subprocess.run(['curl', '-sL', '-A', 'Mozilla/5.0', '--max-time', '60', '-o', out, '-w', '%{http_code}', BASE + urllib.parse.quote(p)], capture_output=True, text=True)
        if r.stdout != '200':
            if os.path.exists(out): os.remove(out)
            return None
    return open(out, 'rb').read().decode('utf-8', errors='replace')
while q:
    p = q.popleft()
    if p in seen: continue
    seen.add(p)
    h = fetch(p)
    if h is None: print('FAIL', p); continue
    if 'One moment, please' in h[:2000]:
        os.remove('/tmp/atc/raw/' + p.replace('/', '__'))
        time.sleep(12); h = fetch(p)
        if h is None or 'One moment, please' in h[:2000]:
            if h: os.remove('/tmp/atc/raw/' + p.replace('/', '__'))
            blocked.append(p); print('BLOCKED', p, flush=True); continue
    for m in re.finditer(r'(?:href|src)\s*=\s*["\']([^"\'#]+)', h, re.I):
        u = urllib.parse.urljoin(BASE + p, m.group(1).strip())
        pu = urllib.parse.urlparse(u)
        if pu.netloc.lower() not in ('www.atruechurch.info', 'atruechurch.info'):
            ext[pu.netloc] += 1; continue
        path = urllib.parse.unquote(pu.path.lstrip('/'))
        if not path: continue
        if path.startswith(('cathen/','utility/')) or ' ' in path: continue
        if path.lower().endswith(('.html', '.htm')):
            if path not in seen: q.append(path)
        else:
            assets[path] += 1
json.dump({'blocked': blocked, 'pages': sorted(seen), 'assets': assets, 'ext': ext}, open('/tmp/atc/crawl.json', 'w'))
print(len(seen), 'pages', len(assets), 'assets')
