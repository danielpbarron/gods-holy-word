"""The drawings of the tract design "Jerusalem" (tools/tracts.py, and its QR code in tools/tract_codes.py), painted like glazed tiles in blue, turquoise and gold:
Zion with her towers, ramparts and palaces (Psalm 48:12-14: "For this is Gods"), the city burned with fire (2 Kings 25:9-10), and New Jerusalem with her gates of
pearl and twelve foundations (Revelation 21), the river and the tree of life (Revelation 22:1-2). Our own drawings. Nobody is in them; the glory is only light,
and neither the throne nor the lamb is drawn. Only what stood in Scripture's days: no domes of a later time, no crosses."""
import math, random
from tract_creatures import P, f, put
from tract_lanes import R
WHITE, NAVY, COB, SKYB, PALE, TURQ, GREEN, OCH, GOLD, RED, STONE, TAN = '#f8f5ea', '#14275e', '#2350b0', '#7fb6e0', '#d3e5ee', '#1fa3a8', '#3f9a5c', '#dd9a26', '#f4c945', '#c0432c', '#f7e3ae', '#e2be74'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=NAVY: f'<path fill="{c}"' + (f' stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if w else '') + f' d="{d}"/>'
C = lambda x, y, r, c, w=0, e=NAVY: f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}"' + (f' stroke="{e}" stroke-width="{w}"' if w else '') + '/>'
Q = lambda x, y, w, h, c, k=4: f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}" stroke="{NAVY}" stroke-width="{k}"/>'
arch = lambda x, y, w, h: f'M{f(x-w/2)} {f(y)}V{f(y-h+w/2)}A{f(w/2)} {f(w/2)} 0 0 1 {f(x+w/2)} {f(y-h+w/2)}V{f(y)}Z'
DEFS = ''
def joints(x0, y0, x1, y1, s=90, c='#6d7f9c', o=.26):
    """The joints between the tiles, laid over a picture, with a shine along each."""
    d = ''.join(f'M{x} {y0}V{y1}' for x in range(x0, x1 + 1, s)) + ''.join(f'M{x0} {y}H{x1}' for y in range(y0, y1 + 1, s))
    e = ''.join(f'M{x+3} {y0}V{y1}' for x in range(x0, x1 + 1, s)) + ''.join(f'M{x0} {y+3}H{x1}' for y in range(y0, y1 + 1, s))
    return f'<path fill="none" stroke="{c}" stroke-width="2.500" opacity="{o}" d="{d}"/><path fill="none" stroke="#fff" stroke-width="2.500" opacity="{o:.2f}" d="{e}"/>'
def teeth(x, y, w, n, h=12):
    """The top edge of a wall, as a path from x to x+w."""
    k = w / (2 * n - 1); return ''.join(f'V{f(y-h)}H{f(x+(2*i+1)*k)}V{f(y)}' + (f'H{f(x+(2*i+2)*k)}' if i < n - 1 else '') for i in range(n))
def stones(x, y, w, h, c=TAN, bh=20, seed=1):
    r = random.Random(seed); d = ''
    for j, yy in enumerate(range(int(y + bh), int(y + h), bh)): d += ''.join(f'M{f(x+a+(j%2)*18)} {yy}h{r.randint(12,22)}' for a in range(8, int(w) - 30, 46))
    return L(d, c, 3)
def rampart(x, y, w, h, c=STONE, k=TAN, seed=1): return B(c, f'M{f(x)} {f(y+h)}V{f(y)}{teeth(x, y, w, max(2, round(w/26)))}V{f(y+h)}Z') + stones(x, y, w, h, k, 20, seed)
def tower(h=150, w=64, c=STONE, band=TURQ, k=TAN):
    """A tower; stands on 0,0."""
    return B(c, f'M{-w/2} 0V{-h}H{w/2}V0Z') + B(c, f'M{-w/2-8} {-h}V{-h-20}{teeth(-w/2-8, -h-20, w+16, 4, 13)}V{-h}Z') + R(-w / 2 + 2, -h + 14, w - 4, 13, band) + L(f'M{-w/2} {-h+14}H{w/2}M{-w/2} {-h+27}H{w/2}', NAVY, 2.5) + ''.join(P(NAVY, arch(0, -h + y, 13, 27)) for y in (68, 112) if y < h - 12) + stones(-w / 2 + 2, -h + 30, w - 4, h - 34, k, 24, h)
def gate(w=70, h=92, c=STONE):
    """The great gate, doors shut to nobody: they stand open on light."""
    return Q(-w * .82, -h - 26, w * 1.64, h + 26, c) + B(TURQ, arch(0, 0, w + 16, h + 9)) + B(GOLD, arch(0, 0, w - 4, h - 4)) + L(''.join(f'M0 -6L{f(w*.42*math.cos(a))} {f(-6-(h-20)*math.sin(a))}' for a in (.5, 1, 1.57, 2.14, 2.64)), WHITE, 4) + ''.join(B(COB, f'M{s*(w/2-2)} 0V{-h+w/2}L{s*(w/2-15)} {-h+w/2+3}V-6Z', 3) for s in (1, -1))
def house(w, h, c, r=0):
    """A flat-roofed house; stands on 0,0. r: how its windows and roof edge look."""
    b = Q(-w / 2, -h, w, h, c) + Q(-w / 2 - 4, -h - 7, w + 8, 9, (WHITE, TURQ, COB, OCH)[r % 4], 3); n = 2 if w > 50 else 1
    for y in range(20, int(h) - 8, 34): b += ''.join(P(NAVY if r % 3 else COB, arch(x, -h + y + 16, 11, 20)) for x in ((-w * .22, w * .22) if n == 2 else (0,)))
    return b
def temple(c=WHITE):
    """The house of Yehvah, with its two pillars; stands on 0,0, about 150 high."""
    return Q(-62, -112, 124, 112, c) + Q(-70, -122, 140, 13, GOLD, 4) + Q(-36, -150, 72, 150, c) + Q(-43, -160, 86, 13, GOLD, 4) + B(COB, arch(0, 0, 38, 88)) + L('M0 0V-66', GOLD, 4) + ''.join(Q(x - 7, -96, 14, 96, OCH, 3) + Q(x - 11, -110, 22, 16, GOLD, 3) for x in (-28, 28)) + ''.join(P(NAVY, arch(x, -72, 9, 20)) for x in (-51, 51)) + L('M-56 -40H-44M44 -40H56', SKYB, 4)
def olive(k=GREEN): return L('M0 0C-8 -14 8 -24 0 -44M0 -22L14 -38', NAVY, 11) + L('M0 0C-8 -14 8 -24 0 -44M0 -22L14 -38', '#8a5a34', 5) + B(k, 'M-34 -46C-46 -66 -28 -84 -12 -80C-4 -98 28 -94 28 -76C48 -72 44 -44 24 -42C8 -34 -20 -34 -34 -46Z') + L('M-20 -58l8 -7M-4 -70l8 -7M12 -56l8 -7M-6 -50l8 -7M24 -66l6 -6', WHITE, 3)
def cypress(): return L('M0 0V-14', NAVY, 7) + B('#2c7a6a', 'M0 -112C15 -84 19 -40 9 -10H-9C-19 -40 -15 -84 0 -112Z') + L('M0 -88V-26M-6 -60V-30M6 -60V-30', TURQ, 3)
def hill(c, y, pk, x0=-900, x1=1800, cx=450, w=760): return B(c, f'M{x0} 700V{y}H{cx-w}C{cx-w*.6:.0f} {y} {cx-w*.4:.0f} {y-pk} {cx} {y-pk}S{cx+w*.6:.0f} {y} {cx+w} {y}H{x1}V700Z', 4)
def rays(cx, cy, r, n=28, c=GOLD, o=.55, a0=math.pi, a1=math.tau):
    k = (a1 - a0) / n; return f'<path fill="{c}" opacity="{o}" d="' + ''.join(f'M{cx} {cy}L{f(cx+r*math.cos(a0+k*(i+.2)))} {f(cy+r*math.sin(a0+k*(i+.2)))}L{f(cx+r*math.cos(a0+k*(i+.7)))} {f(cy+r*math.sin(a0+k*(i+.7)))}Z' for i in range(n)) + '"/>'
def zion(cx=450, base=0, big=1, fire=False, seed=4, wide=380, top=True):
    """The city on her mountain inside her wall. The foot of the wall is at y = base; about 330 high and 2*wide wide."""
    r = random.Random(seed); b = ''; A = (STONE, WHITE, '#f3cf86', PALE, STONE, '#efd9b0') if not fire else ('#7d4a3a', '#a5603c', '#5f3a44', '#8a5648')
    for row, (y, half, st) in enumerate(((-176, wide * .34, 52), (-134, wide * .62, 56), (-92, wide * .82, 58), (-52, wide * .93, 60))):
        if row == 1 and top and not fire: b += put(temple(), cx, base - 172, .95)
        n = int(half * 2 / st)
        for i in range(n + 1):
            x = cx - half + i * half * 2 / n; u = abs(x - cx) / wide; h = r.choice((44, 56, 70)) * (1 - u * .3); b += put(house(r.choice((42, 54, 62)), h, r.choice(A), r.randint(0, 5)), x, base + y + u * u * 60, 1)
            if not fire and r.random() < .2: b += put(cypress(), x + 27, base + y + u * u * 60 + 3, .62)
    return b
def wall(cx, y, wide, h=74, c=STONE, k=TAN, band=TURQ, th=120, broken=False):
    b = rampart(cx - wide, y - h, wide * 2, h, c, k) if not broken else B(c, f'M{cx-wide} {y}V{y-h}H{cx-wide*.7:.0f}L{cx-wide*.62:.0f} {y-h+26}L{cx-wide*.52:.0f} {y-h+8}H{cx-wide*.36:.0f}L{cx-wide*.28:.0f} {y-20}L{cx-wide*.12:.0f} {y-8}L{cx+wide*.1:.0f} {y-22}L{cx+wide*.2:.0f} {y-h+20}L{cx+wide*.34:.0f} {y-h}H{cx+wide*.6:.0f}L{cx+wide*.68:.0f} {y-h+34}L{cx+wide*.8:.0f} {y-h+6}H{cx+wide}V{y}Z') + stones(cx - wide, y - h + 20, wide * .6, h - 20, k) + stones(cx + wide * .36, y - h + 20, wide * .6, h - 20, k)
    if broken: return b
    return b + ''.join(put(tower(th + d, 60, c, band, k), cx + s * x, y, 1) for x, d in ((wide, 0), (wide * .58, 10)) for s in (1, -1)) + put(gate(66, 86, c), cx, y, 1)
def far(y, seed, c='#a9cfd8', x0=-900, x1=1800):
    r = random.Random(seed); d = f'M{x0} 700V{y}'; x = x0
    while x < x1: s = r.randint(170, 300); d += f'Q{x+s/2:.0f} {y-r.randint(40,90)} {x+s} {y}'; x += s
    return B(c, d + 'V700Z', 3.5, COB)
def grove(xs, y, seed=2):
    r = random.Random(seed); return ''.join(put(olive(r.choice((GREEN, '#5aa66a', '#2f8a72'))) if r.random() < .7 else cypress(), x + r.randint(-12, 12), y + r.randint(-6, 8), r.uniform(.72, .98)) for x in xs)
def border(y, h, x0=-900, x1=1800, a=COB, c=WHITE, k=TURQ):
    """A band of vine and pomegranates between two lines."""
    m = y + h / 2; s = h * 1.8; n = int((x1 - x0) / s) + 1; d = f'M{x0} {f(m)}' + ''.join(f'q{f(s/4)} {f((-1)**i*h*.42)} {f(s/2)} 0' for i in range(2 * n)); b = R(x0, y, x1 - x0, h, a) + L(d, k, h * .07)
    for i in range(2 * n):
        x = x0 + (i + .5) * s / 2; g = 1 if i % 2 else -1; b += put(B(RED if i % 2 else GOLD, 'M0 -13C15 -13 17 12 0 14C-17 12 -15 -13 0 -13Z', 2.500, WHITE) + P(GOLD if i % 2 else OCH, 'M-7 -12L-9 -23L-3 -17L0 -25L3 -17L9 -23L7 -12Z'), x, m + g * h * .12, h / 78) + ''.join(P(c, f'M{f(x+q*h*.3)} {f(m-g*h*.16)}q{f(q*h*.12)} {f(-g*h*.24)} {f(q*h*.34)} {f(-g*h*.12)}q{f(-q*h*.08)} {f(g*h*.22)} {f(-q*h*.34)} {f(g*h*.12)}Z') for q in (1, -1))
    return b + R(x0, y, x1 - x0, h * .06, GOLD) + R(x0, y + h * .94, x1 - x0, h * .06, GOLD)
def vines(): return border(0, 182) + joints(-900, 0, 1800, 182, 90)
def towers():
    """Her towers and her rampart, near at hand: "Count her towers" (Psalm 48:12-13); 340 high."""
    b = R(-900, 0, 2700, 342, PALE) + rays(450, 330, 1500, 44, WHITE, .75) + far(200, 6); r = random.Random(3); A = (STONE, WHITE, '#f3cf86', '#efd9b0')
    b += ''.join(put(house(r.choice((62, 74, 88)), h, r.choice(A), r.randint(0, 5)), x, y, 1.1) for y, h, o in ((190, 74, 0), (236, 76, 38)) for x in range(-880 + o, 1800, 82)) + ''.join(put(cypress(), x, 214, 1) for x in range(-840, 1800, 250))
    b += rampart(-900, 214, 2700, 130, STONE, TAN, 5) + R(-900, 246, 2700, 9, TURQ) + L('M-900 246H1800M-900 255H1800', NAVY, 2.500)
    for i, x in enumerate(range(-810, 1800, 180)): h, w, c, k = ((236, 92, STONE, TURQ), (186, 78, WHITE, COB), (216, 84, '#f3cf86', RED), (176, 96, STONE, COB))[i % 4]; b += put(tower(h, w, c, k, TAN if c != WHITE else PALE), x, 344)
    return b + joints(-900, 0, 1800, 342, 85)
def flame(h, c=RED, k=GOLD): return B(c, f'M0 0C-34 -8 -30 {-h*.36:.0f} -14 {-h*.5:.0f}C-12 {-h*.36:.0f} -4 {-h*.38:.0f} -6 {-h*.56:.0f}C-8 {-h*.74:.0f} 4 {-h*.84:.0f} 6 {-h}C22 {-h*.74:.0f} 14 {-h*.62:.0f} 22 {-h*.5:.0f}C40 {-h*.3:.0f} 30 -6 0 0Z', 3.5) + P(k, f'M2 -2C-14 -6 -12 {-h*.22:.0f} -2 {-h*.34:.0f}C0 {-h*.24:.0f} 6 {-h*.3:.0f} 6 {-h*.46:.0f}C18 {-h*.3:.0f} 20 -6 2 -2Z')
def smoke(x, y, s, c='#3b4c86', g=1): return put(L('M0 0C-30 -30 34 -52 4 -88C-24 -122 -66 -100 -58 -72C-52 -52 -26 -58 -30 -76M4 -88C20 -120 58 -128 70 -104C78 -84 52 -72 46 -90', c, 13), x, y, s, g)
def burned():
    """The city broken up and burned with fire (2 Kings 25:9-10); 340 high."""
    b = R(-900, 0, 2700, 342, NAVY) + rays(450, 330, 1500, 44, RED, .42) + ''.join(smoke(x, y, s, c, g) for x, y, s, c, g in ((290, 170, 1.2, '#4a5c98', 1), (470, 130, 1, '#6a7ab0', -1), (640, 170, 1.25, '#4a5c98', -1), (60, 220, 1.1, '#3b4c86', 1), (850, 220, 1.1, '#3b4c86', -1), (-160, 250, 1.2, '#33437a', 1), (1080, 250, 1.2, '#33437a', -1), (-420, 260, 1.3, '#33437a', 1), (1340, 260, 1.3, '#33437a', -1), (-700, 260, 1.2, '#33437a', 1), (1620, 260, 1.2, '#33437a', -1)))
    b += hill('#4a2c4a', 306, 110, w=640) + f'<g transform="translate(450 300) scale(.86)">{zion(0, 0, fire=True, wide=400)}' + ''.join(put(flame(h), x, y, 1) for x, y, h in ((-300, -76, 110), (-214, -110, 130), (-120, -170, 150), (-30, -186, 175), (62, -186, 160), (146, -160, 140), (232, -110, 128), (312, -76, 104), (-160, -66, 96), (-60, -76, 118), (40, -70, 104), (128, -66, 112), (212, -56, 90))) + wall(0, 0, 420, 62, '#a5603c', '#5f3a44', broken=True) + '</g>'
    r = random.Random(8); return b + B('#33203e', 'M-900 342V304Q-300 288 60 310T900 308T1800 304V342Z') + ''.join(Q(x, 318 - r.randint(0, 14), r.randint(20, 36), 16, r.choice(('#a5603c', '#7d4a3a', '#8a5648')), 3) for x in range(-880, 1800, 62)) + ''.join(put(flame(r.randint(50, 90)), x, 326, 1) for x in range(-850, 1800, 170) if not 60 < x < 840) + joints(-900, 0, 1800, 342, 85, '#0a1230', .36)
GEMS = (('#5fb58a', '#a6e0bf'), ('#1f4fc4', '#7fa6f2'), ('#a9c4d8', '#eef7fb'), ('#128a4e', '#5fd397'), ('#c8623a', '#f6d3b4'), ('#a81f2a', '#ee6a62'), ('#d6b426', '#fbea8c'), ('#1f9d9a', '#90e6dc'), ('#e08a1e', '#fdd07a'), ('#86b52e', '#d3ee8a'), ('#c4401e', '#fb9a5c'), ('#6f3aa8', '#c39bf0'))
def cloud(c=WHITE): return B(c, 'M-60 16C-90 12 -84 -22 -54 -18C-50 -48 -6 -50 4 -26C26 -46 64 -30 58 -8C86 -4 78 18 52 16Z', 4, COB) + L('M-40 -2Q-30 -20 -14 -8M10 -8Q26 -24 40 -8', SKYB, 5)
def pearl(w=74, h=88): return B(TURQ, arch(0, 0, w + 14, h + 8)) + B('#fdf3ee', arch(0, 0, w, h)) + B(GOLD, arch(0, 0, w * .56, h * .7), 3) + L(f'M{-w*.36:.0f} {-h*.5:.0f}Q{-w*.34:.0f} {-h*.84:.0f} -4 {-h*.9:.0f}', '#f3b9c4', 5) + L(f'M{w*.38:.0f} -8V{-h*.5:.0f}', PALE, 5)
def holy(wide=400, n=3, fh=6.4):
    """New Jerusalem: gold houses, a wall of jasper, gates of pearl, twelve foundations; its foot at 0,0."""
    F = fh * 12; r = random.Random(12); b = ''
    for y, half, st, m in ((-150, .34, 50, 1.35), (-112, .62, 52, 1.1), (-70, .9, 54, .95)):
        k = int(wide * half * 2 / st)
        for i in range(k + 1):
            x = -wide * half + i * wide * half * 2 / k; w, h = r.choice((36, 44, 52)), r.choice((50, 64, 82)) * m; c = r.choice((GOLD, '#fbe08a', '#eeb537', '#fdeeb4')); b += put(Q(-w / 2, -h, w, h, c, 3.5) + (P(WHITE, arch(0, -h + 36, 13, 24)) if i % 2 else B(c, f'M{-w/2} {-h}V{-h-9}{teeth(-w/2, -h-9, w, 3, 9)}V{-h}Z', 3.5) + P(WHITE, arch(0, -h + 34, 11, 20))), x, y - F + 60, 1)
    b += rampart(-wide, -F - 66, wide * 2, 66, '#8fd3b4', '#5fb58a') + ''.join(put(tower(112, 54, '#a8dfc4', GOLD, '#5fb58a'), s * wide, -F, 1) for s in (1, -1))
    e = wide + 38; w = e / 6      # side by side, each cut from one stone
    for i, (c, k) in enumerate(GEMS):
        x = -e + i * w; b += Q(x, -F, w, F, c) + f'<path fill="{k}" opacity=".7" d="M{f(x+2)} {f(-F+2)}h{f(w-4)}l-13 13H{f(x+15)}Z"/><path fill="{k}" opacity=".3" d="M{f(x+2)} {f(-F+2)}l13 13V-15L{f(x+2)} -2Z"/><path fill="{NAVY}" opacity=".22" d="M{f(x+2)} -2l13 -13H{f(x+w-15)}l13 13Z"/>' + L(f'M{f(x+22)} {f(-F+32)}l12 -10', '#fff', 5)
    return b + ''.join(put(pearl(), x, -F, 1) for x in ((-wide * .56, 0, wide * .56) if n == 3 else (0,)))
def bride():
    """The holy city coming down out of the heaven (Revelation 21:2, 10-21); 340 high."""
    b = R(-900, 0, 2700, 342, PALE) + rays(450, 170, 1600, 72, GOLD, .6, 0, math.tau) + f'<g transform="translate(450 304) scale(.92)">{holy()}</g>'
    return b + ''.join(put(cloud(c), x, y, s) for x, y, s, c in ((40, 316, 1.1, WHITE), (180, 334, 1.1, WHITE), (330, 340, 1, WHITE), (560, 342, 1, WHITE), (710, 334, 1.1, WHITE), (870, 316, 1.1, WHITE), (-110, 336, 1.3, WHITE), (1020, 336, 1.3, WHITE), (-300, 316, 1.3, WHITE), (1210, 316, 1.3, WHITE), (-480, 340, 1.3, WHITE), (1390, 340, 1.3, WHITE), (-660, 318, 1.3, WHITE), (1570, 318, 1.3, WHITE), (-840, 338, 1.3, WHITE), (1750, 338, 1.3, WHITE), (-180, 110, 1, WHITE), (1090, 110, 1, WHITE), (-520, 150, 1.1, WHITE), (1430, 150, 1.1, WHITE))) + joints(-900, 0, 1800, 342, 85)
def gem(i, s=1):
    c, k = GEMS[i % 12]; o = [(66 * math.cos(a), 66 * math.sin(a)) for a in (math.pi / 8 + j * math.pi / 4 for j in range(8))]; n = [(x * .56, y * .56) for x, y in o]; pt = lambda p: f'{f(p[0])} {f(p[1])}'
    return f'<g transform="scale({s})">' + B(c, 'M' + 'L'.join(map(pt, o)) + 'Z', 5) + ''.join(f'<path fill="{k}" opacity="{(.75,.15,.45,.1,.3,.05,.2,.55)[j]}" d="M{pt(o[j])}L{pt(o[(j+1)%8])}L{pt(n[(j+1)%8])}L{pt(n[j])}Z"/>' for j in range(8)) + B(k, 'M' + 'L'.join(map(pt, n)) + 'Z', 3) + L('M-16 -12L4 -24', '#fff', 6) + '</g>'
def twelve():
    """The twelve foundations, each a precious stone (Revelation 21:19-20); 180 high."""
    return R(-900, 0, 2700, 182, COB) + ''.join(R(x + 6, 6, 138, 170, (WHITE, PALE)[i % 2]) + ''.join(P(TURQ, f'M{x+a} {b}l{c*26} 0l{-c*26} {d*26}Z') for a, b, c, d in ((12, 12, 1, 1), (138, 12, -1, 1), (12, 170, 1, -1), (138, 170, -1, -1))) + put(gem(i), x + 75, 91, .92) for i, x in enumerate(range(-900, 1800, 150)))
def life(c=GREEN):
    """The tree of life with its fruit; stands on 0,0, about 200 high."""
    r = random.Random(5); b = L('M0 0C-8 -40 10 -60 0 -110M0 -56C24 -76 40 -84 50 -110M0 -66C-24 -84 -40 -92 -50 -116', NAVY, 22) + L('M0 0C-8 -40 10 -60 0 -110M0 -56C24 -76 40 -84 50 -110M0 -66C-24 -84 -40 -92 -50 -116', '#a8713a', 13)
    P_ = ((-62, -118, 38), (62, -114, 38), (-34, -160, 40), (36, -158, 40), (0, -124, 42), (0, -190, 32)); b += ''.join(C(x, y, q, c, 5) for x, y, q in P_) + ''.join(C(x, y, q - 2, c) for x, y, q in P_)
    b += ''.join(f'<path fill="{TURQ if i % 2 else "#8fce7a"}" transform="translate({x} {y}) rotate({r.randint(0,180)})" d="M-11 0Q0 -9 11 0Q0 9 -11 0Z"/>' for i, (x, y) in enumerate((x + r.randint(-6, 6), y + r.randint(-5, 5)) for x in range(-84, 90, 24) for y in range(-206, -90, 24) if any(math.hypot(x - a, y - e) < q - 8 for a, e, q in P_)))
    return b + ''.join(C(x, y, 9, k, 2.500) for (x, y), k in zip(((-76, -108), (-48, -132), (-20, -112), (14, -140), (44, -120), (74, -104), (-50, -170), (-18, -188), (20, -178), (52, -164), (-8, -152), (30, -100)), (RED, GOLD, '#c39bf0', OCH, RED, GOLD, OCH, RED, GOLD, RED, GOLD, '#c39bf0')))
def river():
    """The river of water of life and the tree of life on this side and on that (Revelation 22:1-2); 340 high."""
    b = R(-900, 0, 2700, 342, NAVY) + rays(450, 120, 1700, 80, GOLD, .5, 0, math.tau) + C(450, 120, 74, '#fff3bd') + far(150, 9, '#2c7a6a') + R(-900, 148, 2700, 200, '#5aa66a') + f'<circle cx="450" cy="118" r="52" fill="{WHITE}"/>'
    b += B(SKYB, 'M432 118C400 160 520 176 468 214C400 254 240 276 170 344H770C740 300 700 262 610 226C540 196 560 160 468 118Z', 5) + L('M452 140C440 168 536 184 500 220C450 262 340 290 290 336M470 150C470 176 560 190 560 224C560 260 480 290 460 336M540 236C600 260 640 300 650 336', WHITE, 5) + L('M420 262C390 280 370 300 360 330M530 270C540 290 560 310 560 336', COB, 5)
    return b + ''.join(put(life(c), x, y, s, g) for x, y, s, g, c in ((292, 232, .84, 1, GREEN), (632, 226, .84, -1, GREEN), (90, 300, 1.12, -1, GREEN), (830, 300, 1.12, 1, GREEN), (-120, 318, 1.2, 1, '#2f8a72'), (1040, 318, 1.2, -1, '#2f8a72'), (-330, 300, 1.15, 1, GREEN), (1240, 300, 1.15, -1, GREEN), (-600, 322, 1.2, 1, '#2f8a72'), (1510, 322, 1.2, -1, '#2f8a72'), (-850, 300, 1.15, 1, GREEN), (1760, 300, 1.15, -1, GREEN))) + ''.join(L(f'M{x} 336q-3 -12 -9 -18M{x} 336q3 -14 9 -20', '#2c7a4a', 4) for x in (*range(-880, 130, 66), *range(800, 1800, 66))) + joints(-900, 0, 1800, 342, 85, '#0a1230', .3)
