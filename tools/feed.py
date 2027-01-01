# The website's RSS file, https://holygods.org/rss.xml (Daniel, January 1, 2027: "i want the website to have an rss file that updates
# when a new article has been marked as approved by darwin", and the articles on what has changed "should also show up in the rss file").
# A feed reader (an app that follows websites) reads it and shows its owner each new entry. In it, newest first:
#   - every article of Darwin's that is new on the Articles list ("all the articles were we mirrored from atruechurch.info and
#     800howtrue.com count as already approved by darwin", Daniel, the same day), dated when it was first listed (tools/listed.json).
#     Those that were here before he said so are not in it, since a feed reader would show all of them as new;
#   - every article of Claude's with the note "checked and edited by Daniel and Darwin" (BOTH in tools/checked_note.py), dated when it
#     first got the note here. It must be on the Articles list too: an unlisted article is not told to anyone;
#   - every article on what has changed that has come out (tools/changes.py), dated at that Saturday's sunset in Jerusalem.
# tools/feed.json keeps when each checked article was first in the file, so that a rebuild never makes an old one look new.
#
# A browser shows the file as a page: docs/rss.css gives it a look, and the lines that begin with <h: are for that page only (a feed
# reader passes over them). Browsers are giving up XSLT, so it isn't used. The file must be served as application/xml, as Cloudflare
# does by itself: as application/rss+xml a browser would download it instead.
#
# Also puts the line into every English page by which a feed reader finds the file when it is given any address of the site.
# Run by tools/cachebust.py. Safe to run again.
import datetime as dt, email.utils, glob, html, json, os, re, sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import changes, checked_note, exact, newest

D = os.path.normpath(os.path.join(HERE, '..', 'docs'))
STATE = os.path.join(HERE, 'feed.json')
SINCE = '2027-01-01T23:17:56Z'      # Darwin's articles listed after this are in the file
SITE = 'https://holygods.org/'
NAME = "God's Holy Word"
ABOUT = ("New articles by Darwin Fish, articles by Claude that he and Daniel have both checked and edited, and articles on what has "
         'changed on the website and in the translation.')
LINK = f'<link rel="alternate" type="application/rss+xml" title="{NAME}" href="/rss.xml">'
ICON = '<link rel="apple-touch-icon" href="/apple-touch-icon.png">'      # the line it stands after


def title(page):
    return html.unescape(re.search(r'<title>(.*?)</title>', open(f'{D}/{page}', encoding='utf-8').read(), re.S)[1]).split(' · ')[0].strip()


def darwins():
    """[(time, title, page, words)] of Darwin's articles that came to the Articles list since the file began."""
    when = json.load(open(newest.STATE, encoding='utf-8'))
    on = newest.listed(open(f'{D}/atc/articles/index.html', encoding='utf-8').read())
    return [(when[p].split()[0], name, f'{p}/', 'By Darwin Fish.') for p, name, claude in on if not claude and when.get(p, '') > SINCE]


def checked():
    """[(time, title, page, words)] of the articles that Daniel and Darwin have checked and edited."""
    import link_previews
    public = set(link_previews.pages())
    when = json.load(open(STATE, encoding='utf-8')) if os.path.exists(STATE) else {}
    on = []
    for slug in checked_note.BOTH:
        if f'claude/{slug}/index.html' in public: on.append(slug)
        else: print(f'NOT in the RSS file: claude/{slug} is checked and edited, but it is not on the Articles list')
    now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    new = {s: when.get(s, now) for s in on}         # one whose note is taken off counts as new when it gets it again
    if new != when: open(STATE, 'w', encoding='utf-8').write(json.dumps(new, indent=0, sort_keys=True) + '\n')
    return [(t, title(f'claude/{s}/index.html'), f'claude/{s}/', 'Produced by Claude, checked and edited by Daniel and Darwin.') for s, t in new.items()]


def changed():
    return [(a['out'], f'{changes.TITLE}: {changes.span(a)}', f'claude/changes/{a["date"]}/', a['summary']) for a in changes.out()]


def item(t, name, path, words):
    t = dt.datetime.fromisoformat(t); day = t.astimezone(changes.ZoneInfo('America/Chicago')); url = escape(SITE + path)
    plain = escape(html.unescape(re.sub(r'<[^>]+>', '', words)))
    return f'''<item>
<title>{escape(name)}</title>
<link>{url}</link>
<guid isPermaLink="true">{url}</guid>
<pubDate>{email.utils.format_datetime(t)}</pubDate>
<description>{plain}</description>
<h:p><h:a href="{url}">{escape(name)}</h:a><h:span>{day:%B} {day.day}, {day.year}</h:span>{plain}</h:p>
</item>
'''


def build():
    """Writes docs/rss.xml. Returns the number of entries."""
    rows = sorted(darwins() + checked() + changed(), reverse=True)
    last = f'<lastBuildDate>{email.utils.format_datetime(dt.datetime.fromisoformat(rows[0][0]))}</lastBuildDate>\n' if rows else ''
    so_far = ' Everything in it so far is also below.' if rows else ' It has no entry yet.'
    s = f'''<?xml version="1.0" encoding="UTF-8"?>
<?xml-stylesheet type="text/css" href="/rss.css"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:h="http://www.w3.org/1999/xhtml">
<channel>
<title>{NAME}</title>
<link>{SITE}</link>
<description>{ABOUT}</description>
<language>en</language>
{last}<atom:link href="{SITE}rss.xml" rel="self" type="application/rss+xml"/>
<h:meta name="viewport" content="width=device-width, initial-scale=1"/>
<h:p>This is the RSS file of <h:a href="{SITE}home/">this website</h:a>. Give its address, <h:b>holygods.org/rss.xml</h:b>, to a feed reader (an app that follows websites), and each new entry shows there.{so_far}</h:p>
{''.join(item(*r) for r in rows)}</channel>
</rss>
'''
    open(f'{D}/rss.xml', 'w', encoding='utf-8').write(s)
    return len(rows)


def add(page):
    """An English page with the site's header gets the line; the tract designs and the exact copies don't."""
    if LINK in page or ICON not in page or '<header class="top">' not in page or '<html lang="en">' not in page: return page
    return page.replace(ICON, f'{ICON}\n{LINK}', 1)


def without(page):
    """link_previews.py uses it: the line doesn't show in a page's preview picture."""
    return page.replace('\n' + LINK, '')


def link_all():
    k = 0
    for f in exact.skip(glob.glob(f'{D}/**/*.html', recursive=True)):
        s = open(f, encoding='utf-8').read(); t = add(s)
        if t != s: open(f, 'w', encoding='utf-8').write(t); k += 1
    return k


if __name__ == '__main__':
    print('entries in the RSS file:', build())
    print('pages that name it:', link_all())
