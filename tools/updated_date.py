# "Updated <date>" on the byline line of a mirrored article whose last edit we know (Daniel 2026-12-20).
# The dates are in mirror-src/state.json "updated" ({"christmas.html": "2026-12-16"}): tools/mirror_sync.py update
# sets one when Daniel approves Darwin's edit (from atruechurch.info's Last-Modified header). Articles with no known
# date show none. Safe to run again. Called by tools/cachebust.py.
import json, os, re, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.normpath(os.path.join(HERE, '..', 'docs'))
STATE = os.path.normpath(os.path.join(HERE, '..', 'mirror-src', 'state.json'))
SPAN = re.compile(r' · <span class="upd">[^<]*</span>')


def label(iso):
    d = datetime.date.fromisoformat(iso)
    return f'Updated {d.strftime("%B")} {d.day}, {d.year}'


def apply_all():
    dates = json.load(open(STATE)).get('updated', {}) if os.path.exists(STATE) else {}
    k = 0
    for name in os.listdir(f'{D}/atc'):
        f = f'{D}/atc/{name}/index.html'
        if not os.path.isfile(f): continue
        s = open(f, encoding='utf-8').read()
        page = next((p for p in dates if os.path.splitext(p)[0] == name), None)
        t = SPAN.sub('', s)
        if page:
            t = re.sub(r'(<p class="crumbs">.*?)(</p>)', lambda m: m.group(1) + f' · <span class="upd">{label(dates[page])}</span>' + m.group(2), t, count=1, flags=re.S)
        if t != s:
            open(f, 'w', encoding='utf-8').write(t); k += 1
    return k


if __name__ == '__main__':
    print('pages with updated date changed:', apply_all())
