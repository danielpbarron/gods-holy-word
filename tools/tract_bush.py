"""The drawings of the tract design "The burning bush" (tools/tracts.py, and its QR code in tools/tract_codes.py), as windows of colored glass set in lead: the bush
burning and not consumed at Horeb (Exodus 3:1-2), the flock behind the desert, the sandals taken off on holy ground (3:5), and Moses hiding his face (3:6). Our own
drawings; in the fire there is only light."""
from tract_kit import *
LEAD = '#130d0c'; LW = 5
def shade(c, k):
    """The color c, lighter (k above 0) or darker."""
    v = [int(c[i:i+2], 16) for i in (1, 3, 5)]; return '#' + ''.join(f'{max(0, min(255, round(q + (255 - q) * k if k > 0 else q * (1 + k)))):02x}' for q in v)
def cells(x0, x1, y0, y1, size, seed=1):
    """The plane cut into pieces of glass: each piece is all that lies nearest its own point."""
    r = random.Random(seed); pts = [(x0 + (i + .5 + r.uniform(-.46, .46)) * size, y0 + (j + .5 + r.uniform(-.46, .46)) * size) for i in range(-1, int((x1 - x0) / size) + 2) for j in range(-1, int((y1 - y0) / size) + 2)]
    for px, py in pts:
        q = [(px - size * 3, py - size * 3), (px + size * 3, py - size * 3), (px + size * 3, py + size * 3), (px - size * 3, py + size * 3)]
        for u, v in sorted(pts, key=lambda p: (p[0] - px) ** 2 + (p[1] - py) ** 2)[1:16]:
            mx, my, nx, ny = (px + u) / 2, (py + v) / 2, u - px, v - py; o = []
            for (ax, ay), (bx, by) in zip(q, q[1:] + q[:1]):
                da, db = (ax - mx) * nx + (ay - my) * ny, (bx - mx) * nx + (by - my) * ny
                if da <= 0: o.append((ax, ay))
                if da * db < 0: t = da / (da - db); o.append((ax + (bx - ax) * t, ay + (by - ay) * t))
            q = o
            if not q: break
        if q and min(y for _, y in q) < y1 and max(y for _, y in q) > y0: yield px, py, q
def glass(x0, x1, y0, y1, size, color, seed=1, w=LW):
    """A wall of glass; color(x, y) gives each piece its color."""
    r = random.Random(seed + 99); return f'<g stroke="{LEAD}" stroke-width="{w}" stroke-linejoin="round">' + ''.join(f'<path fill="{shade(color(x, y), r.uniform(-.16, .2))}" d="{poly([(round(a), round(b)) for a, b in q])}"/>' for x, y, q in cells(x0, x1, y0, y1, size, seed)) + '</g>'
G = lambda c, d, w=LW: B(c, d, w, LEAD)
def blend(stops):
    """Color by a number from 0 to 1."""
    def at(t):
        t = max(0, min(1, t))
        for (a, c), (b, d) in zip(stops, stops[1:]):
            if t <= b: k = (t - a) / (b - a); p, q = [[int(z[i:i+2], 16) for i in (1, 3, 5)] for z in (c, d)]; return '#' + ''.join(f'{round(u + (v - u) * k):02x}' for u, v in zip(p, q))
        return stops[-1][1]
    return at
SKY = blend(((0, '#ffd84d'), (.2, '#f59a1c'), (.38, '#d6411f'), (.55, '#8d1c4a'), (.75, '#3a2a80'), (1, '#152c73')))
def night(cx, cy, r): return lambda x, y: SKY(math.hypot(x - cx, (y - cy) * 1.05) / r)
def fire(w=300, h=430, seed=2, rings=((1, '#b3181d'), (.84, '#e2461c'), (.67, '#f58a1b'), (.5, '#ffbf2e'), (.33, '#ffe680'), (.17, '#fffbe6')), n0=9, lw=LW):
    """A fire of glass on 0,0, w wide and h high: a ring of flames within a ring, the inmost nearly white."""
    r = random.Random(seed); b = ''
    for k, c in rings:
        n = max(3, round(n0 * k)); pts = []
        for i in range(n + 1):
            t = i / n; x = (t - .5) * w * k; top = h * k * (1 - (abs(t - .5) * 2) ** 2.1 * .72); lean = (t - .5) * 26
            if i: m = ((t - .5 / n) - .5) * w * k; low = h * k * (1 - (abs(m / (w * k)) * 2) ** 2.1 * .72) * .72; pts.append((m, -low))
            pts.append((x + lean + r.uniform(-8, 8), -top * r.uniform(.94, 1.04) - 26 * k))
        d = f'M{f(-w*k*.4)} 0C{f(-w*k*.62)} {f(-h*k*.12)} {f(-w*k*.62)} {f(-h*k*.2)} {f(pts[0][0])} {f(pts[0][1])}'
        for i in range(1, len(pts), 2): (a, y), (u, v) = pts[i], pts[i + 1]; px, py = pts[i - 1]; d += f'C{f(px+7)} {f(py+30)} {f(a-9)} {f(y-16)} {f(a)} {f(y)}C{f(a+9)} {f(y-16)} {f(u-13)} {f(v+36)} {f(u)} {f(v)}'
        b += G(c, d + f'C{f(w*k*.62)} {f(-h*k*.2)} {f(w*k*.62)} {f(-h*k*.12)} {f(w*k*.4)} 0Z', lw)
    return b
def leaf(n, c): return G(c, f'M0 0C{f(n*.3)} {f(-n*.36)} {f(n*.8)} {f(-n*.3)} {f(n)} 0C{f(n*.8)} {f(n*.3)} {f(n*.3)} {f(n*.36)} 0 0Z', 3.6)
def bush(k=1, seed=4):
    """The bush, green in the fire and not consumed; 300 high, on 0,0."""
    r = random.Random(seed); b = ''; tips = []
    def grow(x, y, a, n, w, lv):
        nonlocal b
        u, v = x + n * math.cos(a), y + n * math.sin(a); m = a + r.uniform(-.25, .25); c = (x + n * .5 * math.cos(m), y + n * .5 * math.sin(m)); d = f'M{f(x)} {f(y)}Q{f(c[0])} {f(c[1])} {f(u)} {f(v)}'
        tips.append((d, w, lv, u, v, a))
        if lv < 3: [grow(u, v, a + s * r.uniform(.28, .6), n * r.uniform(.68, .82), w * .66, lv + 1) for s in (-1, 1)]
    for a in (-2.35, -1.95, -1.57, -1.2, -.8): grow(0, 0, a, 104, 15, 0) if abs(a + 1.57) < .01 else grow(a * 4 + 6.3, 0, a, 90, 12, 1)
    b = ''.join(L(d, LEAD, w + 6) for d, w, *_ in tips) + ''.join(L(d, '#7a4a24', w) for d, w, *_ in tips)
    for d, w, lv, u, v, a in tips:
        for s in ((-1.1, -.35, .4, 1.15) if lv == 3 else (-1, 1) if lv else ()): b += turn(leaf(r.uniform(24, 33), r.choice(('#1f9a55', '#2fb768', '#128046', '#7cc243'))), u, v, math.degrees(a + s), 1)
    return put(b, 0, 0, k)
def sheep(c='#fbf3df', g=1): return put(G('#4a3a34', 'M-26 -20V2H-17V-20ZM-10 -18V4H-1V-18ZM14 -18V4H23V-18ZM30 -20V2H39V-20Z', 3) + G(c, 'M-38 -18C-52 -30 -44 -50 -28 -50C-24 -62 -4 -64 4 -56C14 -64 32 -60 34 -50C50 -48 52 -28 40 -20C30 -8 -22 -6 -38 -18Z', 4) + L('M-14 -58C-16 -40 -12 -24 -14 -12M14 -58C18 -42 14 -26 16 -10', LEAD, 3) + G('#4a3a34', 'M38 -46C46 -60 62 -58 68 -46L76 -32C74 -24 64 -24 58 -28C48 -28 40 -34 38 -46Z', 4) + G('#4a3a34', 'M44 -52L32 -60L34 -46Z', 3), 0, 0, 1, g)
def moses():
    """Moses on his knees with his face hidden in his hands; 170 high, facing right, on 0,0."""
    return G('#c9a26a', 'M-72 0C-78 -14 -66 -22 -50 -20L-28 -18V0Z', 4) + G('#2a5fb0', 'M-58 -12C-64 -46 -46 -92 -20 -116L26 -112C34 -84 38 -52 34 -28L52 -14C58 -6 54 0 44 0H-40C-54 0 -58 -4 -58 -12Z') + G('#173a86', 'M-58 -12C-64 -46 -46 -92 -20 -116L-6 -115C-24 -80 -30 -40 -22 0H-40C-54 0 -58 -4 -58 -12Z', 4) + G('#4f8fe0', 'M4 -114L26 -112C34 -84 38 -52 34 -28L52 -14C58 -6 54 0 44 0H14C22 -34 18 -80 4 -114Z', 4) \
        + G('#e9e0c8', 'M-24 -112C-32 -146 -14 -172 12 -170C34 -168 42 -152 38 -138L30 -112Q2 -100 -24 -112Z') + L('M-20 -146Q6 -158 34 -150', '#a8321c', 6) + G('#2a5fb0', 'M-12 -108C-2 -118 14 -114 22 -104L58 -110C64 -102 62 -92 54 -90L16 -82C2 -84 -10 -94 -12 -108Z', 4) + G('#c98a56', 'M28 -120C24 -138 32 -156 46 -158C58 -152 60 -134 54 -118L58 -104L42 -98C34 -102 30 -110 28 -120Z', 4) + L('M38 -154Q36 -138 40 -124M46 -156Q46 -140 48 -124', LEAD, 2.4)
def sandal(): return G('#b8763a', 'M-24 -92C-34 -60 -18 -34 -22 0C-28 36 -20 84 4 86C28 84 30 40 24 2C20 -30 34 -62 24 -96C14 -118 -14 -118 -24 -92Z') + G('#e0a860', 'M-14 -86C-22 -58 -10 -32 -12 0C-16 34 -10 70 4 72C18 70 20 38 14 2C12 -30 22 -60 14 -88C8 -102 -8 -102 -14 -86Z', 3.4) + G('#7a3f1c', 'M-26 -14C-12 -30 12 -30 28 -14L25 2C10 -10 -10 -10 -24 2Z', 4) + G('#7a3f1c', 'M-5 -80H5L7 -22H-7Z', 4) + G('#7a3f1c', 'M-25 40C-10 28 14 28 28 40L27 54C12 44 -8 44 -24 54Z', 4)
def horeb(peaks, y, c1, c2, seed=5):
    """The mountain, in long upright pieces."""
    r = random.Random(seed); b = ''
    for px, py, w in peaks:
        e = [(-1, 0), (-.62, .34), (-.3, .7), (0, 1), (.26, .78), (.58, .4), (1, 0)]; q = [(px + t * w, y - (y - py) * h) for t, h in e]; fx = [px + t * w * .74 for t, _ in e]
        for i in range(6): b += G(shade(c1 if i < 3 else c2, r.uniform(-.14, .16)), poly([q[i], q[i + 1], (fx[i + 1], y + 8), (fx[i], y + 8)] if 0 < i < 5 else [q[i], q[i + 1], (fx[i + (i == 0)], y + 8)]))
    return b
def ground(y0, y1, x0, x1, seed, size=92, hot=450):
    col = blend(((0, '#ffd667'), (.22, '#e8932b'), (.5, '#a8571f'), (1, '#5b3a2c'))); return clip(f'bg{seed}{y0}', f'M{x0} {y0}C{x0+(x1-x0)*.3:.0f} {y0-16} {x0+(x1-x0)*.7:.0f} {y0+14} {x1} {y0}V{y1}H{x0}Z', glass(x0, x1, y0 - 20, y1, size, lambda x, y: col(abs(x - hot) / 900), seed)) + L(f'M{x0} {y0}C{x0+(x1-x0)*.3:.0f} {y0-16} {x0+(x1-x0)*.7:.0f} {y0+14} {x1} {y0}', LEAD, LW + 2)
def cover(x0=-1300, x1=2300, y0=-900):
    b = glass(x0, x1, y0, 470, 112, night(456, 260, 900), 3) + horeb(((40, 250, 300), (900, 226, 330), (-520, 290, 300), (1500, 280, 330)), 470, '#4c3a94', '#2c2468') + ground(452, 700, x0, x1, 7)
    b += glow('bgl', 456, 330, 420, '#fff2b0', .5) + put(fire(470, 470, 2, n0=8), 462, 560, 1) + put(bush(.96), 462, 560, 1) + G('#8a4a1f', 'M330 560C380 536 540 536 596 560L610 584H318Z')
    b += put(moses(), 238, 616, .86) + turn(sandal(), 338, 600, 74, .3) + turn(sandal(), 340, 620, 80, .3)
    return b + ''.join(put(sheep(c), x, y, k, g) for x, y, k, g, c in ((690, 566, .9, -1, '#fbf3df'), (736, 620, 1.05, -1, '#efe0bd'), (850, 580, .95, -1, '#fbf3df'), (940, 626, 1.05, 1, '#fbf3df'), (1080, 580, .95, -1, '#efe0bd'), (1220, 622, 1.05, -1, '#fbf3df'), (60, 572, .9, 1, '#fbf3df'), (-60, 620, 1.05, 1, '#efe0bd'), (-200, 580, .95, -1, '#fbf3df'), (-340, 622, 1.05, 1, '#fbf3df')))
def one():
    """Moses was feeding the flock, and led it behind the desert, and came to the mountain of God."""
    sk = blend(((0, '#ffe9a0'), (.25, '#f7b63a'), (.5, '#e8743a'), (.8, '#5a86c8'), (1, '#2a4fa0')))
    b = glass(-900, 1800, 0, 250, 88, lambda x, y: sk(math.hypot(x - 450, (y - 230) * 1.8) / 820), 13) + horeb(((450, 40, 270), (-60, 110, 230), (960, 100, 240), (-560, 90, 250), (1440, 110, 260)), 240, '#7a4fb0', '#46328c', 6) + ground(232, 342, -900, 1800, 15, 80)
    return b + ''.join(put(sheep(c), x, y, k, g) for x, y, k, g, c in ((322, 296, .96, 1, '#fbf3df'), (446, 326, 1.12, 1, '#efe0bd'), (580, 292, .96, 1, '#fbf3df'), (170, 322, 1.1, 1, '#fbf3df'), (712, 326, 1.12, -1, '#fbf3df'), (30, 292, .96, 1, '#efe0bd'), (850, 294, .96, 1, '#efe0bd'), (-110, 324, 1.1, 1, '#fbf3df'), (990, 326, 1.12, 1, '#fbf3df'), (-260, 294, .96, -1, '#fbf3df'), (1140, 294, .96, 1, '#fbf3df'), (-420, 324, 1.1, 1, '#efe0bd'), (1290, 326, 1.12, 1, '#efe0bd'), (-600, 296, .96, 1, '#fbf3df'), (1460, 296, .96, -1, '#fbf3df')))
def two():
    """Take your sandals off your feet, for the place where you are standing is holy ground."""
    hot = blend(((0, '#fff6c8'), (.16, '#ffd84d'), (.36, '#f59a1c'), (.6, '#c9551f'), (1, '#6b2a2a'))); b = glass(-900, 1800, 0, 342, 84, lambda x, y: hot(math.hypot(x - 450, (y - 170) * 1.3) / 1000), 23)
    return b + glow('bgt', 450, 170, 330, '#fffbe0', .75) + ''.join(turn(sandal(), x - 62, y, -9, 1.36) + turn(sandal(), x + 62, y + 8, 7, 1.36, -1) for x, y in ((450, 172), (-330, 172), (1230, 172)))
def flames():
    b = glass(-900, 1800, 0, 182, 74, lambda x, y: shade('#7d1230', -.3 * y / 182), 31); r = random.Random(33)
    return b + ''.join(put(fire(r.uniform(172, 200), r.uniform(116, 150), i, ((1, '#c4201d'), (.74, '#f07a1b'), (.48, '#ffc83d'), (.24, '#fff3bd')), 5, 4), x, 192, 1) for i, x in enumerate(range(-890, 1840, 134)))
def three():
    """The bush burned with fire, and the bush was not consumed."""
    b = glass(-900, 1800, 0, 342, 90, night(450, 190, 760), 43) + ''.join(glow(f'bgh{x}', x, 180, 300, '#fff2b0', .5) for x in (450, -270, 1170))
    return b + f'<g id="bgone">{put(fire(540, 330, 5, n0=8), 450, 352, 1) + put(bush(.94, 5), 450, 346, 1)}</g><use href="#bgone" x="-720"/><use href="#bgone" x="720"/>'
def border():
    """A border of cut glass."""
    c = ('#1f4fa8', '#b3181d', '#1f9a55', '#f5a21c', '#6a2f96'); b = R(-900, 0, 2700, 182, LEAD) + ''.join(G(shade(c[(i * 2 + j) % 5], .1 * (i % 2)), f'M{x} {y}h62v26h-62Z', 4) for j, y in enumerate((4, 152)) for i, x in enumerate(range(-900, 1800, 62)))
    for i, x in enumerate(range(-838, 1800, 124)):
        k = c[i % 5]; b += G(shade(k, -.35), f'M{x-62} 34H{x+62}V148H{x-62}Z', 4) + G(k, f'M{x} 36L{x+60} 91L{x} 146L{x-60} 91Z', 4) + ''.join(G(shade(c[(i + 3) % 5], .25), f'M{x} 91Q{x+u*26} {91+v*4} {x+u*30} {91+v*27}Q{x+u*4} {91+v*24} {x} 91Z', 3) for u in (-1, 1) for v in (-1, 1)) + f'<circle cx="{x}" cy="91" r="13" fill="#ffe680" stroke="{LEAD}" stroke-width="4"/>'
    return b
def four():
    """And Moses hid his face, for he was afraid to look at God."""
    b = glass(-900, 1800, 0, 280, 86, night(690, 130, 860), 53) + ground(270, 342, -900, 1800, 55, 76, 640) + glow('bgf', 650, 160, 330, '#fff6c8', .85)
    b += put(fire(300, 300, 9), 664, 326, 1) + put(bush(.9, 6), 664, 322, 1) + put(moses(), 392, 326, 1.5) + turn(L('M-120 0H120', LEAD, 13) + L('M-120 0H120', '#b8763a', 7), 190, 322, -3, 1)
    return b + ''.join(put(sheep(c), x, y, k, g) for x, y, k, g, c in ((20, 310, 1, 1, '#fbf3df'), (-110, 330, 1.1, 1, '#efe0bd'), (-260, 306, 1, 1, '#fbf3df'), (-420, 330, 1.1, -1, '#fbf3df'), (900, 312, 1, -1, '#fbf3df'), (1030, 330, 1.1, -1, '#efe0bd'), (1180, 306, 1, -1, '#fbf3df'), (1340, 330, 1.1, 1, '#fbf3df')))
