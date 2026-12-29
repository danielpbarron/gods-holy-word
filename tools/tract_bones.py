"""The drawings of the tract design "The valley of dry bones" (tools/tracts.py, and its QR code in tools/tract_codes.py), as X-ray films of Ezekiel 37: the valley
full of very dry bones (37:1-2), bone to its bone (37:7), sinews, flesh and skin coming over them (37:8), the breath from the four winds (37:9), and an exceedingly
great army standing upon their feet (37:10). Our own drawings."""
from tract_kit import *
import itertools
_n = itertools.count()
FILM, DEEP, HAZE, MID, PALE, WHITE, BOX = '#050c14', '#0a1a29', '#1d3a50', '#5f8aa3', '#b9d6e4', '#f1fafd', '#dcecf3'
def bone(d, o=.92, w=2.2): return f'<path d="{d}" fill="{PALE}" fill-opacity="{o*.62:.2f}" stroke="{WHITE}" stroke-width="{w}" stroke-opacity="{o}" stroke-linejoin="round"/>'
def ln(d, w, o=.8, c=PALE): return L(d, c, w, f'opacity="{o}"')
def shaft(x0, y0, x1, y1, r, a=1.9, b=1.7, nub=2):
    """A long bone from one end to the other: dense at its edges, clearer in the middle."""
    n = math.hypot(x1 - x0, y1 - y0); t = math.degrees(math.atan2(y1 - y0, x1 - x0)); A, Q = r * a, r * b
    d = f'M0 {-A:.1f}C{A*.9:.1f} {-A:.1f} {A*1.1:.1f} {-r*.9:.1f} {A*2:.1f} {-r*.72:.1f}L{n-Q*2:.1f} {-r*.72:.1f}C{n-Q*1.1:.1f} {-r*.9:.1f} {n-Q*.9:.1f} {-Q:.1f} {n:.1f} {-Q:.1f}C{n+Q*.7:.1f} {-Q:.1f} {n+Q*.7:.1f} {-Q*.1:.1f} {n+Q*.2:.1f} 0C{n+Q*.7:.1f} {Q*.1:.1f} {n+Q*.7:.1f} {Q:.1f} {n:.1f} {Q:.1f}C{n-Q*.9:.1f} {Q:.1f} {n-Q*1.1:.1f} {r*.9:.1f} {n-Q*2:.1f} {r*.72:.1f}L{A*2:.1f} {r*.72:.1f}C{A*1.1:.1f} {r*.9:.1f} {A*.9:.1f} {A:.1f} 0 {A:.1f}C{-A*.7:.1f} {A:.1f} {-A*.7:.1f} {A*.1:.1f} {-A*.2:.1f} 0C{-A*.7:.1f} {-A*.1:.1f} {-A*.7:.1f} {-A:.1f} 0 {-A:.1f}Z'
    return f'<g transform="translate({f(x0)} {f(y0)}) rotate({t:.1f})">' + bone(d) + f'<path d="M{A*2.2:.1f} 0H{n-Q*2.2:.1f}" stroke="{FILM}" stroke-width="{r*.62:.1f}" stroke-opacity=".34" stroke-linecap="round"/></g>'
def skull(k=1, a=0, side=False):
    """A skull; about 60 high, centred on 0,0."""
    if side: s = bone('M-26 6C-34 -14 -24 -34 2 -34C24 -34 32 -20 30 -6L33 4L27 7L27 16L6 18L2 12C-8 14 -22 14 -26 6Z') + bone('M8 16L28 14L27 24C22 30 10 28 4 20L-4 6L4 4Z', .7) + B(FILM, 'M14 -10C20 -14 28 -10 27 -3C24 3 14 2 13 -4Z', x='opacity=".8"') + ln('M10 17L12 21M15 17L16 22M20 17V22M25 16V21', 1.6, .9, FILM) + ln('M-10 -30C-4 -18 -12 -10 -22 -8', 1.4, .5, WHITE)
    else: s = bone('M-24 -4C-32 -40 32 -40 24 -4C24 4 17 6 15 12L14 18H-14L-15 12C-17 6 -24 4 -24 -4Z') + bone('M-14 16C-15 30 -8 34 0 34C8 34 15 30 14 16L9 20H-9Z', .7) + ''.join(B(FILM, d, x='opacity=".82"') for d in ('M-17 -6C-14 -13 -4 -11 -4 -4C-5 3 -16 4 -17 -6Z', 'M17 -6C14 -13 4 -11 4 -4C5 3 16 4 17 -6Z', 'M0 2L4 11H-4Z')) + ln('M-10 17V23M-5 17V24M0 17V24M5 17V24M10 17V23', 1.5, .85, FILM)
    return turn(s, 0, 0, a, k)
def vert(k=1): return turn(bone('M-9 -5C-4 -3 4 -3 9 -5C7 -1 7 2 9 6C4 4 -4 4 -9 6C-7 2 -7 -1 -9 -5Z', w=1.6) + bone('M-9 -1L-17 -3L-16 1L-9 2ZM9 -1L17 -3L16 1L9 2Z', .7, 1.3), 0, 0, 0, k)
def ribs(n=9):
    """The chest: ribs, breastbone and shoulders; 0,0 at the neck."""
    b = ''
    for i in range(n): y = 8 + i * 11.500; w = (20, 29, 35, 39, 42, 43, 42, 39, 33, 26)[i]; dy = 13 + i * 1.6; b += ''.join(ln(f'M{s*5} {f(y)}C{s*w*.6:.1f} {f(y-8)} {s*w:.1f} {f(y-3)} {s*w:.1f} {f(y+dy*.7)}C{s*w:.1f} {f(y+dy*1.4)} {s*w*.62:.1f} {f(y+dy*1.7)} {s*(7 if i < 7 else w*.5):.1f} {f(y+dy*1.25)}', q, o, c) for s in (-1, 1) for q, o, c in ((5.2, .62, PALE), (1.4, .8, WHITE)))
    return b + bone('M-5 22C-8 20 -7 14 0 14C7 14 8 20 5 22L6 74C6 84 0 90 0 90C0 90 -6 84 -6 74Z', .5, 1.4) + ''.join(ln(f'M{s*4} 13C{s*18} 4 {s*32} 6 {s*46} 1', q, o, c) for s in (-1, 1) for q, o, c in ((6, .8, PALE), (1.6, .8, WHITE))) + ''.join(bone(f'M{s*28} 16C{s*36} 10 {s*46} 8 {s*50} 10L{s*46} 24L{s*36} 56C{s*30} 50 {s*27} 30 {s*28} 16Z', .42, 1.3) for s in (-1, 1))
def hips(): return bone('M0 14C-6 4 -14 2 -22 -4C-34 -16 -42 -12 -40 4C-39 18 -28 22 -22 28C-20 40 -14 46 -8 44C-4 42 -6 34 0 32C6 34 4 42 8 44C14 46 20 40 22 28C28 22 39 18 40 4C42 -12 34 -16 22 -4C14 2 6 4 0 14Z', .8, 2) + bone('M-9 -4H9L6 18L0 28L-6 18Z', .7, 1.4) + ''.join(B(FILM, f'M{s*15} 28C{s*10} 26 {s*8} 34 {s*11} 39C{s*17} 40 {s*19} 32 {s*15} 28Z', x='opacity=".7"') for s in (-1, 1))
def hand(s=1, o=1):
    """The bones of a hand, open, its wrist at 0,0 and its fingers up; 100 high. o: how far the bones still are from each other."""
    r = random.Random(4); b = ''.join(bone(f'M{x-4.5} {y}C{x-5} {y-7} {x+5} {y-7} {x+4.5} {y}C{x+5} {y+5} {x-5} {y+5} {x-4.5} {y}Z', .8, 1.4) for x, y in ((-10, -4), (-2, -5), (6, -4), (13, -7), (-11, -13), (-3, -15), (6, -14), (14, -16)))
    for x, ang, q in ((-15, -21, (24, 13, 8, 6)), (-6, -8, (29, 18, 11, 7)), (3, 2, (29, 20, 13, 8)), (11, 11, (26, 18, 11, 7)), (20, 48, (20, 15, 10))):
        t = math.radians(ang); y = -20 if ang != 48 else -12; d = 0; px, py = x, y
        for k, n in enumerate(q): g = d + (3.4 if k else 1) * o; b += shaft(px + math.sin(t) * g, py - math.cos(t) * g, px + math.sin(t) * (g + n - 2), py - math.cos(t) * (g + n - 2), 2.6 - k * .3, 1.5, 1.4); d = g + n
    return f'<g transform="scale({s} 1)">{b}</g>'
def arm(x, y, a, b, s=1, up=0):
    """Upper arm, forearm and hand from the shoulder x,y; a and b: how the two parts turn, 0 straight down."""
    p = lambda q, n: (math.sin(math.radians(q)) * n, math.cos(math.radians(q)) * n); u, v = p(a, 62), p(b, 54); e = (x + u[0], y + u[1]); w = (e[0] + v[0], e[1] + v[1])
    return shaft(x, y, *e, 4) + shaft(e[0] - 3 * s, e[1] + 6, w[0] - 4, w[1], 2.7, 1.7, 1.6) + shaft(e[0] + 3 * s, e[1] + 6, w[0] + 4, w[1], 2.4, 1.5, 1.9) + turn(hand(s, .4), w[0] + v[0] * .06, w[1] + v[1] * .06, 180 - b, .52)
def leg(x, y, a, b): p = lambda q, n: (math.sin(math.radians(q)) * n, math.cos(math.radians(q)) * n); u, v = p(a, 84), p(b, 78); k = (x + u[0], y + u[1]); w = (k[0] + v[0], k[1] + v[1]); g = 1 if x > 0 else -1; return shaft(x, y, *k, 5.2) + shaft(k[0] - 2 * g, k[1] + 13, w[0] - 2 * g, w[1], 4.4, 1.9, 1.5) + shaft(k[0] + 7 * g, k[1] + 17, w[0] + 6 * g, w[1] + 2, 2, 1.6, 1.8) + C(k[0], k[1] + 4, 5, PALE, x_='opacity=".7"') + bone(f'M{f(w[0]-7)} {f(w[1]+6)}H{f(w[0]+7)}L{f(w[0]+g*10+4)} {f(w[1]+15)}L{f(w[0]+g*10-6)} {f(w[1]+16)}L{f(w[0]-7)} {f(w[1]+13)}Z', .8, 1.5)
FLESH = 'M-15 -330C-20 -372 20 -372 15 -330C14 -318 10 -314 11 -306C30 -300 54 -300 62 -286C76 -262 84 -210 96 -160C98 -148 82 -144 78 -156L52 -230C48 -200 46 -176 50 -156L66 -4H-66L-50 -156C-46 -176 -48 -200 -52 -230L-78 -156C-82 -144 -98 -148 -96 -160C-84 -210 -76 -262 -62 -286C-54 -300 -30 -300 -11 -306C-10 -314 -14 -318 -15 -330Z'
def flesh(o=.3, d=FLESH): i = f'bf{next(_n)}'; return f'<g fill="none" stroke="{MID}" stroke-linejoin="round" opacity="{o}">' + ''.join(f'<path stroke-width="{w}" stroke-opacity=".34" d="{d}"/>' for w in (15, 8)) + f'<path fill="{MID}" fill-opacity=".5" stroke-width="2.500" stroke-opacity=".9" d="{d}"/></g>'
def standing(o=0, a=(-13, 13)):
    """A man on his feet, 350 high, on 0,0; o: how much of his flesh and clothing the film shows."""
    b = flesh(o) + ''.join(L(d, MID, 2, f'opacity="{o*.8:.2f}"') for d in ('M-50 -156Q0 -146 50 -156M-34 -140L-44 -10M0 -140V-8M34 -140L44 -10M-20 -300Q0 -284 20 -300',)) if o else ''
    b += ''.join(turn(vert(.8), 0, y, 0, 1) for y in range(-316, -298, 9)) + ''.join(turn(vert(1), 0, y, 0, 1) for y in range(-296, -186, 11)) + turn(skull(.86), 0, -340, 0, 1)
    return b + turn(ribs(), 0, -304, 0, 1) + turn(hips(), 0, -184, 0, .84) + leg(-24, -160, -3, 0) + leg(24, -160, 3, 0) + arm(-46, -298, a[0], a[0] - 4, -1) + arm(46, -298, a[1], a[1] + 4, 1)
def film(x0=-900, x1=1800, y0=0, y1=342, seed=1, c0=FILM, c1=DEEP):
    """The film: nearly black, clouded and grained, with the light of the box at its edges."""
    i = f'bg{next(_n)}'; r = random.Random(seed); return lin(i, ((0, c0), (.5, c1), (1, c0)), x0, y0, x0 + (x1 - x0) * .12, y1) + R(x0, y0, x1 - x0, y1 - y0, f'url(#{i})') + ''.join(f'<ellipse cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" rx="{r.uniform(90,300):.0f}" ry="{r.uniform(30,110):.0f}" fill="{r.choice((HAZE,MID))}" opacity="{r.uniform(.04,.1):.2f}"/>' for _ in range(int((x1 - x0) / 60)))
def clips(x0=-900, x1=1800, y=0, st=450, off=0): return ''.join(R(x - 46, y - 4, 92, 20, '#9fb4bf') + R(x - 46, y + 12, 92, 5, '#6d8390') + C(x - 30, y + 8, 3.4, '#4a5f6b') + C(x + 30, y + 8, 3.4, '#4a5f6b') for x in range(x0 + off, x1 + 1, st))
used = lambda i, s: (f'<defs><g id="{i}">{s}</g></defs>', lambda x, y, k=1, g=1, a=0: f'<use href="#{i}" transform="translate({f(x)} {f(y)})' + (f' rotate({f(a)})' if a else '') + (f' scale({k*g:.2f} {k})' if k != 1 or g != 1 else '') + '"/>')
def loose(i):
    """The bones by themselves, to lie about in the valley."""
    q = [shaft(-56, 0, 56, 0, 6), shaft(-40, 0, 40, 0, 4.6, 1.7, 2), skull(1.05), skull(1.05, side=True), turn(ribs(), 0, -50, 0, .9), turn(hips(), 0, -10, 0, 1), turn(hand(1, .8), 0, 44, 0, .95), ''.join(turn(vert(1.2), x, abs(x) * .16, 90 + x * .3, 1) for x in range(-48, 49, 14)), ln('M-44 14C-30 -18 24 -26 46 8', 7) + ln('M-44 14C-30 -18 24 -26 46 8', 1.6, .8, WHITE)]
    d = ''; fs = []
    for k, s in enumerate(q): e, F = used(f'{i}{k}', s); d += e; fs.append(F)
    return d, fs
def strewn(fs, seed, x0, x1, rows, k0=1):
    r = random.Random(seed); return ''.join(r.choice(fs)(x + r.uniform(-16, 16), y + r.uniform(-9, 9), round(k * r.uniform(.86, 1.12) * k0, 2), r.choice((1, -1)), r.randint(-180, 180)) for y, k, st in rows for x in range(int(x0 + (y * 7) % st), int(x1), int(st)))
def cover(x0=-1300, x1=2300, y0=-900):
    b = film(x0, x1, y0, 720, 3) + glow('bcg', 450, 330, 520, '#2f6079', .8); d, fs = loose('bcl'); s, S_ = used('bcs', standing(.9)); t, S2 = used('bct', standing(.5, (-16, 16))); b += d + s + t
    b += dim(''.join(S2(x, 520, .62) for x in range(-1260, 2300, 92) if not 200 < x < 700), .5) + dim(''.join(S_(x, 566, .92) for x in (120, -60, -240, -420, -610, -800, -990, -1190, 780, 960, 1140, 1330, 1520, 1710, 1900, 2100)), .72)
    b += strewn(fs, 5, x0, x1, ((566, .62, 62), (602, .84, 84), (650, 1.1, 112)))
    b += put(standing(1, (-15, 15)), 450, 616, 1.6).replace('stroke-opacity="0.92"', 'stroke-opacity="1"')
    return b + ''.join(F(x, y, k, 1, a) for F, x, y, k, a in ((fs[0], 246, 250, .9, -40), (fs[1], 656, 236, .9, 48), (fs[6], 232, 400, .7, -28), (fs[2], 668, 372, .62, 24), (fs[8], 250, 140, .7, 30), (fs[7], 652, 130, .7, -30)))
def one():
    """The valley was full of bones, and behold, they were very dry."""
    d, fs = loose('b1l'); return film(seed=11) + B(HAZE, 'M-900 96C-500 60 -200 130 180 104S560 58 900 100S1500 70 1800 96V0H-900Z', x='opacity=".5"') + d + dim(strewn(fs, 12, -920, 1830, ((112, .5, 48), (150, .66, 62))), .6) + strewn(fs, 13, -920, 1830, ((206, .9, 88), (268, 1.12, 108), (330, 1.3, 126))) + clips(off=0)
def two():
    """And the bones came together, bone to its bone."""
    h = lambda o: shaft(-13, 74, -8, 8, 5.4, 1.9, 1.6) + shaft(11, 76, 9, 6, 4.8, 1.5, 2.1) + turn(hand(1, o), 0, 0, 0, 1.12); b = film(seed=21); r = random.Random(23)
    d, H1 = used('b2a', h(2.6)); e, H2 = used('b2b', h(.5)); b += d + e + ''.join(H1(x, 216, 1.62) for x in (450, -210, 1110, -870, 1770)) + ''.join(H2(x, 216, 1.62, -1) for x in (120, 780, -540, 1440))
    return b + dim(ln('M330 60q-16 -18 -40 -10M570 58q18 -20 42 -10M344 236q-26 2 -34 24M560 236q26 2 34 24', 2.4, .8), .8) + clips(off=225)
def spine():
    b = film(y1=182, seed=31); d, V = used('b3v', turn(vert(2.6), 0, 0, 90)); b += d
    return b + ''.join(V(x, 91 + 16 * math.sin(x / 210), 1, 1, math.degrees(math.atan(16 / 210 * math.cos(x / 210)))) for x in range(-900, 1830, 33))
def three():
    """Sinews upon them, and flesh came up, and skin covered them over; and the breath came into them."""
    b = film(seed=41); r = random.Random(42)
    base = ''.join(turn(vert(1.1), 0, y, 0, 1) for y in range(-24, 130, 12)) + ribs(10); d, B0 = used('b4a', base)
    sinew = ''.join(ln(f'M{s*8} {y}C{s*24} {y-7} {s*38} {y+2} {s*50} {y-12}', 1.8, .75, '#d6e8f0') for s in (-1, 1) for y in range(16, 108, 10)) + ln('M-46 2C-54 24 -58 60 -62 110M46 2C54 24 58 60 62 110', 4, .5)
    skin = flesh(.8, 'M-14 -60C-14 -40 -10 -34 -12 -26C-34 -18 -62 -18 -70 2C-80 34 -84 90 -90 150H90C84 90 80 34 70 2C62 -18 34 -18 12 -26C10 -34 14 -40 14 -60Z')
    air = ''.join(B(WHITE, f'M{s*8} 26C{s*20} 8 {s*36} 24 {s*38} 60C{s*40} 92 {s*34} 104 {s*22} 98C{s*12} 94 {s*8} 84 {s*8} 26Z', x='opacity=".5"') for s in (-1, 1)) + ln('M0 -40V24M0 24L-14 42M0 24L14 42M-14 42l-10 14M-14 42l-2 18M14 42l10 14M14 42l2 18', 3, .9, WHITE)
    e, B1 = used('b4b', base.replace(base, '<use href="#b4a"/>') + sinew); g, B2 = used('b4c', skin + '<use href="#b4b"/>'); h, B3 = used('b4d', '<use href="#b4c"/>' + air); b += d + e + g + h
    b += ''.join((B0, B1, B2, B3)[i % 4](x, 104, 1.36) for i, x in enumerate(range(-862 + 28, 1840, 128)))
    return b + clips(off=0)
def winds():
    """Come from the four winds, breath."""
    b = film(y1=182, seed=51); r = random.Random(52); d = ''
    for x in range(-960, 1830, 150):
        for g, y in ((1, 40), (-1, 140)): z = x + (75 if g < 0 else 0); d += f'M{z} {y}h{70*g}c{34*g} 0 {40*g} -30 {18*g} -34c{-18*g} -2 {-22*g} 18 {-8*g} 20M{z-24*g} {y+14}h{104*g}M{z+6*g} {y+26}h{66*g}c{26*g} 0 {28*g} 22 {12*g} 24c{-12*g} 0 {-14*g} -12 {-5*g} -14'
    return b + ln(d, 9, .2, MID) + ln(d, 3.2, .95, PALE)
def four():
    """And they lived, and stood upon their feet, an exceedingly great army."""
    b = film(seed=61) + glow('b6g', 450, 120, 700, '#2f6079', .7); s, S_ = used('b6s', standing(.95)); b += s
    return b + ''.join(dim(''.join(S_(x + (17 if i % 2 else 0), y, k) for x in range(-930, 1840, st)), o) for i, (y, k, st, o) in enumerate(((150, .34, 44, .45), (196, .47, 60, .6), (258, .64, 80, .8), (344, .88, 108, 1)))) + clips(off=225)
