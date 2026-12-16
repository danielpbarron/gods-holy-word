# Parse Darwin Fish's God's Holy Word PDFs (pre-extracted char json) into structured books
import json, re, sys, html as H
sys.path.insert(0, '/tmp/site/scripts')
from lines import page_lines
from conv import heb, grk, graeca, HEB_MARK

BOOKS1 = ['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','Ruth','1 Samuel','2 Samuel','1 Kings','2 Kings']
BOOKS2 = ['Matthew','Mark','Luke','John','Acts','Romans']
HEBFONTS = ('HebraicaII',)
GRKFONTS = ('OLBGRK', 'GraecaII')
HEBU = re.compile(r'[֐-׿יִ-ﭏ]')

def esc(t): return H.escape(t, quote=False)

def fix_unicode_heb(t):
    # reverse maximal hebrew segments (hebrew chars + inner spaces/marks) that were extracted in visual order
    def rv(m):
        seg = m.group(0)
        # split into clusters: base + combining marks
        cl = re.findall(r'[^֑-ׇ]?[֑-ׇ]*', seg)
        cl = [c for c in cl if c]
        return ''.join(reversed(cl))
    return re.sub(r'[א-תיִ-ﭏ][֑-תיִ-ﭏ־ ]*[א-תיִ-ﭏ֑-ׇ]|[א-ת]', rv, t)

def merge_heb(runs):
    """merge Hebraica runs on one line (with whitespace runs between) and glue lone marks"""
    out = []
    i = 0
    while i < len(runs):
        r = runs[i]
        if r['f'] in HEBFONTS and not r['sup']:
            parts = [r['t']]
            j = i + 1
            while j < len(runs):
                rj = runs[j]
                if rj['f'] in HEBFONTS and not rj['sup']:
                    parts.append(rj['t']); j += 1
                elif rj['t'].strip() == '' and j + 1 < len(runs) and runs[j+1]['f'] in HEBFONTS:
                    parts.append(' '); j += 1
                else:
                    break
            s = ''.join(parts)
            lead = len(s) - len(s.lstrip(' ')); trail = len(s) - len(s.rstrip(' '))
            core = s.strip(' ')
            toks = core.split(' ')
            g = []
            for tk in toks:
                if tk == '': continue
                if g and all(c in HEB_MARK for c in tk):
                    g[-1] += tk
                else:
                    g.append(tk)
            core = ' '.join(g)
            nr = dict(r); nr['t'] = core; nr['lead'] = lead > 0; nr['trail'] = trail > 0
            out.append(nr)
            i = j
        else:
            out.append(r); i += 1
    return out

def run_html(r):
    f, t = r['f'], r['t']
    if f in HEBFONTS:
        core = heb(t)
        s = ('' if not r.get('lead') else ' ') + f'<span class="he" lang="he" dir="rtl">{esc(core)}</span>' + (' ' if r.get('trail') else '')
        return s
    if f in GRKFONTS:
        return f'<span class="gr" lang="grc">{esc(graeca(t) if f == "GraecaII" else grk(t))}</span>'
    if f == 'HEBIMG':
        return re.sub(r'\u27e6(\w+)\u27e7', lambda m: f' <img class="hx" data-f="{m.group(1)}" alt="Hebrew"> ', t)
    if f == 'SUP':
        return f'<sup>{esc(t)}</sup>'
    if f == 'Bwhebb' or f == 'OLBHEB':
        return esc(t)  # rare; punctuation mostly
    t2 = esc(t)
    if HEBU.search(t):
        t2 = fix_unicode_heb(t2)
        t2 = re.sub(r'([֐-׿יִ-ﭏ][֐-׿יִ-ﭏ\s]*[֐-׿יִ-ﭏ]|[א-ת])', r'<span class="he" lang="he" dir="rtl">\1</span>', t2)
    if 'Italic' in f: t2 = f'<i>{t2}</i>' if t2.strip() else t2
    if 'Bold' in f and 'Bookman' not in f: t2 = f'<b>{t2}</b>' if t2.strip() else t2
    return t2

class SupSplitter:
    def __init__(self): self.next = 1
    def split(self, s):
        s = s.strip(); out = []
        while s:
            k = str(self.next)
            if s.startswith(k):
                out.append(self.next); s = s[len(k):]; self.next += 1; continue
            # try to resync: find the shortest leading number such that remaining splits consecutively
            ok = False
            for L in range(1, min(5, len(s)) + 1):
                n = int(s[:L]); rest = s[L:]; m = n + 1; tmp = rest
                while tmp and tmp.startswith(str(m)): tmp = tmp[len(str(m)):]; m += 1
                if not tmp:
                    out.append(n); s = s[L:]; self.next = n + 1; ok = True; break
            if not ok:
                n = int(re.match(r'\d+', s).group(0)) if re.match(r'\d+', s) else None
                if n is None: break
                out.append(n); s = s[len(str(n)):]; self.next = n + 1
        return out

def parse_volume(path, books, first, last, fragpath='', vtag=''):
    pages = json.load(open(path))
    FR = json.load(open(fragpath)) if fragpath else {}
    sup = SupSplitter()
    bi = -1
    book = None
    res = {}
    pending = set()
    cur_note = None
    last_note = 0
    para_open = False
    prev_x1 = 999
    def newbook(name):
        nonlocal book
        book = {'name': name, 'heads': [], 'chapters': [], 'notes': {}, 'pre': []}
        res[name] = book
    def cur_chapter():
        if not book['chapters']:
            book['chapters'].append({'n': 0, 'paras': [[]]})
        return book['chapters'][-1]
    def add(tok):
        ch = cur_chapter()
        ch['paras'][-1].append(tok)
    def newpara():
        ch = cur_chapter()
        if ch['paras'][-1]: ch['paras'].append([])
    for pi in range(first, last + 1):
        pg = pages[pi]
        lines = page_lines(pg, frags=FR.get(str(pi)), tag=f'{vtag}_{pi}')
        lines = [L for L in lines if L['b'] > 56 and not (L['b'] > 745 and re.fullmatch(r'\s*\d+\s*', ''.join(r['t'] for r in L['runs'])))]
        in_notes = False
        for L in lines:
            runs = [r for r in L['runs']]
            txt = ''.join(r['t'] for r in runs)
            if not txt.strip(): continue
            main = [r for r in runs if not r['sup'] and r['t'].strip()]
            if not main:
                # only superscripts on a line (rare); treat as refs in body
                if not in_notes:
                    for r in runs:
                        if re.fullmatch(r'\s*\d+\s*', r['t']):
                            for n in sup.split(r['t']): add(('ref', n)); pending.add(n)
                continue
            mf = main[0]
            is_body = (not in_notes) and ((mf['f'].startswith('Bookman') and mf['s'] >= 11.5) or (mf['s'] >= 16 and L['x'] > 100))
            if is_body:
                bold = mf['f'].endswith('Bold')
                head_txt = ''.join(r['t'] for r in main).strip()
                if mf['s'] >= 16 and L['x'] > 100 and not re.match(r'^\d+\s*\[', head_txt):
                    # book title or subtitle heading
                    name = re.sub(r'\s+', ' ', head_txt)
                    nm = name.replace(' ', '')
                    hit = [b for b in books if b.replace(' ', '') == nm]
                    if hit:
                        newbook(hit[0]); sup.next = 1; last_note = 0; cur_note = None
                        lvl = 'title'
                    else:
                        lvl = 'sub'
                    refs = []
                    for r in runs:
                        if r['sup'] and re.fullmatch(r'\s*\d+\s*', r['t']): refs += sup.split(r['t'])
                    for n in refs: pending.add(n)
                    book['heads'].append((lvl, name, refs))
                    continue
                # chapter start?
                if re.match(r'^\d+$', mf['t'].strip()) and mf['s'] >= 13:
                    n = int(mf['t'].strip())
                    book['chapters'].append({'n': n, 'paras': [[]]})
                    runs = runs[runs.index(mf) + 1:]
                elif L['x'] > 64:
                    newpara()
                for r in runs:
                    if r['sup'] and re.fullmatch(r'\s*\d+\s*', r['t']):
                        for n in sup.split(r['t']): add(('ref', n)); pending.add(n)
                    elif r['sup']:
                        book.setdefault('oddsup', []).append(r['t']); add(('text', dict(r, sup=False, f='SUP')))
                    else:
                        add(('text', r))
                add(('eol', None))
            else:
                in_notes = True
                # note line
                runs = merge_heb(runs)
                first_t = runs[0]['t']
                m = re.match(r'^\s*(\d+)(?=\s|$)', first_t) if not runs[0]['sup'] else None
                ok = bool(m and int(m.group(1)) in pending and (int(m.group(1)) == last_note + 1 or (L['x'] < 64 and int(m.group(1)) > last_note)))
                if not ok and not runs[0]['sup']:
                    m = re.match(r'^\s*(\d+)(?=[^\d:,.;)\-])', first_t)
                    ok = bool(m and int(m.group(1)) == last_note + 1 and int(m.group(1)) in pending)
                if not ok and not runs[0]['sup'] and (last_note + 1) in pending and first_t.lstrip().startswith(str(last_note + 1)) and len(str(last_note+1)) >= 3:
                    m = re.match(r'^\s*(' + str(last_note + 1) + ')', first_t); ok = True
                if ok and runs[0]['f'].startswith(('Times', 'Bookman')):
                    n = int(m.group(1))
                    pending.discard(n); last_note = n
                    rest = dict(runs[0]); rest['t'] = first_t[m.end():].lstrip()
                    runs = ([rest] if rest['t'] else []) + runs[1:]
                    cur_note = []
                    book['notes'][n] = cur_note
                elif cur_note is not None and L['x'] > 64 and prev_x1 < 470:
                    cur_note.append(('br', None))
                prev_x1 = L['x1']
                if cur_note is None:
                    book['pre'].append(txt); continue
                for r in runs:
                    if r['sup']:
                        cur_note.append(('text', dict(r, t=r['t'])))
                    else:
                        cur_note.append(('text', r))
                cur_note.append(('eol', None))
    return res

def join_runs(tokens, verse_spans=True):
    """turn a token list into html; handles eol joining"""
    out = []
    for kind, v in tokens:
        if kind == 'text':
            out.append(('t', run_html(v), v))
        elif kind == 'eol':
            out.append(('eol', None, None))
        elif kind == 'br':
            out.append(('br', None, None))
        elif kind == 'ref':
            out.append(('ref', v, None))
    s = ''
    for k, h, r in out:
        if k == 't': s += h
        elif k == 'eol':
            st = s.rstrip()
            if st.endswith('-') and not st.endswith(' -'):
                s = st
            else:
                s = st + ' '
        elif k == 'br': s = s.rstrip() + '<br>'
        elif k == 'ref': s = s.rstrip(' ') + f'\x00{h}\x00' if s.endswith(' ') and False else s + f'\x00{h}\x00'
    s = re.sub(r'[ \t]+', ' ', s).strip()
    s = s.replace('<br> ', '<br>')
    return s

if __name__ == '__main__':
    import pickle
    v1 = parse_volume('/tmp/site/raw/v1.json', BOOKS1, 8, 675, '/tmp/site/raw/hf1.json', 'v1')
    v2 = parse_volume('/tmp/site/raw/v2.json', BOOKS2, 2, 310, '/tmp/site/raw/hf2.json', 'v2')
    pickle.dump({**v1, **v2}, open('/tmp/site/raw/darwin.pkl', 'wb'))
    for name, b in {**v1, **v2}.items():
        refs = [t[1] for c in b['chapters'] for p in c['paras'] for t in p if t[0] == 'ref'] + [n for h in b['heads'] for n in h[2]]
        missing = [n for n in refs if n not in b['notes']]
        orphan = [n for n in b['notes'] if n not in set(refs)]
        print(name, 'oddsup', b.get('oddsup',[])[:8], 'chapters', len([c for c in b['chapters'] if c['n']]), 'nums', [c['n'] for c in b['chapters']][:3], '...', [c['n'] for c in b['chapters']][-1], 'refs', len(refs), 'notes', len(b['notes']), 'missing', missing[:10], len(missing), 'orphan', orphan[:10], len(orphan), 'pre', len(b['pre']))
