"""The drawings of the tract design "The great white throne" (tools/tracts.py, and its QR code in tools/tract_codes.py), so full of light that little else is left to see,
Revelation 20: the dead, the great and the small, standing before the throne (20:11-12), the earth and the heaven fleeing (20:11), the books opened, and the book of the life
(20:12), the sea, the Death and the Hades giving up the dead (20:13), the gates of these two cast down (20:14), and the lake of the fire (20:14-15), the only color on the
page. The throne and the one sitting upon it are not drawn: there is only light. Our own drawings."""
from tract_kit import *
W, A, G, D, K = '#ffffff', '#dbe2e9', '#bcc6d0', '#8592a0', '#56616d'
RED, ORG, YEL, DEEP = '#c4260e', '#f0641a', '#ffc247', '#5c0d05'
used = lambda i, s: (f'<defs><g id="{i}">{s}</g></defs>', lambda x, y, k=1, g=1, a=0: f'<use href="#{i}" transform="translate({f(x)} {f(y)})' + (f' rotate({f(a)})' if a else '') + (f' scale({k*g:.2f} {k})' if k != 1 or g != 1 else '') + '"/>')
def light(i, x, y, r, c=A, x0=-900, x1=1800, y0=0, y1=342, o=1):
    """Light, and what little is not yet white around it."""
    return R(x0, y0, x1 - x0, y1 - y0, c) + rad(i, x, y, r, ((0, W), (.34, W), (.7, (W, .72)), (1, (W, 0)))) + C(x, y, r, f'url(#{i})') + rays(x, y, r * 1.25, 90, W, .45 * o, .02, math.tau + .02, .34, 40)
def tones(): return box('tR', ((0, '#eef2f5'), (.4, '#c2ccd6'), (1, '#8390a0'))) + box('tC', ((0, W), (.5, '#dfe6ec'), (1, '#a4b0bc'))) + box('tS', ((0, '#e3e9ee'), (.12, W), (.88, W), (1, '#dde4ea')), 1, 0) + box('tO', ((0, '#8f9caa'), (.35, W), (1, '#7f8c9a')), 1, 0)
CROWN = B('#f4f7f9', 'M-10.500 -91L-12 -106L-5.500 -99L0 -109L5.500 -99L12 -106L10.500 -91Q0 -87 -10.500 -91Z', 1.4, D)
def folk(p):
    """The great and the small, seen from behind; their backs are the shaded side."""
    m = lambda cloth, arms, x='': person('url(#tR)', '#b4bfca', cloth, arms=arms, fold='#74818f', w=1.7, e=W, hair='#8d99a6') + x
    q = [m('url(#tC)', (12, 12)), m(None, (8, 10)), m('url(#tC)', (10, 14), CROWN), m(None, (24, 8)), m('url(#tC)', (8, 8), B('url(#tC)', 'M-10 -89C-12 -106 12 -106 10 -89C14 -70 17 -52 16 -40Q0 -34 -16 -40C-17 -52 -14 -70 -10 -89Z', 1.7, W) + L('M-5 -86Q-8 -62 -8 -42M5 -86Q8 -62 8 -42', '#a4b0bc', 1.3))]
    d, F = '', []
    for k, s in enumerate(q): e, g = used(f'{p}{k}', s); d += e; F.append(g)
    return d, F
def crowd(F, rows, x0, x1, seed=1):
    """rows: where the feet are, the size, how much is left of them in the light, the space between."""
    r = random.Random(seed); b = ''
    for y, k, o, step in rows:
        n = int((x1 - x0) / step) + 2; s = ''
        for i in range(n):
            t = r.choice((0, 0, 1, 1, 2, 3, 4, 4)); u = k * (r.uniform(.5, .64) if t != 2 and r.random() < .17 else r.uniform(.93, 1.09)); s += F[t](x0 + i * step + r.uniform(-.2, .2) * step, y + r.uniform(-.05, .05) * 60 * k, round(u, 2), r.choice((1, -1)))
        b += f'<g opacity="{o}">{s}</g>'
    return b
def scroll(w=120, h=76, cols=2, n=6, seed=1, lw=2):
    """An opened book: a sheet between its two rods. The writing is only strokes, no letters."""
    r = random.Random(seed); v = h * .05; b = B('url(#tS)', f'M{-w/2:.0f} {-h/2:.0f}C{-w/4:.0f} {-h/2-v:.0f} {w/4:.0f} {-h/2+v:.0f} {w/2:.0f} {-h/2:.0f}V{h/2:.0f}C{w/4:.0f} {h/2+v:.0f} {-w/4:.0f} {h/2-v:.0f} {-w/2:.0f} {h/2:.0f}Z', lw * .7, D); c = (w - 34) / cols
    for j in range(cols):
        x = -w / 2 + 17 + c * j + c * .07; b += L(''.join(f'M{f(x)} {f(-h*.36 + i*h*.72/(n-1))}H{f(x + c*.86*(r.uniform(.5, .8) if i == n-1 else r.uniform(.9, 1)))}' for i in range(n)), K, lw * .62, f'stroke-dasharray="{" ".join(f(q) for q in (r.uniform(5, 11)*lw*.62 if t % 2 == 0 else 2.6*lw*.62 for t in range(14)))}" style="stroke-linecap:butt" opacity=".8"')
    for g in (-1, 1): b += L(f'M{g*w/2:.0f} {-h/2-h*.16:.0f}V{h/2+h*.16:.0f}', D, lw * 2.2) + C(g * w / 2, -h / 2 - h * .17, lw * 2, W, lw * .6, D) + C(g * w / 2, h / 2 + h * .17, lw * 2, W, lw * .6, D) + f'<rect x="{g*w/2-w*.045:.1f}" y="{-h/2-2:.1f}" width="{w*.09:.1f}" height="{h+4:.1f}" rx="{w*.03:.1f}" fill="url(#tO)" stroke="{D}" stroke-width="{lw*.6:.1f}"/>'
    return b
def cover(x0=-1300, x1=2300, y0=-900):
    d, F = folk('tm'); b = tones() + light('tLc', 450, 60, 900, '#c9d3dc', x0, x1, y0, 720) + d; s = ''
    for i, (x, y, k, a) in enumerate(((212, 222, .74, -10), (316, 180, .82, -5), (584, 180, .82, 5), (688, 222, .74, 10), (112, 272, .7, -14), (788, 272, .7, 14), (0, 316, .66, -16), (900, 316, .66, 16))): s += turn(scroll(116, 72, 2, 6, i + 3, 1.7), x, y, a, k)
    b += dim(s, .86) + C(450, 158, 90, W, x_='opacity=".8"') + put(scroll(150, 92, 2, 7, 40, 2), 450, 158, 1)
    return b + crowd(F, ((318, .5, .3, 27), (358, .7, .44, 38), (414, .98, .6, 52), (496, 1.4, .78, 74), (614, 1.95, .92, 102), (770, 2.7, 1, 146)), x0, x1, 7)
PEAKS = ('M0 0L46 -66L62 -52L104 -112L128 -78L146 -92L196 -26L214 0L150 14L96 4L40 16Z', 'M0 0L38 -44L58 -36L92 -88L120 -50L170 0L118 12L60 6Z', 'M0 0L60 -96L86 -58L112 -74L150 -18L176 0L122 16L70 6L30 14Z')
SNOW = ('M104 -112L128 -78L116 -72L106 -80L96 -70L86 -87Z', 'M92 -88L112 -61L100 -58L90 -66L80 -56L74 -61Z', 'M60 -96L77 -71L66 -66L58 -74L47 -62L42 -67Z')
def flee(kind, r):
    """A piece of the earth or of the heaven, driven off to the right, with the lines of its flight behind it."""
    tail = lambda ys, a, z: L(''.join(f'M{f(-a - r.uniform(0, 14))} {y}H{f(-z * r.uniform(.7, 1.2))}' for y in ys), D, 1.5, 'opacity=".7"')
    if kind < 3: return tail((4, -10, -26, -44, -62), 2, 120) + f'<g transform="skewX(-24)">' + B('url(#tR)', PEAKS[kind], 1.8, K) + B(W, SNOW[kind], 1.2, D) + L('M58 -30L70 -4M112 -44L104 -8M136 -40L150 -10M30 -22L36 -2', D, 1.6) + '</g>'
    if kind == 3: return tail((-5, 0, 6), 18, 84) + B(W, 'M0 -18Q2.500 -2.500 18 0Q2.500 2.500 0 18Q-2.500 2.500 -18 0Q-2.500 -2.500 0 -18Z', 1.6, K)
    if kind == 4: return tail((-20, -8, 5, 18), 30, 130) + C(0, 0, 28, W, 1.8, K) + B(G, 'M6 -27A28 28 0 0 1 6 27A38 38 0 0 0 6 -27Z', 1.2, D) + ''.join(C(x, y, q, 'none', 1.3, G) for x, y, q in ((-9, -8, 5), (-5, 10, 3.4), (-16, 5, 2.6)))
    if kind == 5: return tail((-20, -8, 5, 18), 38, 130) + rays(0, 0, 44, 16, G, 1, fat=.42, r0=33) + C(0, 0, 28, W, 1.8, K)
    return tail((2, -8, 12), 4, 100) + B(G, 'M0 0L42 -10L98 -6L150 2L128 18L96 14L78 30L44 16L18 20Z', 1.8, K) + ''.join(f'<g transform="translate({x} -5) skewX(-20) scale({k})">' + L('M0 0V-10', K, 4) + ''.join(B('url(#tR)', f'M{-w} {-y}L0 {-y-26}L{w} {-y}Q0 {-y-7} {-w} {-y}Z', 1.4, K) for w, y in ((16, 8), (13, 24), (9.5, 39))) + '</g>' for x, k in ((32, .82), (92, .9), (60, 1.12)))
def one():
    """From whose face the earth and the heaven fled. And no place was found for them."""
    b = tones() + light('tL1', 450, 160, 720, '#c6d1da')
    for g, sd in ((-1, 5), (1, 11)):
        r = random.Random(sd); s = L(''.join(f'M{f(u)} {f(y)}h{f(r.uniform(50, 260))}' for u, y in ((r.uniform(120, 1300), r.uniform(4, 338)) for _ in range(120))), G, 1.3); q = [(128, 60, .62, 3), (176, 124, .6, 3), (108, 178, .5, 3), (212, 26, .7, 3), (150, 236, .5, 6), (96, 300, .56, 1), (186, 332, .78, 0), (268, 84, 1, 4 if g < 0 else 5), (300, 200, .74, 3), (344, 264, .84, 2), (380, 30, .8, 3), (430, 150, .8, 3), (430, 332, 1, 1), (520, 70, .9, 3), (560, 230, .8, 6), (610, 334, 1.2, 0), (640, 130, .9, 3)] + [(680 + i * 74, (40, 250, 120, 330, 190)[i % 5], (.9, .9, 1, 1.24, .9)[i % 5], (3, 6, 3, i % 3, 3)[i % 5]) for i in range(10)]
        for u, y, k, t in q: s += put(flee(t, r), u, y, k)
        b += f'<g transform="translate(450 0) scale({g} 1)">{s}</g>'
    return b
def great():
    """The great and the small."""
    d, F = folk('tg'); r = random.Random(4); b = tones() + light('tL2', 450, -60, 760, '#cdd6df', y1=182) + d; s = ''; q = (4, 1, 2, 0, 3, 4, 0, 1)
    b += dim(''.join(F[q[(i * 3 + 1) % 8]](x + 26, 158, round(1.02 * r.uniform(.94, 1.06), 2)) for i, x in enumerate(range(-900, 1801, 56))), .42)
    for i, x in enumerate(range(-890, 1801, 84)): t = q[i % 8]; s += F[t](x, 212, round((.78 if i % 8 in (1, 6) else 1.72) * r.uniform(.96, 1.04), 2), 1 if i % 2 else -1)
    return b + s
def two():
    """And they opened books. And another book was opened, which is the book of the life."""
    b = tones() + light('tL3', 450, 150, 700, '#c6d1db'); s = ''
    for i, (x, y, k, a) in enumerate(((172, 92, .92, -9), (728, 92, .92, 9), (126, 218, 1.1, -5), (774, 218, 1.1, 5), (-34, 98, .96, -8), (934, 98, .96, 8), (-128, 232, 1.12, -4), (1028, 232, 1.12, 4), (-244, 108, .98, -8), (1144, 108, .98, 8), (-376, 236, 1.12, -4), (1276, 236, 1.12, 4), (-520, 108, 1, -7), (1420, 108, 1, 7), (-650, 238, 1.14, -4), (1550, 238, 1.14, 4), (-800, 110, 1, -7), (1700, 110, 1, 7))): s += turn(scroll(180, 100, 3, 7, i + 2, 2), x, y, a, k)
    return b + dim(s, .72) + rad('tLb', 450, 176, 214, ((0, W), (.72, (W, .95)), (1, (W, 0)))) + C(450, 176, 214, 'url(#tLb)') + rays(450, 176, 226, 60, W, .8, fat=.4, r0=100) + put(scroll(300, 196, 3, 10, 77, 3), 450, 176, 1)
def gate(open_=True):
    """An arched gate of two leaves with its bars, standing open or shut; on 0,0, 198 high."""
    ar = lambda w: f'M{-w} 0V-118A{w} {w} 0 0 1 {w} -118V0Z'
    b = B(G, ar(80), 2.2, K) + L(''.join(f'M{x} {-y}h24' for x in (-80, 56) for y in (30, 60, 90, 118)) + ''.join(f'M{f(56*math.cos(a))} {f(-118-56*math.sin(a))}L{f(80*math.cos(a))} {f(-118-80*math.sin(a))}' for a in (math.pi * j / 9 for j in range(1, 9))), K, 1.4) + B('#5f6b78', ar(56), 1.6, K)
    if open_: return b + ''.join(f'<g transform="scale({g} 1)">' + B('#b3bec9', 'M56 0L104 16V-186Q66 -174 56 -118Z', 2, K) + L('M57 -30L103 -20M57 -72L103 -72M57 -112L103 -128', K, 5) + L('M72 5V-150M88 10V-172', K, 1.2) + '</g>' for g in (1, -1))
    return b + ''.join(f'<g transform="scale({g} 1)">' + B('#b3bec9', 'M1 0H56V-118A56 56 0 0 1 1 -173Z', 2, K) + L('M4 -30H53M4 -76H53M4 -122H53', K, 5) + L('M19 0V-170M37 0V-160', K, 1.2) + ''.join(C(x, -y, 2.2, W) for x in (10, 28, 46) for y in (30, 76, 122)) + '</g>' for g in (1, -1)) + L('M-46 -98H46', K, 9) + L('M-46 -98H46', A, 5)
def sea(y, amp, seed, c, x0=-900, x1=1800, step=90):
    r = random.Random(seed); d = f'M{x0-step} {y}'; x = x0 - step
    while x < x1: w = step * r.uniform(.72, 1.25); d += f'q{f(w*.5)} {f(amp*2*r.uniform(.8, 1.2))} {f(w)} 0'; x += w
    return B(c, d + f'V{y+400}H{x0-step}Z', 0) + L(d, K, 1.7) + f'<g transform="translate(9 7)">' + L(d, W, 2.6) + '</g>' + L(''.join(f'M{f(r.uniform(x0, x1))} {f(y + amp * 1.6 + r.uniform(6, 30))}q{f(step*.16)} {f(amp*.5)} {f(step*.34)} 0' for _ in range(int((x1 - x0) / step * 1.4))), D, 1.4)
def three():
    """And the sea gave up the dead who were in it, and the Death and the Hades gave up the dead who were in them."""
    d, F = folk('ts'); r = random.Random(9); b = tones() + light('tL4', 450, 26, 620, '#c3ced8') + d; e, g = used('tgt', gate()); b += e; sg = lambda x: g(x, 214, 1)
    b += sea(176, 5, 1, '#eef2f6', step=60)
    b += dim(''.join(F[(0, 1, 4, 3)[i % 4]](x, 214, .62, 1) for i, x in enumerate(range(272, 640, 41))), .5) + sea(196, 7, 2, '#e6ecf1', step=74)
    for x, z in ((40, -1), (860, 1), (-420, -1), (1320, 1)): b += B('#dfe6ec', f'M{x-210} 342C{x-190} 250 {x-150} 206 {x-90} 204H{x+90}C{x+150} 206 {x+190} 250 {x+210} 342Z', 2, D) + sg(x) + ''.join(F[t](x + u, v, k, 1) for u, v, k, t in ((-20, 222, .92, 1), (22, 228, 1, 0), (-54, 262, 1.24, 4), (6, 272, 1.36, 2), (58, 266, 1.2, 3)))
    b += dim(''.join(F[(4, 0, 1, 0, 2, 1)[i % 6]](x, 262 + (i % 2) * 6, .98, 1 if i % 2 else -1) for i, x in enumerate(range(240, 690, 68))), .78) + sea(232, 10, 3, '#dde5ec', step=88)
    b += ''.join(F[t](x, y, k, z) for x, y, k, t, z in ((306, 330, 1.42, 1, 1), (398, 344, 1.5, 4, 1), (500, 336, 1.46, 0, -1), (598, 342, 1.44, 2, 1), (-190, 336, 1.44, 0, 1), (1090, 336, 1.44, 4, 1), (-680, 336, 1.44, 1, 1), (1580, 336, 1.44, 0, 1), (204, 340, 1.36, 0, -1), (700, 340, 1.4, 1, -1))) + sea(292, 13, 4, '#d3dde6', step=104)
    return b + sea(326, 12, 5, '#c8d4de', step=96)
def cast():
    """And the Death and the Hades were cast into the lake of the fire."""
    b = tones() + lin('tK', ((0, '#eef2f5'), (.42, '#f7e3d6'), (.74, ORG), (1, RED)), 0, 0, 0, 182) + R(-900, 0, 2700, 182, 'url(#tK)'); e, g = used('tgk', gate(False)); b += e; r = random.Random(3)
    b += L(''.join(f'M{f(x)} {f(y)}v{f(-r.uniform(24, 70))}' for x, y in ((r.uniform(-900, 1800), r.uniform(20, 120)) for _ in range(120))), D, 1.2, 'opacity=".55"')
    for i, x in enumerate(range(-878, 1801, 222)): b += put(rock(11 + i % 3 * 4, i, '#a9b5c1', G, K, 1.4, K), x + 106, 40 + (i * 37) % 60, 1) + put(rock(9, i + 9, '#a9b5c1', G, K, 1.4, K), x + 130, 88, 1) + g(x, 164 + (i % 2) * 10, .86, 1, (-24, 18, -14, 27)[i % 4])
    return b + fire('tk1', 188, 48, seed=5)
def fire(p, y, h, x0=-900, x1=1800, seed=1, cs=(RED, ORG, YEL), per=9):
    """A line of fire: one length of it, repeated."""
    st = h * .5; r = random.Random(seed); s = ''.join(''.join(put(tongue(h * (1 - i * .24) * r.uniform(.7, 1.15), c, 1, r.random()), st * (j + r.uniform(-.25, .25) + i * .4), 0, 1) for j in range(per)) for i, c in enumerate(cs)); d, F = used(p, s)
    return d + ''.join(F(x0 + st * per * q, y) for q in range(int((x1 - x0) / st / per) + 2))
def lake(y0=92, y1=342, x0=-900, x1=1800, seed=6, big=1.05, n=9):
    """The lake of the fire: a burning surface, and flames standing on it."""
    r = random.Random(seed); b = lin('tF', ((0, YEL), (.07, ORG), (.3, '#dd3d10'), (.62, '#a91a08'), (1, DEEP)), 0, y0, 0, y1) + R(x0, y0, x1 - x0, y1 - y0, 'url(#tF)'); F = []
    for k in range(4):
        q = f'<ellipse cx="0" cy="-2" rx="72" ry="9" fill="{YEL}" opacity=".6"/>' + ''.join(put(tongue(h * r.uniform(.86, 1.14), c, r.uniform(.95, 1.25), r.random()), x + r.uniform(-7, 7), y, 1) for c, t in ((RED, ((-44, 62, 0), (-14, 104, 0), (20, 84, 0), (46, 54, 0))), (ORG, ((-30, 58, 1), (-4, 76, 1), (30, 58, 1))), (YEL, ((-14, 36, 2), (14, 44, 2)))) for x, h, y in t); d, u = used(f'tf{k}', q); b += d; F.append(u)
    for i in range(n):
        t = (i / (n - 1)) ** 1.55; y = y0 + 5 + (y1 - y0 + 16) * t; k = .2 + (big - .2) * t; m = int((x1 - x0) / (k * 200)) + 1; w = (x1 - x0) / m
        b += f'<path fill="{YEL}" opacity="{.75 - .3*t:.2f}" d="' + ''.join(f'M{f(x)} {f(z)}q{f(e*.5)} {f(-e*.045)} {f(e)} 0q{f(-e*.5)} {f(e*.045)} {f(-e)} 0Z' for x, z, e in ((r.uniform(x0, x1), y + r.uniform(-.1, .34) * 60 * k, r.uniform(50, 130) * k + 8) for _ in range(int(m * 1.5)))) + '"/>'
        b += ''.join(F[r.randrange(4)](x0 + w * (j + r.uniform(.12, .88)), y + r.uniform(-.12, .12) * 60 * k, round(k * r.uniform(.72, 1.2), 2), r.choice((1, -1))) for j in range(m))
    return b
def falls(k=0):
    """One falling, his limbs flung out; about 120 long, his middle on 0,0."""
    lm = lambda *q: B('#97a3b0', limb(list(q)), 1.7, W); b = lm((-6, 20, 8), (-22, 40, 6), (-15, 62, 4.4)) + lm((7, 20, 8), (25, 36, 6), (40, 54, 4.4)) if k == 0 else lm((-6, 20, 8), (-28, 32, 6), (-46, 44, 4.4)) + lm((6, 20, 8), (12, 44, 6), (28, 58, 4.4))
    b += (lm((-10, -30, 6), (-32, -42, 5), (-46, -64, 3.8)) + lm((10, -30, 6), (33, -36, 5), (54, -50, 3.8)) if k == 0 else lm((-10, -30, 6), (-34, -30, 5), (-52, -46, 3.8)) + lm((10, -30, 6), (26, -50, 5), (24, -74, 3.8)))
    return b + B('url(#tR)', 'M-13 -34C-17 -14 -19 8 -27 28Q-14 20 -4 31Q8 20 16 30Q22 22 29 24C19 6 17 -14 13 -34Q0 -41 -13 -34Z', 1.7, W) + L('M-6 -20L-10 18M5 -18L9 18', '#74818f', 1.6) + C(1, -48, 10, '#8d99a6', 1.7, W)
def four():
    """And if anyone was not found written in the book of the life, he was cast into the lake of the fire."""
    d, F = used('tq0', falls()); e, H = used('tq1', falls(1)); b = tones() + light('tL5', 450, -10, 560, '#dfe5ea') + lin('tH', ((0, (ORG, 0)), (1, (ORG, .75))), 0, 30, 0, 128) + R(-900, 30, 2700, 100, 'url(#tH)') + d + e + lake(128)
    for i, x in enumerate(range(-850, 1801, 104)): y, k, a = ((78, .56, 150), (40, .44, -62), (104, .66, 196), (52, .48, 98), (92, .6, -128))[i % 5]; b += L(f'M{x-12} {y-44}v-34M{x+4} {y-50}v-44M{x+16} {y-42}v-26', D, 1.4, 'opacity=".7"') + (F, H)[i % 2](x, y, k, 1 if i % 3 else -1, a)
    return b
