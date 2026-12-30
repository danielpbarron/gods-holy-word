import html, json, os, pickle, re, sys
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

# Darwin's own corrections to his printed PDF (tools/author_corrections.json). A verse: "from" and "to" ({12} = the mark of
# footnote 12), "new" (a verse that is missing), "renumber", or "split" (the words where the verse "as" begins). A footnote:
# "note" with "from" and "to" as they are read, or "removed" (a "verse" entry takes out its mark; the other footnotes keep their numbers).
# "added": a footnote that the printed book does not have, as it stands on the page (a "verse" entry puts its mark in; it takes the
# book's next free number and stands in the chapter's list where its mark stands in the text).
CORR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'author_corrections.json'), encoding='utf-8'))
MARK = lambda n: f'<span class="v" id="v{n}">{n}</span>'
REMOVED = {(c['book'], c['note']) for c in CORR if c.get('removed')}

def apply_corrections(sl, chapters):
    for c in CORR:
        if c['book'] != sl or isinstance(c.get('note'), int): continue      # a number is a footnote; words are a remark on the entry
        ch = next(x for x in chapters if x['n'] == c['chapter'])
        v = c['verse']; s = '\n'.join(ch['paras'])
        if 'new' in c:
            i = s.index(MARK(v + 1)); s = f"{s[:i]}{MARK(v)} {c['new']} {s[i:]}"
        elif 'renumber' in c:
            assert s.count(MARK(v)) == 1, c
            s = s.replace(MARK(v), MARK(c['renumber']))
        elif 'split' in c and f"{MARK(v)} {c['split']}" in s:      # printed with the number of the verse before
            s = s.replace(f"{MARK(v)} {c['split']}", f"{MARK(c['as'])} {c['split']}")
        else:
            i = s.index(MARK(v)) + len(MARK(v)); j = s.find('<span class="v"', i); j = len(s) if j < 0 else j
            verse = re.sub(r'<sup class="fn"><a data-n="(\d+)">\d+</a></sup>', r'{\1}', s[i:j])
            if 'split' in c: x, y = c['split'], f"{MARK(c['as'])} {c['split']}"
            else: x, y = c['from'], c['to']
            assert len(re.findall(re.escape(x).replace(r'\ ', r'\s+'), verse)) == 1, ('author correction not found once', c)
            verse = re.sub(re.escape(x).replace(r'\ ', r'\s+'), lambda m: y, verse)
            s = s[:i] + re.sub(r'\{(\d+)\}', r'<sup class="fn"><a data-n="\1">\1</a></sup>', verse) + s[j:]
        ch['paras'] = s.split('\n')

def apply_note_corrections(sl, n, h):
    for c in CORR:
        if c['book'] == sl and c.get('note') == n and 'from' in c:
            gap = r'(?:<[^>]+>)*'      # the words can stand in several pieces
            m = re.findall(gap.join(re.escape(html.escape(x, quote=False)) for x in c['from']), h)
            assert len(m) == 1, ('author correction not found once', c)
            h = h.replace(m[0], html.escape(c['to'], quote=False))
    return h

def add_notes(sl, c, notes):
    for x in CORR:
        if x['book'] == sl and 'added' in x and x['chapter'] == c['n']:
            order = [int(n) for n in re.findall(r'<sup class="fn"><a data-n="(\d+)">', '\n'.join(c['paras']))]
            assert order.count(x['note']) == 1, ('the mark of an added footnote is not in its chapter once', x)
            after = order[:order.index(x['note'])]      # the footnotes whose marks stand before it
            i = max([k + 1 for k, (n, _) in enumerate(notes) if n in after], default=0)
            notes.insert(i, [x['note'], ' ' + x['added']])
    return notes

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
            if toks is None or (sl, n) in REMOVED: continue
            h = join_runs(toks)
            h = re.sub(r'\x00(\d+)\x00', r'<sup>\1</sup>', h)
            h = refs.link(apply_note_corrections(sl, n, h), name, c['n'])
            notes.append([n, h])
        c['notes'] = add_notes(sl, c, notes)
        del c['refs']
        for p in c['paras'] + [x[1] for x in notes]:
            for f in re.findall(r'data-f="(\w+)"', p): frag_used.setdefault(sl, []).append(f)
    book = {'slug': sl, 'name': name, 'src': 'darwin',
            'title_refs': title_refs, 'sub': [sub[0], sub[1]] if sub else None,
            'chapters': chapters}
    json.dump(book, open(f'{OUT}/{sl}.json', 'w'), ensure_ascii=False)
    print(sl, len(chapters), sum(len(c['notes']) for c in chapters), os.path.getsize(f'{OUT}/{sl}.json') // 1024, 'KB', len(frag_used.get(sl, [])), 'frags')
json.dump(frag_used, open('/tmp/site/raw/frag_used.json', 'w'))
