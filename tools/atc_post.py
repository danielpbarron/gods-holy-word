# Post-process the restyled atruechurch.info mirror (docs/atc):
#  - footnote markers and endnote labels shown as lowercase roman numerals, linked both ways
#  - Scripture references linked to the site's chapters (../index.html#book-ch-v)
import re, sys, glob, os, difflib
sys.path.insert(0, '/home/user/gods-holy-word/tools')
import refs, exact
from bs4 import BeautifulSoup, NavigableString

OUT = '/home/user/gods-holy-word/docs/atc'

def roman(n):
    out = ''
    for v, s in ((1000,'m'),(900,'cm'),(500,'d'),(400,'cd'),(100,'c'),(90,'xc'),(50,'l'),(40,'xl'),(10,'x'),(9,'ix'),(5,'v'),(4,'iv'),(1,'i')):
        while n >= v: out += s; n -= v
    return out

XREF = re.compile(r'(\bsee (?:also )?(?:the )?(?:end|foot)notes? )(#?\d{1,3}(?:(?:\s*(?:,|&|and)\s*)#?\d{1,3})*)', re.I)
XPH = re.compile(r'(?P<pre>\s*[;,]?\s*)(?P<open>\()?(?:see (?:also )?(?:the )?(?:end|foot)notes? )(?P<nums>#?\d{1,3}(?:\s*(?:,|&|and)\s*#?\d{1,3})*)(?:\s+(?:above|below))?(?P<close>\s*\))?(?P<dot>\.)?', re.I)
STOP = re.compile(r'Moodys, OK|HOW-TRUE|^\s*For more on ', re.I)

# pages whose "Endnotes" are only quoted inside an email, so they stay where Darwin put them (blog4: his answer to Anthony
# Buzzard quotes the first endnote of He Is Holy Gods); taken as the page's own notes they cut the page in two
QUOTED_NOTES = {'blog4.html'}

def structure(body, soup, found):
    """Gather endnotes into a footnote list styled like the Bible chapters."""
    if not found: return
    ps = [found[n] for n in sorted(found)]
    if len({id(p.parent) for p in ps}) != 1:
        # labels sit at different depths (e.g. inside a quote's wrapper): split the wrappers so they become siblings
        anc = [list(p.parents) for p in ps]
        common = next(a for a in anc[0] if all(any(a is b for b in l) for l in anc[1:]))
        for p in ps:
            while p.parent is not common:
                par = p.parent; moving = [p] + list(p.next_siblings)
                after = par
                for m in moving:
                    after.insert_after(m.extract()); after = m
    ids = {id(p) for p in ps}
    prev = ps[0].find_previous_sibling()
    if prev is not None and re.fullmatch(r'\s*(end|foot)\s*notes?\s*:?\s*', prev.get_text(), re.I): prev.decompose()
    sec = soup.new_tag('section', attrs={'class': 'notes', 'aria-label': 'Footnotes'})
    h = soup.new_tag('h3'); h.string = 'Footnotes'; sec.append(h)
    ol = soup.new_tag('ol'); sec.append(ol)
    first = next(x for x in body.find_all(['p', 'li']) if id(x) in ids)
    first.insert_before(sec)
    for n, p in sorted(found.items()):
        nodes = [p]; x = p.next_sibling
        while x is not None and x is not sec and id(x) not in ids and not (getattr(x, 'name', None) and STOP.search(x.get_text())):
            nodes.append(x); x = x.next_sibling
        li = soup.new_tag('li', attrs={'id': f'n-{n}'})
        lab = p.find('a', class_='n')
        if lab is None:
            lab = soup.new_tag('a', attrs={'class': 'n'})
            for t in p.find_all(string=True):
                if t.strip():
                    t.replace_with(LABEL.sub('', t, count=1)); break
        lab.extract(); lab.string = roman(n); lab['href'] = f'#r-{n}'
        li.append(lab); div = soup.new_tag('div'); li.append(div)
        del p['id']; p['class'] = [c for c in p.get('class', []) if c != 'endnote'] or None
        if p.get('class') is None: del p['class']
        for nd in nodes: div.append(nd.extract())
        ol.append(li)

LABEL = re.compile(r'^\s*(\d{1,3})\s*\.\s*')

def openoffice(body, soup):
    """Pages saved from OpenOffice pair markers and notes by id (sdfootnoteKanc / sdfootnoteKsym); their visible
    numbers are sometimes out of step, so number them afresh in the order the markers appear."""
    syms = [a for a in body.select('a[href]') if re.fullmatch(r'#sdfootnote\d+anc', a['href'])]
    if not syms: return None
    key = lambda a: re.search(r'\d+', a['href']).group()
    order = {}
    ancs = [a for a in body.select('a[href]') if re.fullmatch(r'#sdfootnote\d+sym', a['href'])]
    # a note whose link carries another note's number (DoesGodHaveFaith note 3 says 5): the box around it has the right one
    taken = [key(a) for a in syms]
    for a in syms:
        box = a.find_parent('div', id=re.compile(r'^sdfootnote\d+$'))
        k = box and box['id'][len('sdfootnote'):]
        if k and k != key(a) and taken.count(key(a)) > 1 and k not in taken and any(key(x) == k for x in ancs):
            a['href'] = f'#sdfootnote{k}anc'
    for a in ancs: order.setdefault(key(a), len(order) + 1)
    for a in syms: order.setdefault(key(a), len(order) + 1)
    found = {}
    for a in syms:
        i = order[key(a)]
        holder = a.find_parent(['p', 'li', 'div'])
        if holder is not None and holder.name == 'div' and holder.find('p') is None:
            p = soup.new_tag('p')
            for c in list(holder.contents): p.append(c.extract())
            holder.append(p)
        lab = soup.new_tag('a', attrs={'class': 'n', 'href': f'#r-{i}'}); lab.string = roman(i) + '.'
        a.replace_with(lab); lab.insert_after(NavigableString(' '))
        p = lab.find_parent(['p', 'li'])
        p['class'] = (p.get('class') or []) + ['endnote']; p['id'] = f'n-{i}'
        found[i] = p
    for a in ancs:
        i = order[key(a)]
        par = a.parent
        sup = soup.new_tag('sup', attrs={'class': 'fn'})
        if i in found:
            m = soup.new_tag('a', attrs={'href': f'#n-{i}'}); m.string = roman(i); sup.append(m)
        else:
            sup.string = roman(i)  # the original page has no note for this marker
        if par.name == 'sup' and par.get_text().strip() == a.get_text().strip(): par.replace_with(sup)
        else: a.replace_with(sup)
    return found

PLAIN = r'(?:(?<=[A-Za-z\]\)"”’\'])|(?<=[A-Za-z\]\)][.,;]))%d(?![\d:])'
def plain_markers(body, soup, found, nums):
    """Notes whose markers are plain digits typed after a word, e.g. "[cobras]1": make them superscripts."""
    for n, p in found.items():
        if n in nums: continue
        pat = re.compile(PLAIN % n)
        for t in reversed(list(p.find_all_previous(string=pat))):
            if t.find_parent('a') or t.find_parent(class_='notes'): continue
            m = list(pat.finditer(t))[-1]
            sup = soup.new_tag('sup', attrs={'class': 'fn'})
            a = soup.new_tag('a', attrs={'href': f'#n-{n}'}); a.string = roman(n); sup.append(a)
            before, after = NavigableString(t[:m.start()]), NavigableString(t[m.end():])
            t.replace_with(before); before.insert_after(sup); sup.insert_after(after)
            break

def footnotes(body, soup):
    oo = openoffice(body, soup)
    if oo is not None:
        seen = set()
        for a in body.select('sup.fn a[href^="#n-"]'):
            n = a['href'][3:]
            if n not in seen: a['id'] = f'r-{n}'; seen.add(n)
        structure(body, soup, oo)
        return len(oo), len(seen)
    sups = [s for s in body.find_all('sup') if re.fullmatch(r'\s*\d{1,3}\s*', s.get_text()) and not s.find_parent('a')]
    xrefs = [t for t in body.find_all(string=XREF) if not t.find_parent('a')]
    xnums = {int(n) for t in xrefs for m in XREF.finditer(t) for n in re.findall(r'\d+', m.group(2))}
    heads = [h for h in body.find_all(['p', 'div', 'h2', 'h3']) if re.fullmatch(r'\s*(end|foot)\s*notes?\s*:?\s*', h.get_text(), re.I)]
    if not sups and not xnums and not heads: return 0, 0
    nums = {int(s.get_text()) for s in sups} | xnums
    if not sups and not xnums:
        nums = set(range(1, 200)); sups_last = heads[-1]
    elif not sups: sups_last = xrefs[-1]
    else: sups_last = sups[-1]
    if heads:
        # notes follow an "Endnotes" heading: every numbered paragraph after it is a note
        sups_last = heads[-1]; nums = nums | set(range(1, 200))
    # endnote paragraphs: after the last marker, numbered 1, 2, 3... in order
    last = sups_last
    found = {}
    expect = 1
    for p in last.find_all_next(['p', 'li']):
        if expect not in nums: break
        m = LABEL.match(p.get_text())
        if m and int(m.group(1)) == expect:
            found[expect] = p; expect += 1
    # fall back: notes may sit before the last marker (e.g. a marker inside a note); try from the first marker
    if len(found) < max(nums) and len(found) < len(nums) and not heads:
        found2 = {}; expect = 1
        start = None
        for p in body.find_all(['p', 'li']):
            m = LABEL.match(p.get_text())
            if m and int(m.group(1)) == 1 and expect == 1:
                # candidate start: paragraph 1 must come after marker 1
                mk = [s for s in sups if int(s.get_text()) == 1] or xrefs
                if mk and p in mk[0].find_all_next(['p', 'li']):
                    start = p; break
        if start is not None:
            for p in [start] + start.find_all_next(['p', 'li']):
                m = LABEL.match(p.get_text())
                if m and int(m.group(1)) == expect:
                    found2[expect] = p; expect += 1
        if len(found2) > len(found): found = found2
    plain_markers(body, soup, found, {int(x.get_text()) for x in sups} | xnums)
    # rewrite labels
    for n, p in found.items():
        p['class'] = (p.get('class') or []) + ['endnote']
        p['id'] = f'n-{n}'
        # remove the leading "N." text (it may be inside <b>)
        for t in p.find_all(string=True):
            if not t.strip(): continue
            m = LABEL.match(t)
            if m:
                rest = t[m.end():]
                a = soup.new_tag('a', attrs={'class': 'n', 'href': f'#r-{n}'}); a.string = roman(n) + '.'
                t.replace_with(a); a.insert_after(NavigableString(' ' + rest if rest else ' '))
                par = a.parent
                if par is not p and par.name in ('b', 'strong') and not par.get_text().strip(' .'+roman(n)):
                    par.unwrap()
            else:
                # label split across nodes, e.g. "19" + "." ; handle the simple "N" then "." case
                mm = re.match(r'^\s*(\d{1,3})\s*$', t)
                if mm and int(mm.group(1)) == n:
                    a = soup.new_tag('a', attrs={'class': 'n', 'href': f'#r-{n}'}); a.string = roman(n) + '.'
                    t.replace_with(a)
                    nxt = a.find_next(string=True)
                    if nxt is not None: nxt.replace_with(re.sub(r'^\s*\.\s*', ' ', nxt))
            break
    seen = set()
    for s in sups:
        n = int(s.get_text())
        if n not in found:
            continue  # quoted material whose notes aren't on the page: keep the original number
        s.clear(); s['class'] = ['fn']
        if n in found:
            a = soup.new_tag('a', attrs={'href': f'#n-{n}'})
            a.string = roman(n); s.append(a)
        else:
            s.string = roman(n)
    # "(see footnote #1)", "; see endnote 28)", "See footnote 1 above." -> superscript markers like the rest of the site
    for t in xrefs:
        txt = str(t); parts = []; pos = 0
        for m in XPH.finditer(txt):
            ns = [int(n) for n in re.findall(r'\d+', m.group('nums'))]
            if not all(n in found for n in ns): continue
            sups_ = []
            for n in ns:
                sp = soup.new_tag('sup', attrs={'class': 'fn'})
                a = soup.new_tag('a', attrs={'href': f'#n-{n}'}); a.string = roman(n); sp.append(a); sups_.append(sp)
            if m.group('open') and m.group('close'):
                parts.append(NavigableString(txt[pos:m.start()])); parts += sups_
            elif m.group('close'):
                parts.append(NavigableString(txt[pos:m.start()] + ')')); parts += sups_
            else:
                parts.append(NavigableString(txt[pos:m.start()]))
                if m.group('dot') or m.start() == 0: parts += sups_
                else: parts += sups_
            pos = m.end()
        if not parts: continue
        parts.append(NavigableString(txt[pos:]))
        first = parts[0]; t.replace_with(first)
        for p in parts[1:]: first.insert_after(p); first = p
    # first marker for each note gets the back-link target
    seen = set()
    for a in body.select('sup.fn a[href^="#n-"]'):
        n = a['href'][3:]
        if n not in seen: a['id'] = f'r-{n}'; seen.add(n)
        elif a.get('id'): del a['id']
    structure(body, soup, found)
    return len(found), max(nums)

def norm(t): return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()

DEDUPED = []
FUZZY = []
TITLE_OVERRIDE = {'faq.html': 'Frequently Asked Questions', 'churchofchrist.html': '"Church of Christ" Is A Lie', 'deception.html': 'Yehvah [<span class="he" dir="rtl" lang="he">יְהוָה</span>] Is The Cause of Deception'}  # Daniel
FIRST = object()  # the article's first paragraph is the subtitle
BIG = object()  # the article's first big-type paragraph is the subtitle (it may come after a "See also" line)
SUBTITLE = {'pearls.html': ('Michael & Debi Pearl', 'No Greater Condemnation?'), 'darp.html': ('DARP', 'Drug &amp; Alcohol Recovery Programs<br/>Are Satanic.'), 'cleanshrimp.html': (None, 'Are Shrimp, Lobster, and Crawdad Clean?'), 'Yeshupg2180.html': (None, FIRST), 'centralchristian.html': ('Central Christian Church', 'Is Antichrist'), 'familybiblefilms.html': (None, 'Not So Bible'), 'march.html': (None, 'Marching On The Broad Way'), 'mormonism.html': ('Mormonism', 'A Polytheism of Corruptible Man'), 'newlife.html': (None, 'Promotes Spiritual Death'), 'stand1.html': ('Where Do We Stand?', 'Part One'), 'stand2.html': ('Where Do We Stand?', 'Part Two'), 'stand3.html': ('Where Do We Stand?', 'Part Three'), 'newlifeministries.html': (None, 'Steve Arterburn and New Life Ministries Lead To Hell!'), 'promisekeepers.html': ('Promise Keepers', 'Are On The Broad Way'), 'adventists.html': ('Seventh-Day Adventists', 'On The Road To Hell'), 'twelvetribes.html': ('Twelve Tribes', 'The Commonwealth of Deceit'), 'believers.html': ('Believers Of The Past', 'What Should We Expect To Find?'), 'kenham.html': ('Ken Ham', 'Is Full of Hog'), 'raycomfort.html': ('Ray Comfort', 'A False Evangelist'), 'spurgeon.html': ('Charles Spurgeon', 'An Ecumenical False Teacher'), 'harrybethel.html': ('Harry Bethel', 'The Psychopath'), 'paulwasher.html': ('Paul Washer', 'A Passionate Impostor'), 'feldick.html': ('Les Feldick', "Don't Settle For Les"), 'davehunt.html': ('Dave Hunt', 'A False Berean'), 'cobrae.html': ('Jim Cobrae', 'Poisonous As a Cobra'), 'keithgreen.html': ('Keith Green', 'An Impostor'), 'chicktracts.html': ('Chick Tracts', 'Turned Aside To Fables'), 'bertolini.html': ('Dewey Bertolini', 'A False Teacher in Oregon'), 'ginojennings.html': ('Gino Jennings', 'Deceiver and Antichrist'), 'rickwarren.html': ('Rick Warren', 'The Purpose-Driven Death'), 'joycemeyer.html': ('Joyce Meyer', 'Caught in the Mire of Deceit'), 'chappell.html': ('Paul Chappell', 'A Chap on the Dark Side'), 'babylonreligion.html': (None, BIG), 'drb.html': (None, BIG), 'thepassion.html': (None, BIG), 'westminster.html': (None, BIG), 'quran.html': (None, BIG)}  # Daniel: title and subtitle
# Daniel 2026-12-26: articles whose own title lines stood in the text under a shortened page title.
# name: (title, subtitle, the lines taken out of the text); a number means that line, as Darwin formatted it
RETITLE = {
    'laurie.html': ('Greg Laurie', 'Avoid The Void!', ['AVOID THE VOID!']),
    'murray.html': ('Arnold Murray', 0, ['A Ray of Darkness']),
    'raulries.html': ('Raul Ries', 0, ['A Wolf Among The Calvary Chapel Pack']),
    'marvinrosenthal.html': ('Marvin Rosenthal', 0, ['Denying the Lord Who Bought Him (2 Peter 2:1)']),
    'stevenanderson.html': ('Steven Anderson', 'Is Unfaithful To The Word', ['Steven Anderson Is', 'Unfaithful To The Word']),
    'franklingraham.html': (0, 1, ['Franklin Graham Is A False Teacher', 'On The Same Broad Way As His Father']),
    'fredprice.html': (0, 1, ['Fred Price is a False Teacher.', 'He Calls The Truth of God The Lies of Satan.']),
    'macstudybible.html': (0, 1, ['The MacArthur Study Bible', 'It Will Lead You Away From God (the Truth).']),
    'hunt2.html': (0, None, ['Hunt Rejects Physical Hell Fire']),
    'bobgan.html': (0, None, ['Martin & Deidre Bobgan']),
    'conjurske.html': (0, None, ['Glenn Conjurske']),
    'miles.html': ('Miles McPherson Is Miles Away From The Truth', None, ['Miles McPherson', 'Is Miles Away From', 'The Truth']),
}
def retitle(soup, body, name):
    """Move the article's own title lines up into the title and subtitle; whatever else shares their paragraph (a date, a
    "(copyright ...)" note) stays in the text."""
    title, sub, lines = RETITLE[name]
    h1 = soup.select_one('h1.book'); parts = []
    for ln in lines:
        el = next(x for x in body.find_all(['span', 'b', 'strong', 'p', 'h2']) if norm(x.get_text()) == norm(ln))
        while el.parent is not body and norm(el.parent.get_text()) == norm(ln): el = el.parent
        inner = BeautifulSoup(str(el), 'html.parser')
        for x in inner.find_all(['b', 'strong', 'span', 'p', 'h2', 'div']): x.unwrap()
        for x in inner.find_all('br'): x.decompose()
        parts.append(' '.join(str(inner).split()))
        par = el.parent; el.decompose()
        while par is not body and not par.get_text().strip() and not par.find('img'): el, par = par, par.parent; el.decompose()
        if par.name in ('p', 'h2', 'b', 'strong'):
            for b in par.find_all(['b', 'strong', 'span']):
                if not b.decomposed and not b.get_text().strip(): b.decompose()
            while par.contents and (getattr(par.contents[0], 'name', None) == 'br' or not str(par.contents[0]).strip()): par.contents[0].extract()
            if par.name == 'h2': par.name = 'p'
    text = lambda v: parts[v] if isinstance(v, int) else v
    h1.clear(); h1.append(BeautifulSoup(text(title), 'html.parser'))
    # a footnote marker alone on a line over the title lines goes on the title
    first = next((p for p in body.find_all('p') if p.get_text().strip()), None)
    if first is not None and first.select('sup.fn') and not ''.join(t for t in first.find_all(string=True) if not t.find_parent('sup')).strip():
        for x in first.select('sup.fn'): h1.append(x.extract())
        first.decompose()
    if sub is not None:
        sp = soup.new_tag('p', attrs={'class': 'sub'}); sp.append(BeautifulSoup(text(sub), 'html.parser')); h1.insert_after(sp)
TITLE_IMAGE = {'christmas.html': 'Christmas, A Biblical Perspective'}  # Daniel: the title is drawn in the opening image
CRUMBS = {'member.html': None}  # Daniel: no byline (it's a false church's document; Darwin's article explains it)
HEADING_TITLE = {'horses.html', 'rockwood.html', 'crimoney.html', 'cogic.html', 'rejecttapes.html'}  # Daniel: the large heading is the real title (page title is the short name)
KEEP_TITLE = {'darp.html'}  # the heading under the title is a subtitle, not a longer title
SPLIT = []
JOINED = []
EPI = []
MERGED = []
def dedupe_title(soup, body, name=''):
    """Drop the article's own heading when it repeats the page title shown above it."""
    h1 = soup.select_one('h1.book')
    if h1 is None: return
    title = norm(h1.get_text())
    for el in body.find_all(True):
        txt = el.get_text()
        if not txt.strip():
            if el.find('img'): return
            continue
        nt = norm(txt)
        if name not in KEEP_TITLE and nt != title and nt.startswith(title) and len(txt.strip()) < 160 and el.name in ('p', 'h1', 'h2', 'h3', 'span', 'b', 'strong') and (el.select_one('.big') or el.name in ('h1', 'h2', 'h3') or 'big' in (el.get('class') or [])):
            # the page title is a shortened form of the article's heading: show the full heading (its large
            # type only, not a "See also" line or date under it) as the title
            bigs = el.select('.big') or ([el] if 'big' in (el.get('class') or []) else [])
            if el.name in ('h1', 'h2', 'h3') and not bigs: bigs = [el]
            bt = ' '.join(''.join(b.get_text() for b in bigs).split())
            if bigs and norm(bt).startswith(title):
                h1.string = bt
                if bigs == [el]:
                    cut = re.search(r'\s*(\[|\(?See also\b)', bt)
                    if cut:
                        # a heading like "Athanasian Creed [Back to He is Holy Gods]": keep the bracketed link below the title
                        h1.string = bt[:cut.start()]
                        for t in el.find_all(string=True):
                            if t.strip():
                                i = t.find('['); j = t.find('See also')
                                k = min(x for x in (i, j) if x >= 0) if max(i, j) >= 0 else len(t)
                                t.replace_with(t[k:]); break
                        el.name = 'p'; el['class'] = ['c']
                    else:
                        el.decompose()
                    DEDUPED.append(title); return
                for b in bigs:
                    nx = b.find_next_sibling()
                    if nx is not None and nx.name == 'br': nx.decompose()
                    b.decompose()
                while el is not body and not el.get_text().strip() and not el.find('img'):
                    par = el.parent; el.decompose(); el = par
                for x in list(el.find_all(['b', 'strong', 'span', 'i', 'em'])):
                    if not x.get_text().strip() and not x.find(['img', 'br']): x.decompose()
                for br in list(el.find_all('br')):
                    prev = [x for x in br.find_all_previous(string=True) if x.strip() and el in x.parents]
                    if not prev: br.decompose()
                DEDUPED.append(title); return
        if (name not in KEEP_TITLE and el.name in ('p', 'h1', 'h2', 'h3') and el.select_one('.big') and len(txt.strip()) < 160
                and nt != title and difflib.SequenceMatcher(None, nt, title).ratio() >= 0.85):
            # a near-identical heading ("Wolves Who Have Taught..." under the page title "Wolves Who Teach..."):
            # the article's own heading wins
            h1.string = ' '.join(txt.split())
            el.decompose(); FUZZY.append((name, title, nt)); DEDUPED.append(title); return
        if (name not in KEEP_TITLE and el.name in ('p', 'h1', 'h2', 'h3') and el.select_one('.big') and len(txt.strip()) < 160
                and nt != title and nt.endswith(' ' + title)):
            # "MacArthur on Justification & Sanctification" under the page title "Justification & Sanctification"
            h1.string = ' '.join(''.join(b.get_text() for b in el.select('.big')).split()) or ' '.join(txt.split())
            el.decompose(); FUZZY.append((name, title, nt)); DEDUPED.append(title); return
        if nt and nt != title and title.startswith(nt + ' ') and (el.select_one('.big') or el.name in ('h1', 'h2', 'h3')):
            # title split over several heading lines; a line may add a reference the page title leaves out,
            # e.g. "Hank Hanegraaff" / "The Destructive (2 Peter 2:1) Babble Answer Man"
            bare = lambda t: norm(re.sub(r'\([^)]*\)', ' ', t))
            group = [el]; acc = txt; x = el.find_next_sibling()
            while x is not None and bare(acc) != title and title.startswith(bare(acc)) and norm(x.get_text()):
                group.append(x); acc = acc + ' ' + x.get_text(); x = x.find_next_sibling()
            if bare(acc) == title:
                if norm(acc) != title:
                    # keep the extra reference (and its link) in the title
                    first = ' '.join(group[0].get_text().split())
                    sep = ', ' if ' '.join(h1.get_text().split()).startswith(first + ',') else ' '
                    h1.clear()
                    for i, g in enumerate(group):
                        if i: h1.append(NavigableString(sep))
                        for c in list(g.contents): h1.append(c.extract())
                for g in group: g.decompose()
                DEDUPED.append(title); return
        if nt == title:
            # remove the outermost element that holds only this text
            while el.parent is not body and norm(el.parent.get_text()) == title: el = el.parent
            el.decompose(); DEDUPED.append(title); return
        if el.name in ('p', 'h1', 'h2', 'h3', 'div', 'blockquote', 'table') and norm(txt) != title and len(txt.strip()) > 0:
            if title not in norm(txt)[:len(title) + 5] and len(txt.strip()) >= 40 and title not in norm(txt)[:len(title) + 40] and title not in norm(re.sub(r'\([^)]*\)', ' ', txt))[:len(title) + 40] and difflib.SequenceMatcher(None, norm(txt)[:len(title) + 10], title).ratio() < 0.8: return

ADDR = r'a true church,?\s*Po?\.?\s*O[.,]?\s*Box 130,?\s*Moodys,?\s*OK,?\s*74444\.?'
WEB = r'(?:1-800-HOW-TRUE(?:\s*\(1-800-469-8783\))?|(?:www\.)?atruechu?r?ch\.info|(?:www\.)?800howtrue\.com)'
CONTACT = re.compile(r'^\s*(?:' + ADDR + r'|' + WEB + r')(?:[\s;,]*(?:' + ADDR + r'|' + WEB + r'))*[\s;,.]*$', re.I)
PART = re.compile(r'^[\s;,.]*(?:' + ADDR + r'|' + WEB + r')?(?:[\s;,]*(?:' + ADDR + r'|' + WEB + r'))*[\s;,.]*$', re.I)
INLINE = {'b', 'strong', 'span', 'font', 'i', 'em', 'a', 'u'}
def drop_contact(body):
    """The site footer carries Darwin's contact details, so drop the copy in each article."""
    n = 0
    # whole blocks holding only contact lines
    for el in list(body.find_all(['p', 'div', 'td', 'h2', 'h3'])):
        if el.decomposed or el.find(['p', 'div', 'blockquote', 'table']): continue
        if el.get_text().strip() and CONTACT.match(' '.join(el.get_text().split())):
            par = el.parent; el.decompose(); n += 1
            while par is not None and par is not body and par.name in ('div', 'blockquote', 'td', 'tr', 'table', 'center') and not par.get_text().strip() and not par.find('img'):
                nxt = par.parent; par.decompose(); par = nxt
    # contact lines run into a larger block (pages with unclosed tags)
    for t in list(body.find_all(string=re.compile(ADDR, re.I))):
        if t.parent is None: continue
        x = t
        while x.parent is not None and x.parent.name in INLINE and x.parent is not body: x = x.parent
        if not CONTACT.match(' '.join(x.get_text().split()) if hasattr(x, 'get_text') else str(x)): continue
        group = [x]; y = x.next_sibling
        while y is not None:
            txt = y.get_text() if hasattr(y, 'get_text') else str(y)
            if getattr(y, 'name', None) == 'br' or (getattr(y, 'name', None) in INLINE | {None}) and PART.match(' '.join(txt.split())):
                group.append(y); y = y.next_sibling
            else: break
        prev = x.previous_sibling
        while prev is not None and (getattr(prev, 'name', None) == 'br' or (getattr(prev, 'name', None) is None and not str(prev).strip())):
            group.insert(0, prev); prev = prev.previous_sibling
        for g in group: g.extract()
        n += 1
    return n

def unwrap_layout_quotes(body):
    """Some pages indent the whole article with one <blockquote>; that's layout, not a quotation."""
    tot = len(body.get_text())
    for q in body.find_all('blockquote'):
        if q.find_parent('blockquote'): continue
        L = len(q.get_text())
        if tot and L / tot > 0.9 and (q.find(['h2', 'h3', 'blockquote']) or q.select_one('.big')):
            q.name = 'div'

def verses(body):
    html = body.decode_contents()
    linked = refs.link(html, None, None)
    linked = linked.replace('<a class="ref" href="#', '<a class="ref" href="../index.html#')
    return linked

def _cites(p):
    """A paragraph that is a bold Scripture quote ending with its reference, e.g. "**text** (Psalm 5:5)"."""
    if p.name != 'p': return False
    t = ' '.join(''.join(x for x in p.find_all(string=True) if not x.find_parent('sup')).split())
    if not re.search(r'\)\s*[.;:]?$', t): return False
    i = t.rfind('(')
    if i < 0 or not any(' '.join(a.get_text().split()) in t[i:] for a in p.select('a.ref')): return False
    pre = t[:i]
    bold = sum(len(' '.join(b.get_text().split())) for b in p.find_all(['b', 'strong']) if not b.find_parent(['b', 'strong']))
    return len(pre.strip()) > 0 and bold >= 0.6 * len(pre.strip())

WORK = re.compile(r'\b(?:copyright|©|pp?\.|pages?|edition|printing|vol\.|volume|ibid|\d{4}|https?://|www\.|S\.\s?\d+,\s?A\.)', re.I)
def _cites_work(p):
    """A paragraph quoting a book or site that ends with its source: "... (Revelation, by Lehman Strauss, p. 134, copyright 1965)"."""
    if p.name != 'p': return False
    t = ' '.join(''.join(x for x in p.find_all(string=True) if not x.find_parent('sup')).split())
    m = re.search(r'\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*[.;:]?$', t)
    return bool(m and len(m.group(1)) < 250 and WORK.search(m.group(1)) and len(t[:m.start()].strip()) > 0)

VERSION = r'(?:\s*,?\s*(?:KJV|NKJV|NASB|NIV|ESV|ASV|YLT|ER|Majority Text|\d{4}|literal|margin|footnote|underlining added|emphasis added|italics added|bold added|[,;&]|\s)*)'
def _cites_bare(p):
    """A paragraph ending with nothing but a Scripture reference: "... unto the days of David (Acts 7:45 KJV)." """
    if p.name != 'p' or not p.select('a.ref'): return False
    t = ' '.join(''.join(x for x in p.find_all(string=True) if not x.find_parent('sup')).split())
    m = re.search(r'\(([^()]*)\)\s*[.;:]?$', t)
    if not m or not t[:m.start()].strip(): return False
    rest = m.group(1)
    for a in p.select('a.ref'): rest = rest.replace(' '.join(a.get_text().split()), ' ')
    if not re.fullmatch(VERSION, rest, re.I): return False
    # a verse quoted plainly: it names its version, or the verse text is in bold
    bold = sum(len(''.join(b.get_text().split())) for b in p.find_all(['b', 'strong']) if not b.find_parent(['b', 'strong']))
    return bool(re.search(r'\b(?:KJV|NKJV|NASB|NIV|ESV|ASV|YLT|ER)\b', rest)) or bold >= 0.6 * len(''.join(t[:m.start()].split()))

def split_quotes(body):
    """Darwin often stacks several separate verse quotes in one <blockquote>; give each its own,
    breaking after every paragraph that ends with its reference."""
    n = 0
    for q in list(body.find_all('blockquote')):
        if q.find_parent('blockquote') or q.find('blockquote'): continue
        chain = [q]; box = q
        while True:
            kids = [c for c in box.children if getattr(c, 'name', None) or str(c).strip()]
            if len(kids) == 1 and kids[0].name == 'div': box = kids[0]; chain.append(box)
            else: break
        if not kids or any(getattr(k, 'name', None) is None for k in kids): continue
        # one paragraph holding several quotes split by <br>: "**text** (1 John 4:8)<br>**text** (1 John 4:16)"
        for k in list(kids):
            if k.name != 'p' or not k.find('br', recursive=False): continue
            segs = [[]]
            for c in list(k.contents):
                if getattr(c, 'name', None) == 'br': segs[-1].append(c); segs.append([])
                else: segs[-1].append(c)
            parts = []
            for sg in segs:
                t = body.new_tag('p')
                for c in sg: t.append(c.extract())
                if parts and not _cites(parts[-1]):
                    for c in list(t.contents): parts[-1].append(c)
                else: parts.append(t)
            parts = [x for x in parts if x.get_text().strip()]
            if len(parts) < 2: 
                for c in [c for x in parts for c in list(x.contents)]: k.append(c)
                continue
            for x in parts:
                while x.contents and getattr(x.contents[-1], 'name', None) == 'br' or (x.contents and not str(x.contents[-1]).strip() and getattr(x.contents[-1], 'name', None) is None): x.contents[-1].extract()
                if k.attrs: x.attrs = dict(k.attrs)
            k.insert_before(*parts); k.decompose()
        kids = [c for c in box.children if getattr(c, 'name', None) or str(c).strip()]
        groups = [[]]
        for k in kids:
            groups[-1].append(k)
            if _cites(k) or _cites_work(k) or _cites_bare(k): groups.append([])
        groups = [g for g in groups if g]
        tops = [q]
        if len(groups) < 2: groups = groups[:1]
        prev = q
        for g in groups[1:]:
            top = None; inner = None
            for el in chain:
                c = body.new_tag(el.name, attrs=dict(el.attrs))
                if top is None: top = c
                else: inner.append(c)
                inner = c
            for k in g: inner.append(k.extract())
            prev.insert_after(top); prev.insert_after('\n'); prev = top; tops.append(top)
        n += len(groups) - 1
    return n

def _ends_with_ref(p):
    """A paragraph whose closing parenthesis opens with a Scripture reference, whatever is in bold: "... (Daniel 4:25; see also verse 32)"."""
    t = ' '.join(''.join(x for x in p.find_all(string=True) if not x.find_parent('sup')).split())
    m = re.search(r'\(([^()]*)\)\s*[.;:]?$', t)
    return bool(m and t[:m.start()].strip() and any(m.group(1).startswith(' '.join(a.get_text().split())) for a in p.select('a.ref')))

def _left(p):
    """The paragraph is left-aligned: the nearest alignment on it or around it is left."""
    a = next((x for x in [p, *p.parents] if {'l', 'c'} & set(x.get('class') or [])), None)
    return a is not None and 'l' in a['class']

def mark_verse_quotes(body):
    """Centered quotes have no bar (some are notes, not quotes), but Scripture quotes, and any quote Darwin left-aligned inside
    a page's centered wrapper (Daniel 2026-12-26, the Pearls comic), are shown like every other quote: bar, left-aligned. Darwin mostly sets them in bold; in some only the words he stresses are bold, and that stays."""
    for t in body.find_all('blockquote'):
        if t.find_parent('blockquote') or not t.find_parent(class_='c') or t.find(['table', 'img', 'blockquote']): continue
        tl = len(''.join(t.get_text().split()))
        bl = sum(len(''.join(b.get_text().split())) for b in t.find_all(['b', 'strong']) if not b.find_parent(['b', 'strong']))
        ps = [k for k in t.find_all('p') if k.get_text().strip()]
        if tl and (bl >= 0.6 * tl or (ps and (_cites(ps[-1]) or _ends_with_ref(ps[-1]))) or (ps and all(_left(k) for k in ps))):
            if 'v' not in (t.get('class') or []): t['class'] = (t.get('class') or []) + ['v']

FMT = {'strong', 'b', 'em', 'i', 'u', 'span', 'font'}
def merge_links(body):
    """One link split in pieces ("<strong><a>Drug & Alcohol Recovery Programs </a></strong><a><strong>Are Satanic.</strong></a>")
    becomes one link."""
    n = 0
    for _ in range(3):  # merging can free a link to move out of its formatting, and the reverse
        for a in body.find_all('a', href=True):
            # put the link outside formatting that holds nothing else
            while a.parent is not None and a.parent.name in FMT and [c for c in a.parent.contents if c is a or (getattr(c, 'name', None) or str(c).strip())] == [a]:
                f = a.parent; par = f.parent; i = par.index(f)
                f.extract(); a.extract()
                for c in list(a.contents): f.append(c.extract())
                a.append(f); par.insert(i, a)
        for a in body.find_all('a', href=True):
            if a.parent is None: continue
            while True:
                gap = []; nx = a.next_sibling
                while nx is not None and getattr(nx, 'name', None) is None and not str(nx).strip(): gap.append(nx); nx = nx.next_sibling
                if nx is None or getattr(nx, 'name', None) != 'a' or nx.get('href') != a.get('href') or 'ref' in (a.get('class') or []): break
                for g in gap: a.append(g.extract())
                for c in list(nx.contents): a.append(c.extract())
                nx.decompose(); n += 1
                # a word cut across the pieces ("<strong>Are Satani</strong>c"): keep it in one style
                cs = [c for c in a.contents if getattr(c, 'name', None) or str(c).strip()]
                if len(cs) >= 2 and getattr(cs[-1], 'name', None) is None and re.match(r'^\w{1,3}$', str(cs[-1])) and getattr(cs[-2], 'name', None) in FMT and re.search(r'\w$', cs[-2].get_text()):
                    t = cs[-1].extract(); inner = cs[-2]
                    while inner.contents and getattr(inner.contents[-1], 'name', None) in FMT: inner = inner.contents[-1]
                    inner.append(t)
    return n

def lift_see_also(body):
    """A "See also ..." line at the top of a quote box is Darwin's note, not part of the quote: move it above the box."""
    n = 0
    for q in list(body.find_all('blockquote')):
        while True:
            box = q
            while True:
                kids = [c for c in box.children if getattr(c, 'name', None) or str(c).strip()]
                if kids and kids[0].name == 'div' and len(kids) == 1: box = kids[0]
                else: break
            if not kids or getattr(kids[0], 'name', None) != 'p': break
            if not re.match(r'\s*\[?\s*See also\b', kids[0].get_text(), re.I): break
            if len(kids) == 1:
                # the box holds nothing but the note: no box
                q.unwrap(); n += 1; break
            q.insert_before(kids[0].extract()); q.insert_before('\n'); n += 1
    # a note nested deeper ("<blockquote><blockquote><blockquote><p>See also"), first in its outermost box
    for p in list(body.find_all('p')):
        if p.parent is None or not re.match(r'\s*\[?\s*See also\b', p.get_text(), re.I): continue
        top = None
        for a in p.parents:
            if a is body: break
            if a.name == 'blockquote': top = a
        if top is None: continue
        first = next((t for t in top.find_all(string=True) if t.strip()), None)
        if first is None or p not in first.parents: continue
        top.insert_before(p.extract()); top.insert_before('\n'); n += 1
        for q in list(top.find_all('blockquote'))[::-1] + [top]:
            if not q.get_text().strip() and not q.find('img'): q.decompose()
    return n

def join_epigraph_refs(body):
    """A centered bold verse with its reference on a line of its own under it ("**text**" / "(Matthew 7:15; see also
    Proverbs 26:28)", Benny Hinn): one paragraph, so wrap_epigraphs shows it as a quote."""
    for p in list(body.find_all('p')):
        nx = p.find_next_sibling()
        if nx is None or nx.name != 'p' or p.find_parent('blockquote') or p.find(['img', 'table']) or p.get('id') or nx.get('id'): continue
        if any(not (x.find_parent(class_='c') or 'c' in (x.get('class') or [])) for x in (p, nx)): continue
        t = ' '.join(nx.get_text().split())
        if _cites(p) or not re.fullmatch(r'\([^()]*\)[.;:]?', t) or not nx.select('a.ref'): continue
        tl = len(''.join(p.get_text().split()))
        bl = sum(len(''.join(b.get_text().split())) for b in p.find_all(['b', 'strong']) if not b.find_parent(['b', 'strong']))
        if not tl or bl < 0.6 * tl: continue
        while p.contents and getattr(p.contents[-1], 'name', None) is None and not str(p.contents[-1]).strip(): p.contents[-1].extract()
        if p.contents and getattr(p.contents[-1], 'name', None) is None: p.contents[-1].replace_with(str(p.contents[-1]).rstrip())
        p.append(' ')
        for c in list(nx.contents): p.append(c.extract())
        nx.decompose()

def wrap_epigraphs(body, name=''):
    """Centered verse lines (bold Scripture with its reference) not set in a quote box: show them as quotes, at
    normal size."""
    n = 0
    for p in list(body.find_all('p')):
        if p.find_parent('blockquote') or not (p.find_parent(class_='c') or 'c' in (p.get('class') or [])) or p.find(['img', 'table']): continue
        if p.get('id') or not _cites(p): continue
        t = ' '.join(p.get_text().split())
        pre = t[:t.rfind('(')].strip()
        # a heading with its reference ("I. Earthly Minded (Colossians 3:1-7, 9)") is not a quote
        ws = re.findall(r"[A-Za-z][\w'’]*", pre)
        if len(ws) > 3 and sum(w[0].isupper() for w in ws) > 0.7 * len(ws): continue  # Title Case: a heading
        if re.match(r'^[IVXLC]+\.\s', t) or not (re.search(r'[.!?,;:"\'\u201d\u2019\u2026]$', pre) or re.search(r'\)\s*[.!?]$', t)): continue
        for b in p.select('.big, .mid'): b.unwrap()
        if 'c' in (p.get('class') or []): p['class'] = [c for c in p['class'] if c != 'c'] or None
        if p.get('class') is None: del p['class']
        q = body.new_tag('blockquote', attrs={'class': 'v'})
        p.wrap(q); n += 1
    if n: EPI.append((name, n))
    return n

def join_split_bigs(body):
    """Large type applied letter by letter ("<b>A</b><span class=big>cquire</span>") breaks a word across lines,
    because large type is set as its own line: let the whole heading be large instead."""
    n = 0
    for big in list(body.select('.big')):
        if big.parent is None: continue
        t = big.get_text()
        if not t or not re.match(r'\w', t): continue
        prev = big.find_previous(string=True)
        if prev is None or not re.search(r'\w$', str(prev)): continue
        block = big.find_parent(['p', 'h1', 'h2', 'h3', 'h4', 'div', 'td'])
        if block is None or block.name == 'div' and len(block.get_text()) > 300: continue
        for b in block.select('.big'): b.unwrap()
        cls = block.get('class') or []
        if block.name not in ('h1', 'h2', 'h3', 'h4') and 'big' not in cls: block['class'] = cls + ['bigblock']
        # a date line after the heading stays small
        for t2 in block.find_all(string=re.compile(r'^\s*Last edited', re.I)):
            sm = body.new_tag('span', attrs={'class': 'small'}); t2.wrap(sm)
            sm.insert_before(body.new_tag('br'))
        n += 1
    return n

def main():
    report = []
    for f in sorted(exact.skip(glob.glob(f'{OUT}/*.html'))):
        process_file(f, report)
    for r in report: print(*r)
    print('quotes split:', sum(x[1] for x in SPLIT), 'in', sum(1 for x in SPLIT if x[1]), 'pages')
    print('epigraphs:', EPI)
    print('bigs joined:', [x for x in JOINED if x[1]])
    print('links merged:', sum(MERGED))
    print('titles deduped:', len(DEDUPED))
    for x in FUZZY: print('  fuzzy:', *x)

def process_file(f, report=None):
    """Post-process one restyled page (written by mirror2's TEMPLATE) in place. Used by main and by tools/mirror_sync.py."""
    if report is None: report = []
    if True:
        name = os.path.basename(f)
        if name == 'articles.html': return
        s = open(f, encoding='utf-8').read()
        soup = BeautifulSoup(s, 'html.parser')
        body = soup.select_one('div.body')
        if body is None: return
        for t in body.find_all(string=lambda x: x and '<!DOCTYPE' in x): t.extract()
        from bs4 import Doctype, Declaration, Comment
        for t in body.find_all(string=lambda x: isinstance(x, (Doctype, Declaration, Comment))): t.extract()
        if name in TITLE_OVERRIDE and soup.select_one('h1.book'):
            h1 = soup.select_one('h1.book'); h1.clear()
            for c in list(BeautifulSoup(TITLE_OVERRIDE[name], 'html.parser').contents): h1.append(c)
        unwrap_layout_quotes(body)
        MERGED.append(merge_links(body))
        lift_see_also(body)
        JOINED.append((name, join_split_bigs(body)))
        dedupe_title(soup, body, name)
        got, mx = (0, 0) if name in QUOTED_NOTES else footnotes(body, soup)
        if name != 'contactus.html': drop_contact(body)
        if mx: report.append((name, got, min(mx, len([x for x in soup.select('sup.fn a[href^="#n-"]')]))))
        new = BeautifulSoup(verses(body), 'html.parser')
        # no links inside links
        for a in new.select('a a.ref'): a.unwrap()
        body.clear()
        for c in list(new.contents): body.append(c)
        SPLIT.append((name, split_quotes(body)))
        join_epigraph_refs(body)
        wrap_epigraphs(body, name)
        mark_verse_quotes(body)
        if name in CRUMBS and soup.select_one('p.crumbs'):
            cr = soup.select_one('p.crumbs')
            if CRUMBS[name] is None: cr.decompose()
            else: cr.clear(); cr.append(BeautifulSoup(CRUMBS[name], 'html.parser'))
        if name in SUBTITLE and soup.select_one('h1.book'):
            t, sub = SUBTITLE[name]
            if sub is FIRST:
                fp = next(x for x in body.find_all('p') if x.get_text().strip())
                sub = fp.decode_contents().strip(); fp.decompose()
            elif sub is BIG:
                bg = body.select_one('p .big')
                fp = bg.find_parent('p')
                for x in bg.find_all(['b', 'strong']): x.unwrap()  # the subtitle style sets its own weight
                sub = bg.decode_contents().strip(); fp.decompose()
            h1 = soup.select_one('h1.book')
            if t: h1.string = t
            words = norm((t or '') + ' ' + BeautifulSoup(sub, 'html.parser').get_text(' '))
            # drop the heading lines in the body that the title and subtitle now show
            moved = []
            for x in body.find_all('p'):
                sups = x.select('sup.fn')
                nt = norm(''.join(t for t in x.find_all(string=True) if not t.find_parent('sup')))
                if not nt: continue
                if (' ' + nt + ' ') in (' ' + words + ' '):
                    moved += [sp_.extract() for sp_ in sups]  # keep its footnote markers: they go on the title
                    x.decompose()
                else: break
            for m in moved: h1.append(m)
            sp = soup.new_tag('p', attrs={'class': 'sub'})
            for c in list(BeautifulSoup(sub, 'html.parser').contents): sp.append(c)
            h1.insert_after(sp)
        if name in TITLE_IMAGE and soup.select_one('h1.book'):
            img = body.find('img')
            if img is not None:
                # the image is the title: show it in place of the text heading (its words stay as alt text)
                h1 = soup.select_one('h1.book'); h1.clear(); h1['class'] = ['book', 'img']
                img['alt'] = TITLE_IMAGE[name]; img.attrs.pop('loading', None)
                par = img.parent; h1.append(img.extract())
                while par is not body and not par.get_text().strip() and not par.find('img'):
                    nx = par.parent; par.decompose(); par = nx
                for x in body.find_all('p'):
                    if x.get_text().strip() or x.find('img'): break
                    x.decompose()
        if name in RETITLE and soup.select_one('h1.book'): retitle(soup, body, name)
        if name in HEADING_TITLE and soup.select_one('h1.book'):
            big = body.select_one('.big')
            par = big.find_parent(['p', 'address', 'h2', 'h3']) if big else None
            if par is not None:
                h1 = soup.select_one('h1.book'); h1.clear()
                for k, bg in enumerate(par.select('.big')):
                    if k and bg.get_text().strip(): h1.append(' ')
                    for x in list(bg.contents): h1.append(x.extract())
                    bg.decompose()
                for x in par.select('sup.fn'): h1.append(x.extract())
                for x in h1.find_all('br'): x.decompose()
                for t in h1.find_all(string=True):
                    t.replace_with(re.sub(r'\s+', ' ', str(t)))
                if h1.contents and isinstance(h1.contents[0], NavigableString): h1.contents[0].replace_with(str(h1.contents[0]).lstrip())
                for x in h1.find_all(['b', 'strong', 'span', 'font']): x.unwrap()
                h1.smooth()
                for t in h1.find_all(string=True): t.replace_with(re.sub(r'\s+', ' ', str(t)))
                h1.smooth()
                if h1.contents and isinstance(h1.contents[-1], NavigableString): h1.contents[-1].replace_with(str(h1.contents[-1]).rstrip())
                # what's left under the heading (a date line) stays
                while par.contents and (getattr(par.contents[0], 'name', None) == 'br' or (getattr(par.contents[0], 'name', None) is None and not str(par.contents[0]).strip())):
                    par.contents[0].extract()
                box = par.parent
                if not par.get_text().strip(): par.decompose()
                if box is not body and not box.get_text().strip() and not box.find('img'): box.decompose()
        h1 = soup.select_one('h1.book')
        if h1 is not None and soup.title is not None:
            # the browser tab shows the same title as the page
            tt = ' '.join(''.join(x for x in h1.find_all(string=True) if not x.find_parent('sup')).split()) or TITLE_IMAGE.get(name, '')
            sp = soup.select_one('p.sub')
            if name.startswith('stand') and sp is not None: tt += ', ' + ' '.join(sp.get_text().split())
            soup.title.string = tt + " · A True Church · God's Holy Word"
        h1 = soup.select_one('h1.book')
        if h1 is not None and not h1.select_one('a.ref'):
            # Scripture references in the title link too ("... Answer Man (2 Peter 2:1)")
            nh = BeautifulSoup(verses(h1), 'html.parser')
            h1.clear()
            for c in list(nh.contents): h1.append(c)
        open(f, 'w', encoding='utf-8').write(str(soup))

if __name__ == '__main__':
    main()
