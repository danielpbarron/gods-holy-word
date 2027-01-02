"""The QR code picture of holygods.org/tract/spirits/ in motion. The stones lie still, as in any mosaic, and the light runs through them. The light of the
throne is always there (Revelation 4:3); around it the night is dark, until lightning comes out of the throne (4:5) and the light goes out from it in rings,
past the title and the code to the foot of the picture, as the seven are sent out into all the earth (5:6). The seven torches of fire before the throne, and the seven lamps of
the one lampstand, burn all the while, and blaze up where it passes. As in the tract, the one on the throne isn't drawn. The title, the code, the address and
the words never move; the light passes over them, but not over the code. The lampstand is laid again, smaller, or a phone cuts off its foot.
Unlike the others this paints its own frames: Chrome draws the parts that hold still, once, and paint() lays the stones under them."""
import importlib.util, math, random
import numpy as np
from PIL import Image, ImageDraw
import tract_codes as tc, tract_spirits as sv
from common import D, FPS, LOCK, T0, TOP, go, one_shape, shown
NAME, FILE, CRF, TAU = 'spirits', 'IMG_0506', 21, math.tau        # Revelation 5:6
IDS = 'NIGHT RAY HALO GLOW NEAR GREEN PALE RIM D1 D2 D3 D4 D5 DRAY BOLT FLASH SEA FOAM DEEP MIST OCHRE GOLD LIT RED ORANGE YELLOW WHITE'.split()
N = {k: i for i, k in enumerate(IDS)}
COLORS = dict(NIGHT=sv.NIGHT, RAY=sv.BLUE, HALO=sv.BLUE, GLOW=sv.SKY, NEAR='#3f74ad', GREEN=sv.GREEN, PALE=sv.PALE, RIM=sv.SKY, D1=sv.OCHRE, D2=sv.GOLD, D3=sv.LIT, D4='#ffedb0', D5=sv.WHITE, DRAY=sv.WHITE,
              BOLT=sv.LIT, FLASH='#fffdf2', SEA=sv.SEA, FOAM=sv.FOAM, DEEP=sv.SKY, MIST='#8cc9d6', OCHRE=sv.OCHRE, GOLD=sv.GOLD, LIT=sv.LIT, RED=sv.RED, ORANGE=sv.ORANGE, YELLOW=sv.YELLOW, WHITE=sv.WHITE)
PAL = np.array([[int(COLORS[k][i:i + 2], 16) for i in (1, 3, 5)] for k in IDS], float)
WARM = np.array([255., 228, 160])
GROUT = np.array([int(sv.GROUT[i:i + 2], 16) for i in (1, 3, 5)], float)
flat = importlib.util.module_from_spec(importlib.util.spec_from_file_location('flat', sv.__file__)); flat.__spec__.loader.exec_module(flat)
for k in ('OCHRE', 'GOLD', 'LIT', 'RED', 'ORANGE', 'YELLOW', 'WHITE'): setattr(flat, k, N[k])      # a second copy of its drawings, which paints with these numbers and not with colors


EYE = (600, -510)                           # the middle of the throne's light, in the whole picture
RINGS = ((-27, .3), (-14, .3), (1.5, .95), (4.6, .6), (20, .55), (33, .55)); SPEED, FROM = 268, 200      # when each ring of light goes out (in frames, as shown() counts), how bright; how far in a frame, and from where
def ring(t):
    """The rings on their way at t: how far out, how bright."""
    z = shown(t); return [(FROM + SPEED * (z - a), k * (1 - (go(t, 10.5, 13) if a < LOCK else 0))) for a, k in RINGS if a < z < a + 11]
def light(t, r):
    """At this distance from the throne: how much of the night is gone (0 to 1), and how bright the rings are there."""
    first = FROM + SPEED * (shown(t) - 1.5); lit = np.clip((first - r) / 90 + .5, 0, 1); glow = np.zeros_like(r, float)
    for R, k in ring(t): d = R - r; glow += k * np.where(d < 0, np.exp(-(d / 60) ** 2), np.exp(-np.abs(d) / 300))
    return np.where(r < 268, 1, lit), glow * np.clip((r - 190) / 80, 0, 1)
def blaze(t, r):
    """A flame there: how high it burns, and how far the passing light swings it."""
    z = shown(t); p = 1.5 + (r - FROM) / SPEED; a = z - p
    if a < 0: return .66, 0
    w = (LOCK - p) / 2.6; q = a % 20 if a > 18 else a; return 1 + .85 * math.exp(-q / w) * (1 - math.exp(-q / .5)), .62 * math.exp(-q / (w * 1.5)) * math.sin(TAU * q / 7.5)


class Flat(flat.Scene):
    """A flat painting whose colors are the numbers of N, at the moment t."""
    def __init__(s, x0, x1, h, c, t, y0=0): s.x0, s.h, s.t, s.n, s.y0 = x0, h, t, 0, y0; s.im = Image.new('L', (x1 - x0, h), c); s.d = ImageDraw.Draw(s.im)
    def flame(s, x, y, h, w=.34, lean=0):
        """tract_spirits' flame, licking: a sway that climbs, and a tip that leaps."""
        r = random.Random(s.n * 91 + 3); s.n += 1; n, m, p, q = r.choice((4, 5, 6)), r.choice((7, 8, 9)), r.random(), r.random(); u = s.t / D; G, S = blaze(s.t, math.dist((x, y + s.y0), EYE)); S *= 1 if s.n % 2 else -1
        h *= G * (1 + .14 * math.sin(TAU * (n * u + p)) + .08 * math.sin(TAU * (m * u + q))); w /= G ** .4
        for c, k in ((N['RED'], 1), (N['ORANGE'], .78), (N['YELLOW'], .56), (N['WHITE'], .3)):
            H = h * k * (1 + .07 * math.sin(TAU * (m * u + q + k))); a, b = [], []
            for i in range(21):
                z = i / 20; e = h * w * k * (math.sin(math.pi * min(1, z * 1.05 + .06)) ** .8) * (1 - .55 * z)
                sx = x + h * .05 * math.sin(z * 5) + h * k * z * (S * z + .19 * math.sin(TAU * (n * u + p - .45 * z)) + .1 * math.sin(TAU * (m * u + q - .6 * z))); a.append((sx - e, y - H * z)); b.append((sx + e, y - H * z))
            s.poly(c, *a, *reversed(b))


def part(pts, l):
    """The first part of a line, l of its length."""
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; left = l * sum(seg); out = [pts[0]]
    for a, b, g in zip(pts, pts[1:], seg):
        if left <= 0: break
        k = min(1, left / g); out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)); left -= g
    return out
STRIKES = (T0 - (LOCK - 1.2) / FPS, 2.5)        # the two times in a clip that lightning comes; the first stands in the still
BOLTS = ((1, 0, 0), (-1, 1, .01), (-1, 0, .03), (1, 1, .05), (1, 2, .07), (-1, 2, .09))       # right or left, which of the three shapes, how long after the first
SHAPE = (((150, 40), (230, 120), (214, 150), (318, 230), (300, 262), (420, 380)), ((216, -30), (330, 10), (324, 44), (470, 90)), ((190, -96), (300, -118), (288, -84), (430, -96), (410, -60), (610, -84)))
def bolt(t, late, stays):
    """How much of a bolt stands, how wide, and whether it is white-hot; None when it is gone."""
    for s in STRIKES:
        a = (t - s - late) % D
        if a < .06: return max(.2, a / .06), 15, True
        if a < .13: return 1, 15, True
        if not stays: return None
        if a < .17: return 1, 9, False
        if a < .22: return 1, 13, True
        if a < .78: return 1, 9, False
        if a < 1.02: return 1, 9 * (1.02 - a) / .24, False
    return None


def throne(t, x0=-10, x1=1210, h=690, cx=600, cy=190, y=652, gap=84, tall=92, fire=104):
    """tract_spirits.before_the_throne() as this picture has it."""
    s = Flat(x0, x1, h, N['NIGHT'], t, -700); s.rays(cx, cy, 1400, N['RAY'], 40, .04); s.light(cx, cy, 330, (N['HALO'], N['GLOW'], N['NEAR']))
    for r, c in ((262, 'GREEN'), (244, 'PALE'), (226, 'GREEN')): s.disc(cx, cy, r, N[c])
    s.disc(cx, cy, 206, N['RIM']); s.light(cx, cy, 196, [N[k] for k in ('D1', 'D2', 'D3', 'D4', 'D5')])
    for i in range(24): a = TAU * i / 24; w = .035 * (1 + .55 * math.sin(TAU * ((2, 3)[i % 2] * t / D + i * .381))); s.poly(N['DRAY'], (cx, cy), *[(cx + 196 * math.cos(a + e), cy + 196 * math.sin(a + e)) for e in (-w, w)])
    for k, p, late in BOLTS:
        b = bolt(t, late, p < 2)
        if b and b[1] >= 1:
            way = [(cx + k * X, cy + Y) for X, Y in part(SHAPE[p], b[0])]
            if b[2]: s.line(N['NEAR'], b[1] + 24, *way)
            s.line(N['FLASH' if b[2] else 'BOLT'], b[1], *way)
    r = random.Random(1); s.poly(N['SEA'], (x0, y - 34), (x1, y - 34), (x1, h), (x0, h))
    for i in range(150):
        X, Y = r.uniform(x0, x1), r.uniform(y - 30, h); c = r.choice(('FOAM', 'FOAM', 'DEEP', 'MIST')); l = r.uniform(30, 90); X += 46 * math.sin(TAU * ((2, 3)[i % 2] * t / D + i * .137)); s.line(N[c], 8, (X, Y), (X + l, Y))
    for i in range(-3, 4): s.torch(cx + i * gap, y, tall, fire)
    return s.im
LOW = dict(h=424, x=600, y=118, H=250, f=104, w=17)
def stand(t, x0=-10, x1=1210, h=424, x=600, y=118, H=250, f=104, w=17):
    """tract_spirits.one_lampstand(), smaller."""
    s = Flat(x0, x1, h, N['HALO'], t, 1490); s.n = 20; s.rays(x, y, 1300, N['NIGHT'], 36, .045); s.light(x, y, H * 1.2, (N['GLOW'], N['NEAR'])); s.poly(N['OCHRE'], (x0, h - 26), (x1, h - 26), (x1, h), (x0, h)); s.poly(N['GOLD'], (x0, h - 26), (x1, h - 26), (x1, h - 17), (x0, h - 17))
    s.lampstand(x, h - 24, H, f, w, .25); return s.im


def laid(W, H, x0, y0, size, center, seed):
    """The stones of tract_spirits.lay() in rings: where each has its middle, its corners in the picture, and how light it is."""
    r = random.Random(seed); cx, cy = center[0] - x0, center[1]; far = max(math.hypot(x - cx, y - cy) for x in (0, W) for y in (0, H)); quads = []
    for k in range(int(far / size) + 1):
        r0, r1 = k * size, (k + 1) * size; n = max(6, round(TAU * (r0 + size / 2) / size)); o = r.random()
        for i in range(n):
            a, b = TAU * (i + o) / n, TAU * (i + 1 + o) / n; m = (a + b) / 2; mx, my = cx + (r0 + size / 2) * math.cos(m), cy + (r0 + size / 2) * math.sin(m)
            if -2 < mx < W + 2 and -2 < my < H + 2: quads.append(((mx, my), [(cx + R * math.cos(t), cy + R * math.sin(t)) for R, t in ((r0, a), (r1, a), (r1, b), (r0, b))]))
    mid, corners, light = [], [], []
    for (mx, my), q in quads:
        corners.append([(x0 + mx + (x - mx) * .86 + r.uniform(-.4, .4), y0 + my + (y - my) * .86 + r.uniform(-.4, .4)) for x, y in q]); mid.append((mx, my)); light.append(r.choice((.88, .95, 1, 1, 1.08)))
    return np.array(mid), corners, np.array(light)


class Mosaic:
    """One scene: where its stones are, and their colors at any moment."""
    def __init__(s, scene, W, H, x0, y0, size, center, seed):
        s.scene, s.y0, s.H = scene, y0, H; s.mid, s.corners, s.light = laid(W, H, x0, y0, size, center, seed); n = len(s.mid); g = np.random.default_rng(seed + 5)
        s.ix = np.clip(s.mid[:, 0].astype(int), 0, W - 1), np.clip(s.mid[:, 1].astype(int), 0, H - 1); d = s.mid - (center[0] - x0, center[1]); s.r, s.a = np.hypot(*d.T), np.arctan2(d[:, 1], d[:, 0]); s.x, s.y = s.mid[:, 0] + x0, s.mid[:, 1] + y0
        s.u, s.v = g.random((2, n)); s.slow, s.quick = g.integers(2, 5, n), g.integers(5, 10, n)
    def colors(s, t):
        """The colors at t: the paint under each stone, softened over four frames so that no stone snaps, then the light on it."""
        rgb = 0; m = None
        for j, w in ((-2, 1), (-1, 4), (0, 6), (1, 4), (2, 1)):
            k = np.asarray(s.scene(t + j / 60))[s.ix[1], s.ix[0]]; rgb = rgb + PAL[k] * w / 16; m = k if j == 0 else m
        rgb = rgb * s.light[:, None] + 8 * (s.light > 1)[:, None]; u = t / D; f = np.ones(len(m)); on = lambda *k: np.isin(m, [N[x] for x in k]); sin = lambda x: np.sin(TAU * x)
        q = sin(s.slow * u + s.v); z = sin(s.quick * u + s.u)
        fire = on('RED', 'ORANGE', 'YELLOW', 'WHITE'); sky = on('NIGHT', 'RAY', 'HALO', 'GLOW', 'NEAR', 'RIM'); f += sky * .05 * q
        gleam = np.exp(-((((s.a / TAU - u) * 2 + .5) % 1 - .5) / .13) ** 2); f += on('GREEN', 'PALE') * (.55 * gleam + .05 * q)           # a gleam that goes around the rainbow, one on each side
        f += (on('D1', 'D2', 'D3') * .16 + on('D4', 'D5', 'DRAY') * .05) * (sin(s.r / 80 - 3 * u) + .5 * q)
        f += on('SEA', 'FOAM', 'DEEP', 'MIST') * (.13 * sin(s.x / 170 + s.y / 60 + 2 * u) + .1 * q)
        pass_ = np.exp(-((s.x + s.y * .6 - (1500 * ((u * 2 + .12) % 1) - 60 + s.y0 * .6)) / 60) ** 2); f += on('OCHRE', 'GOLD', 'LIT') * (.4 * pass_ + .1 * q + .5 * np.clip(z, 0, 1) ** 8 * (s.v < .12))
        f += fire * .11 * z; lit, glow = light(t, np.hypot(s.x - EYE[0], s.y - EYE[1])); bolts = on('FLASH', 'BOLT'); glow = glow * np.where(fire | bolts, .25, 1); low = np.where(fire | bolts, 1, np.where(on('OCHRE', 'GOLD', 'LIT'), .5, .34))
        glint = glow * (s.u < .1) * (.5 + .5 * z)                                          # here and there a stone flashes as the light goes over it
        f *= low + (1 - low) * lit; f *= 1 + 1.7 * glow
        return np.clip(rgb * f[:, None] + 26 * (gleam * on('GREEN', 'PALE'))[:, None] + WARM * (s.light * (.4 * glow + .8 * glint))[:, None], 0, 255)
def scenes():
    return Mosaic(throne, 1220, 690, -10, -700, 10, (600, 190), 1), Mosaic(stand, 1220, LOW['h'], -10, 1490, 8, (LOW['x'], LOW['y']), 2)


def still_parts():
    """What holds still, with nothing where the two scenes go."""
    tc.load(tc.address(NAME)); b = tc.spirits(); a = b.index('<g transform="translate(0 -700)">'); z = b.index(f'<rect x="-20" y="-10" width="1240" height="214" fill="{sv.GROUT}"/>'); e = b.index('<g transform="translate(0 1492)">')
    head = b[:a]; cut = f'<rect {tc.ALL} fill="{sv.GROUT}"/><rect {tc.ALL} fill="url(#ni)"/>'; assert head.endswith(cut)
    side = '<rect x="-20" y="0" width="1240" height="1400" fill="%s"/>'; return one_shape(head[:-len(cut)] + side % sv.GROUT + side % 'url(#ni)' + b[z:e])


class Painter:
    """Lays the stones at one size of picture. Every pixel keeps how much of each stone lies in it, so a frame is only a sum."""
    def __init__(s, over, size, ss=4):
        s.w, s.h = size; o = np.asarray(Image.open(over).convert('RGBA'), float); s.top, s.a = o[..., :3], o[..., 3:] / 255; s.parts = []; kx, ky = s.w / tc.W, s.h / (tc.W * s.h / s.w)
        for m in scenes():
            y0, y1 = max(0, math.floor((m.y0 - TOP) * ky)), min(s.h, math.ceil((m.y0 + m.H - TOP) * ky)); im = Image.new('I', (s.w * ss, (y1 - y0) * ss), 0); d = ImageDraw.Draw(im)
            for i, q in enumerate(m.corners): d.polygon([((x - tc.X) * kx * ss - .5, ((y - TOP) * ky - y0) * ss - .5) for x, y in q], i + 1)
            ids = np.asarray(im).reshape(y1 - y0, ss, s.w, ss).transpose(0, 2, 1, 3).reshape(-1, ss * ss); ids = np.sort(ids, 1); new = np.ones_like(ids, bool); new[:, 1:] = ids[:, 1:] != ids[:, :-1]
            at = np.flatnonzero(new); n = np.diff(np.append(at, ids.size)); s.parts.append((m, y0, y1, ids.ravel()[at], n / ss ** 2, np.append(0, new.sum(1).cumsum()[:-1])))
        X, Y = np.meshgrid((np.arange(s.w) + .5) / kx + tc.X, (np.arange(s.h) + .5) / ky + TOP); title, words = (Y > -4) & (Y < 200), (Y > 1214) & (Y < 1484); s.X = X + .35 * np.where(words, Y - 1300, Y)
        s.r = np.hypot(X - EYE[0], Y - EYE[1]); s.stone = np.clip(s.top.max(2) / 90, 0, 1) ** 1.5; s.low = np.where(title | words, .55, .42); s.still = (abs(X - 600) < 440) & (Y > 229) & (Y < 1049)          # the code and the white around it: no light ever changes them
    def frame(s, t):
        im = np.zeros((s.h, s.w, 3)); im[:] = GROUT
        for m, y0, y1, ids, n, rows in s.parts: c = np.vstack([GROUT[None], m.colors(t)]); im[y0:y1] = np.add.reduceat(c[ids] * n[:, None], rows, 0).reshape(y1 - y0, s.w, 3)
        lit, glow = light(t, s.r); k = (s.low + (1 - s.low) * lit) * (1 + 1.25 * glow); top = np.where(s.still[..., None], s.top, s.top * k[..., None] + WARM * (.34 * glow * s.stone)[..., None])
        out = im * (1 - s.a) + np.clip(top, 0, 255) * s.a
        return Image.fromarray(np.clip(out + .5, 0, 255).astype('uint8'))
