import json, re
from refs import CANON, slug
SP = json.load(open('/tmp/site/raw/sprites.json'))
K = 0.36
DAR = ['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','Ruth','1 Samuel','2 Samuel','1 Kings','2 Kings','Matthew','Mark','Luke','John','Acts','Romans']
def fix(h, sl):
    def img(m):
        x, y, w, hh = SP[sl]['pos'][m.group(1)]
        st = f"background-image:url(sprites/{sl}.webp);width:{w*K:.1f}px;height:{hh*K:.1f}px;background-position:-{x*K:.1f}px -{y*K:.1f}px;background-size:{SP[sl]['w']*K:.1f}px {SP[sl]['h']*K:.1f}px"
        return f'<span class="hx" role="img" aria-label="Hebrew" style="{st}"></span>'
    h = re.sub(r'\s*<img class="hx" data-f="(\w+)" alt="Hebrew">\s*', lambda m: ' ' + img(m) + ' ', h)
    h = h.replace('</b> <b>', ' ').replace('</i> <i>', ' ')
    h = re.sub(r'\(\s+(<span class="hx")', r'(\1', h)
    h = re.sub(r'(></span>)\s+([,;.)\]])', r'\1\2', h)
    h = re.sub(r'  +', ' ', h)
    return h
for name in DAR:
    sl = slug(name); p = f'/tmp/site/data/{sl}.json'
    b = json.load(open(p))
    for c in b['chapters']:
        c['paras'] = [{'t': 'p', 'h': fix(x, sl)} if isinstance(x, str) else x for x in c['paras']]
        c['notes'] = [[n, fix(h, sl)] for n, h in c['notes']]
    if sl in SP: b['sprite'] = f'sprites/{sl}.webp'
    json.dump(b, open(p, 'w'), ensure_ascii=False)
print('ok')
