# Shared helpers for the articles on what has changed on the website and in the translation, docs/claude/changes/<date>/ (Daniel,
# January 1, 2027; tools/changes.py counts the changes, keeps the log and says when one is due). Each article's words are in its own
# script, changes_<date>.py. H, P, Q and the rest are common.py's; plain references ("Exodus 14:9") become links by themselves.
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from common import *
import common, changes
from fslib import linkify

E = {}              # the article's line in tools/changes.json
TR = {}             # every book that changed: changes.translation()
ARTS = {}           # every article of Darwin's, and every one with the note, that changed: changes.articles()
BEFORE, NOW = {}, {}


def begin(date):
    """date: the Saturday it comes out, which must have its line in tools/changes.json (python3 tools/changes.py new)."""
    E.update(next(a for a in changes.log()['articles'] if a['date'] == date)); changes.have(E['from']); changes.have(E['to'])
    TR.update(changes.translation(E['from'], E['to'])); ARTS.update(changes.articles(E['from'], E['to']))


def L(page, text):
    """A link to a page of this site, by its address after holygods.org/ ("atc/hell/", "about/#rss")."""
    return f'<a href="../../{page}">{text}</a>'


def count(what, darwin):
    """How many verses ("verses": other words; "small": only a space or a comma) or footnotes ("notes") changed in Darwin's or
    Claude's books, written "1,597"."""
    return f'{sum(len(b[what]) for b in TR.values() if b["darwin"] == darwin):,}'


def most(darwin, n):
    """The n books with the most changed verses: [(name, how many)]"""
    return sorted(((b['name'], len(b['verses'])) for b in TR.values() if b['darwin'] == darwin), key=lambda x: -x[1])[:n]


def _verse(book, c, v, store, sha):
    if book not in store: store[book] = changes.verses(json.loads(changes.show(sha, f'docs/data/{book}.json')))
    return store[book][c, v]


def was_now(*rows):
    """A list of changed verses: (reference, words before, words now[, a remark]). The words are a piece of the verse as it read in
    the article's first commit and as it reads in its last; it stops if they are not."""
    out = []
    for ref, before, now, *more in rows:
        name, c, v = re.match(r'(.+) (\d+):(\d+)$', ref).groups(); book = common.slug(name)
        for words, store, sha in ((before, BEFORE, E['from']), (now, NOW, E['to'])):
            text = _verse(book, int(c), int(v), store, sha)
            if words not in text: sys.exit(f'{ref} does not say "{words}" in {sha[:8]}: {text}')
        out.append(f'<li>{r(name, int(c), int(v), ref)}: "<b>{now}</b>"; before, "{before}".{" " + more[0] if more else ""}</li>')
    Q('<ul>' + ''.join(out) + '</ul>')


def _places(address):
    if address not in ARTS: sys.exit(f'{address} has not changed, or it is neither Darwin\'s own nor checked and edited by him and Daniel')
    return ARTS[address]['places'] + ARTS[address]['small']


def article_now(address, before, now):
    """'"now"; before, "before"' for an article, by its address ("atc/believers"). It stops if the article didn't and doesn't say so."""
    if not any(before in (x or '') and now in (y or '') for x, y in _places(address)): sys.exit(f'{address}: "{before}" has not become "{now}"')
    return f'"{now}"; before, "{before}"'


def article_gone(address, words):
    """Words that were in an article and no longer are."""
    if not any(words in (x or '') and words not in (y or '') for x, y in _places(address)): sys.exit(f'{address}: "{words}" has not been taken out')
    return f'"{words}"'


def all_told(*addresses):
    """Stops when an article changed that the text says nothing of."""
    left = [f'{x["name"]} ({p})' for p, x in ARTS.items() if x['places'] and p not in addresses]
    if left: sys.exit('the text says nothing of the changes in ' + ', '.join(left))


def every_verse(darwin):
    """A paragraph for each of Darwin's (or Claude's) books with every verse that says something else, each a link: "Ruth 1:22; 2:3, 5"."""
    for b in TR.values():
        if b['darwin'] != darwin or not b['verses']: continue
        out, last = '', None
        for c, v, *_ in b['verses']:
            out += (', ' if c == last else '; ' if last else ' ') + f'<a class="ref" href="{common.site(b["name"], c, v)}">{v if c == last else f"{c}:{v}"}</a>'; last = c
        Q(f'<p class="l"><b>{b["name"]}</b>{out}</p>')


def finish(title, summary, footer=None):
    """Writes the page. title: for the browser's tab and chat apps; summary: one or two sentences for the RSS file and the list."""
    date = E['date']; d = changes.log(); e = next(a for a in d['articles'] if a['date'] == date)
    if e['summary'] != summary: e['summary'] = summary; changes.save(d)
    common.write(f'changes/{date}', f'{changes.TITLE}, {changes.day(date)}', f'by Claude · not written or reviewed by Darwin Fish · {changes.day(date)}',
                 title, footer or "Written by Claude for God's Holy Word. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering.",
                 changes.span(E))
    p = f'{common.ROOT}/claude/changes/{date}/index.html'
    s = re.sub(r'"\.\./\.\./(?!\.\./)', '"../../../', linkify(open(p, encoding='utf-8').read()))     # this page is one folder deeper
    import addresses, page_buttons
    s = s.replace('<h1 class="book">', f'<h1 class="book" data-up="../|{changes.TITLE}|{changes.day(date)}">', 1)
    s = page_buttons.add(addresses.fix(s))
    open(p, 'w', encoding='utf-8').write(s)
