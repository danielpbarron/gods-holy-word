"""The drawings of the tract design "Daniel 7" (tools/tracts.py, and its QR code in tools/tract_codes.py), painted like an old book of the visions, in flat bands
of strong color: the four winds of the heavens stirring up the great sea, the four beasts that came up from it as Daniel 7:2-8 describes them, the river of fire
and the opened books (7:10). Our own drawings. Neither the Ancient of Days, nor the one like a son of man, nor a
throne is drawn, and nothing says which kingdoms the beasts are."""
import math, random
from tract_creatures import P, f, put, limb
INK, SAF, VER, BLUE, PLUM, GRN, PARCH, SKY, ROSE, OCH, IRON, BRZ = '#1c1220', '#f3b32b', '#cf3a1e', '#1f3f86', '#4b2350', '#2f7a5a', '#f8ead0', '#86b8d8', '#e58a72', '#d98a1c', '#aeb9c6', '#c98a2e'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
L = lambda d, c=INK, w=4: f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'
C = lambda x, y, r, c, w=0: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{INK}" stroke-width="{w}"' if w else '') + '/>'
R = lambda x, y, w, h, c: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}"/>'
dots = lambda pts, c=PARCH, r=3.2: ''.join(C(x, y, r, c) for x, y in pts)
turn = lambda s, a, x=0, y=0, k=1, g=1: f'<g transform="translate({f(x)} {f(y)}) scale({f(k*g)} {k}) rotate({a})">{s}</g>'
def eye(x, y, s=1, look=2):
    """The wide eye of the old painters."""
    return f'<g transform="translate({f(x)} {f(y)}) scale({s})">' + B('#fff', 'M-13 1Q0 -13 13 0Q0 10 -13 1Z', 3) + C(look, -1, 4.6, INK) + '</g>'
def leg(pts, c, claw=PARCH, g=1):
    """A leg ending in a paw with claws; pts as for limb, the last at the ground."""
    x, y, w = pts[-1]; x += 5 * g; y = -1; return B(c, limb((*pts[:-1], (x - 5 * g, -14, w)))) + B(c, f'M{f(x-15*g)} {y+4}C{f(x-15*g)} {y-14} {f(x+14*g)} {y-16} {f(x+22*g)} {y-4}L{f(x+22*g)} {y+4}Z') + ''.join(B(claw, f'M{f(x+(4+q*8)*g)} {y+4}l{f(4*g)} -7l{f(5*g)} 8Z', 2) for q in range(3))
def tail(c, tuft=None, s=1):
    return B(c, limb([(-108, -112, 8), (-150, -104, 7), (-168, -140, 6), (-146, -172, 5), (-160, -204, 4)])) + (B(tuft, 'M-160 -196C-182 -204 -176 -232 -156 -240C-140 -228 -138 -206 -160 -196Z') if tuft else '')
BODY = 'M-116 -128C-70 -150 20 -140 84 -158C120 -164 134 -120 118 -92C104 -70 74 -62 40 -62C0 -50 -40 -58 -78 -58C-122 -62 -142 -108 -116 -128Z'
def wing(c=SAF, a=VER, b=BLUE, n=6, s=1):
    """An eagle's wing raised, its shoulder at 0,0: three rows of feathers."""
    o = ''
    for i in range(n): t = i / (n - 1); o += f'<g transform="rotate({f(-78+t*66)})">' + B((b, c)[i % 2], f'M0 -11C50 -20 {f(110-t*18)} -16 {f(150-t*34)} 0C{f(110-t*18)} 14 50 16 0 11Z', 3.5) + L(f'M56 0H{f(128-t*30)}', PARCH, 2.5) + '</g>'
    for i in range(n - 1): t = i / (n - 2); o += f'<g transform="rotate({f(-74+t*60)})">' + B(a, f'M0 -10C30 -16 60 -13 {f(82-t*12)} 0C60 12 30 13 0 10Z', 3) + '</g>'
    return o + B(c, 'M-14 8C-22 -20 4 -44 26 -38C44 -30 44 0 28 12C12 22 -8 20 -14 8Z') + dots([(2, -8), (14, -18), (24, -6), (10, 4)], INK, 2.6)
def lion_head():
    b = ''.join(f'<g transform="rotate({a})">' + B((VER, SAF)[i % 2], 'M-14 -34C-18 -54 -8 -66 2 -78C10 -62 18 -52 14 -34Z', 3) + '</g>' for i, a in enumerate(range(-200, 20, 22)))
    return b + C(0, 0, 44, VER, 4) + B(OCH, 'M-26 -26C-24 -46 -6 -48 -2 -32C20 -40 38 -26 44 -14L64 -8C74 -2 72 10 64 14L48 16L58 24C56 36 40 36 28 32C4 34 -22 22 -28 0Z') + eye(20, -12, .95, 3) + P(INK, 'M56 -8L70 -4L66 5Z') + L('M34 17L62 13M8 6Q16 12 14 22', INK, 3) + P('#fff', 'M44 17l5 8l5 -9Z') + L('M-17 -28Q-13 -36 -8 -29', VER, 4)
def lion(wings=True, plucked=False):
    """"like a lion, and had eagle's wings"; faces right, stands on 0,0, about 260 high."""
    b = tail(OCH, VER) + leg([(-74, -96, 24), (-60, -52, 13), (-72, -8, 9)], '#b56f12') + leg([(72, -100, 20), (92, -52, 12), (108, -8, 9)], '#b56f12')
    if wings: b += turn(wing(), -16, 6, -140, .98, -1)
    b += B(OCH, BODY) + L('M-96 -104Q-60 -122 -22 -112M-90 -86Q-50 -98 -10 -90', INK, 3) + dots([(-60 + 22 * i, -76 + (i % 2) * 4) for i in range(6)]) + leg([(-96, -98, 28), (-104, -54, 14), (-98, -8, 10)], OCH) + leg([(82, -108, 26), (70, -54, 13), (64, -8, 10)], OCH)
    if wings: b += turn(wing(), -4, 30, -136, 1.08, -1)
    return b + put(lion_head(), 122, -168, 1.02)
def lion_man():
    """"made to stand on two feet like a man, and a man's heart was given to it"; stands on 0,0, about 290 high."""
    b = B(OCH, limb([(-24, -96, 8), (-66, -70, 7), (-84, -104, 6), (-70, -134, 5)])) + B(VER, 'M-70 -128C-92 -138 -84 -164 -66 -168C-52 -156 -52 -136 -70 -128Z')
    b += leg([(16, -100, 22), (28, -52, 13), (22, -8, 10)], '#b56f12') + B('#b56f12', limb([(18, -190, 14), (62, -168, 11), (88, -196, 9)])) + C(92, -202, 13, '#b56f12', 4) + B(OCH, 'M-34 -206C-10 -224 30 -218 38 -190C46 -150 42 -110 30 -88C10 -74 -24 -76 -36 -92C-50 -130 -46 -180 -34 -206Z') + leg([(-14, -98, 26), (-20, -52, 14), (-24, -8, 10)], OCH)
    return b + B(VER, 'M10 -146C-6 -160 -10 -176 2 -178C8 -178 10 -174 10 -170C12 -176 18 -180 24 -176C32 -170 24 -156 10 -146Z', 3) + B(OCH, limb([(-20, -190, 16), (-34, -146, 12), (-4, -118, 10)])) + C(2, -116, 13, OCH, 4) + put(lion_head(), 6, -246, .94)
def feather(c): return B(c, 'M0 -44C16 -30 16 10 0 30C-16 10 -16 -30 0 -44Z', 3) + L('M0 -30V46', INK, 3)
def bear():
    """"raised up on one side, and had three ribs in its mouth between its teeth"; faces right."""
    c, k, m = '#7a4326', '#56301f', '#a8683c'
    b = leg([(-80, -86, 28), (-70, -46, 17), (-60, -8, 13)], k) + leg([(80, -128, 24), (118, -96, 16), (138, -84, 12)], k)
    b += B(c, 'M-138 -92C-150 -136 -96 -156 -50 -160C-10 -196 60 -218 104 -196C140 -170 130 -116 100 -98C60 -76 10 -62 -40 -50C-96 -40 -130 -62 -138 -92Z') + C(-138, -118, 13, c, 4)
    b += ''.join(L(f'M{x} {y}q9 9 4 20', k, 5) for x, y in ((-104, -126), (-76, -136), (-48, -136), (-16, -150), (14, -168), (46, -180), (-88, -96), (-54, -104), (-20, -114), (16, -128), (50, -144), (-30, -84), (10, -96)))
    b += leg([(-104, -86, 32), (-112, -46, 19), (-104, -8, 14)], c) + leg([(74, -116, 28), (68, -56, 17), (70, -8, 13)], c)
    h = C(-24, -40, 15, c, 4) + C(-24, -40, 6, ROSE) + B(c, 'M-40 -8C-44 -44 -10 -56 16 -44L46 -26L82 -20C92 -14 90 -2 82 2L44 8L70 26C66 42 40 42 20 34C-10 40 -36 24 -40 -8Z') + P(VER, 'M34 8L80 3L66 24Z') + eye(18, -24, .95, 3) + P(INK, 'M72 -21L90 -17L84 -6Z')
    ribs = ''.join(turn(L('M-14 0Q34 -20 72 6', INK, 14) + C(74, 8, 9, INK) + L('M-14 0Q34 -20 72 6', PARCH, 7.5) + C(74, 8, 5.5, PARCH), a, 52, 8 + a * .1) for a in (-30, 4, 38))
    h += ribs + ''.join(P('#fff', f'M{x} {y}l5 {q}l5 {-q}Z') for x, y, q in ((42, 4, 12), (56, 3, 12), (70, 1, 11), (46, 17, -10), (58, 24, -10)))
    return b + put(h, 126, -186, 1.05)
def cat_head():
    b = C(-14, -26, 10, SAF, 3.5) + B(SAF, 'M-28 -4C-32 -32 0 -40 16 -26L42 -14C52 -8 50 4 42 8L28 10L38 18C32 28 14 26 6 22C-12 24 -26 14 -28 -4Z') + eye(10, -12, .72, 3) + P(INK, 'M36 -16L50 -10L45 -3Z') + L('M16 11L40 7', INK, 3) + P('#fff', 'M26 11l4 6l4 -7Z')
    return b + dots([(-12, -4), (-4, 10), (-16, 8), (-2, -26)], INK, 3)
def leopard():
    """"like a leopard, which had on its back four wings of a bird. The beast also had four heads"; faces right."""
    r = random.Random(4); b = tail(SAF) + ''.join(L(f'M{x} {y}l10 3', INK, 4) for x, y in ((-158, -108), (-172, -140), (-156, -166), (-162, -188))) + leg([(-74, -96, 22), (-60, -52, 12), (-72, -8, 9)], OCH) + leg([(72, -100, 18), (94, -52, 11), (110, -8, 8)], OCH)
    w = wing(SKY, BLUE, GRN, 5); b += turn(w, -34, 34, -142, .74, -1) + turn(w, -20, -34, -138, .74, -1)
    N = ((60, -196, 176, -86, 1), (92, -206, 190, -148, 1), (72, -226, 172, -212, 1), (46, -240, 122, -262, 1))
    for i, (mx, my, x, y, s) in enumerate(reversed(N)): b += B(SAF, limb([(74, -124, 24), ((74 + x) / 2 + (6, 0, -4, 0)[i] - (14 if i == 0 else 0), (-124 + y) / 2 - (0, 6, 10, 0)[i], 15), (x - 12, y + 6, 13)]))
    b += B(SAF, BODY)
    for x, y in ((-104, -112), (-78, -122), (-50, -126), (-22, -122), (6, -128), (36, -134), (66, -138), (-90, -88), (-60, -98), (-32, -98), (-4, -102), (26, -108), (56, -112), (86, -118), (-66, -74), (-36, -74), (-6, -78), (24, -82), (54, -86)): b += f'<path fill="{OCH}" stroke="{INK}" stroke-width="4" stroke-dasharray="7 5" d="M{x-8} {y}a8 7 0 1 0 16 0a8 7 0 1 0 -16 0Z"/>'
    b += leg([(-96, -98, 26), (-104, -54, 13), (-98, -8, 10)], SAF) + leg([(82, -108, 24), (70, -54, 12), (64, -8, 9)], SAF) + dots([(-98, -70), (-106, -50), (-98, -34), (72, -74), (66, -52), (70, -34), (84, -92)], INK, 4)
    b += turn(w, -22, 52, -132, .84, -1) + turn(w, -6, -18, -130, .84, -1)
    return b + ''.join(put(cat_head(), x, y, .95) for _, _, x, y, _ in reversed(N))
def horn(h, c=PARCH, w=9, bend=10): return B(c, f'M{-w} 0C{-w} {f(-h*.5)} {f(bend-w*.5)} {f(-h*.8)} {bend} {-h}C{f(bend+w*.3)} {f(-h*.7)} {w} {f(-h*.4)} {w} 0Z', 3.2) + L(f'M{-w+2} {f(-h*.22)}Q0 {f(-h*.12)} {w-1} {f(-h*.24)}M{-w+3} {f(-h*.44)}Q{bend*.3:.0f} {f(-h*.36)} {w-1} {f(-h*.46)}', INK, 2.4)
def little(h=92):
    """The little horn: "eyes like the eyes of a man, and a mouth speaking great things"."""
    return B(VER, f'M-17 0C-24 {-h*.5:.0f} -10 {-h*.84:.0f} 8 {-h}C10 {-h*.8:.0f} 26 {-h*.5:.0f} 18 0Z') + eye(-7, -h * .56, .62, 1) + eye(12, -h * .56, .62, 1) + B(INK, f'M-9 {-h*.3:.0f}Q2 {-h*.42:.0f} 14 {-h*.3:.0f}Q4 {-h*.08:.0f} -9 {-h*.3:.0f}Z', 0) + P('#fff', f'M-5 {-h*.31:.0f}Q2 {-h*.37:.0f} 10 {-h*.31:.0f}Z')
def fourth(small=True):
    """"a fourth beast, dreadful and terrible and exceedingly strong": iron teeth, claws of bronze (7:19), ten horns, and the little one. Faces right."""
    c, k, m = '#5a2a66', '#3a1a46', '#8a4a94'
    b = B(c, limb([(-120, -104, 18), (-172, -84, 14), (-206, -124, 11), (-180, -166, 8), (-204, -204, 4)])) + B(VER, 'M-204 -196L-226 -210L-206 -238L-186 -212Z') + leg([(-80, -96, 30), (-58, -52, 18), (-66, -8, 14)], k, BRZ) + leg([(70, -106, 26), (104, -62, 17), (118, -10, 13)], k, BRZ)
    b += B(c, 'M-138 -120C-96 -168 -20 -166 40 -178C70 -220 90 -238 128 -236C170 -226 160 -160 138 -112C116 -74 70 -56 20 -54C-30 -44 -80 -48 -112 -60C-146 -74 -156 -100 -138 -120Z') + ''.join(B(VER, f'M{x} {y}l10 -24l14 20Z', 3) for x, y in ((-122, -134), (-94, -148), (-64, -156), (-32, -160), (0, -166)))
    b += ''.join(L(f'M{x} {y}q11 13 22 0', m, 4) for j in range(5) for x in range(-118 + (j % 2) * 11 + j * 4, 126 - j * 8, 24) for y in (-132 + j * 16,) if not (j == 0 and x < -100))
    b += leg([(-104, -96, 34), (-116, -50, 20), (-108, -10, 16)], c, BRZ) + leg([(84, -116, 32), (66, -58, 19), (62, -10, 15)], c, BRZ)
    hx = [(-40 + i * 9.6, -34 - 20 * math.sin((i + .5) / 10 * math.pi)) for i in range(10)]
    h = ''.join(f'<g transform="translate({f(x)} {f(y)}) rotate({f(-40+i*8.4)})">{horn(58 + (i % 2) * 12, (PARCH, SAF)[i % 2], 7, 8)}</g>' for i, (x, y) in enumerate(hx))
    if small: h += f'<g transform="translate(8 -50) rotate(4)">{little(84)}</g>'
    h += B(c, 'M-50 4C-60 -36 -20 -58 18 -50C40 -46 56 -36 74 -32L108 -30C120 -22 116 -10 106 -6L40 2L98 34C94 52 60 54 26 44C-14 48 -44 34 -50 4Z') + P(VER, 'M30 2L104 -5L92 30L40 24Z') + B(SAF, 'M44 18Q74 8 96 18Q80 20 64 30Z', 2.5) + eye(24, -26, 1.15, 4) + L('M6 -44Q26 -50 42 -36', INK, 6) + P(INK, 'M98 -29L114 -26L106 -17Z') + L('M-22 6Q-10 22 6 22M-34 -4Q-24 14 -10 28', m, 4)
    h += ''.join(B(IRON, f'M{f(40+i*12)} {f(1-i*1.3)}l6 17l6 -18Z', 2) for i in range(6)) + ''.join(B(IRON, f'M{f(42+i*11)} {f(5+i*5.6)}l4 -14l8 18Z', 2) for i in range(5))
    return b + put(h, 146, -214, 1.05)
# ---- the great sea, the winds, the fire
def waves(y, h, c=BLUE, k=SKY, x0=-900, x1=1800, s=60, w=5):
    """A row of curling waves, its crest at y."""
    d = f'M{x0} {y+h}V{y}'
    for x in range(x0, x1, s): d += f'c{s*.3:.0f} 2 {s*.44:.0f} -10 {s*.4:.0f} -30c{s*.34:.0f} 2 {s*.34:.0f} 24 {s*.1:.0f} 22c{s*.1:.0f} 8 {s*.3:.0f} 8 {s*.5:.0f} 8'
    return B(c, d + f'V{y+h}Z', 4) + ''.join(L(f'M{x+4} {y+16}q{s*.25:.0f} 14 {s*.5:.0f} 2t{s*.4:.0f} 0', k, w) for x in range(x0, x1, s))
def sea(y, n=3, h=46, x0=-900, x1=1800):
    return ''.join(waves(y + i * h, h + 40, (BLUE, '#2f63a8', '#17306a')[i % 3], (SKY, PARCH, SKY)[i % 3], x0 - (i % 2) * 30, x1) for i in range(n))
def wind(c=PARCH, k=SKY):
    """One of the four winds of the heavens, blowing right: streams that curl at the end; about 300 wide."""
    return ''.join(L(d, INK, 15) + L(d, q, 8) for d, q in (('M-150 -20C-90 -44 -30 4 40 -20C96 -40 140 -26 132 4C124 26 94 18 100 0', c), ('M-130 10C-80 -8 -30 34 30 14C64 4 84 24 72 42C60 54 40 44 48 32', k), ('M-160 40C-110 24 -70 58 -20 44', c), ('M-110 -48C-60 -66 -10 -36 40 -54C66 -62 78 -46 66 -36', k)))
def night(y0, cs, h, x0=-900, w=2700, seed=1):
    """Flat bands of color one over the other, with stars."""
    r = random.Random(seed); b = ''
    for i, c in enumerate(cs):
        b += R(x0, y0 + i * h, w, h + 1, c) + (L(f'M{x0} {y0+i*h}H{x0+w}', INK, 4) if i else '')
        b += ''.join(star(x + r.randint(-20, 20), y0 + i * h + h * r.uniform(.25, .7), r.uniform(.6, 1), PARCH if c not in (SAF, PARCH) else VER) for x in range(x0 + 40, x0 + w, 150))
    return b
def star(x, y, s=1, c=PARCH): return f'<path fill="{c}" transform="translate({f(x)} {f(y)}) scale({f(s)})" d="M0 -13L3 -4L12 -6L5 1L10 9L1 6L-3 14L-4 5L-13 4L-5 -1L-9 -9L-2 -5Z"/>'
def ground(y, c=GRN, k=SAF): return B(c, f'M-900 {y+90}V{y}' + ''.join(f'q22 -14 45 0' for _ in range(60)) + f'V{y+90}Z') + ''.join(L(f'M{x} {y+18}q-4 -10 -9 -13M{x} {y+18}q4 -12 9 -15M{x} {y+18}v-18', k, 3.5) for x in range(-880, 1800, 58))
def flames(y, h=60, s=52, x0=-900, x1=1800, seed=3):
    r = random.Random(seed); o = ''
    for i, x in enumerate(range(x0, x1 + s, s)): q = h * r.uniform(.75, 1.15); o += put(B((VER, SAF)[i % 2], f'M-34 0C-40 {-q*.4:.0f} -8 {-q*.5:.0f} -12 {-q:.0f}C16 {-q*.8:.0f} 10 {-q*.55:.0f} 22 {-q*.6:.0f}C40 {-q*.3:.0f} 38 -10 34 0Z') + P((SAF, VER)[i % 2], f'M-14 0C-18 {-q*.25:.0f} 0 {-q*.3:.0f} 0 {-q*.55:.0f}C16 {-q*.3:.0f} 18 -8 14 0Z'), x, y, 1)
    return o
def book():
    """An opened book, its writing left as lines."""
    return B(VER, 'M-92 26C-60 10 -24 14 0 30C24 14 60 10 92 26V-40H-92Z') + B(PARCH, 'M0 22C-24 4 -56 0 -84 14V-50C-56 -62 -24 -58 0 -40Z') + B(PARCH, 'M0 22C24 4 56 0 84 14V-50C56 -62 24 -58 0 -40Z') + ''.join(L(f'M{g*14} {y+2}Q{g*42} {y-10} {g*72} {y-4}', INK, 3) for g in (1, -1) for y in (-30, -16, -2)) 
strip = lambda b, h=342: b + L(f'M-900 2H1800M-900 {h-2}H1800', INK, 5)
wide = lambda s, xs, y, k=1: ''.join(put(s, x, y, k, g) for x, g in xs)
def one():   return strip(night(0, (PLUM, VER, SAF), 100, seed=1) + ground(296) + wide(lion(), ((-460, 1), (1390, -1)), 316, .98) + put(lion_man(), 850, 318, 1) + wide(wind(), ((-120, 1), (1130, -1)), 84, .8) + ''.join(turn(feather((SAF, BLUE)[i % 2]), a, x, y, .8) for i, (x, y, a) in enumerate(((20, 210, 40), (70, 130, -30), (120, 250, 80), (980, 190, 30), (1040, 260, -60), (180, 160, 10)))) + put(lion(), 434, 318, .97))
def two():   return strip(night(0, (BLUE, SAF, ROSE), 100, seed=2) + ground(296, PLUM, VER) + wide(bear(), ((-90, 1), (960, -1), (-560, 1), (1430, -1)), 316, .88) + put(bear(), 396, 318, .92))
def three(): return strip(night(0, (VER, PLUM, ROSE), 100, seed=3) + ground(296) + wide(leopard(), ((-80, 1), (960, -1), (-570, 1), (1450, -1)), 316, .9) + put(leopard(), 426, 320, .95))
def four():
    r = random.Random(5); b = night(0, (SAF, VER, BLUE), 100, seed=4) + ground(300, OCH, VER)
    b += ''.join(turn(B(r.choice((PARCH, SKY, ROSE)), 'M-16 10L-10 -12L8 -14L18 4L6 14Z', 3), r.randint(0, 360), x, 316 + r.randint(-10, 8)) for x in range(-880, 1800, 44))
    return strip(b + wide(fourth(), ((-90, 1), (990, -1), (-580, 1), (1480, -1)), 318, .74) + put(fourth(), 434, 322, .77))
def winds(): return strip(night(0, (PLUM, VER), 76, seed=6) + ''.join(put(wind(), x, 62, .95, g) for x, g in ((450, 1), (110, 1), (800, -1), (-240, 1), (1150, -1), (-590, 1), (1500, -1))) + sea(136, 2, 34), 182)
def court(): return strip(R(-900, 0, 2700, 182, PLUM) + f'<path fill="{SAF}" opacity=".5" d="' + ''.join(f'M450 -40L{f(450+1600*math.cos(a))} {f(-40+1600*math.sin(a))}L{f(450+1600*math.cos(a+.05))} {f(-40+1600*math.sin(a+.05))}Z' for a in (i * math.pi / 30 for i in range(31))) + '"/>' + flames(186, 62) + ''.join(put(book(), x, 92, .92) for x in range(-770, 1800, 305)), 182)
def cover(x0=-1320, x1=2300, k=.68):
    """The four winds over the great sea, and the four beasts coming up from it; about 640 high."""
    b = night(-60, (PLUM, VER, SAF), 120, x0, x1 - x0, 7) + ''.join(put(wind(), x, y, .78, g) for x, y, g in ((288, 26, 1), (612, 26, -1), (0, 70, 1), (900, 70, -1), (-330, 20, 1), (1230, 20, -1), (-680, 80, 1), (1580, 80, -1), (-1020, 30, 1), (1920, 30, -1)))
    b += put(lion(), 284, 330, k) + put(bear(), 622, 330, k * .92, -1) + waves(296, 200, BLUE, SKY, x0, x1) + waves(346, 200, '#2f63a8', PARCH, x0 - 30, x1) + waves(396, 200, '#17306a', SKY, x0, x1) + waves(446, 200, BLUE, PARCH, x0 - 30, x1)
    return b + put(leopard(), 288, 560, k) + put(fourth(), 598, 562, k * .84, -1) + waves(526, 90, '#2f63a8', PARCH, x0, x1) + waves(576, 90, '#17306a', SKY, x0 - 30, x1)
