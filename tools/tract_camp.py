"""The drawings of the tract design "Scout camp" (tools/tracts.py, and its QR code in tools/tract_codes.py): an island in 1965 as a picture book would have it: canvas
tents, a red and white lighthouse, a drawn map with a trail, sewn badges, field glasses, and then the storm and the flood (Matthew 7:24-27). Our own drawings,
with nothing taken from any film and nobody in them."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, KHAKI, MUST, SAND, RED, GREEN, PINE, TEAL, CREAM, BROWN, SEA = '#3a2a1a', '#c2a25a', '#e0a92e', '#f0dca8', '#c8432c', '#7d8f3e', '#4a5f34', '#4f8f8c', '#fbf1d3', '#8a5a2c', '#7fb5ae'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, w=0: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{INK}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, r=0, k=4: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" stroke="{INK}" stroke-width="{k}"/>'
DEFS = G('ms', ((0, '#f3c65a', 1), (1, '#fbe9b8', 1))) + G('mt', ((0, '#2c3a40', 1), (1, '#6f8580', 1)))
def tent(c=KHAKI, k='#a8873f'):
    """A canvas tent seen from the front; stands on 0,0, 190 wide."""
    b = L('M-92 -2L-128 6M92 -2L128 6M0 -132V-146', INK, 4) + B(k, 'M0 -134L34 -140L118 -8L92 0Z') + B(c, 'M0 -134L-92 0H92Z') + B('#4a3520', 'M0 -112L-34 0H34Z') + B(CREAM, 'M0 -112L-34 0H-58C-34 -30 -14 -70 0 -112ZM0 -112L34 0H58C34 -30 14 -70 0 -112Z', 3)
    return b + L('M0 -146V-176', INK, 4) + B(RED, 'M0 -176L30 -168L0 -158Z', 3) + L('M-70 -22L-84 -2M70 -22L84 -2', k, 3)
def light(h=330):
    """A red and white lighthouse; stands on 0,0."""
    w = lambda y: 52 - 22 * y / h; n = 7; b = ''
    for i in range(n): y0, y1 = h * i / n, h * (i + 1) / n; b += P(RED if i % 2 == 0 else CREAM, f'M{f(-w(y0))} {f(-y0)}L{f(-w(y1))} {f(-y1)}H{f(w(y1))}L{f(w(y0))} {f(-y0)}Z')
    b += L(f'M{f(-w(0))} 0L{f(-w(h))} {-h}H{f(w(h))}L{f(w(0))} 0Z', INK, 5) + Q(-44, -h - 12, 88, 14, INK, 2, 0) + L(f'M-42 {-h-12}V{-h-30}H42V{-h-12}M-14 {-h-12}V{-h-30}M14 {-h-12}V{-h-30}', INK, 3) + Q(-22, -h - 58, 44, 46, '#ffe98a', 0, 5) + L(f'M0 {-h-58}V{-h-14}', INK, 3) + B(RED, f'M-32 {-h-56}Q0 {-h-108} 32 {-h-56}Z', 5) + C(0, -h - 90, 5, INK)
    return b + B('#5b3a22', 'M-15 0V-34C-15 -52 15 -52 15 -34V0Z', 4) + ''.join(Q(-7, -y, 14, 20, '#5b3a22', 6, 3) for y in (124, 218) if y < h - 50)
def pine(c=PINE, h=130): return L('M0 0V-30', INK, 9) + ''.join(B(c, f'M0 {f(-h+i*h*.2)}L{f(-20-i*12)} {f(-h*.62+i*h*.2)}H{f(20+i*12)}Z', 3.500) for i in (2, 1, 0))
def badge(k, c=GREEN, rim=MUST):
    """A sewn round badge, 100 across; k picks our own picture on it."""
    b = C(0, 0, 50, rim, 4) + f'<circle r="45" fill="none" stroke="#fff3c4" stroke-width="3" stroke-dasharray="3 4"/>' + C(0, 0, 39, c, 3)
    return b + (B(RED, 'M0 -28C22 -8 22 6 14 18H-14C-24 4 -8 -4 0 -28Z', 3) + B(MUST, 'M0 -4C10 6 8 14 6 18H-6C-10 10 -4 6 0 -4Z', 2) + L('M-20 24L20 16M-20 16L20 24', BROWN, 6),
        B('#9fc6d0', 'M-28 0C-14 -18 12 -16 22 0L32 -12V12L22 0C12 16 -14 18 -28 0Z', 3) + C(-15, -3, 3, INK), put(tent(), 0, 22, .3), B(CREAM, 'M8 -26A27 27 0 1 0 22 18A22 22 0 0 1 8 -26Z', 3) + ''.join(C(x, y, 2.500, CREAM) for x, y in ((18, -14), (24, 2), (12, -2))),
        put(pine(PINE, 110), 0, 27, .5), C(0, 0, 25, CREAM, 3) + B(RED, 'M0 -21L7 0H-7Z', 2) + B(INK, 'M0 21L7 0H-7Z', 2), L('M-26 18L20 -22M26 18L-20 -22', INK, 9) + L('M-26 18L20 -22M26 18L-20 -22', CREAM, 4) + C(0, 22, 4, RED), B(BROWN, 'M-30 -4Q0 12 30 -4Q24 20 0 20T-30 -4Z', 3) + L('M-12 -24L10 26', CREAM, 5))[k]
def glasses():
    """Field glasses, seen from above; middle at 0,0, 170 wide."""
    b = ''.join(B('#3c3a34', f'M{12*d} -66H{46*d}L{54*d} -10L{70*d} 40V76H{10*d}V30L{6*d} -10Z', 5) + Q(min(10*d, 72*d) - 2, 62, 66, 20, MUST, 4, 4) + Q(min(10*d, 48*d) - 2, -82, 42, 18, '#6b675c', 4, 4) + L(f'M{24*d} -56L{30*d} -6', '#8f8a7a', 5) for d in (1, -1))
    return b + Q(-12, -34, 24, 60, '#6b675c', 5, 4) + C(0, -44, 11, MUST, 4)
def compass(r=62): return C(0, 0, r, MUST, 5) + C(0, 0, r * .82, CREAM, 3) + ''.join(L(f'M{f(r*.68*math.cos(a))} {f(r*.68*math.sin(a))}L{f(r*.78*math.cos(a))} {f(r*.78*math.sin(a))}', INK, 3) for a in (i * math.tau / 12 for i in range(12))) + f'<g transform="rotate(28) scale({f(r/62)})">' + B(RED, 'M0 -40L9 0H-9Z', 3) + B(INK, 'M0 40L9 0H-9Z', 3) + '</g>' + C(0, 0, 4, MUST, 3)
def canoe(): return B(RED, 'M-110 -20Q-96 -6 -84 -4H84Q96 -6 110 -20Q104 26 70 28H-70Q-104 26 -110 -20Z', 4) + L('M-80 10H80', CREAM, 4) + L('M-18 -44L26 34', INK, 9) + L('M-18 -44L26 34', KHAKI, 4) + B(KHAKI, 'M22 26L38 22L44 52L30 54Z', 3)
def isle():
    """The map of the island with its trail; 340 high."""
    b = R(-900, 0, 2700, 342, SEA) + ''.join(L(f'M{x} {y}q9 -8 18 0t18 0', '#a9d1c8', 3) for i, y in enumerate(range(24, 340, 38)) for x in range(-890 + (i % 2) * 48, 1800, 96))
    for o in (0, -1000, 1000):
        b += f'<g transform="translate({o} 0)">' + B('#d7e4c8', 'M118 178C104 90 220 40 330 54C420 14 560 24 620 62C740 44 806 120 780 190C800 270 690 320 590 300C500 334 380 330 316 300C200 320 122 268 118 178Z', 3, '#a9d1c8') + B(SAND, 'M136 178C126 100 230 58 336 70C420 32 552 42 612 78C720 62 780 126 758 186C776 256 684 300 588 282C500 314 388 310 322 282C216 298 140 252 136 178Z')
        b += P('#c5cc86', 'M180 176C176 120 250 88 340 98C440 66 540 74 600 104C680 100 730 140 712 184C720 230 660 262 580 254C500 280 400 276 330 252C250 260 184 226 180 176Z') + B(TEAL, 'M470 138C510 120 560 138 548 164C530 184 480 178 466 164Z', 3)
        b += L('M232 214C280 180 300 236 350 214C410 188 390 140 440 122C500 96 590 110 596 160C600 210 540 214 520 236C540 250 600 250 660 214', RED, 5, 'stroke-dasharray="2 13"') + ''.join(put(pine(PINE, 100), x, y, s) for x, y, s in ((300, 150, .5), (330, 160, .6), (274, 166, .5), (420, 236, .55), (450, 246, .6), (640, 158, .5), (668, 166, .55), (400, 110, .45)))
        b += put(tent(), 232, 212, .42) + put(light(), 676, 214, .3) + ''.join(L(f'M{x-9} {y-9}L{x+9} {y+9}M{x+9} {y-9}L{x-9} {y+9}', RED, 6) for x, y in ((510, 236),)) + put(canoe(), 508, 158, .22) + '</g>' + put(compass(44), 60 + o, 66)
    return b
def camp():
    """Tents in a row under pines; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#ms)') + P('#b9b56a', 'M-900 210Q-500 130 -100 190T700 180T1800 190V342H-900Z') + ''.join(put(pine('#7f8c45', 150), x, 238 - (i % 3) * 6, .8 + (i % 2) * .25) for i, x in enumerate(range(-890, 1800, 62))) + P(GREEN, 'M-900 246Q0 226 900 246T1800 240V342H-900Z')
    b += L('M-900 60' + 'q75 34 150 0' * 18, INK, 3) + ''.join(B((RED, MUST, TEAL, CREAM)[i % 4], f'M{x-15} {y}H{x+15}L{x} {y+30}Z', 3) for i, (x, y) in enumerate((x + a, 60 + e) for x in range(-900, 1800, 150) for a, e in ((26, 10), (75, 17), (124, 10))))
    for x in range(-810, 1800, 252): b += put(tent(), x, 300, 1)
    return b + ''.join(put(L('M-26 0L26 -12M-26 -12L26 0', BROWN, 10) + B(RED, 'M0 -58C30 -26 26 -10 18 -8H-18C-30 -20 -12 -34 0 -58Z', 3) + B(MUST, 'M0 -34C14 -18 10 -10 8 -8H-8C-14 -16 -6 -24 0 -34Z', 2), x, 318, 1) for x in range(-684, 1800, 252))
def storm():
    """The storm upon the lighthouse; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#mt)')
    for x in (496, -384, 1376): b += ''.join(P('#ffe98a', f'M{x} 57L{x+430*d} -20V150Z').replace('/>', ' opacity=".28"/>') for d in (1, -1))
    b += ''.join(B('#22292c', f'M{x} 40C{x-30} 20 {x-10} -30 {x+30} -30H{x+190}C{x+230} -20 {x+226} 30 {x+190} 38C{x+176} 66 {x+130} 64 {x+112} 48C{x+90} 70 {x+36} 66 {x} 40Z', 0) for x in range(-900, 1800, 190)) + L('M250 60L222 112L250 116L212 178M860 54L836 100L862 106L830 160M-240 60L-268 112L-240 116L-276 178M1180 50L1160 100L1182 104L1150 164', '#ffe98a', 6)
    b += ''.join(B('#4a4034', f'M{x-90} 300C{x-70} 262 {x-20} 268 {x+10} 262C{x+90} 256 {x+120} 268 {x+190} 310V342H{x-90}Z') + put(light(190), x + 116 - 70, 266, .92) for x in (450, -430, 1330))
    b += B(TEAL, 'M-900 296' + 'c20 -34 56 -36 66 -14c-14 -4 -18 10 -4 16c12 4 24 2 38 -2' * 27 + 'V360H-900Z') + B('#33605f', 'M-940 322' + 'c20 -30 56 -32 66 -12c-14 -4 -18 8 -4 14c12 4 24 2 38 -2' * 28 + 'V360H-940Z')
    q = random.Random(2); return b + L(''.join(f'M{x} {y}l-10 26' for x, y in ((q.randint(-890, 1790), q.randint(10, 290)) for _ in range(260))), '#d4e2dc', 2.500)
def flood():
    """The camp under water; 340 high."""
    b = R(-900, 0, 2700, 342, '#8a9a8c') + ''.join(put(pine('#5c6d4c', 190), x, 262, 1 + (i % 2) * .2) for i, x in enumerate(range(-880, 1800, 116)))
    b += ''.join(f'<g transform="translate({x} 262) rotate({a})">{tent()}</g>' for x, a in ((330, -12), (590, 9), (60, 14), (880, -8), (-240, -14), (-540, 8), (1180, 12), (1500, -9)))
    b += B(TEAL, 'M-900 204' + 'q25 -16 50 0t50 0' * 27 + 'V360H-900Z').replace('/>', ' fill-opacity=".88"/>') + put(canoe(), 456, 206, .9) + put(canoe(), -390, 206, .8) + put(canoe(), 1330, 206, .8) + ''.join(L(f'M-900 {y}' + 'q25 -12 50 0t50 0' * 27, '#8fc0b8', 3) for y in (246, 288)) + Q(212, 234, 54, 36, KHAKI, 6, 3) + L('M239 234V270', INK, 3)
    q = random.Random(6); return b + L(''.join(f'M{x} {y}l-8 22' for x, y in ((q.randint(-890, 1790), q.randint(4, 300)) for _ in range(170))), '#e6eee6', 2.500)
def badges(): return R(-900, 0, 2700, 182, '#a89555') + ''.join(R(x, 0, 2, 182, '#9c8848') for x in range(-900, 1800, 7)) + L('M-900 14H1800M-900 168H1800', CREAM, 3, 'stroke-dasharray="12 9"') + ''.join(put(badge(i % 8, (GREEN, TEAL, RED, '#3d4f66', MUST, BROWN, RED, TEAL)[i % 8], (MUST, CREAM, MUST, MUST, RED, MUST, CREAM, MUST)[i % 8]), x, 91, 1.18) for i, x in enumerate(range(-870, 1800, 132)))
def kit(): return R(-900, 0, 2700, 182, RED) + ''.join(R(x, 0, 20, 182, '#b53a25') for x in range(-900, 1800, 60)) + ''.join(R(-900, y, 2700, 14, '#b53a25').replace('/>', ' opacity=".7"/>') for y in (20, 80, 140)) + ''.join(put((glasses(), compass(), B(MUST, 'M-50 -48H50V58H-50Z') + B(CREAM, 'M-42 -48H56V50H-42Z', 3) + L('M-30 -30H40M-30 -14H40M-30 2H20', '#b89a5a', 4) + B(BROWN, 'M-10 20l70 -60l12 14l-70 60l-18 4Z', 3))[i % 3], x, 92, (.92, 1.1, 1)[i % 3]) for i, x in enumerate(range(-810, 1800, 210)))
