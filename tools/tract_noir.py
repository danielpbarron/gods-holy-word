"""The drawings of the tract design "Los Angeles, 1937" (tools/tracts.py, and its QR code in tools/tract_codes.py): an office window with its blinds, a
hat, a camera and a telephone on the sill, orange groves, a dam, a dry riverbed, a car of the time and signs of neon at night, in sepia and amber. Our own
drawings, with nothing taken from any film."""
import math, random
from tract_creatures import P, f, limb, put
INK, BROWN, SEPIA, TAN, DUST, CREAM, AMBER, GLOW, ORANGE, RUST, LEAF, DARKLEAF, WATER, DEEP = '#170d08', '#3a2314', '#6d4626', '#a87842', '#cfa66c', '#f5e3bd', '#dd932c', '#f8cd78', '#e8791a', '#8f3a18', '#5f6a30', '#39401d', '#5f7f7a', '#2f4a4a'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=3, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
G = lambda i, st: f'<linearGradient id="{i}" x2="0" y2="1">' + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in st) + '</linearGradient>'
DEFS = (G('sk', ((0, '#6d3517'), (.45, '#d07f2a'), (.8, '#f6c672'), (1, '#fbe2a8'))) + G('nt', ((0, '#120a0a'), (1, '#3a1d14'))) + G('wa', ((0, '#9db5a8'), (.25, WATER), (1, DEEP))) + G('ca', ((0, '#5a4436'), (.45, '#2a1a12'), (1, '#0e0705')))
        + '<radialGradient id="lm"><stop stop-color="#fff0c0" stop-opacity=".9"/><stop offset=".3" stop-color="#f8cd78" stop-opacity=".4"/><stop offset="1" stop-color="#f8cd78" stop-opacity="0"/></radialGradient>')
def palm(h=240, seed=1, c=INK):
    r = random.Random(seed); s = r.uniform(-16, 16); b = L(f'M0 0Q{f(s*1.6)} {-h*.5:.0f} {f(s)} {-h}', c, 7)
    for i in range(13):
        a = math.radians(-200 + i * 18.5 + r.uniform(-5, 5)); k = r.uniform(44, 62); x, y = s + k * math.cos(a), -h + k * math.sin(a) * .8 + 20; mx, my = s + k * .55 * math.cos(a), -h + k * .75 * math.sin(a) - 8
        b += P(c, f'M{f(s)} {-h}Q{f(mx)} {f(my)} {f(x)} {f(y)}Q{f(mx+2)} {f(my+15)} {f(s)} {-h+5}Z')
    return b
def city(seed, low, c, lit=None, x0=-900, x1=1800, lo=40, hi=130):
    r = random.Random(seed); d = w_ = ''; x = x0
    while x < x1:
        w, h = r.randrange(46, 100), r.randrange(lo, hi); t = low - h; k = r.randrange(3)
        d += f'M{x} {low}V{t}' + (f'h{w*.25:.0f}v-14h{w*.5:.0f}v14' if k == 1 else f'h{w*.36:.0f}v-12h{w*.1:.0f}v-20h4v20h{w*.1:.0f}v12' if k == 2 else '') + f'H{x+w}V{low}Z'
        if lit: w_ += ''.join(f'M{x+8+i*13} {t+12+j*18}h6v9h-6Z' for i in range((w - 10) // 13) for j in range((h - 14) // 18) if r.random() < .38)
        x += w + r.randrange(-2, 10)
    return P(c, d) + (P(lit, w_) if lit else '')
def tower(low, c, lit=None):
    """A white tower of a city hall, with steps to its point; middle at x 0."""
    b = P(c, f'M-70 {low}V{low-120}H-34V{low-250}L-26 {low-262}V{low-284}H-20L0 {low-322}L20 {low-284}H26V{low-262}L34 {low-250}V{low-120}H70V{low}Z')
    return b + (P(lit, ''.join(f'M{x} {low-236+j*22}h5v12h-5Z' for x in (-22, -8, 6, 18) for j in range(9)) + ''.join(f'M{x} {low-104+j*22}h6v12h-6Z' for x in (-56, -42, 38, 52) for j in range(4))) if lit else '')
def hills(c, y, seed, amp=40, low=342):
    r = random.Random(seed); x = -920; d = f'M{x} {low}V{y}'
    while x < 1820: n = r.randrange(90, 190); d += f'Q{x+n/2:.0f} {y-r.uniform(.3,1)*amp*2:.0f} {x+n} {y-r.uniform(0,.3)*amp:.0f}'; x += n
    return P(c, d + f'V{low}Z')
def car(c='url(#ca)', lit=True):
    """A saloon car of the 1930s, facing right; wheels on y 0, about 330 long."""
    b = (P('#f8cd78', 'M160 -58L470 -112V6Z').replace('/>', ' opacity=".28"/>') if lit else '')
    b += B(c, 'M-160 -30C-166 -64 -150 -80 -120 -84C-112 -124 -84 -140 -40 -140H14C38 -140 48 -118 60 -88L132 -82C152 -80 160 -62 158 -30Z', 3) + B('#c9a56a', 'M-104 -88C-98 -114 -82 -126 -56 -127V-88ZM-46 -127H-8V-88H-46ZM2 -127H12C28 -126 36 -108 44 -88H2Z', 3)
    b += B(c, 'M-176 -18C-176 -62 -140 -80 -108 -72C-82 -64 -70 -40 -64 -18H46C54 -48 72 -72 104 -72C140 -72 166 -48 170 -18L164 -12H-172Z', 3) + L('M-60 -26H46M62 -76L146 -72M84 -70h38M84 -63h38', '#8a6a4a', 2.5) + L('M-150 -52C-138 -64 -120 -66 -104 -62M78 -50C90 -62 112 -64 130 -56', '#c9a56a', 3, 'opacity=".7"')
    b += L('M-4 -76H10', '#c9a56a', 4) + B(GLOW if lit else '#c9a56a', 'M140 -72C156 -74 166 -66 166 -56C164 -48 150 -46 140 -50Z', 3) + L('M168 -40V-16M-180 -34V-14', '#c9a56a', 6)
    return b + ''.join(C(x, -26, 27, INK) + C(x, -26, 18, '#d8c39a') + C(x, -26, 12, '#6d4626') + C(x, -26, 5, '#d8c39a') for x in (-112, 108))
def hat(c='#6d4626', band=INK):
    """A felt hat, set down; about 230 wide, brim on y 0."""
    return B(c, 'M-72 -14C-74 -62 -66 -92 -40 -98C-22 -102 -14 -88 4 -90C24 -100 44 -98 56 -78C68 -56 70 -36 70 -12Z', 3) + P(band, 'M-73 -14C-73 -24 -73 -32 -72 -40C-30 -28 30 -26 69 -40C70 -30 70 -20 70 -10C30 4 -30 4 -73 -14Z') + B(c, 'M-116 -10C-122 -20 -100 -24 -74 -16C-30 0 30 0 70 -14C92 -22 122 -26 118 -12C106 14 50 20 0 20C-52 20 -104 12 -116 -10Z', 3) + L('M-34 -90C-20 -74 0 -72 14 -82M-60 -50C-60 -64 -56 -76 -48 -84', '#3a2314', 3, 'opacity=".7"') + L('M-104 -8C-70 10 60 14 106 -8', '#a87842', 2.5)
def camera():
    """A folding camera; foot at y 0."""
    return B('#2a1a12', 'M-62 0V-92Q-62 -100 -54 -100H54Q62 -100 62 -92V0Z', 3) + B('#170d08', 'M-34 -8L-26 -78H26L34 -8Z', 2.5, '#8a6a4a') + ''.join(L(f'M{-31+i*2} {-20-i*12}H{31-i*2}', '#6d4626', 2.5) for i in range(5)) + C(0, -44, 26, '#a87842', f'stroke="{INK}" stroke-width="3"') + C(0, -44, 17, '#0e0705') + C(-5, -50, 5, '#9db5a8') + B('#a87842', 'M-20 -100V-114H20V-100Z', 2.5) + C(0, -107, 5, INK) + L('M-50 -90h12M38 -90h12', '#a87842', 4)
def phone():
    """A candlestick telephone; foot at y 0."""
    return B('#2a1a12', 'M-44 0Q-44 -18 -14 -22L-8 -120H8L14 -22Q44 -18 44 0Z', 3) + L('M-3 -28L-1 -114', '#a87842', 2.5) + B('#2a1a12', 'M-14 -118Q0 -132 14 -118L10 -108H-10Z', 3) + B('#a87842', 'M-24 -158A24 22 0 1 1 24 -158A24 22 0 1 1 -24 -158Z', 3) + C(0, -158, 14, INK) + L('M8 -100H40', '#a87842', 5) + B('#2a1a12', 'M36 -132H54L62 -112H28ZM38 -112H52V-66Q45 -58 38 -66Z', 3) + L('M45 -62C48 -20 70 -30 66 0', '#2a1a12', 3)
def lamp():
    """A desk lamp, lit; foot at y 0, facing left."""
    return C(-70, -96, 130, 'url(#lm)') + L('M10 -6V-120Q8 -150 -26 -150', '#c08a3a', 7) + B('#5f6a30', 'M-104 -112Q-98 -158 -56 -160H-34Q-2 -158 4 -124Z', 3) + P('#fff0c0', 'M-94 -110Q-50 -96 -6 -121L-98 -112Z') + B('#c08a3a', 'M-30 0Q-26 -16 10 -18Q46 -16 50 0Z', 3)
def slats(n, w=900, step=22, y=0, c='#d9b57c', e='#6d4626', x=0):
    """A blind let down: slats and cords."""
    return ''.join(f'<path fill="{c}" d="M{x} {y+i*step}H{x+w}v{step*.5:.0f}H{x}Z"/><path fill="{e}" d="M{x} {f(y+i*step+step*.5)}H{x+w}v2.500H{x}Z"/>' for i in range(n)) + L(''.join(f'M{x+w*q:.0f} {y}V{y+n*step}' for q in (.16, .5, .84)), '#f5e3bd', 3)
def tree(seed=1, fruit=True):
    """An orange tree; foot at y 0."""
    r = random.Random(seed); b = limb([(0, 2, 9), (2, -36, 7), (-2, -60, 5)]); b = P(BROWN, b) + ''.join(C(x, y, s, DARKLEAF) for x, y, s in ((-34, -74, 32), (34, -76, 32), (0, -66, 34), (-18, -112, 32), (20, -112, 31), (0, -134, 24))) + ''.join(C(x, y, s, LEAF) for x, y, s in ((-40, -84, 20), (24, -88, 22), (-20, -120, 22), (12, -136, 16), (-2, -90, 18), (42, -100, 14)))
    b += L(''.join(f'M{f(x)} {f(y)}q5 -6 10 -2' for x, y in ((r.uniform(-54, 44), r.uniform(-145, -52)) for _ in range(20)) if (x / 64) ** 2 + ((y + 95) / 56) ** 2 < 1), '#8a9440', 2.5)
    return b + (''.join(C(x, y, 6.5, ORANGE) + C(x - 2, y - 2, 1.8, '#ffd08a') for x, y in ((r.uniform(-56, 56), r.uniform(-146, -48)) for _ in range(26)) if (x / 62) ** 2 + ((y + 94) / 54) ** 2 < 1) if fruit else '')
def grove():
    """Rows of orange trees going back to the mountains, a ladder and crates; 340 high."""
    b = f'<path fill="url(#sk)" d="M-900 0H1800V200H-900Z"/>' + C(640, 96, 34, '#fff0c0') + hills('#b3773a', 150, 3, 52) + hills('#8a5a2c', 176, 8, 36) + f'<path fill="{TAN}" d="M-900 180H1800V342H-900Z"/>' + P(DUST, ''.join(f'M450 178L{x} 342H{x+90}Z' for x in range(-1800, 2700, 260)))
    for y, k, st in ((196, .3, 62), (222, .48, 100), (262, .78, 164)): b += ''.join(put(f'<use href="#or{(i*7+int(y))%3}"/>', 450 + (i + .5) * st, y, k) for i in range(-math.ceil(1350 / st), math.ceil(1350 / st)))
    b += ''.join(put(f'<use href="#or{i%3}"/>', x, 326, 1.18) for i, x in enumerate((-790, -540, -260, 60, 292, 640, 900, 1180, 1440, 1700)))
    crate = B('#c08a4a', 'M-44 -40H44V0H-44Z', 3) + L('M-44 -26H44M-44 -13H44', BROWN, 2.5); pile = ''.join(C(x, -44 - abs(x) * -.1 - (6 if i % 2 else 0), 11, ORANGE, f'stroke="{RUST}" stroke-width="1.5"') + C(x - 4, -50, 2.6, '#ffd08a') for i, x in enumerate(range(-34, 40, 12)))
    return b + ''.join(put(pile + crate, x, y, 1.05) for x, y in ((470, 330), (520, 336), (-80, 332), (1060, 332), (-420, 334))) + L('M352 330L322 196M392 330L338 192M348 312H386M343 290H379M338 268H372M333 246H365M328 224H357M324 204H349', '#d9b57c', 6)
def orange_defs(): return ''.join(f'<g id="or{i}">{tree(i+3)}</g>' for i in range(3))
def dam():
    """A dam of concrete between hills, water behind and water let go below; 340 high."""
    b = f'<path fill="url(#sk)" d="M-900 0H1800V160H-900Z"/>' + hills('#9a6330', 110, 5, 46) + '<path fill="url(#wa)" d="M-900 128H1800V200H-900Z"/>' + L(''.join(f'M{x} {y}h{n}' for x, y, n in ((x, 136 + (x * 7) % 22, 30 + (x * 3) % 40) for x in range(-880, 1780, 63))), '#c9d6c4', 2, 'opacity=".7"')
    b += f'<path fill="{DUST}" d="M40 150H860L790 342H110Z"/>' + P('#b98a52', ''.join(f'M{x} 158h16l{(450-x)*.1:.0f} 184h-13Z' for x in range(70, 840, 74))) + B(CREAM, 'M20 138H880V156H20Z', 3) + ''.join(B(CREAM, f'M{x} 138v-22h18v22Z', 2.5) + C(x + 9, 108, 8, GLOW, f'stroke="{INK}" stroke-width="2"') for x in range(60, 850, 126))
    b += B(CREAM, 'M414 138V70H486V138Z', 3) + B('#8f3a18', 'M404 70L450 40L496 70Z', 3) + ''.join(B(INK, f'M{x} 86h14v24h-14Z', 1) for x in (424, 443, 462))
    b += '<path fill="#e9f0e4" d="M392 226H508C520 262 540 300 566 342H334C360 300 380 262 392 226Z"/>' + L('M410 236C404 270 390 306 372 340M432 232C430 270 420 310 408 340M468 232C470 270 480 310 492 340M490 236C496 270 510 306 528 340M450 236V340', WATER, 4, 'opacity=".6"') + ''.join(B(INK, f'M{x} 206h30v24h-30Z', 3, '#6d4626') for x in (394, 435, 476))
    return b + P('#6d4626', 'M-900 342V90C-600 60 -260 110 -80 120C0 126 60 190 80 240C96 280 130 310 150 342Z') + P('#6d4626', 'M1800 342V80C1500 60 1160 100 980 120C900 128 840 190 820 240C804 280 770 310 750 342Z') + P('#4d2f18', 'M-900 342V190C-500 170 -160 200 -40 240C20 262 60 300 76 342Z') + P('#4d2f18', 'M1800 342V190C1400 170 1060 200 940 240C880 262 840 300 824 342Z') + ''.join(C(300 + i * 34 + (i * 13) % 11, 338, 16 + (i * 5) % 9, '#f2f5ea') for i in range(9))
def river():
    """A dry riverbed under a bridge, its mud cracked; 340 high."""
    r = random.Random(7); b = f'<path fill="url(#sk)" d="M-900 0H1800V170H-900Z"/>' + C(300, 70, 40, '#fff0c0') + hills('#b3773a', 150, 11, 30)
    b += P('#8a5a2c', 'M-900 96H1800V120H-900Z' + ''.join(f'M{x} 118H{x+300}V196H{x+274}V170A124 50 0 0 0 {x+26} 170V196H{x}Z' for x in range(-900, 1800, 300))) + L('M-900 92H1800', BROWN, 5) + L(''.join(f'M{x} 90v-13' for x in range(-890, 1800, 20)) + 'M-900 77H1800', BROWN, 3)
    b += f'<path fill="{DUST}" d="M-900 190H1800V342H-900Z"/>' + P('#b98a52', 'M-900 190H1800V204Q450 226 -900 204Z')
    k = ''
    for j in range(7):
        y0, y1 = 212 + 130 * (j / 7) ** 1.35, 212 + 130 * ((j + 1) / 7) ** 1.35; w = 34 + j * 15; n = int(2700 / w) + 1
        k += ''.join(f'M{f(-900+i*w+(j%2)*w/2+r.uniform(-7,7))} {f(y0)}l{f(r.uniform(-9,9))} {f((y1-y0)*.5)}l{f(r.uniform(-9,9))} {f((y1-y0)*.5)}l{f(w*.5)} {f(r.uniform(-5,5))}l{f(w*.5)} {f(r.uniform(-4,4))}' for i in range(n))
    b += L(k, '#7d5128', 3)
    fish = P('#f5e3bd', 'M0 0C16 -16 40 -14 56 -6L72 -16V14L56 4C40 12 16 14 0 0Z') + L('M20 -7V7M28 -9V9M36 -9V9M44 -7V7M4 0H60', '#7d5128', 2) + C(11, -2, 2.5, INK)
    boat = B('#6d4626', 'M-100 -34L-78 0H74L108 -40Q0 -14 -100 -34Z', 3) + L('M-88 -18Q0 -4 92 -22M-40 -24l8 24M34 -24l-6 24', BROWN, 3) + L('M-50 -32L70 -78', '#d9b57c', 6)
    return b + ''.join(put(boat, x, y, k, m) for x, y, k, m in ((480, 290, 1, 1), (-420, 270, .8, -1), (1250, 280, .9, 1))) + ''.join(put(fish, x, y, .9, m) for x, y, m in ((290, 316, 1), (620, 320, -1), (-140, 310, 1), (960, 316, -1), (1560, 318, 1)))
tube = lambda d, c, w=5: L(d, c, w * 3.4, 'opacity=".22"') + L(d, c, w) + L(d, '#fff6e0', w * .34)
def signs():
    """Neon signs that say nothing: a cup, an arrow, a star, a key, a fish, a palm."""
    A, R, T = '#ff9a2e', '#ff5a3a', '#8fd6c4'
    box = lambda w, h: f'<path fill="#1f110b" stroke="#5a3a22" stroke-width="4" d="M{-w/2} {-h/2}h{w}v{h}h{-w}Z"/>'
    return (box(120, 130) + tube('M-36 -10H28C28 26 14 40 -4 40C-22 40 -36 26 -36 -10ZM28 0C48 -4 48 24 22 22', A) + tube('M-20 -24q-8 -10 0 -18t0 -16M4 -24q-8 -10 0 -18t0 -16', T, 3.5),
            box(84, 170) + tube('M0 66V-10M-22 14L0 -12L22 14', R) + tube('M0 -66L6 -48H25L10 -37L16 -19L0 -30L-16 -19L-10 -37L-25 -48H-6Z', A, 4),
            box(150, 96) + tube('M-52 0C-30 -30 6 -28 30 0C6 28 -30 30 -52 0ZM30 0L54 -20V20Z', T) + tube('M-36 -4h1M-12 -16q8 16 0 32', R, 4),
            box(110, 150) + tube('M4 58Q-6 10 2 -20M2 -20C-20 -50 -40 -36 -44 -14M2 -20C-10 -54 -30 -58 -38 -50M2 -20C20 -52 42 -38 44 -14M2 -20C10 -56 32 -60 38 -50', T) + tube('M-40 62H40', R, 4))
def street():
    """A street at night, wet, with signs lit and a car; 340 high."""
    b = '<path fill="url(#nt)" d="M-900 0H1800V262H-900Z"/>' + C(610, 52, 26, '#f5e3bd') + city(9, 262, '#24130d', '#8a5a2c', lo=100, hi=220) + city(4, 262, '#160b08', AMBER, lo=60, hi=150) + '<path fill="#0e0705" d="M-900 258H1800V342H-900Z"/>'
    S = signs(); q = ((-820, 150, 0), (-640, 130, 1), (-430, 160, 2), (-250, 130, 3), (-60, 150, 0), (120, 120, 1), (318, 128, 0), (424, 116, 1), (560, 138, 2), (760, 130, 3), (950, 150, 0), (1130, 126, 1), (1330, 156, 2), (1520, 130, 3), (1700, 150, 0))
    b += ''.join(put(S[i], x, y, .8) for x, y, i in q) + ''.join(f'<path fill="{c}" opacity=".26" d="M{x-26} 268H{x+26}L{x+16} 342H{x-16}Z"/>' for x, y, i in q for c in (('#ff9a2e', '#ff5a3a', '#8fd6c4', '#8fd6c4')[i],))
    b += ''.join(L(f'M{x} 266V120Q{x} 104 {x+18} 104', '#4a2f1c', 7) + C(x + 26, 110, 70, 'url(#lm)') + C(x + 26, 110, 9, '#fff0c0') for x in (-520, 20, 640, 1230))
    return b + L(''.join(f'M{x} {278+(x*7)%50}h{24+(x*3)%50}' for x in range(-880, 1780, 47)), '#c9803a', 2, 'opacity=".5"')
def shelf():
    """What lies on the desk: hat, telephone, camera, photographs; foot at y 0."""
    photo = lambda a, k: f'<g transform="rotate({a})">' + B(CREAM, 'M-44 -66H44V0H-44Z', 2.5) + f'<path fill="{SEPIA}" d="M-37 -59H37V-14H-37Z"/>' + (P(INK, 'M-37 -14V-30L-20 -40L-4 -26L14 -46L37 -24V-14Z') if k else put(car(INK, False), 0, -16, .2)) + '</g>'
    return hat, phone, camera, lamp, photo
