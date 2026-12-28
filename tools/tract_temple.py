"""The drawings of the tract design "Solomon's temple" (tools/tracts.py, and its QR code in tools/tract_codes.py), from 1 Kings 6-8 and
2 Chronicles 3-7: the house 20 cubits wide and 30 high (9 units to a cubit) with the side rooms of three stories against its walls, the porch,
the pillars Jachin and Boaz of 18 cubits with capitals of 5, nets, two rows of pomegranates and lily work; the altar, the sea of ten cubits on twelve
cattle, the basins on their wheeled bases; the gold lampstands, the table and the altar of gold; the curtain; the two cherubs whose wings reach
from wall to wall over the ark. And the house burned, its pillars broken in pieces (2 Kings 25:9-13). The cherubs have no features drawn."""
import math, random
from tract_creatures import P, f, limb, put
INK, GOLD, LIT, OLD, STONE, SHADE, CEDAR, BRONZE = '#1b0f0a', '#d9a531', '#f9e08a', '#9a6a17', '#efe4cb', '#cdbb97', '#5a2a14', '#a9662b'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
R = lambda x, y, w, h, c, x_='': f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}" {x_}/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
E_ = f'stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"'
DEFS = f'''<linearGradient id="gd"><stop stop-color="#a8741b"/><stop offset=".25" stop-color="#f3cf6a"/><stop offset=".45" stop-color="#fff2b8"/><stop offset=".7" stop-color="#d9a531"/><stop offset="1" stop-color="#8a5c12"/></linearGradient>
<linearGradient id="bz"><stop stop-color="#5e3210"/><stop offset=".3" stop-color="#c98343"/><stop offset=".45" stop-color="#f0bd80"/><stop offset=".7" stop-color="#a9662b"/><stop offset="1" stop-color="#4c270c"/></linearGradient>
<radialGradient id="glo"><stop stop-color="#fffdf0"/><stop offset=".4" stop-color="#fff0b8" stop-opacity=".9"/><stop offset="1" stop-color="#ffd76a" stop-opacity="0"/></radialGradient>'''


def rays(x, y, r0, r1, c, n=72, o=.5): return f'<path fill="{c}" opacity="{o}" d="' + ''.join(f'M{x+r0*math.cos(a-w*.3):.0f} {y+r0*math.sin(a-w*.3):.0f}L{x+r1*math.cos(a-w):.0f} {y+r1*math.sin(a-w):.0f}L{x+r1*math.cos(a+w):.0f} {y+r1*math.sin(a+w):.0f}L{x+r0*math.cos(a+w*.3):.0f} {y+r0*math.sin(a+w*.3):.0f}Z' for i in range(n) for a, w in [(math.tau * i / n, .0135 if i % 2 else .024)]) + '"/>'
def palm(s=1., c='url(#gd)'):
    d = [limb([(0, 0, 5), (1, -40, 4), (0, -74, 3.5)])] + [limb([(0, -74, 2.5), (22 * k, -92 + 9 * j, 5.5), (36 * k, -74 + 15 * j, 1)]) for k in (-1, 1) for j in (-1.2, 0, 1.2)] + [limb([(0, -74, 3), (0, -100, 5), (0, -118, .6)])]
    return f'<g transform="scale({s})">{P(c, *d)}{P(c, limb([(-8, -66, 4), (-9, -58, 4)]), limb([(8, -66, 4), (9, -58, 4)]))}</g>'
def flower(x, y, r, c=GOLD, mid=LIT, n=8): return P(c, *[limb([(x + r * .2 * math.cos(a), y + r * .2 * math.sin(a), r * .1), (x + r * .65 * math.cos(a), y + r * .65 * math.sin(a), r * .24), (x + r * math.cos(a), y + r * math.sin(a), r * .05)], 2) for a in [math.tau * i / n for i in range(n)]]) + C(x, y, r * .24, mid)
def pillar():
    """Jachin or Boaz: 18 cubits, and a capital of 5; foot at y 0."""
    b = R(-26, -10, 52, 10, 'url(#bz)', E_) + R(-17, -162, 34, 152, 'url(#bz)', E_) + L('M-8 -154V-16M8 -154V-16', '#5e3210', 1.5, 'opacity=".6"')
    b += f'<path d="M-17 -162C-34 -168 -34 -190 -22 -196H22C34 -190 34 -168 17 -162Z" fill="url(#bz)" {E_}/>' + L(''.join(f'M{x} -194L{x+14} -165M{x+14} -194L{x} -165' for x in (-25, -14, -2, 10)), '#5e3210', 1.3)
    b += ''.join(C(x, y, 3.1, '#e09a4e', f'stroke="{INK}" stroke-width="1"') for y in (-197, -163) for x in range(-24, 25, 8))
    b += f'<path fill="url(#bz)" {E_} d="M-20 -200C-24 -214 -38 -216 -44 -226C-28 -230 -20 -224 -14 -216C-14 -226 -10 -232 0 -238C10 -232 14 -226 14 -216C20 -224 28 -230 44 -226C38 -216 24 -214 20 -200Z"/>' + L('M0 -232V-204M-26 -222Q-16 -216 -12 -204M26 -222Q16 -216 12 -204', '#5e3210', 1.5)
    return b
def stones(x, y, w, h, seed, c=STONE, line='#a8946c', course=18):
    r = random.Random(seed); d = ''; k = y
    while k < y + h - 1:
        d += f'M{f(x)} {f(k)}h{f(w)}'; u = x + r.uniform(8, 34)
        while u < x + w - 4: d += f'M{f(u)} {f(k)}v{f(min(course, y+h-k))}'; u += r.uniform(26, 46)
        k += course
    return R(x, y, w, h, c, E_) + L(d, line, 1.3, 'opacity=".75"')
def window(x, y, w=16, h=26): return R(x - w * .8, y - h * .7, w * 1.6, h * 1.4, SHADE, f'stroke="{INK}" stroke-width="1.6"') + R(x - w * .5, y - h * .46, w, h * .92, INK) + L(f'M{x-w*.5} {y-h*.2}h{w}M{x-w*.5} {y}h{w}M{x-w*.5} {y+h*.2}h{w}', GOLD, 1.6)
def house(burnt=False):
    """The front, its foot at y 0; 330 wide with the side rooms, 285 high."""
    b = ''
    for k in (-1, 1):
        x = -168 if k < 0 else 90; b += stones(x, -150, 78, 150, 4 + k, '#dccda9') + ''.join(R(x - 3, y, 84, 6, GOLD, f'stroke="{INK}" stroke-width="1.4"') for y in (-153, -104, -54)) + ''.join(window(x + 39, y, 12, 20) for y in (-126, -78, -28))
    b += stones(-94, -270, 188, 270, 9) + R(-101, -283, 202, 15, 'url(#gd)', E_) + ''.join(R(x, -293, 14, 11, GOLD, f'stroke="{INK}" stroke-width="1.6"') for x in range(-98, 90, 26)) + window(-52, -238) + window(52, -238)
    b += R(-94, -214, 188, 24, GOLD, E_) + ''.join(flower(x, -202, 10, OLD) for x in range(-80, 81, 20))
    b += R(-56, -182, 112, 182, 'url(#gd)', E_) + (R(-44, -170, 88, 170, '#ff9b3a') if burnt else R(-44, -170, 88, 170, '#fff6d0'))
    for k in (-1, 1): b += f'<path d="M{44*k} -170L{20*k} -158V-4L{44*k} 0Z" fill="{GOLD}" {E_}/><g transform="translate({32*k} -86) scale(.24 .5)">{palm(1, OLD)}</g><g transform="translate({32*k} -14) scale(.24 .5)">{palm(1, OLD)}</g>'
    return b + R(-184, -2, 368, 14, SHADE, E_)
def cloud(x, y, s, seed, c='#fffaf0', ink='#c99a3a'):
    r = random.Random(seed); q = [(-120, 6, 34), (-78, -18, 44), (-26, -36, 54), (34, -30, 50), (84, -10, 42), (124, 10, 30)]; q = [(a, b, k * r.uniform(.88, 1.12)) for a, b, k in q]
    g = ''.join(C(a, b, k, c) for a, b, k in q); arcs = ''.join(f'M{f(a-k*j)} {f(b)}A{f(k*j)} {f(k*j)} 0 0 1 {f(a+k*j*.5)} {f(b-k*j*.86)}' for a, b, k in q for j in (.96, .66))
    return f'<g transform="translate({x} {y}) scale({s})">{g}{R(-140, 6, 280, 34, c, chr(114)+"x="+chr(34)+"17"+chr(34))}{L(arcs, ink, 3)}</g>'


def fire(c, h, w, seed=1):
    r = random.Random(seed); return P(c, *[limb([(x, 0, w * .13), (x + r.uniform(-8, 4), -h * k * .4, w * .12), (x + r.uniform(-4, 12), -h * k * .75, w * .06), (x + r.uniform(-12, 12), -h * k, .6)]) for x, k in [(w * (i / 6 - .5), .55 + .45 * math.sin(math.pi * (i + .5) / 7) * r.uniform(.8, 1.1)) for i in range(7)]])
def altar():
    """The altar of bronze, and the fire that came down from the heavens on it (2 Chronicles 7:1)."""
    b = P('#f8c548', 'M-26 -620L-10 -330L-46 -96H46L10 -330L26 -620Z') + P('#fff3c0', 'M-9 -620L-3 -330L-20 -96H20L3 -330L9 -620Z') + ''.join(P('#e2622a', limb([(k * 20, -100, 9), (k * 40, -190, 13), (k * 18, -300, 6), (k * 24, -420, .6)])) for k in (-1, 1))
    b += R(-90, -74, 180, 74, 'url(#bz)', E_) + R(-98, -86, 196, 14, 'url(#bz)', E_) + ''.join(P(BRONZE, f'M{x-9} -86L{x-13*k} -106L{x+9} -86Z') for x, k in ((-86, 1), (86, -1))) + L('M-90 -40H90M-60 -72V-2M-20 -72V-2M20 -72V-2M60 -72V-2', '#5e3210', 2)
    return b + f'<g transform="translate(0 -84)">{fire("#c9331a", 96, 150)}{fire("#f08a2c", 70, 120, 2)}{fire("#ffe27a", 44, 84, 3)}</g>'
def bull(c='#a9662b', edge='#5e3210'):
    legs = [limb([(x, -34, 9), (x + 2, -16, 6), (x, -2, 6)]) for x in (-34, -20, 20, 34)]
    return P(c, limb([(-40, -52, 13), (-14, -54, 18), (16, -56, 18), (38, -64, 15), (54, -62, 10), (68, -50, 6)]), *legs, limb([(-50, -58, 2.5), (-58, -40, 2), (-56, -22, 3)])) + L('M52 -70Q56 -88 70 -86M48 -70Q42 -84 50 -92', edge, 4) + C(56, -62, 2, edge)
def sea():
    """The molten sea, ten cubits across its lip and five high, on the cattle."""
    b = ''.join(put(bull('#7a4519'), x, -4, .82, k) for x, k in ((-62, -1), (62, 1))) + put(bull(), -74, 6, .95, -1) + put(bull(), 74, 6, .95)
    b += ''.join(f'<g transform="translate({x} 8)">{P(BRONZE, "M-19 -66C-22 -40 -15 -26 -15 0H-4V-20H4V0H15C15 -26 22 -40 19 -66Z")}{P("#c98343", "M-13 -62C-15 -44 -9 -34 -8 -26H8C9 -34 15 -44 13 -62Z")}{L("M-12 -60Q-26 -62 -26 -76M12 -60Q26 -62 26 -76", "#5e3210", 4)}{C(-6, -50, 1.8, INK)}{C(6, -50, 1.8, INK)}{L("M-4 -32H-3M4 -32H3", INK, 2.5)}</g>' for x in (-32, 0, 32))
    b += f'<path d="M-92 -150C-90 -96 -56 -64 0 -64C56 -64 90 -96 92 -150Z" fill="url(#bz)" {E_}/><path d="M-104 -158C-96 -146 -84 -144 -74 -150Q-56 -140 -38 -148Q-18 -140 0 -148Q18 -140 38 -148Q56 -140 74 -150C84 -144 96 -146 104 -158Q0 -172 -104 -158Z" fill="url(#bz)" {E_}/><ellipse cx="0" cy="-158" rx="88" ry="7" fill="#5f9db4"/>'
    return b + ''.join(C(x, y + (x / 92) ** 2 * -14, 3.6, '#f0bd80', f'stroke="{INK}" stroke-width="1"') for y in (-122, -110) for x in range(-72, 73, 12))
def basin():
    """One of the ten bases with its wheels, and its basin."""
    b = R(-40, -74, 80, 46, 'url(#bz)', E_) + R(-32, -67, 64, 32, '#7a4519') + f'<g transform="translate(-14 -36) scale(.3)">{palm(1, "#f0bd80")}</g><g transform="translate(14 -36) scale(.3)">{palm(1, "#f0bd80")}</g>' + R(-14, -92, 28, 18, 'url(#bz)', E_) + f'<path d="M-42 -120C-38 -98 -20 -90 0 -90C20 -90 38 -98 42 -120Z" fill="url(#bz)" {E_}/><ellipse cx="0" cy="-120" rx="42" ry="5" fill="#5f9db4" {E_}/>'
    for x in (-28, 28): b += C(x, -15, 15, 'none', f'stroke="#7a4519" stroke-width="6"') + L(''.join(f'M{x} -15L{x+14*math.cos(a):.1f} {-15+14*math.sin(a):.1f}' for a in [math.tau * i / 8 for i in range(8)]), '#c98343', 3) + C(x, -15, 4, BRONZE)
    return b


def lampstand():
    """Six branches and the middle one, with their cups and blossoms (Exodus 25:31-37); foot at y 0."""
    G = 'url(#gd)'; b = R(-30, -7, 60, 8, GOLD, E_) + P(GOLD, 'M-22 -6L-5 -34H5L22 -6Z') + L('M0 -10V-170', GOLD, 9)
    for i, r in enumerate((26, 50, 74)): b += L(f'M{-r} -164C{-r} {-120+i*18} {-r*.6:.0f} {-104+i*20} 0 {-96+i*22}C{r*.6:.0f} {-104+i*20} {r} {-120+i*18} {r} -164', GOLD, 7) + C(0, -96 + i * 22, 7, LIT)
    for x in (-74, -50, -26, 0, 26, 50, 74): b += P(GOLD, f'M{x-9} -176Q{x} -160 {x+9} -176Z') + P('#ff9b3a', limb([(x, -178, 4.5), (x + 1, -188, 4.5), (x - 1, -204, .5)])) + P('#fff3c0', limb([(x, -178, 2), (x, -186, 2), (x, -194, .4)]))
    return b
def table():
    b = R(-58, -62, 116, 9, GOLD, E_) + R(-52, -53, 104, 9, 'url(#gd)', E_) + ''.join(R(x, -44, 9, 44, 'url(#gd)', E_) for x in (-48, 39)) + L('M-66 -30H66', GOLD, 5)
    return b + ''.join(f'<ellipse cx="{x}" cy="{-67-i*9}" rx="22" ry="6" fill="#d9a566" stroke="#7a4519" stroke-width="2"/>' for x in (-27, 27) for i in range(6))
def incense(): return R(-24, -66, 48, 66, 'url(#gd)', E_) + R(-29, -73, 58, 9, GOLD, E_) + ''.join(P(GOLD, f'M{x-6} -73L{x} -86L{x+6} -73Z') for x in (-22, 22)) + P('#e9dfca', limb([(0, -78, 5), (10, -110, 8), (-6, -150, 9), (12, -196, 10), (0, -240, 1)])).replace('<path', '<path opacity=".7"') + flower(0, -32, 14, OLD)
def wall(x, y, w, h, c=CEDAR):
    """The wall within: cedar carved with palm trees and blossoming flowers, overlaid with gold (1 Kings 6:18, 29)."""
    b = R(x, y, w, h, c); s = h / 150; k = x + 45 * s; i = 0
    while k < x + w: b += (f'<g transform="translate({k:.0f} {y+h-14*s:.0f})"><g>{palm(round(s*1.02,2))}</g></g>' if i % 2 == 0 else flower(round(k), round(y + h * .34), 15 * s) + flower(round(k), round(y + h * .72), 11 * s)); k += 62 * s; i += 1
    return b + R(x, y, w, 7 * s, 'url(#gd)') + R(x, y + h - 9 * s, w, 9 * s, 'url(#gd)')
def curtain(x0, x1, h, seed=2):
    """Violet, purple, crimson and fine linen (2 Chronicles 3:14)."""
    r = random.Random(seed); b = ''; x = x0; cs = (('#43277d', '#2a1658'), ('#7a1f6e', '#4f0f48'), ('#a5182c', '#6d0c1a'), ('#f1e8d6', '#c9bb9d')); i = 0
    while x < x1:
        c, d = cs[i % 4]; w = 46; b += R(x, 0, w + 1, h, c) + f'<path fill="{d}" d="M{x+w*.62:.0f} 0H{x+w+1}V{h}H{x+w*.5:.0f}Q{x+w*.8:.0f} {h*.5:.0f} {x+w*.62:.0f} 0Z"/>'; x += w; i += 1
    g = ''
    for x in range(x0 + 92, x1, 184): g += put(cherub(), x, h * .92, round(h / 620, 2))
    n = round((x1 - x0) / 46); chain = ''.join(f'M{x0+k*46} 26q23 26 46 0' for k in range(n))
    return b + g + R(x0, 0, x1 - x0, 14, 'url(#gd)') + L(chain, GOLD, 4, 'stroke-dasharray="7 5"') + ''.join(C(x0 + k * 46, 30, 8, GOLD) + P(GOLD, f'M{x0+k*46-5} 40L{x0+k*46} 34L{x0+k*46+5} 40V46H{x0+k*46-5}Z') for k in range(n)) + R(x0, h - 12, x1 - x0, 12, 'url(#gd)')


def cherub():
    """One cherub, ten cubits high and ten from wing end to wing end; foot at y 0."""
    G = 'url(#gd)'; b = ''
    for k in (-1, 1):
        for j in range(11):
            t = j / 10; a = -.12 + t * 1.32; n = 158 - 62 * t; q = [(k * 14, -232 + 12 * t, 6), (k * (14 + n * .5 * math.cos(a * .5)), -262 + n * .55 * math.sin(a) + 24 * t, 12 - 3 * t), (k * (n * (math.cos(a) * .62 + .38)), -270 + n * math.sin(a) * 1.02 + 16 * t, 1.5)]
            b += f'<path fill="{(GOLD, "#edc458")[j%2]}" stroke="#6e480c" stroke-width="1.8" d="{limb(q, 3)}"/>'
    b += f'<path fill="{G}" {E_} d="M-17 -246C-30 -190 -22 -120 -34 0H34C22 -120 30 -190 17 -246Z"/>' + L('M-14 -150Q-14 -70 -20 -6M0 -160V-6M14 -150Q14 -70 20 -6M-24 -164Q0 -152 24 -164', '#6e480c', 2.2) + f'<ellipse cx="0" cy="-270" rx="20" ry="25" fill="{G}" {E_}/>' + L('M-20 -272Q0 -300 20 -272', '#6e480c', 2.5)
    return b
def cherubs(): return put(cherub(), -160, 0) + put(cherub(), 160, 0)
def bowed(c):
    """A man on his knees with his face to the ground (2 Chronicles 7:3), facing right."""
    return P(c, limb([(-30, -9, 9), (-26, -26, 14), (-6, -30, 14), (14, -20, 11), (26, -8, 7)]), limb([(-34, -6, 7), (-10, -6, 7), (-4, -5, 5)]), limb([(20, -10, 5), (36, -4, 4), (50, -3, 3)])) + C(30, -9, 8, c)
def covenant():
    """The ark of the covenant with its poles (1 Kings 8:6-9)."""
    b = L('M-106 -26H106', GOLD, 7) + L('M-106 -28H106', LIT, 2) + R(-54, -58, 108, 58, 'url(#gd)', E_) + R(-46, -48, 92, 38, OLD, 'opacity=".5"') + ''.join(flower(x, -29, 13, LIT, OLD) for x in (-28, 0, 28)) + R(-60, -68, 120, 11, 'url(#gd)', E_)
    for k in (-1, 1): b += ''.join(f'<path fill="{GOLD}" stroke="#6e480c" stroke-width="1.4" d="{limb([(k*40, -84+j*3, 3), (k*(26-j*2), -108+j*8, 5), (k*3, -104+j*9, .8)], 3)}"/>' for j in range(3)) + P('url(#gd)', limb([(k * 42, -94, 6), (k * 44, -80, 8), (k * 44, -68, 9)]))
    return b
def smoke(x, y, s, seed, c='#2a1c18'): return cloud(x, y, s, seed, c, '#57402f')
def ruin():
    """The house burned with fire, the pillars broken in pieces."""
    b = f'<g transform="translate(-50 -110)">{fire("#c9331a", 300, 330, 4)}{fire("#f08a2c", 220, 270, 5)}</g>' + f'<path d="M-214 0V-96L-196 -118L-180 -92L-150 -136L-128 -120V-196L-104 -214L-84 -188L-60 -232L-34 -206L-8 -238L18 -200L44 -186V-120L66 -88L88 -110L112 -64V0Z" fill="#57483c" {E_}/>' + L('M-210 -40H108M-210 -76H100M-126 -112H44M-126 -150H44M-126 -184H20M-170 -76V-40M-90 -112V-76M-60 -150V-112M0 -150V-112M60 -76V-40M20 -40V0M-140 -40V0', '#2a1c18', 2)
    b += P('#ff9b3a', 'M-84 0V-112H4V0Z') + f'<g transform="translate(-40 0)">{fire("#c9331a", 130, 96, 6)}{fire("#ffe27a", 80, 60, 7)}</g>' + ''.join(P('#ff9b3a', f'M{x-8} {y}h16v-22h-16Z') for x, y in ((-174, -50), (70, -48)))
    stump = lambda x, h: f'<path d="M{x-17} 0V{-h}L{x-6} {-h-12}L{x+3} {-h+4}L{x+17} {-h-8}V0Z" fill="url(#bz)" {E_}/>' + R(x - 26, -10, 52, 10, 'url(#bz)', E_)
    return b + stump(-120, 70) + stump(40, 38) + f'<g transform="translate(212 2) rotate(-84) scale(.86)"><g transform="translate(0 40)">{pillar()}</g></g>'
