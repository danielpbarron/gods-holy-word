"""The drawings of the tract design "Arcade" (tools/tracts.py, and its QR code in tools/tract_codes.py): an old fighting game in a city under snow, all in square
dots: strength bars, hearts, coins, an hourglass that runs out. A man dies once and then the judgment (Hebrews 9:27): there is no second coin. Our own dots,
with nothing taken from any film or game; no fighters are drawn, and nothing here says that salvation is won by points."""
import random
INK, NIGHT, BLUE, SKY, PINK, HOT, YEL, ORG, GRN, WHITE, ICE, GREY, RED, BROWN = '#120b2e', '#22124f', '#3b2a9c', '#5fd4f4', '#ff5fa8', '#e8197d', '#ffe03a', '#ff9a1f', '#3ddc6a', '#ffffff', '#cfeaff', '#7d78b8', '#e8203a', '#8a4a1c'
PAL = {'k': INK, 'n': NIGHT, 'b': BLUE, 's': SKY, 'p': PINK, 'h': HOT, 'y': YEL, 'o': ORG, 'g': GRN, 'w': WHITE, 'i': ICE, 'e': GREY, 'r': RED, 'z': BROWN, 'd': '#1f8f48', 'c': '#b8102a'}
DEFS = ''
def rects(cells):
    """Paths for a list of (x, y, w, h, color), one path to a color."""
    by = {}
    for x, y, w, h, c in cells: by.setdefault(c, []).append(f'M{x} {y}h{w}v{h}h{-w}z')
    return ''.join(f'<path fill="{c}" d="{"".join(d)}"/>' for c, d in by.items())
def dots(rows, u=8, x0=0, y0=0):
    """A picture from rows of letters, one letter to a dot of u; '.' is empty. Middle of its foot at x0, y0."""
    W = max(map(len, rows)); H = len(rows); out = []
    for j, r in enumerate(rows):
        i = 0
        while i < len(r):
            n = 1
            while i + n < len(r) and r[i + n] == r[i]: n += 1
            if r[i] != '.': out.append((round(x0 + (i - W / 2) * u, 1), round(y0 + (j - H) * u, 1), round(n * u, 1), u, PAL[r[i]]))
            i += n
    return rects(out)
HEART = '.kkk.kkk.|krrrkrrrk|krwrrrrrk|krwrrrrck|krrrrrrck|.krrrrck.|..krrck..|...kck...|....k....'.split('|')
EMPTY = '.kkk.kkk.|knnnknnnk|knnnnnnnk|knnnnnnnk|knnnnnnnk|.knnnnnk.|..knnnk..|...knk...|....k....'.split('|')
COIN = '...kkkk...|.kkyyyykk.|.kyywwoyk.|kyywyyooyk|kyywyyooyk|kyywyyooyk|kyywyyooyk|.kyyyooyk.|.kkyooykk.|...kkkk...'.split('|')
GLASS = 'kkkkkkkkkkk|kyyyyyyyyok|kkkkkkkkkkk|.kiwiiiiik.|.kiyyyyyik.|.kiyyyyyik.|..kiyyyik..|...kiyik...|....kyk....|...kiyik...|..kiiyiik..|.kiwiyiiik.|.kiiiyiiik.|.kiyyyyyik.|kkkkkkkkkkk|kyyyyyyyyok|kkkkkkkkkkk'.split('|')
SWORD = '.............kkk|............kwwk|...........kwwik|..........kwwik.|.........kwwik..|........kwwik...|.......kwwik....|..k...kwwik.....|.kyk.kwwik......|.kyykwwik.......|..kyykik........|...kyyk.........|..kzkyyk........|.kzk.kyyk.......|krk...kk........|.k..............'.split('|')
LAMP = '..kkkkk..|.kyyyyyk.|kyywwwyyk|kyywwwyyk|.kyyyyyk.|..kkkkk..|...kek...|...kek...|...kek...|...kek...|...kek...|...kek...|...kek...|...kek...|...kek...|...kek...|..kkekk..|.keeeeek.|.kkkkkkk.'.split('|')
GUITAR = '...............kk.|..............kook|.............kookk|............kyk...|...........kyk....|..........kyk.....|.........kyk......|..kkk...kyk.......|.krrrkkkyk........|krrrrrryk.........|krrrkkyrrk........|krrkkkkrrrk.......|.krrkkrrrrk.......|.krrrrrrrk........|kwwrrrrrk.........|kwwrrkrrk.........|.kkkk.kk..........'.split('|')
KEY = '.kkkk.......|kyyyykkkkkkk|kykkyyyyyyyk|kykkyooookok|kyyyykkkykyk|.kkkk..k.k.k'.split('|')
def bar(x, y, w, full, flip=0, u=8):
    """A strength bar w dots long; full: how much is left, 0 to 1."""
    n = round((w - 2) * full); c = GRN if full > .6 else YEL if full > .3 else RED; a = x + (u if not flip else (w - 1 - n) * u)
    return rects([(x, y, w * u, 5 * u, WHITE), (x + u / 2, y + u / 2, w * u - u, 4 * u, INK), (x + u, y + u, (w - 2) * u, 3 * u, '#5a1030')] + ([(a, y + u, n * u, 3 * u, c), (a, y + u, n * u, u, WHITE)] if n else []))
def flakes(seed, n, x0, x1, y0, y1, u=6): q = random.Random(seed); return rects([(q.randrange(x0, x1, u), q.randrange(y0, y1, u), u, u, q.choice((WHITE, WHITE, ICE))) for _ in range(n)])
def city(x0, x1, y, seed=1, u=10, hi=22, lo=8, dark=0):
    """Houses and towers under snow, standing on y."""
    q = random.Random(seed); x = x0; b = ''
    while x < x1:
        w = q.randint(8, 15); h = q.randint(lo, hi); c, k = q.choice(((BLUE, '#2c1f80'), ('#7a2f9c', '#5c2080'), ('#c23a78', '#9a2560'), ('#2f62b8', '#234a90'))) if not dark else ((NIGHT, INK), ('#2a1862', INK))[q.randint(0, 1)]
        out = [(x, y - h * u, w * u, h * u, INK), (x + u, y - h * u + u, (w - 2) * u, h * u - u, c), (x + (w - 3) * u, y - h * u + u, 2 * u, h * u - u, k), (x - u, y - h * u - u, (w + 2) * u, u, INK), (x, y - h * u - 2 * u, w * u, u, WHITE), (x, y - h * u - u, w * u, u, ICE), (x + u, y - h * u - 3 * u, (w - 3) * u, u, WHITE)]
        for j in range(2, h - 2, 4):
            for i in range(2, w - 4, 3): out += [(x + i * u, y - h * u + j * u, 2 * u, 2 * u, (YEL if q.random() < .6 else INK) if not dark else (YEL if q.random() < .22 else INK)), (x + i * u, y - h * u + (j + 2) * u, 2 * u, u / 2, WHITE)] if not dark or q.random() < .5 else []
        b += rects(out); x += (w + q.choice((0, 0, 1, 3))) * u
    return b
def ground(y, h, x0=-900, x1=1800, u=10): q = random.Random(2); return rects([(x0, y, x1 - x0, h, WHITE), (x0, y + 2 * u, x1 - x0, h, ICE)] + [(x, y - u, q.randint(3, 9) * u, u, WHITE) for x in range(x0, x1, 130)] + [(q.randrange(x0, x1, u), y + q.randint(2, 6) * u, q.randint(2, 6) * u, u, '#a9cdf0') for _ in range((x1 - x0) // 70)])
def sky(h, top=NIGHT, bot='#7a2f9c', x0=-900, x1=1800, y0=0): n = 8; mix = lambda a, b, t: '#' + ''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in (1, 3, 5)); return rects([(x0, round(y0 + h * i / n), x1 - x0, round(h / n) + 2, mix(top, bot, i / (n - 1))) for i in range(n)])
def tile(f): return ''.join(f'<g transform="translate({o} 0)">{f}</g>' for o in (0, -900, 900))
def round1():
    """The bars, one of them run out; 340 high."""
    return sky(342) + city(-900, 1800, 300, 5, 10, 15, 6) + ground(290, 60) + tile(bar(226, 24, 26, .92) + bar(466, 24, 26, 0, 1) + dots(GLASS, 5, 450, 104) + dots(SWORD, 11, 340, 286) + dots(GUITAR, 9.5, 580, 288) + dots(LAMP, 10, 90, 300) + dots(LAMP, 10, 810, 300)) + flakes(3, 170, -900, 1800, 0, 300)
def lives():
    """Hearts, all but one empty; 340 high."""
    b = rects([(-900, 0, 2700, 342, HOT)] + [(x + (j % 2) * 40, j * 40, 40, 40, PINK) for j in range(9) for x in range(-900, 1800, 80)])
    return b + ''.join(dots(HEART if i % 6 == 3 else EMPTY, 14, x, 236) for i, x in enumerate(range(-900 + 0, 1900, 150))).replace('/>', '/>')
def coins():
    b = rects([(-900, 0, 2700, 342, INK), (-900, 282, 2700, 60, BROWN), (-900, 282, 2700, 10, GRN), (-900, 292, 2700, 10, '#1f8f48')] + [(x + (j % 2) * 30, 302 + j * 20, 56, 16, '#a85c28') for j in range(2) for x in range(-900, 1800, 60)])
    return b + tile(''.join(rects([(x, 166, 60, 60, INK), (x, 166, 56, 56, c), (x + 4, 170, 8, 8, INK), (x + 44, 170, 8, 8, INK), (x + 4, 210, 8, 8, INK), (x + 44, 210, 8, 8, INK)]) for x, c in ((300, ORG), (360, BROWN), (420, YEL), (480, BROWN), (540, ORG))) + ''.join(dots(COIN, 7, x, y) for x, y in ((330, 148), (390, 124), (450, 112), (510, 124), (570, 148))) + dots(KEY, 9, 450, 280) + dots(LAMP, 9, 130, 284) + dots(LAMP, 9, 770, 284) + dots(COIN, 7, 250, 280) + dots(COIN, 7, 660, 280)) + flakes(6, 60, -900, 1800, 0, 270)
def over():
    """The city dark, and fire coming down on it; 340 high."""
    q = random.Random(9); F = '..r..|..ro.|.roo.|.royr|royyr|royyr|.ryr.|..r..'.split('|')
    return sky(342, INK, '#c2203a') + city(-900, 1800, 306, 8, 10, 17, 6, 1) + rects([(-900, 300, 2700, 50, INK)]) + ''.join(dots(F, q.choice((6, 8, 10)), q.randrange(-880, 1790, 10), q.randrange(50, 300, 10)) for _ in range(80)) + tile(dots(GLASS, 11, 450, 270))
def hearts(): return rects([(-900, 0, 2700, 182, NIGHT), (-900, 0, 2700, 10, SKY), (-900, 170, 2700, 12, SKY)]) + ''.join(dots((COIN, SWORD, HEART, KEY, GLASS, GUITAR)[i % 6], (11, 8, 12, 10, 7.5, 7.5)[i % 6], x, (146, 156, 146, 122, 155, 156)[i % 6]) for i, x in enumerate(range(-870, 1800, 132)))
def snow(): return sky(182, BLUE, SKY) + city(-900, 1800, 150, 21, 7, 15, 7) + ground(146, 40) + ''.join(dots(LAMP, 6, x, 156) for x in range(-880, 1800, 190)) + flakes(12, 110, -900, 1800, 0, 150)
