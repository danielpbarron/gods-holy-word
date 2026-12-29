"""The drawings of the tract design "The crucifixion" (tools/tracts.py, and its QR code in tools/tract_codes.py), as needlework in violet, purple, scarlet and white
linen: the curtain of the temple, with its cherubs (Exodus 26:31, drawn as Ezekiel 1 and 10 say), split into two from above until below down the whole page (Matthew
27:51); the darkness from the sixth hour until the ninth (27:45); the garments in four parts, the lots, and the seamless shirt that was not torn (John 19:23-24); the
thorns (Matthew 27:29); the rocks split and the tombs opened (27:51-52). The Lord is not drawn, nor the cross. Our own drawings."""
from tract_kit import *
import tract_ezekiel as ez
VIOLET, PURPLE, SCARLET, LINEN, GOLD, LIT, DARK, NIGHT = '#2c2a78', '#5c1f62', '#a5162a', '#f1e6cf', '#d8a53a', '#ffe7a6', '#1c0a24', '#120a26'
def pats():
    """Threads: every color as rows of stitches, and the weave of the cloth."""
    t = lambda i, c, a, b, g: f'<pattern id="{i}" width="8" height="4.6" patternUnits="userSpaceOnUse" patternTransform="rotate({g})"><rect width="8" height="4.6" fill="{c}"/><path d="M0 1.1H8" stroke="{a}" stroke-width="1.2"/><path d="M0 3.5H8" stroke="{b}" stroke-width=".9"/></pattern>'
    return '<defs>' + ''.join(t(*q) for q in (('xG', '#d8a53a', '#f8d987', '#9a6a1c', 24), ('xL', '#f3d483', '#fff3cf', '#c89a3c', -28), ('xR', '#b01d30', '#df5a5e', '#74101e', 32), ('xV', '#3c3a9c', '#7a7ad6', '#211f5e', -22), ('xP', '#74307c', '#ad6cb4', '#451449', 16), ('xW', '#efe3ca', '#ffffff', '#c4b492', -14), ('xS', '#9c958c', '#cbc4b8', '#6b645d', 12), ('xD', '#4c4552', '#6f6776', '#2b2530', -18), ('xB', '#8a5a30', '#bb8850', '#5a3618', 20), ('xE', '#5d6b34', '#93a35c', '#37411c', -30), ('xK', '#1d1330', '#3a2a55', '#0b0616', 10))) \
        + '<pattern id="xw" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0 1H5M0 3.500H5" stroke="#000" stroke-opacity=".17" stroke-width="1"/><path d="M1 0V5M3.500 0V5" stroke="#fff" stroke-opacity=".08" stroke-width="1"/></pattern>' \
        + '<linearGradient id="xf" gradientUnits="userSpaceOnUse" x1="0" x2="150" y1="0" y2="0" spreadMethod="repeat"><stop stop-color="#000" stop-opacity=".34"/><stop offset=".3" stop-color="#000" stop-opacity="0"/><stop offset=".52" stop-color="#fff" stop-opacity=".13"/><stop offset=".74" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".34"/></linearGradient></defs>'
def E(d, p, w=2.2, k=DARK, cord=None): return f'<path fill="{"url(#"+p+")" if p else "none"}" stroke="{k}" stroke-width="{w}" stroke-linejoin="round" d="{d}"/>' + (f'<path fill="none" stroke="{cord}" stroke-width="{w*.6:.1f}" stroke-dasharray="5 3" d="{d}"/>' if cord else '')
st = lambda d, c=GOLD, w=2.4, dash='7 4': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{dash}" d="{d}"/>'
def cloth(c, x0=-900, x1=1800, y0=0, y1=342): return R(x0, y0, x1 - x0, y1 - y0, c) + R(x0, y0, x1 - x0, y1 - y0, 'url(#xw)')
def band(y, h, p, x0=-900, x1=1800): return R(x0, y, x1 - x0, h, f'url(#{p})') + st(f'M{x0} {y}H{x1}M{x0} {y+h}H{x1}', LIT, 2)
def cherub():
    """A cherub in thread; about 400 high and 440 wide, on 0,0."""
    s = ez.cherub()
    for a, b in (('url(#em)', 'url(#xG)'), ('url(#gm)', 'url(#xL)'), (ez.EMBER, 'url(#xR)'), (ez.INK, DARK), (ez.BRONZE, 'url(#xB)')): s = s.replace(a, b)
    return s
def wheel(r):
    s = ez.wheel(r)
    for a, b in ((ez.BERYL, 'url(#xV)'), (ez.DEEP, PURPLE), (ez.SEA, '#f3d483'), ('url(#gm)', 'url(#xL)'), (ez.INK, DARK)): s = s.replace(a, b)
    return s
def split(i, y0, y1, w0, w1, seed=1, x=450, amp=11, n=2.2, back=True):
    """Where the cloth is torn, y0 to y1, w0 wide at the top and w1 at the bottom, its threads hanging loose, and light behind it."""
    r = random.Random(seed); e = []
    for s in (-1, 1):
        q = [(x + s * w0 / 2, y0)]; y = y0
        while y < y1 - 14: y += r.uniform(7, 24); t = min(1, (y - y0) / (y1 - y0)); q.append((x + s * (w0 + (w1 - w0) * t) / 2 + r.uniform(-amp, amp) + 8 * math.sin(y / 60), y))
        q.append((x + s * w1 / 2, y1)); e.append(q)
    ln = lambda q: 'M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in q); b = ''.join(L(ln(q), LIT, w, f'opacity="{o}"') for q in e for w, o in ((74, .06), (46, .09), (24, .13)))
    b += lin(i, ((0, '#fff9e2'), (.6, '#ffedb4'), (1, '#ffd977')), 0, y0, 0, y1) + P(f'url(#{i})', poly(e[0] + e[1][::-1])) + rays(x, (y0 + y1) / 2, 0, 1, '#fff', 0) + ''.join(L(ln(q), DARK, 5) + L(ln(q), c, 2.4) for q, c in zip(e, ('#8d8ae0', '#c98ad0')))
    d = {}
    for s, q in zip((1, -1), e):
        for (ax, ay), (bx, by) in zip(q, q[1:]):
            for _ in range(max(1, round((by - ay) / 11 * n))): t = r.random(); px, py = ax + (bx - ax) * t, ay + (by - ay) * t; k = r.uniform(7, 34) * s; c = r.choice(('#4a48b4', '#8a3f94', '#c32a3e', '#c32a3e', '#e8dcc0', '#d8a53a')); d[c] = d.get(c, '') + f'M{f(px-s*3)} {f(py)}q{f(k*.5)} {f(r.uniform(-7,5))} {f(k)} {f(r.uniform(2,19))}'
    return b + ''.join(L(v, DARK, 3.4, 'opacity=".45"') + L(v, c, 1.8) for c, v in d.items())
def curtain(i, y0, y1, x0, x1, rows, k=.6, gap=300, c=VIOLET):
    """The curtain of violet, purple, scarlet and linen, with rows of cherubs."""
    b = f'<defs><g id="{i}">{cherub()}</g></defs>' + cloth(c, x0, x1, y0, y1); a = 450 - gap / 2
    for y in rows: b += ''.join(f'<use href="#{i}" transform="translate({f(a+j*gap)} {y}) scale({k})"/>' for j in range(math.floor((x0 - a) / gap), math.ceil((x1 - a) / gap) + 1))
    return b
def stripes(y, x0=-900, x1=1800): return band(y, 9, 'xR', x0, x1) + band(y + 13, 7, 'xW', x0, x1) + band(y + 24, 9, 'xP', x0, x1)
def cover(x0=-1300, x1=2300, y0=-900):
    b = pats() + curtain('xc', 10, 720, x0, x1, (338, 652), .62) + stripes(24, x0, x1) + stripes(352, x0, x1) + R(x0, 10, x1 - x0, 710, 'url(#xf)')
    b += split('xs1', 12, 720, 26, 172, 4) + cloth(NIGHT, x0, x1, y0, 2) + R(x0, -3, x1 - x0, 17, '#7a4f14') + R(x0, -3, x1 - x0, 13, 'url(#xG)') + ''.join(L(f'M{x} -6c-12 4 -12 24 0 26', '#7a4f14', 7) + L(f'M{x} -6c-12 4 -12 24 0 26', LIT, 3.4) for x in range(x0 + 20, x1, 50) if not 434 < x < 466)
    return b
def sun(i, p, rim, r=33): return ''.join(f'<path transform="rotate({a*22.5})" fill="url(#{p})" stroke="{rim}" stroke-width="1.800" stroke-linejoin="round" d="M-7 {-r-6}L0 {-r-(26 if a%2==0 else 17)}L7 {-r-6}Z"/>' for a in range(16)) + C(0, 0, r, f'url(#{p})', 2.6, rim) + st(f'M{-r+8} 0a{r-8} {r-8} 0 1 1 {2*r-16} 0a{r-8} {r-8} 0 1 1 {-2*r+16} 0', rim, 1.8, '5 4')
def one():
    """From the sixth hour darkness was upon all the earth until the ninth hour."""
    b = cloth(NIGHT) + lin('x1a', ((0, ('#d8a53a', .34)), (.42, ('#5c1f62', .3)), (.62, ('#000', 0)), (1, ('#000', .5))), 60, 0, 900, 0) + R(-900, 0, 2700, 342, 'url(#x1a)')
    for x, p, c in [(x, 'xG', LIT) for x in range(312 - 110 * 11, 311, 110)] + [(312, 'xG', LIT), (404, 'xB', '#d8a53a'), (496, 'xD', '#8a5a30'), (588, 'xK', '#6a5a80')] + [(x, 'xK', '#4c3f66') for x in range(690, 1800, 104)]: b += put(sun('', p, c), x, 116, 1)
    r = random.Random(12); teeth = lambda a, e, y: ''.join(f'M{x} {y+1}v-8h8v8Z' for x in range(int(a), int(e) - 7, 16)); far = ''.join(f'M{x} 300V{h}h{w}V300Z' for x, h, w in ((x + r.randint(-6, 6), r.randint(226, 246), r.randint(40, 62)) for x in range(-900, 1800, 50)))
    b += E(far, 'xD', 2, '#2b2140') + E('M392 300V196H508V300ZM402 196V186H498V196ZM414 300V226H486V300Z', 'xS', 2.2, '#2b2140') + L('M428 296V232M443 296V232M457 296V232M472 296V232', '#2b2140', 5)
    wall = 'M-910 350V258H1810V350Z' + teeth(-900, 1800, 258); tw = ''.join(f'M{x} 350V236h40V350Z' + teeth(x, x + 44, 236) for x in range(-860, 1800, 160))
    return b + E(wall, 'xK', 2.2, '#7a6a96') + E(tw, 'xK', 2.2, '#7a6a96') + st(''.join(f'M-900 {y}H1800' for y in (272, 286)), '#4c3f66', 1.8, '18 6') + band(300, 10, 'xP') + band(314, 7, 'xR') + band(326, 10, 'xP')
def thorns(y, x0=-900, x1=1800, a=13):
    """A branch of thorns."""
    p = lambda x, s: y + s * a * math.sin(x / 31); b = ''
    for s, c, e in ((1, 'xB', '#5a3618'), (-1, 'xE', '#37411c')):
        d = 'M' + 'L'.join(f'{x} {f(p(x,s))}' for x in range(x0, x1 + 8, 8)); t = ''.join(f'M{x-4} {f(p(x-4,s))}L{f(x+9)} {f(p(x,s)-g*21)}L{x+5} {f(p(x+5,s))}Z' for j, x in enumerate(range(x0 + 10, x1, 27)) for g in ((1,) if j % 2 else (-1,)))
        b += E(t, c, 1.8) + L(d, DARK, 9) + L(d, e, 6.4) + st(d, '#c9a26a' if s > 0 else '#a9b870', 2, '6 5')
    return b
def garment(p, c, k=0):
    """One part of his garments, folded; 116 wide, on 0,0."""
    y = -14 * (3 + k % 2); b = ''
    for q in range(3 + k % 2): v = -14 * q; b += E(f'M-58 {v-16}C-64 {v-14} -64 {v-2} -58 {v}L-20 {v+2}Q20 {v+5} 60 {v-4}V{v-18}Q20 {v-10} -20 {v-13}Z', p if q % 2 == 0 else c, 2) + st(f'M-56 {v-7}L-20 {v-5}Q20 {v-3} 58 {v-11}', '#00000066', 1.6, '7 4')
    b += E(f'M-58 {y-2}L-22 {y-24}Q20 {y-30} 60 {y-26}L60 {y-4}Q20 {y+4} -20 {y+1}Z', p, 2.2) + E(f'M-40 {y-13}L-22 {y-24}L-6 {y-25}L-24 {y+1}L-38 {y}Z', c, 1.6) + E(f'M22 {y-28}L38 {y-28}L30 {y+1}L12 {y+2}Z', c, 1.6)
    return b + (E(f'M60 {y-26}L36 {y-27}Q46 {y-12} 60 {y-10}Z', c, 1.8) if k > 1 else '')
def shirt():
    """The shirt without a seam, woven from above through the whole thing; 220 high, on 0,0."""
    d = 'M-24 -214C-14 -204 14 -204 24 -214L56 -200C74 -170 88 -120 96 -84L62 -72L48 -122C50 -80 60 -34 70 0Q0 12 -70 0C-60 -34 -50 -80 -48 -122L-62 -72L-96 -84C-88 -120 -74 -170 -56 -200Z'
    return E(d, 'xW', 3, DARK) + clip('x2s', d, L(''.join(f'M-100 {y}Q0 {y+9} 100 {y}' for y in range(-206, 4, 9)), '#b7a47e', 1.6) + L(''.join(f'M{x} -200C{x*1.1:.0f} -130 {x*1.3:.0f} -60 {x*1.5:.0f} 4' for x in (-34, -12, 12, 34)), '#00000033', 5) + R(-100, -20, 200, 9, 'url(#xP)') + R(-100, -7, 200, 5, 'url(#xP)')) + E('M-24 -214C-14 -204 14 -204 24 -214L30 -211C16 -196 -16 -196 -30 -211Z', 'xP', 1.8)
def lot(a, k): return turn(E('M-15 -9C-10 -15 8 -16 14 -9C19 -2 16 9 8 12C-4 15 -16 11 -18 3C-19 -2 -18 -6 -15 -9Z', 'xS', 2) + ''.join(C(x, y, 2.3, DARK) for x, y in ((0, 0), (-7, 2), (7, -3))[:k]), 0, 0, a)
def two():
    """They divided my garments for themselves, and upon my garments they cast a lot."""
    b = cloth(PURPLE) + thorns(30) + thorns(314) ; g = [garment('xW', 'xV', 1), garment('xR', 'xL', 2), garment('xB', 'xW', 3), garment('xV', 'xG', 2)]
    d = ''.join(f'<g id="x2g{i}">{s}</g>' for i, s in enumerate(g)) + f'<g id="x2t">{shirt()}</g>'; U = lambda i, x, y, k=1: f'<use href="#x2{i}" transform="translate({x} {y}) scale({k})"/>'
    b += f'<defs>{d}</defs>' + U('t', 450, 282, 1.02) + U('g0', 302, 276, .8) + U('g1', 598, 276, .8) + U('g2', 158, 276, .95) + U('g3', 742, 276, .95)
    b += ''.join(put(lot(a, k), x, y, 1) for x, y, a, k in ((292, 176, 20, 1), (330, 150, -30, 3), (584, 168, 40, 2), (622, 140, 10, 1), (560, 132, -20, 3), (282, 126, 60, 2)))
    return b + ''.join(U(f'g{j%4}', x, 276, .95) for j, x in enumerate((-20, -190, -350, -520, -680, -850, 920, 1080, 1250, 1410, 1580, 1740)))
def tear(): return cloth(VIOLET, y1=182) + band(4, 9, 'xR') + band(169, 9, 'xR') + f'<defs><g id="x3w">{wheel(56)}</g></defs>' + ''.join(f'<use href="#x3w" x="{x}" y="91"/>' for x in range(300 - 150 * 8, 1800, 150) if x != 450) + R(-900, 0, 2700, 182, 'url(#xf)') + split('xs3', -4, 186, 150, 156, 31)
def guard(g=1): return person('url(#xB)', '#9a6a44', None, arms=(150, 62), w=2, e=DARK) + E('M-14 -82C-25 -62 -25 -32 -30 -5Q0 6 30 -5C25 -32 25 -62 14 -82Q0 -88 -14 -82Z', 'xR', 2) + st('M-9 -74Q-13 -40 -16 -6M9 -74Q13 -40 16 -6M0 -76V-4', '#f0a0a0', 1.4, '6 4') + E('M-12 -86C-14 -108 14 -108 12 -86L15 -78H-15Z', 'xS', 2) + E('M-4 -104C-6 -118 6 -118 4 -104L3 -86H-3Z', 'xR', 1.6)
def three():
    """The earth shook, and the rocks split."""
    r = random.Random(42); b = cloth('#7d1222') + st(''.join(f'M-900 {y}' + 'q22 -9 44 0t44 0' * 31 for y in (24, 44, 64)), '#e0686a', 2.2, '10 5')
    for i, x in enumerate(range(-960, 1800, 196)):
        h = (190, 232, 206)[i % 3]; c = x + 98 + r.uniform(-14, 14); z = [(c + r.uniform(-15, 15), 330 - h + q * (h + 20) / 6) for q in range(7)]; w = r.uniform(12, 20)
        lf = [(x + 6, 350), (x + 2, 330 - h * .45), (x + 34, 330 - h * .82), (x + 66, 330 - h * .98)]; rt = [(x + 194, 350), (x + 198, 330 - h * .5), (x + 160, 330 - h * .86), (x + 124, 330 - h * 1.02)]
        a = lf + [(p - w / 2 - 3 * k, q) for k, (p, q) in enumerate(z)]; d = rt + [(p + w / 2 + 3 * k, q) for k, (p, q) in enumerate(z)]
        b += P(DARK, poly([(p - w - 5 * k, q) for k, (p, q) in enumerate(z)] + [(p + w + 5 * k, q) for k, (p, q) in list(enumerate(z))[::-1]])) + turn(E(poly(a), 'xS', 2.8), 0, 0, 0) + E(poly(d), 'xW' if i % 2 else 'xS', 2.8) + L(f'M{x+34} {f(330-h*.82)}L{x+44} {f(330-h*.4)}L{x+24} 336M{x+160} {f(330-h*.86)}L{x+148} {f(330-h*.4)}L{x+170} 336', '#00000066', 2.4) + st(poly([(p + (4 if p < c else -4), q + 5) for p, q in a[:4]]).replace('Z', ''), '#fff', 1.6)
    b += ''.join(put(turn(E(poly([(-12, -8), (4, -13), (14, -2), (7, 11), (-9, 9)]), 'xS', 2), 0, 0, r.randint(0, 180)), x + r.uniform(-20, 20), r.uniform(30, 120), r.uniform(.6, 1.2)) for x in range(-880, 1800, 66))
    return b + ''.join(put(guard(), x, 344, k) for x, k in ((-70, 1.36), (12, 1.5), (884, 1.5), (968, 1.36), (-420, 1.4), (1290, 1.4)))
def colors():
    return cloth(LINEN, y1=182) + ''.join(R(-900, y, 2700, h, f'url(#{p})') for y, h, p in ((0, 34, 'xV'), (34, 34, 'xP'), (68, 46, 'xR'), (114, 34, 'xW'), (148, 34, 'xV'))) + st(''.join(f'M-900 {y}H1800' for y in (34, 68, 114, 148)), LIT, 3) + R(-900, 0, 2700, 182, 'url(#xf)') + split('xs5', -4, 186, 160, 166, 51, n=3.4)
def four():
    """And the tombs were opened."""
    b = cloth('#241f5c') + ''.join(st(f'M-900 {y}H1800', '#6d6ad0', 1.8, '14 9') for y in (22, 40, 58)) + E('M-910 120C-700 70 -480 96 -260 74S120 40 330 62S640 30 860 64S1300 40 1500 74S1720 84 1810 70V350H-910Z', 'xD', 3, DARK, '#8d859a')
    r = random.Random(61)
    for i, x in enumerate(range(-820, 1800, 212)):
        y = 306; d = f'M{x-46} {y}V{y-86}A46 46 0 0 1 {x+46} {y-86}V{y}Z'; q = f'M{x-32} {y}V{y-84}A32 32 0 0 1 {x+32} {y-84}V{y}Z'
        b += glow(f'x6g{i}', x, y - 66, 130, '#ffd977', .62) + E(d, 'xS', 3) + E(q, None, 3).replace('fill="none"', f'fill="#fff3c4"') + clip(f'x6c{i}', q, B('#ffd977', f'M{x-40} {y}V{y-30}Q{x} {y-52} {x+40} {y-30}V{y}Z', x='opacity=".8"') + E(f'M{x-32} {y}V{y-16}H{x+32}V{y}Z', 'xW', 2) + st(f'M{x-32} {y-10}H{x+32}', '#b7a47e', 1.8))
        g = 1; b += put(E('M-46 0A46 46 0 1 1 46 0A46 46 0 1 1 -46 0Z', 'xS', 3) + st('M-32 0A32 32 0 1 1 32 0A32 32 0 1 1 -32 0Z', '#fff', 1.8) + L('M-14 -43L2 -12L-12 12L6 44', DARK, 4), x + g * 103, y - 42, .9)
    return b + E('M-910 304C-500 296 0 310 450 303S1400 310 1810 302V350H-910Z', 'xB', 3) + st('M-900 322H1800', LIT, 2)
def hem():
    """Until below."""
    torn = lambda x: 366 < x < 534; fr = ''.join(f'M{x} 226v{24+(x*7)%9}' for x in range(-900, 1800, 7) if not torn(x)); b = cloth('#3a3346') + E(''.join(f'M{x} 262L{f(450+(x-450)*1.7)} 352' for x in range(-900, 1801, 116)), None, 2.4, '#221c2e') + P('#ffe7a6', 'M368 250H532L640 352H260Z', 'M380 250H520L590 352H310Z')
    b += R(-900, 0, 2700, 226, VIOLET) + R(-900, 0, 2700, 226, 'url(#xw)') + f'<defs><g id="x7c">{cherub()}</g></defs>' + ''.join(f'<use href="#x7c" transform="translate({x} 122) scale(.62)"/>' for x in range(300 - 300 * 4, 1801, 300)) + stripes(134) + band(184, 26, 'xG') + st(''.join(f'M{x} 197l10 -8l10 8l-10 8Z' for x in range(-900, 1800, 40)), '#a5162a', 2.4, '30 0') + R(-900, 0, 2700, 226, 'url(#xf)') + L(fr, DARK, 4.4) + ''.join(L(''.join(f'M{x} 226v{24+(x*7)%9}' for x in range(-900 + 7 * j, 1800, 28) if not torn(x)), c, 2.8) for j, c in enumerate(('#4a48b4', '#c32a3e', '#8a3f94', '#e8dcc0')))
    return b + split('xs7', -4, 256, 164, 178, 71)
