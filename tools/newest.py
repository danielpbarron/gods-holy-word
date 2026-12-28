# The five newest articles on the home page (Daniel 2026-12-24): the ones most recently put on the Articles list, not the ones
# most recently edited. Unlisted articles never show. tools/listed.json keeps when each article was first listed; a link
# that is new to the list is given the time of this run, so listing an article is all it takes. Where several were listed
# together, the second time in an entry (when the article's page was first made) puts them in order. Run by tools/cachebust.py.
import datetime, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.normpath(os.path.join(HERE, '..', 'docs'))
STATE = os.path.join(HERE, 'listed.json')
LINK = re.compile(r'<li><a href="([^"]+)">(.*?)</a>( <span class="by">\(by Claude\)</span>)?</li>', re.S)
PART = re.compile(r'<!--newest-->.*?<!--/newest-->', re.S)
COUNT = 5
MIRRORED = '2026-12-17'   # the articles listed before this day came with the mirror, all together: none of them is "newest"


def listed(page):
    """[(article folder under docs/, name on the list, whether Claude wrote it)] from the Articles list's HTML."""
    out = []
    for href, name, claude in (m.groups() for u in re.findall(r'<ul class="list">(.*?)</ul>', page, re.S) for m in LINK.finditer(u)):
        out.append((os.path.normpath(os.path.join('atc/articles', href)), html.unescape(name), bool(claude)))
    return out


def block(arts, when):
    arts = [a for a in arts if when[a[0]] >= MIRRORED]
    if not arts: return '<!--newest--><!--/newest-->'
    top = sorted(arts, key=lambda a: a[1].lower())
    top.sort(key=lambda a: when[a[0]], reverse=True)
    rows = ''.join(f'<li><a href="../{path}/">{html.escape(name, quote=False)}</a>'
                   + (' <span class="by">(by Claude)</span>' if claude else '') + '</li>' for path, name, claude in top[:COUNT])
    return f'<!--newest--><div class="newest"><h2>Newest articles</h2><ul>{rows}</ul></div><!--/newest-->'


def apply():
    arts = listed(open(f'{D}/atc/articles/index.html', encoding='utf-8').read())
    when = json.load(open(STATE, encoding='utf-8')) if os.path.exists(STATE) else {}
    before = len(when)
    when = {p: t for p, t in when.items() if p in {a[0] for a in arts}}   # one taken off the list counts as new when it is put back
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    new = [a[0] for a in arts if a[0] not in when]
    if new or len(when) != before:
        when.update(dict.fromkeys(new, f'{now} {now}'))
        json.dump(when, open(STATE, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    f = f'{D}/home/index.html'
    s = open(f, encoding='utf-8').read()
    t, k = PART.subn(lambda m: block(arts, when), s)
    assert k == 1, 'docs/home/index.html: the <!--newest--> part is missing'
    if t != s:
        open(f, 'w', encoding='utf-8').write(t)
    return len(new)


if __name__ == '__main__':
    print('articles new to the list:', apply())
