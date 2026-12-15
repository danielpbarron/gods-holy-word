import re, sys, html as H, json
sys.path.insert(0, '/tmp/ntr'); from linkrefs import link
src, slug, out = sys.argv[1], sys.argv[2], sys.argv[3]
md = open(src, encoding='utf-8').read().replace('&#91;', '\\[')
lines = md.split('\n')
title = lines[0][2:].strip()
book = title.split(',')[0]
notes = {}; body = []
for l in lines[1:]:
    m = re.match(r'^\[\^(\d+)\]: (.*)$', l)
    if m: notes[int(m.group(1))] = m.group(2)
    else: body.append(l)
# split into blocks
blocks = [b.strip() for b in '\n'.join(body).split('\n\n') if b.strip()]
about, chapters, cur = [], [], None
for b in blocks:
    if re.match(r'^Dec \d|^[A-Z][a-z]{2} \d+, \d{4}', b): continue
    if b.startswith('## About'): cur = 'about'; continue
    m = re.match(r'^## (.*?)(\[\^\d+\])? (\d+)$', b)
    if m:
        cur = {'n': int(m.group(3)), 'hfn': m.group(2), 'blocks': []}; chapters.append(cur); continue
    if cur == 'about': about.append(b)
    elif isinstance(cur, dict): cur['blocks'].append(b)

# ---- lowercase lord ----
def lower_outside_quotes(t, state):
    return t
def _unused(t,state):
    out = []; i = 0
    for part in re.split(r'(")', t):
        if part == '"': state[0] = not state[0]; out.append(part); continue
        if not state[0]:
            part = re.sub(r'\bin the Lord\b', 'in lord', part) if EPH_OK(part) else part
            part = re.sub(r'(?<!\{)\bLord\b(?! of hosts)(?!\})', 'lord', part)
        out.append(part)
    return ''.join(out)
def EPH_OK(part):  # Eph 1:15 has articular ἐν τῷ κυρίῳ
    return not (slug == 'ephesians' and 'faith in the Lord Joshua' in part)
def fix_note(t):
    if re.search(r'Yehvah|LORD|יהוה|Yehovah', t): return t
    return re.sub(r'(\) (?:- )?")([^"]*)(")', lambda m: m.group(1)+re.sub(r'(?<!\{)\bLord\b(?!\})','lord',m.group(2))+m.group(3), t)
for c in chapters:
    st = [False]
    c['blocks'] = [lower_outside_quotes(b, st) for b in c['blocks']]
    for a,b2 in [('received in Lord','received in lord'),("who knew Lord's mind","who knew lord's mind")]:
        c['blocks'] = [x.replace(a,b2) for x in c['blocks']]
alltext = ' '.join(x for c in chapters for x in c['blocks'])
def fix_note2(t):
    if not re.search(r'Yehvah|LORD|יהוה|Yehovah', t): return fix_note(t)
    def g(m):
        lo = re.sub(r'(?<!\{)\bLord\b(?!\})','lord',m.group(2))
        return m.group(1)+(lo if lo != m.group(2) and lo in alltext else m.group(2))+m.group(3)
    return re.sub(r'(\) (?:- )?")([^"]*)(")', g, t)
notes = {k: v for k, v in notes.items()}
for c in chapters: c['blocks']=[x.replace('{Lord}','Lord') for x in c['blocks']]
about = [re.sub(r'in Old Testament quotations "Lord" stands for Yehvah',
   'κύριος is lowercase "lord" ("our lord Joshua Christ," "in lord"), as in Darwin\'s Romans, except in Old Testament quotations, where "Lord" stands for Yehvah', a) for a in about]
about = [a.replace('In Old Testament quotations, κύριος (kurios) "Lord" stands for Yehvah', 'Elsewhere κύριος (kurios) is lowercase "lord" ("our lord Joshua Christ," "in lord"), as in Darwin\'s Romans. In Old Testament quotations, κύριος (kurios) "Lord" stands for Yehvah') for a in about]

import linkrefs
_valid = set()
for _c in chapters:
    for _b in _c['blocks']:
        for _v in re.findall(r'\\\[(\d+)\\\]', _b): _valid.add((_c['n'], int(_v)))
linkrefs.VALID = _valid
GKDESC = 'Hodges-Farstad Majority Text, checked against Robinson-Pierpont' if slug=='revelation' else 'Robinson-Pierpont Byzantine text, checked against Hodges-Farstad'
# ---- inline md -> html ----
def inl(t):
    t = H.escape(t, quote=False)
    t = t.replace('\\[', '\x01').replace('\\]', '\x02').replace('\\*', '\x03').replace('\\_', '_')
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)', r'<i>\1</i>', t)
    t = re.sub(r'\[\^(\d+)\]', lambda m: f'<sup class="fn"><a href="#fn{m.group(1)}" id="r{m.group(1)}">{m.group(1)}</a></sup>', t)
    t = t.replace('\x03', '*')
    return t
def verses(t, ch=0):
    t = inl(t)
    t = re.sub(r'^(\d+)\x01(\d+)\x02', lambda m: f'<b class="ch">{m.group(1)}</b><span class="v" id="v{ch}-{m.group(2)}">[{m.group(2)}]</span>', t)
    t = re.sub(r'\x01(\d+)\x02', lambda m: f'<span class="v" id="v{ch}-{m.group(1)}">[{m.group(1)}]</span>', t)
    return t.replace('\x01', '[').replace('\x02', ']')
def fnrefs(t): return [int(x) for x in re.findall(r'\[\^(\d+)\]', t)]

o = []
o.append(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{H.escape(title)}</title>')
o.append(f'<meta name="claude:search" content="{H.escape(book)}: Claude\'s rendering from the Greek ({GKDESC}) in the style of Darwin Fish\'s God\'s Holy Word translation, with footnotes on Greek words, variants and parallels. Not Darwin Fish\'s own work.">')
o.append('<style>' + open('/tmp/ntr/style.css').read() + '</style></head><body><main>')
o.append('<div class="label">Claude\'s rendering in the style of Darwin Fish\'s <i>God\'s Holy Word</i>. Not Darwin Fish\'s translation.</div>')
o.append('<section class="intro">')
for i, a in enumerate(about):
    h = inl(a)
    if i == 0: h = h.replace('This is not Darwin Fish\'s translation.', '<b>This is not Darwin Fish\'s translation.</b>', 1)
    o.append(f'<p>{h}</p>')
o.append('</section>')
nav = ' '.join(f'<a href="#c{c["n"]}">{c["n"]}</a>' for c in chapters)
o.append(f'<nav class="chapters"><span>Chapters</span> {nav}</nav>')
o.append('<article class="book">')
h1fn = chapters[0]['hfn']
o.append(f'<h1>{H.escape(book)}{inl(h1fn) if h1fn else ""}</h1>')
used = set()
def notelist(ns, ch=1):
    ns = [n for n in ns if n in notes and n not in used]
    if not ns: return ''
    used.update(ns)
    li = ''.join(f'<li id="fn{n}">{link(inl(notes[n]), book, ch)} <a href="#r{n}" class="back">↩</a></li>' for n in ns)
    return f'<ol class="notes" start="{ns[0]}">{li}</ol>'
if h1fn: o.append(notelist(fnrefs(h1fn), chapters[0]['n']))
for c in chapters:
    o.append(f'<section class="chapter" id="c{c["n"]}">')
    refs = []
    for b in c['blocks']:
        refs += fnrefs(b)
        if b.startswith('>'):
            ls = [re.sub(r'\\$', '', x.lstrip('> ').strip()).strip() for x in b.split('\n')]
            o.append('<div class="poem">' + ''.join(f'<div class="l">{verses(x, c["n"])}</div>' for x in ls if x) + '</div>')
        elif re.match(r'^\*\*[^*]+\*\*(\[\^\d+\])?$', b):
            o.append(f'<p class="title">{inl(b)}</p>')
        else:
            o.append(f'<p>{verses(b, c["n"])}</p>')
    o.append(notelist(refs, c['n'])); o.append('</section>')
o.append('</article>')
o.append(f'<footer class="label">End of {H.escape(book)}. This is Claude\'s rendering in the style of Darwin Fish\'s <i>God\'s Holy Word</i>. It has not been reviewed or approved by Darwin Fish and should not be quoted as his work.</footer>')
o.append('</main></body></html>')
open(out, 'w', encoding='utf-8').write('\n'.join(o))
missing = set(notes) - used
print(out, len(chapters), 'chapters', len(notes), 'notes', 'UNUSED', sorted(missing)[:10] if missing else '')
