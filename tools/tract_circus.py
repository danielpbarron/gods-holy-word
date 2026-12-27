"""The drawings of the tract design "Circus bill" (tools/tracts.py, and its QR code in tools/tract_codes.py): an old printed circus bill in red, cream and
gold, a striped big top, a ring of fire, elephants, wagons, and one light on an empty ring. Our own drawings, with nothing taken from any film."""
import math, random
from tract_creatures import P, f, put, limb
from tract_stripes import G
from tract_lanes import R, star
INK, RED, DARK, CREAM, GOLD, OCHRE, BLUE, GREY, PALE, FLAME = '#2a120c', '#b8241c', '#741410', '#f6e6c0', '#e2a72e', '#a86c1a', '#1d3f63', '#8a8478', '#bdb6a6', '#ff8a1e'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
DEFS = (G('ev', ((0, '#1d3f63', 1), (.6, '#c8654a', 1), (1, '#f2c06a', 1))) + G('sp', ((0, '#fff3c8', .85), (1, '#fff3c8', .12))) + G('dk', ((0, '#1a0a08', 1), (1, '#4a1612', 1)))
        + '<radialGradient id="fg"><stop stop-color="#ffcf5a" stop-opacity=".9"/><stop offset=".55" stop-color="#ff8a1e" stop-opacity=".35"/><stop offset="1" stop-color="#ff8a1e" stop-opacity="0"/></radialGradient>')
def flag(c=RED): return L('M0 0V-44', INK, 5) + B(c, 'M2 -44C18 -54 26 -34 46 -42C40 -34 42 -28 48 -22C28 -16 18 -32 2 -24Z', 3)
def tent(n=9, w=360, h=250):
    """A striped big top; stands on 0,0, w wide."""
    e = -h * .42; q = w / 2; top = lambda i: -q * .1 + q * .2 * i / n; bot = lambda i: -q + w * i / n; side = lambda i: -q * .9 + w * .9 * i / n; b = ''
    for i in range(n): b += P((RED, CREAM)[i % 2], f'M{f(side(i))} {f(e+8)}H{f(side(i+1))}V0H{f(side(i))}Z')
    b += P(DARK, f'M{f(side(0))} {f(e+8)}H{f(side(n))}V{f(e+30)}H{f(side(0))}Z').replace('/>', ' opacity=".35"/>') + L(f'M{f(side(0))} {f(e)}V0H{f(side(n))}V{f(e)}', INK, 5)
    for i in range(n): m = lambda u: f'Q{f((top(u)*.55+bot(u)*.45))} {f(-h*.62)} '; b += P((CREAM, RED)[i % 2], f'M{f(top(i))} {-h}{m(i)}{f(bot(i))} {f(e)}H{f(bot(i+1))}Q{f(top(i+1)*.55+bot(i+1)*.45)} {f(-h*.62)} {f(top(i+1))} {-h}Z')
    b += L(f'M{f(top(0))} {-h}Q{f(top(0)*.55+bot(0)*.45)} {f(-h*.62)} {f(bot(0))} {f(e)}M{f(top(n))} {-h}Q{f(top(n)*.55+bot(n)*.45)} {f(-h*.62)} {f(bot(n))} {f(e)}M{f(top(0))} {-h}H{f(top(n))}', INK, 5)
    k = w / n / 2; b += ''.join(B((GOLD, BLUE)[i % 2], f'M{f(-q+i*k)} {f(e)}h{f(k)}v{f(k*.4)}a{f(k/2)} {f(k*.55)} 0 0 1 {f(-k)} 0Z', 3) for i in range(2 * n))
    return b + B(DARK, f'M{f(-q*.17)} 0V{f(e*.45)}Q0 {f(e*.95)} {f(q*.17)} {f(e*.45)}V0Z', 4) + B(GOLD, f'M{f(-q*.17)} 0V{f(e*.45)}Q{f(-q*.12)} {f(e*.8)} 0 {f(e*.82)}Q{f(-q*.04)} {f(e*.3)} {f(-q*.17)} 0ZM{f(q*.17)} 0V{f(e*.45)}Q{f(q*.12)} {f(e*.8)} 0 {f(e*.82)}Q{f(q*.04)} {f(e*.3)} {f(q*.17)} 0Z', 3) + put(flag(), 0, -h + 3)
def flame(h, c=FLAME, k=1):
    return P(c, f'M0 0C{f(-h*.42)} {f(-h*.12)} {f(-h*.3)} {f(-h*.46)} {f(-h*.1*k)} {f(-h*.58)}C{f(-h*.12*k)} {f(-h*.4)} {f(h*.02*k)} {f(-h*.36)} {f(h*.03*k)} {f(-h)}C{f(h*.3*k)} {f(-h*.7)} {f(h*.42)} {f(-h*.2)} 0 0Z')
def hoop(r=110, n=26, seed=3):
    """A ring of fire on its stand; the ring's middle at 0,0."""
    q = random.Random(seed); b = C(0, 0, r * 1.75, 'url(#fg)') + L(f'M{f(-r*.5)} {f(r*1.5)}L0 {f(r)}L{f(r*.5)} {f(r*1.5)}', INK, 12) + L(f'M{f(-r*.5)} {f(r*1.5)}L0 {f(r)}L{f(r*.5)} {f(r*1.5)}', GOLD, 6)
    for c, z in ((RED, 1), (FLAME, .74), ('#ffe08a', .42)):
        q = random.Random(seed)
        for i in range(n): a = 360 * i / n; h = r * q.uniform(.36, .62) * z; t = math.radians(a); b += f'<g transform="translate({f(r*math.sin(t))} {f(-r*math.cos(t))}) rotate({f(a*.72 if a<180 else (a-360)*.72)})">{flame(h, c, 1 if i%2 else -1)}</g>'
    return b + C(0, 0, r, 'none', f'stroke="{INK}" stroke-width="9"') + C(0, 0, r, 'none', f'stroke="{GOLD}" stroke-width="4"')
def elephant():
    """An elephant walking left, under a cloth; feet at y 0, about 230 wide."""
    leg = lambda x, c, d=0: B(c, f'M{x-17} -74L{x-15+d} 0H{x+17+d}L{x+19} -74Z') + L(f'M{x-9+d} -3q3 -6 6 0M{x+d} -3q3 -6 6 0M{x+8+d} -3q3 -6 6 0', INK, 2.5)
    b = leg(-22, '#6e695f', -8) + leg(84, '#6e695f', 9) + L('M108 -120C124 -104 116 -76 124 -58', INK, 8) + L('M108 -120C124 -104 116 -76 124 -58', GREY, 4) + leg(-48, GREY, 8) + leg(56, GREY, -6)
    b += B(GREY, 'M-70 -66C-72 -120 -48 -168 18 -168C84 -168 112 -140 110 -92C110 -72 104 -62 92 -58C40 -44 -30 -44 -70 -66Z') + B(RED, 'M-16 -166C10 -170 40 -170 66 -160L72 -78C44 -68 8 -68 -16 -76Z') + L('M-10 -84C14 -76 42 -76 66 -87', GOLD, 7) + put(star(22, 10, GOLD, CREAM, 0), 28, -122)
    b += B(GREY, 'M-62 -96C-64 -80 -78 -70 -92 -74C-100 -62 -104 -34 -98 -14C-94 0 -112 6 -118 -4C-122 -10 -116 -18 -110 -14C-124 -40 -124 -76 -118 -104C-120 -142 -100 -168 -72 -166C-42 -164 -34 -130 -44 -108Z') + B(PALE, 'M-72 -152C-40 -166 -16 -142 -22 -108C-26 -86 -46 -80 -56 -92C-68 -108 -76 -128 -72 -152Z')
    return b + B(CREAM, 'M-92 -76C-104 -66 -122 -66 -130 -78C-116 -78 -106 -84 -100 -92Z', 3) + C(-94, -122, 4.5, INK) + L('M-102 -132q8 -5 15 -1', INK, 3) + B(GOLD, 'M-114 -138C-104 -170 -72 -178 -58 -160L-72 -148Q-92 -150 -106 -128Z', 3)
def wagon(c=RED, k=0):
    """A show wagon with bars and gilt; wheels at y 0, 190 wide."""
    w = lambda x, r: L(''.join(f'M{x} {-r}L{f(x+r*.86*math.cos(a))} {f(-r+r*.86*math.sin(a))}' for a in [i * math.pi / 5 for i in range(10)]), INK, 8) + L(''.join(f'M{x} {-r}L{f(x+r*.86*math.cos(a))} {f(-r+r*.86*math.sin(a))}' for a in [i * math.pi / 5 for i in range(10)]), GOLD, 4) + C(x, -r, r - 4, 'none', f'stroke="{INK}" stroke-width="11"') + C(x, -r, r - 4, 'none', f'stroke="{GOLD}" stroke-width="5"') + C(x, -r, 6, RED, f'stroke="{INK}" stroke-width="3"')
    b = B(c, 'M-95 -40H95V-54H-95Z') + B(CREAM if k else '#3a1a12', 'M-86 -54V-130H86V-54Z') + (L(''.join(f'M{x} -54V-130' for x in range(-74, 80, 15)), GOLD, 5) if not k else put(star(34, 14, RED, GOLD, 0), 0, -92) + L('M-72 -68q14 -24 0 -48M72 -68q-14 -24 0 -48', RED, 6)) + B(c, 'M-98 -130H98V-144H-98Z')
    return b + B(GOLD, 'M-98 -144C-90 -164 -60 -166 -48 -152C-36 -178 -14 -180 0 -168C14 -180 36 -178 48 -152C60 -166 90 -164 98 -144Z') + w(-58, 27) + w(56, 30)
def bigtop():
    """The big top at evening, smaller tents and bunting; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#ev)') + ''.join(P(CREAM, f'M450 300L{f(450+1500*math.cos(a))} {f(300+1500*math.sin(a))}L{f(450+1500*math.cos(a+.09))} {f(300+1500*math.sin(a+.09))}Z').replace('/>', ' opacity=".14"/>') for a in [-math.pi + i * .18 for i in range(18)]) + P('#5a3418', 'M-900 342V292Q-300 270 450 290T1800 286V342Z')
    b += ''.join(put(tent(5, w, h), x, y) for x, y, w, h in ((214, 306, 150, 150), (690, 306, 150, 158), (50, 312, 170, 180), (860, 312, 170, 176), (1330, 306, 160, 156), (-430, 306, 160, 160))) + put(tent(9, 330, 246), 450, 318) + put(tent(9, 330, 236), 1090, 320) + put(tent(9, 330, 240), -190, 320) + put(tent(9, 330, 236), 1600, 320) + put(tent(9, 330, 236), -690, 320)
    return b
def pennants(y=0, x0=-900, x1=1800, s=60):
    b = ''
    for i, x in enumerate(range(x0, x1, s * 6)): b += L(f'M{x} {y}Q{x+s*3} {y+54} {x+s*6} {y}', INK, 5) + ''.join((lambda t: B((RED, GOLD, BLUE, CREAM)[(i * 6 + j) % 4], f'M{f(x+s*6*t)} {f(y+108*t*(1-t))}l{s*.62:.0f} {f(108*(1-2*t)*s*.62/(s*6))}l{-s*.31:.0f} {s*.8:.0f}Z', 3))((j + .2) / 6) for j in range(6))
    return b
def fire():
    """Rings of fire in a dark tent; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#dk)') + P(DARK, ''.join(f'M{x} 0h50v342h-50Z' for x in range(-900, 1800, 100))).replace('/>', ' opacity=".5"/>') + R(-900, 296, 2700, 46, '#c89a5a') + L(''.join(f'M{x} {310+(x*7)%24}h26' for x in range(-890, 1790, 58)), OCHRE, 4) + pennants(-14)
    return b + ''.join(put(hoop(r, n, s), x, y) for x, y, r, n, s in ((450, 164, 96, 26, 3), (90, 196, 74, 22, 5), (810, 196, 74, 22, 7), (-250, 180, 86, 24, 9), (1150, 180, 86, 24, 11), (-600, 196, 74, 22, 13), (1500, 196, 74, 22, 15)))
def parade():
    """Elephants, each holding on behind the last; 190 high."""
    return R(-900, 0, 2700, 192, GOLD) + ''.join(P('#f0c25a', f'M{x} 0h40l30 192h-100Z') for x in range(-900, 1800, 140)) + R(-900, 164, 2700, 30, OCHRE) + L('M-900 164H1800', INK, 4) + ''.join(put(elephant(), x, 180, .9) for x in range(-820, 1900, 240))
def wagons():
    """A line of wagons; 190 high."""
    return R(-900, 0, 2700, 192, BLUE) + ''.join(put(star(9, 10, CREAM, CREAM, 0), x, 14 + (x * 7) % 34) for x in range(-880, 1800, 74)) + R(-900, 164, 2700, 30, OCHRE) + L('M-900 164H1800', INK, 4) + ''.join(put(wagon(c, k), x, 180, .9) for x, c, k in [(-800 + i * 214, (RED, BLUE, OCHRE)[i % 3], i % 2) for i in range(13)])
def seats():
    """The benches full of lamps and hats, and the ropes over them; 340 high."""
    b = R(-900, 0, 2700, 342, DARK) + ''.join(P((RED, '#e9d6a6')[i % 2], f'M{450+(i-.5)*8} -30L{450+(i-.5)*150} 180H{450+(i+.5)*150}L{450+(i+.5)*8} -30Z') for i in range(-9, 10)) + pennants(150, s=50)
    q = random.Random(2)
    for j in range(5): y = 212 + j * 30; k = .8 + j * .12; b += R(-900, y, 2700, 40, ('#5a2a18', '#6e3620')[j % 2]) + ''.join(put(P(INK, 'M-13 0C-15 -12 -8 -17 0 -17S15 -12 13 0Z') + (P(INK, 'M-14 -15H14V-19H8V-34H-8V-19H-14Z') if q.random() < .5 else P(INK, 'M-17 -14Q0 -22 17 -14Q12 -28 0 -28T-17 -14Z')), x + q.randint(-4, 4) + (j % 2) * 17, y + 6, k) for x in range(-890, 1800, 36))
    return b
def ring():
    """One light on an empty ring; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#dk)') + P('url(#sp)', 'M430 -10H470L640 286H260Z') + ''.join(P('#f6e6c0', f'M{x-8} -10H{x+8}L{x+70} 290H{x-70}Z').replace('/>', ' opacity=".07"/>') for x in range(-810, 1800, 180) if x != 450)
    b += '<ellipse cx="450" cy="286" rx="330" ry="50" fill="#8a5a2e"/><ellipse cx="450" cy="286" rx="190" ry="27" fill="#fff0c0"/>' + ''.join(P((RED, CREAM)[i % 2], f'M{f(450+330*math.cos(a))} {f(286+50*math.sin(a))}L{f(450+330*math.cos(a+w))} {f(286+50*math.sin(a+w))}v22L{f(450+330*math.cos(a))} {f(308+50*math.sin(a))}Z') for i in range(22) for w in (math.pi / 22,) for a in (i * w,))
    return b + B(RED, 'M418 292L426 250H474L482 292Q450 304 418 292Z') + '<ellipse cx="450" cy="250" rx="25" ry="7" fill="#e2a72e" stroke="#2a120c" stroke-width="4"/>' + L('M424 272Q450 282 477 272', GOLD, 5)
def scroll(w, c=GOLD):
    """A flourish of old type, w wide, centred on 0,0."""
    h = w / 2; s = lambda k: f'M0 0H{f(k*h*.45)}C{f(k*h*.6)} 0 {f(k*h*.62)} -14 {f(k*h*.74)} -14C{f(k*h*.9)} -14 {f(k*h*.9)} 10 {f(k*h*.76)} 8C{f(k*h*.68)} 7 {f(k*h*.7)} -4 {f(k*h*.77)} -2M{f(k*h*.86)} 0H{f(k*h)}'
    return L(s(1) + s(-1), c, 4) + P(c, 'M0 -9L12 0L0 9L-12 0Z')
