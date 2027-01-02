# Articles that tell what has changed on the website and in the translation (Daniel, January 1, 2027: "i also want a new article
# created automatically every week that describes changes made to the website or to the translation", then "instead of weekly, the
# changes article should be made when there are enough changes to be worth making an article", "the day of the week should be
# saturday, at the time when the sun sets in Jerusalem"). Each one is also in the RSS file (tools/feed.py). How a Saturday goes is in
# README.md, "Articles on what has changed".
#
# They also tell what has changed in articles, but only "articles that have been approved by darwin already": his own, and those of
# Claude's with the note "checked and edited by Daniel and Darwin" (tools/checked_note.py), from the time they got it (Daniel, the same day).
#
#   python3 tools/changes.py               what has changed since the last one, whether that is enough, and when the sun sets on Saturday
#   python3 tools/changes.py facts <dir>   all of it for whoever writes: every verse, footnote and place in an article before and now, new
#                                          pages, pull requests
#   python3 tools/changes.py new           begins the one for the coming Saturday: a line in tools/changes.json. Run it again after
#                                          merging main and it takes in what has come since
#   python3 tools/changes.py out <date>    it comes out, dated at that day's sunset: in the RSS file, on the list page and in the sitemap.
#                                          Until then its page is a draft that nothing links to
#   python3 tools/changes.py check         stops if one links to a page that isn't public, or names what Daniel keeps unlisted
#
# The words of each are in tools/claude_articles/changes_<date>.py. tools/cachebust.py writes the list page, docs/claude/changes/.

# ---- What is enough for an article (Daniel, January 1, 2027). Any one of these is; change the numbers here.
NEW_THINGS = 1        # something new that a reader can use or read: a feature, an article, a language
DARWIN_VERSES = 1     # verses of Darwin's books that say something else than before
CLAUDE_VERSES = 10    # the same in Claude's books
ARTICLE_PLACES = 10   # paragraphs that say something else in Darwin's own articles, and in those that he and Daniel have checked and edited
# Smaller things (spaces, commas, footnotes, repairs) are never enough by themselves. They wait for the next article.
WEEKDAY = 5           # the day an article comes out, at sunset in Jerusalem: 0 is Monday, 5 Saturday, 6 Sunday

import collections, datetime as dt, difflib, glob, html, json, os, re, subprocess, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sunset

ROOT = os.path.normpath(os.path.join(HERE, '..'))
D = os.path.join(ROOT, 'docs')
LOG = os.path.join(HERE, 'changes.json')
CHECKED = os.path.join(HERE, 'checked_articles')   # the words of each article with the note, as they were when it got it or when last told here
SITE = 'https://holygods.org/'
UTC = dt.timezone.utc
TITLE = 'What Has Changed'
# What Daniel keeps unlisted or has not told readers about yet: an article names none of it. Take a word out when its page goes public.
UNTOLD = ['Spanish', 'espanol', 'Based Camp', 'Techno-Puritan', 'timeline', 'Creation To Eternity', 'flat earth', 'spheroid', 'shape of the earth',
          'voices', 'read aloud', 'exact cop', 'RationalWiki', 'CARM', 'atruecult', 'translations in progress', 'French', 'Mandarin', 'Hindi', 'Arabic', 'Creole', 'Pidgin', 'Toki Pona', 'Ithkuil']


# ---- the log: every article, the commits it covers, and when it came out

def log(): return json.load(open(LOG, encoding='utf-8'))


def save(d): open(LOG, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')


def out():
    """The articles that have come out, newest first."""
    return sorted((a for a in log()['articles'] if a['out']), key=lambda a: a['date'], reverse=True)


def page(date): return f'claude/changes/{date}/index.html'


def public():
    """The pages for tools/link_previews.py and the sitemap: the list, and every article that has come out."""
    return ['claude/changes/index.html'] + [page(a['date']) for a in out()]


def drafts():
    return [page(a['date']) for a in log()['articles'] if not a['out'] and os.path.isfile(f'{D}/{page(a["date"])}')]


def day(iso, year=True):
    d = dt.date.fromisoformat(iso)
    return f'{d:%B} {d.day}' + (f', {d.year}' if year else '')


def span(a):
    """December 26, 2026, to January 2, 2027; January 3 to 9, 2027"""
    x, y = dt.date.fromisoformat(a['first']), dt.date.fromisoformat(a['date'])
    if x.year != y.year: return f'{day(a["first"])}, to {day(a["date"])}'
    return f'{day(a["first"], False)} to ' + (f'{y.day}, {y.year}' if x.month == y.month else day(a['date']))


def name(a):
    """Its name where it stands among other articles: in the RSS file and on the home page."""
    return f'{TITLE}: {span(a)}'


# ---- what has changed between two commits

def git(*a, ok=True):
    r = subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True)
    if ok and r.returncode: sys.exit(f'git {" ".join(a)}: {r.stderr.strip()}')
    return r.stdout if not r.returncode else None


def have(sha):
    """Fetches a commit that a shallow clone lacks."""
    if git('cat-file', '-e', f'{sha}^{{commit}}', ok=False) is None: git('fetch', '-q', '--depth', '1', 'origin', sha)


def show(sha, path): return git('show', f'{sha}:{path}', ok=False)


SUP, TAG = re.compile(r'<sup\b.*?</sup>', re.S), re.compile(r'<[^>]+>')
VERSE = re.compile(r'<span class="v[^"]*" id="v(\d+)">.*?</span>|\[(\d+),H[\d:]+\]', re.S)
plain = lambda h: ' '.join(html.unescape(TAG.sub(' ', SUP.sub('', h))).split())
letters = lambda s: re.sub(r'[\W_]+', '', s or '')      # what a verse says, without its spaces and commas


def verses(d):
    """{(chapter, verse): its words} of a book in docs/data/"""
    got = {}
    for ch in d['chapters']:
        bits = VERSE.split(' '.join(' '.join(p['l']) if p['t'] == 'poem' else p['h'] for p in ch['paras']))
        before = plain(bits[0])                          # words above the first verse, such as a psalm's title
        for a, b, text in zip(bits[1::3], bits[2::3], bits[3::3]):
            k, t = (ch['n'], int(a or b)), plain(text)
            if before: t, before = f'{before} {t}', ''
            got[k] = f'{got[k]} {t}' if k in got else t
    return got


def notes(d):
    """{chapter: [the words of each footnote]}"""
    return {ch['n']: [' '.join(html.unescape(TAG.sub('', t)).split()) for _, t in ch.get('notes', [])] for ch in d['chapters']}


def paired(gone, came):
    """[(before, now)] of two lists of texts: each new one with the old one most like it, and None where there is none"""
    gone, got = list(gone), []
    for n in came:
        best = max(gone, key=lambda g: difflib.SequenceMatcher(None, g[:600], n[:600]).quick_ratio(), default=None)
        if best and difflib.SequenceMatcher(None, best[:600], n[:600]).ratio() > .5: gone.remove(best)
        else: best = None
        got.append((best, n))
    return got + [(g, None) for g in gone]


def translation(a, b):
    """{book: {name, darwin, verses: [(chapter, verse, before, now)] (other words), small: the same (only spaces or commas),
    notes: [(chapter, before, now)], with None where a footnote is new or gone}}"""
    res = {}
    for bk in json.loads(show(b, 'docs/data/books.json')):
        old, new = show(a, f'docs/data/{bk["s"]}.json'), show(b, f'docs/data/{bk["s"]}.json')
        if not old or old == new: continue
        old, new = json.loads(old), json.loads(new)
        x, y = verses(old), verses(new)
        diff = [(*k, x.get(k), y.get(k)) for k in sorted(set(x) | set(y)) if x.get(k) != y.get(k)]
        said = [v for v in diff if letters(v[2]) != letters(v[3])]
        x, y, fn = notes(old), notes(new), []
        for c in sorted(set(x) | set(y)):
            p, q = collections.Counter(x.get(c, [])), collections.Counter(y.get(c, []))
            fn += [(c, *pair) for pair in paired([n for n in x.get(c, []) if (p - q)[n]], [n for n in y.get(c, []) if (q - p)[n]])]
        if diff or fn: res[bk['s']] = {'name': bk['n'], 'darwin': bool(bk['d']), 'verses': said, 'small': [v for v in diff if v not in said], 'notes': fn}
    return res


# An article's words: without its byline, the note on correction, trackbacks, play buttons, and the marks of its footnotes
CUT = re.compile(r'<aside class="correction".*?</aside>|<section class="trackbacks".*?</section>|<(script|style|svg|button)\b.*?</\1>'
                 r'|<sup class="fn">.*?</sup>|<a class="n".*?</a>', re.S)
BLOCK = re.compile(r'</?(?:p|li|h\d|div|blockquote|section|ol|ul|table|tr|td)\b[^>]*>')


def words_of(page_):
    """The paragraphs of an article, its headings and footnotes too."""
    s = CUT.sub('', page_[page_.index('<h1'):page_.index('</main>')])
    return [t for t in (' '.join(html.unescape(TAG.sub('', b)).split()) for b in BLOCK.split(s)) if t]


def copy_of(slug): return f'{CHECKED}/{slug.replace("/", "_")}.txt'


def noted(sha):
    """The articles of Claude's that had the note in this commit: what follows holygods.org/claude/ in their addresses."""
    return re.findall(r"['\"]([^'\"]+)['\"]", re.search(r'^BOTH = \[(.*?)\]', show(sha, 'tools/checked_note.py') or 'BOTH = []', re.S | re.M)[1])


def articles(a, b):
    """{address: {name, darwin, places: [(before, now)] (paragraphs that say something else), small: the same (only spaces or commas)}} of
    the articles that Darwin wrote or has approved, if they are on the Articles list: his own between the two commits, and Claude's since
    they got the note or were last told."""
    import newest
    on = newest.listed(show(b, 'docs/atc/articles/index.html')); both = set(noted(b))

    def one(art):
        path, name, claude = art
        if claude and path.removeprefix('claude/') not in both: return
        old = show(b, os.path.relpath(copy_of(path.removeprefix('claude/')), ROOT)) if claude else show(a, f'docs/{path}/index.html')
        new = show(b, f'docs/{path}/index.html')
        if not old or not new: return       # a new one is among the new pages
        x, y = old.splitlines() if claude else words_of(old), words_of(new)
        if x == y: return
        p, q = collections.Counter(x), collections.Counter(y)
        diff = paired([t for t in x if (p - q)[t]], [t for t in y if (q - p)[t]])
        said = [d for d in diff if letters(d[0]) != letters(d[1])]
        return path, {'name': name, 'darwin': not claude, 'places': said, 'small': [d for d in diff if d not in said]}
    with ThreadPoolExecutor(8) as ex: return dict(r for r in ex.map(one, on) if r)


def keep():
    """Keeps the words of each article that has just got the note, and drops those of one that no longer has it. Returns the names of
    the articles that say something else than when they got it or were last told. Run by tools/cachebust.py."""
    import checked_note
    os.makedirs(CHECKED, exist_ok=True)
    want = {copy_of(s): s for s in checked_note.BOTH}; changed = []
    for f in glob.glob(f'{CHECKED}/*.txt'):
        if f not in want: os.remove(f)
    for f, slug in want.items():
        now = '\n'.join(words_of(open(f'{D}/claude/{slug}/index.html', encoding='utf-8').read())) + '\n'
        if not os.path.exists(f): open(f, 'w', encoding='utf-8').write(now)
        elif letters(open(f, encoding='utf-8').read()) != letters(now): changed.append(slug)
    return changed


def addresses_of(sha): return set(re.findall(r'<loc>(.*?)</loc>', show(sha, 'docs/sitemap.xml') or ''))


def features_of(sha):
    """The features on the Thank you page, where each new one gets a line."""
    s = show(sha, 'docs/thanks/index.html') or ''
    return [html.unescape(TAG.sub('', b)) for b in re.findall(r'<span class="what"><b>(.*?)</b>', s, re.S)]


def new_things(a, b):
    """(pages that are newly public, features newly on the Thank you page); these articles themselves don't count"""
    old = set(features_of(a))
    pages = sorted(u for u in addresses_of(b) - addresses_of(a) if '/claude/changes/' not in u)
    return pages, [f for f in features_of(b) if f not in old] if old else []


def main_now():
    """The newest commit of main, fetched."""
    git('fetch', '-q', 'origin', 'main')
    return git('rev-parse', 'FETCH_HEAD').strip()


def since():
    """The commit that the last article reached; one that is not out yet doesn't count."""
    done = out()
    return done[0]['to'] if done else log()['start']


def count(tr):
    """(verses of Darwin's books with other words, of Claude's, small changes, footnotes)"""
    n = lambda key, d=None: sum(len(b[key]) for b in tr.values() if d is None or b['darwin'] == d)
    return n('verses', True), n('verses', False), n('small'), n('notes')


def enough(pages, features, darwin, claude, places):
    """Why there is enough for an article; empty when there is not."""
    why = []
    if NEW_THINGS and len(pages) + len(features) >= NEW_THINGS: why.append('something new to use or read')
    if DARWIN_VERSES and darwin >= DARWIN_VERSES: why.append("what Darwin's books say")
    if CLAUDE_VERSES and claude >= CLAUDE_VERSES: why.append("what Claude's books say")
    if ARTICLE_PLACES and places >= ARTICLE_PLACES: why.append('what the articles say')
    return why


def when(now=None):
    t = sunset.next_sunset(now or dt.datetime.now(UTC), WEEKDAY)
    there, here = t.astimezone(ZoneInfo('Asia/Jerusalem')), t.astimezone(ZoneInfo('America/Chicago'))
    clock = lambda x: f'{x:%A}, {x:%B} {x.day}, {x.hour % 12 or 12}:{x:%M %p}'
    return t, f'The sun next sets on that day in Jerusalem on {clock(there)} ({clock(here)} in Chicago; {t:%Y-%m-%dT%H:%M}Z).'


def report():
    a, b = since(), main_now(); have(a)
    pages, features = new_things(a, b); tr = translation(a, b); darwin, claude, small, fn = count(tr)
    arts = {p: x for p, x in articles(a, b).items() if x['places']}; places = sum(len(x['places']) for x in arts.values())
    print(f'From {a[:8]} ({git("show", "-s", "--format=%cd", "--date=format:%B %-d, %Y", a).strip()}) to {b[:8]}:')
    print(f'  new pages: {len(pages)}' + ''.join(f'\n    {u}' for u in pages[:60]))
    print(f'  new features on the Thank you page: {len(features)}' + ''.join(f'\n    {f}' for f in features))
    print(f"  verses with other words: {darwin} in Darwin's books, {claude} in Claude's")
    print(f'  verses with only a space or comma changed: {small}; footnotes changed, new or gone: {fn}')
    print(f"  Darwin's own articles, and those with the note, that say something else: {len(arts)} ({places} paragraphs)"
          + ''.join(f'\n    {x["name"]}{"" if x["darwin"] else " (by Claude)"}: {len(x["places"])}' for x in arts.values()))
    why = enough(pages, features, darwin, claude, places)
    print('ENOUGH for an article: ' + ', '.join(why) + '.' if why else 'NOT ENOUGH for an article. It waits.')
    print(when()[1])
    return bool(why)


def pulls(since_time):
    """The pull requests merged since then, oldest first, from GitHub."""
    repo, got = re.search(r'([^/:]+/[^/]+?)(?:\.git)?$', git('remote', 'get-url', 'origin').strip())[1], {}
    for n in range(1, 30):
        r = subprocess.run(['gh', 'api', f'repos/{repo}/pulls?state=closed&sort=updated&direction=desc&per_page=100&page={n}'], capture_output=True, text=True)
        if r.returncode: print('GitHub did not answer:', r.stderr.strip()); break
        page_ = json.loads(r.stdout)
        got |= {p['number']: p for p in page_ if p['merged_at'] and p['merged_at'] > since_time}
        if not page_ or page_[-1]['updated_at'] < since_time: break
    return sorted(got.values(), key=lambda p: p['merged_at'])


def facts(folder):
    a, b = since(), main_now(); have(a); os.makedirs(folder, exist_ok=True)
    put = lambda name, rows: (open(f'{folder}/{name}', 'w', encoding='utf-8').write('\n'.join(rows) + '\n'), print(f'  {folder}/{name}: {len(rows)}'))
    tr = translation(a, b); pages, features = new_things(a, b)
    for who, d in (('darwin', True), ('claude', False)):
        books = [x for x in tr.values() if x['darwin'] == d]
        put(f'{who}-verses.txt', [f'{x["name"]} {c}:{v}\n  before: {p}\n  now:    {q}' for x in books for c, v, p, q in x['verses']])
        put(f'{who}-small.txt', [f'{x["name"]} {c}:{v}\n  before: {p}\n  now:    {q}' for x in books for c, v, p, q in x['small']])
        put(f'{who}-footnotes.txt', [f'{x["name"]} {c}\n  before: {p}\n  now:    {q}' for x in books for c, p, q in x['notes']])
    put('articles.txt', [f'=== {x["name"]}{"" if x["darwin"] else " (by Claude)"}, {SITE}{p}/\n' + '\n'.join(f'  before: {v}\n  now:    {w}' for v, w in x['places'] + x['small'])
                         for p, x in articles(a, b).items()])
    put('new.txt', pages + features)
    put('pulls.txt', [f'=== #{p["number"]} {p["title"]} ({p["merged_at"]})\n' + re.sub(r'<!--.*?-->|_Requested by.*?_\n|🤖 Generated.*', '', p['body'] or '', flags=re.S).strip()
                      for p in pulls(dt.datetime.fromisoformat(git('show', '-s', '--format=%cI', a).strip()).astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ'))])


def new():
    d = log(); t, _ = when(); date = t.astimezone(ZoneInfo('Asia/Jerusalem')).date().isoformat()
    a = since(); have(a)
    e = next((x for x in d['articles'] if x['date'] == date), None)
    if not e: e = {'date': date}; d['articles'].append(e)
    first = dt.datetime.fromisoformat(git('show', '-s', '--format=%cI', a).strip()).astimezone(ZoneInfo('America/Chicago')).date() + dt.timedelta(days=1)
    e |= {'first': e.get('first') or first.isoformat(), 'from': a, 'to': main_now(), 'summary': e.get('summary', ''), 'out': None}
    save(d); print(f'tools/changes.json: {date}, {e["from"][:8]} to {e["to"][:8]}. Now write tools/claude_articles/changes_{date.replace("-", "_")}.py and run it.')


def come_out(date):
    d = log(); e = next(x for x in d['articles'] if x['date'] == date)
    if not os.path.isfile(f'{D}/{page(date)}'): sys.exit(f'docs/{page(date)} is not written yet')
    if not e['summary']: sys.exit('its summary in tools/changes.json is empty (the article\'s script gives it)')
    e['out'] = f'{sunset.sunset(dt.date.fromisoformat(date)):%Y-%m-%dT%H:%M:%SZ}'
    for path, x in articles(e['from'], e['to']).items():        # what it told of the articles with the note is not told again
        if not x['darwin']: open(copy_of(path.removeprefix('claude/')), 'w', encoding='utf-8').write('\n'.join(words_of(show(e['to'], f'docs/{path}/index.html'))) + '\n')
    save(d); print(f'{date} comes out at {e["out"]}. Now the steps under "Publishing" in README.md; merge at that time.')


# ---- what an article may link to and name

def told():
    """Everything on the site that a reader can come to: the public pages and what they link to."""
    import link_previews
    ok = set(link_previews.pages()) | set(public()) | set(drafts())
    for p in ('index.html', 'home/index.html', 'about/index.html', 'english/index.html', 'thanks/index.html', 'atc/articles/index.html'):
        ok |= set(links(p))
    return ok


def links(p):
    """The pages and files of this site that a page's own text links to."""
    s = open(f'{D}/{p}', encoding='utf-8').read(); s = s[s.index('<main'):s.index('</main>')]
    s = re.sub(r'<div class="pagerow.*?</div></div>|<aside class="correction">.*?</aside>|<section class="trackbacks".*?</section>', '', s, flags=re.S)
    got = []
    for u in re.findall(r'href="([^"]+)"', s):
        u = urllib.parse.urlparse(urllib.parse.urljoin(SITE + p.replace('index.html', ''), html.unescape(u)))
        if u.netloc != 'holygods.org': continue
        f = urllib.parse.unquote(u.path).lstrip('/')
        got.append(f + 'index.html' if f == '' or f.endswith('/') else f)
    return got


def check():
    ok, bad = told(), []
    for p in public() + drafts():
        if not os.path.isfile(f'{D}/{p}'): continue
        bad += [f'{p} links to {f}, which is not public' for f in sorted(set(links(p)) - ok)]
        s = open(f'{D}/{p}', encoding='utf-8').read(); text = plain(s[s.index('<h1'):s.index('<aside class="correction"') if '<aside class="correction"' in s else None])
        bad += [f'{p} names "{w}"' for w in UNTOLD if re.search(rf'\b{re.escape(w)}', text, re.I)]
    return bad


# ---- the list page

def listing():
    """The body of docs/claude/changes/: every article that has come out, newest first."""
    rows = ''.join(f'<h3><a href="{a["date"]}/">{span(a)}</a></h3>\n<p>{a["summary"]}</p>\n' for a in out())
    return rows or f'<p>The first one comes out when the sun sets in Jerusalem on {day(log()["articles"][-1]["date"]) if log()["articles"] else "a Saturday"}.</p>\n'


def build():
    """Writes the list page. Returns how many articles have come out."""
    bad = check()
    if bad: sys.exit('changes: ' + '; '.join(bad))
    f = f'{D}/claude/changes/index.html'
    s = open(f, encoding='utf-8').read()
    t, k = re.subn(r'<!--changes-->.*?<!--/changes-->', lambda m: f'<!--changes-->\n{listing()}<!--/changes-->', s, flags=re.S)
    assert k == 1, 'docs/claude/changes/index.html: the <!--changes--> part is missing'
    if t != s: open(f, 'w', encoding='utf-8').write(t)
    return len(out())


if __name__ == '__main__':
    args = sys.argv[1:]
    if not args: report()
    elif args[0] == 'facts': facts(args[1])
    elif args[0] == 'new': new()
    elif args[0] == 'out': come_out(args[1])
    elif args[0] == 'check':
        bad = check(); print('\n'.join(bad) or 'Every link goes to a public page, and nothing unlisted is named.'); sys.exit(bool(bad))
    else: sys.exit(f'no such command: {args[0]}')
