import pickle, json, re, sys, os
sys.path.insert(0, '/tmp/site/scripts')
from darwin import join_runs, run_html, esc
import refs

D = pickle.load(open('/tmp/site/raw/darwin.pkl', 'rb'))
OUT = '/tmp/site/data'; os.makedirs(OUT, exist_ok=True)

def body_html(tokens, chn):
    s = join_runs(tokens)
    s = re.sub(r'\[(\d+)\]', lambda m: f'<span class="v" id="v{m.group(1)}">{m.group(1)}</span>', s)
    s = re.sub(r'\x00(\d+)\x00', lambda m: f'<sup class="fn"><a data-n="{m.group(1)}">{m.group(1)}</a></sup>', s)
    s = re.sub(r' +(<sup class="fn">)', r'\1', s)
    return s

# Darwin's own corrections to his printed PDF (tools/author_corrections.json)
CORR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'author_corrections.json'), encoding='utf-8'))

def apply_corrections(sl, chapters):
    for c in CORR:
        if c['book'] != sl: continue
        for ch in chapters:
            if ch['n'] != c['chapter']: continue
            hits = [i for i, p in enumerate(ch['paras']) if c['from'] in p]
            assert len(hits) == 1, ('author correction not found once', c)
            ch['paras'][hits[0]] = ch['paras'][hits[0]].replace(c['from'], c['to'], 1)

frag_used = {}
for name, b in D.items():
    sl = refs.slug(name)
    chapters = []
    title_refs = []
    sub = None
    for lvl, text, rr in b['heads']:
        if lvl == 'title': title_refs += rr
        else: sub = (text, rr)
    for c in b['chapters']:
        if not c['n']: continue
        paras = [body_html(p, c['n']) for p in c['paras'] if p]
        paras = [p for p in paras if re.sub(r'<[^>]+>', '', p).strip()]
        nrefs = []
        for p in c['paras']:
            nrefs += [t[1] for t in p if t[0] == 'ref']
        chapters.append({'n': c['n'], 'paras': paras, 'refs': nrefs})
    apply_corrections(sl, chapters)
    # head notes go to chapter 1
    head_refs = title_refs + (sub[1] if sub else [])
    chapters[0]['refs'] = head_refs + chapters[0]['refs']
    for c in chapters:
        notes = []
        for n in c['refs']:
            toks = b['notes'].get(n)
            if toks is None: continue
            h = join_runs(toks)
            h = re.sub(r'\x00(\d+)\x00', r'<sup>\1</sup>', h)
            h = refs.link(h, name, c['n'])
            notes.append([n, h])
        c['notes'] = notes
        del c['refs']
        for p in c['paras'] + [x[1] for x in notes]:
            for f in re.findall(r'data-f="(\w+)"', p): frag_used.setdefault(sl, []).append(f)
    book = {'slug': sl, 'name': name, 'src': 'darwin',
            'title_refs': title_refs, 'sub': [sub[0], sub[1]] if sub else None,
            'chapters': chapters}
    json.dump(book, open(f'{OUT}/{sl}.json', 'w'), ensure_ascii=False)
    print(sl, len(chapters), sum(len(c['notes']) for c in chapters), os.path.getsize(f'{OUT}/{sl}.json') // 1024, 'KB', len(frag_used.get(sl, [])), 'frags')
json.dump(frag_used, open('/tmp/site/raw/frag_used.json', 'w'))
