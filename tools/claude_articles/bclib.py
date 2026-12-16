# Shared helpers for Claude's articles answering Based Camp episodes (docs/claude/basedcamp/<name>/).
# Each episode quote is copied from the episode's Substack transcript and links to the place it is found there
# (a text-fragment link). Pages sit one folder deeper than other Claude articles, so links get one more ../.
import os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common

EP = [None]
def episode(slug): EP[0] = 'https://basedcamppodcast.substack.com/p/' + slug; return EP[0]
def at(words):
    if isinstance(words, tuple): return EP[0] + '#:~:text=' + ','.join(urllib.parse.quote(w, safe='') for w in words)
    return EP[0] + '#:~:text=' + urllib.parse.quote(words, safe='')
def bc(text, who=None, words=None):
    """A block quotation of the episode (who = the speaker, if named), linked to the place in its transcript."""
    label = f'{who}, Based Camp' if who else 'Based Camp'
    return f'<blockquote class="tp"><p>{text} (<a href="{at(words or text)}">{label}</a>)</p></blockquote>'
def bq(text, words=None):
    return f'"<a href="{at(words or text)}">{text}</a>"'
def A(page, name): return f'<a href="../../atc/{page}/">{name}</a>'
def C(page, name): return f'<a href="@@C/{page}/">{name}</a>'   # another Claude article
def BC(name, title): return f'<a href="@@BC/{name}/">{title}</a>'  # another Based Camp article

def finish(name, title, short, sub):
    common.write('basedcamp/' + name, title, "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish",
                 short, f'''Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists (with his footnotes), otherwise Claude's rendering. Quotations of the episode from its <a href="{EP[0]}">transcript</a>.''', sub=sub)
    p = f'{common.ROOT}/claude/basedcamp/{name}/index.html'
    s = open(p, encoding='utf-8').read().replace('"../../', '"../../../').replace('"@@C/', '"../../').replace('"@@BC/', '"../')
    open(p, 'w', encoding='utf-8').write(s)

def darwin_text(book, ch, v, start, end, ref):
    """Darwin's text from `start` up to (not including) `end`, for passages the edition HTML gives no verse ids
    (e.g. chapters with [1H2] English/Hebrew verse markers). Footnotes go in the end list like darwin()."""
    import re as _re
    from bs4 import BeautifulSoup
    s = ed.doc(ed.SLUG[book]); a = s.index(start); b = s.index(end, a)
    soup = BeautifulSoup(s[a:b], 'html.parser')
    html = _re.sub(r'\s*\[\d+H\d+\]\s*', ' ', str(soup)).strip()
    for sup in soup.find_all('sup'):
        n = _re.sub(r'\D', '', sup.find('a').get('href', ''))
        common.NOTE_ID[0] += 1; nid = k = common.NOTE_ID[0]
        html = _re.sub(rf'<sup class="fn"><a href="#fn{n}" id="r{n}">{n}</a></sup>',
                       f'</b><sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(k)}</a></sup><b>', html, count=1)
        li = ed.note(book, n); site_links(li)
        common.ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(k)}</a><div><p>{li.decode_contents().strip()}</p></div></li>')
    q = f'<blockquote><p><b>{html}</b> (<a class="ref" href="{site(book, ch, v)}">{ref}</a>)</p>'
    return q.replace('<b></b>', '').replace('<b> </b>', ' ') + '</blockquote>'
