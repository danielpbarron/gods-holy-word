"""The drawings of the tract design "Little submarine" (tools/tracts.py, and its QR code in tools/tract_codes.py): a small yellow submarine, a ship cut open so
that its rooms show, red caps, candy-colored creatures of the sea, and the great fish that Yehvah prepared (Jonah 1:17). Our own drawings, with nothing taken
from any film."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, YEL, RED, SKY, SEA, DEEP, PINK, ORG, MINT, CREAM, TEAL = '#17313f', '#ffd21f', '#d8342b', '#bfe3ea', '#5fb3c8', '#1c5a78', '#f59ab0', '#f58a3c', '#8fd6b8', '#fdf3d9', '#2a8aa0'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, w=0: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{INK}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, r=0, k=4: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" stroke="{INK}" stroke-width="{k}"/>'
DEFS = G('ds', ((0, '#8fd0dc', 1), (1, '#2f8ba6', 1))) + G('dd', ((0, '#2f8ba6', 1), (1, '#123f5c', 1))) + G('dg', ((0, '#5fb3c8', 1), (.6, '#1c5a78', 1), (1, '#0d2f47', 1)))
def sub():
    """The little yellow submarine, nose to the right; middle at 0,0, 300 long."""
    b = B(RED, 'M-128 -8L-176 -46V46L-128 8Z', 5) + B('#c9d3d6', 'M-176 -6H-190V6H-176Z', 4) + B(CREAM, 'M-192 -34C-184 -20 -184 20 -192 34C-206 20 -206 -20 -192 -34Z', 4)
    b += B(YEL, 'M-38 -58L-26 -100H44L58 -58Z', 5) + L('M8 -100V-138H34', INK, 13) + L('M8 -100V-138H34', RED, 6) + Q(-34, -108, 86, 12, RED, 5)
    b += B(YEL, 'M-140 0C-140 -44 -84 -64 0 -64S146 -46 146 0S84 64 0 64S-140 44 -140 0Z', 6) + P('#e9ae0c', 'M-134 14C-120 44 -70 58 0 58S132 42 142 12C110 40 60 44 0 44S-108 36 -134 14Z')
    b += L('M-94 -50V50M94 -52V52', INK, 3) + ''.join(C(x, 0, 23, RED, 5) + C(x, 0, 14, '#d9f4f7', 4) + L(f'M{x-6} -4L{x} -9', '#ffffff', 4) for x in (-56, 8, 72)) + ''.join(C(x, y, 2.600, INK) for x in (-112, -26, 40, 112) for y in (-26, 26))
    return b + B('#c9d3d6', 'M138 -20L164 -30V30L138 20Z', 5) + P('#fff6b8', 'M166 -28L330 -84V84L166 28Z').replace('/>', ' opacity=".45"/>') + L('M-92 64V80H92V64M-104 80H104', INK, 6)
def horse(c=PINK, k=RED):
    """A striped sea horse, 150 tall, facing right."""
    b = B(c, 'M14 -70C40 -76 44 -58 66 -58V-46C44 -44 38 -36 26 -34C44 -8 40 26 16 44C2 56 -6 70 6 78C18 84 24 70 14 66C26 60 36 72 28 86C16 102 -20 94 -18 64C-16 40 0 30 0 8C0 -10 -20 -26 -14 -52C-10 -66 2 -72 14 -70Z', 4)
    return b + L('M2 -20L28 -16M4 -4L34 -2M4 12L32 16M-4 28L22 36M-14 46L6 54', k, 6) + B(k, 'M-2 -6C-26 -14 -30 14 -2 18Z', 3) + B(k, 'M4 -70L-2 -84L10 -78L18 -88L22 -72Z', 3) + C(22, -56, 4.500, INK)
def jelly(c=PINK, k='#fff'):
    b = ''.join(L(f'M{x} 4q{8*d} 18 0 36t0 36t{4*d} {24+abs(x)//3}', c, 6) for x, d in ((-34, 1), (-12, -1), (12, 1), (34, -1)))
    return b + B(c, 'M-54 8C-54 -46 -26 -60 0 -60S54 -46 54 8Q40 -4 27 8T0 8T-27 8T-54 8Z', 4) + ''.join(C(x, y, 6, k) for x, y in ((-26, -18), (0, -36), (26, -18), (0, -8)))
def crab(c=RED):
    b = L('M-36 8L-60 24M-32 18L-50 38M36 8L60 24M32 18L50 38M-34 -6L-56 -24M34 -6L56 -24', INK, 7) + ''.join(B(c, f'M{54*d} -22C{38*d} -40 {50*d} -62 {62*d} -58L{58*d} -44L{74*d} -54C{84*d} -38 {72*d} -20 {54*d} -22Z', 4) for d in (1, -1))
    return b + B(c, 'M-42 4C-42 -22 42 -22 42 4C42 30 -42 30 -42 4Z', 4) + L('M-12 -16V-30M12 -16V-30', INK, 4) + C(-12, -32, 6, CREAM, 3) + C(12, -32, 6, CREAM, 3) + ''.join(C(x, 4, 5, YEL) for x in (-22, 0, 22))
def little(c=ORG, k=CREAM):
    """A small striped fish swimming to the right."""
    return B(c, 'M-30 0L-56 -22V22Z', 4) + B(c, 'M-36 0C-20 -34 24 -30 44 0C24 30 -20 34 -36 0Z', 4) + P(k, 'M-10 -23Q-2 0 -10 23L2 24Q10 0 2 -24ZM14 -20Q22 0 14 20L22 16Q29 0 22 -16Z') + C(31, -4, 3.500, INK)
def coral(c=PINK, h=130):
    s = h / 130; return f'<g transform="scale({f(s)})">' + L('M0 0V-60M0 -36C-34 -40 -36 -60 -36 -92M0 -50C30 -54 34 -70 34 -108M0 -60C-6 -90 -6 -110 0 -126M-36 -66C-52 -70 -56 -80 -56 -96M34 -82C50 -84 54 -92 54 -104', INK, 23) + L('M0 0V-60M0 -36C-34 -40 -36 -60 -36 -92M0 -50C30 -54 34 -70 34 -108M0 -60C-6 -90 -6 -110 0 -126M-36 -66C-52 -70 -56 -80 -56 -96M34 -82C50 -84 54 -92 54 -104', c, 15) + '</g>'
def tube(c=YEL): return ''.join(B(c, f'M{x-13} 4L{x-17} {-h}H{x+17}L{x+13} 4Z', 4) + f'<ellipse cx="{x}" cy="{-h}" rx="17" ry="7" fill="{INK}"/>' for x, h in ((-32, 56), (32, 72), (0, 96)))
def weed(c=TEAL, h=150): return ''.join(L(f'M{x} 0q{16*d} {-h/6:.0f} 0 {-h/3:.0f}t0 {-h/3:.0f}t{6*d} {-h/3+abs(x):.0f}', c, 11) for x, d in ((-20, 1), (0, -1), (20, 1)))
def bubbles(seed, n, x0, x1, y0, y1): q = random.Random(seed); return ''.join(f'<circle cx="{q.randint(x0,x1)}" cy="{q.randint(y0,y1)}" r="{q.choice((3,5,8,11))}" fill="none" stroke="#e8fafc" stroke-width="2.500"/>' for _ in range(n))
def floor(y=306, c='#f2dfae'): return B(c, f'M-1400 {y}Q-1000 {y-18} -600 {y}T200 {y}T1000 {y-4}T2300 {y}V700H-1400Z', 4)
def reef():
    """Everything set out evenly on the floor of the sea; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#ds)') + ''.join(P('#ffffff', f'M{x} 0H{x+60}L{x+10} 342H{x-110}Z').replace('/>', ' opacity=".12"/>') for x in range(-840, 1800, 210)) + floor()
    for o in (0, -900, 900): b += ''.join(put(q, 450 + o + d * x, y, s, d) for d in (1, -1) for q, x, y, s in ((coral(PINK, 150), 105, 312, 1), (tube(), 205, 318, 1), (weed('#2f9b7e', 190), 300, 316, 1), (coral(ORG, 120), 392, 320, 1))) + ''.join(put(q, 450 + o + d * x, y, s, -d) for d in (1, -1) for q, x, y, s in ((horse(), 96, 96, .9), (little(), 208, 92, .9), (little(MINT, RED), 330, 70, .8), (jelly('#f7b9d2', RED), 420, 110, .7))) + put(crab(), 450 + o, 306, 1.1) + put(jelly(YEL, RED), 450 + o, 110, 1.05)
    return b
CAP = lambda s=1: f'<g transform="scale({s})">' + B(RED, 'M-34 4C-40 -40 -18 -58 0 -58S40 -40 34 4Z', 4) + L('M-14 -8V-44M0 -8V-50M14 -8V-44', '#a81f1a', 3) + Q(-40, -8, 80, 22, '#e8574c', 9) + L('M-26 -4V10M-12 -4V10M2 -4V10M16 -4V10M28 -4V10', '#a81f1a', 3) + '</g>'
def caps():
    b = R(-900, 0, 2700, 182, SKY) + ''.join(R(x, 0, 12, 182, '#a9d5de') for x in range(-900, 1800, 36)) + Q(-910, 38, 2720, 18, CREAM, 0) + R(-900, 156, 2700, 26, YEL) + R(-900, 152, 2700, 5, INK)
    return b + ''.join(L(f'M{x} 50V72', INK, 7) + put(CAP(1.05), x, 124, 1) for x in range(-850, 1800, 130))
def ports():
    b = R(-900, 0, 2700, 182, YEL) + R(-900, 0, 2700, 14, RED) + R(-900, 168, 2700, 14, RED) + ''.join(C(x, y, 4, INK) for x in range(-880, 1800, 50) for y in (28, 154))
    for i, x in enumerate(range(-750, 1800, 200)): b += C(x, 91, 68, CREAM, 6) + C(x, 91, 53, 'url(#ds)', 5) + put((little(), jelly(PINK, RED), horse(), little(MINT, RED), crab())[i % 5], x - (0, 0, 8, 0, 0)[i % 5], (91, 86, 90, 91, 98)[i % 5], (.8, .56, .52, .8, .62)[i % 5])
    return b
def ship():
    """The ship cut open: rooms on three decks; 340 high, 860 long, from x 20."""
    b = B('#f4f0e2', 'M20 120H880L842 262C836 284 820 292 800 292H150C96 292 60 250 20 120Z', 6)
    rooms = (('#f7c8a0', 98, 92), ('#a9dbe0', 196, 110), ('#f6b3c0', 312, 118), ('#ffe58a', 436, 118), ('#b8e3cb', 560, 118), ('#f7c8a0', 684, 128))
    b += ''.join(Q(x, 134, w, 66, c, 3) for c, x, w in rooms) + ''.join(Q(x, 208, w, 68, c, 3) for c, x, w in (('#8fc6d6', 128, 120), ('#ffe58a', 254, 130), ('#e7907c', 390, 150), ('#a9dbe0', 546, 110), ('#f6b3c0', 662, 140)))
    # upper: bunks, charts, table, books, instruments, engine telegraph
    b += ''.join(Q(108, y, 72, 10, RED, 2, 3) + Q(110, y - 8, 18, 8, CREAM, 3, 2) for y in (160, 186)) + L('M108 146V200M180 146V200', INK, 4) + Q(214, 146, 74, 34, CREAM, 0, 3) + L('M222 170q12 -18 26 -6t30 -10', RED, 3) + L('M224 198V188H280V198', INK, 4)
    b += Q(336, 176, 70, 8, '#a8623a', 2, 3) + L('M346 184V200M396 184V200', INK, 4) + put(CAP(.32), 356, 173, 1) + B(CREAM, 'M378 176V164H392V176Z', 3) + L('M371 134V148', INK, 3) + B(YEL, 'M358 158C358 142 384 142 384 158Z', 3)
    b += ''.join(L(f'M446 {y}H544', INK, 4) for y in (164, 198)) + ''.join(Q(450 + i * 9.300, y - 18 - (i * 7 % 5), 7, 18 + (i * 7 % 5), (RED, TEAL, CREAM, ORG)[(i + j) % 4], 0, 1.500) for j, y in enumerate((164, 198)) for i in range(10))
    b += ''.join(C(580 + i * 30, 156, 11, CREAM, 3) + L(f'M{580+i*30} 156l{(4,-5,0)[i]} {(-6,-5,-8)[i]}', RED, 3) for i in range(3)) + Q(572, 176, 94, 24, TEAL, 2, 3) + ''.join(C(584 + i * 14, 188, 3.500, (YEL, RED)[i % 2]) for i in range(6))
    b += Q(700, 172, 44, 28, RED, 3, 3) + L('M722 172V142H792', INK, 9) + L('M722 172V142H792', YEL, 4) + C(780, 178, 15, MINT, 4) + C(780, 178, 5, INK)
    # lower: tank, galley, engine, diving suits, stores
    b += R(131, 226, 114, 47, SEA) + put(little(), 172, 250, .42) + put(little(PINK, RED), 214, 244, .36, -1) + Q(268, 244, 46, 30, CREAM, 2, 3) + L('M276 256H306M276 264H306', INK, 2.500) + ''.join(L(f'M{x} 210V222', INK, 3) + B('#c9d3d6', f'M{x-8} 222H{x+8}V230H{x-8}Z', 2) for x in (330, 350, 370)) + L('M326 274V256H376V274', INK, 4)
    b += Q(404, 238, 122, 34, '#8b3228', 4, 4) + ''.join(Q(412 + i * 28, 222, 20, 18, YEL, 3, 3) for i in range(4)) + C(524, 254, 15, CREAM, 4) + ''.join(L(f'M{x} 212V222', INK, 3) + C(x, 230, 9, YEL, 3) + B(TEAL, f'M{x-11} 240H{x+11}L{x+9} 274H{x-9}Z', 3) for x in (570, 601, 632))
    b += ''.join(Q(x, y, 34, 24, '#d99a55', 1, 3) + L(f'M{x+4} {y+4}L{x+30} {y+20}', INK, 2) for x, y in ((672, 250), (708, 250), (744, 250), (690, 226), (726, 226)))
    b += Q(560, 66, 170, 54, '#f4f0e2', 3, 5) + ''.join(Q(574 + i * 38, 78, 26, 20, SKY, 2, 3) for i in range(4)) + Q(600, 38, 90, 28, '#f4f0e2', 3, 5) + ''.join(Q(608 + i * 26, 45, 18, 13, SKY, 1, 3) for i in range(3)) + B(RED, 'M440 120L450 52H506L516 120Z', 5) + P(CREAM, 'M448 66H508L510 80H446Z') + L('M644 38V8M280 120V14M280 24L180 118M280 24L380 118', INK, 5) + B(YEL, 'M280 14L322 24L280 36Z', 3) + L('M36 118V102H270M60 118V102M100 118V102M140 118V102M180 118V102M220 118V102M740 118V102H868M780 118V102M820 118V102M860 118V102', INK, 3.500)
    return b
def cutaway():
    b = R(-900, 0, 2700, 342, SKY) + C(110, 56, 28, '#fff3b0') + ''.join(P('#ffffff', f'M{x} {y}h110c0 -18 -26 -20 -32 -12c-8 -22 -42 -18 -44 0c-14 -8 -34 -2 -34 12Z') for x, y in ((-300, 70), (-700, 50), (1000, 60), (1400, 80)))
    return b + ship() + B(SEA, 'M-900 262' + ''.join('q25 -16 50 0t50 0' for _ in range(27)) + 'V360H-900Z', 5).replace('/>', ' fill-opacity=".45"/>') + B(TEAL, 'M-900 306' + ''.join('q25 14 50 0t50 0' for _ in range(27)) + 'V360H-900Z', 4) + put(sub(), -330, 236, .7) + put(sub(), 1230, 236, .7)
def fish():
    """The great fish, facing right; middle at 0,0, about 640 long."""
    b = B('#e87d92', 'M-236 -6C-290 -40 -330 -96 -352 -90C-366 -60 -330 -20 -322 4C-332 34 -362 70 -346 96C-322 100 -282 46 -236 22Z', 6) + B('#e87d92', 'M-110 -96C-90 -150 0 -166 60 -148C44 -130 50 -112 60 -100Z', 6)
    b += B(PINK, 'M-262 6C-190 -90 -70 -122 60 -116C190 -110 280 -60 300 -8C302 6 286 10 268 10C284 22 282 40 262 50C190 108 60 124 -60 104C-150 90 -214 54 -262 6Z', 7)
    b += P('#fbd3da', 'M-196 48C-60 74 120 78 252 50C180 100 60 116 -56 97C-114 87 -160 70 -196 48Z') + L('M300 -8C240 14 180 14 128 -8', INK, 7) + L('M-150 72Q0 96 190 72M-110 86Q0 104 130 90', '#e87d92', 4)
    b += ''.join(C(x, y, r, c, 3) for x, y, r, c in ((-150, -30, 13, YEL), (-110, -62, 10, MINT), (-90, -14, 15, CREAM), (-50, -54, 13, YEL), (-30, -84, 9, MINT), (-20, -6, 11, MINT), (20, -40, 15, CREAM), (30, -84, 10, YEL), (-180, 10, 9, CREAM), (72, -66, 9, MINT), (-60, 26, 12, YEL)))
    return b + B('#e87d92', 'M20 30C-10 60 -20 104 -66 130C-20 140 60 110 84 46Z', 6) + C(168, -46, 24, CREAM, 6) + C(174, -44, 10, INK) + L('M108 -44Q92 -4 108 40', INK, 5)
def jonah():
    """The great fish, and the small submarine beside it; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#dd)') + bubbles(5, 70, -890, 1790, 10, 320)
    return b + put(fish(), 380, 180, 1.03) + put(sub(), 800, 78, .42, -1) + put(fish(), -520, 190, .8) + put(sub(), 1080, 200, .8) + put(fish(), 1560, 180, .8)
def lights():
    """Glowing creatures, deep down; 340 high."""
    b = R(-900, 0, 2700, 342, '#0d2f47') + bubbles(8, 50, -890, 1790, 10, 300) + floor(312, '#1c5a78')
    for o in (0, -900, 900): b += ''.join(put(q, 450 + o + d * x, y, s, -d) for d in (1, -1) for q, x, y, s in ((jelly('#ff8fb4', YEL), 130, 90, .9), (jelly('#7fe0d0', '#ffffff'), 250, 140, 1.1), (jelly(YEL, RED), 372, 84, .85), (little('#ffb35c', RED), 130, 282, .7), (coral('#c85a8a', 100), 320, 322, 1), (tube('#5fb3c8'), 420, 322, .8))) + put(sub(), 440 + o, 178, .72)
    return b
