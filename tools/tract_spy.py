"""The things in the tract design "Secret file" (tools/tracts.py, and its QR code in tools/tract_codes.py): our own drawings, as SVG.
No agency's name or seal, and no added words. The file is about what the tract says, so no picture of a man lies in it."""
import itertools, math, random
from tract_creatures import P, f, limb, put
INK, STEEL, RED = '#15181d', '#aeb6bf', '#c01f1f'
R = lambda x, y, w, h, c, r=0, x_='': f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{r}" fill="{c}" {x_}/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'


def glass(): return '<g transform="rotate(-42)">' + R(-11, 66, 22, 26, '#7d8790') + R(-14, 86, 28, 112, '#1b1410', 13) + R(-8, 94, 6, 92, '#4a382a', 3) + '</g>' + C(0, 0, 66, '#dff2f7', 'opacity=".42"') + L('M-40 -22A46 46 0 0 1 -8 -46', '#fff', 8, 'opacity=".85"') + C(0, 0, 68, 'none', 'stroke="#2b3036" stroke-width="13"') + C(0, 0, 69, 'none', 'stroke="#9aa4ad" stroke-width="4"')
def camera(): return R(-36, -76, 72, 30, '#2c3138', 6) + R(-92, -56, 184, 112, '#23272d', 12) + R(-92, -30, 184, 52, '#3a2a20') + R(-92, -56, 184, 26, '#9aa3ac', 10) + R(-78, -68, 30, 14, '#c9d0d6', 4) + R(44, -48, 34, 13, '#dff2f7', 3) + C(0, 4, 50, '#11141a') + C(0, 4, 43, '#454d57') + C(0, 4, 33, '#0c1016') + C(0, 4, 22, '#1d3b52') + C(-9, -6, 7, '#cfeaf5') + R(-19, -70, 38, 17, '#7fb2c4', 3)
def case(): return L('M-34 -78V-94Q-34 -106 -22 -106H22Q34 -106 34 -94V-78', '#2a1810', 12) + R(-120, -80, 240, 156, '#5a3420', 14) + R(-120, -80, 240, 62, '#6d4228', 14) + R(-120, -26, 240, 8, '#3a2014') + ''.join(R(x, -44, 30, 34, '#d9b45a', 4) + R(x + 11, -30, 8, 13, '#4a3410', 2) for x in (-84, 54)) + ''.join(P('#3a2014', f'M{x} {y}h{26*a}q0 {26*b} {-26*a} {26*b}Z') for x, y, a, b in ((-120, -80, 1, 1), (120, -80, -1, 1), (-120, 76, 1, -1), (120, 76, -1, -1)))
def key(c='#d9b45a'): return C(0, 0, 26, 'none', f'stroke="{c}" stroke-width="12"') + R(28, -6, 104, 12, c, 3) + P(c, 'M96 4h12v22h-12zM116 4h14v30h-14z')
def clip(c='#8f99a3'): return L('M0 26V-34a13 13 0 0 1 26 0V44a20 20 0 0 1 -40 0V-22', c, 5.5) + L('M-1 26V-34a13 13 0 0 1 26 0V44', '#dde3e8', 1.5)
def pin(c=RED): return '<ellipse cx="7" cy="8" rx="11" ry="6" fill="#000" opacity=".28"/>' + C(0, 0, 12, '#8f1414') + C(-1, -2, 10.5, c) + C(-4, -6, 3.2, '#ff9d92')
def agent(coat='#0b0f14', rim='#e9c36a'):
    """A man in a hat and a long coat, his face in the dark."""
    return ('<g>' + P(coat, 'M-30 0V-78H-4V0H-36Q-36 -8 -28 -9ZM30 0V-78H4V0H36Q36 -8 28 -9Z') + P(coat, 'M-20 -226C-50 -216 -60 -196 -62 -160L-64 -98Q-58 -90 -50 -94L-46 -150L-46 -46Q0 -34 46 -46L46 -150L50 -94Q58 -90 64 -98L62 -160C60 -196 50 -216 20 -226Z') + P(coat, 'M-26 -214L-16 -246L0 -232L16 -246L26 -214L0 -198ZM-16 -222H16V-196H-16Z') + P(coat, limb([(0, -262, 15), (0, -242, 13)]))
            + P(coat, 'M-44 -266Q0 -252 44 -266Q40 -278 24 -278Q24 -304 12 -304Q0 -298 -12 -304Q-24 -304 -24 -278Q-40 -278 -44 -266Z') + P('#000', 'M-25 -277Q0 -270 25 -277V-284Q0 -278 -25 -284Z')
            + L('M44 -266Q40 -278 24 -278Q24 -304 12 -304M22 -225C50 -214 60 -196 62 -160L64 -98M16 -246L26 -214L0 -198V-46M46 -150V-46', rim, 2.4, 'opacity=".9"') + R(-46, -138, 92, 11, '#000') + R(-9, -141, 18, 17, 'none', 2, f'stroke="{rim}" stroke-width="2"') + '</g>')
def lamp(h=300, lean=1): return P('#0b0f14', f'M-7 0L-4 {-h}H4L7 0Z') + P('#0b0f14', f'M-16 0h32v-14h-32z') + L(f'M0 {-h}Q0 {-h-26} {34*lean} {-h-26}', '#0b0f14', 7) + P('#0b0f14', f'M{34*lean-24} {-h-12}L{34*lean-9} {-h-36}H{34*lean+9}L{34*lean+24} {-h-12}Z') + f'<ellipse cx="{34*lean}" cy="{-h-10}" rx="19" ry="6" fill="#fff0b8"/>'
def city(seed, y, c, lit, x0=-900, x1=1800, lo=60, hi=190, low=360, share=.3):
    r = random.Random(seed); o = ''; w_ = ''; x = x0
    while x < x1:
        w = r.randint(46, 92); h = r.randint(lo, hi); o += f'M{x} {low}V{y-h}h{w}V{low}Z'
        if r.random() < .35: o += f'M{x+w//2-2} {y-h}v{-r.randint(14,34)}h4v40Z'
        for a in range(x + 9, x + w - 12, 15):
            for b in range(y - h + 13, y - 8, 21):
                if r.random() < share: w_ += f'M{a} {b}h7v10h-7z'
        x += w + r.choice((0, 0, 6))
    return P(c, o) + P(lit, w_)
def vault():
    b = ''.join(f'<g transform="rotate({i*30})">{R(-13, -176, 26, 34, "#8b959f", 4)}{C(0, -118, 7, "#4c565f")}</g>' for i in range(12))
    return C(0, 0, 186, '#1c232a') + b + C(0, 0, 154, '#5d6872') + C(0, 0, 142, '#75818c') + C(0, 0, 100, '#5d6872') + C(0, 0, 92, '#89949e') + ''.join(f'<g transform="rotate({i*22.5})">{C(0, -118, 6, "#c6ced5")}</g>' for i in range(16)) + ''.join(f'<g transform="rotate({i*72})">{R(-6, -66, 12, 66, "#2b333b", 5)}{C(0, -68, 11, "#c01f1f")}</g>' for i in range(5)) + C(0, 0, 50, 'none', 'stroke="#2b333b" stroke-width="9"') + C(0, 0, 19, '#2b333b') + C(0, 0, 9, '#c6ced5')
def recorder():
    reel = lambda x: C(x, -82, 66, '#c9cfd4') + C(x, -82, 54, '#3a2418') + ''.join(f'<g transform="translate({x} -82) rotate({i*120+20})">{P("#e9edf0", "M-15 -20L-20 -58Q0 -66 20 -58L15 -20Z")}</g>' for i in range(3)) + C(x, -82, 21, '#e9edf0') + C(x, -82, 7, '#20262c')
    return R(-190, -164, 380, 250, '#20262c', 12) + R(-178, -152, 356, 164, '#39434c', 8) + reel(-88) + reel(88) + L('M-140 -48Q-120 6 -60 14H60Q120 6 140 -48', '#3a2418', 5) + R(-34, 0, 68, 26, '#c9cfd4', 4) + R(-170, 30, 120, 44, '#f1e3b4', 5) + L('M-158 62Q-110 34 -62 62', '#20262c', 2.5) + L('M-110 70L-84 44', RED, 3) + ''.join(R(-24 + i * 32, 42, 24, 22, c, 4) for i, c in enumerate(('#e9edf0', '#e9edf0', RED))) + ''.join(C(112 + i * 42, 53, 15, '#c9cfd4') + L(f'M{112+i*42} 53v-11', '#20262c', 3) for i in range(2))
def phones(): return L('M-62 20V-10A62 62 0 0 1 62 -10V20', '#20262c', 13) + ''.join(R(x, 0, 34, 66, '#20262c', 14) + R(x + (22 if x < 0 else -4), 4, 16, 58, '#7a4a30', 8) for x in (-84, 50))
def beams(seed, n, y0, y1, x0=-900, x1=1800):
    r = random.Random(seed); o = ''
    for i in range(n):
        x = x0 + (x1 - x0) * i / n; d = f'M{x:.0f} {y0}L{x+r.uniform(-260,260):.0f} {y1}'; o += L(d, '#ff2a2a', 9, 'opacity=".22"') + L(d, '#ff5a50', 2.6)
    return o
def light(x, y, a, spread, length, c='#fff3c0', o=.2):
    p = [(x + length * math.cos(a + s * spread), y + length * math.sin(a + s * spread)) for s in (-1, 1)]; return f'<path fill="{c}" opacity="{o}" d="M{x} {y}L{f(p[0][0])} {f(p[0][1])}L{f(p[1][0])} {f(p[1][1])}Z"/>'
def photo(kind, tilt=0):
    """A photograph with a white edge: a door, a street, a pair of footprints, a bridge."""
    if kind == 'door': a = R(-50, -56, 100, 96, '#6b7680') + R(-24, -36, 48, 76, '#1d232a') + C(14, 4, 3, '#d9d9d9') + L('M-50 -20H-24M24 -20H50M-50 14H-24M24 14H50', '#59636d', 2)
    elif kind == 'street': a = R(-50, -56, 100, 96, '#c8cdd2') + P('#4a535c', 'M-50 -56H-14L-8 10V40H-50ZM50 -56H18L10 10V40H50Z') + P('#8b949c', 'M-8 10H10L36 40H-34Z') + P('#fff', 'M0 14h2l3 8h-7zM-2 26h6l4 12h-13z')
    elif kind == 'steps': a = R(-50, -56, 100, 96, '#9aa2a9') + ''.join(f'<g transform="translate({x} {y}) rotate(14)"><ellipse cx="0" cy="-9" rx="8" ry="13" fill="#2b3138"/><ellipse cx="0" cy="13" rx="6" ry="7" fill="#2b3138"/></g>' for x, y in ((-22, 14), (4, -6), (22, -30)))
    else: a = R(-50, -56, 100, 96, '#b9c0c7') + R(-50, 14, 100, 26, '#68737d') + L('M-50 6H50', '#20262c', 5) + L('M-24 6V-40M24 6V-40M-50 -4Q-36 -8 -24 -40Q0 4 24 -40Q36 -8 50 -4', '#20262c', 3)
    return f'<g transform="rotate({tilt})">' + R(-55, -58, 116, 126, '#000', 0, 'opacity=".25"') + R(-60, -66, 120, 128, '#f4f1e8') + a + '</g>'
string = lambda pts, w=3.5: L('M' + 'L'.join(f'{x+3} {y+5}' for x, y in pts), '#000', w, 'opacity=".25"') + L('M' + 'L'.join(f'{x} {y}' for x, y in pts), RED, w)
