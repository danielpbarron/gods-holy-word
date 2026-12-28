"""The drawings of the tract design "Seven Spirits of God" (tools/tracts.py, and its QR code in tools/tract_codes.py), as mosaics of small stones. They
are God, seven literal spirits, the one holy spirit (docs/atc/sevenspirits/): the seven torches of fire burning before the throne (Revelation 4:5), the
one lampstand with its seven lamps (Exodus 25:31-37), the stone with seven eyes (Zechariah 3:9), the lampstand between the two olive trees (4:2-3), and
the seven sent out into all the earth (Zechariah 4:10, Revelation 5:6). The one on the throne isn't drawn, only the light, the lightning, and the
rainbow like emerald around the throne (4:3, 5); nor is the lamb. Isaiah 11:2 isn't about them, so nothing here is taken from it.
Each picture is painted flat with Pillow, then laid over again in stones, which take the color that lies under them."""
import math, random
from PIL import Image, ImageDraw
NIGHT, BLUE, SKY, GOLD, LIT, OCHRE, RED, ORANGE, YELLOW, WHITE, GREEN, PALE, OLIVE, LEAF, BARK, SEA, FOAM, EARTH, SAND, GROUT = '#10254d', '#17376f', '#22508f', '#e6b035', '#f8d977', '#a8741c', '#cf3518', '#f0832a', '#ffd257', '#fff8e0', '#1c7f5e', '#5fc09a', '#4d6b2c', '#86a044', '#6a4526', '#4f9fb8', '#c4e9ec', '#a8763c', '#dfc48c', '#0a1630'


class Scene:
    """A flat painting from x0 to x1 and 0 to h."""
    def __init__(s, x0, x1, h, c=NIGHT): s.x0, s.h = x0, h; s.im = Image.new('RGB', (x1 - x0, h), c); s.d = ImageDraw.Draw(s.im)
    def q(s, p): return [(x - s.x0, y) for x, y in p]
    def poly(s, c, *p): s.d.polygon(s.q(p), c)
    def disc(s, x, y, r, c, ry=None): ry = ry or r; s.d.ellipse([x - s.x0 - r, y - ry, x - s.x0 + r, y + ry], c)
    def line(s, c, w, *p):
        s.d.line(s.q(p), c, round(w), 'curve')
        for x, y in (p[0], p[-1]): s.disc(x, y, w / 2, c)
    def arc(s, x, y, r, a, b, c, w): s.line(c, w, *[(x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))) for t in range(a, b + 1, 3)])
    def light(s, x, y, r, cs):
        for i, c in enumerate(cs): s.disc(x, y, r * (1 - i / len(cs)), c)
    def flame(s, x, y, h, w=.34, lean=0):
        """A flame whose foot is at x, y."""
        for c, k in ((RED, 1), (ORANGE, .78), (YELLOW, .56), (WHITE, .3)):
            H = h * k; l, r = [], []
            for i in range(21):
                t = i / 20; m = h * w * k * (math.sin(math.pi * min(1, t * 1.05 + .06)) ** .8) * (1 - .55 * t); sx = x + lean * t * t * h + h * .05 * math.sin(t * 5); l.append((sx - m, y - H * t)); r.append((sx + m, y - H * t))
            s.poly(c, *l, *reversed(r))
    def rays(s, x, y, r, c, n=28, w=.03, a0=0.):
        for i in range(n): a = a0 + math.tau * i / n; s.poly(c, (x, y), (x + r * math.cos(a - w), y + r * math.sin(a - w)), (x + r * math.cos(a + w), y + r * math.sin(a + w)))
    def torch(s, x, y, h, f):
        """One of the seven torches of fire, foot at y."""
        s.line(OCHRE, 12, (x + 3, y), (x + 3, y - h)); s.line(GOLD, 8, (x - 1, y), (x - 1, y - h)); s.poly(GOLD, (x - 24, y - h - 14), (x + 24, y - h - 14), (x + 12, y - h + 8), (x - 12, y - h + 8)); s.poly(LIT, (x - 24, y - h - 14), (x - 4, y - h - 14), (x - 4, y - h + 8), (x - 12, y - h + 8)); s.disc(x, y - h * .45, 9, LIT); s.poly(GOLD, (x - 20, y + 4), (x + 20, y + 4), (x + 8, y - 12), (x - 8, y - 12)); s.flame(x, y - h - 12, f, .23)
    def lampstand(s, x, y, H, f, w=15, fw=.27):
        """The lampstand of gold, one, with its seven lamps; foot at y, the lamps H above it."""
        t = y - H; R = H * .82
        s.poly(OCHRE, (x - H * .3, y), (x + H * .3, y), (x + H * .1, y - H * .13), (x - H * .1, y - H * .13)); s.poly(GOLD, (x - H * .3, y - 9), (x + H * .24, y - 9), (x + H * .06, y - H * .15), (x - H * .1, y - H * .15))
        for k in (1, .667, .333): s.arc(x, t, R * k, 0, 180, OCHRE, w + 5); s.arc(x - 1, t - 2, R * k, 0, 180, GOLD, w - 2)
        s.line(OCHRE, w + 6, (x + 2, y - 14), (x + 2, t)); s.line(GOLD, w, (x - 1, y - 14), (x - 1, t))
        for k in (1, .667, .333):
            s.disc(x, t + R * k, w * .95, LIT)
            for a in (35, 68, 112, 145): s.disc(x + R * k * math.cos(math.radians(a)), t + R * k * math.sin(math.radians(a)), w * .72, LIT)
        for i in range(-3, 4): X = x + R * i / 3; s.poly(LIT, (X - w * 1.35, t - w), (X + w * 1.35, t - w), (X + w * .7, t + w * .7), (X - w * .7, t + w * .7)); s.flame(X, t - w, f, fw)
    def olive(s, x, y, h, seed=1):
        r = random.Random(seed); s.line(BARK, 22, (x + 4, y), (x - 6, y - h * .25), (x + 5, y - h * .5)); s.line(BARK, 12, (x, y - h * .3), (x - h * .2, y - h * .58)); s.line(BARK, 12, (x, y - h * .35), (x + h * .2, y - h * .6))
        for X, Y, R in ((-.24, .62, .15), (.24, .64, .15), (0, .72, .2), (-.14, .82, .15), (.15, .84, .15), (0, .92, .1)): s.disc(x + X * h, y - Y * h, R * h, OLIVE)
        for _ in range(90):
            a, d = r.uniform(0, math.tau), r.uniform(0, 1) ** .5; X, Y = x + math.cos(a) * d * h * .34, y - h * .74 + math.sin(a) * d * h * .24; b = r.uniform(0, 3.1); s.line(r.choice((LEAF, LEAF, '#a9bd62')), 7, (X, Y), (X + 14 * math.cos(b), Y + 14 * math.sin(b)))
        for _ in range(12): a, d = r.uniform(0, math.tau), r.uniform(0, .9); s.disc(x + math.cos(a) * d * h * .3, y - h * .72 + math.sin(a) * d * h * .2, 6, '#2a1f38')
    def eye(s, x, y, r):
        """One of the seven eyes, cut in the stone."""
        up = [(x + r * t, y - r * .5 * (1 - t * t)) for t in [i / 10 - 1 for i in range(21)]]; dn = [(x + r * t, y + r * .5 * (1 - t * t)) for t in [1 - i / 10 for i in range(21)]]
        big = lambda k: [(x + (a - x) * k, y + (b - y) * k * 1.12) for a, b in up + dn]; s.poly(OCHRE, *big(1.26)); s.poly(WHITE, *up, *dn); s.disc(x, y, r * .44, BLUE); s.disc(x, y, r * .2, YELLOW)


def shade(c, k): return '#' + ''.join(f'{max(0, min(255, round(int(c[i:i+2], 16) * k + (8 if k > 1 else 0)))):02x}' for i in (1, 3, 5))
def lay(sc, size=9, center=None, seed=1, wave=5):
    """The stones: in rings round a center, or in hand-laid rows. Paths by color, at half size for finer numbers."""
    r = random.Random(seed); W, H = sc.im.size; px = sc.im.load(); g = {}; quads = []
    if center:
        cx, cy = center[0] - sc.x0, center[1]; far = max(math.hypot(x - cx, y - cy) for x in (0, W) for y in (0, H))
        for k in range(int(far / size) + 1):
            r0, r1 = k * size, (k + 1) * size; n = max(6, round(math.tau * (r0 + size / 2) / size)); o = r.random()
            for i in range(n):
                a, b = math.tau * (i + o) / n, math.tau * (i + 1 + o) / n; m = (a + b) / 2; mx, my = cx + (r0 + size / 2) * math.cos(m), cy + (r0 + size / 2) * math.sin(m)
                if -2 < mx < W + 2 and -2 < my < H + 2: quads.append(((mx, my), [(cx + R * math.cos(t), cy + R * math.sin(t)) for R, t in ((r0, a), (r1, a), (r1, b), (r0, b))]))
    else:
        nx, ny = W // size + 3, H // size + 5; P = {(i, j): ((i - 1) * size + wave * math.sin(j * .16 + seed) + r.uniform(-1, 1), (j - 2) * size + wave * math.sin(i * .11 + seed * 2) + wave * .5 * math.sin(i * .043 + j * .05) + r.uniform(-1, 1)) for i in range(nx + 1) for j in range(ny + 1)}
        for i in range(nx):
            for j in range(ny):
                q = [P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]]; mx, my = sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4
                if -2 < mx < W + 2 and -2 < my < H + 2: quads.append(((mx, my), q))
    for (mx, my), q in quads:
        c = '#%02x%02x%02x' % px[min(W - 1, max(0, int(mx))), min(H - 1, max(0, int(my)))]; k = .86; v = [(round(2 * (mx + (x - mx) * k + r.uniform(-.4, .4))), round(2 * (my + (y - my) * k + r.uniform(-.4, .4)))) for x, y in q]
        d = f'M{v[0][0]} {v[0][1]}' + 'l' + ' '.join(f'{b[0]-a[0]} {b[1]-a[1]}' for a, b in zip(v, v[1:])).replace(' -', '-') + 'z'; g.setdefault((c, r.choice((.88, .95, 1, 1, 1.08))), []).append(d)
    return f'<g transform="translate({sc.x0} 0) scale(.5)">' + ''.join(f'<path fill="{shade(c, k)}" d="{"".join(d)}"/>' for (c, k), d in g.items()) + '</g>'


X0, X1 = -400, 1300
def before_the_throne(x0=X0, x1=X1, h=640, cx=450, cy=70, y=598, gap=60, tall=150, fire=132, seed=1, size=9):
    """The seven torches of fire burning before the throne, over the sea like crystal."""
    s = Scene(x0, x1, h); s.rays(cx, cy, 1400, BLUE, 40, .04); s.light(cx, cy, 330, (BLUE, SKY, '#3f74ad'))
    for r, c in ((262, GREEN), (244, PALE), (226, GREEN)): s.disc(cx, cy, r, c)
    s.disc(cx, cy, 206, SKY); s.light(cx, cy, 196, (OCHRE, GOLD, LIT, '#ffedb0', WHITE)); s.rays(cx, cy, 196, WHITE, 24, .035)
    for k, p in ((1, ((150, 40), (230, 120), (214, 150), (318, 230), (300, 262), (420, 380))), (-1, ((150, 40), (230, 120), (214, 150), (318, 230), (300, 262), (420, 380))), (1, ((216, -30), (330, 10), (324, 44), (470, 90))), (-1, ((216, -30), (330, 10), (324, 44), (470, 90)))): s.line(LIT, 9, *[(cx + k * a, cy + b) for a, b in p])
    r = random.Random(seed); s.poly(SEA, (x0, y - 34), (x1, y - 34), (x1, h), (x0, h))
    for i in range(150): X, Y = r.uniform(x0, x1), r.uniform(y - 30, h); s.line(r.choice((FOAM, FOAM, SKY, '#8cc9d6')), 8, (X, Y), (X + r.uniform(30, 90), Y))
    for i in range(-3, 4): s.torch(cx + i * gap, y, tall, fire); 
    return lay(s, size, (cx, cy), seed)
def one_lampstand(h=350, X0=X0, X1=X1, x=450, y=110, H=218, f=84, w=15):
    s = Scene(X0, X1, h, BLUE); s.rays(x, y, 1300, NIGHT, 36, .045); s.light(x, y, H * 1.15, (SKY, '#3f74ad')); s.poly(OCHRE, (X0, h - 26), (X1, h - 26), (X1, h), (X0, h)); s.poly(GOLD, (X0, h - 26), (X1, h - 26), (X1, h - 17), (X0, h - 17)); s.lampstand(x, h - 24, H, f, w); return lay(s, 9, (x, y), 2)
def seven_eyes(h=330):
    s = Scene(X0, X1, h, NIGHT); s.light(450, 165, 420, (BLUE, SKY)); s.poly('#8b8577', (262, 300), (276, 60), (330, 34), (580, 30), (628, 62), (640, 300)); s.poly('#d9d2c0', (270, 292), (284, 66), (334, 42), (574, 38), (614, 66), (624, 292)); s.poly('#c2baa6', (574, 38), (614, 66), (624, 292), (596, 292), (588, 74))
    for x, y in ((440, 80), (350, 130), (530, 130), (440, 166), (350, 206), (530, 206), (440, 252)): s.eye(x, y, 38)
    s.poly(EARTH, (X0, 296), (X1, 296), (X1, h), (X0, h)); return lay(s, 7, None, 3, 4)
def two_olives(h=320):
    s = Scene(X0, X1, h, SKY); s.light(450, 110, 300, ('#3f74ad', '#6fa3cc')); s.poly(EARTH, (X0, h - 30), (X1, h - 30), (X1, h), (X0, h)); s.poly(SAND, (X0, h - 30), (X1, h - 30), (X1, h - 20), (X0, h - 20))
    for i, x in enumerate((-420, -160, 60, 840, 1080, 1320)): s.olive(x, h - 26, 250, i + 3)
    s.olive(262, h - 24, 262, 1); s.olive(638, h - 24, 262, 2); s.lampstand(450, h - 24, 158, 70, 13, .22); return lay(s, 7, None, 5, 4)
def all_the_earth(h=360):
    """The seven sent out into all the earth."""
    s = Scene(X0, X1, h, NIGHT); s.rays(450, 900, 1500, BLUE, 90, .012); r = random.Random(4)
    for _ in range(46): s.disc(r.uniform(X0, X1), r.uniform(6, 190), 5, LIT)
    s.disc(450, 1180, 960, SEA); s.disc(450, 1180, 948, '#3b87a5')
    for a, w, d in ((-62, 7, 60), (-47, 9, 80), (-30, 8, 50), (-17, 10, 90), (-3, 9, 60), (10, 11, 80), (27, 8, 60), (40, 9, 90), (57, 8, 60)):
        p = [(450 + (946 - (0 if i < 13 else r.uniform(.4, 1) * d)) * math.sin(math.radians(a + w * (i / 6 - 1 if i < 13 else 1 - (i - 13) / 6))), 1180 - (946 - (0 if i < 13 else r.uniform(.4, 1) * d)) * math.cos(math.radians(a + w * (i / 6 - 1 if i < 13 else 1 - (i - 13) / 6)))) for i in range(26)]; s.poly(OLIVE if a % 2 else EARTH, *p); s.poly(LEAF if a % 2 else SAND, *[(x, y + (9 if 0 < i < 13 else -9)) for i, (x, y) in enumerate(p) if 2 < i < 23])
    for i, a in enumerate((-9.8, -6.5, -3.2, 0, 3.2, 6.5, 9.8)):
        R = 986 + (0, 50, 84, 96, 84, 50, 0)[i]; x, y = 450 + R * math.sin(math.radians(a)), 1180 - R * math.cos(math.radians(a)); s.flame(x, y, 84, .25, a * .02)
    return lay(s, 9, (450, 1180), 6)
def seven_flames(h=190):
    s = Scene(X0, X1, h, NIGHT)
    for x in range(X0, X1 + 60, 58): s.poly(GOLD, (x, 0), (x + 29, 22), (x + 58, 0)); s.poly(GOLD, (x, h), (x + 29, h - 22), (x + 58, h)); s.disc(x, h / 2 if not 230 < x < 670 else -99, 9, SKY)
    for i in range(-3, 4): s.light(450 + i * 55, 92, 27, (SKY,)); s.flame(450 + i * 55, 152, 118, .24)
    return lay(s, 9, None, 7, 3)
def band(c1=BLUE, c2=GOLD, c3=RED, w=252, h=36):
    """A border that repeats, as a CSS background."""
    s = Scene(0, w, h, c1)
    for x in range(-42, w + 42, 42): s.poly(c2, (x, 18), (x + 21, 3), (x + 42, 18), (x + 21, 33)); s.disc(x + 21, 18, 6, c3)
    r = random.Random(3); px = s.im.load(); g = {}
    for j in range(h // 9):
        for i in range(w // 9): x, y = i * 9, j * 9; g.setdefault(shade('#%02x%02x%02x' % px[x + 4, y + 4], r.choice((.88, 1, 1.08))), []).append(f'M{x+r.choice((0,1))} {y+r.choice((0,1))}h{r.choice((7,8))}v7h-7z')
    return css(''.join(f"<path fill='{c}' d='{''.join(d)}'/>" for c, d in g.items()), w, h, GROUT)
def gold(w=90, h=90, s=9, cs=(GOLD, LIT, '#d99a28', '#f1c24c', '#ffe9a0'), grout='#6b4410'):
    """Gold stones, to fill letters with; its inside."""
    r = random.Random(8); return f"<rect width='{w}' height='{h}' fill='{grout}'/>" + ''.join(f"<path fill='{r.choice(cs)}' d='M{x+.6+r.random()*.5:.1f} {y+.6+r.random()*.5:.1f}h{s-1.4}l{r.choice((0,-.6))} {s-1.4}h{1.8-s}z'/>" for x in range(0, w, s) for y in range(0, h, s))
def css(g, w, h, bg): return 'url("data:image/svg+xml,' + f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'><rect width='{w}' height='{h}' fill='{bg}'/>{g}</svg>".replace('<', '%3C').replace('>', '%3E').replace('#', '%23') + '")'
def plain(cs=(NIGHT, '#132c59', '#0d1f42', '#17346a'), w=180, s=10, grout=GROUT): return gold(w, w, s, cs, grout)
