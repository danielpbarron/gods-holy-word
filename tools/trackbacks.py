# Trackbacks on every article (Daniel, 2026-12-20). Each article page gets:
#  - in <head>: pingback and webmention links and the Trackback RDF block, so other blogs find where to ping;
#  - at the very end of the article (after its footnotes): a hidden "Trackbacks" section. atc/atc.js fills it
#    with the trackbacks Daniel approved (from /api/trackbacks) and shows it only when there are some
#    (Daniel 2026-12-20: no empty Trackbacks section).
# The Worker (worker/index.js) takes the pings and holds them for Daniel's approval at /admin/trackbacks.
# Safe to run again. Run on its own (python3 tools/trackbacks.py) or through tools/cachebust.py;
# tools/claude_articles/common.py calls add() when it writes a Claude article.
import glob, html as H, os, re
from urllib.parse import quote

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
SITE = 'https://holygods.org'
# Pages that aren't articles: lists, contact info, galleries (same as tools/correction.py)
SKIP = {'atc/articles', 'atc/contactus', 'atc/atc_photos', 'atc/audiofiles', 'atc/video', 'atc/member', 'claude/changes'}
HEAD_RE = re.compile(r'<!--tb-->.*?<!--/tb-->\n?', re.S)
SEC_RE = re.compile(r'<section class="trackbacks".*?</section>\n?', re.S)


def head(path, title):
    url = SITE + quote(path, safe="/'")
    ping = SITE + '/trackback' + quote(path, safe="/'")
    t = H.escape(title, quote=True)
    return ('<!--tb--><link rel="pingback" href="' + SITE + '/xmlrpc"/>'
            '<link rel="webmention" href="' + SITE + '/webmention"/>\n'
            '<!--\n<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" '
            'xmlns:trackback="http://madskills.com/public/xml/rss/module/trackback/">\n'
            f'<rdf:Description rdf:about="{H.escape(url)}" dc:identifier="{H.escape(url)}" dc:title="{t}" '
            f'trackback:ping="{H.escape(ping)}"/>\n</rdf:RDF>\n--><!--/tb-->\n')


def section(path):
    ping = SITE + '/trackback' + quote(path, safe="/'")
    return (f'<section class="trackbacks" data-trackbacks="{H.escape(path, quote=True)}" aria-label="Trackbacks" hidden>'
            '<h3>Trackbacks</h3><div class="tblist"></div>'
            f'<p class="tburl">Linked to this article? Send a trackback to <span class="u">{H.escape(ping)}</span></p>'
            '</section>\n')


def add(page, path):
    """page: the article's HTML; path: its address on the site, e.g. '/atc/lordisaman/'."""
    if '<div class="read art">' not in page:
        return page
    page = HEAD_RE.sub('', page)
    page = SEC_RE.sub('', page)
    m = re.search(r'<title>(.*?)</title>', page, re.S)
    title = H.unescape(re.sub(r'<[^>]+>', '', m.group(1))).split(' · ')[0].strip() if m else ''
    i = page.find('</head>')
    if i < 0:
        return page
    i = page.find('<!--lp-->', 0, i) if '<!--lp-->' in page[:i] else i   # the link preview tags stay last (tools/link_previews.py)
    page = page[:i] + head(path, title) + page[i:]
    j = page.rfind('</div></main>')
    if j < 0:
        return page
    return page[:j] + section(path) + page[j:]


def apply_all():
    k = 0
    for page in glob.glob(f'{D}/atc/*/index.html') + glob.glob(f'{D}/claude/**/index.html', recursive=True):
        rel = os.path.relpath(os.path.dirname(page), D).replace(os.sep, '/')
        if rel in SKIP:
            continue
        s = open(page, encoding='utf-8').read()
        t = add(s, '/' + rel + '/')
        if t != s:
            open(page, 'w', encoding='utf-8').write(t); k += 1
    return k


if __name__ == '__main__':
    print('pages with trackbacks updated:', apply_all())
