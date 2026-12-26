# The block timeline of the timeline articles (Daniel 2026-12-26, after the look of a picture he sent): a strip of small
# colored squares standing on a thin line, one color for each period, the names under it and upright lines for single events.
# The names and events are ordinary text and links; only the squares are a drawing. Its styles are docs/timeline.css, which an
# article gets with common.write(..., head=timeline.HEAD).
#
#   strip([P(...), M(...), ...], label, caption)
#        one stretch of time. On a phone it stands up: squares down the left, the names beside them, events as level lines.
#   whole([G(name, href, [P(...), M(...), ...]), ...], label, caption)
#        several stretches in one line. On a phone they stand under each other as rows, as many beside each other as fit.
#   small(groups, [('Eternity', 'Eternity'), ('The flood', 'Flood'), ...], label, caption)
#        the same stretches put together and shrunk until they fit across the page, on a phone too, for the start of an article
#        (Daniel 2026-12-26: "the whole timeline diagram put together and shrunk to fit across the page").
#
# P is a period, M an event at the place where it stands in the list, B a bracket over the squares that follow it.
# Filled squares are a time whose length Scripture gives, hollow ones (kind='hollow') a time whose length it doesn't.
import copy, re
from html import escape

HEAD = '<link href="../../timeline.css" rel="stylesheet"/>'
COLORS = ('green', 'violet', 'navy', 'orange', 'aqua', 'yellow', 'magenta', 'blue', 'red', 'gray')
S, GAP, LINE = 100, 9, 18   # a square with its gap, the gap, and the line the squares stand on, in the drawing's own units
TAIL, FAR = 3, 25           # columns past the end of a strip, for a period that goes on, and past the end of the last row of whole(), which may be a short one


class P:
    """A period: its name, how many columns wide, its color, a second line under the name, and what it links to.
    tops: how high each column is, as digits that repeat ('34' is 3, 4, 3, 4 ...; '4' makes them level).
    kind: 'solid', 'hollow' (Scripture doesn't give the length) or 'flood' (light water below, dark above).
    start: the time before it fades out to the left. on: it goes on past the edge. gap: a break in the middle of the period.
    ever: it has no beginning, so it comes from past the left edge (Daniel 2026-12-26: "before creation is also eternity").
    lane: how many lines lower the name stands, where the period is too narrow for its name. right: the name ends where the
    period does. Without a name only the squares are shown, for a period named by an event or by the period before it."""
    def __init__(self, name, cols, color, sub='', href='', tops='34', kind='solid', start=False, on=False, gap=False, lane=0, right=False, ever=False):
        assert color in COLORS, color
        self.name, self.cols, self.color, self.sub, self.href = name, cols, color, sub, href
        self.kind, self.start, self.on, self.gap, self.lane, self.right, self.ever = kind, start, on, gap, lane, right, ever
        self.tops = [int(tops[i % len(tops)]) for i in range(cols)]
        if gap: self.tops[cols // 2] = 0


class M:
    """An event: an upright line with its words at the top. off: columns to the right of where it stands in the list.
    lane: 0 is the tallest line, and each lane more starts one line of text lower. left: the words stand left of the line.
    line=False: only the words, over a time and not at a point in it."""
    def __init__(self, text, sub='', href='', off=0, lane=0, left=False, line=True):
        self.text, self.sub, self.href, self.off, self.lane, self.left, self.line = text, sub, href, off, lane, left, line


class B:
    """A bracket over so many of the columns that follow, with words over it. right: the words end where the bracket does.
    open: 'right' or 'left' for the two halves of a bracket that reaches from one stretch into the next."""
    def __init__(self, text, cols, off=0, lane=0, open='', right=False):
        self.text, self.cols, self.off, self.lane, self.open, self.right = text, cols, off, lane, open, right


class G:
    """One stretch of the whole line: its name, what it links to, and its periods and events."""
    def __init__(self, name, href, items):
        self.name, self.href, self.items = name, href, items


def _periods(items): return [p for p in items if isinstance(p, P)]
def _cols(items): return sum(p.cols for p in _periods(items))
def _rows(items): return max(max(p.tops) for p in _periods(items))


def _squares(cells, rows, stand, hollow):
    """Squares as one path. Lying: columns go right and grow up. Standing: they go down and grow to the right."""
    inset, side = (10, S - 20) if hollow else (GAP // 2, S - GAP)
    at = (lambda i, j: (LINE + j * S, i * S)) if stand else (lambda i, j: (i * S, (rows - 1 - j) * S))
    return ''.join(f'M{x + inset} {y + inset}h{side}v{side}h-{side}z' for x, y in (at(i, j) for i, j in cells))


def _line(a, b, rows, stand):
    """The line under the squares, from one column to another."""
    a, b = round(a * S), round(b * S)
    return f'M{LINE // 2} {a}V{b}' if stand else f'M{a} {rows * S + LINE // 2}H{b}'


def _period(p, x, rows, stand, tail):
    """A period's squares and the line under them, from column x."""
    cols = list(enumerate(p.tops)) + [(p.cols + i, p.tops[i % p.cols]) for i in range(tail if p.on else 0)]
    out = []
    def draw(cols):
        cells = [(x + i, j) for i, h in cols for j in range(h)]
        if p.kind == 'flood':
            deep = [c for c in cells if c[1] > 2 or (c[1] == 2 and (c[0] - x) % 3 != 1)]
            parts = [('a', [c for c in cells if c[1] < 2]), ('b', [c for c in cells if c[1] == 2 and c not in deep]), ('d', deep)]
        else:
            parts = [('a', [c for c in cells if c[1] == 0]), ('b', [c for c in cells if c[1] > 0])]
        return ''.join(f'<path class="{k}" d="{_squares(cs, rows, stand, p.kind == "hollow")}"/>' for k, cs in parts if cs)
    if p.start or p.ever:
        back = tail if p.ever else 0
        for i, h in [(i, p.tops[i % p.cols]) for i in range(-back, 0)] + cols:
            out.append(f'<g opacity="{(back + i + 1) / (back + p.cols + 1):.2f}"><path class="g" d="{_line(x + i, x + i + 1, rows, stand)}"/>{draw([(i, h)])}</g>')
    elif p.gap:
        m = x + p.cols // 2; y = rows * S
        out.append(f'<path class="g" d="{_line(x, m + .3, rows, stand)}{_line(m + .7, x + len(cols), rows, stand)}"/>')
        out.append(f'<path class="g s" d="M0 {m * S + 40}l70 -20M0 {m * S + 80}l70 -20"/>' if stand else
                   f'<path class="g s" d="M{m * S + 20} {y + LINE}l20 -70M{m * S + 60} {y + LINE}l20 -70"/>')
        out.append(draw(cols))
    else:
        out.append(f'<path class="g" d="{_line(x, x + len(cols), rows, stand)}"/>' + draw(cols))
    cls = f'tl-{p.color}' + (' tl-hollow' if p.kind == 'hollow' else '') + (' tl-flood' if p.kind == 'flood' else '')
    g = f'<g class="{cls}">{"".join(out)}</g>'
    return f'<a href="{p.href}" tabindex="-1">{g}</a>' if p.href else g


def _drawing(items, rows, stand, tail):
    out = []; x = 0
    for p in _periods(items): out.append(_period(p, x, rows, stand, tail)); x += p.cols
    size = f'{rows * S + LINE} {x * S}' if stand else f'{x * S} {rows * S + LINE}'
    return f'<svg class="{"stand" if stand else "lie"}" viewBox="0 0 {size}" aria-hidden="true" focusable="false">{"".join(out)}</svg>'


def _words(text, href, sub=''):
    sub = re.sub(r'^year (?=\d)', '<span class="tl-y">year </span>', sub)   # a narrow phone leaves the word out
    return (f'<a href="{href}">{text}</a>' if href else f'<span>{text}</span>') + (f' <small>{sub}</small>' if sub else '')


def _row(items, rows, stand, tail=0):
    """A stretch's drawing, then its names, events and brackets in the order of time."""
    n = _cols(items); out = []; lines = []; x = 0
    for it in items:
        if isinstance(it, P): x += it.cols
        elif isinstance(it, M): lines.append((x + it.off, it.lane))
    pct = lambda v: f'{v / n * 100:.3f}'.rstrip('0').rstrip('.') + '%'
    def put(cls, at, width, it, words):
        w = pct(width)
        if getattr(it, 'right', False): cls += ' right'
        elif isinstance(it, P) and at + width == n: w = f'calc({w} + 16px)'   # the last name may use the box's margin
        out.append(f'<div class="{cls}" style="--x:{pct(at)};--w:{w};--l:{it.lane}">{words}</div>')
    x = 0
    for it in items:
        if isinstance(it, P):
            if it.name: put('tl-n', x, it.cols, it, _words(it.name, it.href, it.sub))
            x += it.cols
        elif isinstance(it, M):
            at = x + it.off
            near = [a for a, lane in lines if lane <= it.lane]   # the words reach to the next line that is as high as they are
            room = at - max([a for a in near if a < at] + [0]) if it.left else min([a for a in near if a > at] + [n]) - at
            put('tl-m' + (' left' if it.left else '') + ('' if it.line else ' bare'), at, room or n, it, _words(it.text, it.href, it.sub))
        else:
            put('tl-b' + (f' open-{it.open}' if it.open else ''), x + it.off, it.cols, it, f'<span>{it.text}</span>')
    drawing = _drawing(items, rows, False, tail) + (_drawing(items, rows, True, tail) if stand else '')
    return f'<div class="tl-row">{drawing}{"".join(out)}</div>'


def _figure(cls, look, label, style, inner, caption):
    look = f' {look}' if look else ''
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return f'<figure class="tl {cls}{look}" aria-label="{escape(label)}" style="{style}"><div class="tl-box">{inner}</div>{cap}</figure>'


def strip(items, label, caption='', sky=3, low=2, look=''):
    """One stretch of time. sky: how many lines of text its events need over the squares; low: how many the names need under them.
    The words wrap, so look at the page 700 and 360 pixels wide. Standing, a column is 12 pixels: a period needs about 5 columns
    for its name and an event's one line of words, 6 for an event with two."""
    rows = _rows(items)
    over = ';--over:1' if isinstance(items[0], M) else ''   # standing, the words of an event stand over its line: room for them at the very top
    return _figure('one', look, label, f'--cols:{_cols(items)};--rows:{rows};--sky:{sky};--low:{low}{over}', _row(items, rows, True, TAIL), caption)


def whole(groups, label, caption='', look=''):
    """Several stretches in one line. Its words don't wrap: give those that would run into each other different lanes."""
    lines = lambda it: it.lane + 1 + bool(it.sub)
    sky = max(lines(i) for g in groups for i in g.items if isinstance(i, M))
    low = [max([lines(i) for i in _periods(g.items) if i.name] + [1]) for g in groups]
    rows = max(_rows(g.items) for g in groups); out = []
    for g, own in zip(groups, low):
        row = _row(g.items, rows, False, FAR if g is groups[-1] else TAIL if g is groups[0] else 0)   # only the two ends go past the edge
        out.append(f'<div class="tl-g" style="--n:{_cols(g.items)};--own:{own}"><div class="tl-h">{_words(g.name, g.href)}</div>{row}</div>')
    cols = [_cols(g.items) for g in groups]
    return _figure('all', look, label, f'--cols:{sum(cols)};--most:{max(cols)};--rows:{rows};--sky:{sky};--low:{max(low)}',
                   f'<div class="tl-line">{"".join(out)}</div>', caption)


def small(groups, names, label, caption=''):
    """The stretches of whole() in one line that is as wide as the page, on a phone too. There a column is only 4 pixels wide, so the names stay away
    but for a few over the line: the periods' above, the events' under them. names: [(a period or an event of the groups, what to call it here), ...]
    in the order of time, few enough to stand beside each other on a phone."""
    items = []; left = list(names); n = sum(_cols(g.items) for g in groups); x = 0
    low = any(isinstance(it, P) and it.name == names[0][0] for g in groups for it in g.items)   # is there a line of periods' names?
    for it in (i for g in groups for i in g.items):
        if isinstance(it, B): continue
        name = it.name if isinstance(it, P) else it.text
        say = left.pop(0)[1] if left and left[0][0] == name else ''
        late = x > n * .8   # near the end the words stand before their line
        if isinstance(it, P):
            it = copy.copy(it); it.name = ''
            if say: items.append(M(say, href=it.href, left=late, off=it.cols if late else 0, line=False))
            x += it.cols; items.append(it)
        elif say: items.append(M(say, href=it.href, left=late, lane=int(low)))
    assert not left, left
    return _figure('small', '', label, f'--cols:{n};--rows:{_rows(items)};--sky:{1 + low};--low:0', _row(items, _rows(items), False, TAIL), caption)


if __name__ == '__main__':
    # python3 timeline.py page.html: a page with an example of each kind, to look at (put it in docs/, and don't commit it)
    import sys
    end = strip([
        B('We are somewhere in here', 15),
        P('Before The Seven Years', 8, 'blue', 'length not given', '#a', tops='34343443', kind='hollow', start=True),
        P('First 3½ Years', 7, 'orange', '42 months', '#b', tops='3434343'),
        M('Man of sin revealed, the Lord comes for His own', href='#c'),
        P('Last 3½ Years', 7, 'red', '42 months', '#d', tops='5454545'),
        M('The battle', href='#e'),
        P('The Cleanup', 5, 'gray', 'length not given', '#f', tops='32323', kind='hollow'),
        P('The Thousand Years', 13, 'yellow', '1000 years', '#g', tops='32', gap=True),
        P('A Little Time', 6, 'gray', 'length not given', '#h', tops='43', kind='hollow'),
        M('Final battle, the burning, the great white throne', href='#i'),
        P('Eternity', 8, 'aqua', 'no end', '#j', tops='45', on=True)],
        'The timeline of the end', "Filled squares are a time whose length Scripture gives, hollow squares a time it doesn't. "
        'Nothing is to scale, and the height of the columns means nothing.', sky=4, low=4)
    two = whole([
        G('Creation to Babel', '#1', [
            M('In the beginning', lane=1), P('', 1, 'green', tops='3'), P('Before the flood', 16, 'violet'),
            M('The flood', 'year 1656'), P('', 1, 'navy', tops='6', kind='flood'), P('Babel', 4, 'orange')]),
        G('Abram to Joshua', '#2', [
            P('Abram', 3, 'aqua', tops='233'), P('Egypt', 4, 'yellow', tops='3445'),
            M('The law', 'year 2798', lane=1), P('', 1, 'magenta', tops='4')])],
        'Two stretches of the whole timeline', 'One column is about a hundred years.')
    fonts = 'https://fonts.googleapis.com/css2?family=Source+Sans+3:ital,wght@0,400;0,600;1,400&amp;display=swap'
    links = ''.join(f'<link href="{u}" rel="stylesheet"/>' for u in (fonts, 'style.css', 'atc/article.css', 'timeline.css'))
    open(sys.argv[1], 'w', encoding='utf-8').write(
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><meta content="width=device-width, initial-scale=1" name="viewport"/>'
        f'<title>Timeline example</title>{links}</head><body><main><div class="read art"><div class="body">{end}{two}</div></div></main></body></html>')
