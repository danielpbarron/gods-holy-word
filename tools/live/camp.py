"""The QR code picture of holygods.org/tract/camp/ in motion: "And the rain descended and the river came and the wind blew and fell upon that house, and it did not fall; for it had been
founded upon the rock" (Matthew 7:25). The water stands high over the whole picture, and the tents are afloat on it; the lighthouse doesn't move. Then the water runs off behind the title
and the code, and the sky clears. The title, the code, the address and the words never move."""
import math, random
import tract_codes as tc, tract_camp as d
from tract_creatures import put
from common import D, FPS, T0, TOP, defs, go, left, one_shape, shown, soft, use, wave
NAME, FILE = 'camp', 'IMG_0725'           # Matthew 7:25
CUT = 1617 * 1190 / 886 - 671             # the edge of the cloth below (y 1500), where a row of the movie's pixels begins
CLOUDS = ((120, -470), (900, -520), (820, -330), (230, -330)); CLOUD = d.B(d.CREAM, 'M0 0h150c26 -4 24 -38 -4 -38c0 -32 -46 -38 -56 -12c-18 -18 -52 -4 -46 20c-34 -8 -62 18 -44 30Z')
DARK = d.B('#22292c', 'M0 40C-30 20 -10 -30 30 -30H190C230 -20 226 30 190 38C176 66 130 64 112 48C90 70 36 66 0 40Z', 0)
PINES = [(x, -110 - (i % 3) * 8, 1 + (i % 2) * .3) for i, x in enumerate(range(-20, 1230, 92)) if not 480 < x < 720]
BADGES = ((0, d.GREEN, d.MUST), (3, '#3d4f66', d.MUST), (1, d.TEAL, d.CREAM), (5, d.BROWN, d.MUST), (4, d.MUST, d.RED), (7, d.TEAL, d.MUST), (2, d.RED, d.MUST), (6, d.RED, d.CREAM))
WAVES = [('V1', '#5f9f9b', 1.9, -74, 26), ('V2', d.TEAL, 2.3, 0, -31), ('V3', '#33605f', 2.7, 88, 37)]      # from the back to the front: how big, how far below the first, how far in a frame
q = random.Random(725); DROPS = [(q.uniform(-80, 1900), q.uniform(-760, 1980), q.uniform(.8, 1.3)) for _ in range(190)]


def storm(t):
    """How much of the storm there is: none at first, all when a lock screen begins, none at the still."""
    z = shown(t); return soft(go(t, -24, -9)) if z < 3 else (1 - go(t, 3, 11)) ** 1.1
def level(t):
    """Where the top of the water is."""
    z = shown(t); return 2120 if z < -17 or z >= 12.8 else 2120 - 2440 * soft(go(t, -17, -2)) if z < 1.2 else -320 + 2440 * go(t, 1.2, 12.8) ** 1.12
def crest(k, c, w=7):
    """A row of breaking waves, k times as big as in tract_camp.storm(), and the water under it."""
    s = lambda v: f'{v*k:.1f}'; one = f'c{s(20)} {s(-34)} {s(56)} {s(-36)} {s(66)} {s(-14)}c{s(-14)} {s(-4)} {s(-18)} {s(10)} {s(-4)} {s(16)}c{s(12)} {s(4)} {s(24)} {s(2)} {s(38)} {s(-2)}'; n = math.ceil(3200 / (100 * k))
    return d.B(c, f'M-900 0{one*n}V2700H-900Z', w) + ''.join(d.L(f'M{-900+(j%2)*90} {y}' + 'q60 -26 120 0t120 0' * 14, '#8fc0b8', 6, f'opacity="{.55-.05*j:.2f}"') for j, y in enumerate(range(190, 1700, 150)))


def sky(t):
    k = storm(t); z = shown(t)
    if k <= 0: return ''
    o = f'<rect x="-60" y="-760" width="1320" height="760" fill="url(#mt)" opacity="{min(1, k*1.25):.3f}"/>' + ''.join(use('Dark', x + 60 * z * (1 if i % 2 else -1) * .5 + (900 if x > 500 else -900) * (1 - min(1, k * 1.15)), y, 0, s) for i, (x, y, s) in enumerate(((-120, -640, 2.2), (300, -690, 2.1), (760, -640, 2.3), (1010, -560, 1.8), (-160, -520, 1.7), (520, -560, 1.5))))
    for a, b, p in ((1, 2.6, 'M150 -560L90 -420L160 -408L60 -230'), (4, 5.4, 'M1010 -560L950 -420L1014 -404L926 -214'), (-7, -5.6, 'M420 -600L360 -470L424 -456L330 -290'), (-3, -1.8, 'M880 -600L820 -470L884 -456L790 -290')):
        if a <= z < b: o += f'<rect x="-60" y="-760" width="1320" height="760" fill="#fff" opacity="{.34*(1-(z-a)/(b-a)):.3f}"/>' + d.L(p, '#ffe98a', 15) + d.L(p, '#fffbe0', 6)
    return o
def clouds(t):
    w = 1 - go(t, 4.5, 12.8) if shown(t) > 0 else go(t, -24, -11); w = w ** 1.3; return ''.join(use('Cloud', x + (760 if x > 500 else -760) * w + 10 * max(0, t - T0) * (3 + i), y, o=1) for i, (x, y) in enumerate(CLOUDS))
def pines(t): k = storm(t); z = shown(t); return ''.join(use('Pine', x, y, (13 * math.sin(z * .85 + i * .5) + 9) * k + 1.3 * wave(t, 2, i * .13) * (t > T0), s) for i, (x, y, s) in enumerate(PINES))
def beam(t):
    k = storm(t); a = 24 * math.sin((shown(t) - 1) * .34); return '' if k <= 0 else ''.join(f'<path fill="#ffe98a" opacity="{.42*k:.3f}" transform="rotate({a*g:.2f} 600 -532)" d="M600 -532L{600+760*g} -640V-424Z"/>' for g in (1, -1))
def tents(t):
    """Afloat while the water is high, and then on the ground again."""
    o = ''; z = shown(t); y = level(t)
    for i, x in enumerate((190, 1000)): up = max(0, -34 - y - 30); k = min(1, up / 140); g = 1 if i else -1; o += f'<g transform="translate({x + g*46*k*math.sin(z*.4+1) + 30*g*k:.2f} {-34 - up + 12*k*math.sin(z*.8+i):.2f}) rotate({k*(15*g + 9*math.sin(z*.7+i*2)):.2f}) scale(1.25)"><use href="#Tent"/></g>'
    return o
def water(t):
    y = level(t); z = shown(t); o = ''
    if y >= 2100: return ''
    for i, (n, _, k, dy, v) in enumerate(WAVES):
        o += use(n, (v * z * 1.15 + 130 * i) % (100 * k) - 100 * k, y + dy + 16 * math.sin(z * .9 + i * 2), o=(.97, .96, .95)[i])
        if i == 1: o += ''.join(use('Canoe', x + 26 * math.sin(z * .5 + x), y + 26 + 14 * math.sin(z * .9 + x), 11 * math.sin(z * .62 + x), 1.25, g) for x, g in ((92, 1), (1096, -1)))
    return o
def rain(t):
    k = min(1, storm(t) * 1.3); z = shown(t) + 40; n = round(len(DROPS) * k); o = ''.join(f'M{(x-.38*175*v*z)%1480-120:.0f} {(y+760+175*v*z)%2760-780:.0f}l{-38*v:.0f} {100*v:.0f}' for x, y, v in DROPS[:n]); return d.L(o, '#e6f0ea', 5, 'opacity=".8"') if n else ''
def dim(t): k = storm(t); return '' if k <= 0 else f'<rect x="-60" y="-760" width="1320" height="2900" fill="#7d958f" opacity="{.72*k:.3f}" style="mix-blend-mode:multiply"/>'
def badges(t):
    o = ''; z = shown(t); k = min(1, max(0, (1950 - level(t)) / 260)) * (1 if z < 13 else 0)
    for i, (n, c, r) in enumerate(BADGES): o += f'<g transform="translate({150+(i%4)*300 + 20*k*math.sin(z*.7+i):.2f} {1660+(i//4)*280 + 26*k*math.sin(z*.9+i*1.7):.2f}) rotate({k*24*math.sin(z*.55+i*2.2) + (3*wave(t,2,i*.17) if t > T0 else 0):.2f}) scale(2.4)"><use href="#B{i}"/></g>'
    return o
def moving(t):
    clip = lambda y, h, s: f'<svg x="-60" y="{y:.3f}" width="1320" height="{h:.3f}" viewBox="-60 {y:.3f} 1320 {h:.3f}">{s}</svg>' if s else ''; all_ = dim(t) + water(t) + rain(t)
    return {'sky': sky(t), 'clouds': clouds(t), 'pines': pines(t), 'beam': beam(t), 'tents': tents(t), 'flood': clip(-760, CUT + 760, all_), 'badges': badges(t), 'low': clip(CUT, 700, all_)}


def still_parts():
    tc.load(tc.address(NAME)); b = one_shape(tc.camp()); g = lambda i: f'<g id="{i}"></g>'
    def swap(old, new=''):
        nonlocal b; assert b.count(old) == 1, (b.count(old), old[:70]); b = b.replace(old, new)
    swap(''.join(d.B(d.CREAM, f'M{x} {y}h150c26 -4 24 -38 -4 -38c0 -32 -46 -38 -56 -12c-18 -18 -52 -4 -46 20c-34 -8 -62 18 -44 30Z') for x, y in CLOUDS), g('sky') + g('clouds')); swap(''.join(put(d.pine('#7f8c45', 170), *p) for p in PINES), g('pines'))
    light = put(d.light(330), 600, -90, 1.18); swap(light, g('beam') + light); swap(''.join(put(d.tent(), x, -34, 1.25) for x in (190, 1000)), g('tents'))
    edge = f'<rect x="-60" y="-40" width="1320" height="8" fill="{d.INK}"/>'; swap(edge, edge + g('flood')); swap(''.join(put(d.badge(k, c, r), 150 + (i % 4) * 300, 160 + (i // 4) * 280, 2.4) for i, (k, c, r) in enumerate(BADGES)) + '</g>', '</g>' + g('badges') + g('low'))
    first = '<text x="600" y="150"'; swap(first, first.replace('<text', f'<text stroke="{d.SAND}" stroke-width="30" paint-order="stroke" stroke-linejoin="round"'))      # an edge around the words, in the sand's color, for the water behind them
    for y in (1160, 1300, 1440): e = f'<text x="600" y="{y}"'; swap(e, e.replace('<text', f'<text stroke="{d.SAND}" stroke-width="20" paint-order="stroke" stroke-linejoin="round"'))
    return defs(Cloud=CLOUD, Dark=DARK, Pine=d.pine('#7f8c45', 170), Tent=d.tent(), Canoe=d.canoe(), **{n: crest(k, c) for n, c, k, *_ in WAVES}, **{f'B{i}': d.badge(*x) for i, x in enumerate(BADGES)}) + b
