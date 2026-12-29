# Builds the data for the site search (Daniel 2026-12-19: search box in the header of every page,
# searching both Scripture and articles).
#   docs/data/search-verses.json   {"b": [book slugs], "v": [[book index, chapter, verse, plain text], ...]}
#   docs/data/search-articles.json [[url from docs/, title, plain text of the article body, name on the Articles
#                                   list (left out when it is the title or the article isn't listed)], ...]
# Articles: every mirrored atruechurch.info article (docs/atc/<name>/index.html) and the Claude
# articles that are on the Articles list (CLAUDE_LIST in tools/articles_index.py). Unlisted Claude
# articles stay out, since Daniel wants those unlinked.
# Safe to run again. Run on its own or through tools/cachebust.py, which calls it.
import glob, html, json, os, re, sys, urllib.parse

T = os.path.dirname(os.path.abspath(__file__))
D = os.path.normpath(os.path.join(T, '..', 'docs'))
# Pages that aren't articles: lists, contact info, galleries
SKIP = {'atc/articles', 'atc/contactus', 'atc/atc_photos', 'atc/audiofiles', 'atc/video'}

SUP = re.compile(r'<sup\b[^>]*>.*?</sup>', re.S)
VERSE = re.compile(r'<span class="v[^"]*" id="v(\d+)">.*?</span>', re.S)
TAG = re.compile(r'<[^>]+>')
WS = re.compile(r'\s+')


def plain(h):
    return WS.sub(' ', html.unescape(TAG.sub(' ', SUP.sub('', h)))).strip()


def verses():
    books = json.load(open(f'{D}/data/books.json', encoding='utf-8'))
    out, his = [], []   # his: verses in Claude's books that are Darwin Fish's own translation
    for bi, b in enumerate(books):
        d = json.load(open(f'{D}/data/{b["s"]}.json', encoding='utf-8'))
        his += [f'{b["s"]} {v}' for v in d.get('his', [])]
        for ch in d['chapters']:
            # whole chapter as one string, verse numbers marked, so verses that run across
            # paragraphs or poem lines stay together
            parts = []
            for p in ch['paras']:
                if isinstance(p, str):
                    p = {'t': 'p', 'h': p}
                parts.append(' '.join(p['l']) if p['t'] == 'poem' else p['h'])
            s = ' '.join(parts)
            s = re.sub(r'\[(\d+),H[\d:]+\]', r'<span class="v" id="v\1">x</span>', s)
            s = VERSE.sub(lambda m: f'\x00{m.group(1)}\x00', s)
            bits = s.split('\x00')
            pre = plain(bits[0])  # e.g. a psalm title: counted with verse 1
            for i in range(1, len(bits) - 1, 2):
                v, t = int(bits[i]), plain(bits[i + 1])
                if pre:
                    t, pre = pre + ' ' + t, ''
                if out and out[-1][:3] == [bi, ch['n'], v]:
                    out[-1][3] += ' ' + t  # a verse number printed twice in the source
                elif t:
                    out.append([bi, ch['n'], v, t])
    return {'b': [b['s'] for b in books], 'his': his, 'v': out}


def articles():
    sys.path.insert(0, T)
    from articles_index import CLAUDE_LIST
    from page_buttons import ROW
    claude = [os.path.normpath(os.path.join('atc', u)) for g in CLAUDE_LIST.values() for u, _ in g]
    pages = sorted(os.path.relpath(os.path.dirname(p), D) for p in glob.glob(f'{D}/atc/*/index.html'))
    # the names on the Articles list, often shorter than the titles ("Christmas"): search.js puts an article first when
    # its name is what was typed
    page = open(f'{D}/atc/articles/index.html', encoding='utf-8').read()
    names = {os.path.normpath(os.path.join('atc/articles', urllib.parse.unquote(html.unescape(u)))): plain(n)
             for u, n in re.findall(r'<li><a href="([^"#?]+)"[^>]*>(.*?)</a>', page, re.S)}
    out = []
    for rel in pages + claude:
        if rel in SKIP:
            continue
        s = open(f'{D}/{rel}/index.html', encoding='utf-8').read()
        if '<div class="read art">' not in s:
            continue  # forwarding stubs
        m = re.search(r'<h1 class="book[^"]*"[^>]*>(.*?)</h1>', s, re.S)
        title = plain(m.group(1)) if m else ''
        if not title:
            m = re.search(r'<title>(.*?)</title>', s, re.S)
            title = plain(m.group(1)).split(' · ')[0] if m else rel
        i = s.find('<div class="body">')
        body = s[i:] if i >= 0 else ROW.sub('', s[max(0, s.find('<main')):])   # without the words of the search box
        body = re.split(r'<aside class="correction">|<section aria-label="Footnotes"|</main>', body)[0]
        body = re.sub(r'<(script|style)\b.*?</\1>', ' ', body, flags=re.S)
        name = names.get(rel, title)
        out.append([rel + '/', title, plain(body)] + ([name] if name != title else []))
    return out


def build():
    v = verses()
    a = articles()
    json.dump(v, open(f'{D}/data/search-verses.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(a, open(f'{D}/data/search-articles.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return len(v['v']), len(a)


def behind():
    """How far the data from tools/search_alt.py and tools/search_near.py is behind the verses. Those two line up with
    search-verses.json by position, and aren't run by cachebust.py because they need files that aren't in this repo."""
    sys.path.insert(0, T)
    from search_alt import fold
    v, near, alt = (json.load(open(f'{D}/data/search-{n}.json', encoding='utf-8'))['v'] for n in ('verses', 'near', 'alt'))
    if not len(v) == len(near) == len(alt):
        return 'A VERSE WAS ADDED OR REMOVED: run tools/search_alt.py and tools/search_near.py before publishing'
    n = sum(len(fold(x[3])) != int(y.split(' ', 1)[0]) for x, y in zip(v, near))
    return f'{n} verses have more or fewer words than when tools/search_near.py ran (run it again when that gets to be many)'


if __name__ == '__main__':
    print('verses, articles:', build())
    print(behind())
