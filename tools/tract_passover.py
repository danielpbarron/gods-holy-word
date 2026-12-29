"""The drawings of the tract design "The Passover" (tools/tracts.py, and its QR code in tools/tract_codes.py), as cloth dyed with indigo, the pattern kept white with
wax; the only red in it is the blood on the lintel and the two doorposts (Exodus 12:7, 22). The bunch of hyssop and the basin, the bread without leaven, the staff,
the belt and the sandals (12:8, 11), midnight in Egypt (12:29) and the going out (12:37). Our own drawings; the lamb is not drawn."""
from tract_kit import *
DYE, DEEP, MID, PALE, WHITE, RED = '#1d2f6f', '#101b47', '#3f5fa8', '#a9c0e6', '#f3f7ff', '#c8102e'
W = lambda d, w=3, c=WHITE, x='': L(d, c, w, x)
DOT = lambda d, w=4, g=9, c=WHITE: L(d, c, w, f'stroke-dasharray="0 {g}"')
def cloth(x0=-900, x1=1800, y0=0, y1=342, seed=1, c=DYE, n=None):
    """Indigo, a little uneven, with the fine cracks the wax leaves."""
    r = random.Random(seed); w, h = x1 - x0, y1 - y0; b = R(x0, y0, w, h, c); n = n or int(w * h / 26000)
    for _ in range(n): b += f'<ellipse cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" rx="{r.uniform(50,190):.0f}" ry="{r.uniform(26,90):.0f}" fill="{r.choice((DEEP,DEEP,MID))}" opacity="{r.uniform(.07,.2):.2f}"/>'
    d = ''
    for _ in range(int(n * 1.7)):
        x, y, a = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(0, math.tau); d += f'M{x:.0f} {y:.0f}'
        for _ in range(r.randint(3, 7)): a += r.uniform(-.7, .7); q = r.uniform(12, 38); x += q * math.cos(a); y += q * math.sin(a); d += f'L{x:.0f} {y:.0f}'
    return b + L(d, PALE, 1, 'opacity=".34"')
def hem(y, x0=-900, x1=1800, up=1):
    """A patterned edge: waves, dots and small flowers."""
    b = W(f'M{x0} {y}H{x1}', 3.4) + DOT(f'M{x0} {y+up*8}H{x1}', 4.6, 10) + W(f'M{x0} {y+up*16}H{x1}', 2)
    return b + W(f'M{x0} {y+up*30}' + f'q9 {-10*up} 18 0t18 0' * int((x1 - x0) / 36 + 1), 2.6)
def flower(x, y, r, n=8, c=WHITE): return f'<g transform="translate({x} {y})">' + ''.join(f'<path transform="rotate({360*i/n:.0f})" d="M0 {-r*.2:.1f}C{r*.34:.1f} {-r*.5:.1f} {r*.2:.1f} {-r*.9:.1f} 0 {-r}S{-r*.34:.1f} {-r*.5:.1f} 0 {-r*.2:.1f}Z" fill="{c}"/>' for i in range(n)) + C(0, 0, r * .15, c) + '</g>'
def star(x, y, r): return W(''.join(f'M{f(x+r*.28*math.cos(a))} {f(y+r*.28*math.sin(a))}L{f(x+r*math.cos(a))} {f(y+r*math.sin(a))}' for a in (i * math.pi / 4 for i in range(8))), max(1.6, r * .16))
def moon(x, y, r):
    """The full moon of the fourteenth day."""
    return C(x, y, r, WHITE) + ''.join(C(x + r * u, y + r * v, r * q, PALE, x=' ') if False else f'<circle cx="{f(x+r*u)}" cy="{f(y+r*v)}" r="{f(r*q)}" fill="{PALE}" opacity=".55"/>' for u, v, q in ((-.3, -.3, .2), (.3, .1, .26), (-.2, .4, .16), (.2, -.5, .1), (-.55, .1, .1))) + ''.join(DOT(f'M{f(x-q)} {y}a{f(q)} {f(q)} 0 1 0 {f(2*q)} 0a{f(q)} {f(q)} 0 1 0 {f(-2*q)} 0', w, g) for q, w, g in ((r * 1.2, 5, 11), (r * 1.42, 4, 13), (r * 1.7, 3.2, 16)))
def blood(x0, x1, y0, y1, w=20, seed=1):
    """Struck with the hyssop on the lintel and the two doorposts, and nowhere else."""
    r = random.Random(seed); b = ''
    b += P(RED, limb([(x0 - 2, y0, w * .42), (x0 + (x1 - x0) * .3, y0 - 3, w * .56), (x0 + (x1 - x0) * .7, y0 + 3, w * .5), (x1 + 2, y0 - 1, w * .4)]))
    for x in (x0 - w * .1, x1 + w * .1): b += P(RED, limb([(x, y0 + w * .3, w * .44), (x + 2, y0 + (y1 - y0) * .32, w * .5), (x - 2, y0 + (y1 - y0) * .62, w * .36), (x + 1, y0 + (y1 - y0) * .8, w * .14)]))
    for _ in range(int((x1 - x0) / 13)): x = r.uniform(x0, x1); h = r.uniform(w * .7, w * 1.7); b += P(RED, limb([(x, y0, w * .12), (x, y0 + h * .6, w * .1), (x, y0 + h, w * .15)]))
    return b
def house(w=300, h=360, dw=130, dh=230, mark=True, lit=True, seed=1, wins=True):
    """A house of Israel, its door shut in by the blood; stands on 0,0."""
    k = w / 300; b = P(DEEP, f'M{-w/2} 0V{-h}H{w/2}V0Z') + W(f'M{-w/2} 0V{-h}H{w/2}V0', 5 * k + 1) + L(f'M{-w/2-14*k:.0f} {-h}H{w/2+14*k:.0f}V{-h-24*k:.0f}H{-w/2-14*k:.0f}Z', WHITE, 4 * k + 1).replace('fill="none"', f'fill="{DEEP}"') + DOT(f'M{-w/2-4*k:.0f} {-h-12*k:.0f}H{w/2+6*k:.0f}', 6 * k, 14 * k)
    r = random.Random(seed)
    for j in range(int(h / (30 * k))):
        y = -h + 18 * k + j * 30 * k
        b += W(''.join(f'M{f(x)} {f(y)}h{f(17*k)}' for x in range(int(-w/2 + 12 * k + (j % 2) * 20 * k), int(w/2 - 20 * k), int(40 * k)) if not (abs(x + 8 * k) < dw / 2 + 24 * k and y > -dh - 26 * k)), 1.8, PALE, 'opacity=".75"')
    if wins: b += ''.join(P(DEEP, f'M{x-16*k:.0f} {-h*.56:.0f}V{-h*.74:.0f}H{x+16*k:.0f}V{-h*.56:.0f}Z') + (P(WHITE, f'M{x-12*k:.0f} {-h*.56-5*k:.0f}V{-h*.74+5*k:.0f}H{x+12*k:.0f}V{-h*.56-5*k:.0f}Z') if lit else '') + W(f'M{x-16*k:.0f} {-h*.56:.0f}V{-h*.74:.0f}H{x+16*k:.0f}V{-h*.56:.0f}ZM{x} {-h*.56:.0f}V{-h*.74:.0f}', 2.6, DEEP if False else WHITE) for x in (-w * .415, w * .415))
    b += P(MID if lit else '#0a1130', f'M{-dw/2} 0V{-dh}H{dw/2}V0Z') + W(f'M{-dw/2-13*k:.0f} 0V{-dh-15*k:.0f}H{dw/2+13*k:.0f}V0M{-dw/2} 0V{-dh}H{dw/2}V0', 3.4 * k + .8)
    if lit: b += ''.join(W(f'M{f(x)} {-4*k:.0f}V{-dh+5*k:.0f}', 2.2, PALE) for x in [(-dw / 2) + dw * i / 5 for i in range(1, 5)]) + W(f'M{-dw/2} {-dh*.7:.0f}H{dw/2}M{-dw/2} {-dh*.26:.0f}H{dw/2}', 5 * k) + C(dw * .3, -dh * .46, 6 * k, WHITE)
    return b + (blood(-dw/2 - 7 * k, dw/2 + 7 * k, -dh - 8 * k, 0, 24 * k, seed) if mark else '')
def hyssop(h=200, seed=1, red=False):
    """A bunch of hyssop, tied, its flowers up; its stalks end on 0,0."""
    r = random.Random(seed); b = ''
    for i in range(9):
        a = (i - 4) * .135 + r.uniform(-.03, .03); q = h * r.uniform(.84, 1); pt = lambda t, s=0: (q * t * math.sin(a * (.35 + .75 * t)) + s * math.cos(a), -q * t * math.cos(a * .8) + s * math.sin(a)); d = 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in (pt(t / 8) for t in range(9))); b += W(d, 3)
        for t in (.34, .43, .52, .61, .7, .78, .85, .92, .98):
            for s in (-1, 1): x, y = pt(t); b += put(P((RED if t > .8 else WHITE) if red else WHITE, turn_leaf(s, t, a)), x, y, h / 200)
    return b + P(PALE, f'M{-h*.055:.0f} {-h*.2:.0f}H{h*.055:.0f}V{-h*.27:.0f}H{-h*.055:.0f}Z')
def turn_leaf(s, t, a): u = a * .9 + s * (.95 if t < .75 else .6); n = 17 if t < .75 else 12; c, v = math.sin(u), -math.cos(u); return f'M0 0Q{f(n*.5*c-4.4*v)} {f(n*.5*v+4.4*c)} {f(n*c)} {f(n*v)}Q{f(n*.5*c+4.4*v)} {f(n*.5*v-4.4*c)} 0 0Z'
def basin(w=90): return P(DEEP, f'M{-w} -52H{w}C{w*.94:.0f} -16 {w*.4:.0f} 0 0 0S{-w*.94:.0f} -16 {-w} -52Z') + W(f'M{-w} -52C{-w*.94:.0f} -16 {-w*.4:.0f} 0 0 0S{w*.94:.0f} -16 {w} -52', 4) + f'<ellipse cx="0" cy="-52" rx="{w}" ry="{w*.15:.0f}" fill="{RED}" stroke="{WHITE}" stroke-width="4"/>' + W(f'M{-w*.8:.0f} -30' + f'q{w*.1:.0f} -10 {w*.2:.0f} 0t{w*.2:.0f} 0' * 4, 2.6) + DOT(f'M{-w*.6:.0f} -15H{w*.64:.0f}', 4.4, 11)
def cover(x0=-1300, x1=2300, y0=-900):
    b = cloth(x0, x1, y0, 700, 3) + moon(662, 72, 42); r = random.Random(7)
    pts = []
    while len(pts) < 160:
        x, y = r.uniform(x0, x1), r.uniform(y0, 330)
        if all(math.hypot(x - u, y - v) > 74 for u, v in pts) and math.hypot(x - 662, y - 72) > 100 and not (-60 < x < 960 and y < -70): pts.append((x, y))
    b += ''.join(star(x, y, r.uniform(8, 19)) if i % 3 else flower(round(x), round(y), r.uniform(13, 20)) for i, (x, y) in enumerate(pts))
    b += P(DEEP, f'M{x0} 560H{x1}V700H{x0}Z') + ''.join(put(house(210, 236, 78, 140, seed=i + 5), x, 596, 1) for i, x in enumerate((120, 780, -140, 1040, -400, 1300, -660, 1560))) + put(house(330, 420, 160, 290, wins=True), 450, 604, 1)
    b += W(f'M{x0} 604H{x1}', 4) + DOT(f'M{x0} 616H{x1}', 5, 11) + W(f'M{x0} 630' + 'q12 -12 24 0t24 0' * 76, 3)
    return b + put(basin(46), 652, 606, 1) + turn(hyssop(150, 3, True), 664, 560, 14, 1)
def one():
    """Take a bunch of hyssop, dip it in the blood that is in the basin, and touch the lintel and the two doorposts."""
    b = cloth(seed=11) + hem(8) + hem(334, up=-1) + ''.join(put(basin(92), x, 296, 1) + turn(hyssop(196, i + 2, True), x + 26, 256, 16, 1) for i, x in enumerate((444, -190, 1078, -720, 1610)))
    return b + ''.join(flower(x, y, r) for x, y, r in ((296, 150, 26), (614, 130, 28), (150, 200, 40), (760, 196, 40), (20, 110, 26), (880, 100, 26), (-20, 236, 24), (930, 240, 24), (-400, 180, 42), (1300, 180, 42), (-520, 100, 24), (1420, 100, 24), (-560, 240, 24), (1450, 250, 24)))
def loaf(r=58):
    """A round of bread without leaven, pricked and scorched."""
    q = random.Random(int(r)); return C(0, 0, r, PALE) + C(0, 0, r - 4, WHITE) + ''.join(C(round((r - 16 - 12 * j) * math.cos(a), 1), round((r - 16 - 12 * j) * math.sin(a), 1), 2.6, DYE) for j in range(4) if r - 16 - 12 * j > 4 for a in (i * math.tau / max(4, int((r - 16 - 12 * j) * .42)) for i in range(max(4, int((r - 16 - 12 * j) * .42))))) + ''.join(f'<ellipse cx="{q.uniform(-r*.6,r*.6):.0f}" cy="{q.uniform(-r*.6,r*.6):.0f}" rx="{q.uniform(4,9):.0f}" ry="{q.uniform(3,6):.0f}" fill="{MID}" opacity=".5"/>' for _ in range(6))
def sandal(): return P(WHITE, 'M-14 -56C-20 -34 -10 -20 -13 0C-16 22 -12 50 2 52C16 50 18 26 14 2C12 -18 20 -36 14 -58C8 -72 -8 -72 -14 -56Z') + W('M0 -44L-13 -10M0 -44L13 -10M-14 -8Q0 -18 14 -8M-13 26Q0 18 14 26', 4.4, DYE) + DOT('M-9 -54C-14 -34 -5 -20 -8 0C-11 22 -7 44 1 46C10 44 12 26 9 2C7 -18 14 -36 9 -56C5 -66 -5 -66 -9 -54Z', 2, 6, DYE)
def staff(h=270): return W(f'M0 0V{-h+30}C0 {-h-14} 46 {-h-14} 44 {-h+28}', 8) + W(f'M0 0V{-h+30}', 2, MID)
def two():
    """Your loins girded, your sandals on your feet, your staff in your hand; and eat it in haste."""
    b = cloth(seed=21, c='#24397f') + hem(8) + hem(334, up=-1)
    for x in (450, -150, 1050, -750, 1650):
        b += put(staff(), x - 168, 306, 1) + turn(sandal(), x - 78, 176, -10, 1.34) + turn(sandal(), x - 8, 184, 8, 1.34, -1) + put(loaf(60), x + 112, 130, 1) + put(loaf(44), x + 140, 236, 1) + put(loaf(36), x + 62, 244, 1) + turn(hyssop(150, 4), x + 236, 300, 8, 1.1)
    return b
def bread(): return cloth(y1=182, seed=31) + W('M-900 10H1800M-900 172H1800', 3) + DOT('M-900 20H1800M-900 162H1800', 4.4, 10) + ''.join(put(loaf(54), x, 91, 1) + ''.join(turn(P(WHITE, 'M0 0Q-12 -18 0 -38Q12 -18 0 0Z') + W('M0 0V-34', 1.6, DYE), x + 78, 91, a, 1) for a in (0, 60, 120, 180, 240, 300)) for x in range(-882, 1800, 156))
def three():
    """At midnight: where the blood was, the plague was not; and in every other house someone was dead."""
    b = cloth(seed=41, c=DEEP) + moon(450, 66, 30); r = random.Random(43); b += ''.join(star(r.uniform(-900, 1800), r.uniform(14, 120), r.uniform(5, 11)) for _ in range(52) if True)
    b += C(450, 66, 0, WHITE) + ''.join(put(house(150, 150, 58, 98, seed=i + 3), x, 312, 1) for i, x in enumerate((358, 542, 174, 726))) + ''.join(put(house(150, 150, 58, 98, False, False, i + 9), x, 312, 1) for i, x in enumerate((-60, 960, -244, 1144, -428, 1328, -612, 1512, -796, 1696)))
    return b + W('M-900 312H1800', 4) + DOT('M-900 324H1800', 5, 11)
def bundle():
    """A kneading bowl tied up in a cloth, the ends knotted on top."""
    return P(WHITE, 'M-58 -12C-62 -36 -40 -56 -8 -62L8 -62C42 -56 62 -36 58 -12C52 4 24 8 0 8S-52 4 -58 -12Z', 'M-3 -58C-22 -62 -44 -78 -42 -92C-34 -104 -10 -84 0 -66C8 -86 34 -106 44 -92C46 -78 22 -62 3 -58Q0 -52 -3 -58Z') + W('M-9 -55C-26 -46 -38 -34 -42 -18M9 -55C26 -46 38 -34 42 -18M-3 -50Q-10 -36 -8 -20M4 -50Q12 -38 10 -22M-34 -88Q-18 -80 -6 -66M36 -88Q20 -80 6 -66', 2.4, DYE) + DOT('M-50 -8Q0 8 50 -8', 4, 9, DYE)
def bound():
    """Their kneading bowls bound up in their clothes on their shoulders."""
    return cloth(y1=182, seed=51, c='#24397f') + W('M-900 10H1800M-900 172H1800', 3) + DOT('M-900 20H1800M-900 162H1800', 4.4, 10) + ''.join(put(bundle(), x, 146, 1.16) + flower(x + 92, 92, 24) for x in range(-840, 1800, 184))
def walker(seed=1, load=False, small=False):
    """One of the people going out, all white, the folds left blue."""
    r = random.Random(seed); s = r.choice((-1, 1)); b = P(WHITE, 'M-12 -82C-20 -66 -24 -30 -27 -4L24 -2C22 -34 18 -66 12 -82Q0 -88 -12 -82Z', 'M-12 -80C-15 -102 -8 -112 2 -111C12 -110 15 -100 13 -80Q0 -72 -12 -80Z') + W('M-6 -72L-13 -8M2 -72L1 -6M8 -72L13 -7', 2.2, DYE) + DOT('M-25 -14L23 -11', 3, 7, DYE) + W('M-13 -97Q0 -91 13 -97', 2.6, DYE)
    if not small: b += W('M28 0V-106', 4) + W('M10 -66L28 -58', 7)
    return b + (put(bundle(), -10, -104, .5) if load else '')
def sheep(): return P(WHITE, 'M-34 -14C-44 -34 -24 -46 -10 -40C0 -50 20 -48 28 -38C42 -36 42 -14 28 -12C16 -6 -20 -4 -34 -14Z', 'M28 -36C40 -46 54 -36 52 -24C44 -18 34 -22 28 -28Z') + W('M-22 -12V10M-11 -9V12M13 -9V12M23 -13V10', 4.6) + W('M-24 -26q6 -8 12 0t12 0t12 0t12 0M-18 -16q6 -8 12 0t12 0t12 0', 2, DYE)
def four():
    """And the sons of Israel went out, about six hundred thousand men on foot, besides little ones, and flocks and herds."""
    b = cloth(seed=61) + W('M-900 330H1800', 4) + ''.join(W(f'M450 330m{-q} 0a{q} {q} 0 0 1 {2*q} 0', 3) if j % 2 else DOT(f'M450 330m{-q} 0a{q} {q} 0 0 1 {2*q} 0', 5, 12) for j, q in enumerate(range(90, 1400, 34)))
    r = random.Random(63); x = -880; i = 0
    while x < 1780: s = i % 5; b += put(sheep(), x, 317, 1.12) if s == 3 else put(walker(i, s == 1, s == 4), x, 328, (1.62, 1.7, 1.5, 0, .98)[s]); x += (84, 88, 80, 96, 66)[s]; i += 1
    return b
