# Build docs/atc/articles.html grouped the way Darwin groups his articles on atruechurch.info
# (God, Controversy, Various, Family, Salvation on his "misc" page; false teachers, false churches and
# ministries, and false books on his false teachers page), plus the blog and other pages.
import re, glob, os, html, urllib.parse
import exact
from bs4 import BeautifulSoup

RAW = '/tmp/atc/raw'; OUT = '/home/user/gods-holy-word/docs/atc'

def sections(f):
    """Ordered (heading image, [pages]) from one of Darwin's index pages."""
    s = open(f'{RAW}/{f}', encoding='latin-1').read()
    cur = None; out = {}
    for m in re.finditer(r'<img[^>]*src="([^"]*)"[^>]*>|<a[^>]*href="([^"#]*)"[^>]*>', s, re.I):
        if m.group(1): cur = m.group(1); out.setdefault(cur, []); continue
        h = re.sub(r'^https?://(www\.)?atruechurch\.info/', '', m.group(2))
        if cur and '/' not in h and h.endswith('.html') and h not in out[cur]: out[cur].append(h)
    return out

LIST_TITLE = {'conjurske.html': 'Glenn Conjurske', 'faq.html': 'FAQ', 'justification.html': 'Justification & Sanctification', 'lordisaman.html': 'The Lord Is A Man', 'horses.html': 'These Horses Are God!', 'deception.html': 'Yehvah Is The Cause of Deception', 'christmas.html': 'Christmas', 'rockwood.html': 'Perry Rockwood', 'darp.html': 'Drug & Alcohol Recovery Programs', 'hermeneutics.html': 'Our Hermeneutics', 'pilgrimsprogress.html': "Pilgrim's Progress", 'stand1.html': 'Where Do We Stand?', 'atf.html': 'Acquire The Fire', 'aa.html': 'Alcoholics Anonymous', 'crimoney.html': 'C.R.I.', 'centralchristian.html': 'Central Christian Church', 'churchofchrist.html': 'Church of Christ', 'cogic.html': 'Church Of God In Christ', 'coptic.html': 'Coptic Orthodox Church Of Egypt', 'fathersloveletter.html': "Father's Love Letter", 'jw.html': "Jehovah's Witnesses", 'lbc.html': 'Laurelglen Bible Church', 'letusreason.html': 'Let Us Reason Ministries', 'deathchurch.html': 'life.church', 'mormonism.html': 'Mormonism', 'newwine.html': 'New Wine Christian Center', 'promisekeepers.html': 'Promise Keepers', 'catholicism.html': 'Roman Catholicism', 'adventists.html': 'Seventh-Day Adventists', 'stine.html': 'Stine Road Baptist', 'twelvetribes.html': 'Twelve Tribes', 'valleybaptist.html': 'Valley Baptist Church', 'valleybible.html': 'Valley Bible Fellowship', 'womenoffaith.html': 'Women of Faith', 'annegrahamlotz.html': 'Anne Graham Lotz', 'bennyhinn.html': 'Benny Hinn', 'graham.html': 'Billy Graham', 'spurgeon.html': 'Charles Spurgeon', 'stanley.html': 'Charles Stanley', 'chicktracts.html': 'Jack Chick', 'smith1.html': 'Chuck Smith', 'cloud.html': 'David Cloud', 'bertolini.html': 'Dewey Bertolini', 'dobson.html': 'James Dobson', 'franklingraham.html': 'Franklin Graham', 'fredprice.html': 'Fred Price', 'ginojennings.html': 'Gino Jennings', 'godhatesphelps.html': 'Fred Phelps', 'hisunholychurch.html': 'Gregory Williams', 'hank.html': 'Hank Hanegraaff', 'harrybethel.html': 'Harry Bethel', 'HebrewInsightsFromRevelation.html': 'Eli Lizorkin-Eyzenberg', 'mcgee.html': 'J. Vernon McGee', 'hayford.html': 'Jack Hayford', 'cobrae.html': 'Jim Cobrae', 'joelosteen.html': 'Joel Osteen', 'hagee.html': 'John Hagee', 'joycemeyer.html': 'Joyce Meyer', 'keithgreen.html': 'Keith Green', 'kenham.html': 'Ken Ham', 'feldick.html': 'Les Feldick', 'driscoll.html': 'Mark Driscoll', 'breese.html': 'David Breese', 'bobgan.html': 'Martin & Deidre Bobgan', 'miles.html': 'Miles McPherson', 'patrobertson.html': 'Pat Robertson', 'chappell.html': 'Paul Chappell', 'paulwasher.html': 'Paul Washer', 'pearls.html': 'Michael & Debi Pearl', 'rickwarren.html': 'Rick Warren', 'schuller.html': 'Robert Schuller', 'shoemaker.html': 'Steven Shoemaker', 'jakes.html': 'T. D. Jakes', 'tonycampolo.html': 'Tony Campolo', 'evans.html': 'Tony Evans', 'macarthur.html': 'John MacArthur', 'stevenanderson.html': 'Steven Anderson', 'davehunt.html': 'Dave Hunt', 'drjeremiah.html': 'David Jeremiah', 'rejecttapes.html': 'Tapes No Longer Available And Why', 'believers.html': 'Believers Of The Past', 'kenham.html': 'Ken Ham'}  # shorter name on the list (Daniel)

def build():
    misc = sections('mischome.html'); ft = sections('falseteachershome.html')
    cats = [
        ('Salvation', misc['salvationtitle.png'][:6]),
        ('God', misc['godtitle.png']),
        ('Controversy', misc['controversytitle.png']),
        ('Various', misc['varioustitle.png']),
        ('Family', misc['familytitle.png']),
        ('False Churches', ft['falseministriesnew.png']),
        ('False Teachers', ft['falseteachersnew.png']),
        ('False Books, Films & Doctrines', ft['falsenew.png'][:10]),
    ]
    titles = {}
    for f in exact.skip(glob.glob(f'{OUT}/*.html')):
        p = os.path.basename(f)
        if p in ('articles.html', 'index.html'): continue
        h1 = BeautifulSoup(open(f, encoding='utf-8').read(), 'html.parser').select_one('h1.book')
        titles[p] = LIST_TITLE.get(p) or (' '.join(h1.get_text().split()) if h1 else p)
    skip = {'home.html', 'mischome.html', 'falseteachershome.html', 'falseteachers.html', 'passport.html', 'member.html', 'wordsforthefearofgod.html', 'falsewine1.html', 'stand2.html', 'stand3.html', 'macarthuronsuicide.html', 'macsonship.html', 'macstudybible.html', 'praiseshayford.html', 'macletter1.html', 'macshypocrisy.html', 'AndersonCorrectingtheKJVB.html', 'macresponse.html', "anderson'stwistedeternalsecurity.html", 'saulssuicide.html', 'hunt2.html', 'wolveswhoteachgoddoesnotsendpeopletohell.html', 'athanasian.creed.html'}  # from passport on: not listed (Daniel)
    placed = {}; groups = {}
    force = {'pilgrimsprogress.html': 'False Books, Films & Doctrines', 'familybiblefilms.html': 'False Books, Films & Doctrines', 'fathersloveletter.html': 'False Books, Films & Doctrines', 'earlychurchfathers.html': 'Controversy', 'hermeneutics.html': 'About A True Church',
             **{p: 'False Christians' for p in NOT_LEADERS}}  # Daniel
    for p, name in force.items():
        if p in titles: placed[p] = name; groups.setdefault(name, []).append(p)
    for name, pages in cats:
        for p in pages:
            if p in titles and p not in placed and p not in skip:
                placed[p] = name; groups.setdefault(name, []).append(p)
    # pages not on Darwin's index pages, placed with the articles they belong to
    extra = {
        'False Churches': ['newwine.html', 'AmericanBaptist.html'],
        'False Teachers': ['macsonship.html', 'macshypocrisy.html', 'macarthuronsuicide.html', 'praiseshayford.html', 'macstudybible.html',
                           'macletter1.html', 'macresponse.html', 'hunt2.html', 'saulssuicide.html', 'wolveswhoteachgoddoesnotsendpeopletohell.html',
                           'annegrahamlotz.html', 'AndersonCorrectingtheKJVB.html', "anderson'stwistedeternalsecurity.html"],
        'God': ['wordsforthefearofgod.html'],
        'Various': ['wolf.html', 'stand2.html', 'stand3.html'],
        'Controversy': ['falsewine1.html'],
        'About A True Church': ['darwin.html', 'statement.html', 'faq.html', 'contactus.html', 'member.html', 'ourside.html', 'rejecttapes.html', 'passport.html'],
    }
    for name, pages in extra.items():
        for p in pages:
            if p in titles and p not in placed and p not in skip:
                placed[p] = name; groups.setdefault(name, []).append(p)
    rest = [p for p in titles if p not in placed and p not in skip]
    media = re.compile(r'video|slideshow|song|audio|pics|photos|movie|trailer|crusade|tract|idiot|tragedy|interview|fairytales|conglomeration|realtruth', re.I)
    for p in rest:
        name = ('Blog' if re.match(r'(archived)?blog', p) else
                'Videos, Audio & Photos' if media.search(p + ' ' + titles[p]) else 'Letters & Other Pages')
        groups.setdefault(name, []).append(p)
    order = [c for c, _ in cats] + ['About A True Church', 'Blog', 'Videos, Audio & Photos']  # letters and other leftovers aren't listed (Daniel)
    order.insert(order.index('False Teachers') + 1, 'False Christians')
    groups.setdefault('False Christians', [])
    key = lambda p: re.sub(r'^(the|a)\s+', '', titles[p].lower().lstrip('"\'“'))
    blog_key = lambda p: (0 if p.startswith('blog') else 1, int(re.sub(r'\D', '', p) or 0))
    toc = ' · '.join(f'<a href="#{slug(c)}">{html.escape(c)}</a>' for c in order if c in groups)
    parts = [intro('savednot.html', 'whatmustido.html', 'heisholygods.html'),
             f'<p class="toc">{toc}</p>']
    for c in order:
        if c not in groups: continue
        ps = sorted(groups[c], key=blog_key if c == 'Blog' else key)
        items = [(key(p), f'<li><a href="{urllib.parse.quote(p)}">{html.escape(titles[p])}</a></li>') for p in ps]
        if c != 'Blog':
            # articles written by Claude (docs/claude/), listed with Darwin's and marked as Claude's (Daniel)
            items += [(t.lower(), f'<li><a href="{u}">{html.escape(t)}</a> <span class="by">(by Claude)</span></li>') for u, t in CLAUDE_LIST.get(c, [])]
            items.sort(key=lambda x: x[0])
        li = ''.join(x[1] for x in items)
        parts.append(f'<h2 id="{slug(c)}" class="sec">{html.escape(c)}</h2><ul class="list">{li}</ul>')
    if any(CLAUDE_LIST.values()): parts.append(LLM_NOTE)
    f = f'{OUT}/articles.html'
    soup = BeautifulSoup(open(f, encoding='utf-8').read(), 'html.parser')
    body = soup.select_one('div.body'); body.clear()
    body.append(BeautifulSoup(''.join(parts), 'html.parser'))
    cr = soup.select_one('p.crumbs')  # Daniel 2026-12-19: no byline on the list page
    if cr: cr.decompose()
    open(f, 'w', encoding='utf-8').write(str(soup))
    # atruechurch.info's home page repeats "You Think You're Saved, But You're Not!" with its picture menu;
    # in the mirror the article list is the home page, so send links and the old pages there
    for g in exact.skip(glob.glob(f'{OUT}/*.html')):
        p = os.path.basename(g)
        if p in ('home.html', 'index.html'): continue
        t = open(g, encoding='utf-8').read()
        n = re.sub(r'href="(?:home|index)\.html"', 'href="articles.html"', t)
        if n != t: open(g, 'w', encoding='utf-8').write(n)
    for p in ('home.html', 'index.html'):
        open(f'{OUT}/{p}', 'w', encoding='utf-8').write('<!DOCTYPE html><meta charset="utf-8"><title>Articles</title>'
            '<meta http-equiv="refresh" content="0; url=articles.html"><link rel="canonical" href="articles.html">'
            '<p><a href="articles.html">Articles by Darwin Fish</a></p>')
    return {c: len(v) for c, v in groups.items()}

# Daniel 2026-12-26: our own words say LLM (pronounced "lem", so "a LLM"), not AI, with a footnote saying why
LLM_MARK = '<sup class="fn"><a href="#n-1" id="r-1">i</a></sup>'
LLM_NOTE = ('<div class="notes"><h3>Footnotes</h3><ol><li id="n-1"><a class="n" href="#r-1">i</a><div>LLM (pronounced "lem") is short for "large language model," the kind of program Claude is.'
            ' It is used here instead of "AI" because "AI" is too broad a term, covering many other kinds of programs,'
            ' and has negative connotations.</div></li></ol></div>')

INTRO = ('<p>This page lists articles by Darwin Fish, mirrored from <a href="https://www.atruechurch.info">atruechurch.info</a>, '
         'and articles written by Claude, a LLM' + LLM_MARK + ' made by Anthropic. Claude\'s are marked <span class="by">(by Claude)</span>; '
         'all the others are Darwin\'s. They are grouped much as Darwin groups his articles on his site, with one section added here, '
         '<a href="#false-christians">False Christians</a>. '
         'Start with Darwin\'s <a href="{}">You Think You\'re Saved, But You\'re Not!</a>, '
         '<a href="{}">What Must I Do To Be Saved?</a> or <a href="{}">He Is Holy Gods</a>.</p>')

# Darwin's False Teachers who neither led an assembly nor were ministers (Daniel 2026-12-22)
NOT_LEADERS = ['dobson.html', 'kenham.html', 'chicktracts.html']

FS = '../claude/fallenstate/'
# Daniel 2026-12-27: all of Claude's articles are off the list until he has checked every quote in them against its source.
# He puts them back one at a time: add the article's address to CHECKED (as written in CLAUDE_HELD), then run
# `python3 tools/articles_index.py refresh`, tools/cachebust.py and tools/link_previews.py. The articles themselves stay
# at their addresses; while held they are out of the site search, the home page, the sitemap and the files for AI.
CHECKED = ['../claude/api-bible/',   # 2026-12-27
           '../claude/orthodoxy/', '../claude/greek-orthodoxy/', '../claude/piper/', '../claude/rob-mccoy/', '../claude/swindoll/', '../claude/tbn/', '../claude/cbn/', '../claude/godlogic/',
           *(FS + x + '/' for x in ('calvin-robinson', 'curt-thomas', 'garland-hunt', 'gerald-johnson', 'gerson', 'gino-jennings', 'hebrew-israelite', 'jesse-lee-peterson',
                                        'kirt-schneider', 'miguel-martinez', 'ray-comfort', 'tovia-singer',
                                        'amanda-grace', 'daniel-brandenburg', 'krissy-miles', 'stephen-gadberry',
                                        'exorcist', 'jory-micah', 'steve-wohlberg', 'arik-greenberg', 'catholic-nun', 'christian-democrats', 'damon-garcia', 'dinesh-dsouza',
                                        'jay-dyer', 'john-west', 'michael-lee', 'theo-kousouli')),
           '../claude/charlie-kirk/']   # 2026-12-28
# Daniel 2026-12-22: people who lead an assembly, or identify as a minister, go under False Teachers; everyone else
# under False Christians.
# Not Christians by their own account, so under False Teachers though no assembly is known: the Gersons (she is a rabbi).
CLAUDE_HELD = {'False Churches': [('../claude/api-bible/', 'American Bible Society'),
                                  ('../claude/orthodoxy/', 'Eastern Orthodoxy'), ('../claude/greek-orthodoxy/', 'Greek Orthodoxy')],
               'False Teachers': [('../claude/piper/', 'John Piper'),
                                  ('../claude/rob-mccoy/', 'Rob McCoy'),
                                  ('../claude/swindoll/', 'Chuck Swindoll'), ('../claude/tbn/', 'TBN'), ('../claude/cbn/', 'CBN'),   # named in the tract
                                  ('../claude/godlogic/', 'GodLogic'),   # an ordained minister, though no pastor
                                  (FS + 'calvin-robinson/', 'Calvin Robinson'), (FS + 'curt-thomas/', 'Curt D. Thomas'),
                                  (FS + 'garland-hunt/', 'Garland Hunt'), (FS + 'gerald-johnson/', 'Gerald Johnson'),
                                  (FS + 'gerson/', 'Mark & Erica Gerson'), (FS + 'gino-jennings/', 'Gino Jennings'),
                                  (FS + 'hebrew-israelite/', 'Captain Tazaryach'), (FS + 'jesse-lee-peterson/', 'Jesse Lee Peterson'),
                                  (FS + 'kirt-schneider/', 'Kirt Schneider'), (FS + 'krissy-miles/', 'Krissy Miles'),
                                  (FS + 'miguel-martinez/', 'Miguel Martinez'), (FS + 'ray-comfort/', 'Ray Comfort'),
                                  (FS + 'stephen-gadberry/', 'Stephen Gadberry'), (FS + 'tovia-singer/', 'Tovia Singer'),
                                  (FS + 'amanda-grace/', 'Amanda Grace'),
                                  (FS + 'daniel-brandenburg/', 'Daniel Brandenburg'),
                                  (FS + 'exorcist/', 'Carlos Oliveira'),
                                  (FS + 'jory-micah/', 'Jory Micah'),
                                  (FS + 'steve-wohlberg/', 'Steve Wohlberg')],
               'False Christians': [('../claude/charlie-kirk/', 'Charlie Kirk'), (FS + 'arik-greenberg/', 'Arik Greenberg'),
                                    (FS + 'catholic-nun/', 'Rose Pacatte'),
                                    (FS + 'christian-democrats/', 'Christina Forrester'),
                                    (FS + 'damon-garcia/', 'Damon Garcia'),
                                    (FS + 'dinesh-dsouza/', "Dinesh D'Souza"),
                                    (FS + 'jay-dyer/', 'Jay Dyer'),
                                    (FS + 'john-west/', 'John G. West'),
                                    (FS + 'michael-lee/', 'Michael Lee'),
                                    (FS + 'theo-kousouli/', 'Theo Kousouli')]}

CLAUDE_LIST = {c: [a for a in arts if a[0] in CHECKED] for c, arts in CLAUDE_HELD.items()}

def intro(*links):
    s = INTRO.format(*links)
    if any(CLAUDE_LIST.values()): return s
    # none of Claude's on the list: say only whose articles these are, without the LLM footnote
    return re.sub(r', and articles written by Claude.*?all the others are Darwin\'s\.', '.', s)

def refresh():
    """Bring the published list (docs/atc/articles/index.html) in line with INTRO and CLAUDE_LIST, leaving Darwin's
    entries as they are. Needs no crawl of atruechurch.info, unlike build()."""
    f = f'{OUT}/articles/index.html'
    s = open(f, encoding='utf-8').read()
    m = re.search(r'(<div class="body">)(.*)(</div>\n</div></main>)', s, re.S)
    body = BeautifulSoup(m.group(2), 'html.parser')
    for a in body.select('ul.list a[href^="../../claude/"]'): a.find_parent('li').decompose()
    if not body.find(id='false-christians'):
        body.find(id='false-teachers').find_next_sibling('ul').insert_after(BeautifulSoup(
            '<h2 id="false-christians" class="sec">False Christians</h2><ul class="list"></ul>', 'html.parser'))
    for p in NOT_LEADERS:
        li = body.select_one(f'ul.list a[href="../{p[:-5]}/"]').find_parent('li').extract()
        body.find(id='false-christians').find_next_sibling('ul').append(li)
    key = lambda li: re.sub(r'^(the|a)\s+', '', li.a.get_text().lower().lstrip('"\'\u201c'))
    for c, arts in CLAUDE_LIST.items():
        ul = body.find(id=slug(c)).find_next_sibling('ul')
        lis = ul.find_all('li', recursive=False)
        lis += [BeautifulSoup(f'<li><a href="../{u}">{html.escape(t, quote=False)}</a> <span class="by">(by Claude)</span></li>', 'html.parser').li for u, t in arts]
        ul.clear()
        for li in sorted(lis, key=key): ul.append(li)
    body.p.replace_with(BeautifulSoup(intro('../savednot/', '../whatmustido/', '../heisholygods/'), 'html.parser'))
    toc = ' · '.join(f'<a href="#{h["id"]}">{html.escape(h.get_text())}</a>' for h in body.select('h2.sec'))
    body.select_one('p.toc').replace_with(BeautifulSoup(f'<p class="toc">{toc}</p>', 'html.parser'))
    for x in body.select('.notes'): x.decompose()
    if any(CLAUDE_LIST.values()): body.append(BeautifulSoup(LLM_NOTE, 'html.parser'))
    open(f, 'w', encoding='utf-8').write(s[:m.start(2)] + str(body) + s[m.end(2):])

def slug(c): return re.sub(r'[^a-z]+', '-', c.lower()).strip('-')

if __name__ == '__main__':
    import sys
    print(refresh() if sys.argv[1:] == ['refresh'] else build())
