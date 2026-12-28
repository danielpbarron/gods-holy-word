"""The drawings of the tract design "Masks" (tools/tracts.py, and its QR code in tools/tract_codes.py): empty masks of gold and white, red velvet curtains,
candles, a great hall with a checkered floor and a staircase, a chandelier, an iron gate, an invitation and a key. Our own drawings; the masks are of the
old kinds from Venice, and none is taken from any film."""
import math, random
from tract_creatures import P, f, put
BLACK, NIGHT, WINE, RED, VELVET, GOLD, LIT, OLD, CREAM = '#0a0506', '#160a0d', '#3d0710', '#8e1020', '#c21f30', '#d3a045', '#f8dd94', '#7d5419', '#f6ead0'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=3, e=BLACK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
G = lambda i, x, st: f'<linearGradient id="{i}" {x}>' + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in st) + '</linearGradient>'
DEFS = (G('go', 'x2=".9" y2="1"', ((0, '#fff0bd'), (.3, '#e2b257'), (.62, '#a8752a'), (.82, '#e8bf6a'), (1, '#6b4413'))) + G('iv', 'x2=".9" y2="1"', ((0, '#fffaf0'), (.45, '#e9dcc4'), (1, '#8d7a64')))
        + G('bk', 'x2=".9" y2="1"', ((0, '#5a4a4c'), (.4, '#241a1c'), (1, '#080405'))) + G('wx', 'x2="1" y2="0"', ((0, '#fffaf0'), (.5, '#f0dfb8'), (1, '#a88a5a')))
        + '<radialGradient id="cg"><stop stop-color="#ffe9a8" stop-opacity=".95"/><stop offset=".16" stop-color="#ffbf4a" stop-opacity=".5"/><stop offset=".5" stop-color="#ff8a1f" stop-opacity=".14"/><stop offset="1" stop-color="#ff8a1f" stop-opacity="0"/></radialGradient>'
        + '<linearGradient id="fl" x2="0" y2="1"><stop stop-color="#0a0506" stop-opacity=".95"/><stop offset=".6" stop-color="#0a0506" stop-opacity=".25"/><stop offset="1" stop-color="#0a0506" stop-opacity=".1"/></linearGradient>')
mir = lambda d: d + f'<g transform="scale(-1 1)">{d}</g>'
EYE = 'M20 -14C32 -34 62 -36 78 -22C68 -4 36 2 20 -14Z'
def scroll(x, y, s, k=1, c=OLD, w=3.): return f'<g transform="translate({x} {y}) scale({s*k} {s})">' + L('M0 0C14 -20 40 -20 42 0C42 14 22 16 22 4C22 -2 30 -4 32 2M0 0C-4 14 6 26 18 26', c, w / s) + '</g>'
def eyes(rim, deep=BLACK): return mir(f'<path fill="{deep}" stroke="{rim}" stroke-width="5" stroke-linejoin="round" d="{EYE}"/><path fill="none" stroke="{LIT}" stroke-width="1.6" d="M20 -20C34 -40 62 -42 82 -26" opacity=".8"/>')
def fullface(face='iv', trim=GOLD, gem=RED, tears=True):
    """A whole face with nothing behind it, a band of gold over the brow; about 230 wide and 330 high, eyes at y 0."""
    d = 'M0 -128C58 -130 108 -100 112 -46C116 10 100 62 74 104C54 138 28 164 0 166C-28 164 -54 138 -74 104C-100 62 -116 10 -112 -46C-108 -100 -58 -130 0 -128Z'
    b = f'<path fill="url(#{face})" stroke="{BLACK}" stroke-width="4" d="{d}"/>' + f'<path fill="url(#go)" stroke="{OLD}" stroke-width="2.5" d="M0 -128C58 -130 108 -100 112 -46C88 -74 60 -58 40 -62C22 -66 10 -52 0 -30C-10 -52 -22 -66 -40 -62C-60 -58 -88 -74 -112 -46C-108 -100 -58 -130 0 -128Z"/>'
    b += mir(scroll(18, -84, .9, c=OLD) + scroll(62, -84, .72, c=OLD) + ''.join(C(100 - i * 4.6, -70 - i * 6, 3, LIT) for i in range(6))) + B(gem, 'M0 -108L15 -86L0 -60L-15 -86Z', 3, LIT) + P('#ffffff', 'M-5 -92L0 -101L4 -92L0 -88Z').replace('/>', ' opacity=".6"/>')
    b += eyes(trim) + L('M-9 -8C-10 18 -18 32 -21 44C-14 56 -7 50 0 55C7 50 14 56 21 44C18 32 10 18 9 -8', OLD, 3, 'opacity=".75"') + L('M-6 -10C-6 14 -10 30 -8 42', '#fff', 4, 'opacity=".55"')
    b += f'<path fill="{VELVET if face!="bk" else GOLD}" stroke="{WINE}" stroke-width="2.5" d="M-38 92C-22 82 -10 80 0 86C10 80 22 82 38 92C24 110 10 114 0 114C-10 114 -24 110 -38 92Z"/>' + L('M-36 92C-18 96 -8 93 0 96C8 93 18 96 36 92', BLACK, 3)
    if tears: b += mir(f'<path fill="{trim}" stroke="{OLD}" stroke-width="1.5" d="M50 12C58 28 59 36 50 40C41 36 42 28 50 12ZM50 48C55 57 55 62 50 65C45 62 45 57 50 48Z"/>')
    return b + mir(L('M94 0C92 44 74 88 50 118', '#fff', 3, 'opacity=".28"'))
def plumes(c, d, n=7, h=190):
    b = ''
    for i in sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2)):
        a = (i - (n - 1) / 2) * 17; k = h * (1 - abs(a) / 210); b += f'<g transform="rotate({f(a)})"><path fill="{c}" stroke="{d}" stroke-width="2" d="M0 0C-30 {f(-k*.35)} -36 {f(-k*.75)} -8 {f(-k)}C14 {f(-k*1.06)} 26 {f(-k*.9)} 18 {f(-k*.82)}C34 {f(-k*.6)} 22 {f(-k*.25)} 0 0Z"/>' + L(f'M0 0C-6 {f(-k*.4)} -4 {f(-k*.7)} 6 {f(-k*.92)}' + ''.join(f'M{f(-3+j)} {f(-k*(.3+j*.14))}l-14 -16M{f(-3+j)} {f(-k*(.3+j*.14))}l15 -12' for j in range(4)), d, 1.8) + '</g>'
    return b
def half(c='go', gem=RED, fan=None):
    """A half mask that covers the eyes, with or without plumes; about 250 wide, eyes at y 0."""
    d = 'M0 -36C24 -62 74 -70 104 -58C126 -60 134 -76 140 -84C140 -40 128 14 92 34C62 48 36 40 18 18C12 8 6 4 0 4C-6 4 -12 8 -18 18C-36 40 -62 48 -92 34C-128 14 -140 -40 -140 -84C-134 -76 -126 -60 -104 -58C-74 -70 -24 -62 0 -36Z'
    b = put(plumes(*fan), 0, -34) if fan else ''; b += f'<path fill="url(#{c})" stroke="{BLACK}" stroke-width="4" d="{d}"/><path fill="none" stroke="{LIT if c!="go" else OLD}" stroke-width="2" transform="translate(0 -1.500) scale(.94 .9)" d="{d}"/>'
    return b + mir(scroll(88, -14, .8, c=LIT if c == 'bk' else OLD) + scroll(58, 26, .5, c=LIT if c == 'bk' else OLD)) + eyes(GOLD if c != 'go' else OLD) + B(gem, 'M0 -50L12 -34L0 -14L-12 -34Z', 2.5, LIT)
def beak():
    """The long-nosed mask of a plague doctor, from the side; looking left."""
    return f'<path fill="url(#iv)" stroke="{BLACK}" stroke-width="4" d="M78 -96C116 -60 112 20 84 62C60 88 26 78 14 52C-20 52 -90 66 -190 118C-150 50 -90 4 -36 -18C-28 -78 30 -120 78 -96Z"/>' + f'<path fill="{BLACK}" stroke="{GOLD}" stroke-width="6" d="M24 -44A21 19 0 1 1 66 -44A21 19 0 1 1 24 -44Z"/>' + L('M-36 -18C-10 -8 6 20 14 52M-60 10l6 20M-88 28l6 18M-116 48l6 15M-142 68l5 12', OLD, 3) + L('M-168 100C-120 52 -70 20 -28 4', '#fff', 4, 'opacity=".6"') + L('M84 -90C122 -50 118 26 88 66', GOLD, 7) + ''.join(C(-54 + 28 * i * -1, 22 + 19 * i, 2.6, OLD) for i in range(4))
def flame(s=1.): return f'<g transform="scale({s})">' + C(0, -20, 74, 'url(#cg)') + P('#ff9a2e', 'M0 2C-13 -2 -14 -18 -6 -30C-2 -38 0 -44 1 -54C12 -40 17 -22 11 -8C8 0 4 2 0 2Z') + P('#fff3c0', 'M1 0C-6 -4 -6 -14 0 -26C7 -16 8 -6 1 0Z') + '</g>'
def candle(h=90, w=20):
    """A candle with its foot at 0,0."""
    return f'<path fill="url(#wx)" d="M{-w/2} 0V{-h}Q0 {-h-7} {w/2} {-h}V0Z"/><path fill="#fffaf0" d="M{-w/2} {-h}Q0 {-h-7} {w/2} {-h}V{-h+14}Q{f(w*.32)} {-h+34} {f(w*.18)} {-h+16}Q0 {-h+8} {f(-w*.14)} {-h+20}Q{f(-w*.3)} {-h+46} {-w/2} {-h+22}Z"/>' + L(f'M0 {-h-3}v-7', BLACK, 2.5) + put(flame(.8), 0, -h - 8)
def candelabra():
    """Five candles on a gold stand; foot at y 0, about 330 high."""
    b = L('M0 -20V-190M0 -150C-30 -110 -62 -120 -62 -186M0 -150C30 -110 62 -120 62 -186M0 -110C-60 -60 -122 -90 -122 -166M0 -110C60 -60 122 -90 122 -166', OLD, 13) + L('M0 -20V-190M0 -150C-30 -110 -62 -120 -62 -186M0 -150C30 -110 62 -120 62 -186M0 -110C-60 -60 -122 -90 -122 -166M0 -110C60 -60 122 -90 122 -166', GOLD, 8) + L('M-2 -24V-186', LIT, 2)
    b += B('url(#go)', 'M-54 0Q-46 -16 -16 -22Q0 -40 16 -22Q46 -16 54 0Z', 2.5) + B('url(#go)', 'M-14 -78Q0 -100 14 -78Q0 -60 -14 -78ZM-16 -150Q0 -172 16 -150Q0 -132 -16 -150Z', 2)
    return b + ''.join(B('url(#go)', f'M{x-17} {y}H{x+17}L{x+9} {y+13}H{x-9}Z', 2) + put(candle(h, 16), x, y) for x, y, h in ((-122, -166, 62), (122, -166, 70), (-62, -186, 74), (62, -186, 64), (0, -190, 92)))
def curtain(x0, x1, h, n=9, gather=0, seed=1):
    """Velvet hung from x0 to x1, in folds, gold fringe at its foot; gather draws the foot toward x0."""
    r = random.Random(seed); w = (x1 - x0) / n; k = 1 - gather; X = lambda x, t: x0 + (x - x0) * (1 - (1 - k) * t * t * (3 - 2 * t)); b = ''
    for i in range(n):
        a, c = x0 + i * w, x0 + (i + 1) * w; m = a + w * r.uniform(.3, .5)
        side = lambda x: 'L'.join(f'{f(X(x,t/8))} {f(h*t/8)}' for t in range(9)); back = lambda x: 'L'.join(f'{f(X(x,t/8))} {f(h*t/8)}' for t in range(8, -1, -1))
        b += P(WINE, f'M{side(a)}L{back(c)}Z') + P(RED, f'M{side(a+w*.16)}L{back(c-w*.12)}Z') + P(VELVET, f'M{side(m-w*.08)}L{back(m+w*.18)}Z')
    X1 = X(x1, 1); return b + L(f'M{f(x0)} {h}H{f(X1)}', GOLD, 9) + L(''.join(f'M{f(x0+i*7)} {h+4}v13' for i in range(int((X1 - x0) / 7) + 1)), GOLD, 3)
def valance(x0, x1, y=0, n=6, d=70):
    w = (x1 - x0) / n; b = f'<path fill="{WINE}" d="M{x0} {y-300}H{x1}V{y+14}H{x0}Z"/>'
    for i in range(n):
        a = x0 + i * w; b += B(RED, f'M{f(a)} {y}Q{f(a+w/2)} {y+d*2} {f(a+w)} {y}Z', 0, 'none') + L(f'M{f(a)} {y}Q{f(a+w/2)} {y+d*2} {f(a+w)} {y}', GOLD, 7) + ''.join(L(f'M{f(a+w*.06)} {y}Q{f(a+w/2)} {y+d*2*q} {f(a+w*.94)} {y}', WINE if j % 2 else VELVET, 4) for j, q in enumerate((.8, .6, .4, .2)))
    return b + ''.join(L(f'M{f(x0+i*w)} {y-6}v26', GOLD, 5) + B('url(#go)', f'M{f(x0+i*w-9)} {y+18}h18l4 34h-26Z', 1.5) for i in range(n + 1)) + f'<path fill="url(#go)" d="M{x0} {y-10}H{x1}v14H{x0}Z"/>'
def checks(y, h, vx=450, x0=-900, x1=1800, a=CREAM, c=NIGHT, rows=8, n=60, step=150):
    """A checkered floor going back to y; near edge at y+h."""
    t = [(i / rows) ** 1.9 for i in range(rows + 1)]; q = lambda i, j: (vx + (i - n / 2) * step * (.16 + .84 * t[j]), y + h * t[j]); d = ''
    for j in range(rows):
        for i in range(n):
            if (i + j) % 2:
                p = q(i, j), q(i + 1, j), q(i + 1, j + 1), q(i, j + 1)
                if p[3][0] < x1 and p[2][0] > x0: d += 'M' + 'L'.join(f'{f(u)} {f(v)}' for u, v in p) + 'Z'
    return f'<path fill="{c}" d="M{x0} {y}H{x1}V{y+h+2}H{x0}Z"/>' + P(a, d) + f'<path fill="url(#fl)" d="M{x0} {y}H{x1}V{y+h+2}H{x0}Z"/>'
def chandelier():
    b = L('M0 -200V-20', OLD, 6) + L('M0 -20C-40 40 -120 40 -130 -6M0 -20C40 40 120 40 130 -6M0 -30C-24 22 -70 20 -74 -12M0 -30C24 22 70 20 74 -12', GOLD, 7) + B('url(#go)', 'M-16 -40Q0 -64 16 -40Q24 -10 0 28Q-24 -10 -16 -40Z', 2)
    b += L('M-130 0Q-65 60 0 24Q65 60 130 0M-74 -8Q-36 -60 0 -90Q36 -60 74 -8', LIT, 2, 'stroke-dasharray="1 7"') + ''.join(P(LIT, f'M{x} {y}l4 9l-4 7l-4 -7Z') for x, y in ((-100, 30), (-65, 42), (-30, 38), (0, 30), (30, 38), (65, 42), (100, 30)))
    return b + ''.join(put(candle(30, 11), x, y) for x, y in ((-130, -6), (130, -6), (-74, -12), (74, -12)))
def hall():
    """A great hall: pillars, a wide staircase, a chandelier, a checkered floor; 340 high."""
    b = f'<path fill="{NIGHT}" d="M-900 0H1800V240H-900Z"/>' + C(450, 90, 330, 'url(#cg)')
    b += ''.join(B('#2a1216', f'M{x} 240V96A54 54 0 0 1 {x+108} 96V240Z', 5, OLD) + f'<path fill="{WINE}" d="M{x+14} 240V98A40 40 0 0 1 {x+94} 98V240Z"/>' for x in (-820, -600, -380, -160, 60, 732, 952, 1172, 1392, 1612))
    b += ''.join(f'<path fill="#4a2a22" d="M{x} 0h40v240h-40Z"/>' + L(f'M{x+10} 6V236M{x+20} 6V236M{x+30} 6V236', '#2a1216', 3) + f'<path fill="url(#go)" d="M{x-7} 0h54v12h-54ZM{x-7} 228h54v14h-54Z"/>' for x in (-660, -440, -220, 0, 200, 660, 880, 1100, 1320, 1540))
    n = 11; b += ''.join(f'<path fill="{c}" d="M{f(450-w)} {f(y)}H{f(450+w)}V{f(y+11)}H{f(450-w)}Z"/>' for w, y, c in [q for i in range(n) for q in ((86 + i * 9.5, 112 + i * 11.8, '#c9b48e'), (86 + i * 9.5, 119 + i * 11.8, '#6b5334'), (44 + i * 5, 112 + i * 11.8, VELVET), (44 + i * 5, 119 + i * 11.8, WINE))])
    b += B(WINE, 'M364 112V46A86 60 0 0 1 536 46V112Z', 5, GOLD) + f'<path fill="{BLACK}" d="M384 112V52A66 46 0 0 1 516 52V112Z"/>' + mir(L('M88 104L196 236', GOLD, 7) + L(''.join(f'M{f(92+i*12)} {f(110+i*14.6)}v24' for i in range(9)), GOLD, 3.5)).join(('<g transform="translate(450 0)">', '</g>'))
    return b + checks(240, 102) + put(chandelier(), 450, 66, .56)
def gate():
    """Tall iron gates between stone posts, shut; 330 high, foot at y 0."""
    b = ''.join(L(f'M{x} 0V{f(-196-60*math.cos(x/150*1.5))}', GOLD if x % 48 == 0 else '#b98a3a', 5) + P(LIT, f'M{x} {f(-222-60*math.cos(x/150*1.5))}l7 22l-7 10l-7 -10Z') for x in range(-144, 145, 24))
    b += L('M-150 -30H150M-150 -110H150M-150 -122H150M-150 -8H150', '#b98a3a', 5) + L('M0 0V-256', LIT, 5) + ''.join(scroll(x, -68, 1.1, k, GOLD, 4) for x, k in ((14, 1), (-14, -1), (84, 1), (-84, -1))) + ''.join(scroll(x, -160, 1, k, GOLD, 4) for x, k in ((20, 1), (-20, -1), (88, 1), (-88, -1)))
    return b + mir(B('#5a4a46', 'M154 0V-232H214V0Z', 3) + B('#7a6660', 'M146 -232H222V-248H146ZM148 -18H220V0H148Z', 3) + L('M154 -60H214M154 -110H214M154 -160H214M154 -204H214', '#2e2422', 3) + put(flame(1), 184, -272) + B('url(#go)', 'M172 -248H196L202 -270H166Z', 2)) + B('url(#go)', 'M-16 -104H16V-72H-16Z', 2.5) + C(0, -90, 5, BLACK) + L('M0 -88v9', BLACK, 4)
def key(): return C(-70, 0, 26, 'none', f'stroke="{GOLD}" stroke-width="12"') + L('M-42 0H84M58 4V28M78 4V32M68 4V20', GOLD, 12) + L('M-40 -3H80', LIT, 3) + ''.join(C(-70 + 38 * math.cos(a), 38 * math.sin(a), 9, GOLD) for a in (math.pi / 2, math.pi, -math.pi / 2))
def letter():
    """An envelope with a wax seal, no writing on it; middle at 0,0."""
    return B(CREAM, 'M-120 -74H120V74H-120Z', 3) + B('#e2d2ae', 'M-120 -74L0 24L120 -74Z', 3) + L('M-120 74L-28 4M120 74L28 4', '#a88a5a', 2.5) + B(RED, 'M0 -14C18 -18 34 -4 32 14C36 32 18 46 0 42C-20 46 -34 30 -32 14C-36 -4 -18 -20 0 -14Z', 3, WINE) + put(half('go'), 0, 20, .15)
