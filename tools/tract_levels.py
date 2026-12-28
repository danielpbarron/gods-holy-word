"""The drawings of the tract design "Under the ground" (tools/tracts.py, and its QR code in tools/tract_codes.py): a vast round shaft of concrete with one stair
winding down it past level after level, dim yellow lamps, gardens and homes and a great machine at the bottom, and at the top a smeared window on a dead hill:
men who live and die in the dark and think it is all there is (2 Corinthians 4:4). Our own drawings, with nothing taken from any show; nobody in them."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, DARK, CON, CON2, LITE, LAMP, GLOW, RUST, IRON, GREEN, TEAL = '#15130f', '#2a2720', '#5d584a', '#4a463a', '#8a8370', '#ffcf5c', '#ffe9a6', '#9c4a22', '#3a4144', '#6f9440', '#4e7a74'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
C = lambda x, y, r, c, w=0, e=INK: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{e}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, r=0, k=4: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" stroke="{INK}" stroke-width="{k}"/>'
DEFS = f'<radialGradient id="lg"><stop offset="0" stop-color="{LAMP}" stop-opacity=".6"/><stop offset="1" stop-color="{LAMP}" stop-opacity="0"/></radialGradient>' + G('hz', ((0, '#8a7a4c', 1), (1, '#c2a566', 1)))
glow = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#lg)"/>'
tile = lambda s: ''.join(f'<g transform="translate({o} 0)">{s}</g>' for o in (0, -900, 900))
def lamp(): return glow(0, 14, 74) + L('M0 -24V-6', INK, 5) + B(IRON, 'M-14 -6H14L18 4H-18Z', 3) + B(GLOW, 'M-14 4H14L10 22H-10Z', 3) + L('M-5 5V21M5 5V21', INK, 2)
def stair(h, w=86, step=15, turn=26, c=LITE, k=0):
    """The winding stair around its post, h high, going down from 0,0."""
    n = int(h / step) + 1; back = front = ''
    for i in range(n):
        a, a2 = (i + k) * math.tau / turn, (i + k + 1) * math.tau / turn; y = i * step; x, x2 = math.cos(a) * w, math.cos(a2) * w; d = math.sin(a)
        s = B(c if d > 0 else CON, f'M0 {y}L{f(x)} {f(y+d*9)}L{f(x2)} {f(y+math.sin(a2)*9)}V{f(y+math.sin(a2)*9+6)}L0 {y+8}Z', 2) + L(f'M{f(x)} {f(y+d*9)}V{f(y+d*9-34)}M{f(x)} {f(y+d*9-34)}L{f(x2)} {f(y+step+math.sin(a2)*9-34)}', LITE if d > 0 else '#746e5d', 3)
        if d > 0: front += s
        else: back += s
    return back + Q(-15, -4, 30, h + 8, IRON, 0, 4) + L(f'M-7 0V{h}', '#5c6568', 4) + front
def wall(h, x0=-900, x1=1800):
    q = random.Random(int(h)); return R(x0, 0, x1 - x0, h + 2, CON) + ''.join(R(x, 0, 4, h + 2, CON2) for x in range(x0, x1, 90)) + ''.join(C(x + 45, y, 3.500, CON2) for y in range(30, int(h), 70) for x in range(x0, x1, 90)) + L(''.join(f'M{x} {y}q{q.randint(-6,6)} {q.randint(16,40)} {q.randint(-4,4)} {q.randint(40,80)}' for x, y in ((q.randint(x0, x1), q.randint(0, int(h))) for _ in range((x1 - x0) // 90))), CON2, 5)
def gallery(y, x0=-900, x1=1800): return Q(x0 - 10, y, x1 - x0 + 20, 20, CON2, 0, 5) + L(f'M{x0} {y-40}H{x1}M{x0} {y-22}H{x1}' + ''.join(f'M{x} {y}V{y-40}' for x in range(x0 + 18, x1, 36)), IRON, 5) + ''.join(P(LAMP if i % 2 else INK, f'M{x} {y+4}h18l-9 12h-18Z') for i, x in enumerate(range(x0, x1, 18)))
def door(c=TEAL, lit=1): return Q(-32, -96, 64, 96, c, 4, 5) + C(20, -46, 4, LITE, 2) + Q(-17, -82, 34, 22, GLOW if lit else INK, 3, 3) + L('M-24 -22H24M-24 -12H24', INK, 3)
def homes():
    """A level of homes; 340 high."""
    b = wall(342)
    for y in (150, 330): b += ''.join(glow(x, y - 110, 84) + put(door((TEAL, RUST, IRON)[(i + y) % 3], (i * 7 + y) % 4 != 0), x, y, 1) for i, x in enumerate(range(-850, 1800, 130)) if min(abs(x - k) for k in (450, -450, 1350)) > 142) + gallery(y)
    return b + ''.join(B(DARK, f'M{x-104} 0H{x+104}V342H{x-104}Z', 5) + put(stair(350), x, 0) for x in (450, -450, 1350)) + ''.join(put(lamp(), x, 34) for x in (282, 618, -282, -618, 1182, 1518))
def corn(): return L('M0 0V-104', '#54702f', 5) + ''.join(B(GREEN, f'M0 {y}C{20*d} {y-34} {44*d} {y-30} {52*d} {y-4}C{34*d} {y-16} {16*d} {y-8} 0 {y+8}Z', 2) for y, d in ((-20, 1), (-34, -1), (-54, 1), (-70, -1), (-86, 1))) + B(LAMP, 'M4 -48C16 -56 18 -76 10 -84C0 -78 -2 -60 4 -48Z', 2)
def farm():
    """The gardens under their lamps; 340 high."""
    b = wall(342) + ''.join(P(GLOW, f'M{x-52} 66H{x+52}L{x+110} 300H{x-110}Z').replace('/>', ' opacity=".2"/>') for x in range(-810, 1800, 180)) + ''.join(L(f'M{x-40} 0V48M{x+40} 0V48', INK, 4) + Q(x - 62, 46, 124, 20, IRON, 3, 5) + Q(x - 52, 60, 104, 9, GLOW, 3, 2) for x in range(-810, 1800, 180))
    return b + ''.join(put(corn(), x, 232, .9) for x in range(-880, 1800, 44)) + ''.join(put(corn(), x, 300, 1.15) for x in range(-890, 1800, 58)) + ''.join(Q(x, 286, 216, 60, RUST, 4, 5) + L(f'M{x+10} 306H{x+206}', '#6e3014', 4) for x in range(-900, 1800, 222))
def gear(r, n, c): return B(c, 'M' + 'L'.join(f'{f(q*math.cos(a))} {f(q*math.sin(a))}' for i in range(n) for q, a in ((r, (i + .1) * math.tau / n), (r * 1.17, (i + .22) * math.tau / n), (r * 1.17, (i + .5) * math.tau / n), (r, (i + .62) * math.tau / n))) + 'Z', 5) + C(0, 0, r * .72, DARK, 4) + ''.join(L(f'M0 0L{f(r*.72*math.cos(a))} {f(r*.72*math.sin(a))}', c, 13) for a in (i * math.tau / 5 for i in range(5))) + C(0, 0, r * .24, LITE, 4)
def machine():
    """The great machine at the bottom; 340 high."""
    b = wall(342) + R(-900, 0, 2700, 342, '#2a1408').replace('/>', ' opacity=".35"/>')
    s = ''.join(L(f'M{x} 0V96', INK, 30) + L(f'M{x} 0V96', RUST, 20) + L(f'M{x-5} 0V96', '#c06a3a', 4) for x in (250, 650, 40, 860)) + glow(450, 190, 260) + Q(210, 92, 480, 190, IRON, 26, 7) + ''.join(L(f'M{x} 96V278', '#252b2d', 7) for x in (262, 638)) + ''.join(C(x, y, 5, LITE, 2) for x in (236, 664) for y in range(118, 270, 28)) + C(450, 187, 90, INK) + f'<g transform="translate(450 187)">{gear(68, 14, RUST)}</g>' + ''.join(C(x, 142, 22, GLOW, 5) + L(f'M{x} 142l{d} -13', RUST, 4) + C(x, 212, 12, c, 4) for x, d, c in ((308, 9, '#c8321e'), (592, -7, LAMP)))
    s += f'<g transform="translate(120 222)">{gear(56, 11, LITE)}</g><g transform="translate(784 222)">{gear(56, 11, LITE)}</g>' + ''.join(B('#d8d2c0', f'M{x} {y}q-16 -20 4 -34q-2 -26 24 -22q20 -16 32 6q22 2 16 24q12 18 -10 26Z', 0).replace('/>', ' opacity=".22"/>') for x, y in ((330, 84), (520, 70), (120, 100), (700, 90)))
    return b + tile(s) + Q(-910, 282, 2720, 70, DARK, 0, 6) + ''.join(P(LAMP if i % 2 else INK, f'M{x} 288h26l-14 18h-26Z') for i, x in enumerate(range(-900, 1800, 26)))
def window():
    """The one window at the top, smeared, on a dead hill; 340 high."""
    q = random.Random(5); b = wall(342)
    s = Q(150, 34, 600, 220, IRON, 26, 7) + f'<svg x="176" y="58" width="548" height="172" viewBox="176 58 548 172"><rect x="176" y="58" width="548" height="172" fill="url(#hz)"/>' + ''.join(B('#6d5c34', f'M{x} 80C{x-30} 60 {x+40} 40 {x+70} 66C{x+130} 50 {x+170} 84 {x+120} 96C{x+90} 118 {x+10} 112 {x} 80Z', 0).replace('/>', ' opacity=".45"/>') for x in (200, 380, 560)) + B('#6a4e26', 'M170 230V188Q300 120 440 152T730 176V230Z', 0) + B('#4a3618', 'M170 230V206Q360 178 520 200T730 200V230Z', 0) + L('M330 172V124M330 146L312 128M330 152L350 132M330 136L340 118', '#2c1f0e', 5) + ''.join(L(f'M{x} 172V{y}', '#6a5b3c', 7) for x, y in ()) + ''.join(B('#5a5030', f'M{x} 154v-{h}h{w}v{h}Z', 0).replace('/>', ' opacity=".7"/>') for x, h, w in ((590, 44, 16), (612, 62, 18), (636, 36, 20), (662, 52, 14))) + ''.join(L(f'M{q.randint(170,700)} {q.randint(60,220)}q{q.randint(30,80)} {q.randint(-30,30)} {q.randint(80,170)} {q.randint(-14,14)}', '#e6d4a0', q.randint(6, 18), 'opacity=".22"') for _ in range(22)) + '</svg>' + Q(176, 58, 548, 172, 'none', 8, 6) + ''.join(C(x, y, 7, LITE, 3) for x in range(172, 750, 92) for y in (46, 242))
    return b + tile(s) + gallery(312) + ''.join(put(lamp(), x, 60) for x in (-0, 900, -900, 1800))
def valve(r=52, c=RUST): return C(0, 0, r, 'none', 17) + C(0, 0, r, 'none', 9, c) + L(''.join(f'M0 0L{f(r*math.cos(a))} {f(r*math.sin(a))}' for a in (i * math.tau / 6 for i in range(6))), INK, 13) + L(''.join(f'M0 0L{f(r*math.cos(a))} {f(r*math.sin(a))}' for a in (i * math.tau / 6 for i in range(6))), c, 6) + C(0, 0, 13, LAMP, 4)
def pipes(): return wall(182) + ''.join(R(-900, y - 4, 2700, h + 8, INK) + R(-900, y, 2700, h, c) + R(-900, y + 5, 2700, 5, k) for y, h, c, k in ((22, 26, TEAL, '#7fb0a8'), (76, 34, RUST, '#c8723f'), (134, 24, LITE, '#b7b09a'))) + ''.join(Q(x, 12, 24, 158, IRON, 4, 4) for x in range(-862, 1800, 200)) + ''.join(put(valve(), x, 92, 1.1) for x in range(-750, 1800, 200))
def lamps(): return wall(182) + Q(-910, 20, 2720, 16, IRON, 0, 4) + ''.join(put(lamp().replace(glow(0, 14, 74), glow(0, 14, 46)), x, 60, 1.6) for x in range(-900, 1900, 135))
def shaft(x0, x1, y0, y1, gap=150, w=250, cx=450):
    """The shaft cut open: level under level, with the stair in the middle."""
    b = R(x0, y0, x1 - x0, y1 - y0, CON2); q = random.Random(4); i = 0
    for y in range(int(y0) + gap, int(y1) + gap, gap):
        b += Q(x0 - 10, y - gap + 18, x1 - x0 + 20, gap - 18, DARK, 0, 5)
        for x in range(x0 + 60, x1, 100):
            if abs(x - cx) < w * .5: continue
            k = q.randint(0, 3); b += glow(x, y - gap * .5, gap * .55) + (put(door((TEAL, RUST, IRON)[(x // 100 + i) % 3], q.random() < .7), x, y, .9) if k < 2 else put(corn(), x - 18, y, .86) + put(corn(), x + 20, y, .74) if k == 2 else Q(x - 34, y - 78, 68, 78, IRON, 4, 4) + C(x, y - 44, 17, LAMP, 4) + L(f'M{x} {y-44}l8 -9', INK, 3))
        b += Q(x0 - 10, y, x1 - x0 + 20, 18, CON, 0, 5); i += 1
    return b + B(INK, f'M{cx-w*.42} {y0}H{cx+w*.42}V{y1}H{cx-w*.42}Z', 5) + put(stair(y1 - y0, w * .36, 15, 26), cx, y0) + ''.join(L(f'M{cx+d*w*.42} {y-34}H{cx+d*w*.3}M{cx+d*w*.42} {y}H{cx+d*w*.3}', LITE, 5) for y in range(int(y0) + gap, int(y1) + gap, gap) for d in (1, -1))
