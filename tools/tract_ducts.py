"""The drawings of the tract design "Ducts" (tools/tracts.py, and its QR code in tools/tract_codes.py): a gray office state of ducts and pipes, tubes that
carry papers, small screens behind magnifying lenses, stamped forms and towers of files, with one patch of open sky. Our own drawings, with nothing taken
from any film."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, IRON, SLATE, STONE, PALE, PAPER, BRASS, RED, GLOW, SKY, MOSS = '#14181a', '#2c3538', '#4a5759', '#7d8b89', '#b4beb7', '#ece6d2', '#b08a45', '#a8322a', '#bfe8d0', '#7cc4ea', '#5d6d55'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=3.5, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
DEFS = (G('ss', ((0, '#3f98d8', 1), (1, '#d8f0fa', 1))) + G('co', ((0, '#262e31', 1), (1, '#5c6a6a', 1))) + G('sc', ((0, '#eafff2', 1), (1, '#8fc7ab', 1))) + G('dk', ((0, '#000', .55), (1, '#000', 0)))
        + '<radialGradient id="le" cx=".35" cy=".3" r=".9"><stop stop-color="#fff" stop-opacity=".7"/><stop offset=".3" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#14181a" stop-opacity=".25"/></radialGradient>')
def duct(d, w=56, c=STONE, rib=1):
    """A ribbed duct along a path."""
    b = L(d, INK, w + 9, 'stroke-linecap="butt"').replace('stroke-linecap="round" ', '', 1) + L(d, c, w).replace('"round" stroke-linejoin', '"butt" stroke-linejoin') + L(d, '#ffffff', w * .5, 'opacity=".16"').replace('"round" stroke-linejoin', '"butt" stroke-linejoin') + L(d, '#ffffff', w * .16, 'opacity=".3"').replace('"round" stroke-linejoin', '"butt" stroke-linejoin')
    return b + (f'<path fill="none" stroke="{INK}" stroke-width="{w+3}" stroke-dasharray="4 11" opacity=".62" d="{d}"/>' if rib else '')
def collar(x, y, a=0, w=64, c=BRASS):
    return f'<g transform="translate({x} {y}) rotate({a})">' + B(c, f'M{-w/2-6} -13H{w/2+6}V13H{-w/2-6}Z') + ''.join(C(-w / 2 + 5 + i * (w - 10) / 3, 0, 3.4, INK) for i in range(4)) + '</g>'
def gauge(r=24, a=40):
    n = ''.join(f'M{f(r*.6*math.cos(t))} {f(r*.6*math.sin(t))}L{f(r*.8*math.cos(t))} {f(r*.8*math.sin(t))}' for t in [math.radians(150 + i * 30) for i in range(9)])
    return C(0, 0, r, BRASS, f'stroke="{INK}" stroke-width="4"') + C(0, 0, r * .82, PAPER) + L(n, INK, 2.2) + L(f'M0 0L{f(r*.62*math.cos(math.radians(a-90)))} {f(r*.62*math.sin(math.radians(a-90)))}', RED, 3.5) + C(0, 0, r * .12, INK)
def ducts():
    """A wall of ducts and pipes; 340 high, repeats every 450."""
    b = R(-900, 0, 2700, 342, 'url(#co)') + L(''.join(f'M{x} 0V340' for x in range(-900, 1800, 150)) + 'M-900 114H1800M-900 228H1800', IRON, 3)
    for x in range(-900, 1801, 450):
        g = duct('M-60 60H130C200 60 200 170 268 170C336 170 330 60 400 60H520', 62) + duct('M60 -10V130C60 210 150 200 150 280V350', 58, '#8a9890') + duct('M-60 262H30C90 262 90 300 160 300H270C340 300 340 262 400 262H520', 46, MOSS) + duct('M340 -10V60C340 110 410 100 410 160V350', 50, PALE)
        g += collar(120, 60, 90, 66) + collar(60, 110, 0, 62) + collar(150, 300, 0, 62) + collar(410, 190, 0, 54) + collar(340, 30, 0, 54) + L('M235 -5V350M252 -5V350', INK, 13) + L('M235 -5V350', BRASS, 7) + L('M252 -5V350', RED, 7) + put(gauge(30, 40), 243, 118) + put(gauge(20, -60), 300, 262) + B(IRON, 'M0 118h34v34h-34Z') + L('M7 127h20M7 135h20M7 143h20', PALE, 3)
        b += put(g, x, 0)
    return b
def machine(k=0):
    """A little screen behind a big lens on a machine of keys; stands on 0,0, about 150 wide."""
    b = B(IRON, 'M-58 0L-66 -26H66L58 0Z') + ''.join(C(-50 + i * 14.5 + j * 5, -19 + j * 9, 4.6, PAPER, f'stroke="{INK}" stroke-width="2"') for j in range(2) for i in range(8 - j)) + B(BRASS, 'M-8 -26V-46H8V-26Z') + B(SLATE, 'M-34 -46H34V-104H-34Z') + R(-25, -96, 50, 42, 'url(#sc)', f'rx="8" stroke="{INK}" stroke-width="3"') + L('M-17 -84H14M-17 -76H8M-17 -68H16', '#2c5a48', 3)
    b += L('M34 -60C66 -60 66 -80 60 -92M-34 -98C-56 -112 -30 -132 -18 -118', INK, 5) + (B(PAPER, 'M-22 -104V-138H24V-104Z', 3) + L('M-14 -130H16M-14 -122H16M-14 -114H8', STONE, 2.5) if k % 2 else B(RED, 'M-6 -104V-116A6 6 0 0 1 6 -116V-104Z', 3))
    return b + C(0, -76, 46, 'url(#le)', f'stroke="{BRASS}" stroke-width="7"') + C(0, -76, 50, 'none', f'stroke="{INK}" stroke-width="2.5"')
def office():
    """Rows of the same desk going back under hanging lamps; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#co)') + P('#c9d6cc', 'M-900 0H1800L1000 90H-100Z').replace('/>', ' opacity=".10"/>') + ''.join(L(f'M{x} 0V{y}', INK, 4) + P('#e9f2d8', f'M{x-30*k:.0f} {y+20*k:.0f}L{x-90*k:.0f} {y+150*k:.0f}H{x+90*k:.0f}L{x+30*k:.0f} {y+20*k:.0f}Z').replace('/>', ' opacity=".16"/>') + B(MOSS, f'M{x-34*k:.0f} {y+20*k:.0f}L{x-12*k:.0f} {y}H{x+12*k:.0f}L{x+34*k:.0f} {y+20*k:.0f}Z', 3) for x, y, k in [(450 + i * 170, 34, .7) for i in range(-8, 9)])
    for y, k, st, fl in ((190, .42, 100, '#3a4547'), (240, .62, 142, '#465254'), (334, 1.12, 236, '#58666a')):
        b += R(-900, y - 22 * k, 2700, 342 - y + 30, fl)
        for j in range(-int(1400 / st), int(1400 / st)):
            x = 450 + (j + .5 * (k == .62)) * st; b += f'<g transform="translate({f(x)} {y}) scale({k})">' + B('#6e7a74', 'M-92 0H92V-30H-92Z') + B(PALE, 'M-98 -30H98V-40H-98Z') + L('M-60 -16H-20M20 -16H60', INK, 4) + put(machine(j), 0, -40, .92) + (B(PAPER, 'M54 -40V-86H90V-40Z', 2.5) + L('M54 -52H90M54 -62H90M54 -74H90', STONE, 2.5) if j % 3 else '') + '</g>'
    return b
def tubes():
    """Tubes along a wall, a rolled paper shooting through each; 190 high."""
    b = R(-900, 0, 2700, 192, SLATE) + ''.join(R(x, 0, 8, 192, IRON) for x in range(-900, 1800, 150)); r = random.Random(3)
    for j, y in enumerate((36, 96, 156)):
        b += R(-900, y - 23, 2700, 46, INK) + R(-900, y - 19, 2700, 38, '#9fc0bb') + R(-900, y - 19, 2700, 38, 'url(#dk)')
        for i in range(12): x = -880 + i * 228 + j * 77 + r.randint(-20, 20); b += B(PAPER, f'M{x} {y-12}H{x+74}V{y+12}H{x}Z', 3) + B((RED, BRASS, MOSS)[(i + j) % 3], f'M{x-12} {y-15}H{x+6}V{y+15}H{x-12}ZM{x+70} {y-15}H{x+88}V{y+15}H{x+70}Z', 3) + L(f'M{x-26} {y-6}h-34M{x-26} {y+6}h-20', '#ffffff', 3, 'opacity=".7"')
        b += R(-900, y - 14, 2700, 6, '#ffffff', 'opacity=".5"') + ''.join(B(BRASS, f'M{x} {y-28}h22v56h-22Z', 3) for x in range(-830 + j * 100, 1800, 300))
    return b
def form(c=PAPER, k=0, seed=1):
    """An official form, ruled and filled with scrawl, stamped; 130 by 170 from 0,0."""
    r = random.Random(seed); b = B(c, 'M0 0H130V170H0Z', 3) + R(10, 10, 34, 24, STONE) + L('M54 14H120M54 24H120M54 34H96', INK, 3.5) + L(''.join(f'M10 {46+i*22}H120' for i in range(6)) + 'M44 46V156M86 46V156', STONE, 2)
    b += L(''.join(f'M{x+3} {58+i*22}' + ''.join(f'q3 {r.randint(-9,-4)} 6 0' for _ in range(r.randint(2, 4))) for i in range(5) for x in (12, 48, 90) if r.random() < .8), '#2c4a70', 2)
    return b + (f'<g transform="translate(84 118) rotate({r.randint(-28,24)})" opacity=".85">' + C(0, 0, 31, 'none', f'stroke="{RED}" stroke-width="5"') + C(0, 0, 22, 'none', f'stroke="{RED}" stroke-width="2.5"') + L('M-34 0H34M-12 -9H12M-12 9H12', RED, 4) + '</g>' if k else '')
def forms():
    """Forms in triplicate, and the stamps that rule them; 190 high."""
    b = R(-900, 0, 2700, 192, '#5b6a52'); s = L('M0 -30V-64', INK, 17) + L('M0 -30V-64', BRASS, 9) + C(0, -74, 19, RED, f'stroke="{INK}" stroke-width="4"') + B(IRON, 'M-36 0V-24Q0 -40 36 -24V0Z') + R(-36, -4, 72, 8, RED)
    for i in range(15):
        x = -880 + i * 182; a = (i * 37) % 13 - 6; b += f'<g transform="translate({x} {10+(i*7)%9}) rotate({a} 65 85)">' + ''.join(put(form(c, k, i * 3 + j), 26 - j * 13, 16 - j * 8) for j, (c, k) in enumerate((('#e4b9b4', 0), ('#c3d6de', 0), (PAPER, 1)))) + '</g>'
        if i % 2: b += put(s, x + 170, 168, 1.05)
    return b
def files():
    """Cabinets up to the roof, papers bursting out; 340 high."""
    b = R(-900, 0, 2700, 342, IRON); r = random.Random(12)
    for i, x in enumerate(range(-900, 1800, 118)):
        c = (SLATE, MOSS, '#5f6c6e')[i % 3]
        for j in range(5):
            y = 8 + j * 68; o = r.random(); b += B(c, f'M{x+5} {y}H{x+113}V{y+62}H{x+5}Z', 3) + R(x + 36, y + 14, 46, 14, PAPER, f'stroke="{INK}" stroke-width="2.5"') + L(f'M{x+42} {y+40}H{x+76}', INK, 9) + L(f'M{x+42} {y+39}H{x+76}', BRASS, 5)
            if o < .3: b += ''.join(f'<g transform="translate({x+16+k*17} {y+6}) rotate({r.randint(-22,22)})">' + B(PAPER, 'M-9 0V-34H15V0Z', 2.5) + L('M-4 -26H10M-4 -18H10', STONE, 2) + '</g>' for k in range(5)) + B(c, f'M{x-1} {y+2}H{x+119}V{y+66}H{x-1}Z', 3.5) + R(x + 34, y + 16, 50, 16, PAPER, f'stroke="{INK}" stroke-width="2.5"') + L(f'M{x+40} {y+46}H{x+78}', INK, 10) + L(f'M{x+40} {y+45}H{x+78}', BRASS, 6)
    b += L('M396 342V0M470 342V0' + ''.join(f'M396 {y}H470' for y in range(16, 342, 36)), INK, 15) + L('M396 342V0M470 342V0' + ''.join(f'M396 {y}H470' for y in range(16, 342, 36)), '#c9a15a', 8)
    return b + ''.join(f'<g transform="translate({x} {y}) rotate({a}) scale(.3)">{form(PAPER, 1, x)}</g>' for x, y, a in ((330, 60, 24), (540, 120, -30), (300, 220, -18), (560, 250, 40), (120, 160, 14), (780, 90, -22), (-200, 200, 30), (1100, 180, -14)))
def well(h=340, top=0):
    """Gray towers seen from the street, all windows, one patch of sky between them; h high."""
    cx = 450; b = R(-900, top, 2700, h + 2, 'url(#ss)'); cl = lambda x, y, k: P('#ffffff', f'M{x} {y}q{10*k} {-22*k} {34*k} {-18*k}q{18*k} {-20*k} {40*k} {-2*k}q{26*k} {-4*k} {26*k} {20*k}Z')
    b += cl(400, top + h * .3, .9) + cl(462, top + h * .56, .7)
    for s in (-1, 1):
        for d, w, c in ((0, 1350, SLATE),):
            x0, x1 = cx + s * 60, cx + s * 170; b += P('#39464a', f'M{x0} {top}L{x1} {top+h+2}H{cx+s*1350}V{top}Z')
            for i in range(20):
                a0, a1 = 60 + i * 72, 170 + i * 118
                for j in range(9):
                    t0, t1 = (j + .2) / 9, (j + .72) / 9; p = lambda q, t: (cx + s * (a0 + q * 72 + (a1 - a0 + q * 46) * t), top + h * t); u = [p(.18, t0), p(.78, t0), p(.78, t1), p(.18, t1)]; b += P(('#1c2427', '#222b2e', '#e6dca6')[0 if (i * 7 + j * 5) % 11 else 2], 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in u) + 'Z')
            b += L(f'M{x0} {top}L{x1} {top+h}', INK, 5)
    return b
def sky():
    b = well(); g = duct('M-60 306H140C200 306 200 270 260 270H640C700 270 700 306 760 306H960', 54) + collar(330, 270, 90, 58) + collar(570, 270, 90, 58) + collar(60, 306, 90, 58) + collar(840, 306, 90, 58)
    return b + put(g, 0, 0) + put(g, 900, 0) + put(g, -900, 0)
