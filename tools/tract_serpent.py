"""The drawings of the tract design "The bronze serpent" (tools/tracts.py, and its QR code in tools/tract_codes.py), woven like a tent rug of the desert: every
picture is laid out thread by thread on a grid. The snakes Yehvah sent among the people (Numbers 21:6), the people coming to Moses (21:7), the serpent of bronze on
the pole (21:8-9; John 3:14), and those who looked and lived. The pole is a plain pole. Our own drawings."""
from tract_kit import *
RED, DARK, IVORY, GOLD, BLUE, GREEN, BROWN, ORANGE, BRONZE = '#9c2420', '#231312', '#f1e2c0', '#dd9f35', '#1f4a66', '#5c6f3a', '#6b3a22', '#cf5f28', '#e8a33a'
KEY = {'r': RED, 'k': DARK, 'w': IVORY, 'g': GOLD, 'b': BLUE, 'v': GREEN, 'n': BROWN, 'o': ORANGE, 'z': BRONZE, 's': '#b9793f', 'y': '#f7cf73'}
class Loom:
    """A cloth of w by h knots, each u wide."""
    def __init__(s, x0, x1, y0, y1, u, ground='r'): s.x0, s.y0, s.u, s.w, s.h = x0, y0, u, int((x1 - x0) / u), int((y1 - y0) / u + .999); s.g = [[ground] * s.w for _ in range(s.h)]
    def at(s, x, y): return round((x - s.x0) / s.u), round((y - s.y0) / s.u)
    def put(s, i, j, c):
        if 0 <= i < s.w and 0 <= j < s.h and c not in ('.', ' '): s.g[j][i] = c
    def box(s, i, j, w, h, c): [s.put(a, b, c) for a in range(i, i + w) for b in range(j, j + h)]
    def rhomb(s, i, j, r, cs, k=1):
        """Diamonds one in the other; k: how many threads across to one down."""
        for n, c in enumerate(cs):
            q = r - n * max(1, r // len(cs)); [s.put(i + a, j + b, c) for b in range(-q, q + 1) for a in range(-(q - abs(b)) * k, (q - abs(b)) * k + 1)] if q >= 0 else None
    def figure(s, i, j, rows, flip=False, swap=None):
        """A small woven figure, its middle on i and its foot on j."""
        w = max(map(len, rows))
        for b, row in enumerate(rows):
            for a, c in enumerate(row.ljust(w)[::-1] if flip else row): s.put(i - w // 2 + a, j - len(rows) + 1 + b, (swap or {}).get(c, c))
    def band(s, j, rows, i0=0):
        """A border: rows of signs, repeated from side to side."""
        for b, row in enumerate(rows): [s.put(i, j + b, row[(i + i0) % len(row)]) for i in range(s.w)]
    def svg(s, i='kwv'):
        d = {}
        for j, row in enumerate(s.g):
            a = 0
            while a < s.w:
                e = a
                while e < s.w and row[e] == row[a]: e += 1
                d.setdefault(row[a], []).append(f'M{a} {j}h{e-a}v1h{a-e}z'); a = e
        base = max(d, key=lambda c: len(''.join(d[c]))); b = f'<rect width="{s.w}" height="{s.h}" fill="{KEY[base]}"/>' + ''.join(f'<path fill="{KEY[c]}" stroke="{KEY[c]}" stroke-width=".04" d="{"".join(p)}"/>' for c, p in d.items() if c != base); W, H = s.w * s.u, s.h * s.u
        return f'<g transform="translate({s.x0} {s.y0}) scale({s.u})">{b}</g><pattern id="{i}" width="6" height="4" patternUnits="userSpaceOnUse"><path d="M0 3.500H6M3 0V1.600" stroke="#000" stroke-width="1" opacity=".2"/><path d="M0 1.300H6" stroke="#fff" stroke-width="1" opacity=".09"/></pattern><rect x="{s.x0}" y="{s.y0}" width="{W}" height="{H}" fill="url(#{i})"/>'
def snake(L_, i, j, n=3, c='o', c2='w', flip=False, period=12, amp=4, fat=2):
    """One of the fiery snakes: a zigzag with a head and a split tongue."""
    s = -1 if flip else 1; mid = j - amp - fat; h = period // 2; q = []
    for a in range(n * period + 1): t = a % period; b = t if t <= h else period - t; q.append((a, mid + round(amp * (2 * b / h - 1))))
    for a, b in q: [L_.put(i + s * a, b + e, 'k') for e in range(-fat - 1, fat + 2)]
    for a, b in q: [L_.put(i + s * a, b + e, c) for e in range(-fat, fat + 1)]
    for a, b in q[2:-2]: L_.put(i + s * a, b, c2 if a % 4 < 2 else c)
    x, y = i + s * q[-1][0], q[-1][1]
    for e in range(-4, 5): [L_.put(x + s * a, y + e, 'k') for a in range(0, 9 - abs(e))]
    for e in range(-3, 4): [L_.put(x + s * a, y + e, c) for a in range(0, 7 - abs(e))]
    L_.put(x + s * 2, y - 1, c2); [L_.put(x + s * a, y, 'k') for a in range(8, 11)]; [L_.put(x + s * 11, y + e, 'k') for e in (-1, 1)]; [L_.put(x + s * 12, y + e, 'k') for e in (-2, 2)]
MAN = ['....kkk....', '...kwwwk...', '...kwwwk...', '....sss....', '...ccccc...', '..ccccccc..', '.ccccccccc.', 's.cgcccgc.s', 's.ccgcgcc.s', 's.cccgccc.s', '..ccccccc..', '..ccccccc..', '.ccccccccc.', '.cgcgcgcgc.', '.ccccccccc.', 'ccccccccccc', '...s...s...', '...s...s...']
UP = ['s...kkk...s', 's..kwwwk..s', '.s.kwwwk.s.', '.cc.sss.cc.', '..ccccccc..', '...ccccc...', '...ccccc...', '..ccccccc..', '..cgcccgc..', '..ccgcgcc..', '..cccgccc..', '..ccccccc..', '.ccccccccc.', '.cgcgcgcgc.', '.ccccccccc.', 'ccccccccccc', '...s...s...', '...s...s...']
def person_(L_, i, j, c='b', up=False, flip=False): L_.figure(i, j, UP if up else MAN, flip, {'c': c})
def tent(L_, i, j, r=13, c='n', c2='w'):
    for b in range(r):
        for a in range(-b - 2, b + 3): L_.put(i + a, j - r + b + 1, c2 if (a // 3) % 3 == 0 and abs(a) > 2 else c)
        L_.put(i - b - 3, j - r + b + 1, 'k'); L_.put(i + b + 3, j - r + b + 1, 'k')
    [L_.put(i + a, j - b, 'k') for b in range(r * 2 // 3) for a in range(-(r * 2 // 3 - b) // 3, (r * 2 // 3 - b) // 3 + 1)]; [L_.put(i + a, j - r - b, 'k') for a, b in ((0, 0), (-1, 1), (1, 1), (-2, 2), (2, 2))]
def pole(L_, i, j0, j1, amp=8, fat=3, start=9):
    """The serpent of bronze wound upon a plain pole, its head at the top."""
    top, low = j0 + start, j1 - 4; x = lambda b: (lambda t: -amp + t if t <= 2 * amp else 3 * amp - t)((b - top) % (4 * amp)); front = lambda b: (b - top) % (4 * amp) <= 2 * amp
    def coil(which):
        for w, c in ((fat + 1, 'k'), (fat, 'z')):
            for b in range(top, low + 1):
                if front(b) == which: q = w if low - b > 7 else max(0, w - (8 - low + b) // 2); [L_.put(i + x(b) + a, b, c) for a in range(-q, q + 1)]
        for b in range(top, low - 5):
            if front(b) == which and b % 4 < 2: L_.put(i + x(b), b, 'y')
    coil(False); L_.box(i - 2, j0, 5, j1 - j0, 'k'); L_.box(i - 1, j0 + 1, 3, j1 - j0 - 1, 's'); [L_.put(i, b, 'n') for b in range(j0 + 1, j1) if b % 6 < 3]; coil(True)
    hx, hy = i - amp - 3, top - 2
    for q, c in ((5, 'k'), (4, 'z')): [L_.put(hx + a, hy + b, c) for b in range(-q, q + 1) for a in range(-(q - abs(b)) - 4, q - abs(b) + 3)]
    [L_.put(hx - 2 + a, hy - 1 + b, 'k') for a in (0, 1) for b in (0, 1)]; [L_.put(hx - 9 - a, hy, 'r') for a in range(3)]; [L_.put(hx - 12 - a, hy + e * (a + 1), 'r') for a in range(2) for e in (-1, 1)]
TOOTH = ['kkkkkkkkkkkk', 'wwwwwwwwwwww', 'wrrrrrrrrrrw', 'wwrrrrrrrrww', 'gwwrrrrrrwwg', 'ggwwrrrrwwgg', 'gggwwrrwwggg', 'ggggwwwwgggg', 'bbbbbbbbbbbb', 'kkkkkkkkkkkk']
HOOK = ['kkkkkkkkkkkkkkkk', 'bbbbbbbbbbbbbbbb', 'bwwwwwwbbbbbbbbb', 'bwbbbbwbbwwwwwwb', 'bwbwwbwbbwbbbbwb', 'bwbwbbwbbwbwwbwb', 'bwbwwwwbbwbbwbwb', 'bwbbbbbbbwwwwbwb', 'bwwwwwwwwwwwwwwb', 'bbbbbbbbbbbbbbbb', 'kkkkkkkkkkkkkkkk']
def cover(x0=-1300, x1=2300, y0=-900):
    u = 10; W = Loom(x0, x1, y0, 660, u, 'r'); c, _ = W.at(450, 0); at = lambda y: W.at(0, y)[1]
    for i in range(c - 200, c + 201, 40):
        for j in range(at(-880), at(60), 34):
            W.rhomb(i, j, 13, 'kboo'); W.rhomb(i, j, 4, 'gk'); W.rhomb(i + 20, j + 17, 9, 'kng')
    W.rhomb(c, at(300), 52, 'kwbbbbggggwwwwrrrrrrrr'[:22]); W.rhomb(c, at(300), 30, 'kwggwoooo'); W.rhomb(c, at(300), 24, 'ky')
    for s in (-1, 1):
        for i, r, a, b in ((44, 13, 'n', 'w'), (78, 15, 'b', 'g'), (112, 13, 'v', 'w'), (146, 15, 'n', 'g')): tent(W, c + s * i, at(430) if r == 13 else at(450), r, a, b)
    W.box(0, at(546), W.w, 30, 'n'); W.band(at(546), ['kkkkkkkkkkkk', 'wwwwwwwwwwww']); pole(W, c, at(20), at(556), 9, 3, 13)
    for i, q, up in ((-21, 'b', 1), (22, 'v', 1), (-36, 'o', 1), (37, 'b', 0), (-51, 'g', 0), (52, 'o', 1), (-67, 'b', 1), (69, 'v', 1), (-90, 'o', 1), (92, 'b', 1), (-108, 'v', 0), (110, 'g', 1), (-130, 'b', 1), (134, 'o', 1)): person_(W, c + i, at(556), q, up)
    for i, f, n in ((-4, 1, 1), (4, 0, 1), (-56, 0, 1), (56, 1, 1), (-66, 1, 2), (68, 0, 2), (-130, 0, 2), (130, 1, 2)): snake(W, c + i, at(638), n, 'o', 'y', bool(f), 12, 2, 1)
    return W.svg('kwc')
def one():
    """And Yehvah sent among the people the fiery snakes, and they bit the people; and many died."""
    W = Loom(-900, 1800, 0, 342, 9, 'g'); c, _ = W.at(450, 0); W.band(0, TOOTH, 6); W.band(28, TOOTH[::-1], 6)
    for i in range(-160, 161, 54): snake(W, c + i - 22, 25, 3, 'r', 'w', False, 12, 5)
    for i in range(-132, 161, 54): W.rhomb(c + i + 1, 19, 6, 'kbw')
    return W.svg('kw1')
def two():
    """And the people came to Moses and said, We have sinned."""
    W = Loom(-900, 1800, 0, 342, 9, 'v'); c, _ = W.at(450, 0); W.band(0, HOOK, 8); W.box(0, 33, W.w, 5, 'n'); W.band(33, ['kkkk'])
    for s in (-1, 1): [tent(W, c + s * i, 32, 14, a, b) for i, a, b in ((62, 'n', 'w'), (98, 'r', 'g'), (134, 'b', 'w'))]
    person_(W, c + 14, 34, 'w'); [W.put(c + 20, j, 'k') for j in range(13, 35)]; [person_(W, c + i, 34, q, u) for i, q, u in ((-14, 'r', 1), (-28, 'b', 0), (-42, 'o', 1), (-56, 'g', 0), (36, 'o', 0), (-78, 'b', 1), (-114, 'o', 0), (78, 'b', 0), (116, 'o', 1))]
    return W.svg('kw2')
def three():
    """And it was, if the serpent bit a man and he looked to the bronze serpent, so he lived."""
    W = Loom(-900, 1800, 0, 342, 7, 'b'); c, _ = W.at(450, 0); j = 24
    for i in range(-3, 4): W.rhomb(c + i * 58, j, 29, 'kwrrrrggggww'); W.rhomb(c + i * 58 + 29, j, 8, 'kog')
    for q in (-116, 0, 116): W.rhomb(c + q, j, 23, 'ky'); pole(W, c + q, 1, 48, 7, 2, 9)
    for q in (-58, 58, -174, 174): W.rhomb(c + q, j, 17, 'kw'); person_(W, c + q - 1, j + 9, 'b', True)
    return W.svg('kw3')
def four():
    """Those who looked, and lived."""
    W = Loom(-900, 1800, 0, 342, 9, 'r'); c, _ = W.at(450, 0); W.band(28, TOOTH[::-1], 6); W.box(0, 27, W.w, 1, 'k')
    for n in range(-10, 11): person_(W, c + n * 15, 27, 'bgvo'[n % 4], True)
    for i in range(-150, 151, 20): W.rhomb(c + i, 3, 3, 'gk')
    W.band(7, ['wwwwwwkkkkkk', 'kkkkkkwwwwww'])
    return W.svg('kw4')
def border():
    W = Loom(-900, 1800, 0, 182, 9, 'k'); c, _ = W.at(450, 0); W.band(1, ['wwwgggwwwooo'] * 1, 0); W.band(18, ['wwwgggwwwooo'], 0)
    for n, i in enumerate(range(-154, 155, 14)): W.rhomb(c + i, 10, 6, ('wrrg', 'wbbg', 'wvvg', 'woog')[n % 4]); W.rhomb(c + i + 7, 10, 1, 'g')
    return W.svg('kw5')
def coils():
    W = Loom(-900, 1800, 0, 182, 9, 'w'); c, _ = W.at(450, 0); W.band(0, ['kkkk', 'rrrr']); W.band(18, ['rrrr', 'kkkk'])
    for i in range(-176, 177, 44): snake(W, c + i - 19, 17, 2, ('r', 'b', 'v', 'o')[(i // 44) % 4], 'g', False, 12, 4)
    return W.svg('kw6')
