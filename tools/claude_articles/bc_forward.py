# Sends the addresses of the first Based Camp articles (December 2026, one for each episode) and of the first Techno-Puritanism
# article to the ones that replaced them (Daniel asked for the redo on 2026-12-25). Writes a small forwarding page at each old
# address. Run it again if the title of a new article or the name of one of its sections changes. The old articles themselves,
# with the scripts that built them, are in the repository's history before this file was added.
import os, re

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'claude'))
MAIN = 'deus-ex-machina'
MOVED = {   # old address: new article, and the section of it (without its number) where the subject is
    'abraham-isaac': ('being-tested', ''), 'abrahamic-faith': ('future-god', ''), 'adam-eve': (MAIN, 'those-were-training-wheels'),
    'amalek': (MAIN, 'that-s-not-a-very-moral-answer'), 'angels': ('resist-the-devil', ''), 'cartoon': (MAIN, ''),
    'christmas': (MAIN, 'our-most-active-holiday'), 'cross': (MAIN, 'reliving-the-low-point'), 'devil': ('resist-the-devil', ''),
    'evolution': ('one-blood', ''), 'fertility': ('the-weak', ''), 'generation': (MAIN, 'it-doesn-t-need-to-be-literal'),
    'genesis-numbers': ('one-blood', 'all-the-high-mountains'), 'hell': ('their-worm', ''), 'idolatry': ('know-you', ''),
    'in-passing': (MAIN, ''), 'judaism': ('no-other-name', ''), 'lust': (MAIN, 'only-porn-that-is-drawn'),
    'marriage': (MAIN, 'is-there-anything-more-perverse'), 'martyrdom': ('one-way', ''), 'more-sins': ('do-not-add', ''),
    'pre-adamites': ('one-blood', ''), 'prophets': ('one-way', ''), 'religion': ('one-way', ''), 'sacrifice': ('our-sins', ''),
    'sins': ('do-not-add', ''), 'slavery': (MAIN, 'not-a-good-system'), 'tomboy': (MAIN, 'how-much-better-your-life-is-gonna-be'),
}


def target(new, section):
    """The new article's title, and its address within basedcamp/."""
    s = open(f'{D}/basedcamp/{new}/index.html', encoding='utf-8').read()
    title = re.sub(r'<[^>]+>', '', re.search(r'<h1 class="book">(.*?)</h1>', s, re.S)[1]).strip()
    if not section: return title, f'{new}/'
    return title, f'{new}/#' + re.search(rf'id="([ivxlc]+-{re.escape(section)})"', s)[1]


def forward(old, to, title):
    os.makedirs(old, exist_ok=True)
    with open(f'{old}/index.html', 'w', encoding='utf-8') as f:
        f.write(f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"/><title>{title} · God's Holy Word</title>
<meta http-equiv="refresh" content="0; url={to}"/><link rel="canonical" href="{to.split('#')[0]}"/>
<script>location.replace('{to}')</script></head>
<body><p>This article has moved to <a href="{to}">{title}</a>.</p></body></html>
""")


if __name__ == '__main__':
    for old, (new, section) in MOVED.items():
        title, to = target(new, section)
        forward(f'{D}/basedcamp/{old}', f'../{to}', title)
    title, to = target(MAIN, '')
    forward(f'{D}/basedcamp', to, title)
    forward(f'{D}/technopuritanism', f'../basedcamp/{to}', title)
    print('old addresses that forward:', len(MOVED) + 2)
