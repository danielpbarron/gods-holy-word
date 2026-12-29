"""The drawings of the tract design "The empty tomb" (tools/tracts.py, and its QR code in tools/tract_codes.py), in soft chalks at dawn: the great stone rolled away
from the door, with only light on it, because the appearance of the Lord's messenger was like lightning, and the keepers as dead ones (Matthew 28:2-4); the two
women coming in the dawning (28:1) with spices (Mark 16:1); the linen cloths lying, and the handkerchief separately wrapped (John 20:5-7); and the women running with
fear and great joy (Matthew 28:8). Neither the Lord nor the messenger is drawn. Our own drawings."""
from tract_kit import *
import itertools
_n = itertools.count()
mix = lambda a, b, t: '#' + ''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in (1, 3, 5))
DAWN = ('#4b4f8f', '#6b68a8', '#8f7fbb', '#b993c0', '#dca3b8', '#f3b8a8', '#fbcf9f', '#fde4ae', '#fff3cf')
ROCK, SAGE, EARTH = ('#8d7391', '#a5859a', '#bd9a9f', '#cfae9f', '#76608a', '#dcc0a8'), ('#7d9674', '#93aa7e', '#aebd8b', '#667f6c', '#c5c98f'), ('#d9b795', '#e6c9a5', '#caa48f', '#f1dcb9', '#b89291')
def chalk(x0, x1, y0, y1, color, n, ln=60, w=16, ang=-14, seed=1, o=.5, layers=2, wob=10):
    """Broad strokes of chalk; color says which color belongs at a place."""
    r = random.Random(seed); out = ''
    for _ in range(layers):
        d = {}
        for _ in range(n // layers): x, y = r.uniform(x0 - ln, x1), r.uniform(y0, y1); a = math.radians(ang + r.uniform(-wob, wob)); k = ln * r.uniform(.5, 1.3); c = color(x + k / 2, y, r); d[c] = d.get(c, '') + f'M{x:.0f} {y:.0f}l{k*math.cos(a):.0f} {k*math.sin(a):.0f}'
        out += ''.join(L(v, c, w, f'opacity="{o}"') for c, v in d.items()); w *= .62; ln *= .8
    return out
pick = lambda cs: (lambda x, y, r: r.choice(cs))
def fade(cs, y0, y1, j=.09): return lambda x, y, r: cs[max(0, min(len(cs) - 1, int((max(0, min(.999, (y - y0) / (y1 - y0) + r.uniform(-j, j)))) * len(cs))))]
def sky(x0=-900, x1=1800, y0=0, y1=342, n=520, cs=DAWN, seed=1, ln=110, w=26):
    i = f'tk{next(_n)}'; return lin(i, tuple((k / (len(cs) - 1), c) for k, c in enumerate(cs)), 0, y0, 0, y1) + R(x0, y0, x1 - x0, y1 - y0, f'url(#{i})') + chalk(x0, x1, y0, y1, fade(cs, y0, y1), n, ln, w, -7, seed, .42)
def mass(d, base, cs, bx, n, ln=46, w=14, ang=62, seed=1, o=.5, wob=16, light=None):
    """A shape rubbed in with chalk."""
    i = f'tm{next(_n)}'; q = pick(cs) if not light else (lambda x, y, r: light(x, y, r) or r.choice(cs))
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath>' + P(base, d) + f'<g clip-path="url(#{i})">{chalk(*bx, q, n, ln, w, ang, seed, o, 2, wob)}</g>'
def grass(x0, x1, y0, y1, n, seed=1, cs=SAGE, h=16): r = random.Random(seed); d = {}; [d.__setitem__(c, d.get(c, '') + f'M{r.uniform(x0,x1):.0f} {r.uniform(y0,y1):.0f}l{r.uniform(-4,4):.0f} {-r.uniform(.6,1.3)*h:.0f}') for c in (r.choice(cs) for _ in range(n))]; return ''.join(L(v, c, 4, 'opacity=".75"') for c, v in d.items())
def blooms(x0, x1, y0, y1, n, seed=1, k=1): r = random.Random(seed); return ''.join(C(x, y, 5 * k * s, c, x_='opacity=".85"') + C(x + 1, y - 1, 1.8 * k * s, '#5b3a5c') for x, y, s, c in ((r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.7, 1.3), r.choice(('#d9566a', '#f3a0a8', '#fff3e6', '#a97fc9', '#d9566a'))) for _ in range(n)))
def tree(h=150, seed=1, cs=('#7d9674', '#93aa7e', '#667f6c', '#aebd8b', '#57705f')):
    """An olive tree in the garden."""
    r = random.Random(seed); b = P('#8a6f7a', limb([(0, 0, 11), (-6, -h * .28, 7), (8, -h * .56, 5)]), limb([(-4, -h * .25, 5), (-26, -h * .52, 3)])) + L(f'M-3 -4C-9 {-h*.2:.0f} 0 {-h*.36:.0f} 5 {-h*.5:.0f}', '#c3a3a0', 3, 'opacity=".8"'); d = {}
    for _ in range(170): a, q = r.uniform(0, math.tau), r.random() ** .5; x, y = q * math.cos(a) * h * .52, -h * .7 + q * math.sin(a) * h * .32; c = r.choice(cs[:2] + cs[3:4] if y < -h * .74 else cs[2:]) if r.random() < .8 else r.choice(cs); d[c] = d.get(c, '') + f'M{x:.0f} {y:.0f}l{r.uniform(6,15):.0f} {r.uniform(-8,4):.0f}'
    return b + ''.join(L(v, c, 9, 'opacity=".8"') for c, v in d.items())
def stone(r=112, seed=1, lit=1):
    """The great stone; its middle at 0,0."""
    q = random.Random(seed); b = C(7, 9, r, '#5f4d78', x_='opacity=".55"') + C(0, 0, r, '#b397a8') ; d = {}
    for _ in range(int(r * 1.7)): a, k = q.uniform(0, math.tau), r * q.uniform(.12, .92); s = q.uniform(.2, .5); t = math.sin(a - .7); c = ('#fbe3c4' if t < -.72 else '#e6c6b4' if t < -.25 else '#c3a5ae' if t < .35 else '#8f7698') if lit else '#9f86a3'; d[c] = d.get(c, '') + f'M{f(k*math.cos(a))} {f(k*math.sin(a))}A{f(k)} {f(k)} 0 0 1 {f(k*math.cos(a+s))} {f(k*math.sin(a+s))}'
    return b + ''.join(L(v, c, r * .1, 'opacity=".55"') for c, v in d.items()) + L(f'M{f(-r*.7)} {f(-r*.68)}A{r*.98:.0f} {r*.98:.0f} 0 0 1 {f(r*.55)} {f(-r*.8)}', '#fff3cf', 7, 'opacity=".8"')
def light(x, y, k=1):
    """The messenger is only light."""
    i, g = f'tl{next(_n)}', f'th{next(_n)}'; r = random.Random(5); d = ''.join(f'M{f(x+u*70*k)} {f(y+v*70*k)}L{f(x+u*q*k)} {f(y+v*q*k)}' for u, v, q in ((math.cos(a), math.sin(a), r.uniform(150, 330)) for a in (j * math.tau / 44 + r.uniform(-.05, .05) for j in range(44))))
    return glow(i, x, y, f'{330*k:.0f}', '#fff6d8', .95) + L(d, '#fffbea', 7 * k, 'opacity=".5"') + f'<radialGradient id="{g}"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff8dc" stop-opacity="0"/></radialGradient><ellipse cx="{x}" cy="{y}" rx="{f(66*k)}" ry="{f(118*k)}" fill="url(#{g})"/>'
def keeper(c='#a8506a', c2='#c97a86'):
    """One of the keepers, as a dead one; 170 long, on 0,0."""
    b = P('#8b8fae', limb([(-10, -12, 9), (-46, -14, 7), (-78, -8, 5)]), limb([(-8, -8, 9), (-40, -34, 7), (-58, -4, 5)])) + P('#6d4a52', 'M-84 -16L-72 -14L-72 0H-88Z', 'M-66 -8L-50 -8L-50 2H-72Z') + P(c, 'M-18 -26C0 -36 34 -36 50 -28C58 -22 58 -4 50 2H-14C-24 -2 -26 -18 -18 -26Z')
    b += L('M-10 -24C0 -14 -4 -6 -8 0M8 -30C18 -18 14 -8 10 0M28 -32C38 -20 34 -8 30 0', c2, 6, 'opacity=".8"') + P('#c79a86', limb([(40, -14, 7), (20, 4, 6), (30, 18, 4.5)])) + C(66, -16, 11, '#c79a86') + P('#7f86ad', 'M56 -10C52 -30 74 -36 82 -22C88 -12 82 0 72 2Z') + L('M62 -30C78 -44 98 -30 92 -8', c, 8) + L('M60 -20Q72 -26 80 -14', '#c9cde6', 3.4, 'opacity=".9"')
    return b
def shield(k=1): return turn(f'<ellipse cx="0" cy="0" rx="30" ry="44" fill="#a8506a"/>' + L('M-20 -28C-30 -8 -28 16 -16 32', '#d98a94', 7, 'opacity=".7"') + C(0, 0, 10, '#e6c37a') + f'<ellipse cx="0" cy="0" rx="28" ry="42" fill="none" stroke="#e6c37a" stroke-width="4"/>', 0, 0, 0, k)
def rockface(x0, x1, top, low, seed=1, hot=(575, 300)):
    r = random.Random(seed); d = f'M{x0} {low}V{top(x0):.0f}'; x = x0
    while x < x1: x += r.uniform(34, 80); d += f'L{x:.0f} {top(x)+r.uniform(-12,12):.0f}'
    lit = lambda x, y, r: None if not hot or math.hypot(x - hot[0], y - hot[1]) > r.uniform(120, 330) else r.choice(('#f1d3b4', '#fbe6c4', '#e6bfa6'))
    return mass(d + f'V{low}Z', '#a5859a', ROCK, (x0, x1, top(450) - 40, low), int((x1 - x0) * (low - top(450)) / 760), 58, 17, 66, seed, .5, 20, lit)
def door(x, y, w, h, linen=True):
    d = f'M{x-w} {y}V{y-h+w}A{w} {w} 0 0 1 {x+w} {y-h+w}V{y}Z'; o = f'M{x-w-17} {y}V{y-h+w}A{w+17} {w+17} 0 0 1 {x+w+17} {y-h+w}V{y}Z'
    s = mass(o, '#d8b6a6', ('#ecd0b8', '#cba59f', '#f6e0c2'), (x - w - 20, x + w + 20, y - h - 24, y), 70, 30, 12, 80, 7, .6) + mass(d, '#40345f', ('#4b3d6e', '#352a52', '#5b4a7f'), (x - w, x + w, y - h, y), 60, 50, 16, 70, 8, .5)
    return s + (clip(f'td{next(_n)}', d, P('#8d7391', f'M{x-w} {y}V{y-44}H{x+w}V{y}Z') + cloths(x, y - 52, w / 122)) if linen else '')
def cloths(x, y, k=1):
    """The linen cloths lying, loose and empty; 230 long, on 0,0."""
    b = f'<ellipse cx="4" cy="12" rx="124" ry="7" fill="#6b5890" opacity=".45"/>'
    for d, c, w in (('M-84 4C-92 14 -84 26 -96 40', '#efe4ec', 13), ('M-108 5C-78 -12 -46 9 -12 -3S58 -9 106 5', '#dccbdc', 15), ('M-62 -7C-34 -21 4 -9 34 -15S74 -9 90 -1', '#e6d8e4', 14), ('M-100 9C-60 -3 -24 13 18 3S76 11 112 8', '#f1e7ee', 14), ('M-34 -2C-14 -14 12 -2 40 -8C54 -10 62 0 66 10C70 24 60 34 70 54', '#f8f0f4', 15)):
        b += L(d, '#a48fb8', w + 3.4, 'stroke-linecap="butt"').replace('stroke-linecap="round" ', '', 1) + L(d, c, w, 'stroke-linecap="butt"').replace('stroke-linecap="round" ', '', 1) + L(d, '#ffffff', 3.4, 'transform="translate(1 -3)" opacity=".9"') + L(d, '#b9a5c8', 2, 'transform="translate(-1 3.500)" opacity=".8"')
    return turn(b, x, y, 0, k)
def handkerchief(x, y, k=1):
    """The handkerchief, separately wrapped; 74 long, on 0,0."""
    b = '<ellipse cx="2" cy="1" rx="42" ry="6" fill="#6b5890" opacity=".45"/>' + P('#f4eaf0', 'M-30 -27H30C42 -27 42 0 30 0H-30C-42 0 -42 -27 -30 -27Z') + L('M-20 -25C-14 -16 -14 -10 -18 -2M-2 -25C4 -16 4 -10 0 -2M16 -25C22 -16 22 -10 18 -2', '#b39fc2', 3.4, 'opacity=".8"') + L('M-24 -22H26', '#ffffff', 5, 'opacity=".9"')
    return turn(b + '<ellipse cx="31" cy="-13.500" rx="8.500" ry="13.500" fill="#d9c8da"/>' + L('M31 -22C38 -20 38 -6 31 -5C25 -6 26 -17 31 -17C35 -16 34 -10 31 -10', '#8f7ba8', 2.2), x, y, 0, k)
def cover(x0=-1300, x1=2300, y0=-900):
    b = sky(x0, x1, y0, 420, 1500, DAWN[:1] * 2 + DAWN, 3, 170, 44) + ''.join(P(c, f'M{x0} {y}' + ''.join(f'Q{x+90} {y-h} {x+180} {y}' for x in range(x0, x1, 180)) + 'V600H-1300Z') for y, h, c in ((262, 46, '#b993c0'), (300, 60, '#a88bb4')))
    b += rockface(x0, x1, lambda x: 214 - 178 * math.exp(-((x - 430) / 330) ** 2) + 26 * math.sin(x / 170), 640, 4, (590, 260)) + door(350, 560, 84, 250)
    b += mass(f'M{x0} 556C-500 540 100 566 450 554S1400 540 {x1} 556V730H{x0}Z', '#e0bf9e', EARTH, (x0, x1, 550, 725), 900, 80, 18, -3, 9, .55) + put(stone(116, 3), 590, 446, 1) + light(590, 268, .92)
    b += ''.join(put(tree(h, s), x, y, 1) for x, y, h, s in ((-60, 560, 260, 3), (-330, 566, 300, 4), (980, 560, 270, 5), (1260, 566, 310, 6), (-650, 562, 280, 3), (1600, 562, 290, 4), (-980, 564, 300, 5), (1960, 566, 300, 6)))
    b += L('M196 640L404 566M700 648L560 604', '#7a5a62', 6) + put(keeper(), 296, 622, 1.02) + turn(keeper('#8f4a78', '#b97a9c'), 632, 632, 0, 1.02, -1) + turn(shield(), 466, 608, 74, .8)
    return b + grass(x0, 180, 600, 700, 700, 12, h=22) + grass(730, x1, 600, 700, 900, 13, h=22) + grass(180, 730, 664, 720, 150, 14, h=20) + blooms(x0, 170, 600, 690, 60, 15, 1.4) + blooms(740, x1, 600, 690, 80, 16, 1.4)
def woman(robe, dark, lit, veil, jar=True, run=False):
    """A woman seen from behind, 110 high, on 0,0."""
    b = (P(robe, 'M-11 -84C-20 -60 -20 -30 -28 -2Q0 5 28 -2C20 -30 20 -60 11 -84Z') if not run else P(robe, 'M-11 -84C-20 -60 -24 -34 -44 -8Q-10 8 24 -4C24 -30 20 -60 11 -84Z')) + L('M-8 -58C-12 -36 -14 -20 -18 -6M0 -60V-4M8 -58C12 -36 14 -20 18 -6' if not run else 'M-8 -58C-14 -36 -20 -22 -32 -10M0 -60C-2 -36 -6 -20 -10 -4M9 -58C12 -36 13 -20 14 -6', dark, 4.6, 'opacity=".75"') + L('M-14 -60C-17 -40 -20 -24 -23 -10' if not run else 'M-15 -58C-20 -40 -28 -24 -37 -12', lit, 4, 'opacity=".9"')
    b += P(robe, limb([(11, -76, 6), (22, -58, 5.4), (18, -44, 4.4)]), limb([(-11, -76, 6), (-22, -58, 5.4), (-18, -44, 4.4)])) if not run else P(robe, limb([(11, -76, 6), (26, -66, 5.4), (36, -80, 4.4)]), limb([(-11, -76, 6), (-28, -64, 5.4), (-40, -74, 4.4)])) + C(38, -83, 4, '#b98672') + C(-42, -77, 4, '#b98672')
    b += P(veil, 'M-12 -92C-13 -112 13 -112 12 -92C12 -78 18 -66 19 -52Q0 -44 -19 -52C-18 -66 -12 -78 -12 -92Z') + L('M-7 -100C-10 -84 -12 -70 -13 -56', '#ffffff', 4, 'opacity=".5"') + L('M6 -98C9 -84 11 -70 12 -54', dark, 3.4, 'opacity=".5"')
    return b + (put(P('#d9a56a', 'M-6 -16H6L5 -11C14 -8 14 8 5 13H-5C-14 8 -14 -8 -5 -11Z') + L('M-6 -5C-8 0 -7 6 -4 10', '#f8d9a0', 3), 23, -42, .9) if jar else '')
def one():
    """In the dawning, Mary the Magdalene came, and also the other Mary."""
    b = sky(y1=250, n=620, seed=21) + ''.join(P(c, f'M-900 {y}' + ''.join(f'Q{x+u/2} {y-h} {x+u} {y}' for x in range(-900, 1800, u)) + 'V342H-900Z') for y, h, u, c in ((190, 60, 270, '#c39bbd'), (214, 44, 180, '#ab8fb4')))
    b += mass('M-910 226C-500 208 0 236 450 218S1400 210 1810 226V350H-910Z', '#a9b98c', SAGE, (-900, 1800, 206, 345), 620, 56, 15, -4, 22, .5) + mass('M330 350C380 300 440 270 470 236C484 222 500 218 516 218H540C520 236 520 262 530 288C540 312 560 332 584 350Z', '#ecd2ae', EARTH, (320, 590, 214, 345), 90, 34, 10, -8, 23, .55)
    b += put(rock_tomb(), 536, 224, .5) + ''.join(put(tree(h, s), x, y, 1) for x, y, h, s in ((290, 262, 120, 3), (650, 268, 130, 4), (150, 280, 160, 5), (800, 276, 150, 6), (-60, 262, 120, 3), (1000, 262, 130, 5), (-260, 284, 170, 4), (1220, 280, 160, 6), (-520, 266, 130, 5), (1450, 268, 140, 3), (-760, 282, 160, 6), (1680, 280, 160, 4)))
    b += put(woman('#7a6fb0', '#524a86', '#b3a8dc', '#e8dcec'), 408, 326, 1.12) + put(woman('#c0708c', '#8c4a68', '#eba9b6', '#f6e3cf'), 478, 332, 1.12)
    return b + grass(-900, 330, 270, 350, 420, 24) + grass(590, 1800, 270, 350, 460, 25) + blooms(-900, 330, 280, 340, 50, 26, 1.1) + blooms(590, 1800, 280, 340, 50, 27, 1.1)
def rock_tomb(): return P('#a5859a', 'M-150 6C-140 -70 -96 -132 -20 -140C70 -146 130 -90 160 6Z') + L('M-120 -20C-100 -80 -70 -110 -20 -120M-90 -6C-70 -60 -50 -84 -10 -98M130 -10C112 -64 84 -96 40 -112M100 -4C90 -50 66 -80 30 -96', '#d8b6a6', 12, 'opacity=".7"') + P('#40345f', 'M-46 6V-44A32 32 0 0 1 18 -44V6Z') + C(58, -34, 40, '#c9acb0') + L('M30 -60A38 38 0 0 1 80 -66', '#fff3cf', 7)
def spices():
    """The spices they had bought."""
    b = R(-900, 0, 2700, 182, '#f3d3bd') + chalk(-900, 1800, 0, 182, pick(('#f8dfc6', '#eec3b4', '#fbe9d0', '#e9b9b6')), 420, 90, 22, -10, 31, .5)
    jar = P('#c98a5a', 'M-15 -56H15L12 -44C36 -34 40 14 20 42H-20C-40 14 -36 -34 -12 -44Z') + L('M-20 -26C-28 -6 -26 16 -14 34', '#f6cf9a', 9, 'opacity=".8"') + L('M20 -26C28 -6 26 16 14 34', '#8f5a4c', 9, 'opacity=".6"') + L('M-26 -8Q0 2 27 -8M-27 4Q0 14 27 4', '#8a3a6a', 4, 'opacity=".8"') + P('#a86a4a', 'M-18 -62H18V-54H-18Z')
    sprig = L('M0 50C-6 20 6 -10 0 -48', '#667f6c', 5) + ''.join(L(f'M{f(2*math.sin(t*4))} {f(44-t*90)}q{16*s} -4 {26*s} -20', c, 8, 'opacity=".85"') for t in (.1, .28, .46, .64, .82) for s, c in ((-1, '#7d9674'), (1, '#93aa7e'))) + C(0, -52, 7, '#fff3e6')
    myrrh = ''.join(C(x, y, q, c) + C(x - q * .3, y - q * .3, q * .3, '#ffe6b8') for x, y, q, c in ((-22, 30, 13, '#c7753f'), (4, 34, 15, '#d98d4c'), (28, 30, 12, '#b9622f'), (-8, 14, 12, '#e6a35e'), (16, 14, 11, '#c7753f'), (2, -2, 10, '#d98d4c'))) + P('#efe0e6', 'M-48 36C-20 50 26 50 50 36L42 54H-40Z')
    d = ''; fs = []
    for k, s in enumerate((jar, sprig, myrrh)): e, F = used(f'tsp{k}', s); d += e; fs.append(F)
    return b + d + ''.join(fs[i % 3](x, 96, 1.14) for i, x in enumerate(range(-882, 1840, 111)))
used = lambda i, s: (f'<defs><g id="{i}">{s}</g></defs>', lambda x, y, k=1, g=1, a=0: f'<use href="#{i}" transform="translate({f(x)} {f(y)})' + (f' rotate({f(a)})' if a else '') + (f' scale({k*g:.2f} {k})' if k != 1 or g != 1 else '') + '"/>')
def two():
    """He sees the linen cloths lying, and the handkerchief separately wrapped."""
    sh = lambda x, y, r: r.choice(('#6b5890', '#7a659c', '#5d4b82')) if abs(x - 450) > r.uniform(230, 520) else r.choice(('#a98bb0', '#c3a0b4', '#d9b8b4', '#e9ccba'))
    b = R(-900, 0, 2700, 342, '#6b5890') + chalk(-900, 1800, 0, 342, sh, 900, 74, 22, 64, 41, .55) + mass('M-910 206H1810V262H-910Z', '#d5b7bb', ('#e6cbc4', '#c3a3b4', '#f1dcc9', '#b896ae'), (-900, 1800, 204, 262), 330, 70, 13, 0, 42, .6) + mass('M-910 260H1810V350H-910Z', '#8a729f', ('#9c83ab', '#7a639a', '#b096b4', '#6b5890'), (-900, 1800, 260, 345), 330, 60, 15, 80, 43, .5)
    b += P('#fff6d8', 'M250 -10H560L640 350H190Z').replace('<path', '<path opacity=".26"') + P('#fff6d8', 'M320 -10H500L560 350H260Z').replace('<path', '<path opacity=".2"') + cloths(392, 222, 1.12) + handkerchief(588, 226, 1.1)
    return b + ''.join(put(niche(), x, 214, 1) for x in (120, 780, -210, 1110, -540, 1440, -870, 1770))
def niche(): return mass('M-70 0V-70A70 66 0 0 1 70 -70V0Z', '#43355f', ('#4b3d6e', '#352a52', '#5b4a7f'), (-72, 72, -140, 0), 30, 50, 16, 70, 44, .5) + L('M-76 0V-70A76 72 0 0 1 76 -70V0', '#b896ae', 9, 'opacity=".7"')
def three():
    """And the keepers shook from the fear of him, and became as dead ones."""
    b = sky(y1=240, n=480, seed=51, cs=DAWN[1:]) + rockface(-900, 1800, lambda x: 128 - 96 * math.exp(-((x - 450) / 260) ** 2) + 22 * math.sin(x / 120), 262, 52, (450, 90)) + mass('M-910 236C-500 224 0 246 450 234S1400 226 1810 238V350H-910Z', '#e0bf9e', EARTH, (-900, 1800, 230, 345), 460, 70, 16, -3, 53, .55)
    b += put(stone(88, 5), 450, 176, 1) + light(450, 40, .74); d, K = used('tk3a', keeper()); e, Q = used('tk3b', keeper('#8f4a78', '#b97a9c')); g, H = used('tk3s', shield()); b += d + e + g + L(''.join(f'M{x} {y}l{u} {v}' for x, y, u, v in ((250, 330, 150, -34), (520, 300, 150, 30), (20, 300, 160, -20), (760, 320, 170, -20), (-300, 320, 170, 10), (1080, 306, 160, 24), (-640, 300, 170, 26), (1400, 326, 170, -26))), '#7a5a62', 5)
    return b + ''.join(F(x, y, 1, g_) for F, x, y, g_ in ((K, 330, 296, 1), (Q, 566, 316, -1), (Q, 110, 312, 1), (K, 800, 296, -1), (K, -160, 298, 1), (Q, 1040, 320, 1), (Q, -430, 318, -1), (K, 1300, 298, -1), (K, -700, 300, 1), (Q, 1580, 316, 1))) + ''.join(H(x, y, .74, 1, a) for x, y, a in ((452, 316, 76), (220, 288, 40), (690, 288, -64), (-40, 322, 80), (930, 322, 70), (-300, 290, 60), (1180, 290, 84)))
def garden():
    """There was a garden."""
    b = R(-900, 0, 2700, 182, '#8aa07a') + chalk(-900, 1800, 0, 182, fade(('#aebd8b', '#93aa7e', '#7d9674', '#667f6c'), 0, 182, .2), 420, 60, 18, 78, 61, .5) + grass(-900, 1800, 20, 190, 900, 62, h=30); r = random.Random(63); fs = []; q = ''
    for k, (c, m) in enumerate((('#d9566a', '#a83a56'), ('#fff3e6', '#e0c6d0'), ('#a97fc9', '#7a55a3'), ('#f3a0a8', '#d9707e'))): e, F = used(f'tg{k}', L('M0 8C-3 30 3 50 0 74', '#57705f', 5) + ''.join(f'<ellipse transform="rotate({a})" cx="0" cy="-15" rx="10" ry="15" fill="{c}"/>' for a in range(0, 360, 60)) + ''.join(L(f'M0 -8V-22', m, 3.4, f'opacity=".7" transform="rotate({a})"') for a in range(0, 360, 60)) + C(0, 0, 6.5, '#4a3358') + ''.join(C(9 * math.cos(a), 9 * math.sin(a), 1.7, '#4a3358') for a in (j * math.tau / 9 for j in range(9)))); q += e; fs.append(F)
    return b + q + ''.join(r.choice(fs)(x + r.uniform(-14, 14), r.uniform(44, 128), round(r.uniform(.8, 1.3), 2), 1, r.randint(-24, 24)) for x in range(-890, 1820, 46))
def four():
    """They ran to tell his disciples, with fear and great joy."""
    b = sky(y1=236, n=520, seed=71, cs=('#8f9fd0', '#b9b3dc', '#e6bccb', '#f8cdaa', '#fde4ae', '#fff3cf')) + rays(520, 206, 1300, 40, '#fffbea', .34, math.pi, math.tau, .45) + glow('tz4', 520, 200, 240, '#fff6d8', .95) + C(520, 200, 58, '#fffbea')
    b += P('#c7a3bc', 'M-900 214' + ''.join(f'Q{x+110} {214-44} {x+220} 214' for x in range(-900, 1800, 220)) + 'V342H-900Z') + ''.join(P(c, f'M{x} 216V{216-h}h{w}V216Z') for x, h, w, c in ((640, 26, 34, '#d8b6a6'), (670, 40, 26, '#ecd0b8'), (694, 24, 40, '#cba59f'), (730, 34, 30, '#ecd0b8'), (758, 22, 44, '#d8b6a6'), (800, 38, 28, '#cba59f'), (826, 24, 40, '#ecd0b8')))
    b += mass('M-910 214C-500 202 0 224 450 212S1400 204 1810 216V350H-910Z', '#b9c492', SAGE + ('#d8d79a', '#c5c98f'), (-900, 1800, 206, 345), 640, 56, 15, -4, 72, .5) + mass('M250 350C330 310 430 300 480 270C520 246 560 228 640 218H690C620 238 590 262 580 290C570 318 590 336 620 350Z', '#f1dcb9', EARTH, (240, 700, 214, 345), 120, 34, 10, -12, 73, .55)
    b += ''.join(put(tree(h, s), x, y, 1) for x, y, h, s in ((200, 290, 160, 5), (-20, 262, 120, 3), (940, 290, 170, 4), (1130, 262, 120, 6), (-240, 290, 160, 6), (1360, 290, 160, 3), (-470, 262, 130, 4), (1580, 264, 130, 5), (-720, 290, 170, 3)))
    b += put(woman('#7a6fb0', '#524a86', '#b3a8dc', '#e8dcec', False, True), 398, 330, 1.2) + put(woman('#c0708c', '#8c4a68', '#eba9b6', '#f6e3cf', False, True), 486, 318, 1.14)
    return b + grass(-900, 240, 270, 350, 400, 74, SAGE + ('#d8d79a',)) + grass(640, 1800, 270, 350, 420, 75, SAGE + ('#d8d79a',)) + blooms(-900, 240, 270, 340, 60, 76, 1.2) + blooms(640, 1800, 270, 340, 60, 77, 1.2)
