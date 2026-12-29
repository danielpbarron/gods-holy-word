# The block timeline of the timeline articles (Daniel 2026-12-26, after the look of a picture he sent): a strip of small
# colored squares standing on a thin line, one color for each period, the names under it and upright lines for single events.
# The names and events are ordinary text and links; only the squares are a drawing. Its styles are docs/timeline.css, which an
# article gets with common.write(..., head=timeline.HEAD).
#
#   strip([P(...), M(...), F(), P(...), ...], label, caption)
#        one stretch of time. On a phone it goes on in rows, like lines of writing, each from left to right (Daniel 2026-12-26: "the
#        timeline diagrams should all go from left to right").
#   whole([G(name, href, [P(...), M(...), ...]), ...], label, caption)
#        several stretches in one line. On a phone they stand under each other as rows, as many beside each other as fit.
#   small(groups, [('Eternity', 'Eternity'), ('The flood', 'Flood'), ...], label, caption)
#        the same stretches put together and shrunk until they fit across the page, on a phone too, for the start of an article
#        (Daniel 2026-12-26: "the whole timeline diagram put together and shrunk to fit across the page").
#
# P is a period, M an event at the place where it stands in the list, B a bracket over the squares that follow it, F the end of a phone's row.
# Filled squares are a time whose length Scripture gives, hollow ones (kind='hollow') a time whose length it doesn't.
import copy, re
from html import escape

HEAD = '<link href="../../timeline.css" rel="stylesheet"/>'
COLORS = ('green', 'violet', 'navy', 'orange', 'aqua', 'yellow', 'magenta', 'blue', 'red', 'gray')
S, GAP, LINE = 100, 9, 18   # a square with its gap, the gap, and the line the squares stand on, in the drawing's own units
TAIL = 3                    # columns in which an eternity fades away past its own
ROW = 30                    # columns in a row of strip() on a phone, at the most: a phone 390 pixels wide has 10 for each then


class P:
    """A period: its name, how many columns wide, its color, a second line under the name, and what it links to.
    tops: how high each column is, as digits that repeat ('34' is 3, 4, 3, 4 ...; '4' makes them level).
    kind: 'solid', 'hollow' (Scripture doesn't give the length) or 'flood' (light water below, dark above).
    start: the time before it fades out to the left. gap: a break in the middle of the period.
    ever: it has no beginning, so it fades in from past the left edge (Daniel 2026-12-26: "before creation is also eternity").
    on: it has no end, so it fades out the same way (Daniel 2026-12-26: "the eternity after the millennium can fade out like the other eternity fades in").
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


class F:
    """The end of a row of strip() on a phone; on a wide screen nothing is seen of it. A period too long for its row is given in two halves with
    the same name and an F() between them: a wide screen shows the name once, and a phone under both halves."""


class G:
    """One stretch of the whole line: its name, what it links to, and its periods and events."""
    def __init__(self, name, href, items):
        self.name, self.href, self.items = name, href, items


def _periods(items): return [p for p in items if isinstance(p, P)]
def _cols(items): return sum(p.cols for p in _periods(items))
def _rows(items): return max(max(p.tops) for p in _periods(items))


def _squares(cells, rows, hollow):
    """Squares as one path: columns go right and grow up."""
    inset, side = (10, S - 20) if hollow else (GAP // 2, S - GAP)
    return ''.join(f'M{i * S + inset} {(rows - 1 - j) * S + inset}h{side}v{side}h-{side}z' for i, j in cells)


def _line(a, b, rows):
    """The line under the squares, from one column to another."""
    return f'M{round(a * S)} {rows * S + LINE // 2}H{round(b * S)}'


def _period(p, x, rows):
    """A period's squares and the line under them, from column x."""
    before, after = TAIL * p.ever, TAIL * p.on
    cols = [(i, p.tops[i % p.cols]) for i in range(-before, p.cols + after)]
    out = []
    def draw(cols):
        cells = [(x + i, j) for i, h in cols for j in range(h)]
        if p.kind == 'flood':
            deep = [c for c in cells if c[1] > 2 or (c[1] == 2 and (c[0] - x) % 3 != 1)]
            parts = [('a', [c for c in cells if c[1] < 2]), ('b', [c for c in cells if c[1] == 2 and c not in deep]), ('d', deep)]
        else:
            parts = [('a', [c for c in cells if c[1] == 0]), ('b', [c for c in cells if c[1] > 0])]
        return ''.join(f'<path class="{k}" d="{_squares(cs, rows, p.kind == "hollow")}"/>' for k, cs in parts if cs)
    if p.start or p.ever or p.on:
        for k, (i, h) in enumerate(cols):
            fade = (len(cols) - k if p.on else k + 1) / (len(cols) + 1)
            out.append(f'<g opacity="{fade:.2f}"><path class="g" d="{_line(x + i, x + i + 1, rows)}"/>{draw([(i, h)])}</g>')
    elif p.gap:
        m = x + p.cols // 2; y = rows * S
        out.append(f'<path class="g" d="{_line(x, m + .3, rows)}{_line(m + .7, x + p.cols, rows)}"/>')
        out.append(f'<path class="g s" d="M{m * S + 20} {y + LINE}l20 -70M{m * S + 60} {y + LINE}l20 -70"/>')
        out.append(draw(cols))
    else:
        out.append(f'<path class="g" d="{_line(x, x + p.cols, rows)}"/>' + draw(cols))
    cls = f'tl-{p.color}' + (' tl-hollow' if p.kind == 'hollow' else '') + (' tl-flood' if p.kind == 'flood' else '')
    g = f'<g class="{cls}">{"".join(out)}</g>'
    return f'<a href="{p.href}" tabindex="-1">{g}</a>' if p.href else g


def _drawing(items, rows, more=''):
    """more: the line runs on to the edge of the box, on the 'left', the 'right' or both, where a phone breaks it into rows."""
    out = []; x = 0
    for p in _periods(items): out.append(_period(p, x, rows)); x += p.cols
    if more: out.append(f'<g class="more"><path class="g" d="{_line(-ROW, 0, rows) if "left" in more else ""}{_line(x, x + 2 * ROW, rows) if "right" in more else ""}"/></g>')
    return f'<svg viewBox="0 0 {x * S} {rows * S + LINE}" aria-hidden="true" focusable="false">{"".join(out)}</svg>'


def _words(text, href, sub=''):
    sub = re.sub(r'^year (?=\d)', '<span class="tl-y">year </span>', sub)   # a narrow phone leaves the word out
    return (f'<a href="{href}">{text}</a>' if href else f'<span>{text}</span>') + (f' <small>{sub}</small>' if sub else '')


def _at(items):
    """Every item with the column it stands at."""
    x = 0
    for it in items:
        if isinstance(it, F): continue
        yield it, x + getattr(it, 'off', 0)
        if isinstance(it, P): x += it.cols


def _room(it, at, items):
    """How many columns the words of an item have. An event's reach to the next line that is as high as they are."""
    if not isinstance(it, M): return it.cols
    n = _cols(items); near = [x for o, x in _at(items) if isinstance(o, M) and o.lane <= it.lane]
    return (at - max([x for x in near if x < at] + [0]) if it.left else min([x for x in near if x > at] + [n]) - at) or n


def _pct(cols, of): return f'{cols / of * 100:.3f}'.rstrip('0').rstrip('.') + '%'


def _item(it, style, cls=''):
    """The words of a period, an event or a bracket."""
    if isinstance(it, P): kind, words = 'tl-n', _words(it.name, it.href, it.sub)
    elif isinstance(it, M): kind, words = 'tl-m' + (' left' if it.left else '') + ('' if it.line else ' bare'), _words(it.text, it.href, it.sub)
    else: kind, words = 'tl-b' + (f' open-{it.open}' if it.open else ''), f'<span>{it.text}</span>'
    return f'<div class="{kind}{" right" if getattr(it, "right", False) else ""}{cls}" style="{style}">{words}</div>'


def _row(items, rows):
    """A stretch's drawing, then its names, events and brackets in the order of time."""
    n = _cols(items); out = []
    for it, at in _at(items):
        if isinstance(it, P) and not it.name: continue
        w = _pct(_room(it, at, items), n)
        if isinstance(it, P) and at + it.cols == n and not it.right: w = f'calc({w} + 16px)'   # the last name may use the box's margin
        out.append(_item(it, f'--x:{_pct(at, n)};--w:{w};--l:{it.lane}'))
    return f'<div class="tl-row">{_drawing(items, rows)}{"".join(out)}</div>'


def _figure(cls, look, label, style, inner, caption):
    look = f' {look}' if look else ''
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return f'<figure class="tl {cls}{look}" aria-label="{escape(label)}" style="{style}"><div class="tl-box">{inner}</div>{cap}</figure>'


def strip(items, label, caption='', look=''):
    """One stretch of time. Its words wrap and take the height they need. A period needs about 5 columns for its name, and an event as many to the
    next line, or its words a lane of their own. Look at the page 1280, 700, 390 and 320 pixels wide."""
    line = [it for it in items if not isinstance(it, F)]; pieces = [[]]
    for it in items:
        if isinstance(it, F): pieces.append([])
        else: pieces[-1].append(it)
    all_, rows, most = _cols(line), _rows(line), max(map(_cols, pieces))
    assert most <= ROW, f'{most} columns are too many for a phone\'s row: put an F() between them ({label})'
    lanes = lambda items: 'var(--t) ' * max([it.lane for it in items if not isinstance(it, P)] + [0]) + 'auto [sq] auto [names] auto'
    out = []; start = 0
    for k, piece in enumerate(pieces):
        n = _cols(piece); words = []
        half = k and _periods(piece)[0].name == _periods(pieces[k - 1])[-1].name
        for i, (it, at) in enumerate(_at(piece)):
            if isinstance(it, P) and not it.name: continue
            here, there = _room(it, at, piece), _room(it, start + at, line)   # in its row on a phone, and in the whole line
            cls = ' end' * (at + here == n and not getattr(it, 'left', False)) + ' last' * (isinstance(it, P) and start + at + here == all_)
            if half and it is _periods(piece)[0]: cls += ' again'
            row = 'names' if isinstance(it, P) else f'{it.lane + 1}/sq'
            words.append(_item(it, f'--x:{_pct(start + at, all_)};--w:{_pct(there, all_)};--p:{_pct(at, n)};--q:{_pct(here, n)};--l:{it.lane};grid-row:{row}', cls))
        more = ' '.join(['left'] * (k > 0) + ['right'] * (piece is not pieces[-1]))
        out.append(f'<div class="tl-g" style="--n:{n};--s:{_pct(start, all_)};--v:{_pct(n, all_)};--own:{lanes(piece)}">'
                   f'{_drawing(piece, rows, more)}{"".join(words)}</div>')
        start += n
    return _figure('one', look, label, f'--cols:{all_};--most:{most};--rows:{rows};--all:{lanes(line)}', f'<div class="tl-line">{"".join(out)}</div>', caption)


def whole(groups, label, caption='', look=''):
    """Several stretches in one line. Its words don't wrap: give those that would run into each other different lanes."""
    lines = lambda it: it.lane + 1 + bool(it.sub)
    sky = max(lines(i) for g in groups for i in g.items if isinstance(i, M))
    low = [max([lines(i) for i in _periods(g.items) if i.name] + [1]) for g in groups]
    rows = max(_rows(g.items) for g in groups); out = []
    for g, own in zip(groups, low):
        row = _row(g.items, rows)
        out.append(f'<div class="tl-g" style="--n:{_cols(g.items)};--own:{own}"><div class="tl-h">{_words(g.name, g.href)}</div>{row}</div>')
    cols = [_cols(g.items) for g in groups]
    return _figure('all', look, label, f'--cols:{sum(cols)};--most:{max(cols)};--rows:{rows};--sky:{sky};--low:{max(low)}',
                   f'<div class="tl-line">{"".join(out)}</div>', caption)


def small(groups, names, label, caption=''):
    """The stretches of whole() in one line that is as wide as the page, on a phone too. There a column is only 4 pixels wide, so the names stay away
    but for a few over the line: the periods' above, the events' under them. names: [(a period or an event of the groups, what to call it here), ...]
    in the order of time, few enough to stand beside each other on a phone."""
    items = []; left = list(names); n = sum(_cols(g.items) for g in groups); x = 0
    low = any(isinstance(it, P) and it.name and it.name in dict(names) for g in groups for it in g.items)   # is there a line of periods' names?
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
    return _figure('small', '', label, f'--cols:{n};--rows:{_rows(items)};--sky:{1 + low};--low:0', _row(items, _rows(items)), caption)


if __name__ == '__main__':
    # python3 timeline.py page.html: a page with an example of each kind, to look at (put it in docs/, and don't commit it)
    import sys
    end = strip([
        B('We are somewhere in here', 15),
        P('Before The Seven Years', 8, 'blue', 'length not given', '#a', tops='34343443', kind='hollow', start=True),
        M('The seven years begin', lane=2),   # its line starts under the bracket's words, which are wider than the first period
        P('First 3½ Years', 7, 'orange', '42 months', '#b', tops='3434343'),
        M('Man of sin revealed, the Lord comes for His own', href='#c'),
        P('Last 3½ Years', 7, 'red', '42 months', '#d', tops='5454545'),
        M('The battle', href='#e'),
        P('The Cleanup', 5, 'gray', 'length not given', '#f', tops='32323', kind='hollow'),
        F(),
        P('The Thousand Years', 13, 'yellow', '1000 years', '#g', tops='32', gap=True),
        P('A Little Time', 6, 'gray', 'length not given', '#h', tops='43', kind='hollow'),
        M('Final battle, the burning, the great white throne', href='#i'),
        P('Eternity', 8, 'aqua', 'no end', '#j', tops='45', on=True)],
        'The timeline of the end', "Filled squares are a time whose length Scripture gives, hollow squares a time it doesn't. "
        'Nothing is to scale, and the height of the columns means nothing.')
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
