"""The drawings of the tract design "Under the water" (tools/tracts.py, and its QR code in tools/tract_codes.py): a sunny beach of the 1970s, a fin, a fishing
boat with its barrels, and the shark in the deep. Our own drawings, with nothing taken from any film; no swimmer and no blood."""
import math, random
from tract_creatures import P, f, put
from tract_stripes import G
from tract_lanes import R
INK, NAVY, SEA, AQUA, FOAM, SAND, ORANGE, RED, YELLOW, GREY, BELLY, DEEP = '#0b1c2c', '#123a55', '#1f7a8c', '#7cc6c3', '#f7fbf2', '#f3dca6', '#f08a3c', '#d8392b', '#f4c13d', '#5f7f8d', '#dfe9e4', '#06121d'
L = lambda d, c, w, x_='': f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}" {x_}/>'
B = lambda c, d, w=4, e=INK: f'<path fill="{c}" stroke="{e}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" d="{d}"/>'
C = lambda x, y, r, c, x_='': f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{c}" {x_}/>'
DEFS = (G('sk', ((0, '#f08a3c', 1), (.5, '#f7c15e', 1), (1, '#fbe9c4', 1))) + G('un', ((0, '#2f97a3', 1), (.55, '#15536e', 1), (1, '#0b2a40', 1))) + G('dp', ((0, '#0b2a40', 1), (1, '#030a12', 1))) + G('lr', ((0, '#eafff6', .34), (1, '#eafff6', 0))))
def shark(c=GREY, low=BELLY, e=INK, w=5):
    """A great shark swimming left, mouth open; about 470 long, its middle at 0,0."""
    b = B(c, 'M36 34C62 48 78 66 84 84C62 80 34 64 14 38Z', w, e) + B(c, 'M120 -40C134 -58 146 -64 156 -66C152 -52 156 -40 164 -30ZM126 20C136 34 148 42 158 44C152 32 154 22 158 12Z', w, e)
    b += B(c, 'M-216 -14C-176 -46 -90 -66 0 -62C90 -58 150 -30 196 -12C214 -40 236 -70 262 -88C252 -52 244 -22 242 -2C248 20 254 40 256 58C236 46 214 26 198 10C140 30 60 44 -20 42C-70 42 -112 36 -136 24L-196 12Z', w, e)
    b += P(low, 'M-128 24C-80 6 60 14 194 4C140 28 60 41 -20 39C-70 39 -108 34 -128 24Z') + P(DEEP, 'M-196 10C-170 2 -146 -2 -122 2C-128 16 -132 24 -140 34C-160 34 -178 26 -196 10Z') + P('#fff', ''.join(f'M{x} {y}l5 11l6 -12Z' for x, y in ((-190, 9), (-178, 6), (-166, 4), (-154, 2), (-142, 2))) + ''.join(f'M{x} {y}l5 -11l7 9Z' for x, y in ((-180, 23), (-168, 29), (-156, 33), (-146, 33))))
    b += L('M-196 11C-170 2 -146 -2 -122 2C-128 16 -132 26 -140 34C-160 34 -178 26 -196 11Z', e, w * .8) + B(c, 'M-26 -61C-6 -96 22 -122 48 -128C40 -100 46 -76 62 -56Z', w, e) + B(c, 'M-66 28C-58 62 -26 100 14 114C6 82 2 56 -4 36Z', w, e)
    return b + L(''.join(f'M{x} -22q-9 18 -2 36' for x in (-104, -92, -80, -68)), e, 3.5) + C(-150, -22, 7, INK, f'stroke="{FOAM}" stroke-width="2.5"') + L('M-206 -13l9 -3', e, 3)
def fin(c=GREY): return B(c, 'M-60 0C-30 -66 14 -112 62 -124C48 -80 54 -36 74 0Z', 5) + L('M58 -106C46 -72 50 -34 62 -6', '#8fa9b3', 5)
def wave(y, c, seed=0, h=400, a=9, l=92, e=None, x0=-900, x1=1800):
    """A sea from y down to h with a cusped top."""
    k = seed * 37 % l; n = int((x1 - x0) / l) + 2; d = f'M{x0-k} {y}' + ''.join(f'q{l/2:.0f} {2*a} {l} 0' for _ in range(n)); return P(c, d + f'V{h}H{x0-k}Z') + (L(d, e, 4) if e else '')
def brolly(a=RED, b=FOAM, t=-10):
    """A beach umbrella stuck in the sand; its foot at 0,0."""
    s = ''.join(P((a, b)[i % 2], f'M0 -196Q{f(-92+i*36.8)} -178 {f(-92+i*36.8)} -112Q{f(-92+i*36.8+18.4)} -124 {f(-92+(i+1)*36.8)} -112Q{f(-92+(i+1)*36.8)} -178 0 -196Z') for i in range(5))
    return f'<g transform="rotate({t})">' + L('M0 0V-190', INK, 9) + L('M0 0V-190', '#f3e2bd', 4) + s + L('M0 -196C-60 -194 -92 -160 -92 -112' + ''.join('q18.400 -12 36.800 0' for _ in range(5)) + 'C92 -160 60 -194 0 -196M0 -196V-206', INK, 4) + '</g>'
def chair(c=ORANGE):
    """An empty folding chair."""
    return L('M-34 0L22 -52M30 0L-30 -50L-46 -96', INK, 8) + L('M-34 0L22 -52M30 0L-30 -50L-46 -96', '#c98f4e', 4) + B(c, 'M-50 -98L-32 -48L26 -54L22 -62L-24 -58L-42 -102Z', 4)
def gull(s=1): return L('M-34 -6Q-18 -24 0 0Q18 -24 34 -6', INK, 7) + L('M-34 -6Q-18 -24 0 0Q18 -24 34 -6', FOAM, 3)
def tower():
    """A lifeguard's high seat, with nobody in it, and a red flag."""
    return L('M-44 0L-26 -150M44 0L26 -150M-38 -44H38M-33 -88H33M-30 -120H30', INK, 11) + L('M-44 0L-26 -150M44 0L26 -150M-38 -44H38M-33 -88H33M-30 -120H30', FOAM, 6) + B(FOAM, 'M-40 -150H40V-164H-40ZM-34 -164V-214H-22V-164Z') + L('M32 -164V-270', INK, 6) + B(RED, 'M34 -268C56 -280 70 -258 96 -268C90 -254 92 -244 98 -232C72 -224 56 -244 34 -232Z')
def boat():
    """An old fishing boat, 330 long, its waterline at 0; barrels on deck."""
    b = L('M-20 -96V-250M-20 -240L112 -78M-20 -240L-146 -66M96 -90V-160', INK, 5) + L('M-34 -206H-6', INK, 6) + B(FOAM, 'M-62 -72V-140H52V-72Z') + B(RED, 'M-72 -140H62V-152H-72Z') + B('#8fd0d4', 'M-50 -128H-20V-98H-50ZM-8 -128H22V-98H-8Z') + ''.join(put(barrel(), x, -56, .52) for x in (76, 104, 132))
    return b + B(NAVY, 'M-190 -84C-150 -70 60 -62 172 -74L156 8H-138C-160 -20 -178 -54 -190 -84Z') + L('M-182 -66C-140 -52 60 -46 168 -58', RED, 8) + L('M-190 -84V-104M-150 -76V-98M-110 -70V-92M-190 -104C-160 -98 -130 -94 -108 -92', INK, 4)
def barrel(c=YELLOW):
    return B(c, 'M-27 0C-34 -26 -34 -54 -27 -80H27C34 -54 34 -26 27 0Z') + L('M-32 -24H32M-32 -56H32', INK, 5) + L('M-14 -72V-10', '#ffe9a0', 7)
def fish(c=YELLOW): return B(c, 'M-24 0C-12 -15 12 -13 22 0L38 -12V12L22 0C12 13 -12 15 -24 0Z', 3) + C(-13, -3, 2.6, INK)
def school(seed, n, x0, x1, y0, y1, cs=(YELLOW, ORANGE, AQUA)):
    q = random.Random(seed); return ''.join(put(fish(q.choice(cs)), q.randint(x0, x1), q.randint(y0, y1), q.uniform(.5, .9)) for _ in range(n))
def rays_(y=-10): return ''.join(P('url(#lr)', f'M{x} {y}H{x+w}L{x+w*2-120} 400H{x-190}Z') for x, w in ((-820, 70), (-560, 40), (-300, 90), (-40, 46), (190, 84), (420, 40), (640, 92), (900, 50), (1140, 88), (1420, 50), (1640, 70)))
def bubbles(seed, n, h=340, x0=-890, x1=1790):
    q = random.Random(seed); return ''.join(C(q.randint(x0, x1), q.randint(10, h), q.choice((3, 4, 6, 9)), 'none', 'stroke="#bfe9e4" stroke-width="2" opacity=".7"') for _ in range(n))
def weed(c='#0b3b46', h=90): return L(f'M0 6C-18 {-h*.3:.0f} 18 {-h*.6:.0f} 0 {-h}M10 6C26 {-h*.25:.0f} 0 {-h*.45:.0f} 18 {-h*.7:.0f}M-10 6C-26 {-h*.2:.0f} -6 {-h*.4:.0f} -22 {-h*.6:.0f}', c, 9)
def sun(x, y, r): return ''.join(C(x, y, r + k * 26, YELLOW, f'opacity="{.5-k*.13:.2f}"') for k in (3, 2, 1)) + C(x, y, r, '#fff3c4')
def beach():
    """An empty beach under umbrellas; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#sk)') + sun(640, 96, 44) + wave(150, SEA, 1) + wave(172, '#3a9aa3', 4) + wave(192, AQUA, 2, e=FOAM) + P(SAND, 'M-900 232Q-300 200 450 224T1800 214V342H-900Z') + L('M-900 232Q-300 200 450 224T1800 214', FOAM, 8) + put(fin(), 300, 172, .4)
    b += ''.join(put(gull(), x, y, s) for x, y, s in ((180, 60, .8), (260, 92, .6), (850, 70, .7), (-160, 60, .7), (1180, 90, .8)))
    return b + ''.join(put(o, x, y, s) for o, x, y, s in ((brolly(), 176, 312, .92), (chair(), 262, 318, .9), (tower(), 452, 306, .78), (brolly(NAVY, YELLOW, 8), 690, 316, .95), (chair(RED), 604, 322, .9), (brolly(ORANGE, FOAM, -6), -110, 312, .92), (brolly(YELLOW, RED, 9), 1010, 312, .92), (chair(NAVY), 1110, 320, .9), (brolly(RED, FOAM, -8), 1330, 316, .95), (brolly(NAVY, FOAM, 6), -420, 316, .95), (chair(), -300, 320, .9), (brolly(ORANGE, YELLOW, 6), -700, 312, .92), (brolly(ORANGE, NAVY, 6), 1620, 312, .92)))
def below():
    """The sea with light in it, small fish turning away, and the shark; 340 high."""
    return R(-900, 0, 2700, 342, 'url(#un)') + rays_() + bubbles(4, 46) + school(3, 16, -20, 190, 50, 290) + school(5, 26, -880, -60, 40, 300) + school(9, 26, 1010, 1780, 40, 300) + put(shark(), 560, 176, 1.12) + ''.join(put(weed(), x, 342, .8 + (x % 5) * .1) for x in range(-880, 1800, 97))
def out():
    """The fishing boat on the open sea at evening, three barrels in its wake; 340 high."""
    b = R(-900, 0, 2700, 342, 'url(#sk)') + sun(200, 176, 50) + wave(196, NAVY, 3) + put(boat(), 560, 232, 1) + wave(226, '#1a5a73', 1) + wave(262, SEA, 5, e='#8fd0d4')
    return b + ''.join(put(f'<g transform="rotate({a})">{barrel()}</g>', x, 296, .62) for x, a in ((120, -28), (216, 20), (312, -14), (-300, 24), (1180, -20))) + wave(294, '#15536e', 2, e='#7cc6c3') + ''.join(put(gull(), x, y, .8) for x, y in ((330, 60), (400, 88), (860, 70), (-220, 70), (1240, 60)))
def deep():
    """The deep, almost black, and the shark coming out of it; 340 high."""
    return R(-900, 0, 2700, 342, 'url(#dp)') + bubbles(8, 34) + put(shark('#1c3b4e', '#3f6273', '#030a12', 5), 640, 176, 1.5) + put(shark('#10293a', '#1c3b4e', '#030a12', 5), -470, 150, .9) + put(shark('#10293a', '#1c3b4e', '#030a12', 5), 1340, 190, .9, -1)
def floats():
    """Yellow barrels in a line on the water; 180 high."""
    return R(-900, 0, 2700, 182, AQUA) + wave(56, '#4fadb0', 2) + ''.join(put(f'<g transform="rotate({(x*7)%31-15})">{barrel()}</g>', x, 128, .95) for x in range(-830, 1800, 190)) + wave(104, SEA, 1, e=FOAM) + wave(140, '#15536e', 3)
def gulls():
    return R(-900, 0, 2700, 182, '#2f97a3') + wave(120, SEA, 3, e=FOAM) + put(fin(), 440, 140, .95) + put(fin(), -340, 140, .7) + put(fin(), 1240, 140, .8) + wave(134, '#15536e', 1, e=AQUA) + ''.join(put(gull(), x, 30 + (x * 13) % 46, .7 + (x % 3) * .2) for x in range(-860, 1800, 118))
def chase():
    """Three barrels dragged under on their ropes by something ahead; 340 high."""
    b = R(-900, 0, 2700, 342, '#1f7a8c') + rays_() + bubbles(6, 60)
    for x, y, a in ((420, 120, 62), (560, 190, 70), (720, 130, 58), (-420, 170, 64), (1180, 150, 66), (1360, 210, 70)): b += L(f'M{x-30} {y}Q{x-190} {y-30} {x-330} {y+66}', '#f3dca6', 4) + put(f'<g transform="rotate({a}) translate(0 40)">{barrel()}</g>', x, y, .92) + ''.join(C(x + 46 + i * 22, y - 22 + (i * 17) % 40, 5 + i % 3 * 3, 'none', 'stroke="#d8f5ec" stroke-width="3"') for i in range(4))
    return b + put(shark('#17647a', '#17647a', '#17647a', 1), 40, 214, .8) + school(13, 20, 800, 1100, 40, 300) + school(15, 16, -860, -600, 40, 300)
def wreck():
    """The sea floor: a broken boat, an anchor, chairs and an umbrella carried down; 340 high."""
    b = R(-900, 0, 2700, 342, '#0f3f57') + bubbles(12, 40) + P('#0b3046', 'M-900 270Q-600 220 -300 262T300 240T900 262T1800 236V342H-900Z')
    for x in (420, -460, 1300): b += f'<g transform="translate({x} 286) rotate(-13)">' + B('#1a4a5e', 'M-190 -84C-150 -70 60 -62 172 -74L156 40H-138C-160 0 -178 -44 -190 -84Z') + B('#06202f', 'M-70 -30L-40 -50L-20 -20L16 -44L34 -6L10 26L-30 18L-60 30Z') + L('M-20 -66V-190L30 -168M-178 -60C-140 -48 60 -42 166 -54', '#06202f', 7) + '</g>'
    b += ''.join(L(f'M{x} 296V190M{x-26} 212H{x+26}M{x-46} 256C{x-40} 290 {x-16} 300 {x} 298C{x+16} 300 {x+40} 290 {x+46} 256M{x-56} 266L{x-46} 254L{x-34} 264M{x+34} 264L{x+46} 254L{x+56} 266', c, w) + C(x, 178, 12, 'none', f'stroke="{c}" stroke-width="{w}"') for x in (720, 60, -780, 1040) for c, w in ((DEEP, 15), ('#5f93a3', 7)))
    return b + P('#0a2638', 'M-900 306Q-500 280 -100 304T700 296T1800 300V342H-900Z') + ''.join(put(weed('#1d6a72'), x, 342, .8 + (x % 5) * .12) for x in range(-880, 1800, 122)) + school(21, 14, 160, 330, 60, 170, ('#c9923a', '#4f97a3'))
def minnows(): return R(-900, 0, 2700, 182, '#3a9aa3') + rays_() + ''.join(put(fish((YELLOW, ORANGE, FOAM)[i % 3]), -880 + i * 34 + (i * 11) % 13, 92 + 52 * math.sin(i * .47) + (i * 29) % 34 - 17, .9) for i in range(79))
def gloom(): return R(-900, 0, 2700, 182, '#0b2a40') + bubbles(17, 40, 180) + ''.join(put(shark('#123a55', '#1a4a68', '#071b2a', 5), x, 92, .5, k) for x, k in ((450, 1), (180, 1), (740, 1), (-120, 1), (-420, 1), (1040, 1), (1340, 1), (1640, 1), (-720, 1)))
