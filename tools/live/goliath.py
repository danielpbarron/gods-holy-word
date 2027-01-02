"""The QR code picture of holygods.org/tract/goliath/ in motion. Above, the giant's feet come down one after the other on both sides of David, who runs in with his sling
going round (1 Samuel 17:48). A sling as large as the whole picture goes round behind the title and the code, with the two armies standing on either side of it, "and slung and
struck the Philistine at his forehead ... and he fell upon his face to earth" (17:49); David runs, takes his sword and lifts it up, the Philistines flee, and Israel goes after
them (17:51-52). The title, the code, the address and the words never move."""
import math, random, re
import tract_codes as tc, tract_goliath as d
from tract_creatures import put
from common import D, FPS, T0, TOP, defs, go, left, one_shape, shown, soft, use, wave
NAME, FILE = 'goliath', 'IMG_1749'        # 1 Samuel 17:49
Q = random.Random(17); LETGO, HIT, LIES = 5.6, 6.9, 10.1        # the frames in which the stone leaves the sling, strikes him, and he lies on his face
STANCE, K, LAIN = (948, 2046), 1.6, 1.9     # where the giant stands below, and how large he is there, on his feet and as he lies
BROW = (STANCE[0] - 30 * K, STANCE[1] - 306 * K)


# ---- above: the giant comes
def step(t, a, b): return -980 * (1 - go(t, a, b) ** 1.7)                       # a foot on its way down
STOMPS = (4.2, 9.2)
def hop(t): return sum(-h * math.exp(-.42 * q) * abs(math.sin(q * 1.15)) * (q < 3.6 * 2) for s, h in zip(STOMPS, (46, 52)) if (q := shown(t) - s) > 0) * left(t, 11.4, 13, .8)      # how all that stands on the ground leaps
def sling(a, k=1):
    """David's sling in his own measure, with its stone at angle a round his hand; at pi it is as published."""
    h = (28, -133); x, y = 31 + 92 * math.cos(a), -160 + 40 * math.sin(a); s = lambda p: (p[0] - h[0]) + 1j * (p[1] - h[1]); m = s((x, y)) / s((-61, -160)); at = lambda px, py: (lambda z: f'{h[0]+z.real:.1f} {h[1]+z.imag:.1f}')(s((px, py)) * m)
    turn = math.degrees(math.atan2(m.imag, m.real))
    return d.L(f'M28 -133Q{at(-10, -172)} {at(-58, -160)}', d.INK, 2.6) + d.L(f'M28 -133Q{at(-14, -160)} {at(-58, -156)}', d.INK, 2) + f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn:.1f}) translate(61 160)">' + d.G('#6b3d1a', [(-70, -164), (-54, -166), (-50, -156), (-64, -152)]) + d.C(-61, -160, 6.5, '#d8d2c4') + '</g>'
def david(t):
    w = left(t, 0, 12.6, 1.1); x = 616 - 430 * w - 420 * max(0, -.44 - (t - T0)); run = (w > 0) * min(1, w * 3); z = shown(t)
    a = math.pi + math.tau * (t - T0) * (4.2 if t < T0 else 2.2); return f'<g transform="translate({x:.2f} {-36+hop(t)-22*run*abs(math.sin(z*.8)):.2f}) rotate({5*run*math.sin(z*1.6):.2f}) scale(1.9)"><use href="#David"/>{sling(a)}{SWOOSH}</g>'
def legs(t):
    sway = wave(t, 2, 0) * 3 * (t > T0); l, r = step(t, .8, STOMPS[0]), step(t, 5.6, STOMPS[1]); h = -420 * left(t, 5.6, STOMPS[1], .9) if t > T0 - 9 / FPS else -900
    return f'<g transform="translate(0 {l+hop(t)*.3*(l==0):.2f})"><use href="#Left"/></g><g transform="translate(0 {r+hop(t)*.3*(r==0):.2f})"><use href="#Right"/></g><g transform="translate({sway:.2f} {min(h, 0)+hop(t)*.5*(r==0):.2f})"><use href="#Hem"/></g>'


# ---- behind the title and the code: the sling, and the two armies
CENTER, R = (600, 640), (556, 905)
def on(a): return CENTER[0] + R[0] * math.cos(a), CENTER[1] - R[1] * math.sin(a)          # a grows as the sling goes: down on the left side, up on the right
END = math.radians(252)                     # where it is let go: below, going to the right
def whirl(t):
    z = shown(t); o = ''
    if z < LETGO:
        a = END + math.radians(47) * (z - LETGO); x, y = on(a); n = 16; back = math.radians(112)
        arc = [(a - back * i / n, 46 * (1 - i / n) ** .8) for i in range(n + 1)]; rim = [(CENTER[0] + (R[0] + s * w) * math.cos(b), CENTER[1] - (R[1] + s * w) * math.sin(b)) for s, q in ((1, arc), (-1, arc[::-1])) for b, w in q]
        o += f'<path fill="{d.CREAM}" opacity=".8" d="M' + 'L'.join(f'{p:.0f} {q:.0f}' for p, q in rim) + 'Z"/>' + ''.join(f'<path fill="none" stroke="{d.INK}" stroke-width="9" d="M{CENTER[0]} {CENTER[1]}Q{(CENTER[0]+x)/2+40*s*math.sin(a):.0f} {(CENTER[1]+y)/2+40*s*math.cos(a):.0f} {x:.0f} {y:.0f}"/>' for s in (1, -1)) + f'<g transform="translate({x:.0f} {y:.0f}) rotate({-math.degrees(a):.0f})">{d.G("#6b3d1a", [(-34, -62), (30, -58), (40, 50), (-26, 60)])}</g>' + use('Stone', x, y, -200 * z)
    elif z < HIT:
        k = go(t, LETGO, HIT); (x, y), (X, Y) = on(END), BROW; p, q = x + (X - x) * k, y + (Y - y) * k; o += f'<path fill="{d.CREAM}" opacity=".8" d="M{p:.0f} {q-44:.0f}L{x-260+(X-x)*k*.5:.0f} {y+(Y-y)*k*.5:.0f}L{p:.0f} {q+44:.0f}Z"/>' + use('Stone', p, q, -200 * z)
    return o
ROWS = [366 + 165 * i for i in range(6)]; BIG = 2.1
ISRAEL = [(-150 * j + Q.uniform(-12, 12) + 78, y + Q.uniform(-7, 7), HIT + Q.uniform(.1, .7), Q.uniform(352, 372)) for y in ROWS for j in range(5)]
FOES = [(1112 + 84 * j + Q.uniform(-7, 7), y + Q.uniform(-7, 7), HIT + Q.uniform(0, .9), Q.uniform(120, 190)) for y in ROWS for j in range(3)]
def hosts(t):
    z = shown(t); o = ''
    if t >= T0: return ''
    for who, men, g in (('Israel', ISRAEL, 1), ('Foe', FOES, -1)):
        for i, (x, y, s, v) in enumerate(men):
            if z < s: o += use(who, x, y - 26 * abs(math.sin(z * .55 + i * 2.1)), 0, BIG, g)
            elif (p := x + v * (z - s)) < 1290: o += use(who + 'Runs', p, y - 20 * abs(math.sin(z * .9 + i)), 5 * math.sin(z * 1.9 + i), BIG)
    return o


# ---- below: he falls upon his face, David takes his sword, and the Philistines flee
def standing(t):
    """The giant on his feet, and falling."""
    z = shown(t); x, y = STANCE
    if z >= LIES: return ''
    far = max(0, -2 - z); a = -90 * go(t, HIT, LIES) ** 1.9; walk = far > 0; k = K + (LAIN - K) * go(t, HIT, LIES)
    return f'<g transform="translate({x + 15*far:.2f} {y - 12*walk*abs(math.sin(z*.42)):.2f}) rotate({a + 2*walk*math.sin(z*.42) + 2.5*(0<z-HIT<1.2):.2f}) scale({-k:.3f} {k:.3f})"><use href="#Giant"/></g>' + (f'<g transform="translate({x - 90*K + 15*far + 250*go(t,HIT,LIES):.2f} {y - 12*walk*abs(math.sin(z*.42)) + 260*go(t,HIT,LIES)**2:.2f}) rotate({96*go(t,HIT,LIES)**1.4:.2f}) scale({K})"><use href="#Spear"/></g>')
def struck(t):
    k = go(t, HIT - .05, HIT + 1.7); return '' if not 0 < k < 1 else f'<g transform="translate({BROW[0]:.0f} {BROW[1]:.0f}) rotate({30*k:.0f}) scale({(1 - k) ** .5 * 3.4:.3f})"><use href="#Star"/></g>'
DUST = [(Q.uniform(-360, 360), Q.uniform(14, 40), Q.uniform(-60, 60), Q.uniform(.5, 1.2)) for _ in range(26)]
def fallen(t):
    z = shown(t); o = ''
    if z < LIES: return f'<svg x="-100" y="1500" width="1400" height="800" viewBox="-100 1500 1400 800">{standing(t)}</svg>' if z < HIT + .5 else standing(t)
    k = go(t, LIES, 12.9); o = use('Fallen', 600, 2046 - 26 * math.sin(math.pi * min(1, k * 1.6)) * (k < .625), 0, LAIN)
    return o + ('' if k >= 1 else '<g fill="#e7bd74">' + ''.join(f'<path transform="translate({600+x+v*k:.0f} {2030-150*s*math.sin(math.pi*.5*k)**.7:.0f}) rotate({90*k*s:.0f}) scale({(1-k)**.6:.3f})" d="M{-r:.0f} {r*.5:.0f}L{-r*.4:.0f} {-r:.0f}L{r:.0f} {-r*.3:.0f}L{r*.5:.0f} {r:.0f}Z"/>' for x, r, v, s in DUST) + '</g>')
RUN = (8.2, 11.9, 1.05)
def hero(t):
    w = left(t, *RUN); z = shown(t); b = 4 * wave(t, 2, .1) * (t > T0); return '' if w >= 1 else f'<g transform="translate({470-800*w:.2f} {1950 - 46*min(1, w*3)*abs(math.sin(z*1.25)):.2f}) rotate({7*min(1, w*3):.2f}) scale(2.3 {2.3 + .006*b:.4f})"><use href="#Hero"/></g>'
def sword(t):
    w = left(t, 10.2, 12.9, 1.1); return '' if w >= 1 else use('Sword', 580 - 800 * left(t, *RUN), 1718 + 20 * w, 128 * w + 2.2 * wave(t, 2, 0) * (t > T0), 1.75)
LAST = [(880, 1874), (980, 1880), (1080, 1872), (1170, 1876)]
CAMP = [(x - 330 - Q.uniform(-20, 20), y, x) for x, y in LAST] + [(x + Q.uniform(-12, 12), 1872 + Q.uniform(-6, 10), None) for x in range(868, 1290, 44)]
def flee(t):
    z = shown(t); o = ''; a = max(0, t - T0)
    for i, (x, y, end) in enumerate(CAMP):
        s = HIT + 1.1 + .23 * (i * 7 % 5)
        if z < s: o += use('Foe', x, y - 10 * abs(math.sin(z * .5 + i * 1.7)), 0, 1.28, -1)
        else:
            p = x + (end - x) * (1 - left(t, s, 13, 1)) + 420 * a if end else x + 120 * (z - s)
            if p < 1290: o += use('FoeRuns', p, y - (20 * abs(math.sin(z * .9 + i)) * (1 if t < T0 - .03 else 0) + 16 * abs(math.sin(a * 13 + i * (a > .1)))), 0, 1)
    return o


def moving(t):
    return {'far': use('Far', 0, hop(t)), 'near': use('Near', 0, hop(t) * .6), 'david': david(t), 'legs': legs(t), 'hosts': hosts(t), 'whirl': whirl(t), 'giant': standing(t) + struck(t) if shown(t) < HIT + .5 else struck(t), 'flee': flee(t), 'hero': hero(t), 'sword': sword(t), 'down': fallen(t)}
RAISED = d.G(d.SKIN, [(6, -89), (14, -84), (26, -112), (32, -132), (24, -134), (17, -114)]); WHOLE = d.david(); CUT = WHOLE.index(RAISED) + len(RAISED); SWOOSH = WHOLE[WHOLE.index('<path fill="none" stroke="' + d.RED, CUT):]


def still_parts():
    tc.load(tc.address(NAME)); b = one_shape(tc.goliath()); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    far = d.P(d.HILL, 'M-20 210V-260L160 -300L340 -262L520 -190L680 -190L860 -262L1040 -300L1220 -262V210Z') + d.army(4, -10, 1220, -262, d.INK, 1.1); near = d.P('#1d3c45', 'M-20 210V-74L400 -92L800 -78L1220 -92V210Z'); band = d.G(d.INK, [(-20, -20), (1220, -34), (1220, 206), (-20, 206)])
    swap(far, g('far')); swap(near, g('near')); swap(put(WHOLE, 616, -36, 1.9), g('david')); swap(f'<g transform="translate(600 -20) scale(1.12) translate(-450 -634)">{d.between()}</g>', g('legs')); swap(band, band + g('hosts') + g('whirl') + g('giant'))
    swap(''.join(put(d.fleeing(d.INK), x, y, 1) for x, y in LAST), g('flee')); swap(put(d.david(False, False), 470, 1950, 2.3), g('hero')); swap(put(d.sword(), 580, 1718, 1.75), g('sword')); swap(put(d.fallen(), 600, 2046, 1.9), g('down'))
    for words, c in (("JESUS|KILLS!", d.INK), ("REPENT BEFORE|IT'S TOO LATE!", d.RED)): b, n = re.subn(rf'<text ([^>]*>(?:{words})<)', rf'<text stroke="{c}" stroke-width="16" paint-order="stroke" stroke-linejoin="round" \1', b); assert n == 2
    part = re.findall(r'<path[^>]*/>', d.between()); at = lambda s: f'<g transform="translate(600 -20) scale(1.12) translate(-450 -634)">{s}</g>'; thigh = lambda x, k: d.G(d.SKIN, [(x - 84 * k, -900), (x + 76 * k, -900), (x + 76 * k, 64), (x - 84 * k, 64)]) + d.G('#7f4527', [(x + 34 * k, -900), (x + 76 * k, -900), (x + 76 * k, 64), (x + 34 * k, 64)])
    full, bare = d.goliath(), d.goliath(False); i = next(i for i in range(len(full)) if full[i] != bare[i]); i = full.rindex('<', 0, i + 1); spear = full[i:i + len(full) - len(bare)]
    star = d.G(d.LIT, [(22, -8), (10, -34), (0, -12), (-26, -20), (-10, 0), (-34, 14), (-6, 14), (-4, 38), (10, 18), (36, 26), (16, 6)]) + d.G(d.CREAM, [(10, -4), (4, -14), (0, -6), (-11, -8), (-4, 0), (-14, 6), (-2, 6), (0, 15), (5, 7), (15, 10), (7, 2)])
    return defs(Far=far, Near=near, David=WHOLE[:CUT], Left=at(thigh(262, 1) + ''.join(part[:6])), Right=at(thigh(640, -1) + ''.join(part[6:12])), Hem=at(''.join(part[12:])), Stone=d.stone(58), Israel=d.soldier(d.CREAM), Foe=d.soldier(d.INK), IsraelRuns=d.fleeing(d.CREAM), FoeRuns=d.fleeing(d.INK),
                Giant=bare, Spear=f'<g transform="translate(-92 0)">{spear}</g>', Star=star, Hero=d.david(False, False), Sword=d.sword(), Fallen=d.fallen()) + b
