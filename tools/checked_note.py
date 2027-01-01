# The note on a Claude article that Daniel and Darwin have both checked and edited (Darwin, January 1, 2027: "You should note on the
# articles, produced by Claude, checked and edited by Daniel and Darwin", "After we've done so"). It takes the place of "by Claude, in
# the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish" in the byline, which is no longer true by then; the
# date after it stays.
#
# To add it: put the article's address (what follows holygods.org/claude/, such as 'fallenstate/jay-dyer') in BOTH, then do the steps
# under "Publishing" in README.md. Only when BOTH are finished with the WHOLE article: Daniel's check of the quotes (CHECKED in
# tools/articles_index.py) is not that. To take it off: take the address out and run the article's own script again.
# Safe to run again. Called by tools/cachebust.py and tools/claude_articles/common.py.
import os, re, sys

BOTH = []

NOTE = 'produced by Claude · checked and edited by Daniel and Darwin'
D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'claude'))
CRUMB = re.compile(r'(<p class="crumbs">)(.*?)(</p>)', re.S)
DATE = re.compile(r'[A-Z][a-z]+ \d{1,2}, \d{4}$')


def _note(m):
    date = DATE.search(re.sub(r'<[^>]+>', '', m.group(2)).strip())
    return m.group(1) + NOTE + (f' · {date.group(0)}' if date else '') + m.group(3)


def mark(page, slug):
    """The page with the note in its byline, if the article is in BOTH."""
    if slug not in BOTH: return page
    page, n = CRUMB.subn(_note, page, count=1)
    if not n: sys.exit(f'checked_note: claude/{slug} has no byline')
    import byline_parts
    return byline_parts.mark(page)


def apply_all():
    """How many articles have the note."""
    for slug in BOTH:
        f = f'{D}/{slug}/index.html'
        if not os.path.isfile(f): sys.exit(f'checked_note: there is no article at claude/{slug}')
        s = open(f, encoding='utf-8').read()
        t = mark(s, slug)
        if t != s: open(f, 'w', encoding='utf-8').write(t)
    return len(BOTH)


if __name__ == '__main__':
    print('articles with the note "checked and edited by Daniel and Darwin":', apply_all())
