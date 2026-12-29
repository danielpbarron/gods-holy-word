# What the articles of the timeline share (Daniel 2026-12-26: "the timeline from creation to eternity ... several articles breaking it into
# pieces one of which is the end article"): the main page and the four parts before the end. The end, end_times.py, was written first and
# set the format: the strip on top (timeline.py), numbered sections, "How long" under each heading, Darwin quoted from the mirror
# (darwin_quote.py), and in the last section every passage of Scripture on each part (passages.py, timeline_passages/).
# An article starts with "from timeline_article import *", writes itself with Q, P, H and SUB, and closes with finish(...).
import ast, os, re
from html import escape
from bcx import *
import common, bclib, timeline, passages
from fslib import sq
from darwin_quote import D, DI, cite, NAMES
from timeline import P as Period, M as Mark, B as Bracket, F as Fold, G as Stretch

P = common.P   # a paragraph (timeline.py's P is Period here)
PARTS = [('creation-to-babel', 'From Creation To Babel'), ('abram-to-joshua', 'From Abram To Joshua'), ('judges-to-christ', 'From The Judges To Christ'),
         ('christ-until-now', 'From Christ Until Now'), ('end-times', 'The Timeline Of The End')]
MAIN = 'timeline'

# A link to one of Darwin's articles has the short name it has on the Articles list (Daniel), not the long title of its page.
_index = open(f'{common.ROOT}/../tools/articles_index.py', encoding='utf-8').read()
NAMES.update({k.removesuffix('.html'): v for k, v in ast.literal_eval(re.search(r'^LIST_TITLE = (\{.*?\})', _index, re.M).group(1)).items()})


def exists(slug): return os.path.exists(f'{common.ROOT}/claude/{slug}/index.html')
def part(slug, text, at=''):
    """A link to another article of the timeline, or to its section `at`; only the words as long as that article is not there yet."""
    return f'<a href="../{slug}/{"#" + at if at else ""}">{text}</a>' if exists(slug) else text


def how(color, text, key=''):
    """Under a period's heading: its color in the strip, or its colors ('green violet'), or '' for an event, which is a line there;
    how long it is; and the way to its passages. A color with a - after it is a hollow square."""
    mark = ''.join(f'<span class="sw tl-{c.rstrip("-")}{" ho" if c[-1] == "-" else ""}"></span>' for c in color.split()) or '<span class="sw ln"></span>'
    Q(f'<p class="how">{mark}<b>How long:</b> {text}' + (f' <a href="#{place(key)}">The passages on it</a>.' if key else '') + '</p>')


def answer(words):
    """What Darwin answered to a question asked for this article, word for word. It stands in none of his articles, so there is nothing to link."""
    Q(f'<blockquote class="df"><p>{words} (Darwin Fish, answering a question for this article)</p></blockquote>')


def full(slug):
    """On the main page: the way from a part to its article."""
    title = dict(PARTS)[slug]
    Q(f'<p class="full"><a class="btn" href="../{slug}/" aria-label="Read the full article, {title}">Read the full article</a></p>' if exists(slug) else
      f'<p class="full">The full article on this part, {title}, is still being written.</p>')


def place(heading): return 'passages-' + re.sub(r'[^a-z0-9]+', '-', heading.lower()).strip('-')


def table(cls, head, rows):
    """A table. Under "Where" stand references, which become links as in the lists; in the first column a number stays on the line of its word ("day 15", "2. Frogs")."""
    first = lambda x: re.sub(r'\b([Dd]ay|[Mm]onth|[Yy]ear|About) (?=\d)|^(\d+\.) ', lambda m: (m[1] or m[2]) + '&nbsp;', x)
    where = lambda x: passages.html(x.replace('Psalm ', 'Psalms ')) if head and head[-1] == 'Where' and x and '<' not in x else x
    rows = [(first(row[0]), *row[1:-1], where(row[-1])) for row in rows]
    h = '<tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>' if head else ''
    Q(f'<table class="{cls}">{h}' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in row) + '</tr>' for row in rows) + '</table>')


def lives(rows, start, end, line, color, marked, label):
    """Lifetimes beside each other: name, born, died, years, and a bar on a scale from the year `start` to `end`, with a line at the year `line`.
    rows: [(name, born, died, years), ...]; a year can be a pair (number, what to print)."""
    num = lambda y: y[0] if isinstance(y, tuple) else y
    say = lambda y: y[1] if isinstance(y, tuple) else f'{y}'
    pct = lambda y: f'{(y - start) / (end - start) * 100:.2f}%'
    body = ''.join(f'<tr><td>{name}</td><td>{say(b)}</td><td>{say(d)}</td><td>{years}</td><td class="life" aria-hidden="true"><i style="left:{pct(num(b))};width:{(num(d) - num(b)) / (end - start) * 100:.2f}%"></i></td></tr>'
                   for name, b, d, years in rows)
    side = ' class="r"' if (line - start) / (end - start) < .4 else ''   # the line's name stands on the side that has more room
    Q(f'<table class="lives tl-{color}" aria-label="{escape(label)}" style="--line:{pct(line)}"><tr><th>Name</th><th>Born</th><th>Died</th><th>Lived</th><th class="life" aria-hidden="true"><span{side}>{marked}</span></th></tr>{body}</table>')


def lists(name, darwin):
    """The passages of timeline_passages/<name>.txt, part by part. darwin: {part: [cite(...), ...]}, what of Darwin's to read on it."""
    for heading, rows in passages.load(name):
        Q(f'<h3 id="{place(heading)}" class="sub">{heading}</h3>')
        Q('<ul class="places">' + ''.join(f'<li><b>{what}</b> {passages.html(spec)}</li>' for what, spec in rows) + '</ul>')
        if darwin.get(heading): P('Darwin Fish on this: ' + '; '.join(darwin[heading]) + '.')
    assert set(darwin) <= {h for h, _ in passages.load(name)}, darwin.keys()


STYLE = '''<style>
.art h1.book,.art p.sub,.art .body .sec,.how{text-wrap:balance}
.how,.full,.places{-webkit-hyphens:manual;hyphens:manual}
.how{font-family:var(--ui);color:var(--mute);text-align:center;margin-top:-6px}.how a:last-child{white-space:nowrap}
.sw{display:inline-block;width:12px;height:12px;margin-right:8px;background:var(--c)}.sw:has(+.sw){margin-right:3px}.sw.ho{background:none;border:1.5px solid var(--c)}.sw.ln{width:2px;height:16px;background:var(--ink);vertical-align:-3px}
.full{text-align:center;font-family:var(--ui)}.art .body p.full{margin:20px 0 0}.full .btn{color:var(--ink)}
.art .body ul:not(.places) li+li{margin-top:8px}
.places{padding-left:20px}.places li{margin:0 0 9px;font-size:16px;line-height:1.5;text-align:left}.places a{white-space:nowrap}
.art .body table.when,.art .body table.lives{display:table;width:100%;font-size:16px;line-height:1.4;margin:16px 0}
.art .body table.when td:first-child{font-weight:600}
@media(min-width:700px){.art .body table.when:not(.wide) td:last-child{white-space:nowrap}.art .body table.wide td:last-child a{white-space:nowrap}}
@media(max-width:359px){.art .body table.when{font-size:14px}.art .body table.when th,.art .body table.when td{padding:5px}}
.art .body table.lives th,.art .body table.lives td{padding:5px 8px 5px 0;border:0;text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.art .body table.lives th{font-weight:600;color:var(--mute);vertical-align:bottom}
.art .body table.lives th:first-child,.art .body table.lives td:first-child{text-align:left}
.art .body table.lives .life{position:relative;width:55%;padding:0}
.lives td.life::after{content:"";position:absolute;left:var(--line);top:0;bottom:0;border-left:2px solid var(--ink)}
.lives i{position:absolute;top:50%;height:10px;margin-top:-5px;border-radius:2px;background:var(--c)}
.lives th.life span{position:absolute;bottom:5px;right:calc(100% - var(--line) + 5px)}.lives th.life span.r{right:auto;left:calc(var(--line) + 5px)}
@media(max-width:699px){.art .body table.lives{font-size:15px}.art .body table.lives .life{width:38%}.art .body table.lives th,.art .body table.lives td{padding-right:6px}}
</style>'''


def finish(slug, title, sub, updated, style=''):
    common.write(slug, title, f"by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish · {updated}", title,
                 "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; "
                 'a footnote is kept only where it bears on the point.', sub=sub, head=timeline.HEAD + '\n' + STYLE.replace('</style>', style + '</style>'))
    p = f'{common.ROOT}/claude/{slug}/index.html'
    s = open(p, encoding='utf-8').read()
    for _ in range(2): s = common.whole_range(bclib.linkify(s))   # twice, for a chapter that comes after a comma: "Daniel 8:5-8, 20-22; 11:3-4"
    import addresses
    open(p, 'w', encoding='utf-8').write(addresses.fix(s))
