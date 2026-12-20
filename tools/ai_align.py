import json, re, html, difflib, glob, collections, sys
SPRITE = re.compile(r'<span class="hx"[^>]*></span>|<span class="he"[^>]*>[^<]*</span>')
HEBW = re.compile(r'[֐-׿]')
def site_plain(h):
    sprites = SPRITE.findall(h)
    k = iter(range(len(sprites)))
    t = SPRITE.sub(lambda m: chr(0xE000 + next(k)), h)
    t = re.sub(r'<br\s*/?>', ' ', t)
    t = html.unescape(re.sub(r'<[^>]+>', '', t))
    return t, len(sprites)
def md_plain(t):
    t = re.sub(r'\\([*_~|`\\])', r'\1', t)
    return t.replace('***', '').replace('**', '').replace('*', '') if '*' in t else t
def norm(t):
    return re.sub(r'\s+', ' ', t)
def align(site_html, mine_md):
    """{sprite index: Unicode Hebrew} or None"""
    s, n = site_plain(site_html)
    if n == 0: return {}
    m = md_plain(mine_md)
    # bring the strings closer: remove spaces (alignment is on non-space chars)
    sm = difflib.SequenceMatcher(None, s, m, autojunk=False)
    ops = [list(o) for o in sm.get_opcodes()]
    # Hebrew that difflib left as a bare insertion belongs to the unit next to it
    for i, (op, i1, i2, j1, j2) in enumerate(ops):
        if op != 'insert' or not HEBW.search(m[j1:j2]): continue
        best = None
        for d in (1, -1, 2, -2):
            k = i + d
            if 0 <= k < len(ops) and ops[k][0] in ('replace', 'delete') and re.search('[\ue000-\uefff]', s[ops[k][1]:ops[k][2]]):
                lo, hi = sorted((ops[k][3], j1)) if d > 0 else sorted((j2, ops[k][4]))
                gap = m[min(j2, ops[k][3]):max(j1, ops[k][4])] if False else ''
                best = k; break
        if best is None: continue
        k = best
        # merge mine range [min, max] into op k, and turn the ops between into part of it
        a, b = min(i, k), max(i, k)
        lo_j = min(ops[x][3] for x in range(a, b + 1)); hi_j = max(ops[x][4] for x in range(a, b + 1))
        lo_i = min(ops[x][1] for x in range(a, b + 1)); hi_i = max(ops[x][2] for x in range(a, b + 1))
        for x in range(a, b + 1): ops[x] = ['skip', 0, 0, 0, 0]
        ops[k] = ['replace', lo_i, hi_i, lo_j, hi_j]
    out = {}
    for op, i1, i2, j1, j2 in ops:
        if op in ('equal', 'skip'): continue
        chunk = s[i1:i2]; mine = m[j1:j2]
        pua = [c for c in chunk if 0xE000 <= ord(c) < 0xF000]
        if not pua: continue
        heb = mine.strip()
        if len(pua) == 1:
            out[ord(pua[0]) - 0xE000] = heb
        else:
            seps = re.split('[\ue000-\uefff]', chunk)[1:-1]
            parts = [heb]
            for sep in seps:
                sep = sep.strip() or ' '
                last = parts.pop()
                bits = last.split(sep, 1) if sep in last else [last, '']
                parts += [bits[0].strip(), bits[1].strip()]
            for c, p in zip(pua, parts): out[ord(c) - 0xE000] = p
    if len(out) != n: return None
    return out
