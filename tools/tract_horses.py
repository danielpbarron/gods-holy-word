"""The horses of the tract design "Horses" (tools/tracts.py, and its QR code in tools/tract_codes.py): our own drawings, as SVG.
They are the Horses of Zechariah 1, who are God (Daniel 2026-12-27; Darwin's article is docs/atc/horses/), and the other horses of
the Lord in his first footnote there, so they are drawn with reverence: nothing comic, and none of them an ordinary horse. The
rider of Zechariah 1:8 is left out of the frame, not left out of the scene: only the head and neck of his red horse are shown."""
import itertools, math, random
from tract_creatures import P, along, f, hills, limb, put, smooth, use, waves
ids = itertools.count(1)
# coat, shadow, light, mane, far legs
RED = ('#b3271c', '#6e120f', '#e0563a', '#3a0a0c', '#5e100e')
SORREL = ('#c67a35', '#8a4a1a', '#eaa75c', '#f0cd8c', '#7a3f16')
WHITE = ('#f1ece0', '#b3b2c4', '#ffffff', '#d5d3e2', '#a3a3ba')
BLACK = ('#2b2a3a', '#14131d', '#56546e', '#0d0c14', '#121119')
FIRE = ('#ff8a1f', '#d23a0c', '#ffd84a', '#ffe45c', '#b52c08')


def closed(pts, n=5):
    m = len(pts); q = []
    for i in range(m):
        a, b, c, d = (pts[(i + k) % m] for k in (-1, 0, 1, 2))
        for k in range(n):
            t = k / n; q.append(tuple(.5 * (2 * v + (w - u) * t + (2 * u - 5 * v + 4 * w - z) * t * t + (3 * v - u - 3 * w + z) * t ** 3) for u, v, w, z in zip(a, b, c, d)))
    return smooth(q)


def head(k, seed=1, wild=1.):
    """The head and neck, facing right, cut like a woodcut; the poll is at 0,0 and the neck runs down to y 520."""
    c, dk, lt, mane, _ = k; rnd = random.Random(seed); n = f'hh{next(ids)}'
    out = [(-6, -4), (24, 4), (58, 34), (98, 92), (134, 148), (163, 190), (176, 216), (172, 240), (158, 252), (150, 262), (134, 270), (118, 258), (104, 240), (72, 222), (36, 208), (6, 186), (-14, 176), (-22, 214), (-14, 280), (6, 350), (36, 430), (58, 530), (-250, 530), (-238, 420), (-214, 300), (-176, 190), (-124, 98), (-66, 32)]
    shape = closed(out); g = ''
    line = lambda pts, col, w=1: P(col, limb([(x, y, r * w) for x, y, r in pts], 4))
    for i in range(13):      # the cuts that round the neck
        t = i / 12; g += line([(-60 - 120 * t, 70 + 330 * t, .5), (-70 - 70 * t, 120 + 330 * t, 4.5), (-60 + 0 * t, 170 + 330 * t, 5.5), (-28 + 34 * t, 196 + 318 * t, 1)], dk)
    for i in range(12): t = (i + .5) / 12; g += line([(-50 + 36 * t, 205 + 318 * t, .5), (-36 + 40 * t, 214 + 318 * t, 2.600), (-22 + 44 * t, 219 + 318 * t, .5)], lt)
    g += line([(30, 26, .5), (66, 72, 5), (104, 130, 6), (140, 184, 4), (156, 206, .5)], lt) + line([(6, 60, 1), (-14, 100, 5), (-8, 146, 6), (22, 178, 5), (58, 190, .5)], dk)                                # the face's ridge, and the cheek
    g += line([(18, 74, .5), (2, 104, 4), (8, 138, 4), (30, 160, .5)], lt) + line([(60, 100, .5), (78, 138, 4), (104, 176, 4), (120, 200, .5)], dk) + line([(72, 98, .5), (92, 136, 3), (112, 166, .5)], dk)
    g += line([(168, 240, .5), (146, 238, 3), (126, 232, 3.500), (112, 224, .5)], dk) + line([(120, 258, .5), (136, 256, 5), (154, 254, .5)], dk) + line([(52, 214, .5), (80, 212, 5), (108, 232, 5), (122, 250, .5)], dk)
    g += P(dk, limb([(152, 206, 3), (160, 200, 8), (165, 212, 6)])) + P('#160608', limb([(155, 206, 2), (160, 204, 5), (163, 211, 3)]))
    ey = P(dk, limb([(34, 74, 1), (46, 60, 9), (62, 66, 10), (72, 82, 1)])) + P('#0c0508', limb([(42, 72, 3), (52, 68, 8), (62, 75, 4)])) + '<circle cx="55" cy="66" r="2.400" fill="#fff"/>' + line([(32, 64, .5), (46, 50, 4), (64, 54, 4), (76, 70, .5)], lt)
    ear = lambda dx, col, inn: P(col, f'M{-22+dx} 8C{-34+dx} -24 {-22+dx} -58 {2+dx} -78C{16+dx} -48 {20+dx} -18 {12+dx} 10Z') + (P(inn, f'M{-10+dx} 2C{-16+dx} -22 {-10+dx} -44 {2+dx} -60C{8+dx} -40 {8+dx} -18 {2+dx} 2Z') if inn else '')
    m = m2 = ''
    crest = along([(8, 0, 1), (-60, 28, 1), (-122, 94, 1), (-176, 190, 1), (-214, 300, 1), (-238, 430, 1)], 8)
    for i, (x, y, _, a) in enumerate(crest):
        L = rnd.uniform(90, 150) * wild; w = rnd.uniform(7, 12); dy = rnd.uniform(-20, 26)
        s = [(x + 14, y + 6, w * .7), (x - L * .3, y - 14 + dy * .3, w), (x - L * .72, y + 16 + dy, w * .75), (x - L * 1.1, y + 4 + dy * 1.4, .5)]
        m += limb(s, 4); m2 += limb([(a_ + 2, b_ - r * .5, r * .16) for a_, b_, r in s], 3)
        if i % 2 == 0: s = [(x - 4, y - 4, w * .8), (x + 20, y + 30, w), (x + 16, y + 70 + dy, w * .6), (x + 30, y + 104 + dy, .5)]; m += limb(s, 4); m2 += limb([(a_ + r * .4, b_, r * .15) for a_, b_, r in s], 3)
    fore = limb([(-4, -8, 7), (22, 10, 9), (34, 38, 7), (30, 74, .5)]) + limb([(4, -8, 6), (34, 14, 7), (52, 38, .5)])
    return ear(20, dk, '') + f'<clipPath id="{n}"><path d="{shape}"/></clipPath>{P(c, shape)}<g clip-path="url(#{n})">{g}</g>{ey}{P(mane, m)}{P(lt, m2)}{ear(-2, c, dk)}{P(mane, fore)}'


def horse(k, gait='walk', seed=1, flame=False):
    """The whole horse, facing right, its feet on 0,0 (in a gallop, the ground is below them)."""
    c, dk, lt, mane, far = k; rnd = random.Random(seed); n = f'hb{next(ids)}'; up = -14 if gait == 'run' else 0
    def leg(pts, col):
        s = [(x, y + up, r) for x, y, r in pts]; x, y, r = s[-1]; px, py, _ = s[-2]; a = math.atan2(y - py, x - px); ux, uy = math.cos(a), math.sin(a)
        hoof = f'M{f(x-uy*5.5)} {f(y+ux*5.5)}L{f(x+ux*11-uy*8.5)} {f(y+uy*11+ux*8.5)}L{f(x+ux*11+uy*7)} {f(y+uy*11-ux*7)}L{f(x+uy*5.5)} {f(y-ux*5.5)}Z'
        return P(col, limb(s)) + P('#1d1418' if k is not WHITE else '#6b6a80', hoof)
    if gait == 'walk':
        fr = [(44, -112, 24), (50, -80, 12), (60, -52, 7.5), (60, -28, 5), (66, -11, 5)]; fr2 = [(40, -108, 22), (36, -78, 12), (30, -50, 7.5), (18, -28, 5), (10, -12, 5)]
        hd = [(-70, -118, 34), (-62, -84, 19), (-84, -54, 8.5), (-88, -30, 5.5), (-92, -11, 5)]; hd2 = [(-60, -114, 30), (-44, -82, 17), (-52, -54, 8.5), (-44, -30, 5.5), (-40, -11, 5)]
    else:
        fr = [(46, -114, 25), (78, -92, 13), (112, -92, 8), (136, -78, 5.5), (152, -68, 5)]; fr2 = [(42, -108, 22), (66, -78, 12), (92, -62, 7.5), (82, -42, 5), (72, -34, 5)]
        hd = [(-72, -118, 34), (-86, -84, 19), (-120, -66, 9), (-146, -44, 6), (-160, -30, 5)]; hd2 = [(-60, -114, 30), (-60, -78, 17), (-90, -52, 8.5), (-106, -26, 5.5), (-122, -18, 5)]
    y = lambda p: [(a, b + up, r) for a, b, r in p]
    body = y([(-88, -136, 22), (-70, -133, 33), (-38, -126, 34), (4, -120, 35), (42, -126, 36), (60, -146, 28)])
    neck = y([(44, -138, 34), (76, -172, 24), (100, -206, 16), (112, -222, 13)] if gait == 'walk' else [(44, -138, 34), (84, -162, 24), (118, -186, 16), (132, -196, 13)]); hx, hy = neck[-1][:2]
    face = [(hx - 2, hy + 1, 14), (hx + 16, hy + 14, 14), (hx + 36, hy + 36, 9), (hx + 48, hy + 51, 8), (hx + 51, hy + 55, 6)]
    if gait == 'run': face = [(hx - 2, hy + 1, 14), (hx + 18, hy + 8, 14), (hx + 44, hy + 23, 9), (hx + 59, hy + 33, 8), (hx + 63, hy + 36, 6)]
    whole = limb(body) + limb(neck) + limb(face)
    tl = ''.join(limb([(-104, -146 + up + i * 3, 5), (-126 - i * 5, -140 + up + i * 4 + (0 if gait == 'walk' else -8), 8), ((-140 if gait == 'walk' else -178) - i * 6, (-96 if gait == 'walk' else -136) + up + i * 6, 7), ((-138 if gait == 'walk' else -226) - i * 7, (-44 if gait == 'walk' else -112) + up + i * 9, .5)], 4) for i in range(4))
    mn = ''
    for i, (x, yy, r, a) in enumerate(along(neck + [], 5)[2:]):
        L = rnd.uniform(24, 38) * (1.35 if gait == 'run' else 1); px, py = x + r * math.sin(a), yy - r * math.cos(a)
        mn += limb([(px + 4, py + 5, 4), (px - L * .4, py - 3 + (4 if gait == 'walk' else 0), 5), (px - L, py + (14 if gait == 'walk' else 3) + rnd.uniform(-4, 5), .5)], 3)
    cut = lambda pts, col: P(col, limb(y(pts), 3))
    g = ''.join(cut([(-92 + i * 9, -98 + i * .6, .4), (-84 + i * 11, -100 + (i % 3), 2.6), (-70 + i * 12, -96, .4)], dk) for i in range(12)) + cut([(-86, -156, .4), (-60, -158, 3), (-20, -150, 3), (20, -148, .4)], lt) + cut([(22, -150, .4), (34, -124, 3), (30, -98, .4)], dk) + cut([(34, -154, .4), (48, -130, 3), (46, -100, .4)], dk)
    ear = P(c, f'M{hx-14} {hy-6}Q{hx-14} {hy-24} {hx-4} {hy-32}Q{hx+3} {hy-18} {hx} {hy-8}Z')
    fire = ''
    if flame:
        s = along(body[:-1] + neck, 4)
        for i, (x, yy, r, a) in enumerate(s):
            L = rnd.uniform(34, 70); px, py = x + r * .8 * math.sin(a), yy - r * .8 * math.cos(a); fire += limb([(px, py + 6, 12), (px - L * .35, py - L * .35, 10), (px - L * .5, py - L * .75, 5), (px - L * 1.1, py - L, .5)], 3)
        fire = P('#d23a0c', fire)
    return (fire + leg(fr2, far) + leg(hd2, far) + P(mane, tl) + f'<clipPath id="{n}"><path d="{whole}"/></clipPath>{P(c, whole)}<g clip-path="url(#{n})">{g}</g>' + leg(hd, c) + leg(fr, c)
            + P(mane, mn) + ear + P(mane, limb([(hx - 6, hy - 14, 4), (hx + 10, hy - 2, 4), (hx + 16, hy + 14, .5)])) + f'<circle cx="{f(hx+15)}" cy="{f(hy+9)}" r="2.600" fill="{"#0c0508" if k is not BLACK else "#e9e6ff"}"/>' + P(dk, limb([(face[-2][0] + 3, face[-2][1] - 3, 1), (face[-2][0] + 5, face[-2][1], 2)])) + P(dk, limb([(hx - 6, hy + 14, .4), (hx + 2, hy + 26, 2), (hx + 16, hy + 30, .4)])))


def chariot(c, rim, k):
    """A chariot behind its horse, both facing right."""
    sp = ''.join(f'<path stroke="{rim}" stroke-width="4" d="M0 0L{f(34*math.cos(i*math.pi/4))} {f(34*math.sin(i*math.pi/4))}"/>' for i in range(8))
    return (P(rim, limb([(-190, -66, 4), (-120, -84, 3.500), (-20, -112, 3)])) + P(c, 'M-282 -56L-268 -132Q-262 -144 -250 -136Q-232 -100 -196 -104Q-184 -142 -170 -138L-176 -56Z') + P(rim, 'M-282 -56h106v-9h-106zM-271 -118L-268 -132Q-262 -144 -250 -136L-244 -125Q-258 -132 -271 -118Z')
            + f'<g transform="translate(-228 -40)"><circle r="37" fill="none" stroke="{rim}" stroke-width="7"/>{sp}<circle r="8" fill="{rim}"/></g>' + horse(k))


def myrtle(seed, leaf, light, flower='#f6efe0', L=250, bend=40, n=15):
    """A branch of myrtle rising from 0,0: small pointed leaves in pairs, and white flowers."""
    r = random.Random(seed); st = [(0, 0, 5), (bend * .3, -L * .4, 3.6), (bend, -L * .8, 2.2), (bend * 1.5, -L, .8)]; s = along(st, 14); a_, b_, fl = '', '', ''
    for i in range(1, n + 1):
        x, y, _, a = s[round(i / (n + .3) * (len(s) - 1))]; k = 40 * (1.12 - .55 * i / n) * L / 250
        for sg in (-1, 1):
            w = a + sg * r.uniform(.75, 1.05); ux, uy = math.cos(w), math.sin(w); ex, ey = x + ux * k, y + uy * k; px, py = -uy * k * .24, ux * k * .24; hx, hy = x + ux * k * .4, y + uy * k * .4
            a_ += f'M{f(x)} {f(y)}Q{f(hx+px*2)} {f(hy+py*2)} {f(ex)} {f(ey)}Q{f(hx-px*2)} {f(hy-py*2)} {f(x)} {f(y)}Z'; b_ += f'M{f(x+ux*4)} {f(y+uy*4)}Q{f(hx+px*1.500)} {f(hy+py*1.500)} {f(ex)} {f(ey)}L{f(x+ux*4)} {f(y+uy*4)}Z'
        if i % 3 == 1 and i > 2:
            w = a + r.choice((-1, 1)) * .8; cx, cy = x + math.cos(w) * k * .75, y + math.sin(w) * k * .75; q = k * .2
            fl += ''.join(f'<ellipse cx="{f(cx+q*math.cos(t))}" cy="{f(cy+q*math.sin(t))}" rx="{f(q*.72)}" ry="{f(q*.72)}"/>' for t in [i + j * math.tau / 5 for j in range(5)]) + f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(q*.5)}" fill="#e8b84a"/>'
    return P(leaf, limb(st), a_) + P(light, b_) + f'<g fill="{flower}">{fl}</g>'
