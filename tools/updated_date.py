# "Updated <date>" on the byline line of a mirrored article whose last edit we know (Daniel 2026-12-20).
#  - Darwin's own "Last updated 06-30-10" / "Last edited, October 2020" / "(Updated March, 2004)" line near the top of
#    an article is moved to the byline (Daniel: "we can move that to the byline to match").
#  - mirror-src/state.json "updated" ({"christmas.html": "2026-12-16"}) holds dates of Darwin's edits we saw:
#    tools/mirror_sync.py update sets one when Daniel approves an edit (atruechurch.info's Last-Modified date).
#    That date wins over an older line in the article.
# Articles with neither show no date. Safe to run again (a moved date stays on the byline). Called by tools/cachebust.py.
import json, os, re, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.normpath(os.path.join(HERE, '..', 'docs'))
STATE = os.path.normpath(os.path.join(HERE, '..', 'mirror-src', 'state.json'))
SPAN = re.compile(r' · <span class="upd">([^<]*)</span>')
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
STAMP = re.compile(r'\(?(?:Last\s+(?:updated|edited)|Updated|Edited)\s*[,:]?\s+'
                   r'(?:(?P<m>\d{1,2})\s*-\s*(?P<d>\d{1,2})\s*-\s*(?P<y>\d{4}|\d{2})|(?P<mon>' + '|'.join(MONTHS) + r'),?\s+(?P<yy>\d{4}))'
                   r'(?:\s*\))?\.?', re.I)
TOP = 2500  # only near the top of the article (not quotes further down)


def label_iso(iso):
    d = datetime.date.fromisoformat(iso)
    return f'Updated {MONTHS[d.month - 1]} {d.day}, {d.year}'


def label_stamp(m):
    if m.group('mon'):
        return f"Updated {m.group('mon').capitalize()} {m.group('yy')}"
    y = int(m.group('y')); y = y + (2000 if y < 50 else 1900) if y < 100 else y
    return f"Updated {MONTHS[int(m.group('m')) - 1]} {int(m.group('d'))}, {y}"


def take_stamp(h):
    """Find Darwin's date line near the top of the article body in page HTML h; return (h without it, label) or (h, None).
    Works on the HTML text itself (no re-serializing), so nothing else on the page changes."""
    i = h.find('<div class="body">')
    if i < 0: return h, None
    parts = re.split(r'(<[^>]+>)', h[i:])
    text, owner = '', []  # owner[k] = (part index, offset in part)
    for n, seg in enumerate(parts):
        if seg.startswith('<'): continue
        for o in range(len(seg)): owner.append((n, o))
        text += seg
    m = STAMP.search(text, 0, TOP)
    if not m: return h, None
    cut = {}
    for k in range(m.start(), m.end()):
        n, o = owner[k]; cut.setdefault(n, set()).add(o)
    first = min(cut)
    for n, offs in cut.items():
        parts[n] = ''.join(c for o, c in enumerate(parts[n]) if o not in offs)
    # a <br/> just before the removed words goes too, if nothing but closing tags or space follows the words
    j = first - 1
    while j >= 0 and (parts[j] == '' or (not parts[j].startswith('<') and not parts[j].strip()) or re.match(r'<(span|b|strong|em|i)\b', parts[j])): j -= 1
    k = max(cut) + 1
    while k < len(parts) and (not parts[k].strip() or parts[k].startswith('</')):
        if parts[k].startswith('</') and re.match(r'</(p|div|h\d|blockquote|li)>', parts[k]): break
        k += 1
    rest = parts[k] if k < len(parts) else ''
    if j >= 0 and re.match(r'<br\s*/?>$', parts[j]) and (rest.startswith('</') or rest.startswith('<br')): parts[j] = ''
    body = ''.join(parts)
    # wrappers the words leave empty (only right where they were)
    lo = len(''.join(parts[:max(0, j - 4)])); hi = len(''.join(parts[:k + 1])) + 20
    seg = body[lo:hi]
    for _ in range(4):
        seg = re.sub(r'<(span|b|strong|em|i|p|h[1-6]|div)(\s[^>]*)?>(?:\s|<br\s*/?>)*</\1>\n?', '', seg)
    return h[:i] + body[:lo] + seg + body[hi:], label_stamp(m)


# A bare date line opening an article ("July 2001", "12-21-93"): the date Darwin wrote it (Daniel 2026-12-20,
# Calvinism & Arminianism), also in parentheses ("(April 2001)", Daniel 2026-12-22, Charles Spurgeon). Shown on the byline as written, without "Updated".
_DATE = (r'(?:(?P<mon>' + '|'.join(MONTHS) + r')[.,]?\s+(?:(?P<day>\d{1,2})(?:st|nd|rd|th)?,?\s+)?(?P<yr>\d{4})'
         r'|(?P<m>\d{1,2})[-/](?P<d>\d{1,2})[-/](?P<y>\d{4}|\d{2}))')
_INLINE = r'(?:\s|&nbsp;|<(?!/?(?:p|div|h\d|blockquote|img)\b)[^>]+>)*'
BARE = re.compile(r'<(p|h[1-6]|div)\b[^>]*>' + _INLINE + r'\(?' + _DATE + r'\)?\.?' + _INLINE + r'</\1>\n?', re.I)


def take_bare(h):
    i = h.find('<div class="body">')
    if i < 0: return h, None
    m = BARE.search(h, i)
    if not m or re.sub(r'<[^>]+>|&nbsp;|\s', '', h[i:m.start()]): return h, None  # only the article's first line
    if m.group('mon'):
        lab = m.group('mon').capitalize() + (f" {int(m.group('day'))}," if m.group('day') else '') + ' ' + m.group('yr')
    else:
        y = int(m.group('y')); y = y + (2000 if y < 50 else 1900) if y < 100 else y
        lab = f"{MONTHS[int(m.group('m')) - 1]} {int(m.group('d'))}, {y}"
    return h[:m.start()] + h[m.end():], lab


def apply_all():
    dates = json.load(open(STATE)).get('updated', {}) if os.path.exists(STATE) else {}
    k = 0
    for name in sorted(os.listdir(f'{D}/atc')):
        f = f'{D}/atc/{name}/index.html'
        if not os.path.isfile(f): continue
        s = open(f, encoding='utf-8').read()
        if '<p class="crumbs">' not in s: continue
        old = SPAN.search(s)
        lab = old.group(1) if old else None
        t = s
        t, got = take_stamp(t)
        if got: lab = got
        t, got = take_bare(t)
        if got and not (lab and lab.startswith('Updated')): lab = got
        page = next((p for p in dates if os.path.splitext(p)[0] == name), None)
        if page: lab = label_iso(dates[page])
        t = SPAN.sub('', t)
        if lab:
            t = re.sub(r'(<p class="crumbs">.*?)(</p>)', lambda m: m.group(1) + f' · <span class="upd">{lab}</span>' + m.group(2), t, count=1, flags=re.S)
        if t != s:
            open(f, 'w', encoding='utf-8').write(t); k += 1
    return k


if __name__ == '__main__':
    print('pages with updated date changed:', apply_all())
