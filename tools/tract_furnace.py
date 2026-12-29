"""The drawings of the tract design "The fiery furnace" (tools/tracts.py, and its QR code in tools/tract_codes.py), as a heat camera would show Daniel 3: the
image of gold, sixty cubits by six, and everyone fallen down before it but three (3:1-12); the horn, pipe, lyre, trigon, harp and bagpipe (3:5); the furnace seven
times hotter (3:19); the three falling in bound (3:23); four loose, walking in the fire (3:25), the three cool and blue, the fourth only white light, because the
appearance of the fourth is like a son of Gods; the burnt ropes; and the three coming out (3:26-27). Our own drawings."""
from tract_kit import *
import itertools, re
_n = itertools.count()
T = ('#07031f', '#170a52', '#3b1290', '#7d17a0', '#c21d7a', '#e8402f', '#fb7a1c', '#ffb31f', '#ffe35c', '#fffdf0')
COOL = ('#e8402f', '#7d17a0', '#2a1fb0', '#1a50ee'); WARM = ('#3b1290', '#7d17a0', '#c21d7a', '#e8402f', '#fb7a1c'); HOT = ('#7d17a0', '#c21d7a', '#e8402f', '#fb7a1c', '#ffb31f', '#ffe35c')
circ = lambda x, y, r: f'M{f(x-r)} {f(y)}a{f(r)} {f(r)} 0 1 0 {f(2*r)} 0a{f(r)} {f(r)} 0 1 0 {f(-2*r)} 0Z'
def heat(d, cols, w=5, core=''):
    """A shape as the camera sees it: its heat spreading outward in steps; core: what lies warmer or cooler inside it."""
    i = f'ht{next(_n)}'; n = len(cols); q = d if d.startswith('<') else ''.join(f'<path d="{x}"/>' for x in re.findall('M[^M]*', d))
    return f'<defs><g id="{i}" stroke-linejoin="round">{q}</g></defs>' + ''.join(f'<use href="#{i}" fill="{c}"' + (f' stroke="{c}" stroke-width="{2*w*(n-1-k)}"' if k < n - 1 else '') + '/>' for k, c in enumerate(cols)) + core
SOUL = B('#ff961e', 'M-10 -72C-14 -50 -13 -30 -15 -8H15C13 -30 14 -50 10 -72Z') + B(T[7], 'M-5 -66C-8 -48 -7 -32 -8 -18H8C7 -32 8 -48 5 -66Z') + C(0, -90, 5.5, '#ff961e')
CALM = B('#2f86ff', 'M-15 -150C-19 -128 -17 -106 -21 -88H22C18 -106 19 -128 14 -150Z') + B('#57c9ff', 'M-7 -140C-10 -124 -9 -110 -11 -98H11C9 -110 10 -124 7 -140Z') + B('#2f86ff', 'M-8 -184C-10 -200 2 -208 10 -204C15 -198 11 -190 11 -182C9 -172 -6 -172 -8 -184Z')
def arch(x, base, w, top): return f'M{x-w} {base}V{top+w}A{w} {w} 0 0 1 {x+w} {top+w}V{base}Z'
def flames(y, h, step, seed, x0=-900, x1=1800, low=720):
    r = random.Random(seed); x = x0 - 40; d = f'M{x} {low}V{y}'
    while x < x1 + 40: s = r.uniform(.7, 1.3) * step; t = x + s * r.uniform(.35, .7); k = h * r.uniform(.55, 1.08); d += f'C{f(x+s*.02)} {f(y-k*.34)} {f(t-s*.1)} {f(y-k*.5)} {f(t)} {f(y-k)}C{f(t+s*.06)} {f(y-k*.6)} {f(x+s*1.04)} {f(y-k*.4)} {f(x+s)} {y}'; x += s
    return d + f'V{low}Z'
def grid(x0=-900, x1=1800, y0=0, y1=342): i = f'fg{next(_n)}'; return f'<pattern id="{i}" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M5 0H0V5" stroke="#07031f" stroke-width="1" stroke-opacity=".16" fill="none"/></pattern>' + R(x0, y0, x1 - x0, y1 - y0, f'url(#{i})')
def marks(x0, x1, y0, y1, k=34, c='#fffdf0', w=4): return L(f'M{x0} {y0+k}V{y0}H{x0+k}M{x1-k} {y0}H{x1}V{y0+k}M{x1} {y1-k}V{y1}H{x1-k}M{x0+k} {y1}H{x0}V{y1-k}', c, w).replace('round', 'butt', 1)
def scale(x, y0, y1, w=30):
    """The strip of colors beside a heat picture."""
    i = f'fs{next(_n)}'; return lin(i, tuple((k / 9, c) for k, c in enumerate(T[::-1])), 0, y0, 0, y1) + R(x, y0, w, y1 - y0, f'url(#{i})', 3, '#fffdf0') + L(''.join(f'M{x+w+5} {f(y0+(y1-y0)*k/12)}h{10 if k%3 else 18}' for k in range(13)), '#fffdf0', 3)
def walking(cols=COOL, w=5, k=0):
    """One of the three, loose and walking, in his trousers, tunic and cap; 214 high, on 0,0."""
    a = [((-14, -152, 9), (-42, -128, 8), (-58, -100, 6)), ((14, -152, 9), (42, -138, 8), (60, -166, 6))] if k == 0 else [((-14, -152, 9), (-34, -122, 8), (-26, -92, 6)), ((14, -152, 9), (40, -124, 8), (58, -100, 6))] if k == 1 else [((-14, -152, 9), (-46, -150, 8), (-62, -184, 6)), ((14, -152, 9), (46, -152, 8), (62, -186, 6))]
    d = limb([(-6, -90, 16), (-24, -50, 13), (-46, -14, 9)]) + 'M-56 -14L-40 -10L-24 -2V2H-58Z' + limb([(8, -90, 16), (26, -52, 13), (32, -12, 9)]) + 'M22 -12L40 -12L58 -2V2H22Z' + 'M-24 -160C-30 -130 -26 -104 -34 -76H36C28 -104 30 -130 22 -160Q0 -170 -24 -160Z' + limb(a[0]) + limb(a[1]) + circ(1, -180, 15) + 'M-17 -180C-20 -204 -2 -218 14 -212C24 -206 20 -192 19 -180Z'
    return heat(d, cols, w, L('M-7 -78L-23 -50L-42 -20M9 -78L25 -52L30 -20', '#2f86ff', 9) + CALM)
def bound():
    """One of them bound, 214 long, on 0,0."""
    d = 'M-22 -160C-31 -120 -27 -60 -17 -10L-20 2H20L17 -10C27 -60 31 -120 22 -160Q0 -170 -22 -160Z' + circ(0, -180, 15) + 'M-17 -180C-20 -204 -8 -216 0 -216C8 -216 20 -204 17 -180Z'
    return heat(d, COOL, 5, CALM + L('M0 -80V-24', '#2f86ff', 16)) + ''.join(L(f'M{-w} {y+3}Q0 {y+11} {w} {y+3}M{-w} {y+12}Q0 {y+20} {w} {y+12}', c, q) for y, w in ((-140, 27), (-104, 27), (-66, 25), (-32, 20)) for c, q in (('#e8402f', 8), ('#ffe35c', 4)))
def light(x, y, h, w=54):
    """The fourth: only light."""
    i = f'fl{next(_n)}'; g = f'fh{next(_n)}'
    return f'<radialGradient id="{i}"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#fff" stop-opacity=".96"/><stop offset=".74" stop-color="#fffdf0" stop-opacity=".55"/><stop offset="1" stop-color="#fff6c0" stop-opacity="0"/></radialGradient><ellipse cx="{x}" cy="{y-h*.5}" rx="{w*2.1}" ry="{h*.72}" fill="url(#{i})" opacity=".8"/><ellipse cx="{x}" cy="{y-h*.5}" rx="{w}" ry="{h*.6}" fill="url(#{i})"/>' + rays(x, y - h * .5, h * .9, 28, '#fffdf0', .3, .06, math.tau + .06, .3, w * .8)
BOW = 'M-32 0C-38 -16 -31 -33 -12 -34C3 -34 17 -25 27 -13L35 -3Q36 0 32 0Z' + limb([(22, -13, 5), (38, -4, 4.4), (53, -3, 3.6)]) + circ(35, -9, 9)
STAND = 'M-10 -81C-17 -78 -18 -64 -17 -46C-18 -28 -21 -12 -22 0H22C21 -12 18 -28 17 -46C18 -64 17 -78 10 -81Q0 -84 -10 -81Z' + circ(0, -91, 10) + limb([(-11, -74, 6.8), (-19, -55, 6.4), (-20, -38, 5)])
MAN = STAND + limb([(11, -74, 6.8), (19, -55, 6.4), (20, -38, 5)]); POINT = STAND + limb([(11, -74, 6.8), (30, -76, 6.4), (50, -84, 5)]); KING = POINT + 'M-11 -98L-14 -116L-6 -108L0 -120L6 -108L14 -116L11 -98Z'
DEAD = 'M-44 0C-49 -7 -40 -14 -24 -14C-6 -19 16 -20 31 -14C36 -10 35 -3 33 0Z' + circ(45, -9, 9) + limb([(18, -13, 5), (34, -5, 4.4), (56, -2, 3.4)]) + limb([(-30, -8, 6), (-48, -24, 5), (-62, -2, 4)])
used = lambda i, s: (f'<defs><g id="{i}">{s}</g></defs>', lambda x, y, k=1, g=1, a=0: f'<use href="#{i}" transform="translate({f(x)} {f(y)})' + (f' rotate({a})' if a else '') + (f' scale({k*g:.2f} {k})' if k != 1 or g != 1 else '') + '"/>')
def mouth(x, base, w, top, ring=54, n=17, inner=True):
    """The door of the furnace, with the bricks over it, and its heat."""
    b = B(T[5], arch(x, base, w + ring, top - ring)) + L(''.join(f'M{f(x-math.cos(a)*(w+3))} {f(top+w-math.sin(a)*(w+3))}L{f(x-math.cos(a)*(w+ring-3))} {f(top+w-math.sin(a)*(w+ring-3))}' for a in (math.pi * i / n for i in range(n + 1))) + ''.join(f'M{x-w-ring+3} {y}H{x-w-3}M{x+w+3} {y}H{x+w+ring-3}' for y in range(int(top + w + 34), int(base), 34)), T[4], 5)
    return b + (''.join(B(c, arch(x, base, w * k, top + (1 - k) * w * 1.1)) for k, c in ((1, T[6]), (.87, '#ff961e'), (.72, T[7]), (.52, '#ffcb3a'))) if inner else B(T[6], arch(x, base, w, top)))
def cover(x0=-1300, x1=2300, y0=-900):
    b = R(x0, y0, x1 - x0, 1620, T[0]) + ''.join(B(c, arch(450, 720, w, t)) for w, t, c in ((1560, -1560, '#0c0533'), (1230, -1120, '#12074a'), (960, -780, T[1]), (760, -560, '#270d70'), (600, -384, T[2]), (490, -258, '#5a149a'), (404, -160, T[3]), (344, -92, '#a01a8e'), (304, -44, T[4]), (276, -10, '#d92c56')))
    b += mouth(450, 600, 206, 66) + clip('fclipc', arch(450, 600, 206, 66), B('#ffa21f', flames(600, 420, 74, 3, 240, 660)) + B('#ffc02c', flames(600, 330, 66, 4, 240, 660)) + B('#ffd84a', flames(600, 236, 58, 5, 240, 660)) + light(498, 590, 340, 50) + put(walking(k=1), 296, 568, .94) + put(walking(k=0), 394, 576, 1) + turn(walking(k=2), 590, 570, 0, .96, -1) + B(T[6], flames(606, 104, 56, 6, 240, 660)) + B(T[7], flames(608, 74, 48, 7, 240, 660)) + B(T[8], flames(612, 46, 38, 8, 240, 660)))
    b += R(x0, 600, x1 - x0, 130, T[3]) + ''.join(B(c, f'M{450-w} 600A{w} {h} 0 0 0 {450+w} 600Z') for w, h, c in ((780, 110, T[4]), (560, 74, T[5]), (400, 46, T[6]), (290, 26, T[7]), (200, 12, T[8])))
    d, D = used('fud', heat(DEAD, WARM, 3)); m, M_ = used('fum', heat(MAN, WARM, 3.4, SOUL)); k, K = used('fuk', heat(KING, WARM, 3.4, SOUL))
    b += d + m + k + D(236, 636, 1.15, -1) + D(668, 638, 1.15) + K(90, 618, 1.8) + ''.join(M_(x, 618 - (i % 2) * 12, 1.72) for i, x in enumerate((0, -86, -168, -262, -340, -430, -520, -610, -700, -800, -900, -990, -1090, -1180, 800, 884, 972, 1060, 1150, 1240, 1330, 1420, 1520, 1610, 1700, 1800, 1890, 1990, 2090, 2190)))
    return b + grid(x0, x1, y0, 720)
def one():
    """The image of gold in the plain of Dura."""
    b = ''.join(R(-900, y, 2700, h, c) for y, h, c in ((0, 342, T[1]), (0, 70, T[0]), (150, 200, '#270d70'), (196, 150, T[2]), (250, 92, '#5a149a')))
    img = 'M-30 0V-10H30V0ZM-22 -10V-20H22V-10ZM-13 -20C-16 -90 -17 -170 -15 -226C-15 -240 -9 -246 -6 -248V-256H6V-248C9 -246 15 -240 15 -226C17 -170 16 -90 13 -20Z' + circ(0, -266, 13) + 'M-13 -270L-15 -292H15L13 -270Z'
    b += put(heat(img, ('#5a149a', '#a01a8e', '#d92c56', '#fb7a1c', '#ffb31f', '#ffe35c'), 5, B(T[9], 'M-6 -232C-8 -170 -8 -90 -6 -30H6C8 -90 8 -170 6 -232Z')), 372, 318, .95); d, W = used('fu1b', heat(BOW, WARM, 2.6)); s, A = used('fu1s', heat(BOW, WARM[1:], 2.2)); r = random.Random(12)
    b += d + s
    for y, k, st in ((236, .5, 62), (258, .68, 84), (286, .9, 112), (326, 1.16, 144)): b += ''.join(W(x + r.randint(-6, 6), y, k, 1 if x < 372 else -1) for x in range(-890, 1800, st) if not (abs(x - 372) < 40 * k + 22 and y > 250) and not (498 < x < 668 and y in (286, 326)))
    return b + ''.join(put(walking(('#5a149a', '#3a1fb8', '#2a1fb0', '#1a50ee'), 4, k), x, 322, .68) for x, k in ((522, 1), (578, 1), (634, 1))) + grid()
def music():
    """The sound of the horn, pipe, lyre, trigon, harp and bagpipe."""
    st = lambda d: L(d, T[8], 2.6); H = lambda d: heat(d, HOT[:5], 3)
    a = [H(limb([(-52, 34, 4), (-14, 32, 8), (24, 8, 13), (42, -36, 21)])),
         H(limb([(-50, -2, 4), (0, -18, 5), (50, -34, 7)]) + limb([(-50, -2, 4), (0, 8, 5), (50, 20, 7)])) + ''.join(C(x, y, 2.6, T[3]) for x, y in ((0, -18), (14, -23), (28, -27), (0, 8), (14, 12), (28, 15))),
         H('M-36 -46C-46 0 -42 32 0 48C42 32 46 0 36 -46L25 -44C31 -6 26 14 0 28C-26 14 -31 -6 -25 -44ZM-46 -54H46V-43H-46Z') + st('M-14 -44L-8 22M-5 -44L-3 26M5 -44L3 26M14 -44L8 22'),
         heat('<path fill-rule="evenodd" d="M-46 44H50L-16 -52ZM-28 33L-13 -26L29 33Z"/>', HOT[:5], 3) + st('M-20 34L-14 -22M-8 34L-6 -16M4 34L2 -5M16 34L12 10'),
         H(limb([(-30, 46, 11), (-40, 6, 10), (-18, -36, 7), (38, -52, 5)]) + limb([(-30, 46, 11), (10, 42, 9), (42, 28, 5)])) + st('M-22 -28L-16 40M-8 -38L-4 42M8 -44L8 40M22 -48L22 36M34 -50L36 30'),
         H('M-42 12C-46 -22 -8 -32 20 -16C42 -4 38 26 8 32C-16 36 -38 32 -42 12Z' + limb([(-30, -8, 4), (-46, -50, 6)]) + limb([(16, -14, 4), (36, -52, 7)]) + limb([(22, 22, 5), (54, 46, 5)]))]
    b = R(-900, 0, 2700, 182, T[1]) + ''.join(R(-900, y, 2700, h, T[2], x_='opacity=".55"') for y, h in ((0, 30), (152, 30))); d = ''; fs = []
    for i, s in enumerate(a): q, F = used(f'fu2{i}', s); d += q; fs.append(F)
    return b + d + ''.join(fs[i % 6](x, 92, 1.12) for i, x in enumerate(range(-834, 1860, 132))) + grid(y1=182)
def two():
    """Seven times hotter: seven steps of fire."""
    return R(-900, 0, 2700, 342, T[1]) + ''.join(B(c, flames(y, h, s, 20 + i, low=350)) for i, (y, h, s, c) in enumerate(((210, 190, 150, T[2]), (236, 180, 134, T[3]), (262, 168, 118, T[4]), (288, 156, 104, T[5]), (312, 138, 92, T[6]), (334, 116, 80, T[7]), (352, 84, 66, T[8])))) + grid()
def three():
    """And these three men fell down bound into the midst of the furnace."""
    b = R(-900, 0, 2700, 342, T[3]) + ''.join(B(c, flames(y, h, s, 30 + i, low=350)) for i, (y, h, s, c) in enumerate(((210, 230, 170, T[4]), (250, 230, 150, T[5]), (290, 220, 130, T[6]))))
    d, D = used('fu3', bound()); b += d + D(306, 176, .9, 1, 118) + D(520, 40, .9, 1, 196) + D(690, 250, .9, 1, -128) + D(-200, 176, .9, 1, 118) + D(30, 40, .9, 1, 200) + D(1080, 40, .9, 1, 166) + D(1390, 196, .9, 1, -110)
    return b + ''.join(B(c, flames(y, h, s, 40 + i, low=350)) for i, (y, h, s, c) in enumerate(((330, 116, 92, T[7]), (350, 84, 70, T[8]), (362, 50, 54, T[9])))) + grid()
def ropes():
    """What the fire did burn: the ropes."""
    b = R(-900, 0, 2700, 182, T[0]) + B(T[1], flames(190, 90, 190, 51, low=200)); r = random.Random(52)
    pc = lambda n: heat(limb([(-n, 6, 7), (-n * .3, -7, 8), (n * .4, 7, 8), (n, -5, 7)]), (T[1], T[2], T[3]), 4) + L(''.join(f'M{x-4} {-7+(x%26)/6:.0f}l9 13' for x in range(int(-n) + 14, int(n) - 8, 13)), T[4], 3) + glow(f'fr{n}a', -n, 6, 26, T[6], 1) + glow(f'fr{n}b', n, -5, 26, T[6], 1) + C(-n, 6, 8, T[8]) + C(n, -5, 8, T[8]) + C(-n - 1, 6, 4.4, T[9]) + C(n + 1, -5, 4.4, T[9])
    q = ''; fs = []
    for n in (46, 66, 88): e, F = used(f'fu5{n}', pc(n)); q += e; fs.append(F)
    b += q + ''.join(fs[i % 3](x, 50 + (i % 2) * 78 + r.randint(-10, 10), 1, 1, r.randint(-32, 32)) for i, x in enumerate(range(-880, 1840, 92)))
    return b + ''.join(C(r.uniform(-900, 1800), r.uniform(6, 176), r.uniform(1.4, 3), r.choice((T[6], T[7], T[5]))) for _ in range(150)) + grid(y1=182)
def four():
    """The fire had no power on their bodies."""
    b = R(-900, 0, 2700, 342, T[1]) + ''.join(B(c, arch(700, 300, w, t)) for w, t, c in ((620, -470, '#270d70'), (480, -290, T[2]), (380, -170, '#5a149a'), (300, -84, T[3]), (240, -30, T[4]))) + mouth(700, 300, 128, 62, 40, 13) + clip('fclip4', arch(700, 300, 128, 62), B(T[7], flames(300, 200, 60, 61, 560, 840)) + B(T[8], flames(304, 120, 48, 62, 560, 840)) + B(T[9], flames(310, 50, 40, 63, 560, 840)))
    b += R(-900, 298, 2700, 50, T[3]) + ''.join(B(c, f'M{700-w} 298A{w} {h} 0 0 0 {700+w} 298Z') for w, h, c in ((620, 90, T[4]), (440, 60, T[5]), (280, 34, T[6])))
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="5" fill="#1a50ee" stroke="#7d17a0" stroke-width="3"/>' for x, y in ((556, 320), (584, 332), (616, 318), (646, 330), (520, 333), (486, 322), (450, 334))) + ''.join(turn(walking(k=k), x, 316, 0, .95, -1) for x, k in ((300, 1), (398, 0), (504, 1)))
    m, M_ = used('fu4m', heat(MAN, WARM, 3.4, SOUL)); p, K = used('fu4p', heat(KING, WARM, 3.4, SOUL)); n, N = used('fu4n', heat(POINT, WARM, 3.4, SOUL))
    return b + m + p + n + K(136, 318, 1.6) + ''.join((M_, N, M_)[i % 3](x, 318 - (i % 2) * 10, 1.46) for i, x in enumerate((48, -24, -98, -172, -250, -330, -420, -500, -590, -680, -770, -860))) + ''.join((M_, N, M_)[i % 3](x, 318 - (i % 2) * 10, 1.46, -1) for i, x in enumerate((940, 1016, 1100, 1186, 1270, 1360, 1450, 1540, 1630, 1720))) + grid()
