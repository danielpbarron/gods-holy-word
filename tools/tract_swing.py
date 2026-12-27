"""The drawings of the tract design "Swing club" (tools/tracts.py, and its QR code in tools/tract_codes.py): a loud cartoon of a jazz club: a green
whirlwind, a yellow suit's stripes, a hat with a feather, horns and a double bass, and an old carved mask of wood, the actor's mask of the hypocrite (Matthew
23:27-28). The mask is our own and brown; no green face, and nothing taken from any film."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, GRN, LIME, YEL, RED, PUR, BLUE, CREAM, WOOD, GOLD = '#140c26', '#2bb24a', '#a6f03c', '#ffe01b', '#ee2737', '#5a1e8c', '#1f2f8f', '#fff6d6', '#a2642c', '#f2a818'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=5, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, w=0: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{INK}" stroke-width="{w}"' if w else '') + '/>'
E = lambda x, y, a, b, c, w=0, r=0: f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(a)}" ry="{f(b)}" fill="{c}" transform="rotate({r} {f(x)} {f(y)})"' + (f' stroke="{INK}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, r=0, k=5: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" stroke="{INK}" stroke-width="{k}"/>'
DEFS = G('ni', ((0, '#1a0f45', 1), (1, '#7a2aa8', 1))) + G('st', ((0, '#8c1226', 1), (1, '#d92038', 1)))
def whirl(h=420, c=GRN, k=LIME):
    """A cartoon whirlwind standing on its point at 0,0."""
    n = 9; b = ''; pts = []
    for i in range(n): t = i / (n - 1); pts.append((math.sin(i * 1.3) * 16 * (1 - t) + t * 10, -h * (.03 + .94 * t), 14 + 150 * t ** 1.25 * h / 420))
    b += B('#176b34', 'M' + 'L'.join(f'{f(x-w*.86)} {f(y)}' for x, y, w in pts) + 'L' + 'L'.join(f'{f(x+w*.86)} {f(y)}' for x, y, w in pts[::-1]) + 'Z', 5)
    for i in range(n - 1, -1, -1):
        x, y, w = pts[i]; g = h / n * .82
        b += B(c, f'M{f(x-w)} {f(y-g*.35)}C{f(x-w*.9)} {f(y+g*.6)} {f(x+w*.9)} {f(y+g*.7)} {f(x+w)} {f(y-g*.1)}C{f(x+w*1.02)} {f(y-g*.8)} {f(x-w*.9)} {f(y-g*1)} {f(x-w)} {f(y-g*.35)}Z', 5)
        b += L(f'M{f(x-w*.72)} {f(y+g*.06)}Q{f(x)} {f(y+g*.42)} {f(x+w*.66)} {f(y+g*.12)}', k, max(3, w * .07)) + L(f'M{f(x-w*.4)} {f(y-g*.42)}Q{f(x+w*.2)} {f(y-g*.6)} {f(x+w*.7)} {f(y-g*.3)}', '#176b34', max(2, w * .045))
    return b
def hat(c=YEL, band=INK, fea=RED):
    """A wide hat with a long feather; brim middle at 0,0."""
    b = B(fea, 'M46 -30C70 -90 130 -128 176 -122C160 -92 120 -46 60 -16Z') + L('M52 -22C90 -70 130 -100 170 -118M84 -56L80 -78M104 -74L102 -96M100 -56L124 -60M122 -76L146 -82', INK, 3)
    b += B(c, 'M-122 8C-150 -10 -120 -26 -76 -20C-20 -8 30 -8 80 -20C122 -28 150 -12 122 8C70 34 -70 34 -122 8Z') + B(c, 'M-76 -18C-78 -70 -62 -108 -30 -104C-12 -100 6 -92 22 -104C56 -116 78 -70 78 -18C30 0 -30 0 -76 -18Z')
    return b + B(band, 'M-77 -20C-78 -30 -76 -38 -75 -46C-30 -28 30 -28 76 -46C78 -36 78 -30 78 -20C30 0 -30 0 -77 -20Z', 4) + L('M-30 -102C-16 -84 6 -82 22 -102', INK, 4) + L('M-100 4Q0 34 100 4', '#fff7a8', 5)
def mask():
    """An old wooden mask, our own carving: empty eyes and a grin that is only carved on; middle at 0,0, 250 tall."""
    b = B(WOOD, 'M0 -126C64 -126 96 -84 92 -22C90 44 52 116 0 124C-52 116 -90 44 -92 -22C-96 -84 -64 -126 0 -126Z', 7) + P('#7c481c', 'M92 -22C90 44 52 116 0 124C22 100 60 40 62 -20C64 -70 52 -108 24 -124C70 -116 96 -80 92 -22Z')
    b += L('M-70 -78C-40 -100 -20 -92 0 -104C20 -92 40 -100 70 -78M-78 -50C-60 -60 -40 -62 -22 -52M78 -50C60 -60 40 -62 22 -52M-80 10Q-60 60 -34 84M80 10Q60 60 34 84M-10 -84V-64M10 -84V-64M-44 96Q0 118 44 96', '#4a2608', 5)
    b += ''.join(B(INK, f'M{16*d} -20C{26*d} -46 {60*d} -46 {70*d} -26C{58*d} -8 {30*d} -6 {16*d} -20Z', 4, '#4a2608') for d in (1, -1)) + B('#b8783a', 'M0 -40L-18 26Q0 38 18 26Z', 4, '#4a2608')
    return b + B(INK, 'M-56 38Q0 64 56 38Q44 88 0 90T-56 38Z', 5, '#4a2608') + ''.join(P(CREAM, f'M{x} {f(48+ (1-(x/50)**2)*5)}h15v13h-15Z') for x in range(-46, 40, 17)) + B(GOLD, 'M-14 -120L0 -98L14 -120L0 -140Z', 4) + ''.join(C(x, -2, 6, GOLD, 3) for x in (-84, 84)) + L('M-88 0C-120 20 -126 60 -112 96M88 0C120 20 126 60 112 96', RED, 6)
def note(c=YEL, k=0):
    return (E(-14, 14, 14, 10, c, 5, -20) + L('M-2 10V-40Q20 -34 22 -14', INK, 13) + L('M-2 10V-40Q20 -34 22 -14', c, 5)) if k else (E(-24, 16, 14, 10, c, 5, -20) + E(24, 8, 14, 10, c, 5, -20) + B(c, 'M-14 -34L36 -44V-30L-14 -20Z', 4) + L('M-12 12V-28M34 4V-38', INK, 11) + L('M-12 12V-28M34 4V-38', c, 5))
def trumpet(c=GOLD):
    """A trumpet, bell to the right."""
    b = L('M-120 -6H60M-60 -6C-90 -6 -90 34 -60 34H20C46 34 46 -6 20 -6', INK, 19) + B(c, 'M50 -16C90 -18 108 -34 122 -58C134 -58 134 46 122 46C108 22 90 4 50 4Z') + L('M-120 -6H60M-60 -6C-90 -6 -90 34 -60 34H20C46 34 46 -6 20 -6', c, 10)
    return b + ''.join(Q(x, -30, 14, 62, c, 3, 4) + Q(x + 1, -42, 12, 9, CREAM, 2, 3) for x in (-48, -28, -8)) + B(c, 'M-120 -14H-136V2H-120Z', 4)
def bass(c='#b5541c'):
    """A double bass; stands on 0,0, 300 tall."""
    b = L('M0 -8V6', INK, 9) + B(c, 'M0 -190C44 -196 58 -166 50 -140C44 -122 44 -112 56 -98C82 -66 72 -8 0 -8S-82 -66 -56 -98C-44 -112 -44 -122 -50 -140C-58 -166 -44 -196 0 -190Z', 6) + Q(-8, -296, 16, 210, INK, 3, 3) + B(c, 'M-10 -296C-18 -326 14 -330 12 -306L10 -290H-10Z', 4)
    return b + ''.join(L(f'M{12*d} -300H{26*d}M{12*d} -286H{26*d}', GOLD, 6) + L(f'M{26*d} -112C{18*d} -104 {34*d} -82 {24*d} -70', INK, 6) for d in (1, -1)) + Q(-20, -76, 40, 8, CREAM, 2, 3) + L('M-5 -290V-30M-1.500 -290V-30M2 -290V-30M5 -290V-30', '#e9dcc0', 1.300) + B(INK, 'M-10 -52H10L6 -20H-6Z', 2)
def drum():
    return B('#c9ced8', 'M-52 -120L-74 0M52 -120L74 0', 6) + C(0, -58, 56, RED, 6) + C(0, -58, 44, CREAM, 4) + P(GOLD, 'M0 -90L9 -68L32 -66L14 -51L20 -28L0 -41L-20 -28L-14 -51L-32 -66L-9 -68Z') + Q(-62, -146, 50, 32, YEL, 4) + Q(12, -146, 50, 32, YEL, 4) + ''.join(L(f'M{84*d} 0V-176', INK, 5) + E(84 * d, -178, 40, 7, GOLD, 4, 8 * d) for d in (1, -1))
def tower(x, w, h, c, y=342, s=0):
    q = random.Random(s); return Q(x, y - h, w, h + 10, c, 0, 5) + ''.join(R(x + 12 + i * 24, y - h + 16 + j * 34, 13, 20, YEL if q.random() < .55 else '#38196b') for i in range(int((w - 14) // 24)) for j in range(int(h // 34)))
def skyline(y=342, x0=-900, x1=1800, k=1):
    q = random.Random(7); x = x0; b = ''
    while x < x1: w = q.choice((78, 102, 126)); h = q.randint(90, 230) * k; b += (B('#8d3fc0', f'M{x+w/2-14} {f(y-h)}L{x+w/2} {f(y-h-46)}L{x+w/2+14} {f(y-h)}Z') if q.random() < .4 else '') + tower(x, w, h, q.choice(('#3b1f86', '#4c2399', '#2c1a6b')), y, x); x += w + q.choice((0, 10, 22))
    return b
def bin_(): return B('#aab3c4', 'M-24 -28H24L18 32H-18Z', 4) + L('M-10 -20L-7 24M10 -20L7 24M0 -20V24', '#6c7690', 4)
def street():
    """The whirlwind going down the street; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#ni)') + C(160, 70, 40, '#fff3a8', 5) + skyline(300) + R(-900, 296, 2700, 46, '#2a1550') + L('M-900 296H1800', INK, 6) + ''.join(R(x, 316, 60, 8, YEL) for x in range(-880, 1800, 120))
    for x in (450, -560, 1420): b += put(whirl(300), x, 326, 1) + put(bin_(), x - 190, 200, 1) + f'<g transform="translate({x+184} 246) rotate(38)">{bin_()}</g><g transform="translate({x+196} 96) rotate(16) scale(.6)">{hat()}</g>' + put(note(YEL), x - 176, 84, 1) + put(note(RED, 1), x - 108, 158, .9) + L(f'M{x-90} 322H{x-160}M{x+84} 326H{x+170}M{x-60} 334H{x-110}', LIME, 6)
    return b
def band():
    """The club's stage with the instruments and no players; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#st)') + ''.join(P('#6d0c1c', f'M{x} 0h26q-8 150 0 280h-26q8 -140 0 -280Z') for x in range(-900, 1800, 58)) + ''.join(P('#fff3a8', f'M{x-30} 0H{x+30}L{x+150} 300H{x-150}Z').replace('/>', ' opacity=".2"/>') for x in (450, -300, 1200)) + B(GOLD, 'M-900 0H1800V26' + 'q-37.500 40 -75 0' * 36 + 'Z') + B('#5b2c12', 'M-910 286H1810V360H-910Z') + L('M-900 306H1800M-900 326H1800', '#3a1a08', 3)
    for x in (450, -300, 1200): b += put(bass(), x - 140, 304, .84) + put(drum(), x + 20, 298, 1.05) + f'<g transform="translate({x+196} 190) rotate(-24) scale(.95)">{trumpet()}</g>' + put(note(YEL), x - 40, 92, .9) + put(note(LIME, 1), x + 96, 84, 1) + put(note(CREAM), x - 236, 92, .9)
    return b
def masks():
    """The mask on the wall between curtains, with nothing behind it; 340 high."""
    b = R(-900, 0, 2700, 342, '#1f7a4a') + ''.join(P('#2a9a5e', f'M{x} {y}L{x+45} {y-45}L{x+90} {y}L{x+45} {y+45}Z') for y in range(0, 400, 90) for x in range(-900, 1800, 180)) + ''.join(P('#2a9a5e', f'M{x} {y}L{x+45} {y-45}L{x+90} {y}L{x+45} {y+45}Z') for y in range(45, 400, 90) for x in range(-810, 1800, 180))
    for x in (450, -30, -510, 930, 1410): b += C(x, 172, 156, YEL, 6) + ''.join(P(GOLD, f'M{x} 172L{f(x+152*math.cos(a-.1))} {f(172+152*math.sin(a-.1))}A152 152 0 0 1 {f(x+152*math.cos(a+.1))} {f(172+152*math.sin(a+.1))}Z') for a in (i * math.tau / 16 for i in range(16))) + put(mask(), x, 178, 1.08)
    return b
def hats():
    b = R(-900, 0, 2700, 342, YEL) + ''.join(R(x, 0, 5, 342, '#e2b600') for x in range(-900, 1800, 34)) + Q(-910, 262, 2720, 18, '#7a3d12')
    for i, x in enumerate(range(-750, 1800, 300)): c, k, z = ((RED, INK, YEL), (LIME, PUR, RED), (PUR, YEL, LIME), (CREAM, RED, BLUE))[i % 4]; b += L(f'M{x} 262V226', INK, 14) + B('#7a3d12', f'M{x-44} 262C{x-40} 232 {x+40} 232 {x+44} 262Z') + put(hat(c, k, z), x - 14, 214, 1.02)
    return b
def ties():
    """The yellow suit's stripes with its tie; 180 high."""
    b = R(-900, 0, 2700, 182, YEL) + ''.join(R(x, 0, 5, 182, '#dcae00') for x in range(-900, 1800, 30))
    for x in range(-750, 1800, 300): b += B(CREAM, f'M{x-70} -10L{x} 190L{x+70} -10Z') + B(RED, f'M{x-20} -10H{x+20}L{x+14} 24L{x+42} 150L{x} 190L{x-42} 150L{x-14} 24Z') + ''.join(C(x + a, y, 6, INK) for a, y in ((0, 48), (-13, 72), (13, 72), (0, 96), (-20, 118), (20, 118), (0, 142), (-20, 158), (20, 158))) + B(YEL, f'M{x-74} -10L{x-4} 190H{x-90}L{x-120} 70L{x-96} 50L{x-130} 30L{x-104} -10Z') + B(YEL, f'M{x+74} -10L{x+4} 190H{x+90}L{x+120} 70L{x+96} 50L{x+130} 30L{x+104} -10Z')
    return b
def notes():
    b = R(-900, 0, 2700, 182, PUR) + ''.join(L(f'M-900 {y}' + 'q75 -40 150 0t150 0' * 9, LIME if i % 2 else GRN, 9) for i, y in enumerate((50, 74, 98, 122, 146)))
    return b + ''.join(put(note((YEL, RED, CREAM)[i % 3], i % 2), x, 92 + (i % 3 - 1) * 22, 1.25) for i, x in enumerate(range(-860, 1800, 112)))
