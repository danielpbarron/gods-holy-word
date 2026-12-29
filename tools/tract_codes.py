"""The QR codes on docs/tracts/ (qr.png in each design's folder, docs/tract/<name>/): a 1428x3360 picture in the style of its own tract, for people to
keep on their phones (Daniel 2026-12-26). Beside it goes a small copy for the list page, qr-small.jpg. It fills a phone's screen: whatever the screen's shape, only background is cut off. Run by hand, not by cachebust.py:
    python3 tools/tract_codes.py            draws all of them
    python3 tools/tract_codes.py poster     draws the ones named
    ... --to FOLDER                         writes <name>.png there instead
The addresses in the codes must never change. Every code is read back with two programs, small, blurred, tilted and dimmed; the
script stops if the first can't read one. A new design needs its fonts in FONT and a function named after it in DRAW; keep every
dark square well darker than its background, and leave a plain margin of four squares around the code.
Coordinates: the picture runs from x 5 to 1195 and y -700 to 2100, as tall for its width as the tallest phones (2.35 to 1), so that
it leaves no empty bands above and below (Daniel 2026-12-26). A phone of the old 16:9 shape shows y -358 to 1758 when it is
filled, a tablet y -93 to 1493: the title, the code and the address stay inside those. On a lock screen the title and the code
must fit between the clock and the player that shows while something plays (measured on Daniel's iPhone 2026-12-26): the clock
ends about y -100, or y -20 if the phone centers the picture, and the player runs from about y 1070 to 1530. So the title stays
within y -20 to 180 and the code within y 255 to 1025; the address and the rest sit below, behind the player. The two buttons at
the bottom are at about y 1580 to 1750.
Needs: pip install pillow segno zxing-cpp opencv-python-headless, the node Playwright, and Google Fonts."""
import json, os, random, re, subprocess, sys
D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'tract'))
OUT = None
file = lambda name: f'{OUT}/{name}.png' if OUT else f'{D}/{name}/qr.png'
address = lambda name: f'https://holygods.org/tract/{name}/'


def load(url):
    global M, N, FINDERS
    import segno
    M = [list(map(bool, r)) for r in segno.make(url, error='h', micro=False).matrix]
    N = len(M); FINDERS = [(0, 0), (N - 7, 0), (0, N - 7)]


def P(x, y, pts):  # template with {} coordinates in modules, relative to x,y
    return re.sub(r'(-?[\d.]+),(-?[\d.]+)', lambda m: f'{(x+float(m[1]))*10:.1f},{(y+float(m[2]))*10:.1f}', pts)
def finder_at(r, c): return (r < 7 and (c < 7 or c >= N - 7)) or (r >= N - 7 and c < 7)
# the corner squares drawn like a closed (final) mem, with a pen-square inside
MEM = ('M-0.25,-0.3 C0.3,0.15 1.2,0.02 2,0.02 L5.9,0 Q7.05,0 7,1.1 L6.95,5.8 Q6.95,7 5.9,7 L1,7 Q0.02,7 0.05,6 L0.08,1.3 Q0.05,0.5 -0.25,-0.3 Z '
       'M1.05,1.2 L1.02,5.6 Q1,6 1.4,6 L5.5,6 Q5.98,6 5.98,5.5 L6,1.4 Q6,1.02 5.6,1.02 L1.7,1.05 Q1.2,1.05 1.05,1.2 Z')
CORE = 'M1.85,1.8 C2.4,2.12 3.2,2 4.3,2 Q5.05,2 5.02,2.8 L4.98,4.4 Q4.95,5.02 4.3,5.02 L2.6,5 Q1.98,5 2,4.3 L2.05,2.8 Q2.05,2.2 1.85,1.8 Z'

def dark(r, c, skip): return 0 <= r < N and 0 <= c < N and M[r][c] and not finder_at(r, c) and not skip(r, c)
def finders(): return ' '.join(P(x, y, MEM) + ' ' + P(x, y, CORE) for x, y in FINDERS)
def strokes(skip=lambda r, c: False):
    """Runs of squares become pen strokes: broad roofs with a raised left tip, and tapering legs."""
    rnd = random.Random(7); out = []; j = lambda a=.05: rnd.uniform(-a, a)
    D = lambda r, c: dark(r, c, skip)
    for r in range(N):
        c = 0
        while c < N:
            if not D(r, c): c += 1; continue
            e = c
            while D(r, e): e += 1
            n = e - c
            if n > 1:
                out.append(P(c, r, f'M{-.1+j()},{-.16+j()} C{.25},{.12} {n*.45:.2f},{.1+j()} {n-.45:.2f},{.02+j(.03)} Q{n+.06:.2f},{0} {n+.02:.2f},{.42} '
                                  f'Q{n:.2f},{.9} {n-.35:.2f},{.93+j(.04)} L{.42},{.95+j(.04)} Q{.12},{.92} {.08},{.55} Q{.04},{.2} {-.1},{-.16} Z'))
            c = e
    for c in range(N):
        r = 0
        while r < N:
            if not D(r, c): r += 1; continue
            e = r
            while D(e, c): e += 1
            n = e - r; side = D(r, c - 1) or D(r, c + 1)
            if n > 1:
                out.append(P(c, r, f'M{-.1+j()},{-.14+j()} Q{.4},{.12} {.75},{.02} Q{1.02},{.02} {.98},{.4} L{.93+j(.03)},{n-.5:.2f} '
                                  f'Q{.9},{n-.1:.2f} {.45+j()},{n+.08:.2f} Q{.2},{n-.05:.2f} {.13},{n-.4:.2f} L{.1+j(.03)},{.6} Q{.08},{.2} {-.1},{-.14} Z'))
            elif not side:  # a lone square: a yod
                out.append(P(c, r, f'M{-.08+j()},{-.14+j()} Q{.3},{.1} {.7},{.03} Q{1.04},{.02} {1.0},{.42} Q{.97},{.8} {.5+j()},{1.06} Q{.5},{.86} {.24},{.84} Q{.02},{.8} {.05},{.4} Q{.04},{.1} {-.08},{-.14} Z'))
            r = e
    for r in range(N - 1):  # ink fills the middle of solid blocks
        for c in range(N - 1):
            if D(r, c) and D(r, c + 1) and D(r + 1, c) and D(r + 1, c + 1): out.append(P(c, r, 'M0.5,0.5 L1.5,0.5 L1.5,1.5 L0.5,1.5 Z'))
    return ' '.join(out)


X, Y, W, H = 5, -700, 1190, 2800
ALL = f'x="{X}" y="{Y}" width="{W}" height="{H}"'
FONT = {'poster': 'Anton&family=Archivo:wght@500;800', 'mountain': 'Grenze:wght@700;900', 'scroll': 'Frank+Ruhl+Libre:wght@500;700;900',
        'cards': 'Archivo:wdth,wght@100..125,400..900', 'list': 'Hanken+Grotesk:wght@600;800', 'newspaper': 'Playfair+Display:wght@900&family=Source+Serif+4:ital,opsz,wght@1,8..60,600',
        'stone': 'Cinzel:wght@700;900', 'road': 'Overpass:wght@700;900', 'neon': 'Tilt+Neon', 'letter': 'Permanent+Marker&family=Kalam:wght@700',
        'chat': 'Inter:wght@500;600;800', 'comic': 'Bangers', 'blocks': 'Jersey+15', 'portal': 'Rubik+Wet+Paint&family=Slackey',
        'dinosaurs': 'Rammetto+One&family=Bree+Serif', 'horses': 'Bellefair', 'spy': 'Saira+Stencil+One&family=Special+Elite', 'stage': 'Black+Han+Sans&family=Do+Hyeon',
        'revelation': 'Germania+One&family=EB+Garamond:wght@800',
        'ark': 'Alfa+Slab+One&family=Vollkorn:wght@800', 'temple': 'Gloock&family=Crimson+Pro:wght@800', 'wilderness': 'Rakkas&family=Cabin:wght@700', 'sodom': 'Rubik+Dirt&family=Barlow+Condensed:wght@800',
        'eden': 'Elsie+Swash+Caps:wght@900&family=Alegreya:wght@800',
        'babel': 'Saira+Stencil+One&family=IBM+Plex+Sans:wght@700',
        'goliath': 'Londrina+Solid:wght@900&family=Karla:wght@800',
        'spirits': 'Cinzel:wght@900&family=Gentium+Book+Plus:wght@700',
        'ezekiel10': 'Limelight&family=Spectral:wght@800',
        'code': 'Share+Tech+Mono&family=JetBrains+Mono:wght@800',
        'soap': 'Bowlby+One&family=Courier+Prime:wght@700',
        'masks': 'Abril+Fatface&family=Cormorant+Garamond:wght@700',
        'noir': 'Righteous&family=Libre+Caslon+Text:wght@700',
        'clock': 'Russo+One&family=Chakra+Petch:wght@700',
        'bats': 'Germania+One&family=Grenze:wght@800',
        'stripes': 'Londrina+Solid:wght@900&family=Bitter:wght@800',
        'lanes': 'Shrikhand&family=Jost:wght@700',
        'ducts': 'Saira+Stencil+One&family=Zilla+Slab:wght@700',
        'desert': 'Knewave&family=Sansita:wght@800',
        'slime': 'Bungee&family=Chivo:wght@800',
        'circus': 'Rye&family=Old+Standard+TT:wght@700',
        'shark': 'Bowlby+One&family=Karla:wght@800',
        'sword': 'Big+Shoulders+Display:wght@900&family=Barlow:wght@700',
        'submarine': 'Jost:wght@600;900',
        'swing': 'Bangers&family=Nunito:wght@800',
        'garland': 'Grenze+Gotisch:wght@900&family=Alegreya+Sans:wght@800',
        'camp': 'Caprasimo&family=Alegreya:wght@700',
        'coin': 'Rokkitt:wght@900&family=Libre+Franklin:wght@700',
        'radio': 'Rye&family=Vollkorn:wght@700',
        'ward': 'Archivo+Black&family=Archivo:wght@700',
        'arcade': 'Press+Start+2P&family=Chakra+Petch:wght@700',
        'diner': 'Bowlby+One&family=Figtree:wght@800',
        'levels': 'Saira+Stencil+One&family=Saira:wght@700',
        'camper': 'Bungee&family=Rubik:wght@700',
        'midnight': 'Antonio:wght@700&family=Barlow+Semi+Condensed:wght@700',
        'toon': 'Chango&family=Comic+Neue:wght@700',
        'jerusalem': 'Suez+One&family=David+Libre:wght@700',
        'daniel7': 'Uncial+Antiqua&family=Alegreya:wght@700',
        'daniel2': 'Cinzel:wght@900&family=Spectral:wght@700',
        'redsea': 'Yeseva+One&family=Mulish:wght@800',
        'writing': 'Marcellus+SC&family=Crimson+Text:wght@700',
        'carmel': 'Passion+One:wght@900&family=Asap:wght@800',
        'plagues': 'Metamorphous&family=Gelasio:wght@700',
        'passover': 'Chonburi&family=Nunito+Sans:wght@800',
        'bush': 'Almendra:wght@700&family=Lora:wght@700',
        'sinai': 'League+Gothic&family=PT+Serif:wght@700',
        'korah': 'Sigmar+One&family=Hind:wght@700',
        'serpent': 'Kumar+One&family=Mukta:wght@800',
        'jericho': 'Bevan&family=Cabin:wght@700',
        'sunstill': 'Poppins:wght@600;800',
        'samson': 'Caesar+Dressing&family=Cardo:wght@700',
        'assyria': 'Forum&family=Sorts+Mill+Goudy',
        'furnace': 'Oxanium:wght@800&family=Exo+2:wght@400;700',
        'bones': 'Oswald:wght@700&family=Roboto+Condensed:wght@400;700',
        'jonah': 'IM+Fell+DW+Pica+SC&family=IM+Fell+DW+Pica',
        'crucifixion': 'Cormorant+SC:wght@700&family=EB+Garamond:wght@400;700',
        'tomb': 'Philosopher:wght@400;700',
        'ananias': 'Playfair+Display+SC:wght@900&family=Libre+Caslon+Text:wght@400;700',
        'whitethrone': 'Bodoni+Moda:opsz,wght@6..96,900&family=Newsreader:opsz,wght@6..72,400;6..72,700'}
on = lambda r, c: dark(r, c, lambda r, c: False)
cells = lambda: [(r, c) for r in range(N) for c in range(N) if on(r, c)]
def place(x, y, size, inner):  # the code's modules are 10 units; size is without the margin
    return f'<g transform="translate({x} {y}) scale({size/(N*10):.5f})">{inner}</g>'
def text(x, y, size, fam, wt, fill, s, extra=''):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{wt}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'
sq = lambda r, c, o=.15: f'M{c*10-o},{r*10-o}h{10+2*o}v{10+2*o}h-{10+2*o}z'
RING = lambda x, y: f'M{x*10},{y*10}h70v70h-70z M{x*10+10},{y*10+10}v50h50v-50z'
SQUARE = lambda x, y: f'M{x*10+20},{y*10+20}h30v30h-30z'
rings = lambda: ' '.join(RING(*f) for f in FINDERS)
cores = lambda: ' '.join(SQUARE(*f) for f in FINDERS)
def runs():
    for r in range(N):
        c = 0
        while c < N:
            if not on(r, c): c += 1; continue
            e = c
            while on(r, e): e += 1
            yield r, c, e - c; c = e
addr = lambda n: f'holygods.org/tract/{n}'

def poster():
    band = lambda y, h, col: f'<rect x="{X}" y="{y}" width="{W}" height="{h}" fill="{col}"/>'
    fit = lambda y, size, wide, col, s: text(56, y, size, 'Anton', 400, col, s, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b = band(Y, 895, '#e10600') + band(195, 885, '#fff') + band(1080, 120, '#000') + fit(160, 203, 1088, '#000', 'JESUS KILLS!')
    b += place(220, 264, 760, f'<path d="{" ".join(sq(r,c) for r,c in cells())}"/><path fill-rule="evenodd" d="{rings()}"/><path fill="#e10600" d="{cores()}"/>')
    b += text(600, 1157, 46, 'Archivo', 800, '#fff', addr('poster'), 'text-anchor="middle"')
    # the tract's next blocks
    return b + band(1200, 900, '#e10600') + fit(1385, 170, 1088, '#000', 'REPENT BEFORE') + fit(1619, 230, 1088, '#000', "IT'S TOO LATE!")

def mountain():
    s = open(D + '/mountain/index.html').read(); i = s.index('<svg class="scene'); sc = s[i:s.index('</svg>', i) + 6]
    b = sc.replace('<svg class="scene" viewBox="0 0 1200 1000"', '<svg x="-200" y="-700" width="1600" height="2800" viewBox="0 0 1200 1000"').replace('xMidYMax slice', 'none')
    b += ('<defs><linearGradient id="pan" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff6d8"/><stop offset=".55" stop-color="#ffe08a"/><stop offset="1" stop-color="#ffb84a"/></linearGradient>'
          f'<linearGradient id="ink" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="0" y2="{N*10}"><stop offset="0" stop-color="#0b1020"/><stop offset=".55" stop-color="#2a1218"/><stop offset="1" stop-color="#5c0d04"/></linearGradient>'
          '<filter id="gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="38"/></filter></defs>')
    b = re.sub(r'<g class="bolt">.*?</g>', '', b, flags=re.S)
    bolt = 'M30 0L-14 118L10 112L-34 236L-8 228L-46 372L44 196L16 204L58 92L30 98L62 0Z'
    b += f'<g fill="#fff6d8"><path d="{bolt}" transform="translate(150 -330) scale(1.5 1.25)"/><path d="{bolt}" transform="translate(1010 -420) scale(1.7 1.5)"/></g>'
    rnd = random.Random(5); L, R, top, bot = 150, 1050, 245, 1090
    def fire(out, up, step, col):  # one burning shape: tongues along the top, and up both sides
        q = f'M{L-out*.4:.0f},{bot}'; y = bot; x = L - out * .3
        while y - step * 1.25 > top - out * .3:  # left side, going up
            e = y - step * rnd.uniform(1, 1.3); t = out * rnd.uniform(.75, 1.2)
            q += f' C{x-t*.9:.0f},{y-step*.25:.0f} {x-t*.55:.0f},{e+step*.35:.0f} {x-t:.0f},{e-step*.45:.0f} C{x-t*.3:.0f},{e-step*.1:.0f} {x+4:.0f},{e+step*.12:.0f} {x:.0f},{e:.0f}'; y = e
        x = L - out * .3; end = R + out * .3; n = round((end - x) / step); w = (end - x) / n; y = top - out * .3
        q += f' L{x:.0f},{y:.0f}'
        for i in range(n):
            t = up * rnd.uniform(.6, 1.15); m = x + w * rnd.uniform(.3, .75)
            q += f' C{x-w*.12:.0f},{y-t*.4:.0f} {m+w*.05:.0f},{y-t*.5:.0f} {m:.0f},{y-t:.0f} C{m+w*.3:.0f},{y-t*.6:.0f} {x+w*1.15:.0f},{y-t*.35:.0f} {x+w:.0f},{y:.0f}'; x += w
        x = end
        while y + step * 1.25 < bot:  # right side, going down
            e = y + step * rnd.uniform(1, 1.3); t = out * rnd.uniform(.75, 1.2)
            q += f' C{x+4:.0f},{y+step*.12:.0f} {x+t*.3:.0f},{y-step*.1:.0f} {x+t:.0f},{y-step*.45:.0f} C{x+t*.55:.0f},{y+step*.35:.0f} {x+t*.9:.0f},{e-step*.25:.0f} {x:.0f},{e:.0f}'; y = e
        return f'<path fill="{col}" d="{q} L{R+out*.4:.0f},{bot}Z"/>'
    b += f'<rect x="{L-40}" y="{top-60}" width="{R-L+80}" height="{bot-top+60}" rx="80" fill="#ff5a0c" filter="url(#gl)" opacity=".8"/>'
    b += fire(62, 95, 150, '#f2590c') + fire(40, 66, 118, '#ff9a1c') + fire(14, 34, 90, 'url(#pan)')
    # the mountain top in front of the fire
    b += ('<g transform="translate(0 -245)"><path fill="#1a0d11" d="M-200,2400 V1560 L-120,1500 L-40,1470 L40,1390 L118,1310 L205,1296 L300,1322 L390,1304 L505,1328 L640,1306 L742,1324 L850,1300 L960,1318 L1070,1302 L1150,1380 L1230,1452 L1320,1480 L1400,1540 V2400Z"/>'
          '<path fill="#7d2412" d="M850,1300 L960,1318 L1070,1302 L1150,1380 L1230,1452 L1320,1480 L1400,1540 V1590 L1290,1530 L1180,1500 L1110,1430 L1040,1420 L980,1350 L930,1366Z"/>'
          '<path fill="#2b1610" d="M-200,2400 V1760 L-90,1800 L30,1744 L160,1790 L300,1752 L420,1800 L560,1758 L700,1806 L840,1748 L980,1796 L1100,1750 L1240,1802 L1400,1746 V2400Z"/>'
          '<path fill="#5c0d04" d="M-200,2400 V1960 L-60,1918 L90,1968 L240,1926 L380,1976 L540,1930 L690,1974 L850,1922 L1000,1970 L1150,1928 L1290,1972 L1400,1930 V2400Z"/></g>')
    # rough-hewn blocks of rock: each square a slightly uneven four-sided stone
    j = lambda: rnd.uniform(-.9, .9)
    d = ' '.join(f'M{c*10-.4+j():.1f},{r*10-.4+j():.1f} L{c*10+10.4+j():.1f},{r*10-.4+j():.1f} L{c*10+10.4+j():.1f},{r*10+10.4+j():.1f} L{c*10-.4+j():.1f},{r*10+10.4+j():.1f}Z' for r, c in cells())
    b += place(236, 291, 728, f'<path fill="url(#ink)" d="{d}"/><path fill="url(#ink)" fill-rule="evenodd" d="{rings()}"/><path fill="#8a1504" d="{cores()}"/>')
    b += text(600, 145, 250, 'Grenze', 900, '#fff', 'JESUS KILLS!', 'text-anchor="middle" textLength="1080" lengthAdjust="spacingAndGlyphs" style="filter:drop-shadow(0 6px 14px #000a)"')
    return b + text(600, 1198, 50, 'Grenze', 700, '#ffe08a', addr('mountain'), 'text-anchor="middle"') + ''.join(text(600, y, 118, 'Grenze', 900, '#ffb347', t, 'text-anchor="middle"') for y, t in ((1360, 'REPENT BEFORE'), (1462, "IT'S TOO LATE!")))

def scroll():
    b = '''<defs><linearGradient id="rod" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3a1d0c"/><stop offset=".32" stop-color="#a4683a"/><stop offset=".44" stop-color="#d19a62"/><stop offset=".72" stop-color="#7c4722"/><stop offset="1" stop-color="#2d1508"/></linearGradient>
<linearGradient id="edge" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#7a4a1a" stop-opacity=".55"/><stop offset=".06" stop-color="#7a4a1a" stop-opacity="0"/><stop offset=".94" stop-color="#7a4a1a" stop-opacity="0"/><stop offset="1" stop-color="#7a4a1a" stop-opacity=".55"/></linearGradient>
<filter id="n" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".006 .015" numOctaves="5" seed="8"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .26 0 0 0 0 .08 0 0 0 .9 -.28"/></filter></defs>'''
    b += f'<rect {ALL} fill="#1d120b"/>' + ''.join(f'<rect x="62" y="-560" width="1076" height="2520" {k}/>' for k in ('fill="#ecd8ac"', 'filter="url(#n)" opacity=".5"', 'fill="url(#edge)"'))
    for y in (-640, 1920):
        b += f'<rect x="16" y="{y}" width="1168" height="112" rx="20" fill="url(#rod)"/>' + ''.join(f'<rect x="{x}" y="{y-14}" width="58" height="140" rx="16" fill="url(#rod)"/>' for x in (44, 1098))
    b += text(600, 146, 152, 'Frank Ruhl Libre', 900, '#8f1d0f', 'JESUS KILLS!', 'text-anchor="middle"')
    b += text(600, 1440, 320, 'Frank Ruhl Libre', 700, '#160b05', 'יְהוֹשֻׁעַ', 'text-anchor="middle"')
    core = ' '.join(P(x, y, CORE) for x, y in FINDERS); mem = ' '.join(P(x, y, MEM) for x, y in FINDERS)
    b += place(220, 256, 760, f'<g fill="#1d1008"><path fill-rule="evenodd" d="{mem}"/><path d="{strokes()}"/></g><path fill="#8f1d0f" d="{core}"/>')
    return b + text(600, 1115, 46, 'Frank Ruhl Libre', 700, '#4f3018', addr('scroll'), 'text-anchor="middle"')

def cards():
    # a stack of the tract's cards: the code runs down across four of them
    x, y, s = 220, 262, 760; m = s / N
    cuts = [0, 11, 19, N - 7, N]; pal = [('#ffd9cf', '#5b0f1a'), ('#f2b705', '#1a1200'), ('#e8f4ff', '#0d3b66'), ('#9fe0d0', '#06302b')]
    b = f'<rect {ALL} fill="#5b0f1a"/>'
    for y0, y1, bg, fg, head in ((Y, -430, '#06302b', '', ()), (-430, -190, '#ff5a36', '', ()), (1200, 1490, '#1f1147', '#f3c6ff', ('REPENT BEFORE', "IT'S TOO LATE!")), (1490, 1790, '#ff5a36', '#1c0500', ('JESUS (GOD) IS', 'TO BE FEARED')), (1790, 2100, '#f2b705', '#1a1200', ('JESUS HATES', 'PEOPLE'))):
        b += f'<rect x="{X}" y="{y0}" width="{W}" height="{y1-y0}" fill="{bg}"/>' + ''.join(text(60, y0 + 128 + 100*i, 98, 'Archivo', 900, fg, t, 'letter-spacing="-2" style="font-stretch:125%"') for i, t in enumerate(head))
    b += text(60, 140, 140, 'Archivo', 900, '#ffd9cf', 'JESUS KILLS!', 'textLength="1080" lengthAdjust="spacingAndGlyphs" style="font-stretch:125%"')
    b += '<defs>'; top = []
    for i, (bg, _) in enumerate(pal):
        a = 195 if i == 0 else y + cuts[i] * m; z = 1080 if i == 3 else y + cuts[i+1] * m; top.append((a, z, bg))
        b += f'<clipPath id="c{i}"><rect x="0" y="{cuts[i]*10}" width="{N*10}" height="{(cuts[i+1]-cuts[i])*10}"/></clipPath>'
    b += '</defs>' + ''.join(f'<rect x="{X}" y="{a:.2f}" width="{W}" height="{z-a+1:.2f}" fill="{bg}"/>' for a, z, bg in top)
    d = ' '.join(sq(r, c) for r, c in cells())
    rr = ' '.join(f'M{X*10+12},{Y*10}h46a12,12 0 0 1 12,12v46a12,12 0 0 1 -12,12h-46a12,12 0 0 1 -12,-12v-46a12,12 0 0 1 12,-12z M{X*10+14},{Y*10+10}a4,4 0 0 0 -4,4v42a4,4 0 0 0 4,4h42a4,4 0 0 0 4,-4v-42a4,4 0 0 0 -4,-4z M{X*10+26},{Y*10+20}h18a6,6 0 0 1 6,6v18a6,6 0 0 1 -6,6h-18a6,6 0 0 1 -6,-6v-18a6,6 0 0 1 6,-6z' for X, Y in FINDERS)
    b += ''.join(place(x, y, s, f'<g clip-path="url(#c{i})" fill="{pal[i][1]}"><path d="{d}"/><path fill-rule="evenodd" d="{rr}"/></g>') for i in range(4))
    return b + text(600, 1156, 46, 'Archivo', 800, '#ffd9cf', addr('cards'), 'text-anchor="middle"')

def list_():
    b = f'<rect {ALL} fill="#fff"/>' + text(50, 145, 197, 'Hanken Grotesk', 800, '#000', 'JESUS KILLS!', 'letter-spacing="-10"')
    b += f'<rect x="60" y="196" width="1080" height="6"/><rect x="60" y="1084" width="1080" height="6"/>'
    bars = ' '.join(f'M{c*10+4.8},{r*10+.2}h{n*10-9.6}a4.8,4.8 0 0 1 0,9.6h-{n*10-9.6}a4.8,4.8 0 0 1 0,-9.6z' for r, c, n in runs())
    # the tract's yellow marker, drawn behind some of the longest rows
    long_ = sorted((x for x in runs() if x[2] >= 4), key=lambda x: -x[2]); pick = []; 
    for r, c, n in long_:
        if all(abs(r - q[0]) > 2 for q in pick): pick.append((r, c, n))
    mark = ' '.join(f'M{c*10-7},{r*10-2.6}h{n*10+14}v15.2h-{n*10+14}z' for r, c, n in pick[:8])
    b += place(220, 260, 760, f'<path fill="#ffe600" d="{mark}"/><path d="{bars}"/><path fill-rule="evenodd" d="{rings()}"/><path d="{cores()}"/>')
    b += text(60, 1166, 50, 'Hanken Grotesk', 800, '#000', addr('list'))
    for i, t in enumerate(("REPENT BEFORE IT'S TOO LATE!", 'JESUS (GOD) IS TO BE FEARED', 'JESUS HATES PEOPLE', 'JESUS LOVES PEOPLE', 'JESUS IS ANGRY', 'HELL IS ETERNAL', 'MOST PEOPLE GO TO HELL', '“HE WHO SINS IS OF THE DEVIL”')):
        y = 1210 + 122 * i; b += f'<rect x="60" y="{y}" width="1080" height="6"/><path d="M1112,{y+42}v44M1090,{y+64}h44" stroke="#000" stroke-width="7"/>' + text(60, y + 84, 59, 'Hanken Grotesk', 800, '#000', t, 'letter-spacing="-2"')
    return b

def newspaper():
    k = '#141414'
    b = f'<rect {ALL} fill="#f6f3ec"/>'
    for y in (-34, 190, 1084, 1190): b += f'<rect x="56" y="{y}" width="1088" height="7" fill="{k}"/><rect x="56" y="{y+13}" width="1088" height="3" fill="{k}"/>'
    b += text(600, 138, 168, 'Playfair Display', 900, k, 'JESUS KILLS!', 'text-anchor="middle" letter-spacing="-4"')
    # printed like a newspaper photograph, in halftone dots
    n = N; dots = ''.join(f'<circle cx="{c*10+5}" cy="{r*10+5}" r="{4.75+.75*((c+r)/(2*n)):.2f}"/>' for r, c in cells())
    b += place(220, 260, 760, f'<g fill="{k}">{dots}<path fill-rule="evenodd" d="{rings()}"/><path d="{cores()}"/></g>')
    b += f'<rect x="598" y="1230" width="3" height="870" fill="{k}"/>'
    for x, y, t in zip((56,) * 5 + (630,) * 5, (1296, 1476, 1656, 1836, 2016) * 2, (
            ('REPENT BEFORE', "IT'S TOO LATE!"), ('JESUS (GOD) IS', 'TO BE FEARED'), ('JESUS HATES', 'PEOPLE'), ('JESUS LOVES', 'PEOPLE'), ('JESUS IS', 'ANGRY'),
            ('HELL IS', 'ETERNAL'), ('MOST PEOPLE', 'GO TO HELL'), ('“HE WHO SINS IS', 'OF THE DEVIL”'), ('LOVE THE TRUTH', 'TO BE SAVED'), ('WORKS MUST', 'BE PRESENT'))):
        b += ''.join(text(x, y + 66*i, 58, 'Playfair Display', 900, k, q, 'letter-spacing="-1"') for i, q in enumerate(t)) + f'<rect x="{x}" y="{y+96}" width="514" height="3" fill="{k}"/>'
    return b + text(600, 1160, 44, "'Source Serif 4'", 600, k, addr('newspaper'), 'text-anchor="middle" font-style="italic"')


def blobs(k=4):
    """The dark squares joined into one shape whose outer corners are rounded by k."""
    d = []
    for r, c in cells():
        u, w, l, e = on(r-1, c), on(r+1, c), on(r, c-1), on(r, c+1); x, y = c*10, r*10; o = .1
        a, b, f, g = (0 if u or l else k), (0 if u or e else k), (0 if w or e else k), (0 if w or l else k)
        d.append(f'M{x-o+a},{y-o}H{x+10+o-b}q{b},0 {b},{b}V{y+10+o-f}q0,{f} -{f},{f}H{x-o+g}q-{g},0 -{g},-{g}V{y-o+a}q0,-{a} {a},-{a}z')
    return ' '.join(d)
def soft_corners(k, m):
    """Corner squares with rounded edges: k outside, m for the middle."""
    box = lambda x, y, s, q: f'M{x+q},{y}h{s-2*q}q{q},0 {q},{q}v{s-2*q}q0,{q} -{q},{q}h-{s-2*q}q-{q},0 -{q},-{q}v-{s-2*q}q0,-{q} {q},-{q}z'
    return (' '.join(box(x*10, y*10, 70, k) + box(x*10+10, y*10+10, 50, max(k-9, 1)) for x, y in FINDERS), ' '.join(box(x*10+20, y*10+20, 30, m) for x, y in FINDERS))
def noise(i, freq, seed, m, octaves=4, box='x="0" y="0" width="1" height="1"'):
    return f'<filter id="{i}" {box}><feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="{octaves}" seed="{seed}"/><feColorMatrix values="{m}"/><feComposite in2="SourceGraphic" operator="in"/></filter>'

def stone():
    tab = 'M50,1610 V180 C50,-150 290,-390 600,-390 C910,-390 1150,-150 1150,180 V1610 Z'
    b = '<defs>' + noise('rock', '.012 .02', 5, '0 0 0 0 .02 0 0 0 0 .02 0 0 0 0 .025 0 0 0 2.2 -.75', 6) + noise('speck', '.55', 3, '0 0 0 0 .18 0 0 0 0 .18 0 0 0 0 .2 0 0 0 3.4 -1.75', 3) + noise('pale', '.4', 11, '0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 3 -1.6', 3) + noise('vein', '.006 .011', 21, '0 0 0 0 .3 0 0 0 0 .3 0 0 0 0 .33 0 0 0 1.6 -.72', 5)
    b += ('<linearGradient id="gr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9d8d5"/><stop offset="1" stop-color="#b9b8b6"/></linearGradient>'
          # carved: a pale lip on the lower right edge of every cut, and a rough outline
          '<filter id="cut" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="4" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="5" result="r"/>'
          '<feOffset in="r" dx="3" dy="3.5" result="o"/><feFlood flood-color="#fff" flood-opacity=".85"/><feComposite in2="o" operator="in" result="lip"/><feMerge><feMergeNode in="lip"/><feMergeNode in="r"/></feMerge></filter>'
          '<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="22"/></filter></defs>')
    b += f'<rect {ALL} fill="#4a4a50"/><rect {ALL} fill="#000" filter="url(#rock)"/>'
    b += f'<path d="{tab}" transform="translate(10 22)" fill="#000" filter="url(#sh)" opacity=".8"/><path d="{tab}" transform="translate(9 9)" fill="#77767a"/><path d="{tab}" fill="url(#gr)"/>'
    b += ''.join(f'<path d="{tab}" fill="#000" filter="url(#{x})" opacity="{o}"/>' for x, o in (('vein', .35), ('speck', .5), ('pale', .7)))
    b += '<g filter="url(#cut)">' + text(600, 146, 132, 'Cinzel', 900, '#26262b', 'JESUS KILLS!', 'text-anchor="middle" letter-spacing="4"')
    b += place(220, 256, 760, f'<g fill="#222226"><path d="{" ".join(sq(r, c, .1) for r, c in cells())}"/><path fill-rule="evenodd" d="{rings()}"/><path d="{cores()}"/></g>')
    return b + text(600, 1115, 44, 'Cinzel', 900, '#26262b', addr('stone'), 'text-anchor="middle"') + ''.join(text(600, y, 100, 'Cinzel', 900, '#26262b', t, 'text-anchor="middle"') for y, t in ((1310, 'REPENT BEFORE'), (1430, "IT'S TOO LATE!"))) + '</g>'

def road():
    b = ('<defs><linearGradient id="sky" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#141a44"/><stop offset=".5" stop-color="#5a3a75"/><stop offset=".84" stop-color="#ee6c42"/><stop offset="1" stop-color="#ffc063"/></linearGradient></defs>'
         f'<rect x="{X}" y="{Y}" width="{W}" height="2100" fill="url(#sky)"/><circle cx="600" cy="1330" r="190" fill="#ffe9a8"/><path fill="#4a2558" d="M-200,1420 L-130,1290 L-40,1350 L60,1230 L170,1330 L300,1296 L470,1366 L640,1322 L820,1362 L960,1286 L1080,1340 L1190,1236 L1300,1330 L1400,1280 V1420Z"/>'
         f'<rect x="{X}" y="1400" width="{W}" height="700" fill="#1d1a26"/><path fill="#36363c" d="M510,1400 H690 L1330,2100 H-130Z"/><path fill="#f5f5f0" d="M516,1400 h7 L-82,2100 h-34Z M677,1400 h7 L1316,2100 h-34Z"/>'
         '<path fill="#ffc71f" d="M594,1520 h12 l4,56 h-20Z M588,1620 h24 l7,84 h-38Z M578,1760 h44 l11,116 h-66Z M563,1940 h74 l16,160 h-106Z"/>')
    for x in (210, 962): b += f'<rect x="{x}" y="-700" width="28" height="2240" fill="#9a9ea3"/><rect x="{x+17}" y="-700" width="11" height="2240" fill="#6d7177"/>'
    b += '<rect x="80" y="-46" width="1040" height="218" rx="34" fill="#00693e"/><rect x="92" y="-34" width="1016" height="194" rx="25" fill="none" stroke="#fff" stroke-width="8"/>'
    b += text(600, 113, 138, 'Overpass', 900, '#fff', 'JESUS KILLS!', 'text-anchor="middle"')
    b += '<rect x="90" y="190" width="1020" height="876" rx="44" fill="#ffcd00"/><rect x="104" y="204" width="992" height="848" rx="33" fill="none" stroke="#111" stroke-width="9"/>'
    r, _ = soft_corners(11, 5)
    stop = ' '.join(f'M{x*10+28.8},{y*10+20}h12.4l8.8,8.8v12.4l-8.8,8.8h-12.4l-8.8,-8.8v-12.4z' for x, y in FINDERS)
    b += place(235, 263, 730, f'<path fill="#111" d="{blobs(2.4)}"/><path fill="#111" fill-rule="evenodd" d="{r}"/><path fill="#b3141b" d="{stop}"/>')
    b += '<rect x="230" y="1096" width="740" height="112" rx="18" fill="#fff"/><rect x="238" y="1104" width="724" height="96" rx="12" fill="none" stroke="#111" stroke-width="5"/>'
    return b + text(600, 1170, 50, 'Overpass', 700, '#111', addr('road'), 'text-anchor="middle"')

def neon():
    b = ('<defs><filter id="g1" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter><filter id="g2" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="34"/></filter>'
         '<pattern id="br" width="150" height="100" patternUnits="userSpaceOnUse"><rect width="150" height="100" fill="#0d0a10"/><g fill="#211820"><rect x="3" y="3" width="144" height="44" rx="3"/><rect x="-72" y="53" width="144" height="44" rx="3" fill="#1b141c"/><rect x="78" y="53" width="144" height="44" rx="3" fill="#251a22"/></g></pattern>'
         '<radialGradient id="wash" cx=".5" cy=".5" r=".62"><stop offset="0" stop-color="#ff2f6d" stop-opacity=".34"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>'
         '<linearGradient id="lit" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe3ee"/><stop offset=".5" stop-color="#fffdf6"/><stop offset="1" stop-color="#d6faff"/></linearGradient>'
         f'<linearGradient id="gas" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{N*10}" y2="{N*10}"><stop offset="0" stop-color="#7d0838"/><stop offset=".5" stop-color="#4a1277"/><stop offset="1" stop-color="#053c66"/></linearGradient></defs>'
         f'<rect {ALL} fill="url(#br)"/><rect {ALL} fill="url(#wash)"/>')
    def tube(shape, col, w):  # wide glow, near glow, colored glass, white-hot middle
        return (f'<g fill="none" stroke-linejoin="round" stroke-linecap="round"><g stroke="{col}" stroke-width="{w*2.2}" filter="url(#g2)" opacity=".8">{shape}</g><g stroke="{col}" stroke-width="{w*1.3}" filter="url(#g1)">{shape}</g>'
                f'<g stroke="{col}" stroke-width="{w}">{shape}</g><g stroke="#fff" stroke-width="{w*.38}" opacity=".9">{shape}</g></g>')
    def glow(x, y, size, col, s):
        t = lambda f, e='': text(x, y, size, 'Tilt Neon', 400, f, s, 'text-anchor="middle" ' + e)
        return t(col, 'filter="url(#g2)"') + t(col, f'filter="url(#g1)" stroke="{col}" stroke-width="6"') + t('#fff', f'stroke="{col}" stroke-width="5" paint-order="stroke"')
    b += glow(352, 128, 172, '#ff2f6d', 'JESUS') + glow(858, 128, 172, '#19d3ff', 'KILLS!')
    b += '<rect x="118" y="212" width="964" height="861" rx="52" fill="#3a1030" filter="url(#g2)"/><rect x="138" y="230" width="924" height="825" rx="36" fill="url(#lit)"/>'
    b += tube('<rect x="96" y="190" width="1008" height="905" rx="66"/>', '#19d3ff', 15)
    r, m = soft_corners(12, 5)
    b += place(240, 282, 720, f'<g fill="url(#gas)"><path d="{blobs(3.6)}"/><path fill-rule="evenodd" d="{r}"/><path d="{m}"/></g>')
    return b + glow(600, 1190, 58, '#ffa51f', addr('neon')) + glow(600, 1355, 104, '#39e06a', 'REPENT BEFORE') + glow(600, 1471, 104, '#39e06a', "IT'S TOO LATE!")

def letter():
    rnd = random.Random(12); j = lambda a: rnd.uniform(-a, a)
    b = f'<rect {ALL} fill="#fdfcf5"/>' + ''.join(f'<rect x="{X}" y="{y}" width="{W}" height="3" fill="#b9d5ee"/>' for y in range(-640, 2100, 66)) + f'<rect x="80" y="{Y}" width="4" height="{H}" fill="#ee6a6a"/>'
    b += ''.join(f'<circle cx="38" cy="{y}" r="27" fill="#cfcabb"/><circle cx="41" cy="{y+3}" r="24" fill="#5a3f2c"/>' for y in (-420, 700, 1820))
    mark = lambda x, y, size, col, s, k=-2: text(x, y, size, 'Permanent Marker', 400, col, s, f'transform="rotate({k} {x} {y})"')
    b += mark(104, 176, 152, '#d4121e', 'JESUS KILLS!')
    b += '<g transform="translate(0 -290)"><path fill="#fff04a" d="M96,1530 L1006,1500 L1012,1612 L98,1640Z M96,1650 L1060,1620 L1052,1738 L104,1764Z"/>' + mark(112, 1622, 104, '#14256e', 'REPENT BEFORE') + mark(112, 1746, 104, '#14256e', "IT'S TOO LATE!") + '</g>'
    # each square filled in by hand with a ballpoint: a wash of ink and a back-and-forth scribble
    wash = []; pen = []
    for r, c in cells():
        x, y = c*10, r*10; q = lambda a, z: f'{x+a+j(.55):.1f},{y+z+j(.55):.1f}'
        wash.append(f'M{q(0,0)} L{q(10,0)} L{q(10,10)} L{q(0,10)}Z'); s_ = [q(.4, 1)]
        for k in range(1, 6): s_.append(q(9.8 if k % 2 else .2, k * 1.8 + .6))
        pen.append('M' + ' L'.join(s_))
    def loop(x, y, a, z):  # a square drawn round twice
        k = [(a, a), (z, a), (z, z), (a, z)] * 2 + [(a, a)]
        return 'M' + ' L'.join(f'{x+p+j(.7):.1f},{y+q+j(.7):.1f}' for p, q in k)
    ring = ' '.join(loop(x*10, y*10, a, 70 - a) for x, y in FINDERS for a in (1.5, 4, 6.5, 8.5)); mid = []
    for x, y in FINDERS:
        k = [f'{x*10+(20.5 if i % 2 else 49.5)+j(.6):.1f},{y*10+20.5+i*2.07+j(.5):.1f}' for i in range(15)]; mid.append('M' + ' L'.join(k))
    fill = ' '.join(f'M{x*10+20},{y*10+20}h30v30h-30z' for x, y in FINDERS)
    b += place(235, 256, 760, f'<g fill="#1c3fae"><path d="{" ".join(wash)}" opacity=".86"/><path fill-rule="evenodd" d="{rings()}" opacity=".72"/><path d="{fill}" opacity=".86"/></g><g fill="none" stroke="#122c86" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"><path d="{" ".join(pen)}"/><path d="{ring}" stroke-width="2.6"/><path d="{" ".join(mid)}" stroke-width="2"/></g>')
    return b + text(620, 1112, 60, 'Kalam', 700, '#1c3fae', addr('letter'), 'text-anchor="middle" transform="rotate(-1 600 1112)"')

def chat():
    tail_l = lambda x, y, c: f'<path fill="{c}" d="M{x+30},{y-60} C{x+30},{y-20} {x+14},{y} {x-14},{y+4} C{x+20},{y+12} {x+52},{y+2} {x+70},{y-16}Z"/>'
    tail_r = lambda x, y, c: f'<path fill="{c}" d="M{x-30},{y-60} C{x-30},{y-20} {x-14},{y} {x+14},{y+4} C{x-20},{y+12} {x-52},{y+2} {x-70},{y-16}Z"/>'
    b = f'<rect {ALL} fill="#fff"/>'
    def said(right, y, h, size, lines, wide):  # a bubble and its words
        x = 1152 - wide if right else 48; col = '#0a6cff' if right else '#e9e9eb'
        q = f'<rect x="{x}" y="{y}" width="{wide}" height="{h}" rx="{min(h/2, 62)}" fill="{col}"/>' + (tail_r(1152, y+h, col) if right else tail_l(48, y+h, col))
        return q + ''.join(text(x + wide/2, y + h/2 + size*.36 + (i - (len(lines)-1)/2) * size*1.2, size, 'Inter', 800 if right else 600, '#fff' if right else '#111', t, 'text-anchor="middle" letter-spacing="-1"') for i, t in enumerate(lines))
    b += said(True, 0, 140, 104, ['JESUS KILLS!'], 820)
    b += '<rect x="48" y="168" width="1010" height="900" rx="70" fill="#e9e9eb"/>' + tail_l(48, 1064, '#e9e9eb')
    r, m = soft_corners(12, 6); ink = []
    for i, (y, c, n) in enumerate(runs()):
        ink.append(f'<rect x="{c*10+.1}" y="{y*10+.1}" width="{n*10-.2}" height="9.8" rx="4" fill="{"#0a55c4" if (y * 7 + c) % 5 < 3 else "#26262a"}"/>')
    b += place(173, 238, 760, f'{"".join(ink)}<path fill="#26262a" fill-rule="evenodd" d="{r}"/><path fill="#0a55c4" d="{m}"/>')
    b += said(True, 1096, 112, 52, [addr('chat')], 830) + said(True, 1232, 190, 64, ['REPENT BEFORE', "IT'S TOO LATE!"], 690)
    return b + said(True, 1446, 190, 64, ['JESUS (GOD) IS', 'TO BE FEARED'], 690) + said(True, 1660, 190, 64, ['JESUS HATES', 'PEOPLE'], 590) + said(True, 1874, 190, 64, ['JESUS LOVES', 'PEOPLE'], 590)

def comic():
    import math
    rnd = random.Random(4)
    def burst(cx, cy, rx, ry, n, inn):
        p = []
        for i in range(2 * n):
            a = math.pi * i / n; k = (inn if i % 2 else 1) * rnd.uniform(.93, 1.05); p.append(f'{cx+rx*k*math.cos(a):.0f},{cy+ry*k*math.sin(a):.0f}')
        return ' '.join(p)
    ray = lambda cx, cy, n: ' '.join(f'M{cx},{cy} L{cx+3000*math.cos(math.tau*(i-.25)/n):.0f},{cy+3000*math.sin(math.tau*(i-.25)/n):.0f} L{cx+3000*math.cos(math.tau*(i+.25)/n):.0f},{cy+3000*math.sin(math.tau*(i+.25)/n):.0f}Z' for i in range(n))
    ink = 'stroke="#111" stroke-width="13" stroke-linejoin="miter"'
    b = ('<defs><pattern id="dt" width="26" height="26" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="13" cy="13" r="5" fill="#0b2f86" opacity=".55"/></pattern>'
         '<clipPath id="p1"><path d="M-200,-700 H1400 V166 L-200,218Z"/></clipPath><clipPath id="p2"><path d="M-200,1228 L1400,1190 V2100 H-200Z"/></clipPath></defs>'
         f'<rect {ALL} fill="#111"/><g clip-path="url(#p1)"><rect {ALL} fill="#1f55d8"/><path fill="#1741b0" d="{ray(600, 60, 15)}"/><rect {ALL} fill="url(#dt)"/>'
         f'<path fill="#fff" {ink} d="M150,-720 L50,-420 L130,-440 L30,-150 L240,-500 L160,-480 L280,-720Z M920,-720 L1040,-480 L970,-490 L1170,-180 L1090,-450 L1160,-440 L1060,-720Z"/>'
         f'<polygon points="{burst(600, 70, 640, 285, 20, .8)}" fill="#ffd91a" {ink}/></g>')
    word = lambda x, y, size, s, k=-6, col='#e5141d': text(x, y, size, 'Bangers', 400, col, s, f'text-anchor="middle" stroke="#111" stroke-width="{size*.09:.0f}" stroke-linejoin="round" paint-order="stroke" transform="rotate({k} 600 {y})"')
    b += word(600, 148, 226, 'JESUS KILLS!', -2)
    b += '<path fill="#fff" d="M-200,236 L1400,184 V1072 L-200,1110Z"/><path fill="#fff6c4" d="M-200,1128 L1400,1090 V1172 L-200,1210Z"/>'
    roofs = 'M-200,2100 V1720 H-90 V1640 H40 V1780 H90 V1880 H210 V1760 H350 V1900 H820 V1740 H960 V1840 H1050 V1650 H1190 V1760 H1290 V1690 H1400 V2130 H-200Z'
    lit = ''.join(f'<rect x="{x}" y="{y}" width="26" height="36" fill="#ffd91a" stroke="#111" stroke-width="5"/>' for x, y in ((-60, 1680), (-10, 1680), (-60, 1750), (245, 1800), (295, 1800), (245, 1860), (860, 1780), (910, 1780), (1080, 1690), (1130, 1690), (1130, 1760), (1310, 1730)))
    b += (f'<g clip-path="url(#p2)"><rect {ALL} fill="#1f55d8"/><path fill="#1741b0" d="{ray(600, 1390, 15)}"/><rect {ALL} fill="url(#dt)"/><path fill="#e5141d" {ink} d="{roofs}"/>{lit}'
          f'<polygon points="{burst(600, 1396, 600, 262, 18, .86)}" fill="#ffd91a" {ink}/></g>' + word(600, 1380, 146, 'REPENT BEFORE', -3) + word(604, 1508, 146, "IT'S TOO LATE!", -3))
    sh = ' '.join(sq(r, c, .1) for r, c in cells())
    b += place(220, 264, 760, f'<g transform="translate(2.6 2.6)" fill="#ffd84a"><path d="{sh}"/><path fill-rule="evenodd" d="{rings()}"/></g><g fill="#111"><path d="{sh}"/><path fill-rule="evenodd" d="{rings()}"/></g><path fill="#d3121a" d="{cores()}"/>')
    return b + text(600, 1171, 56, 'Bangers', 400, '#111', addr('comic'), 'text-anchor="middle" letter-spacing="2" transform="rotate(-1.4 600 1155)"')


def blocks():
    import tract_blocks as tb
    k = 75; wide = 22; rnd = random.Random(4); rows = []
    pic = lambda rows_, x, y, w, h: f'<image href="{tb.png(rows_)}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" style="image-rendering:pixelated"/>'
    for i in range(15):   # the ground below the code: grass, earth, stone with ores, dark stone, fire
        near = lambda a, b, at: a if i + rnd.choice((0, 0, 1)) < at else b
        row = []
        for j in range(wide):
            n = 'grass' if i == 0 else near('dirt', near(rnd.choice(['stone'] * 9 + ['coal', 'iron', 'gold']), rnd.choice(['deep'] * 9 + ['gem', 'ruby']), 9), 3)
            row.append('lava' if i >= 12 else n)
        rows.append(row)
    b = f'<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#3f7fe0"/><stop offset=".7" stop-color="#a9d2ff"/></linearGradient></defs><rect {ALL} fill="url(#sky)"/>'
    b += '<rect x="820" y="-590" width="190" height="190" fill="#fff3a0" opacity=".45"/><rect x="850" y="-560" width="130" height="130" fill="#fff6b8"/><rect x="872" y="-538" width="86" height="86" fill="#ffe45c"/>'
    cloud = lambda x, y, *r: ''.join(f'<rect x="{x+a*k}" y="{y+c*38}" width="{w*k}" height="38" fill="#fff" opacity=".92"/>' for a, c, w in r)
    b += cloud(70, -480, (1, 0, 3), (0, 1, 6), (1, 2, 4)) + cloud(700, -290, (1, 0, 3), (0, 1, 5)) + cloud(-120, -190, (0, 0, 3), (0, 1, 5))
    leaf, log = tb.lay([[None, 'leaves', None]] + [['leaves'] * 3] * 5), tb.lay([['log']] * 5)
    for x in (-60, 1035): b += pic(log, x + 75, 675, 75, 375) + pic(leaf, x, 225, 225, 450)
    b += pic(tb.lay(rows), 600 - wide * k // 2, 1050, wide * k, 15 * k)
    t = tb.lettering('JESUS', ['stone']); u = tb.lettering('KILLS!', ['red']); hh = 172; a, c = len(t[0]) * hh / len(t), len(u[0]) * hh / len(u); s = (1120 - 40) / (a + c)
    b += pic(t, 40, 4, a * s, hh) + pic(u, 80 + a * s, 4, c * s, hh)
    b += '<path fill="#59381a" d="M175 215H1025V1069H175Z"/><path fill="#c79f67" d="M187 227H1013V1057H187Z"/><path fill="#f7f1e2" d="M199 239H1001V1045H199Z"/>'
    d = lambda o, f: ''.join(f(col * 10, r * 10) for r, col in cells())
    b += place(220, 262, 760, f'<path fill="#23232b" d="{" ".join(sq(r, c, .15) for r, c in cells())}"/><path fill="#474755" d="{d(0, lambda x, y: f"M{x} {y}h10v2h-8v8h-2z")}"/><path fill="#0b0b10" d="{d(0, lambda x, y: f"M{x+10} {y+10}h-10v-1.500h8.500v-8.500h1.500z")}"/>'
               f'<path fill="#23232b" fill-rule="evenodd" d="{rings()}"/><path fill="#a80f0f" d="{cores()}"/>')
    b += f'<rect x="150" y="1096" width="900" height="100" fill="#59381a"/><rect x="160" y="1106" width="880" height="80" fill="#d2ab74"/>' + text(600, 1164, 60, "'Jersey 15'", 400, '#1c0f04', addr('blocks'), 'text-anchor="middle"')
    y = 1262
    for w in ('REPENT BEFORE', "IT'S TOO LATE!"):
        t = tb.lettering(w, ['quartz'] * 3); ww = 940; h = ww * len(t) / len(t[0]); b += pic(t, 130, y, ww, h); y += h + 26
    return b


def portal():
    s = open(D + '/portal/index.html').read(); K = '#17122e'
    def art(cls):
        i = s.index(f'<svg class="{cls}"'); return re.sub(r'^<svg[^>]*>', '', s[i:s.index('</svg>', i)])
    defs = re.search(r'<defs>.*?</defs>', s, re.S)[0]; rnd = random.Random(12)
    b = defs + f'<defs><radialGradient id="sp" gradientUnits="userSpaceOnUse" cx="600" cy="640" r="1500"><stop stop-color="#4a2f9c"/><stop offset=".62" stop-color="#1d1650"/><stop offset="1" stop-color="#120d38"/></radialGradient></defs><rect {ALL} fill="url(#sp)"/>'
    for i in range(230):
        x, y, r = rnd.uniform(5, 1195), rnd.uniform(-690, 1750), rnd.uniform(2, 5); c = rnd.choice(['#fff', '#fff', '#ffe9a8', '#a9e8ff', '#ffb8e6'])
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{c}"/>' if i % 7 else f'<path fill="{c}" d="M{x:.0f} {y-20:.0f}q3 17 20 20q-17 3-20 20q-3-17-20-20q17-3 20-20z"/>'
    sky = re.sub(r'^<rect[^>]*>', '', art('st spc'))
    b += f'<g transform="translate(-160 -640) scale(1.7)">{sky}</g>'
    b += f'<g transform="translate(600 600) scale(2.45)">{art("portal")}</g>'
    goo = lambda x, y, z, col, w, wide: text(x, y, z, 'Rubik Wet Paint', 400, col, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs" stroke="{K}" stroke-width="30" stroke-linejoin="round" paint-order="stroke"')
    b += '<g transform="rotate(-2 600 100)">' + goo(38, 158, 196, '#fff36b', 'JESUS', 530) + goo(612, 158, 196, '#ff5fb4', 'KILLS!', 556) + '</g>'
    b += f'<path fill="#fff" stroke="{K}" stroke-width="13" stroke-linejoin="round" d="M176 246C420 226 800 238 1018 230C1040 470 1016 800 1030 1040C800 1058 420 1040 172 1052C158 800 186 480 176 246Z"/>'
    pill = lambda x, y, w, h: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/>'
    body = ''.join(pill(c * 10, r * 10 - .1, n * 10, 10.2) for r, c, n in runs())
    for c in range(N):   # joined downward too, so that the squares run together like wet paint
        r = 0
        while r < N:
            e = r
            while on(e, c): e += 1
            if e - r > 1: body += pill(c * 10 - .1, r * 10, 10.2, (e - r) * 10)
            r = max(e, r + 1)
    eye = ''.join(f'<rect x="{x*10+5}" y="{y*10+5}" width="60" height="60" rx="5" fill="none" stroke="{K}" stroke-width="10"/><rect x="{x*10+20}" y="{y*10+20}" width="30" height="30" rx="5" fill="#1c7a10"/>' for x, y in FINDERS)
    b += place(220, 260, 760, f'<g fill="{K}">{body}</g>{eye}')
    b += f'<path fill="#fff36b" stroke="{K}" stroke-width="9" d="M150 1098C420 1086 800 1100 1052 1090C1062 1130 1046 1160 1054 1196C800 1206 400 1192 146 1202C156 1160 140 1130 150 1098Z"/>' + text(600, 1166, 47, 'Slackey', 400, K, addr('portal'), 'text-anchor="middle"')
    b += '<g transform="rotate(-2 600 1400)">' + goo(110, 1392, 140, '#8dfc4a', 'REPENT BEFORE', 980) + goo(110, 1546, 140, '#8dfc4a', "IT'S TOO LATE!", 980) + '</g>'
    ali = re.sub(r'^<rect[^>]*>', '', art('st ali'))
    return b + f'<g transform="translate(-280 1560) scale(2.200)">{ali}</g><rect x="0" y="2050" width="1200" height="60" fill="#7a3aa8"/>'


def dinosaurs():
    import tract_creatures as tc
    rnd = random.Random(6); defs = f'<defs>{tc.plants()}</defs>'
    def many(i, y, c, s, step):
        o = ''; x = -80
        while x < 1300: o += tc.use(i, round(x), round(y + rnd.uniform(-12, 12)), round(s * rnd.uniform(.85, 1.15), 2), c, rnd.choice((1, -1))); x += step * rnd.uniform(.75, 1.25)
        return o
    def scaly(name, a, b, line): return (f'<linearGradient id="{name}g" x2="0" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><pattern id="{name}" width="400" height="220" patternUnits="userSpaceOnUse"><rect width="400" height="220" fill="url(#{name}g)"/>'
        '<g fill="none" stroke="' + line + '" stroke-width="3.500">' + ''.join(f'<path d="M{x*50-(y%2)*25} {y*27.5}q0 27 25 27t25 -27"/>' for y in range(-1, 9) for x in range(-1, 10)) + '</g></pattern>')
    defs += '<defs>' + scaly('gr', '#7fb04a', '#3d7a35', '#2f5a2a') + scaly('re2', '#e8622e', '#b02a16', '#7a1c10') + '<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#f0b04f"/><stop offset="1" stop-color="#fbe3a4"/></linearGradient></defs>'
    b = defs + f'<rect {ALL} fill="url(#sky)"/><circle cx="905" cy="-440" r="118" fill="#fff3b8"/>' + tc.put(tc.flyer(), 330, -430, 1.15) + tc.put(tc.flyer('#5a4a6a', '#8a789c'), 830, -250, .7, -1) + tc.put(tc.flyer('#5a4a6a', '#8a789c'), 120, -230, .5)
    b += tc.hills('#e3ad58', 380, 50, low=2200) + many('pa', 520, '#c98f3e', 1.35, 330) + tc.hills('#7fa04a', 700, 52, low=2200) + many('pa', 900, '#5c8a45', 1.6, 420) + tc.hills('#4f7f3f', 1120, 54, low=2200)
    word = lambda x, y, z, fill, w, wide: ''.join(text(x, y + d, z, 'Rammetto One', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs" ' + e) for d, c, e in ((9, '#2f4a1e', 'stroke="#2f4a1e" stroke-width="20" stroke-linejoin="round"'), (0, '#fff6da', 'stroke="#fff6da" stroke-width="18" stroke-linejoin="round"'), (0, fill, '')))
    b += word(40, 148, 178, 'url(#gr)', 'JESUS', 520) + word(612, 148, 178, 'url(#re2)', 'KILLS!', 548)
    b += '<path fill="#e2643c" d="' + ''.join(f'M{x} 250Q{x+4} 208 {x+22} 192Q{x+42} 206 {x+45} 250ZM{x+48} 250Q{x+50} 224 {x+64} 212Q{x+80} 224 {x+83} 250Z' for x in range(186, 960, 92)) + '"/><rect x="172" y="236" width="856" height="816" rx="26" fill="#c9bb8c"/><rect x="172" y="228" width="856" height="812" rx="26" fill="#fdf6e0"/>'
    body = ''.join(f'<rect x="{c*10-.15:.2f}" y="{r*10-.15:.2f}" width="{n*10+.3:.1f}" height="10.300" rx="2.500"/>' for r, c, n in runs()) + ''.join(f'<rect x="{c*10-.15:.2f}" y="{r*10:.2f}" width="10.300" height="20" rx="2.500"/>' for r, c in cells() if on(r + 1, c))
    b += place(220, 254, 760, f'<g fill="#173d24">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#a82c12" d="{cores()}"/>')
    b += many('fa', 1330, '#3d6b35', 1.4, 170) + tc.hills('#2f6338', 1290, 57, low=2200) + '<rect x="172" y="1082" width="856" height="104" rx="22" fill="#a8472a"/>' + text(600, 1153, 56, 'Bree Serif', 400, '#fff8e4', addr('dinosaurs'), 'text-anchor="middle"')
    b += word(150, 1372, 112, '#e8622e', 'REPENT BEFORE', 900) + word(150, 1500, 112, '#e8622e', "IT'S TOO LATE!", 900)
    return b + tc.put(tc.rex(), 560, 2010, 1.42) + many('fa', 2050, '#1d4a2c', 1.5, 130) + many('fa', 2110, '#143720', 1.7, 130)


def horses():
    import tract_creatures as tc, tract_horses as th
    rnd = random.Random(8); put = tc.put; b = '<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#0b1030"/><stop offset=".62" stop-color="#26327a"/><stop offset="1" stop-color="#141b45"/></linearGradient></defs>' + f'<rect {ALL} fill="url(#sky)"/>'
    for i in range(210): b += f'<circle cx="{rnd.uniform(5,1195):.0f}" cy="{rnd.uniform(-695,1500):.0f}" r="{rnd.choice((2,2,3,4.500))}" fill="{rnd.choice(("#fff","#dfe4ff","#ffe9b8"))}"/>'
    b += ''.join(f'<circle cx="930" cy="-470" r="{r}" fill="#f6efd6" opacity="{o}"/>' for r, o in ((210, .06), (130, .11), (74, 1)))
    b += tc.hills('#1c2654', 1120, 21, low=2200, up=70, step=300) + tc.hills('#151d44', 1270, 22, low=2200, up=60, step=260)
    word = lambda x, y, z, c, w, wide: text(x, y, z, 'Bellefair', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs" stroke="{c}" stroke-width="5"')
    b += word(44, 158, 218, '#f5ecd9', 'JESUS', 500) + word(608, 158, 218, '#ea4a30', 'KILLS!', 545)
    b += '<rect x="160" y="212" width="880" height="852" fill="#f3ead8"/><rect x="172" y="224" width="856" height="828" fill="none" stroke="#b3271c" stroke-width="4"/>'
    body = ''.join(f'<path d="{sq(r, c, .15)}"/>' for r, c in cells())
    b += place(220, 258, 760, f'<g fill="#1a1838">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#a3211a" d="{cores()}"/>')
    b += text(600, 1160, 72, 'Bellefair', 400, '#f5ecd9', addr('horses'), 'text-anchor="middle" stroke="#f5ecd9" stroke-width="1"')
    b += word(90, 1312, 120, '#ea4a30', "REPENT BEFORE IT'S", 1020) + word(330, 1424, 120, '#ea4a30', 'TOO LATE!', 540)
    b += put(th.head(th.WHITE, 2, .9), 230, 1600, 1.15) + put(th.head(th.SORREL, 1, .9), 440, 1590, 1.25) + put(th.head(th.RED, 1), 700, 1570, 1.5)
    for i, x in enumerate(range(-20, 1260, 82)): b += put(th.myrtle(i, '#174a3c', '#2f7a5e', L=rnd.uniform(200, 330), bend=rnd.uniform(-36, 36)), x, 2130, 1.15)
    return b


def spy():
    import tract_spy as sp
    from tract_creatures import put
    b = f'''<defs><radialGradient id="dk" gradientUnits="userSpaceOnUse" cx="600" cy="520" r="1350"><stop stop-color="#b07a45"/><stop offset=".55" stop-color="#5d3b22"/><stop offset="1" stop-color="#1f130c"/></radialGradient>
<filter id="ink" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".02 .03" numOctaves="3" seed="4" result="n"/><feColorMatrix in="n" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -9 6.600" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in" result="a"/><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="2" seed="8" result="e"/><feDisplacementMap in="a" in2="e" scale="6"/></filter>
<filter id="sh" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="8" dy="14" stdDeviation="10" flood-opacity=".5"/></filter></defs><rect {ALL} fill="url(#dk)"/>'''
    b += ''.join(f'<path fill="none" stroke="#000" stroke-width="3" opacity=".16" d="M-20 {y}C300 {y+20} 800 {y-26} 1240 {y+8}"/>' for y in range(-660, 2100, 92))
    b += f'<g filter="url(#sh)">{put(sp.case(), 330, -430, 1.55)}{put(sp.camera(), 900, -400, 1.35)}</g>'
    b += '<g filter="url(#sh)"><path fill="#d3b06d" d="M14 -36Q14 -66 44 -66H430Q458 -66 466 -36H1160Q1186 -36 1186 -10V1560H14Z"/></g><path fill="#e6ca90" d="M14 -14H1186V1560H14Z"/><path fill="#f6f1e3" filter="url(#sh)" d="M46 8L1150 -2L1158 1530L40 1522Z"/>'
    b += '<g filter="url(#ink)">' + text(600, 160, 196, 'Saira Stencil One', 400, '#b81414', 'JESUS KILLS!', 'text-anchor="middle" textLength="1060" lengthAdjust="spacingAndGlyphs" transform="rotate(-1.500 600 100)"') + '</g>'
    b += '<rect x="166" y="222" width="868" height="836" fill="#fff" filter="url(#sh)"/>'
    b += place(220, 262, 760, f'<path fill="#17191d" d="{" ".join(sq(r, c, .15) for r, c in cells())}"/><path fill="#17191d" fill-rule="evenodd" d="{rings()}"/><path fill="#b01212" d="{cores()}"/>')
    b += put(sp.clip('#7f8993'), 120, 262, 1.5) + text(600, 1162, 52, 'Special Elite', 400, '#1b1a18', addr('spy'), 'text-anchor="middle"')
    for y, w, s in ((1300, 960, 'REPENT BEFORE'), (1440, 960, "IT'S TOO LATE!")): b += f'<rect x="120" y="{y-104}" width="960" height="124" fill="#111" transform="rotate(-.6 600 {y})"/>' + text(600, y, 104, 'Special Elite', 400, '#fbf7ea', s, 'text-anchor="middle" textLength="900" lengthAdjust="spacingAndGlyphs"' + f' transform="rotate(-.6 600 {y})"')
    return b + f'<g filter="url(#sh)">{put(sp.glass(), 850, 1690, 2)}<g transform="translate(170 1800) rotate(-18) scale(2.300)">{sp.key()}</g></g>'


def stage():
    import tract_stage as tg
    b = f'''<defs>{tg.DEFS}<linearGradient id="nt" x2="0" y2="1"><stop stop-color="#120729"/><stop offset=".45" stop-color="#4a1a86"/><stop offset=".72" stop-color="#b03a9c"/><stop offset="1" stop-color="#2a0d55"/></linearGradient>
<linearGradient id="t1" x2=".15" y2="1"><stop offset=".1" stop-color="#fff"/><stop offset=".4" stop-color="#ffc2e6"/><stop offset=".65" stop-color="#ff4fa8"/><stop offset="1" stop-color="#b45cff"/></linearGradient><linearGradient id="t2" x2=".15" y2="1"><stop offset=".1" stop-color="#fffbe0"/><stop offset=".5" stop-color="#ffd35c"/><stop offset="1" stop-color="#ff8a4a"/></linearGradient>
<linearGradient id="ho" x2="1" y2="1"><stop stop-color="#ffeaf6"/><stop offset=".3" stop-color="#f6eeff"/><stop offset=".6" stop-color="#ecf9ff"/><stop offset="1" stop-color="#fff8e6"/></linearGradient><linearGradient id="ed" x2="1" y2="1"><stop stop-color="#ff4fa8"/><stop offset=".5" stop-color="#9a5cff"/><stop offset="1" stop-color="#6fe7ff"/></linearGradient><filter id="gl" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="16"/></filter></defs><rect {ALL} fill="url(#nt)"/>'''
    b += tg.beams(4, -720, 11, 2100, -300, 1500, .2)
    for x, y, a, s, c in ((600, -590, 0, .98, tg.GOLD), (360, -610, -10, .86, tg.PINK), (840, -610, 10, .86, tg.PINK), (130, -640, -16, .78, tg.CYAN), (1070, -640, 16, .78, tg.CYAN)): b += f'<g transform="translate({x} {y}) rotate({180+a}) scale({s})">{tg.sword(c)}</g>'
    fit = lambda x, y, z, fill, w, wide: ''.join(text(x, y, z, 'Black Han Sans', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs" {e}') for c, e in (('#ff4fa8', 'filter="url(#gl)"'), ('#2a0a50', 'stroke="#2a0a50" stroke-width="18" stroke-linejoin="round"'), (fill, '')))
    b += fit(42, 166, 214, 'url(#t1)', 'JESUS', 530) + fit(612, 166, 214, 'url(#t2)', 'KILLS!', 546)
    b += '<rect x="150" y="206" width="900" height="866" rx="52" fill="#ff4fa8" opacity=".55" filter="url(#gl)"/><rect x="154" y="210" width="892" height="858" rx="50" fill="url(#ed)"/><rect x="166" y="222" width="868" height="834" rx="40" fill="url(#ho)"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2" rx="3"/>' for r, c, n in runs()) + ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10:.1f}" width="10.2" height="20" rx="3"/>' for r, c in cells() if on(r + 1, c))
    b += place(220, 259, 760, f'<g fill="#2b0f56">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#b8106f" d="{cores()}"/>')
    b += '<rect x="190" y="1096" width="820" height="92" rx="46" fill="#160830" stroke="#ffd35c" stroke-width="4"/>' + text(600, 1162, 58, 'Do Hyeon', 400, '#ffe9b0', addr('stage'), 'text-anchor="middle"')
    b += fit(120, 1346, 150, 'url(#t2)', 'REPENT BEFORE', 960) + fit(120, 1496, 150, 'url(#t2)', "IT'S TOO LATE!", 960)
    return b + tg.confetti(5, 90, 20, 1180, 1210, 1640) + tg.crowd(9, 1770, '#2a0d55', k=1.5, low=2300) + tg.crowd(4, 1950, k=2, low=2300)


def revelation():
    import tract_revelation as tv
    b = f'''<defs>{tv.DEFS}<radialGradient id="sk" gradientUnits="userSpaceOnUse" cx="600" cy="640" r="1500"><stop stop-color="#fff7dc"/><stop offset=".45" stop-color="#f3dfa9"/><stop offset="1" stop-color="#d9ae62"/></radialGradient></defs><rect {ALL} fill="url(#sk)"/>''' + tv.glory(600, 640, 300, 2300, tv.INK, 150, seed=2, o=.6)
    b += ''.join(tv.steed(tv.SNOW, x, y, k) for x, y, k in ((190, -480, .62), (560, -490, .62), (930, -478, .62), (1290, -486, .62))) + tv.bank(-410, 5, .8, x0=-200, x1=1400)
    b += ''.join(tv.steed(tv.SNOW, x, y, k) for x, y, k in ((60, -222, .86), (560, -216, .86), (1060, -222, .86))) + tv.bank(-130, 9, 1, x0=-200, x1=1400)
    for c, e in (('#fff7dc', 'stroke="#fff7dc" stroke-width="20" stroke-linejoin="round"'), (0, '')):
        fit = lambda x, y, z, fill, w, wide: text(x, y, z, 'Germania One', 400, c or fill, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs" {e}')
        b += fit(60, 170, 232, tv.BLOOD, 'JESUS', 510) + fit(630, 170, 232, tv.INK, 'KILLS!', 510)
    b += f'<rect x="150" y="206" width="900" height="866" fill="{tv.INK}"/><rect x="156" y="212" width="888" height="854" fill="#fff7dc"/><rect x="164" y="220" width="872" height="838" fill="none" stroke="{tv.INK}" stroke-width="2.5"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{tv.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{tv.BLOOD}" d="{cores()}"/>')
    b += f'<rect x="190" y="1096" width="820" height="92" fill="#fff7dc" stroke="{tv.INK}" stroke-width="5"/>' + text(600, 1161, 58, 'EB Garamond', 800, tv.INK, addr('revelation'), 'text-anchor="middle"')
    b += tv.bank(1640, 13, .8, x0=-200, x1=1400) + '<circle cx="640" cy="1760" r="330" fill="url(#blaze)"/>' + tv.steed(tv.SNOW, 640, 2015, 1.75) + '<circle cx="630" cy="1678" r="150" fill="url(#blaze)"/>' + tv.bank(2050, 17, 1.2, x0=-200, x1=1400) + tv.bank(2130, 21, 1.4, x0=-200, x1=1400)
    b += f'<rect x="-20" y="1218" width="1240" height="306" fill="{tv.BLOOD}" stroke="{tv.INK}" stroke-width="6"/><path d="M-20 1232H1220M-20 1510H1220" stroke="#f3c66a" stroke-width="3"/>' + ''.join(text(110, y, 140, 'Germania One', 400, '#fff7dc', w, 'textLength="980" lengthAdjust="spacingAndGlyphs"') for y, w in ((1356, 'REPENT BEFORE'), (1484, "IT'S TOO LATE!")))
    return b


def ark():
    import tract_ark as ta
    b = f'''<defs><linearGradient id="sk" x2="0" y2="1"><stop stop-color="#0d1c39"/><stop offset=".55" stop-color="#24446f"/><stop offset="1" stop-color="#4c86ae"/></linearGradient></defs><rect {ALL} fill="url(#sk)"/>'''
    b += ''.join(ta.pour(x, -560, 150, 2400) for x in (60, 420, 800, 1180)) + ta.rain(1, 420, -640, 1700, x0=-60, x1=1300, w=3)
    b += ''.join(ta.cloud(x, y, k, i) for i, (x, y, k) in enumerate(((330, -610, 1.6), (960, -620, 1.6), (60, -480, 1.5), (620, -450, 1.7), (1190, -470, 1.5), (300, -300, 1.4), (900, -290, 1.5)), 1))
    for c, e in ((ta.INK, f'stroke="{ta.INK}" stroke-width="26" stroke-linejoin="round"'), (0, '')):
        fit = lambda x, y, z, fill, w, wide: text(x, y, z, 'Alfa Slab One', 400, c or fill, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs" {e}')
        b += fit(48, 164, 182, ta.FOAM, 'JESUS', 536) + fit(628, 164, 182, ta.OCHRE, 'KILLS!', 524)
    b += f'<rect x="150" y="206" width="900" height="866" fill="{ta.INK}"/><rect x="160" y="216" width="880" height="846" fill="{ta.FOAM}"/><rect x="169" y="225" width="862" height="828" fill="none" stroke="{ta.BLUE}" stroke-width="4"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{ta.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{ta.BLUE}" d="{cores()}"/>')
    b += f'<rect x="190" y="1096" width="820" height="92" fill="{ta.INK}" stroke="{ta.OCHRE}" stroke-width="5"/>' + text(600, 1161, 58, 'Vollkorn', 800, ta.FOAM, addr('ark'), 'text-anchor="middle"')
    b += ta.swell(1700, 40, 3, ta.MID, 2200, -100, 1300) + f'<g transform="translate(330 1980) scale(1.22)">{ta.great()}</g>' + f'<g transform="translate(720 1840) rotate(-7) scale(1.5)">{ta.ark()}</g>'
    b += ta.swell(1880, 40, 5, ta.BLUE, 2200, -100, 1300, wave=420) + ta.swell(2010, 32, 9, ta.DEEP, 2200, -100, 1300, wave=360)
    for c, e in ((ta.INK, f'stroke="{ta.INK}" stroke-width="26" stroke-linejoin="round"'), (ta.FOAM, '')): b += ''.join(text(90, y, 124, 'Alfa Slab One', 400, c, w, f'textLength="1020" lengthAdjust="spacingAndGlyphs" {e}') for y, w in ((1318, 'REPENT BEFORE'), (1444, "IT'S TOO LATE!")))
    return b


def temple():
    import tract_temple as tt
    b = f'''<defs>{tt.DEFS}<linearGradient id="sk" x2="0" y2="1"><stop stop-color="#1f1136"/><stop offset=".45" stop-color="#43235f"/><stop offset=".75" stop-color="#8a4a5a"/><stop offset="1" stop-color="#d9a05a"/></linearGradient>
<linearGradient id="tg" x2="0" y2="1"><stop offset=".12" stop-color="#fff6cf"/><stop offset=".45" stop-color="#f0c964"/><stop offset=".62" stop-color="#c08a26"/><stop offset=".85" stop-color="#f7dc8a"/></linearGradient></defs><rect {ALL} fill="url(#sk)"/>''' + tt.rays(600, 1640, 200, 2700, tt.GOLD, 84, .36)
    b += tt.put(tt.cherubs(), 600, -190, 1.36) + tt.put(tt.covenant(), 600, -190, 1.36) + f'<rect x="-20" y="-190" width="1240" height="16" fill="url(#gd)"/>'
    fit = lambda x, y, z, w, wide: ''.join(text(x, y, z, 'Gloock', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs" {e}') for c, e in (('#1f1136', 'stroke="#1f1136" stroke-width="20" stroke-linejoin="round"'), ('url(#tg)', 'stroke="url(#tg)" stroke-width="3"')))
    b += fit(60, 164, 214, 'JESUS', 500) + fit(626, 164, 214, 'KILLS!', 514)
    b += '<rect x="150" y="206" width="900" height="866" fill="#1f1136"/><rect x="156" y="212" width="888" height="854" fill="url(#gd)"/><rect x="172" y="228" width="856" height="822" fill="#fbf5e6"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="#2a1658">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#8a1a2c" d="{cores()}"/>')
    b += '<rect x="190" y="1096" width="820" height="92" fill="#1f1136" stroke="#d9a531" stroke-width="5"/>' + text(600, 1160, 60, 'Crimson Pro', 800, '#fbeec6', addr('temple'), 'text-anchor="middle"')
    b += fit(110, 1322, 138, 'REPENT BEFORE', 980) + fit(110, 1456, 138, "IT'S TOO LATE!", 980)
    b += '<circle cx="600" cy="1700" r="420" fill="url(#glo)"/>' + tt.cloud(440, 1600, 1.3, 1) + tt.cloud(760, 1610, 1.3, 2) + tt.stones(-20, 1850, 1240, 120, 3, '#d9c8a2') + tt.R(-20, 1838, 1240, 14, 'url(#gd)') + tt.R(-20, 1962, 1240, 240, '#c9b68c')
    b += tt.put(tt.house(), 600, 1960, 1.36) + ''.join(tt.put(tt.pillar(), 600 + k * 108, 1974, 1.36) for k in (-1, 1)) + tt.cloud(600, 1940, .6, 3)
    return b + ''.join(tt.put(tt.bowed(c), 600 + k * x, y, z, -k) for k in (-1, 1) for x, y, z, c in ((60, 2030, 1.1, '#7a1f3a'), (180, 2034, 1.1, '#3a1f52'), (300, 2030, 1.1, '#5a2a14'), (420, 2034, 1.1, '#2a1658'), (540, 2030, 1.1, '#7a1f3a'), (110, 2088, 1.4, '#2a1658'), (260, 2092, 1.4, '#5a2a14'), (410, 2088, 1.4, '#7a1f3a'), (560, 2092, 1.4, '#3a1f52')))


def wilderness():
    import tract_wilderness as tw
    rows = lambda y, k, step, skip=(0, 0): ''.join(tw.put(tw.tent(*tw.TENTS[i % 4]), x, y + (i % 2) * 14 * k, k) for i, x in enumerate(range(-30, 1290, step)) if not skip[0] < x < skip[1])
    b = f'''<defs>{tw.DEFS}<linearGradient id="sk" x2="0" y2="1"><stop stop-color="#0b2029"/><stop offset=".55" stop-color="#14323f"/><stop offset=".72" stop-color="#4a3a48"/><stop offset=".84" stop-color="#c65c38"/></linearGradient></defs><rect {ALL} fill="url(#sk)"/>''' + tw.stars(1, 190, -690, 1500, 0, 1200)
    b += ''.join(tw.smoke(x, y, k, i, '#2a1a2c', '#54343c') for i, (x, y, k) in enumerate(((250, -560, 1.2), (950, -570, 1.2), (90, -450, 1), (1120, -450, 1), (420, -640, 1.1), (800, -640, 1.1)), 1)) + tw.put(tw.sinai(), 600, -120, 1.12) + tw.dunes(-150, '#3a2230', '#28161f', 5, -50, 1300, -60, 20) + ''.join(tw.put(tw.tent(*tw.TENTS[i % 4]), x, -66, .7) for i, x in enumerate(range(10, 1250, 98)))
    b += '<rect x="-20" y="-64" width="1240" height="34" fill="#28161f"/>'
    for c, e in (('#0b2029', 'stroke="#0b2029" stroke-width="22" stroke-linejoin="round"'), (0, '')):
        fit = lambda x, y, z, fill, w, wide: text(x, y, z, 'Rakkas', 400, c or fill, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs" {e}')
        b += fit(56, 158, 226, '#ffd98a', 'JESUS', 520) + fit(628, 158, 226, '#ff8a35', 'KILLS!', 520)
    b += '<path d="M150 206H1050V1072H150Z" fill="#c4602f"/><path d="M164 220H1036V1058H164Z" fill="#fff3d8"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="#14283a">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#a8301c" d="{cores()}"/>')
    b += '<rect x="190" y="1096" width="820" height="92" rx="6" fill="#f6e6c4"/>' + text(600, 1161, 56, 'Cabin', 700, '#2e1712', addr('wilderness'), 'text-anchor="middle"')
    b += tw.mesas(1760, '#4a2a3a', '#33192c', 3, -100, 1300, 2300, 170) + tw.dunes(1790, '#7a3a30', '#542428', 2, -100, 1300, 2300) + rows(1810, .8, 104, (420, 780)) + rows(1880, 1.05, 134, (300, 900)) + tw.put(tw.pillar_fire(560, 56), 600, 1800) + tw.put(tw.dwelling(), 600, 1985, 1.8) + tw.dunes(2010, '#8f4a30', '#6b3026', 9, -100, 1300, 2300, 10) + rows(2070, 1.5, 180)
    for c, e in (('#0b2029', 'stroke="#0b2029" stroke-width="22" stroke-linejoin="round"'), ('#ffd98a', '')): b += ''.join(text(90, y, 156, 'Rakkas', 400, c, w, f'textLength="1020" lengthAdjust="spacingAndGlyphs" {e}') for y, w in ((1316, 'REPENT BEFORE'), (1444, "IT'S TOO LATE!")))
    return b


def sodom():
    import tract_sodom as so
    b = f'''<defs>{so.DEFS}<linearGradient id="sk" x2="0" y2="1"><stop stop-color="#210606"/><stop offset=".5" stop-color="#5a100a"/><stop offset=".85" stop-color="#b52a10"/></linearGradient></defs><rect {ALL} fill="url(#sk)"/><circle cx="600" cy="1750" r="900" fill="url(#hot)"/>'''
    b += so.hail(7, 34, -620, 1500, 0, 1250, s0=16, s1=32) + so.town(12, -130, '#260c0b', '#120506', so.SULFUR, -60, 1260, 1.5, 0, True) + so.flames(2, -110, 170, so.RED, -60, 1260, 80) + so.flames(5, -90, 110, so.ORANGE, -60, 1260, 70) + so.flames(6, -70, 60, so.SULFUR, -60, 1260, 56)
    b += '<path d="M-20 -62L1220 -92V214L-20 204Z" fill="#120a0a"/>'
    fit = lambda x, y, z, fill, w, wide, e='': f'<g transform="rotate(-1.2 600 {y}) skewX(-5)">' + ''.join(text(x + y * .087 + d, y + d, z, 'Rubik Dirt', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"') for d, c in ((12, '#210606'), (8, '#8f1308'), (6, '#8f1308'), (4, '#d3200f'), (2, '#d3200f'), (0, fill))) + '</g>'
    b += fit(44, 152, 196, so.SULFUR, 'JESUS', 530) + fit(620, 152, 196, so.SULFUR, 'KILLS!', 530)
    b += f'<path d="M140 200L1056 200V1078H140Z" fill="{so.RED}"/><rect x="156" y="216" width="884" height="846" fill="#fff6d8"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{so.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#b8180a" d="{cores()}"/>')
    b += f'<path d="M206 1096H1024L994 1188H176Z" fill="{so.INK}"/>' + text(600, 1163, 68, 'Barlow Condensed', 800, so.SULFUR, addr('sodom'), 'text-anchor="middle"')
    b += so.town(4, 1800, '#260c0b', '#120506', so.SULFUR, -60, 1260, 1.7, 2200, True) + so.flames(2, 1880, 300, so.RED, -60, 1260, 90) + so.flames(5, 1900, 200, so.ORANGE, -60, 1260, 80) + so.flames(6, 1930, 120, so.SULFUR, -60, 1260, 66)
    b += '<path d="M-20 2200V2010Q300 1950 640 1990T1220 1940V2200Z" fill="#0d0606"/>' + so.put(so.salt(), 300, 2010, 1.35) + ''.join(so.put(so.man('#0d0606', 1, (30, -50), (-22, -42), woman=w, skirt=2 * w), x, y, k) for x, y, k, w in ((920, 1974, 2, 0), (790, 1984, 1.7, 1), (670, 1992, 1.65, 1)))
    return b + fit(96, 1330, 142, '#fff6d8', 'REPENT BEFORE', 1000) + fit(96, 1468, 142, '#fff6d8', "IT'S TOO LATE!", 1000)

def eden():
    import tract_eden as te, tract_ark as ta
    b = f'''<defs>{te.DEFS}<pattern id="wp" width="340" height="340" patternUnits="userSpaceOnUse"><g transform="scale(1.3077)">{te.tile('#164a3f', '#123d34', '#1b5548', ('#2a6654', '#1a5043', '#3a7a62'))}</g></pattern></defs><rect {ALL} fill="{te.NIGHT}"/><rect {ALL} fill="url(#wp)"/>'''
    b += te.C(600, -330, 560, 'url(#lt)', 'opacity=".55"') + ''.join(te.put(te.tree(4), x, -30, 1.05) for x in (150, 1050)) + te.put(te.tree(3, fr=(te.FRUIT,), n=11, H=450, W=265), 600, -34, 1.42) + te.put(te.serpent(1.05), 600, -34, 1.42) + te.undergrowth(4, -30, -40, 1240, 1.2)
    b += '<path d="M-20 -30H1220V206H-20Z" fill="#0c2a26"/><path d="M-20 -30H1220" stroke="#e3ab3f" stroke-width="5"/>'
    fit = lambda x, y, z, fill, w, wide: text(x, y + 6, z, 'Elsie Swash Caps', 900, '#7a4a1c', w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"') + text(x, y, z, 'Elsie Swash Caps', 900, fill, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += fit(70, 156, 196, '#f3cf6a', 'JESUS', 510) + fit(636, 156, 196, '#f3cf6a', 'KILLS!', 494)
    b += '<rect x="142" y="206" width="916" height="866" rx="8" fill="#e3ab3f"/><rect x="150" y="214" width="900" height="850" rx="4" fill="#0c2a26"/><rect x="160" y="224" width="880" height="830" fill="#f6ecd2"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="#143f35">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#c8352a" d="{cores()}"/>')
    b += '<rect x="190" y="1096" width="820" height="92" rx="6" fill="#f6ecd2"/>' + text(600, 1160, 56, 'Alegreya', 800, '#1d2a1c', addr('eden'), 'text-anchor="middle"')
    b += fit(90, 1330, 136, '#f3cf6a', 'REPENT BEFORE', 1020) + fit(90, 1468, 136, '#f3cf6a', "IT<tspan dx='-8'>'</tspan><tspan dx='-26'>S</tspan> TOO LATE!", 1020)
    b += te.P('#2f6b45', 'M-20 2200V1770Q300 1700 600 1716T1220 1760V2200Z') + ''.join(te.put(te.tree(s, fr=(te.GOLD, '#fff0b0', te.FRUIT), n=7, H=300, W=180), x, y, .86) for s, x, y in ((5, 130, 1780), (8, 1070, 1776))) + f'<g transform="translate(600 1730) scale(1.5 1.9) translate(-450 0)">{te.river()}</g>'
    return b + te.undergrowth(3, 2110, -40, 1240, 1.3)

def babel():
    import tract_babel as bb
    g, gy, ga = bb.tower(); W = bb.LINE
    b = f'<defs><pattern id="gr" width="100" height="100" patternUnits="userSpaceOnUse"><path fill="none" stroke="#fff" stroke-opacity=".09" stroke-width="1.5" d="M20 0V100M40 0V100M60 0V100M80 0V100M0 20H100M0 40H100M0 60H100M0 80H100"/><path fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="2" d="M0 0V100M0 0H100"/></pattern></defs><rect {ALL} fill="{bb.BLUE}"/><rect {ALL} fill="url(#gr)"/>'
    b += bb.L('M-20 -74H1220M600 0V-690', W, 2, 'opacity=".5" stroke-dasharray="34 10 6 10"') + bb.put(g, 600, -92, 1.36) + bb.put(bb.poles(-30, 0, -104, 56, W), 600 - ga * .62, -92 + (gy + 70 + ga * .2) * 1.36, 1.36) + bb.put(bb.hoist(W, bb.BLUE), 600 + ga * .7, -92 + (gy + 70 + ga * .19) * 1.36, 1.36) + bb.dimension(192, 1008, -8) + bb.upright(-92, -92 + gy * 1.36, 1090)
    b += ''.join(bb.put(bb.man(W, 1, (26, -52)), x, -46, .6, k) for x, k in ((300, 1), (370, 1), (820, -1), (900, -1), (60, 1), (1150, -1)))
    fit = lambda x, y, z, fill, w, wide: text(x, y, z, 'Saira Stencil One', 400, fill, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += fit(56, 172, 206, '#fff', 'JESUS', 520) + fit(628, 172, 206, '#fff', 'KILLS!', 520)
    b += f'<rect x="136" y="202" width="928" height="870" fill="{bb.TAR}"/><clipPath id="cw"><rect x="142" y="208" width="916" height="858"/></clipPath><g clip-path="url(#cw)">{bb.wall(1070, 37, 5, x0=140, x1=1070, bw=66, bh=20, cut=False)}</g><rect x="168" y="230" width="864" height="816" fill="#f7ecd2" stroke="{bb.TAR}" stroke-width="5"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{bb.TAR}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#a8401f" d="{cores()}"/>')
    b += f'<rect x="190" y="1096" width="820" height="92" fill="{bb.BLUE}" stroke="{W}" stroke-width="4"/>' + text(600, 1160, 52, 'IBM Plex Sans', 700, '#fff', addr('babel'), 'text-anchor="middle"')
    b += fit(96, 1330, 140, '#fff', 'REPENT BEFORE', 1008) + fit(96, 1466, 140, '#fff', "IT'S TOO LATE!", 1008)
    b += bb.scatter(4, 34, 40, 1160, 1540, 1760, '#fff', (.4, .95), .9, 120) + bb.wall(2220, 10, 3, x0=-20, x1=1230, bw=92, bh=32)
    return b + ''.join(bb.put(bb.man(bb.TAR, 1, (34, -66), (-20, -46)), x, 1902, 1.9, k) for x, k in ((130, -1), (480, 1), (760, -1), (1080, 1))) + bb.put(bb.pile(bb.BRICK, bb.TAR, 3, 4), 622, 1902, 1.5)

def goliath():
    import tract_goliath as gl
    b = f'<defs>{gl.DEFS}</defs><rect {ALL} fill="{gl.RED}"/>' + gl.P(gl.HILL, 'M-20 210V-260L160 -300L340 -262L520 -190L680 -190L860 -262L1040 -300L1220 -262V210Z') + gl.army(4, -10, 1220, -262, gl.INK, 1.1)
    b += gl.P('#1d3c45', 'M-20 210V-74L400 -92L800 -78L1220 -92V210Z') + gl.put(gl.david(), 616, -36, 1.9) + f'<g transform="translate(600 -20) scale(1.12) translate(-450 -634)">{gl.between()}</g>'
    b += gl.G(gl.INK, [(-20, -20), (1220, -34), (1220, 206), (-20, 206)])
    fit = lambda x, y, z, fill, w, wide, a=0: f'<g transform="rotate({a} {x} {y})">' + text(x, y, z, 'Londrina Solid', 900, fill, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"') + '</g>'
    b += fit(58, 168, 232, gl.CREAM, 'JESUS', 510, -1) + fit(630, 160, 232, gl.RED, 'KILLS!', 512, 1)
    b += gl.G(gl.INK, [(134, 214), (1060, 200), (1070, 1068), (142, 1078)]) + gl.G(gl.CREAM, [(162, 236), (1036, 226), (1044, 1046), (168, 1052)])
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{gl.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{gl.RED}" d="{cores()}"/>')
    b += gl.G(gl.LIT, [(186, 1100), (1010, 1092), (1018, 1186), (194, 1192)]) + text(600, 1163, 58, 'Karla', 800, gl.INK, addr('goliath'), 'text-anchor="middle"')
    b += fit(90, 1336, 176, gl.CREAM, 'REPENT BEFORE', 1020, -.8) + fit(90, 1486, 176, gl.INK, "IT'S TOO LATE!", 1020, .6)
    b += gl.P('#c8923e', 'M-20 2220V1880L300 1850L700 1884L1220 1856V2220Z') + ''.join(gl.put(gl.fleeing(gl.INK), x, y, 1) for x, y in ((880, 1874), (980, 1880), (1080, 1872), (1170, 1876))) + gl.put(gl.david(False, False), 470, 1950, 2.3) + gl.put(gl.sword(), 580, 1718, 1.75)
    return b + gl.put(gl.fallen(), 600, 2046, 1.9)

def spirits():
    import tract_spirits as sv
    b = f'<defs><pattern id="ni" width="180" height="180" patternUnits="userSpaceOnUse">{sv.plain()}</pattern><pattern id="go" width="90" height="90" patternUnits="userSpaceOnUse" patternTransform="scale(1.15)">{sv.gold()}</pattern></defs><rect {ALL} fill="{sv.GROUT}"/><rect {ALL} fill="url(#ni)"/>'
    b += f'<g transform="translate(0 -700)">{sv.before_the_throne(-10, 1210, 690, 600, 190, 652, 84, 92, 104, 1, 10)}</g>'
    b += f'<rect x="-20" y="-10" width="1240" height="214" fill="{sv.GROUT}"/><path d="M-20 -8H1220M-20 202H1220" stroke="{sv.GOLD}" stroke-width="6"/>'
    fit = lambda x, y, z, w, wide: text(x, y, z, 'Cinzel', 900, 'url(#go)', w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += fit(50, 170, 198, 'JESUS', 530) + fit(634, 170, 198, 'KILLS!', 516)
    b += f'<rect x="132" y="204" width="936" height="870" fill="{sv.GROUT}"/><g transform="translate(132 204)">' + ''.join(f'<rect x="{x}" y="{y}" width="21" height="21" fill="{(sv.GOLD, sv.RED, sv.LIT, sv.BLUE)[(x + y) // 24 % 4]}"/>' for x in range(1, 930, 24) for y in range(1, 860, 24) if x < 20 or x > 905 or y < 20 or y > 838) + '</g><rect x="162" y="232" width="876" height="814" fill="#fff8e0"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{sv.NIGHT}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#b8301a" d="{cores()}"/>')
    b += f'<rect x="190" y="1096" width="820" height="92" fill="{sv.GROUT}" stroke="{sv.GOLD}" stroke-width="5"/>' + text(600, 1160, 54, 'Gentium Book Plus', 700, '#fff8e0', addr('spirits'), 'text-anchor="middle"')
    b += f'<rect x="-20" y="1206" width="1240" height="284" fill="{sv.GROUT}"/><path d="M-20 1208H1220M-20 1488H1220" stroke="{sv.GOLD}" stroke-width="6"/>' + fit(80, 1332, 132, 'REPENT BEFORE', 1040) + fit(80, 1456, 132, "IT'S TOO LATE!", 1040)
    return b + f'<g transform="translate(0 1492)">{sv.one_lampstand(620, -10, 1210, 600, 170, 380, 130, 24)}</g>'

def ezekiel10():
    import tract_ezekiel as ez
    b = f'<defs>{ez.DEFS}<linearGradient id="tt" x2="0" y2="1"><stop stop-color="#fbe3a0"/><stop offset=".5" stop-color="#d9a63c"/><stop offset=".56" stop-color="#94651d"/><stop offset="1" stop-color="#fbe3a0"/></linearGradient></defs><rect {ALL} fill="{ez.INK}"/>'
    b += ez.put(ez.throne(), 600, -330, 1.12) + ''.join(ez.put(ez.fire(130, 260, s), x, 0) for s, x in ((1, 90), (5, 600), (2, 1110))) + ''.join(ez.put(ez.cherub(), x, -28, .64) for x in (147, 449, 751, 1053)) + ''.join(ez.put(ez.wheel(), x, -62, .46) for x in (244, 546, 654, 956))
    b += f'<rect x="-20" y="-14" width="1240" height="222" fill="{ez.INK}"/><path stroke="{ez.GOLD}" stroke-width="5" d="M-20 -12H1220"/><path stroke="{ez.GOLD}" stroke-width="2.5" d="M-20 -2H1220"/>'
    fit = lambda x, y, z, w, wide: text(x, y, z, 'Limelight', 400, 'url(#tt)', w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += fit(50, 172, 212, 'JESUS', 530) + fit(634, 172, 212, 'KILLS!', 520)
    b += ''.join(f'<rect x="{600-w}" y="{y}" width="{2*w}" height="{h}" fill="{c}"/>' for w, y, h, c in ((470, 204, 870, ez.GOLD), (464, 210, 858, ez.INK), (456, 218, 842, ez.GOLD), (452, 222, 834, ez.INK), (440, 232, 814, '#fff8e8')))
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{ez.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{ez.EMBER}" d="{cores()}"/>')
    b += f'<rect x="190" y="1096" width="820" height="92" fill="{ez.DEEP}" stroke="{ez.GOLD}" stroke-width="4"/>' + text(600, 1160, 52, 'Spectral', 800, ez.LIT, addr('ezekiel10'), 'text-anchor="middle"')
    b += fit(80, 1326, 132, 'REPENT BEFORE', 1040) + fit(80, 1466, 132, "IT'S TOO LATE!", 1040)
    b += ez.fan(600, 1500, 0, 1100, '#2a1410', 41, 180, 360, .5) + ez.falling(1, 11, 20, 1180, 1690, 1810, (13, 20)) + ez.city(5, 1960, '#241a16', ez.GOLD, 2200, -40, 1240, 1.5, ez.LIT)
    return b + ''.join(ez.put(ez.fire(150, 190, s), x, 2110) for s, x in ((1, 80), (2, 330), (3, 600), (4, 860), (5, 1120)))



def code():
    import tract_falling as fc
    b = f'<defs>{fc.defs()}{fc.PILLS}{fc.LIGHT}</defs><rect {ALL} fill="{fc.BLACK}"/>' + fc.rain(12, 14, 1200, -700, 2110, 40, 1.12, 1, .85)
    b += '<circle cx="600" cy="80" r="620" fill="url(#lo)" opacity=".3"/>' + f'<rect x="30" y="-26" width="1140" height="238" fill="{fc.BLACK}" stroke="{fc.GREEN}" stroke-width="4"/>'
    fit = lambda x, y, z, w, wide, c=fc.WHITE: text(x, y, z, 'Share Tech Mono', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs" stroke="{c}" stroke-width="5"')
    b += f'<g style="filter:drop-shadow(0 0 12px {fc.GREEN})">' + fit(56, 176, 236, 'JESUS', 510) + fit(616, 176, 236, 'KILLS!', 530) + '</g>'
    b += f'<rect x="138" y="206" width="924" height="866" fill="{fc.BLACK}" stroke="{fc.GREEN}" stroke-width="5"/><rect x="156" y="222" width="888" height="834" fill="#dcffe7"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="#02210d">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#063d1a" d="{cores()}"/>')
    b += f'<rect x="150" y="1096" width="900" height="92" fill="{fc.BLACK}" stroke="{fc.GREEN}" stroke-width="4"/>' + text(600, 1160, 50, 'JetBrains Mono', 800, fc.PALE, addr('code'), 'text-anchor="middle"')
    b += f'<rect x="60" y="1214" width="1080" height="290" fill="{fc.BLACK}" stroke="{fc.GREEN}" stroke-width="4"/>' + fit(90, 1336, 130, 'REPENT BEFORE', 1020, fc.GREEN) + fit(90, 1470, 130, "IT'S TOO LATE!", 1020, fc.GREEN)
    return b + '<circle cx="600" cy="1800" r="420" fill="url(#lo)" opacity=".5"/>' + fc.put(fc.table(), 600, 1830, 1.9) + fc.put(fc.pill('pr', -10), 390, 1790, 1.75) + fc.put(fc.pill('pb', 10), 810, 1790, 1.75) + fc.put(fc.pill('pr', -24), 330, -440, 2.1) + fc.put(fc.pill('pb', 20), 860, -400, 2.1)



def soap():
    import tract_soap as so
    b = f'<defs>{so.DEFS}{noise("gr", ".5", 3, "0 0 0 0 .07 0 0 0 0 .07 0 0 0 0 .06 0 1 0 0 -.45")}{noise("st", ".004 .0015", 5, "0 0 0 0 .07 0 0 0 0 .07 0 0 0 0 .05 2.4 0 0 0 -1.1")}</defs><rect {ALL} fill="#7a7769"/><rect {ALL} filter="url(#st)"/><rect {ALL} filter="url(#gr)"/>'
    b += so.L(''.join(f'M0 {y}H1200' for y in range(-560, 1500, 180)), '#4f4c42', 5, 'opacity=".6"') + so.put(so.pipe(0, x0=-20, x1=700, joints=(90, 330, 620)), 0, -640, 1.8) + so.put(so.bulb(190, 560), 600, -640, 1.25)
    b += so.bubbles(8, 18, 60, 1140, -380, -110, 34)
    b += f'<rect x="28" y="4" width="1144" height="222" rx="62" fill="{so.DEEP}"/><rect x="28" y="-24" width="1144" height="222" rx="62" fill="url(#so)"/><rect x="38" y="-14" width="1124" height="202" rx="54" fill="none" stroke="{so.SHINE}" stroke-width="5" opacity=".8"/>'
    fit = lambda x, y, z, w, wide, c, k='': text(x, y, z, 'Bowlby One', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"{k}')
    b += ''.join(fit(82, 154 + d, 176, 'JESUS', 500, c) + fit(622, 154 + d, 176, 'KILLS!', 496, c) for d, c in ((5, so.SHINE), (-4, '#6d1f38'), (0, '#a83a5b')))
    b += f'<g transform="rotate(-.4 600 640)"><rect x="160" y="246" width="894" height="828" fill="{so.INK}" opacity=".5"/><rect x="150" y="234" width="900" height="828" fill="#fffdf6"/></g>' + ''.join(f'<rect x="-70" y="-20" width="140" height="40" fill="#d8cf9a" fill-opacity=".9" transform="translate({x} {y}) rotate({a})"/>' for x, y, a in ((160, 1056, 40), (1040, 1050, -42)))
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{so.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#6d1f38" d="{cores()}"/>')
    b += f'<rect x="150" y="1100" width="900" height="88" fill="{so.PAPER}"/>' + text(600, 1160, 50, 'Courier Prime', 700, so.INK, addr('soap'), 'text-anchor="middle"')
    b += f'<rect x="60" y="1226" width="1080" height="300" rx="70" fill="{so.DEEP}"/><rect x="60" y="1204" width="1080" height="300" rx="70" fill="url(#so)"/><rect x="70" y="1214" width="1060" height="280" rx="62" fill="none" stroke="{so.SHINE}" stroke-width="5" opacity=".8"/>'
    b += ''.join(fit(110, 1334 + d, 104, 'REPENT BEFORE', 980, c) + fit(110, 1460 + d, 104, "IT'S TOO LATE!", 980, c) for d, c in ((4, so.SHINE), (-3, '#6d1f38'), (0, '#a83a5b')))
    b += f'<rect x="-20" y="1720" width="1240" height="420" fill="{so.FLOOR}"/><rect x="-20" y="1716" width="1240" height="8" fill="{so.INK}"/><ellipse cx="600" cy="1890" rx="560" ry="100" fill="#d9cf6a" opacity=".3"/>'
    return b + ''.join(so.put(so.bar(), x, y, 1.9) for x, y in ((385, 1800), (815, 1808), (600, 1650))) + so.put(so.suds(5, 480, 90, 60, 8, 28), 600, 1960, 2) + so.bubbles(4, 12, 80, 1120, 1540, 1680, 28)



def masks():
    import tract_masks as mk
    b = f'<defs>{mk.DEFS}<linearGradient id="tt" x2="0" y2="1"><stop stop-color="#fff0bd"/><stop offset=".55" stop-color="#e2b257"/><stop offset="1" stop-color="#a8752a"/></linearGradient></defs><rect {ALL} fill="{mk.NIGHT}"/>' + mk.checks(1760, 360, 600, -20, 1220, step=260, rows=7)
    b += mk.C(600, -300, 640, 'url(#cg)') + mk.C(600, 1700, 700, 'url(#cg)') + ''.join(mk.put(mk.curtain(0, 330, 2500, 8, .4, 3), x, -640, 1, k) for x, k in ((-10, 1), (1210, -1)))
    b += ''.join(mk.put(mk.candle(h, w), x, -40, 1.5) for x, h, w in ((330, 90, 24), (392, 50, 26), (808, 56, 26), (872, 96, 24))) + mk.put(mk.fullface(), 600, -262, 1.32) + mk.valance(-20, 1220, -560, 5, 76)
    fit = lambda x, y, z, w, wide: text(x, y, z, 'Abril Fatface', 400, 'url(#tt)', w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    panel = lambda y, h: f'<rect x="36" y="{y}" width="1128" height="{h}" fill="{mk.BLACK}" stroke="{mk.GOLD}" stroke-width="6"/><rect x="48" y="{y+12}" width="1104" height="{h-24}" fill="none" stroke="{mk.GOLD}" stroke-width="2"/>'
    b += panel(-36, 244) + fit(74, 164, 198, 'JESUS', 520) + fit(640, 164, 198, 'KILLS!', 486)
    b += f'<rect x="138" y="204" width="924" height="872" fill="{mk.GOLD}"/><rect x="146" y="212" width="908" height="856" fill="{mk.BLACK}"/><rect x="154" y="220" width="892" height="840" fill="#fffaf0"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="#1a0509">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{mk.RED}" d="{cores()}"/>')
    b += f'<rect x="150" y="1096" width="900" height="92" fill="{mk.CREAM}" stroke="{mk.GOLD}" stroke-width="5"/>' + text(600, 1160, 58, 'Cormorant Garamond', 700, mk.BLACK, addr('masks'), 'text-anchor="middle"')
    b += panel(1216, 304) + fit(84, 1350, 122, 'REPENT BEFORE', 1032) + fit(84, 1480, 122, "IT'S TOO LATE!", 1032)
    return b + ''.join(mk.put(mk.candelabra(), x, 2010, 1.25) for x in (235, 965)) + mk.put(mk.half('go', mk.RED, (mk.RED, mk.WINE)), 600, 1850, 1.5)



def noir():
    import tract_noir as no
    hat, phone, camera, lamp, photo = no.shelf()
    b = f'<defs>{no.DEFS}<linearGradient id="ev" x2="0" y2="1"><stop stop-color="#5e2c13"/><stop offset=".22" stop-color="#d98a32"/><stop offset=".3" stop-color="#f6c672"/><stop offset=".5" stop-color="#8a4a20"/><stop offset="1" stop-color="#24140c"/></linearGradient></defs><rect {ALL} fill="url(#ev)"/>'
    b += no.C(330, -330, 74, '#fff3cc') + no.put(no.city(12, 0, '#8a4a20', None, 0, 1200, 60, 150), 0, 20, 1.6) + no.put(no.tower(0, '#6a3517', no.GLOW), 600, 0, 1.42) + no.put(no.city(3, 0, '#4a2413', no.AMBER, 0, 1200, 30, 92), 0, 20, 1.5) + ''.join(no.put(no.palm(h, s), x, 20, k) for x, h, s, k in ((110, 250, 1, 1.5), (215, 180, 4, 1.4), (1010, 260, 2, 1.5), (1120, 190, 6, 1.4)))
    b += no.L(''.join(f'M0 {y}H1200' for y in range(-560, -30, 50)), no.INK, 16, 'opacity=".2"') + no.slats(6, 1240, 26, -712, '#e6c78f', '#6d4626', -20)
    b += f'<rect x="-20" y="-40" width="1240" height="256" fill="{no.INK}"/><path stroke="{no.AMBER}" stroke-width="5" d="M-20 -38H1220M-20 214H1220"/>'
    fit = lambda x, y, z, w, wide, c: text(x, y, z, 'Righteous', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += ''.join(fit(48 + d, 170 + d, 226, 'JESUS', 540, c) + fit(632 + d, 170 + d, 226, 'KILLS!', 516, c) for d, c in ((8, no.RUST), (4, no.RUST), (0, no.CREAM)))
    b += f'<rect x="138" y="216" width="924" height="856" fill="{no.TAN}"/><rect x="150" y="228" width="900" height="832" fill="#fff6df"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{no.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{no.RUST}" d="{cores()}"/>')
    b += f'<rect x="150" y="1096" width="900" height="92" fill="{no.INK}" stroke="{no.AMBER}" stroke-width="4"/>' + text(600, 1158, 46, 'Libre Caslon Text', 700, no.CREAM, addr('noir'), 'text-anchor="middle"')
    b += fit(80, 1332, 138, 'REPENT BEFORE', 1040, no.GLOW) + fit(80, 1476, 138, "IT'S TOO LATE!", 1040, no.GLOW)
    b += f'<rect x="-20" y="1880" width="1240" height="240" fill="{no.BROWN}"/><rect x="-20" y="1880" width="1240" height="26" fill="{no.SEPIA}"/><rect x="-20" y="1880" width="1240" height="8" fill="{no.TAN}"/>'
    return b + no.put(lamp(), 960, 1950, 2.1) + no.put(phone(), 640, 1946, 2) + no.put(hat(), 320, 1920, 2) + no.put(photo(-6, 1), 470, 2060, 1.5) + no.put(photo(5, 0), 640, 2064, 1.5)



def clock():
    import tract_clock as ck
    b = f'<defs>{ck.DEFS}<linearGradient id="ev" x2="0" y2="1"><stop stop-color="#0c1230"/><stop offset=".24" stop-color="#3a4a9a"/><stop offset=".5" stop-color="#1a2350"/><stop offset="1" stop-color="#070a18"/></linearGradient><linearGradient id="tt" x2="0" y2="1"><stop offset=".08" stop-color="#fff"/><stop offset=".3" stop-color="#8fb0e8"/><stop offset=".49" stop-color="#eaf2ff"/><stop offset=".51" stop-color="#26357a"/><stop offset=".64" stop-color="#8a4584"/><stop offset=".8" stop-color="#ff8a3e"/><stop offset="1" stop-color="#ffe08a"/></linearGradient></defs><rect {ALL} fill="url(#ev)"/>'
    b += ck.C(600, -420, 620, 'url(#fl)', 'opacity=".8"') + ck.bolt(9, 1010, -720, 600, -510, 13, 5) + ck.put(ck.tower(), 600, 20, 1.01) + ck.C(600, -512, 70, 'url(#fl)')
    b += f'<rect x="-20" y="-34" width="1240" height="250" fill="{ck.INK}"/><path stroke="{ck.MIST}" stroke-width="5" d="M-20 -32H1220M-20 214H1220"/>'
    fit = lambda x, y, z, w, wide, c, k='': text(x, y, z, 'Russo One', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"{k}')
    b += fit(46, 170, 218, 'JESUS', 546, 'url(#tt)', ' stroke="#fff" stroke-width="4"') + fit(640, 170, 218, 'KILLS!', 514, 'url(#tt)', ' stroke="#fff" stroke-width="4"')
    b += f'<rect x="136" y="218" width="928" height="854" rx="22" fill="url(#dm)" stroke="{ck.INK}" stroke-width="4"/><rect x="152" y="230" width="896" height="830" rx="12" fill="#f8fbff" stroke="{ck.INK}" stroke-width="4"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{ck.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#1f3a94" d="{cores()}"/>')
    b += f'<rect x="150" y="1096" width="900" height="92" rx="12" fill="#05070f" stroke="{ck.MIST}" stroke-width="5"/>' + text(600, 1159, 50, 'Chakra Petch', 700, ck.AMBER, addr('clock'), 'text-anchor="middle"')
    b += ck.put(ck.road(400, 40, 3), 600 - 450 * 1.42, 1545, 1.42)
    return b + ''.join(fit(80, y, 130, t, 1040, c, k) for c, k in ((ck.INK, f' stroke="{ck.INK}" stroke-width="22" stroke-linejoin="round"'), (ck.AMBER, '')) for y, t in ((1326, 'REPENT BEFORE'), (1460, "IT'S TOO LATE!")))



def bats():
    import tract_bats as bt
    b = f'<defs>{bt.DEFS}{noise("cl", ".003 .007", 11, "0 0 0 0 .42 0 0 0 0 .53 0 0 0 0 .58 2.6 0 0 0 -1.05", 5)}</defs><rect {ALL} fill="#0e151d"/><rect {ALL} filter="url(#cl)"/>'
    b += '<path fill="url(#bm)" opacity=".3" d="M540 1720L-60 -60H1260L660 1720Z"/>' + ''.join(bt.put(bt.bat(k), x, y, s) for x, y, s, k in ((600, -330, 2.4, .5), (240, -470, 1.2, -.6), (960, -480, 1.3, .1), (180, -190, 1.1, .8), (1010, -180, 1.2, -.3))) + bt.flock(5, 26, 20, 1180, -680, -120, .8, 1.6)
    b += bt.rain(8, 300, 0, 1260, -720, 2100, l=90) + f'<rect x="20" y="-46" width="1160" height="262" rx="120" fill="#f3f4dc" opacity=".35"/><rect x="34" y="-34" width="1132" height="240" rx="110" fill="#f8f9e6"/>'
    fit = lambda x, y, z, w, wide, c: text(x, y, z, 'Germania One', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += fit(92, 172, 236, 'JESUS', 490, bt.INK) + fit(626, 172, 236, 'KILLS!', 482, bt.INK)
    b += f'<rect x="138" y="216" width="924" height="856" fill="url(#st)" stroke="{bt.INK}" stroke-width="6"/><rect x="152" y="230" width="896" height="830" fill="#f4f6e6" stroke="{bt.INK}" stroke-width="4"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{bt.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#24384a" d="{cores()}"/>')
    b += f'<rect x="150" y="1096" width="900" height="92" fill="{bt.INK}" stroke="{bt.STONE}" stroke-width="5"/>' + text(600, 1160, 60, 'Grenze', 800, bt.LAMP, addr('bats'), 'text-anchor="middle"')
    b += bt.put(bt.skyline(3, 0, '#2c4152', 260, 460, -20, 640, 0, '#1f2e3a'), 0, 2060, 1.95) + bt.put(bt.skyline(17, 0, '#17242f', 60, 150, -20, 640), 0, 2110, 1.95)
    b += ''.join(fit(80, y, 144, t, 1040, c).replace('<text', f'<text{k}') for c, k in ((bt.INK, f' stroke="{bt.INK}" stroke-width="26" stroke-linejoin="round"'), (bt.LAMP, '')) for y, t in ((1332, 'REPENT BEFORE'), (1472, "IT'S TOO LATE!")))
    return b + bt.put(bt.gargoyle(), 880, 2000, 2.3) + f'<rect x="-20" y="2000" width="1240" height="130" fill="#33434f" stroke="{bt.INK}" stroke-width="6"/>' + bt.put(bt.searchlight(), 260, 2000, 1.9)



def stripes():
    import tract_stripes as ss
    b = f'<defs>{ss.DEFS}</defs><g transform="translate(-40 -720)">{ss.warp(5, 1290, 2880, 16, sway=26)}</g>'
    b += ss.C(600, -330, 360, ss.INK) + ss.C(600, -330, 336, ss.VIOLET) + ss.C(790, -480, 84, '#e9f7b0') + ss.put(ss.tree(330, 4), 330, -50, 1.1) + ss.put(ss.tree(330, 7), 870, -50, 1.1, -1) + ss.put(ss.house(), 594, -56, 1.12)
    b += f'<g transform="rotate(-1.2 600 90)"><path fill="{ss.INK}" d="M10 -52L1190 -40L1180 222L22 214Z"/><path fill="{ss.VIOLET}" d="M24 -38L1174 -26L1166 208L36 200Z"/>'
    fit = lambda x, y, z, w, wide, c, k='': text(x, y, z, 'Londrina Solid', 900, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"{k}')
    two = lambda x, y, z, w, wide: fit(x, y, z, w, wide, ss.INK, f' stroke="{ss.INK}" stroke-width="24" stroke-linejoin="round"') + fit(x, y, z, w, wide, ss.GREEN)
    b += two(66, 176, 248, 'JESUS', 520) + two(638, 176, 248, 'KILLS!', 494) + '</g>'
    b += f'<rect x="136" y="214" width="928" height="858" fill="{ss.INK}"/><rect x="150" y="228" width="900" height="832" fill="#fbf9ee"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 259, 760, f'<g fill="{ss.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{ss.VIOLET}" d="{cores()}"/>')
    b += f'<rect x="140" y="1092" width="920" height="98" fill="{ss.INK}"/>' + text(600, 1158, 46, 'Bitter', 800, ss.GREEN, addr('stripes'), 'text-anchor="middle"')
    b += f'<path fill="{ss.INK}" d="M40 1216L1160 1206L1150 1510L54 1500Z"/><path fill="{ss.PLUM}" d="M54 1230L1146 1220L1137 1496L67 1487Z"/>' + fit(96, 1346, 144, 'REPENT BEFORE', 1006, ss.GREEN) + fit(96, 1474, 144, "IT'S TOO LATE!", 1006, ss.GREEN)
    b += f'<path fill="{ss.SAND}" stroke="{ss.INK}" stroke-width="12" d="M-30 2130V1960Q160 1880 420 1940T900 1930T1240 1950V2130Z"/>'
    w = ss.tube([(150, 270), (150, 130), (110, 30), (30, -10), (-50, 20)], 34, 34, ss.INK, ss.PAPER, 25, '#5b2a86') + ss.put(ss.maw(1), -96, 34)
    return b + ss.C(520, 1730, 200, ss.VIOLET, f'stroke="{ss.INK}" stroke-width="12"') + ss.put(w, 620, 1660, 1.55) + f'<path fill="{ss.SAND}" d="M-30 2130V2030Q300 1980 700 1990T1240 1970V2130Z"/>'



def lanes():
    import tract_lanes as ln
    b = f'<defs>{ln.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="url(#wa)"/>'
    b += ''.join(ln.put(ln.star(r, 16, c, h), x, y) for x, y, r, c, h in ((600, -400, 250, ln.GOLD, ln.ORANGE), (180, -520, 120, ln.SEA, ln.CREAM), (1030, -560, 130, ln.ORANGE, ln.GOLD), (190, -180, 100, ln.ORANGE, ln.GOLD), (1010, -190, 104, ln.SEA, ln.CREAM), (90, 560, 78, ln.GOLD, ln.RED), (1110, 700, 78, ln.ORANGE, ln.GOLD)))
    fit = lambda x, y, z, wide, c, k='': text(x, y, z, 'Shrikhand', 400, c, 'JESUS KILLS!', f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"{k}')
    b += f'<g transform="rotate(-2 600 90)"><rect x="14" y="-44" width="1172" height="244" rx="110" fill="{ln.INK}"/><rect x="24" y="-34" width="1152" height="224" rx="100" fill="{ln.GOLD}"/><rect x="38" y="-20" width="1124" height="196" rx="88" fill="{ln.RED}" stroke="{ln.INK}" stroke-width="8"/>' + fit(104, 142, 178, 1004, ln.INK) + fit(96, 133, 178, 1004, ln.CREAM) + '</g>'
    b += f'<rect x="154" y="222" width="892" height="846" rx="44" fill="{ln.INK}"/><rect x="164" y="232" width="872" height="826" rx="36" fill="{ln.ORANGE}"/><rect x="180" y="246" width="840" height="798" rx="24" fill="#fffaf0"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{ln.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{ln.WINE}" d="{cores()}"/>')
    b += f'<rect x="150" y="1090" width="900" height="98" rx="49" fill="{ln.CREAM}" stroke="{ln.INK}" stroke-width="8"/>' + text(600, 1156, 46, 'Jost', 700, ln.WINE, addr('lanes'), 'text-anchor="middle"')
    t = lambda y, w, wide: ''.join(text(600 + d, y + d, 128, 'Shrikhand', 400, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"') for d, c in ((7, ln.INK), (0, ln.GOLD)))
    b += t(1330, 'REPENT BEFORE', 1080) + t(1466, "IT'S TOO LATE!", 1040)
    b += ln.R(-60, 1530, 1320, 26, ln.GOLD) + ln.R(-60, 1556, 1320, 160, '#120c0a') + ln.floor(1712, 2130, 420, 1050, 3, 600) + ''.join(ln.rack10(1.75, 600 + k * 420, 1760) for k in (-1, 0, 1)) + ''.join(ln.R(600 + (k - .5) * 420 - 20, 1556, 40, 170, ln.TEAL) for k in (0, 1))
    return b + '<ellipse cx="700" cy="2046" rx="120" ry="18" opacity=".4"/>' + ln.put(ln.ball(118, ln.TEAL, 3), 690, 1934)



def ducts():
    import tract_ducts as du
    b = f'<defs>{du.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="#39464a"/>' + du.put(du.well(620), -200, -760, 1.78)
    b += ''.join(du.duct(d, w, c) for d, w, c in (('M-80 -330H60C190 -330 170 -120 170 0V300C170 420 62 380 62 520V1300C62 1500 200 1480 200 1640V2140', 104, du.STONE), ('M1280 -420H1170C1030 -420 1060 -200 1060 -60V300C1060 420 1140 420 1140 560V1330C1140 1500 1010 1500 1010 1660V2140', 104, du.PALE)))
    b += du.collar(170, -160, 0, 114) + du.collar(1060, -180, 0, 114) + du.collar(62, 1240, 0, 114) + du.collar(1140, 1240, 0, 114) + du.put(du.gauge(56, 40), 62, 640) + du.put(du.gauge(56, -50), 1140, 780)
    bolt = lambda x, y: du.C(x, y, 9, du.INK)
    b += f'<rect x="8" y="-54" width="1184" height="258" fill="{du.INK}"/><rect x="16" y="-46" width="1168" height="242" fill="{du.STONE}"/><rect x="28" y="-34" width="1144" height="218" fill="{du.PAPER}" stroke="{du.INK}" stroke-width="6"/>' + ''.join(bolt(x, y) for x in (52, 1148) for y in (-12, 162))
    b += text(76, 154, 214, 'Saira Stencil One', 400, du.RED, 'JESUS', 'textLength="500" lengthAdjust="spacingAndGlyphs"') + text(632, 154, 214, 'Saira Stencil One', 400, du.RED, 'KILLS!', 'textLength="492" lengthAdjust="spacingAndGlyphs"')
    b += ''.join(f'<rect x="{170+k*16}" y="{226+k*12}" width="860" height="836" fill="{c}" stroke="{du.INK}" stroke-width="5"/>' for k, c in ((2, '#e4b9b4'), (1, '#c3d6de'))) + f'<rect x="164" y="220" width="864" height="840" fill="#fbf8ec" stroke="{du.INK}" stroke-width="6"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(216, 260, 760, f'<g fill="{du.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#7c231d" d="{cores()}"/>')
    b += f'<rect x="150" y="1100" width="900" height="92" fill="{du.PAPER}" stroke="{du.INK}" stroke-width="7"/>' + text(600, 1163, 48, 'Zilla Slab', 700, du.INK, addr('ducts'), 'text-anchor="middle"')
    b += f'<rect x="20" y="1220" width="1160" height="288" fill="{du.PAPER}" stroke="{du.INK}" stroke-width="7"/>' + ''.join(bolt(x, y) for x in (46, 1154) for y in (1246, 1482))
    t = lambda y, w, wide: text(600, y, 132, 'Saira Stencil One', 400, du.RED, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += t(1352, 'REPENT BEFORE', 1040) + t(1480, "IT'S TOO LATE!", 1000)
    return b + du.R(-60, 1960, 1320, 200, '#6e7a74') + du.R(-60, 1944, 1320, 30, du.PALE, f'stroke="{du.INK}" stroke-width="7"') + du.put(du.machine(1), 600, 1944, 2.9)



def desert():
    import tract_desert as ds, math
    b = f'<defs>{ds.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{ds.HOT}"/>'
    b += ''.join(ds.P(ds.SUN, f'M600 640L{ds.f(600+2400*math.cos(a))} {ds.f(640+2400*math.sin(a))}L{ds.f(600+2400*math.cos(a+.13))} {ds.f(640+2400*math.sin(a+.13))}Z') for a in [i * math.pi / 12 for i in range(24)])
    b += ''.join(ds.put(ds.bat(s), x, y) for x, y, s in ((560, -430, 3.1), (230, -200, 1.5), (960, -210, 1.8), (170, -590, 1.4), (1010, -600, 1.3), (610, -130, 1.1)))
    t = lambda x, y, z, w, wide, c: text(x, y, z, 'Knewave', 400, c, w, f'textLength="{wide}" lengthAdjust="spacingAndGlyphs"' + (f' stroke="{ds.INK}" stroke-width="42" stroke-linejoin="round"' if c == ds.INK else ''))
    b += '<g transform="rotate(-3 600 90)">' + t(50, 170, 238, 'JESUS KILLS!', 1100, ds.INK) + t(50, 170, 238, 'JESUS KILLS!', 1100, ds.WHITE) + '</g>'
    b += f'<path fill="{ds.INK}" d="M136 236L300 222L560 232L820 220L1062 234L1054 480L1068 760L1056 1074L800 1084L520 1074L260 1086L138 1072L148 760L134 500Z"/>' + ds.put(ds.splat(34, 4), 1100, 300) + ds.put(ds.splat(30, 9), 96, 980) + '<rect x="162" y="244" width="876" height="816" fill="#fffaec"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 270, 760, f'<g fill="{ds.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#b3150d" d="{cores()}"/>')
    b += f'<path fill="{ds.INK}" d="M150 1104L1052 1096L1046 1190L156 1196Z"/>' + text(600, 1164, 50, 'Sansita', 800, ds.SUN, addr('desert'), 'text-anchor="middle"')
    b += ds.P(ds.PLUM, 'M-60 1620L160 1500L330 1512L420 1610L760 1600L900 1480L1060 1490L1260 1600V1700H-60Z') + ds.R(-60, 1600, 1320, 560, ds.SAND) + ''.join(ds.put(ds.cactus(h), x, y) for x, y, h in ((130, 1800, 260), (1080, 1780, 240)))
    b += ''.join(t(x, y, 156, w, wide, c) for x, y, w, wide in ((70, 1352, 'REPENT BEFORE', 1060), (100, 1506, "IT'S TOO LATE!", 1000)) for c in (ds.INK, ds.SUN))
    b += ds.P(ds.INK, 'M-60 1790Q200 1720 480 1786T1260 1770V2160H-60Z') + ds.P(ds.SUN, ''.join(f'M{x} {2040+(16 if i%2 else -8)}l130 {-14 if i%2 else 14}v22l-130 {14 if i%2 else -14}Z' for i, x in enumerate(range(-60, 1260, 250))))
    return b + ds.put(ds.car(), 600, 1960, 2.6)



def slime():
    import tract_slime as sm
    b = f'<defs>{sm.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="url(#ng)"/>' + sm.slime(-80, 1290, -640, 23, 20, 110, 92, -780)
    b += sm.C(1010, -300, 70, sm.PAPER) + f'<g transform="translate(600 -60)">{"".join(sm.put(g, x, 0, 1.14) for g, x in ((sm.house(190, 290, "#6a4436", 1), -400), (sm.house(190, 270, "#7a4a3a", 2), 186), (sm.house(190, 250, "#5a3a40", 3), -616), (sm.house(190, 300, "#5a3a40", 4), 402)))}{sm.put(sm.station(), 0, 0, 1.2)}</g><g transform="translate(600 -461) scale(1.2)">{sm.slime(-150, 150, 4, 8, 14, 60, 25, -8)}</g>'
    b += f'<rect x="-60" y="-66" width="1320" height="2300" fill="{sm.INK}"/>' + sm.slime(-80, 1290, 1560, 31, 30, 230, 92, 1500)
    t = lambda y, z, w, wide, c, k=600: ''.join(text(k + d, y + d * 1.3, z, 'Bungee', 400, e, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"') for d, e in ((8, sm.RED), (0, c)))
    b += t(164, 214, 'JESUS KILLS!', 1100, '#ffffff')
    b += f'<rect x="146" y="214" width="908" height="864" rx="26" fill="{sm.GREEN}"/><rect x="164" y="232" width="872" height="828" rx="14" fill="#fbfff2"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{sm.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#8c1a12" d="{cores()}"/>')
    b += f'<rect x="146" y="1100" width="908" height="88" fill="{sm.GLOW}"/>' + text(600, 1160, 45, 'Chivo', 800, sm.INK, addr('slime'), 'text-anchor="middle"')
    b += t(1322, 126, 'REPENT BEFORE', 1100, sm.GREEN) + t(1456, 126, "IT'S TOO LATE!", 1060, sm.GREEN)
    q = 'M-60 2160V1900' + ''.join(f'q55 {-34 if i%2 else -26} 110 0t110 0' for i in range(6)) + 'V2160Z'
    return b + sm.pool(q, 9) + ''.join(sm.C(x, y, r, sm.LIME, f'stroke="{sm.DEEP}" stroke-width="6"') for x, y, r in ((160, 1990, 26), (420, 2050, 18), (700, 1970, 30), (930, 2040, 20), (1090, 1960, 16)))



def circus():
    import tract_circus as cu, math
    b = f'<defs>{cu.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{cu.CREAM}"/>' + ''.join(cu.P('#f3d48a', f'M600 -240L{cu.f(600+2600*math.cos(a))} {cu.f(-240+2600*math.sin(a))}L{cu.f(600+2600*math.cos(a+.13))} {cu.f(-240+2600*math.sin(a+.13))}Z') for a in [i * .2618 for i in range(24)])
    b += cu.put(cu.tent(7, 520, 330), 150, -50) + cu.put(cu.tent(7, 520, 330), 1050, -50) + cu.put(cu.tent(11, 860, 560), 600, -44) + cu.put(cu.hoop(112, 26, 3), 600, -200)
    b += f'<rect x="-60" y="-62" width="1320" height="2300" fill="{cu.INK}"/><path stroke="{cu.GOLD}" stroke-width="7" d="M-60 -56H1260"/>'
    t = lambda y, z, w, wide, c: ''.join(text(600 + d, y + d, z, 'Rye', 400, e, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"') for d, e in ((8, cu.RED), (0, c)))
    b += t(156, 190, 'JESUS KILLS!', 1090, cu.CREAM)
    b += f'<rect x="146" y="212" width="908" height="868" fill="{cu.GOLD}"/><rect x="156" y="222" width="888" height="848" fill="{cu.RED}"/><rect x="170" y="236" width="860" height="820" fill="#fffaea"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{cu.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{cu.RED}" d="{cores()}"/>')
    b += f'<rect x="146" y="1102" width="908" height="86" fill="{cu.GOLD}"/>' + text(600, 1163, 54, 'Old Standard TT', 700, cu.INK, addr('circus'), 'text-anchor="middle"')
    b += t(1318, 118, 'REPENT BEFORE', 1080, cu.GOLD) + t(1452, 118, "IT'S TOO LATE!", 1040, cu.GOLD)
    return b + f'<g transform="translate(-6 1560) scale(1.35)">{cu.put(cu.elephant(), 110, 330, 1.25)}{cu.put(cu.elephant(), 440, 330, 1.25)}{cu.put(cu.elephant(), 770, 330, 1.25)}</g><path fill="{cu.OCHRE}" d="M-60 2005H1260V2200H-60Z"/>'



def shark():
    import tract_shark as sk
    w = lambda *a, **k: sk.wave(*a, x0=-120, x1=1320, **k)
    b = f'<defs>{sk.DEFS}<linearGradient id="wt" x2="0" y2="1"><stop stop-color="#2f97a3"/><stop offset=".34" stop-color="#15536e"/><stop offset=".72" stop-color="#0b2a40"/><stop offset="1" stop-color="#030a12"/></linearGradient></defs><rect x="-60" y="-760" width="1320" height="820" fill="url(#sk)"/>' + sk.sun(880, -330, 92)
    b += w(-250, sk.NAVY, 3, 60) + sk.put(sk.boat(), 330, -214, 1.05) + w(-216, '#1a5a73', 1, 60) + sk.put(sk.fin(), 880, -96, 1.5) + w(-118, '#2f97a3', 2, 60, e=sk.AQUA) + '<rect x="-60" y="-62" width="1320" height="2300" fill="url(#wt)"/>' + w(-66, '#2f97a3', 5, -20, e=sk.FOAM)
    b += ''.join(sk.P('url(#lr)', f'M{x} -50H{x+90}L{x-30} 1500H{x-330}Z') for x in (180, 470, 800, 1180))
    t = lambda y, z, wd, wide, c: ''.join(text(600 + d, y + d, z, 'Bowlby One', 400, e, wd, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"' + k) for d, e, k in ((5, sk.INK, f' stroke="{sk.INK}" stroke-width="22" stroke-linejoin="round"'), (0, c, '')))
    b += t(164, 178, 'JESUS KILLS!', 1090, '#fbf5de')
    b += f'<rect x="150" y="216" width="900" height="862" rx="26" fill="{sk.INK}"/><rect x="162" y="228" width="876" height="838" rx="16" fill="#fbf9ea"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{sk.NAVY}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{sk.RED}" d="{cores()}"/>')
    b += text(600, 1160, 54, 'Karla', 800, sk.YELLOW, addr('shark'), 'text-anchor="middle"')
    b += t(1312, 116, 'REPENT BEFORE', 1060, sk.YELLOW) + t(1446, 116, "IT'S TOO LATE!", 1060, sk.YELLOW)
    return b + sk.put(sk.shark('#2c5568', '#5d8593', '#04101a', 5), 600, 1780, 2.15) + ''.join(sk.C(x, y, r, 'none', 'stroke="#bfe9e4" stroke-width="4" opacity=".7"') for x, y, r in ((90, 1620, 14), (120, 1570, 9), (60, 1540, 6), (1120, 2010, 12), (1090, 1960, 8)))



def sword():
    import tract_sword as sw
    b = f'<defs>{sw.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{sw.YELLOW}"/><path fill="{sw.INK}" d="M-60 -760H34V2240H-60ZM50 -760H64V2240H50ZM1166 -760H1260V2240H1166ZM1136 -760H1150V2240H1136Z"/>'
    b += sw.C(600, -390, 258, sw.RED) + f'<g transform="translate(362 -262) rotate(-28) scale(1.22)">{sw.sword(sw.INK, 6)}</g>'
    big = lambda y, z, w, wide, c: text(600, y, z, 'Big Shoulders Display', 900, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += f'<rect x="-60" y="-34" width="1320" height="226" fill="{sw.INK}"/>' + big(168, 236, 'JESUS KILLS!', 1090, sw.YELLOW)
    b += f'<rect x="166" y="212" width="868" height="866" fill="#fffbe6" stroke="{sw.INK}" stroke-width="10"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{sw.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{sw.RED}" d="{cores()}"/>')
    b += text(600, 1154, 54, 'Barlow', 700, sw.INK, addr('sword'), 'text-anchor="middle"')
    b += f'<rect x="-60" y="1186" width="1320" height="300" fill="{sw.INK}"/>' + big(1322, 152, 'REPENT BEFORE', 1040, '#ffffff') + big(1462, 152, "IT'S TOO LATE!", 1040, '#ffffff')
    return b + f'<g transform="translate(0 1500)"><rect x="-60" y="-14" width="1320" height="800" fill="url(#nt)"/>{sw.C(930, 130, 62, "#fff6d0")}{sw.put(sw.tree(), 280, 420, 1.5)}{sw.P(sw.SNOW, "M-60 410Q300 340 700 400T1260 380V800H-60Z")}{"".join(sw.C((i*197)%1200, 20+(i*83)%360, 4+i%3, sw.SNOW) for i in range(46))}</g>'



def submarine():
    import tract_diver as dv
    from tract_creatures import put
    b = f'<defs>{dv.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{dv.SKY}"/><rect x="-60" y="-560" width="1320" height="2800" fill="url(#dg)"/>' + dv.B('#8fd0dc', 'M-60 -560' + 'q30 -26 60 0t60 0' * 11 + 'V-520H-60Z', 6)
    b += dv.bubbles(4, 34, 20, 1180, -480, 1200) + put(dv.little(), 150, -440, 1.5) + put(dv.little(dv.MINT, dv.RED), 1050, -440, 1.5, -1) + put(dv.horse(), 130, -210, 1.35) + put(dv.horse(), 1070, -210, 1.35, -1) + put(dv.sub(), 590, -240, 1.75)
    big = lambda y, z, w, wide, c, k: text(600, y, z, 'Jost', 900, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs" stroke="{dv.INK}" stroke-width="{k}" stroke-linejoin="round" paint-order="stroke"')
    b += big(160, 186, 'JESUS KILLS!', 1090, dv.YEL, 24)
    b += f'<rect x="156" y="206" width="888" height="876" rx="60" fill="{dv.CREAM}" stroke="{dv.INK}" stroke-width="8"/><rect x="170" y="220" width="860" height="848" rx="48" fill="none" stroke="{dv.RED}" stroke-width="10"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{dv.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{dv.RED}" d="{cores()}"/>')
    b += f'<rect x="196" y="1100" width="808" height="80" rx="40" fill="{dv.YEL}" stroke="{dv.INK}" stroke-width="7"/>' + text(600, 1156, 50, 'Jost', 800, dv.INK, addr('submarine'), 'text-anchor="middle"')
    b += big(1306, 122, 'REPENT BEFORE', 1020, '#ffffff', 18) + big(1436, 122, "IT'S TOO LATE!", 1020, '#ffffff', 18)
    return b + f'<g transform="translate(0 1340)">{dv.floor(420)}<rect x="-60" y="600" width="1320" height="300" fill="#f2dfae"/></g>' + ''.join(put(o, 600 + d * x, y, s, d) for d in (1, -1) for o, x, y, s in ((dv.coral(dv.PINK, 210), 230, 1780, 1), (dv.weed('#2f9b7e', 260), 370, 1784, 1), (dv.coral(dv.ORG, 260), 510, 1790, 1))) + put(dv.crab(), 600, 1740, 1.7)



def swing():
    import math, tract_swing as sg
    from tract_creatures import put
    b = f'<defs>{sg.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{sg.PUR}"/>' + ''.join(sg.P('#7a2aa8', f'M600 640L{600+2400*math.cos(a):.0f} {640+2400*math.sin(a):.0f}L{600+2400*math.cos(a+.13):.0f} {640+2400*math.sin(a+.13):.0f}Z') for a in (i * math.tau / 24 for i in range(24)))
    b += f'<g transform="translate(590 -270) rotate(-7) scale(2.7)">{sg.hat()}</g>' + put(sg.note(sg.LIME), 130, -480, 1.7) + put(sg.note(sg.CREAM, 1), 1030, -520, 1.8) + put(sg.note(sg.RED, 1), 120, -170, 1.4)
    big = lambda y, z, w, wide, c, k: text(600, y, z, 'Bangers', 400, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs" stroke="{sg.INK}" stroke-width="{k}" stroke-linejoin="round" paint-order="stroke"')
    b += f'<g transform="rotate(-2 600 90)">{big(178, 238, "JESUS KILLS!", 1090, sg.RED, 26)}{big(166, 238, "JESUS KILLS!", 1090, sg.YEL, 24)}</g>'
    b += f'<rect x="158" y="210" width="884" height="872" rx="26" fill="{sg.CREAM}" stroke="{sg.INK}" stroke-width="10"/><rect x="172" y="224" width="856" height="844" rx="16" fill="none" stroke="{sg.GRN}" stroke-width="9"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{sg.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#a81226" d="{cores()}"/>')
    b += f'<rect x="196" y="1102" width="808" height="80" fill="{sg.YEL}" stroke="{sg.INK}" stroke-width="7"/>' + text(600, 1158, 52, 'Nunito', 800, sg.INK, addr('swing'), 'text-anchor="middle"')
    b += big(1322, 146, 'REPENT BEFORE', 960, sg.LIME, 20) + big(1466, 146, "IT'S TOO LATE!", 960, sg.LIME, 20)
    return b + f'<g transform="translate(0 1560)"><rect x="-60" y="60" width="1320" height="700" fill="url(#st)"/><path fill="{sg.GOLD}" stroke="{sg.INK}" stroke-width="6" d="M-60 -10H1260V40{"q-37.5 46 -75 0"*18}Z"/><rect x="-80" y="380" width="1360" height="400" fill="#5b2c12" stroke="{sg.INK}" stroke-width="7"/>{put(sg.bass(), 210, 410, 1.12)}{put(sg.drum(), 520, 404, 1.45)}<g transform="translate(910 250) rotate(-20) scale(1.5)">{sg.trumpet()}</g></g>'



def garland():
    import tract_garland as gl
    from tract_creatures import put
    b = f'<defs>{gl.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{gl.BOARD}"/>' + ''.join(f'<rect x="-60" y="{y}" width="1320" height="4" fill="#d9d3c0"/>' for y in range(-740, 2200, 64)) + '<rect x="-60" y="-760" width="1320" height="760" fill="url(#gs)"/>' + gl.P('#b5dc92', 'M-60 -170Q300 -240 700 -180T1260 -200V10H-60Z')
    b += '<circle cx="600" cy="-340" r="226" fill="#d8f0fa"/>' + gl.P('#b5dc92', 'M380 -290Q600 -350 820 -290A226 226 0 0 1 380 -290Z') + put(gl.house(), 600, -178, 1.15) + put(gl.wreath(232, 2, 1.7), 600, -340)
    b += gl.meadow(-60, 370, -40, 3, 11, 50, 170) + gl.meadow(840, 1260, -40, 4, 11, 50, 170) + f'<rect x="-60" y="-30" width="1320" height="240" fill="{gl.BOARD}"/><rect x="-60" y="-34" width="1320" height="9" fill="{gl.BLUE}"/>'
    big = lambda y, z, w, wide, c: text(600, y, z, 'Grenze Gotisch', 900, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += big(150, 236, 'JESUS KILLS!', 1100, gl.RED)
    b += f'<rect x="162" y="208" width="876" height="874" fill="{gl.WHITE}" stroke="{gl.BLUE}" stroke-width="13"/><rect x="178" y="224" width="844" height="842" fill="none" stroke="{gl.YEL}" stroke-width="6"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{gl.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#c22c27" d="{cores()}"/>')
    b += text(600, 1160, 54, 'Alegreya Sans', 800, gl.INK, addr('garland'), 'text-anchor="middle"') + big(1310, 166, 'REPENT BEFORE', 1020, gl.BLUE) + big(1450, 166, "IT'S TOO LATE!", 1020, gl.BLUE)
    b += ''.join(gl.swag(x, x + 440, 1530, 90, x + 700, 1.7) for x in (-60, 380, 820)) + f'<g transform="translate(0 1560)"><rect x="-60" y="150" width="1320" height="600" fill="#ff9d4a"/><rect x="-60" y="150" width="1320" height="13" fill="{gl.BLUE}"/>{gl.P("#9a4a1c", "M-60 400Q500 360 1260 410V760H-60Z")}{put(gl.house(1), 600, 520, 1.25)}{"".join(put(gl.fire(170, 80+(i*37)%60, i), x, 540) for i, x in enumerate(range(-40, 1260, 130)))}<rect x="-60" y="530" width="1320" height="300" fill="#5a2a12"/></g>'
    return b



def camp():
    import tract_camp as cp
    from tract_creatures import put
    b = f'<defs>{cp.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{cp.SAND}"/><rect x="-60" y="-760" width="1320" height="760" fill="url(#ms)"/>'
    b += ''.join(cp.B(cp.CREAM, f'M{x} {y}h150c26 -4 24 -38 -4 -38c0 -32 -46 -38 -56 -12c-18 -18 -52 -4 -46 20c-34 -8 -62 18 -44 30Z') for x, y in ((120, -470), (900, -520), (820, -330), (230, -330)))
    b += cp.B('#b9b56a', 'M-70 -160Q500 -260 1270 -180V200H-70Z') + ''.join(put(cp.pine('#7f8c45', 170), x, -110 - (i % 3) * 8, 1 + (i % 2) * .3) for i, x in enumerate(range(-20, 1230, 92)) if not 480 < x < 720) + cp.B(cp.GREEN, 'M-70 -90Q500 -150 1270 -100V200H-70Z')
    b += put(cp.light(330), 600, -90, 1.18) + ''.join(put(cp.tent(), x, -34, 1.25) for x in (190, 420, 1000, 780) if x not in (420, 780)) + f'<rect x="-60" y="-36" width="1320" height="2300" fill="{cp.SAND}"/><rect x="-60" y="-40" width="1320" height="8" fill="{cp.INK}"/>'
    big = lambda y, z, w, wide, c: text(600, y, z, 'Caprasimo', 400, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += big(150, 182, 'JESUS KILLS!', 1090, cp.INK) + big(142, 182, 'JESUS KILLS!', 1090, cp.RED)
    b += f'<rect x="156" y="204" width="888" height="880" rx="30" fill="{cp.CREAM}" stroke="{cp.INK}" stroke-width="8"/><rect x="174" y="222" width="852" height="844" rx="18" fill="none" stroke="{cp.KHAKI}" stroke-width="6" stroke-dasharray="18 12"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{cp.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#a8321c" d="{cores()}"/>')
    b += text(600, 1160, 56, 'Alegreya', 700, cp.INK, addr('camp'), 'text-anchor="middle"') + big(1300, 126, 'REPENT BEFORE', 1040, '#3f5228') + big(1440, 126, "IT'S TOO LATE!", 1040, '#3f5228')
    b += f'<g transform="translate(0 1500)"><rect x="-60" y="0" width="1320" height="800" fill="#a89555"/><path fill="none" stroke="{cp.CREAM}" stroke-width="6" stroke-dasharray="24 16" d="M-60 22H1260M-60 578H1260"/>'
    return b + ''.join(put(cp.badge(k, c, r), 150 + (i % 4) * 300, 160 + (i // 4) * 280, 2.4) for i, (k, c, r) in enumerate(((0, cp.GREEN, cp.MUST), (3, '#3d4f66', cp.MUST), (1, cp.TEAL, cp.CREAM), (5, cp.BROWN, cp.MUST), (4, cp.MUST, cp.RED), (7, cp.TEAL, cp.MUST), (2, cp.RED, cp.MUST), (6, cp.RED, cp.CREAM)))) + '</g>'



def coin():
    import tract_coin as cn
    from tract_creatures import put
    b = f'<defs>{cn.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{cn.SKY}"/><rect x="-60" y="-760" width="1320" height="2900" fill="url(#cs)"/>' + put(cn.coin(236), 600, -372) + ''.join(f'<path fill="none" stroke="{cn.INK}" stroke-width="7" stroke-linecap="round" d="{d}"/>' for d in ('M300 -500Q276 -376 306 -250M250 -470Q230 -376 254 -290M900 -500Q924 -376 894 -250M950 -470Q970 -376 946 -290',))
    big = lambda y, z, w, wide, c: text(600, y, z, 'Rokkitt', 900, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += big(150, 252, 'JESUS KILLS!', 1090, cn.INK)
    b += f'<rect x="162" y="208" width="876" height="872" fill="#fff6e4" stroke="{cn.INK}" stroke-width="10"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{cn.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#7e2c14" d="{cores()}"/>')
    b += f'<rect x="162" y="1098" width="876" height="82" fill="{cn.INK}"/>' + text(600, 1156, 50, 'Libre Franklin', 700, cn.GLOW, addr('coin'), 'text-anchor="middle"') + big(1316, 172, 'REPENT BEFORE', 1010, '#8c2f0e') + big(1452, 172, "IT'S TOO LATE!", 1010, '#8c2f0e')
    return b + f'<g transform="translate(0 1480) scale(1.3)"><g transform="translate(-120 0)">{cn.mesa()}</g><rect x="-60" y="222" width="1100" height="500" fill="{cn.DUST}"/>{cn.brush(3, 60, 240, 90, 0, 940)}{put(cn.mill(), 480, 270, .95)}{cn.fence(332, 66, -60, 1000)}{put(cn.yucca(), 150, 340, .95)}{put(cn.yucca(), 790, 340, 1)}<rect x="-60" y="336" width="1100" height="300" fill="{cn.SHAD}"/></g>'



def radio():
    import math, tract_radio as rd
    from tract_creatures import put
    b = f'<defs>{rd.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="#f3d08a"/>' + ''.join(f'<path fill="{rd.GOLD}" opacity=".34" d="M600 -380L{600+3000*math.cos(a):.0f} {-380+3000*math.sin(a):.0f}L{600+3000*math.cos(a+.13):.0f} {-380+3000*math.sin(a+.13):.0f}Z"/>' for a in (i * math.tau / 24 for i in range(24)))
    b += ''.join(put(rd.tower(330), x, -26, 1.05) for x in (140, 1060)) + put(rd.mike(), 600, -390, 1.55) + ''.join(put(rd.cotton(), x, -14, 1.1) for x in range(-40, 1260, 78)) + f'<rect x="-60" y="-22" width="1320" height="222" fill="{rd.CREAM}"/><path stroke="{rd.INK}" stroke-width="7" d="M-60 -22H1260M-60 200H1260"/>'
    big = lambda y, z, w, wide, c: text(600, y, z, 'Rye', 400, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += big(148, 176, 'JESUS KILLS!', 1100, rd.RUST) + big(142, 176, 'JESUS KILLS!', 1100, rd.INK)
    b += f'<rect x="160" y="218" width="880" height="868" fill="#fff8e6" stroke="{rd.INK}" stroke-width="10"/><rect x="176" y="234" width="848" height="836" fill="none" stroke="{rd.RUST}" stroke-width="4"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 268, 760, f'<g fill="{rd.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#8a2c10" d="{cores()}"/>')
    b += text(600, 1160, 56, 'Vollkorn', 700, rd.INK, addr('radio'), 'text-anchor="middle"') + big(1302, 120, 'REPENT BEFORE', 1040, rd.RUST) + big(1440, 120, "IT'S TOO LATE!", 1040, rd.RUST)
    return b + f'<g transform="translate(0 1500)"><rect x="-60" y="0" width="1320" height="760" fill="#b9803a"/><path stroke="{rd.INK}" stroke-width="8" d="M-60 0H1260"/><rect x="-80" y="440" width="1360" height="400" fill="{rd.DARK}" stroke="{rd.INK}" stroke-width="8"/><rect x="-80" y="416" width="1360" height="34" fill="{rd.BROWN}" stroke="{rd.INK}" stroke-width="8"/>{put(rd.radioset(), 600, 246, 1.6)}{put(rd.record(130), 190, 286)}{put(rd.record(130, rd.OLIVE), 1010, 286)}</g>'



def ward():
    import tract_ward as wd
    from tract_creatures import put
    b = f'<defs>{wd.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{wd.PALE}"/>' + put(wd.window(620, 560, 1), 290, -650) + put(wd.clock(92), 118, -420) + put(wd.keys(), 1066, -470, 1.22)
    big = lambda y, z, w, wide, c: text(600, y, z, 'Archivo Black', 400, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += big(140, 186, 'JESUS KILLS!', 1100, wd.INK)
    b += f'<rect x="160" y="206" width="880" height="876" rx="16" fill="{wd.WHITE}" stroke="{wd.INK}" stroke-width="10"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{wd.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#b8301e" d="{cores()}"/>')
    b += text(600, 1158, 54, 'Archivo', 700, wd.INK, addr('ward'), 'text-anchor="middle"') + big(1296, 118, 'REPENT BEFORE', 1030, '#b8301e') + big(1432, 118, "IT'S TOO LATE!", 1030, '#b8301e')
    b += f'<g transform="translate(0 1490)"><rect x="-60" y="0" width="1320" height="800" fill="{wd.GREEN}"/><path stroke="{wd.INK}" stroke-width="9" d="M-60 0H1260"/>'
    return b + ''.join(f'<g transform="translate({x} {y}) rotate({a}) scale(2.3)">{wd.card(s, n, k)}</g>' for x, y, a, s, n, k in ((150, 230, -14, 'h', 5, 0), (420, 270, 9, 's', 4, 0), (690, 220, -6, 'd', 1, 0), (980, 270, 16, 'c', 7, 0), (270, 560, 12, 's', 1, 1), (820, 570, -10, 'h', 3, 1))) + '</g>'



def arcade():
    import tract_arcade as ac
    b = '<g shape-rendering="crispEdges">' + ac.sky(820, y0=-760, x0=-60, x1=1260) + ac.city(-60, 1260, -30, 11, 17, 26, 10) + ac.ground(-60, 60, -60, 1260, 14) + ac.bar(70, -600, 41, .9, 0, 12) + ac.bar(638, -600, 41, 0, 1, 12) + ac.dots(ac.GLASS, 13, 600, -460) + ac.dots(ac.SWORD, 21, 330, -50) + ac.dots(ac.GUITAR, 19, 850, -48) + ac.flakes(3, 150, -60, 1260, -720, -60, 10) + f'<rect x="-60" y="-24" width="1320" height="2300" fill="{ac.INK}"/></g>'
    big = lambda y, z, w, wide, c, s: ''.join(text(600 + d, y + d, z, "'Press Start 2P'", 400, k, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"') for d, k in ((s, ac.HOT), (0, c)))
    b += big(150, 128, 'JESUS KILLS!', 1090, ac.YEL, 11)
    b += f'<rect x="150" y="196" width="900" height="892" fill="{ac.PINK}"/><rect x="162" y="208" width="876" height="868" fill="#fff"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{ac.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#b3105c" d="{cores()}"/>')
    b += text(600, 1160, 56, 'Chakra Petch', 700, ac.SKY, addr('arcade'), 'text-anchor="middle"') + big(1296, 78, 'REPENT BEFORE', 1010, ac.PINK, 0) + big(1426, 78, "IT'S TOO LATE!", 1010, ac.PINK, 0)
    return b + '<g transform="translate(0 1490)" shape-rendering="crispEdges">' + ac.rects([(-60, 0, 1320, 800, ac.HOT)] + [(x + (j % 2) * 60, j * 60, 60, 60, ac.PINK) for j in range(14) for x in range(-60, 1260, 120)]) + ''.join(ac.dots(ac.HEART if i == 0 else ac.EMPTY, 24, 170 + i * 286, 300) for i in range(4)) + ''.join(ac.dots(ac.EMPTY, 24, 170 + i * 286, 590) for i in range(4)) + '</g>'



def diner():
    import tract_diner as di
    from tract_creatures import put
    b = f'<defs>{di.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{di.CREAM}"/><rect x="-60" y="-760" width="1320" height="760" fill="url(#dn)"/>' + di.skyline(-60, -60, 1260, 1.7) + f'<rect x="-60" y="-90" width="1320" height="90" fill="#3a3658" stroke="{di.INK}" stroke-width="7"/>'
    b += '<g transform="translate(600 -86) scale(.92)translate(-600 86)">' + put(di.diner(), 600, -86, 1.5) + di.L('M508 -478V-520M692 -478V-520', di.INK, 15) + f'<rect x="430" y="-706" width="340" height="196" rx="24" fill="{di.INK}" stroke="{di.RED}" stroke-width="12"/>' + put(di.cup(di.PINK), 590, -600, 1.6) + '</g>' + put(di.cab(), 1050, -16, 1.35) + put(di.cab(), 130, -16, 1.35)
    b += f'<rect x="-60" y="0" width="1320" height="2300" fill="{di.CREAM}"/><rect x="-60" y="-5" width="1320" height="10" fill="{di.INK}"/>'
    big = lambda y, z, w, wide, c: text(600, y, z, 'Bowlby One', 400, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += big(164, 158, 'JESUS KILLS!', 1080, di.INK) + big(154, 158, 'JESUS KILLS!', 1080, di.RED)
    b += f'<rect x="184" y="226" width="880" height="876" fill="{di.TEAL}"/><rect x="164" y="208" width="872" height="872" fill="#ffffff" stroke="{di.INK}" stroke-width="9"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{di.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#b01219" d="{cores()}"/>')
    b += text(600, 1164, 54, 'Figtree', 800, di.INK, addr('diner'), 'text-anchor="middle"') + big(1296, 106, 'REPENT BEFORE', 1020, di.BLUE) + big(1428, 106, "IT'S TOO LATE!", 1020, di.BLUE)
    return b + f'<g transform="translate(0 1480)"><g transform="scale(1.55)">{di.shapes(480, -40, 820, 3, di.YEL, 112)}</g><rect x="-60" y="-5" width="1320" height="10" fill="{di.INK}"/></g>'



def levels():
    import tract_levels as lv
    b = f'<defs>{lv.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{lv.CON}"/><g transform="translate(-60 -720) scale(1.4667)">{lv.wall(2000, 0, 900)}</g><g transform="translate(-126 -640) scale(1.6)"><svg width="1000" height="300" viewBox="0 20 1000 300" y="-20">{lv.window()}</svg></g>' + f'<rect x="-60" y="-160" width="1320" height="2400" fill="{lv.DARK}"/>' + ''.join(lv.P(lv.LAMP if i % 2 else lv.INK, f'M{x} -172h40l-18 30h-40Z') for i, x in enumerate(range(-60, 1280, 40)))
    big = lambda y, z, w, wide, c: text(600, y, z, 'Saira Stencil One', 400, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += big(140, 212, 'JESUS KILLS!', 1090, lv.LAMP)
    b += f'<rect x="160" y="204" width="880" height="880" rx="30" fill="#fbf3dc" stroke="{lv.RUST}" stroke-width="14"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{lv.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#7e3410" d="{cores()}"/>')
    b += text(600, 1160, 54, 'Saira', 700, lv.GLOW, addr('levels'), 'text-anchor="middle"') + big(1304, 138, 'REPENT BEFORE', 1000, '#f0884a') + big(1440, 138, "IT'S TOO LATE!", 1000, '#f0884a')
    return b + f'<g transform="translate(0 1490) scale(1.34)">{lv.shaft(-50, 950, 0, 620, 150, 230, 448)}</g><rect x="-60" y="1482" width="1320" height="14" fill="{lv.INK}"/>'



def camper():
    import tract_camper as cr
    b = f'<defs>{cr.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="{cr.SPACE}"/>' + cr.stars(5, 190, -50, 1250, -740, 1480) + ''.join(f'<g transform="translate({x} {y})">{cr.planet(r, c, k, g)}</g>' for x, y, r, c, k, g in ((170, -540, 84, cr.TEAL, '#ffcb2d', 1), (1050, -150, 80, cr.RED, '#a81812', 0), (1080, -600, 50, cr.CREAM, '#d8bf90', 0)))
    b += f'<g transform="translate(640 -330) rotate(-13) scale(1.95)">{cr.camper()}</g>'
    big = lambda y, z, w, wide, c: text(600, y, z, 'Bungee', 400, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += big(166, 176, 'JESUS KILLS!', 1090, cr.RED) + big(155, 176, 'JESUS KILLS!', 1090, cr.YEL)
    b += f'<rect x="158" y="206" width="884" height="876" rx="44" fill="{cr.CREAM}" stroke="{cr.ORG}" stroke-width="14"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{cr.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#a81812" d="{cores()}"/>')
    b += text(600, 1158, 54, 'Rubik', 700, cr.WHITE, addr('camper'), 'text-anchor="middle"') + big(1298, 116, 'REPENT BEFORE', 1020, cr.YEL) + big(1430, 116, "IT'S TOO LATE!", 1020, cr.YEL)
    return b + f'<g transform="translate(0 1510) scale(1.35)"><svg x="-45" y="0" width="980" height="342" viewBox="-45 0 980 342">{cr.mid()}</svg></g><g transform="translate(0 1970) scale(1.35)"><svg x="-45" y="0" width="980" height="342" viewBox="-45 0 980 342">{cr.mid2()}</svg></g>'



def midnight():
    import tract_midnight as md
    b = f'<rect x="-60" y="-760" width="1320" height="3000" fill="{md.YEL}"/>' + f'<rect x="-60" y="-760" width="1320" height="718" fill="{md.PALE}"/>' + md.grid([['street', 'b2', 'umb', 'lamp', 'window'], ['trump', 'puddle', 'clock', 'b5', 'tower']], -52, -640, 250, 284, 14) + md.grid([['b4', 'sword', 'b3', 'fire', 'b1']], -52, -938, 250, 284, 14) + f'<rect x="-60" y="-52" width="1320" height="10" fill="{md.INK}"/>'
    big = lambda y, z, w, wide, c: text(600, y, z, 'Antonio', 700, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs"')
    b += big(168, 214, 'JESUS KILLS!', 1090, md.INK)
    b += f'<rect x="162" y="206" width="876" height="876" fill="#fffcee" stroke="{md.INK}" stroke-width="12"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{md.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#8f141b" d="{cores()}"/>')
    b += f'<rect x="156" y="1098" width="888" height="82" fill="{md.INK}"/>' + text(600, 1158, 56, 'Barlow Semi Condensed', 700, md.YEL, addr('midnight'), 'text-anchor="middle"') + big(1328, 142, 'REPENT BEFORE', 980, '#8f141b') + big(1474, 142, "IT'S TOO LATE!", 980, '#8f141b')
    return b + f'<rect x="-60" y="1512" width="1320" height="760" fill="{md.PALE}"/><rect x="-60" y="1504" width="1320" height="10" fill="{md.INK}"/>' + md.grid([['window', 'fire', 'tower', 'trump', 'lamp'], ['b1', 'umb', 'sword', 'b3', 'street'], ['puddle', 'b4', 'clock', 'b2', 'umb']], -52, 1530, 250, 284, 14)



def toon():
    import tract_toon as tn
    from tract_creatures import put
    b = f'<defs>{tn.DEFS}</defs><rect x="-60" y="-760" width="1320" height="3000" fill="url(#ts)"/>' + ''.join(put(tn.cloud(), x, y, 1.6) for x, y in ((140, -560), (1040, -580))) + put(tn.sun(60), 1020, -390) + tn.town(-60, 1260, -40, 2, 1.25)
    b += tn.L('M520 -640v-90M600 -660v-90M680 -640v-90', tn.CREAM, 12) + f'<g transform="translate(600 -430) rotate(-12) scale(1.75)">{tn.piano()}</g><g transform="translate(180 -350) rotate(14) scale(1.3)">{tn.safe()}</g>'
    b += f'<rect x="-60" y="-34" width="1320" height="2300" fill="{tn.SUN}"/><rect x="-60" y="-38" width="1320" height="10" fill="{tn.INK}"/>'
    big = lambda y, z, w, wide, c, k: text(600, y, z, 'Chango', 400, c, w, f'text-anchor="middle" textLength="{wide}" lengthAdjust="spacingAndGlyphs" stroke="{tn.INK}" stroke-width="{k}" stroke-linejoin="round" paint-order="stroke"')
    b += big(152, 164, 'JESUS KILLS!', 1070, tn.RED, 24)
    b += f'<rect x="174" y="220" width="880" height="872" rx="34" fill="{tn.INK}"/><rect x="160" y="206" width="880" height="872" rx="34" fill="#ffffff" stroke="{tn.INK}" stroke-width="10"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{tn.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#c81a22" d="{cores()}"/>')
    b += text(600, 1162, 58, 'Comic Neue', 700, tn.INK, addr('toon'), 'text-anchor="middle"') + big(1300, 112, 'REPENT BEFORE', 1010, '#ffffff', 18) + big(1436, 112, "IT'S TOO LATE!", 1010, '#ffffff', 18)
    return b + f'<g transform="translate(0 1490)"><g transform="translate(-75 0) scale(1.5)">{tn.brick(0, 0, 900, 540, "#3a3745", "#25222f")}</g><rect x="-60" y="-5" width="1320" height="10" fill="{tn.INK}"/><ellipse cx="600" cy="470" rx="600" ry="62" fill="{tn.GREEN}" stroke="{tn.INK}" stroke-width="9"/><ellipse cx="600" cy="462" rx="530" ry="42" fill="{tn.LIME}"/>{put(tn.barrel(), 600, 466, 1.62)}</g>'



def jerusalem():
    import tract_jerusalem as jm
    from tract_creatures import put
    b = f'<rect x="-60" y="-760" width="1320" height="3000" fill="{jm.WHITE}"/>' + jm.rays(600, -300, 1500, 48, jm.GOLD, .5) + f'<g transform="translate(0 -560)">{jm.far(400, 3, x0=-60, x1=1300)}{jm.hill("#8fc08a", 500, 130, -60, 1300, 600, 700)}</g><g transform="translate(600 -72) scale(1.34)">{jm.zion(0, 0, wide=400)}{jm.wall(0, 0, 420, 66, th=112)}</g>'
    b += f'<rect x="-60" y="-72" width="1320" height="60" fill="#5aa66a"/>' + jm.joints(-60, -760, 1260, -60, 110) + f'<rect x="-60" y="-52" width="1320" height="1580" fill="{jm.COB}"/>' + jm.R(-60, -52, 1320, 12, jm.GOLD)
    b += text(600, 148, 172, 'Suez One', 400, jm.WHITE, 'JESUS KILLS!', 'text-anchor="middle" textLength="1070" lengthAdjust="spacingAndGlyphs"')
    b += f'<rect x="160" y="204" width="880" height="880" fill="{jm.GOLD}"/><rect x="170" y="214" width="860" height="860" fill="#fffdf4" stroke="{jm.NAVY}" stroke-width="5"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{jm.NAVY}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#7a1c12" d="{cores()}"/>')
    b += text(600, 1160, 56, 'David Libre', 700, jm.GOLD, addr('jerusalem'), 'text-anchor="middle"') + ''.join(text(600, y, 124, 'Suez One', 400, jm.WHITE, w, 'text-anchor="middle" textLength="1010" lengthAdjust="spacingAndGlyphs"') for y, w in ((1310, 'REPENT BEFORE'), (1450, "IT'S TOO LATE!")))
    b += f'<rect x="-60" y="1510" width="1320" height="760" fill="{jm.PALE}"/>' + f'<g clip-path="url(#jc)">{jm.rays(600, 1800, 1500, 72, jm.GOLD, .55, 0, 6.2832)}</g><clipPath id="jc"><rect x="-60" y="1510" width="1320" height="760"/></clipPath><rect x="-60" y="1504" width="1320" height="12" fill="{jm.GOLD}"/>'
    b += f'<g transform="translate(600 1940) scale(1.2)">{jm.holy()}</g>' + ''.join(put(jm.cloud(), x, y, 1.6) for x, y in ((60, 1960), (270, 2000), (480, 1985), (720, 1995), (930, 1985), (1150, 1960), (160, 2070), (400, 2080), (640, 2080), (880, 2080), (1100, 2070)))
    return b + jm.joints(-60, 1516, 1260, 2240, 110)

def daniel7():
    import tract_daniel7 as d
    from tract_creatures import put
    b = d.night(-760, (d.PLUM, d.VER, d.SAF), 180, -60, 1320, 4) + d.R(-60, -220, 1320, 200, d.SAF) + ''.join(put(d.wind(), x, y, 1.05, g) for x, y, g in ((250, -470, 1), (950, -470, -1), (230, -650, 1), (970, -650, -1)))
    b += put(d.lion(), 320, -76, 1.12) + put(d.bear(), 890, -76, 1.12, -1) + ''.join(d.waves(y, 200, c, k, -60 - q, 1260) for y, c, k, q in ((-130, d.BLUE, d.SKY, 0), (-84, '#2f63a8', d.PARCH, 30)))
    b += d.R(-60, -34, 1320, 1560, d.PLUM) + d.L('M-60 -34H1260', d.INK, 10)
    b += text(600, 144, 148, 'Uncial Antiqua', 400, d.SAF, 'JESUS KILLS!', 'text-anchor="middle" textLength="1080" lengthAdjust="spacingAndGlyphs"')
    b += f'<rect x="156" y="200" width="888" height="888" fill="{d.VER}"/><rect x="170" y="214" width="860" height="860" fill="#fdf5e2" stroke="{d.INK}" stroke-width="5"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="{d.INK}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#7a1c12" d="{cores()}"/>')
    b += text(600, 1164, 58, 'Alegreya', 700, d.PARCH, addr('daniel7'), 'text-anchor="middle"') + ''.join(text(600, y, 112, 'Uncial Antiqua', 400, d.SAF, w, 'text-anchor="middle" textLength="1010" lengthAdjust="spacingAndGlyphs"') for y, w in ((1310, 'REPENT BEFORE'), (1450, "IT'S TOO LATE!")))
    b += d.night(1512, (d.VER, d.SAF, d.ROSE), 150, -60, 1320, 9) + d.L('M-60 1512H1260', d.INK, 10)
    return b + put(d.leopard(), 300, 1960, 1.12) + put(d.fourth(), 906, 1960, 1.06, -1) + ''.join(d.waves(y, 320, c, k, -60 - q, 1260) for y, c, k, q in ((1900, d.BLUE, d.SKY, 0), (1950, '#2f63a8', d.PARCH, 30), (2000, '#17306a', d.SKY, 0), (2050, d.BLUE, d.PARCH, 30), (2100, '#2f63a8', d.SKY, 0), (2150, '#17306a', d.PARCH, 30), (2200, d.BLUE, d.SKY, 0)))

def daniel2():
    import tract_daniel2 as d
    b = d.DEFS + f'<rect x="-60" y="-760" width="1320" height="3000" fill="{d.NIGHT}"/>' + d.rays(600, -330, '#e0a526', .4, 40) + d.glow('qg', 600, -330, 620, '#f9d868', .8)
    b += f'<svg x="-60" y="-760" width="1320" height="742" viewBox="-60 -760 1320 742"><g transform="translate(600 -620) scale(1.34)">{d.image()}</g></svg>'
    b += f'<rect x="-60" y="-24" width="1320" height="1560" fill="{d.DEEP}"/><rect x="-60" y="-30" width="1320" height="10" fill="#f9d868"/>'
    b += '<linearGradient id="qt" x1="0" y1="0" x2="0" y2="1"><stop offset=".1" stop-color="#fff7cf"/><stop offset=".45" stop-color="#f0be3c"/><stop offset=".6" stop-color="#c98a1a"/><stop offset=".85" stop-color="#f9d868"/></linearGradient><linearGradient id="qs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c8894"/><stop offset=".3" stop-color="#fff"/><stop offset=".6" stop-color="#8b97a3"/><stop offset="1" stop-color="#e2e8ed"/></linearGradient>'
    b += text(600, 146, 142, 'Cinzel', 900, 'url(#qt)', 'JESUS KILLS!', 'text-anchor="middle" textLength="1070" lengthAdjust="spacingAndGlyphs"')
    b += f'<rect x="152" y="196" width="896" height="896" fill="url(#qs)"/><rect x="170" y="214" width="860" height="860" fill="#fdfaf0" stroke="{d.INK}" stroke-width="5"/>'
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b += place(220, 264, 760, f'<g fill="#14181c">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="#6b2208" d="{cores()}"/>')
    b += text(600, 1166, 54, 'Spectral', 700, '#e2e8ed', addr('daniel2'), 'text-anchor="middle"') + ''.join(text(600, y, 108, 'Cinzel', 900, 'url(#qt)', w, 'text-anchor="middle" textLength="1010" lengthAdjust="spacingAndGlyphs"') for y, w in ((1310, 'REPENT BEFORE'), (1450, "IT'S TOO LATE!")))
    b += f'<rect x="-60" y="1510" width="1320" height="760" fill="#12171b"/><svg x="-60" y="1510" width="1320" height="760" viewBox="-60 1510 1320 760">' + d.rays(600, 1900, '#66727d', .45) + d.glow('qi', 600, 1880, 560, '#a3afb9', .7) + '</svg>'
    b += f'<svg x="-60" y="1516" width="1320" height="760" viewBox="-60 1516 1320 760"><g transform="translate(540 470) scale(1.3)">{d.image(True)}</g></svg><rect x="-60" y="2026" width="1320" height="260" fill="#2a1c14"/><rect x="-60" y="1506" width="1320" height="10" fill="#a3afb9"/>'
    b += ''.join(d.L(f'M{x} {y}L{x+q} {y-q*.5:.0f}', '#ffe9b0', 8) for x, y, q in ((960, 1830, 200), (990, 1890, 250), (1000, 1950, 200))) + d.bits(40, (640, 1700, 960, 1990), 9, (12, 30), ('clay', 'iron')) + d.bits(60, (-40, 2030, 1240, 2220), 4, (14, 30), ('clay', 'iron', 'bronze', 'silver', 'gold'))
    return b + f'<g transform="translate(880 1950)">{d.stone(1.75)}</g>'

def card(name, back, paper, ink, eye, title, adr, words, over='', w=(1070, 1010), y=(146, 1166, 1310, 1450)):
    """The picture of one of the designs of events in Scripture. back: all that lies behind; paper: the square the code stands on; title, adr, words: (font, weight, size, paint, more)."""
    t = lambda q, x, s, k, n=0: text(600, x, q[2], q[0], q[1], q[3], s, 'text-anchor="middle" ' + (f'textLength="{n}" lengthAdjust="spacingAndGlyphs" ' if n else '') + (q[4] if len(q) > 4 else ''))
    body = ''.join(f'<rect x="{c*10-.1:.1f}" y="{r*10-.1:.1f}" width="{n*10+.2:.1f}" height="10.2"/>' for r, c, n in runs())
    b = back + t(title, y[0], 'JESUS KILLS!', 0, w[0]) + paper + place(220, 264, 760, f'<g fill="{ink}">{body}<path fill-rule="evenodd" d="{rings()}"/></g><path fill="{eye}" d="{cores()}"/>')
    return b + t(adr, y[1], addr(name), 0) + ''.join(t(words, q, s, 0, w[1]) for q, s in ((y[2], 'REPENT BEFORE'), (y[3], "IT'S TOO LATE!"))) + over


def redsea():
    import tract_redsea as d
    b = d.R(-60, -760, 1320, 3000, d.NIGHT) + d.pane(-760, 2240, f'<g transform="translate(-180 -1010) scale(1.74)">{d.cover(2000)}</g>')
    b = d.R(-60, -760, 1320, 3000, d.NIGHT) + d.pane(-760, 90, f'<g transform="translate(-75 -560) scale(1.5)">{d.cover()}</g>') + d.pane(1500, 2240, d.lin('qb', ((0, d.SEA), (1, d.NIGHT)), 0, 1500, 0, 2240) + d.R(-60, 1500, 1320, 760, 'url(#qb)') + f'<g transform="translate(-160 1470) scale(1.7)">{d.four()}</g>')
    b += d.R(-60, 0, 1320, 1510, d.DEEP) + ''.join(d.R(x, 0, 1320, 1510, c) for x, c in ()) + f'<g transform="translate(0 0)">{"".join(d.L(f"M-60 {y}q55 -16 110 0t110 0t110 0t110 0t110 0t110 0t110 0t110 0t110 0t110 0t110 0t110 0", d.TEAL, 5, chr(111)+"pacity=" + chr(34) + ".5" + chr(34)) for y in range(24, 1500, 46))}</g>'
    return card('redsea', b, d.R(152, 196, 896, 896, d.AQUA) + d.R(170, 214, 860, 860, '#f6fffb'), '#071f36', '#8a2415', ('Yeseva One', 400, 150, d.FOAM), ('Mulish', 800, 52, '#fff'), ('Yeseva One', 400, 112, d.GOLD))


def writing():
    import tract_writing as d
    b = d.METAL + d.plaster('qp', 600, 620, 1500, -60, -760, 1320, 3000, 4, 420) + d.words(d.MENE + ' ' + d.MENE, 600, -510, 230) + d.words(d.TEKEL + ' ' + d.PERES, 600, -300, 210) + d.glow('qg', 214, -286, 170, '#fff1c0', .7) + d.turn(d.hand('qh'), 212, -300, 12, 1.12)
    b += d.pane(1500, 2240, d.glow('ql', 600, 1640, 700, '#ffb347', .6) + ''.join(d.put(d.noble(c, d.mixd(c), u, q), x, y, k) for x, y, k, c, u, q in ((40, 2150, 1.7, d.UMB, 1, 0), (1160, 2150, 1.7, d.UMB, 2, 0), (330, 2230, 1.7, d.DARK, 0, 0), (900, 2230, 1.7, d.DARK, 2, 0), (610, 2160, 2, d.WINE, 2, 1))))
    return card('writing', b + d.R(-60, 20, 1320, 1490, d.UMB).replace('/>', ' opacity=".9"/>'), d.R(156, 200, 888, 888, d.GOLD) + d.R(170, 214, 860, 860, '#fff6dd'), '#2a0d06', '#7a1c10', ('Marcellus SC', 400, 150, '#ffe3a0'), ('Crimson Text', 700, 58, '#fff4d2'), ('Marcellus SC', 400, 118, '#ffc65a'))


def carmel():
    import tract_carmel as d
    b = d.R(-60, -760, 1320, 3000, d.INK) + d.pane(-760, 10, d.burst(600, -130, 190, 900, d.PAPER, 9, 2, 5, dens=30) + d.burst(600, -130, 150, 560, d.YEL, 5, 5, 4.6) + d.P(d.ORANGE, 'M-60 -70H1260V20H-60Z') + d.put(d.trench(330, 40), 600, -50, 1.4) + d.put(d.stones(230, 124), 600, -40, 1.5) + d.put(d.firefall(-700), 600, -204, 1.5) + d.put(d.prophet(), 190, -16, 2.7) + d.put(d.low(), 1010, -14, 1.9, -1) + d.put(d.low(), 1180, -44, 1.6, -1))
    b += d.pane(1500, 2240, d.R(-60, 1500, 1320, 760, d.ORANGE) + d.burst(600, 1640, 60, 1000, d.YEL, 9, 51, 6, dens=30) + d.burst(600, 1640, 60, 620, d.PAPER, 5, 52, 5, dens=20) + d.P(d.INK, d.jag([(-60, 1770), (300, 1720), (600, 1700), (900, 1722), (1260, 1770), (1260, 2260), (-60, 2260)], 6, 3)) + d.grain(-60, 1260, 1760, 2240, d.RED, 160, 5, 0, (40, 120), 4) + ''.join(d.put(d.low((d.PAPER, d.YEL, d.BLUE, d.CLAY)[(i + j) % 4], d.INK, d.INK), x + (j % 2) * 90, y, k, 1 if x < 600 else -1) for j, (y, k, st) in enumerate(((1800, 1.3, 170), (1880, 1.6, 200), (1975, 1.95, 240), (2090, 2.3, 280), (2220, 2.7, 330))) for i, x in enumerate(range(-40, 1260, st))))
    return card('carmel', b + d.R(-60, 6, 1320, 12, d.YEL) + d.R(-60, 1496, 1320, 12, d.YEL) + d.grain(-60, 140, 200, 1100, d.ORANGE, 50, 21, 1.57, (40, 110), 4) + d.grain(1060, 1260, 200, 1100, d.ORANGE, 50, 22, 1.57, (40, 110), 4), d.P(d.ORANGE, d.jag([(150, 194), (1050, 194), (1050, 1094), (150, 1094)], 5, 4)) + d.R(170, 214, 860, 860, '#fdf6e6'), d.INK, '#8e1c08', ('Passion One', 900, 190, d.PAPER), ('Asap', 800, 54, d.PAPER), ('Passion One', 900, 150, d.YEL), y=(150, 1168, 1312, 1452))


def plagues():
    import tract_plagues as d
    b = d.heaven(-760, 20, -60, 1260, 110, 26) + d.pane(-380, 12, d.wall(-380, 400, d.PLASTER, 3, -60, 1260) + d.blocks(-372, 30, -60, 1260) + ''.join(d.put(d.locust(('#c8922e', '#8f8a34')[i % 2]), x, y, 1.5) for i, (x, y) in enumerate(((150, -230), (430, -210), (710, -236), (990, -214), (1230, -236)))) + ''.join(d.put(d.frog(c), x, -22, 1.75, g) for x, c, g in ((70, d.GREEN, 1), (290, '#7f9a3c', 1), (500, d.GREEN, 1), (740, '#7f9a3c', -1), (950, d.GREEN, -1), (1160, '#7f9a3c', -1))))
    b += d.R(-60, 20, 1320, 1490, d.NIGHT) + d.blocks(-4, 28, -60, 1260)
    b += d.pane(1500, 2240, d.R(-60, 1500, 1320, 760, d.RED) + d.ripple(1580, 2260, -60, 1260, '#8f2616', 44, 30, 8) + ''.join(d.turn(d.fish(c), x, y, a, k, g) for x, y, a, k, g, c in ((200, 1690, 174, 2.1, 1, '#9fb4a6'), (640, 1650, 186, 1.9, -1, '#c9a35a'), (1040, 1740, 170, 2.1, 1, '#9fb4a6'), (420, 1860, 188, 2.1, -1, '#c9a35a'), (860, 1920, 176, 2.1, 1, '#9fb4a6'), (150, 2030, 172, 2, 1, '#c9a35a'), (600, 2110, 184, 2.1, -1, '#9fb4a6'), (1080, 2120, 176, 2, 1, '#c9a35a')))) + d.blocks(1496, 28, -60, 1260)
    return card('plagues', b, d.R(146, 190, 908, 908, d.GOLD) + d.R(156, 200, 888, 888, d.RED) + d.R(170, 214, 860, 860, '#fdf6e4'), d.BLACK, '#8e2412', ('Metamorphous', 400, 132, '#f4c654'), ('Gelasio', 700, 56, d.WHITE), ('Metamorphous', 400, 104, '#f4c654'))


def passover():
    import tract_passover as d
    b = d.cloth(-60, 1260, -760, 2240, 5, n=150) + d.pane(-760, 10, d.moon(190, -540, 66) + ''.join(d.star(x, y, q) for x, y, q in ((420, -600, 26), (760, -650, 22), (980, -500, 30), (1130, -640, 24), (90, -300, 24), (330, -380, 20), (1140, -330, 24), (620, -540, 18))) + d.put(d.house(1000, 700, 560, 300, wins=False, seed=2), 600, 60, 1))
    b += d.pane(1500, 2240, d.hem(1520, -60, 1260) + d.put(d.basin(170), 580, 2084, 1.5) + d.turn(d.hyssop(320, 3, True), 620, 1996, 12, 1.05) + ''.join(d.flower(x, y, q) for x, y, q in ((170, 1720, 74), (1040, 1700, 80), (150, 1960, 54), (1070, 1960, 60), (330, 1660, 34), (880, 1880, 34), (250, 2140, 44), (1000, 2150, 44))))
    b += d.R(-60, 20, 1320, 1484, d.DYE) + d.L('M-60 20H1260M-60 1502H1260', d.WHITE, 8) + d.DOT('M-60 42H1260M-60 1482H1260', 10, 22) + d.DOT('M40 230V1070M1160 230V1070', 12, 28) + d.DOT('M90 230V1070M1110 230V1070', 8, 28, d.PALE)
    return card('passover', b, d.R(142, 186, 916, 916, d.WHITE) + d.R(152, 196, 896, 896, d.RED) + d.R(170, 214, 860, 860, '#ffffff'), d.DEEP, '#a50c24', ('Chonburi', 400, 136, d.WHITE), ('Nunito Sans', 800, 54, d.WHITE), ('Chonburi', 400, 108, d.WHITE), y=(148, 1166, 1310, 1448))


def bush():
    import tract_bush as d
    hot = d.blend(((0, '#fff6c8'), (.16, '#ffd84d'), (.36, '#f59a1c'), (.6, '#c9551f'), (1, '#6b2a2a')))
    b = d.R(-60, -760, 1320, 3000, d.LEAD) + d.pane(-760, 12, d.glass(-60, 1260, -760, 20, 128, d.night(600, -300, 980), 3, 7) + d.glow('qg', 600, -260, 520, '#fff2b0', .5) + d.put(d.fire(560, 430), 600, 10, 1.42) + d.put(d.bush(1.3), 600, 10, 1.42)) + d.pane(1500, 2240, d.glass(-60, 1260, 1500, 2240, 120, lambda x, y: hot(d.math.hypot(x - 600, y - 1800) / 1050), 23, 7) + d.glow('qh', 600, 1800, 420, '#fffbe0', .7) + d.turn(d.sandal(), 490, 1790, -9, 2.2) + d.turn(d.sandal(), 712, 1806, 7, 2.2, -1))
    c = ('#1f4fa8', '#b3181d', '#1f9a55', '#f5a21c', '#6a2f96'); b += d.R(-60, 6, 1320, 1500, d.LEAD) + ''.join(d.G(d.shade(c[(i * 2 + k) % 5], .1 * (i % 2)), f'M{x} {y}h76v104h-76Z', 7) for k, x in enumerate((36, 1088)) for i, y in enumerate(range(214, 1070, 108)))
    return card('bush', b, d.R(146, 190, 908, 908, '#f5a21c') + d.R(160, 204, 880, 880, d.LEAD) + d.R(170, 214, 860, 860, '#fff8e4'), d.LEAD, '#8f1218', ('Almendra', 700, 172, '#ffe27a'), ('Lora', 700, 54, '#fff8e4'), ('Almendra', 700, 134, '#ffc83d'), y=(150, 1168, 1312, 1450))


def sinai():
    import tract_sinai as d
    m = d.math; lit = lambda x, y: max(.16, 1 - m.hypot(x - 600, (y + 330) * .9) / 760); hot = lambda x, y: max(0, .95 - m.hypot(x - 600, y + 330) / 230)
    b = d.R(-60, -760, 1320, 3000, d.BLACK) + d.pane(-760, 16, d.rays_(600, -330, 150, 900, 300, 3, w=2.6) + d.smoke(600, -370, -900, 5, 1, 44, 130, .7, w=2.6) + d.bolt(250, -720, -170, 4, 10) + d.bolt(980, -720, -190, 9, 10) + d.mountain(((600, 640, 350), (60, 420, 170), (1150, 420, 170)), 20, -60, 1260, lit, 2, 1500, l=(14, 46), w=2.8, warm=hot) + d.flames_(600, -318, 250, 190, 8, 240) + d.crowd(14, 1.2, -40, 1260, 70, 21))
    b += d.pane(1500, 2240, d.rays_(600, 1830, 260, 1000, 420, 71, d.HOT, 2.8, 0, m.tau, .8) + d.rays_(600, 1830, 270, 1000, 300, 73, d.WHITE, 2.4, 0, m.tau, .7) + d.turn(d.tablet(3), 432, 2060, -4, 1.86) + d.turn(d.tablet(9), 770, 2060, 4, 1.86))
    b += d.S(d.WHITE, 'M-60 1504H1260M-60 18H1260', 4)
    return card('sinai', b, d.R(146, 190, 908, 908, d.WHITE) + d.R(152, 196, 896, 896, d.BLACK) + d.R(160, 204, 880, 880, d.AMBER) + d.R(170, 214, 860, 860, '#fbf7ee'), d.BLACK, '#8f4a04', ('League Gothic', 400, 214, d.WHITE), ('PT Serif', 700, 54, d.WHITE), ('League Gothic', 400, 168, '#ffb347'), y=(168, 1168, 1322, 1476), w=(880, 900))


def korah():
    import tract_korah as d
    b = d.R(-60, -760, 1320, 3000, '#4c2220') + d.pane(-760, 14, d.lin('qs', ((0, '#5b2418'), (.5, '#c4532a'), (1, '#f7cf86')), 0, -760, 0, -420) + d.R(-60, -760, 1320, 400, 'url(#qs)') + d.hills(-400, '#b0592f', 60, 170, 4, -60, 1260, 20, 5, d.INK) + d.bed(0, -330, -190, 1, -60, 1260) + d.bed(1, -190, 40, 2, -60, 1260) + d.crack(-340, 40, 700, 520, 5, 600, '#5c1410') + d.P(d.SAND, 'M-60 -350H240L276 -338L252 -316H-60ZM1260 -350H956L926 -338L946 -316H1260Z') + d.L('M-60 -350H240L276 -338L252 -316H-60M1260 -350H956L926 -338L946 -316H1260', d.INK, 6) + d.turn(d.tent('#8a2f1f'), 392, -214, 26, 1.7) + d.turn(d.tent('#3f6f86', '#f3dfb4'), 806, -230, -30, 1.6) + d.turn(d.man(0, (150, 140)), 606, -196, -12, 1.7) + d.turn(d.man(3, (120, 165)), 500, -30, 30, 1.5) + d.turn(d.man(1, (160, 130)), 716, -40, -36, 1.5) + d.stones(330, 880, -300, 10, 22, 7) + d.put(d.runner(0), 90, -350, 1.5, -1) + d.put(d.runner(2), 1100, -350, 1.5))
    b += d.pane(1500, 2240, d.bed(5, 1490, 1700, 3, -60, 1260) + d.bed(6, 1690, 1900, 4, -60, 1260) + d.bed(7, 1890, 2260, 5, -60, 1260) + d.crack(1480, 2260, 520, 760, 6, 600, '#a8281a') + d.rad('qr', 600, 2120, 640, ((0, ('#ff7a2e', .9)), (.35, ('#c4321c', .6)), (1, ('#3a0c0c', 0)))) + d.R(-60, 1500, 1320, 760, 'url(#qr)') + ''.join(d.turn(d.dark(d.man(i, (150, 150))), x, y, a, k) for i, x, y, a, k in ((1, 500, 1690, 24, 1.3), (0, 700, 1760, -40, 1.15), (3, 560, 1880, 160, 1), (2, 690, 1960, 30, .85), (4, 610, 2040, -24, .7), (1, 540, 2080, 150, .55))))
    b += d.pane(8, 1504, d.bed(3, 0, 560, 7, -60, 1260) + d.bed(4, 550, 1130, 8, -60, 1260) + d.bed(5, 1120, 1520, 9, -60, 1260)) + d.L('M-60 8H1260M-60 1504H1260', d.INK, 8)
    return card('korah', b, d.R(144, 188, 912, 912, d.INK) + d.R(156, 200, 888, 888, '#dfa253') + d.R(170, 214, 860, 860, '#fff8ea'), d.INK, '#8f1d12', ('Sigmar One', 400, 132, d.CREAM, 'stroke="#2a120c" stroke-width="22" paint-order="stroke" stroke-linejoin="round"'), ('Hind', 700, 58, d.CREAM), ('Sigmar One', 400, 104, '#ffd98a', 'stroke="#2a120c" stroke-width="18" paint-order="stroke" stroke-linejoin="round"'), y=(140, 1168, 1306, 1440))


def serpent():
    import tract_serpent as d
    T = d.Loom(-60, 1260, -760, 20, 13, 'r'); c, _ = T.at(600, 0); T.rhomb(c, 31, 50, 'kwbbbbggggwwwwrrrr'); T.rhomb(c, 31, 28, 'ky'); d.pole(T, c, 7, 58, 8, 3, 12)
    for i, q in ((-42, 'b'), (-28, 'o'), (28, 'v'), (42, 'g')): d.person_(T, c + i, 56, q, True)
    M = d.Loom(-60, 1260, 20, 1510, 12, 'k'); [M.rhomb(i, j, 6, q) for i in (6, 104) for j, q in zip(range(20, 88, 13), ('wrrg', 'wbbg', 'wvvg', 'woog', 'wrrg', 'wbbg'))]; M.band(0, ['wwwgggwwwooo']); M.band(123, ['wwwgggwwwooo'])
    U = d.Loom(-60, 1260, 1510, 2240, 13, 'g'); c, _ = U.at(600, 0); U.band(0, d.TOOTH, 6); [d.snake(U, c + i, j, 4, q, 'w', f, 14, 5) for i, j, q, f in ((-32, 26, 'r', False), (30, 41, 'b', True), (-32, 56, 'v', False))]
    return card('serpent', d.pane(-760, 20, T.svg('qa')) + d.pane(20, 1512, M.svg('qb')) + d.pane(1510, 2240, U.svg('qc')), d.R(140, 184, 920, 920, d.RED) + d.R(152, 196, 896, 896, d.GOLD) + d.R(164, 208, 872, 872, d.DARK) + d.R(170, 214, 860, 860, '#fdf6e4'), d.DARK, '#7d1512', ('Kumar One', 400, 130, '#f7cf73'), ('Mukta', 800, 58, d.IVORY), ('Kumar One', 400, 104, d.IVORY), y=(152, 1168, 1306, 1440))


def jericho():
    import tract_jericho as d
    r = d.random.Random(3); o = d.Iso(600 - 12 * 30 * d.C30, -330, 30); q = d.random.Random(5); u = d.random.Random(8)
    b = d.R(-60, -760, 1320, 3000, '#7c3f63') + d.pane(-760, 16, d.lin('qs', ((0, '#53396b'), (.5, '#b0597a'), (1, '#fbd79c')), 0, -760, 0, -160) + d.R(-60, -760, 1320, 800, 'url(#qs)') + d.kinds(30, 'qa') + d.ground(-190, 40, 4, -60, 1260, n=60) + d.zig(d.Iso(600 - 8 * 30 * d.C30, -390, 30), 'qa', r, -3, 4, 8, 8) + ''.join(d.put(d.guy(d.IVORY, 'horn'), 70 + i * 176, 2, 2.9) for i in range(7)))
    b += d.pane(1500, 2240, d.R(-60, 1500, 1320, 760, '#d98a72') + d.ground(1800, 2260, 6, -60, 1260, n=90) + d.kinds(34, 'qb') + d.dust([(q.uniform(-60, 1260), 1800 + q.gauss(0, 60), q.uniform(24, 70)) for _ in range(50)], o=.55) + ''.join(d.tumble('qb', [(x + u.uniform(-20, 20), y + u.uniform(-26, 26)) for x in range(-40, 1280, s)], u) for y, s in ((1600, 210), (1700, 170), (1800, 130), (1900, 96), (1980, 80), (2060, 74), (2140, 70))))
    b += d.R(-60, 8, 1320, 1496, '#5a2c50') + d.R(-60, 8, 1320, 10, '#fbd079') + d.R(-60, 1494, 1320, 10, '#fbd079')
    return card('jericho', b, d.R(164, 208, 896, 896, '#2a1420') + d.R(150, 194, 900, 900, '#d99a5c') + d.R(160, 204, 880, 880, d.INK) + d.R(170, 214, 860, 860, '#fff6e4'), '#32161f', '#8f2a20', ('Bevan', 400, 138, '#fbe3b4'), ('Cabin', 700, 58, d.IVORY), ('Bevan', 400, 108, '#fbd079'), y=(148, 1168, 1306, 1440))


def sunstill():
    import tract_sunstill as d
    b = d.R(-60, -760, 1320, 3000, d.BLUE) + d.pane(-760, 20, ''.join(f'<circle cx="600" cy="-320" r="{q}" fill="{c}"/>' for q, c in ((900, '#1a4da6'), (720, '#2360c4'), (560, d.BLUE), (420, '#4f93e6'), (330, d.PALE))) + d.sun(600, -320, 200, 20)) + d.R(-60, 14, 1320, 1492, d.INK)
    b += d.pane(1506, 2240, d.R(-60, 1500, 1320, 760, d.NAVY) + ''.join(d.R(x, y, 9, 9, d.WHITE) for x, y in ((80, 1600), (260, 1700), (420, 1590), (900, 1640), (1080, 1580), (1130, 1760), (180, 1840), (980, 1820))) + d.T(d.BLUE, (-60, 2260), (-60, 1840), (600, 2130), (1260, 1840), (1260, 2260)) + d.T('#0c1a3a', (-60, 2260), (-60, 2010), (600, 2240), (1260, 2010), (1260, 2260)) + d.moon(600, 1780, 170))
    return card('sunstill', b, d.R(150, 194, 900, 900, d.YEL) + d.R(170, 214, 860, 860, '#ffffff'), d.INK, '#c4230f', ('Poppins', 800, 152, d.WHITE), ('Poppins', 600, 54, d.YEL), ('Poppins', 800, 120, d.YEL), y=(152, 1172, 1312, 1448))


def samson():
    import tract_samson as d
    b = d.slip(-60, 1260, -760, 2240, 3, n=120) + d.cast('qm') + d.pane(-760, 16, d.tongues(-712, 44, -60, 1260, 40) + d.turn(d.pillar(620, 96, 3, True), 262, 0, -5, 1) + d.turn(d.pillar(620, 96, 7, True), 938, 0, 5, 1) + d.put(d.samson(), 600, 0, 1.86) + ''.join(d.block(*q) for q in ((540, -640, 84, 40, 24), (690, -610, 70, 36, -36), (420, -610, 60, 32, 50), (800, -640, 60, 32, -18))) + d.falling('qm', ((90, -430, 1.7), (1120, -400, 1.7)), 5) + d.R(-60, -4, 1320, 10, d.INK))
    b += d.R(-60, 6, 1320, 1504, d.INK) + d.pane(1510, 2240, d.key(1528, 66, -60, 1260) + ''.join(d.turn(d.pillar(420, 66, i, True), x, 2110, a, 1.1) for i, (x, a) in enumerate(((160, -40), (420, 52), (700, -28), (940, 46), (1180, -56)))) + ''.join(d.block(*q) for q in ((300, 1700, 90, 44, 30), (560, 1680, 80, 40, -20), (860, 1720, 96, 46, 50), (1100, 1690, 70, 40, -40), (110, 1840, 80, 40, 10), (640, 1860, 90, 44, 70), (1000, 1900, 80, 40, 20), (350, 1960, 100, 46, -30))) + d.falling('qm', ((220, 1840, 1.7), (520, 1960, 1.7), (800, 1880, 1.7), (1080, 2010, 1.7), (400, 2090, 1.6), (700, 2100, 1.6)), 9))
    return card('samson', b, d.R(146, 190, 908, 908, d.CLAY) + d.R(158, 202, 884, 884, d.INK) + d.R(170, 214, 860, 860, '#fbeed6'), d.INK, d.WINE, ('Caesar Dressing', 400, 172, '#f0995a'), ('Cardo', 700, 60, d.CREAM), ('Caesar Dressing', 400, 134, d.CREAM), y=(152, 1168, 1312, 1452))


def assyria():
    import tract_assyria as d
    p = d.NIGHT; a, T = d.used('qat', d.tent(p)); e, F = d.used('qaf', d.fallen(p)); g, G_ = d.used('qag', d.fallen(d.DAWN))
    b = d.stone(p, -60, 1260, -760, 1510, 3) + a + e + g + d.pane(-760, 14, ''.join(d.star(p, x, y, q) for x, y, q in ((120, -640, 26), (330, -560, 20), (880, -600, 24), (1100, -520, 28), (1000, -690, 18), (240, -430, 18))) + ''.join(T(x, -170, 1.7) for x in (60, 420, 780, 1140)) + ''.join(T(x, -90, 1.9) for x in (240, 600, 960)) + d.light('qal', 600, -760, 0, 110, 520, .7) + d.glow('qav', 600, -200, 460, '#fff6dc', .45) + ''.join(F(x, -14, 1.9, 1 if i % 2 else -1) for i, x in enumerate((110, 490, 880, 1240))))
    b += d.pane(1504, 2240, d.stone(d.DAWN, -60, 1260, 1500, 2260, 6) + d.rays(600, 1700, 1200, 40, '#fff3dc', .4, d.math.pi, d.math.tau, .5) + d.put(d.relief('M-90 0A90 90 0 0 1 90 0Z', d.DAWN, 'M-72 0A72 72 0 0 1 72 0M-46 0A46 46 0 0 1 46 0'), 600, 1702, 1.3) + d.relief('M-70 1700H1270V2270H-70Z', d.DAWN) + ''.join(G_(x, y, k, 1 if (x // 10) % 2 else -1) for y, k, xs in ((1770, 1.1, (40, 270, 500, 730, 960, 1190)), (1850, 1.4, (140, 430, 720, 1010)), (1950, 1.75, (40, 400, 760, 1120)), (2070, 2.1, (200, 640, 1080))) for x in xs))
    t = 'stroke="#2b3142" stroke-width="5" paint-order="stroke"'
    return card('assyria', b, d.R(150, 194, 900, 900, '#a4b0cb') + d.R(158, 202, 900, 900, '#363d50') + d.R(170, 214, 860, 860, '#faf5ea'), '#262c3c', '#6e2f18', ('Forum', 400, 172, '#e6ecf8', t), ('Sorts Mill Goudy', 400, 62, '#ffffff'), ('Forum', 400, 136, '#e6ecf8', t), y=(152, 1172, 1314, 1452))


def furnace():
    import tract_furnace as d
    T = d.T; b = d.R(-60, -760, 1320, 3000, T[0]) + ''.join(d.B(c, d.arch(600, 1700, w, t)) for w, t, c in ((900, -1560, '#0c0533'), (840, -1300, T[1]), (740, -1050, T[2]), (650, -880, T[3])))
    b += d.pane(-760, 14, d.mouth(600, 60, 440, -640, 90, 21) + d.clip('qfu', d.arch(600, 60, 440, -640), d.B('#ffa21f', d.flames(40, 620, 130, 3, 120, 1080)) + d.B('#ffc02c', d.flames(40, 480, 116, 4, 120, 1080)) + d.B('#ffd84a', d.flames(40, 330, 100, 5, 120, 1080)) + d.light(660, 10, 540, 84) + d.put(d.walking(k=1), 286, -20, 1.72) + d.put(d.walking(k=0), 466, -14, 1.86) + d.turn(d.walking(k=2), 868, -18, 0, 1.78, -1) + d.B(T[6], d.flames(30, 190, 100, 6, 120, 1080)) + d.B(T[7], d.flames(34, 136, 86, 7, 120, 1080)) + d.B(T[8], d.flames(38, 84, 70, 8, 120, 1080))))
    b += d.R(-60, 12, 1320, 1500, T[1]) + d.R(-60, 1180, 1320, 330, T[0]) + d.pane(1500, 2240, d.R(-60, 1500, 1320, 740, T[0]) + ''.join(d.B(c, d.flames(y, h, s, 20 + i, -60, 1260, 2260)) for i, (y, h, s, c) in enumerate(((1800, 250, 200, T[2]), (1850, 250, 180, T[3]), (1900, 240, 164, T[4]), (1950, 220, 146, T[5]), (2000, 200, 128, T[6]), (2050, 170, 110, T[7]), (2100, 130, 92, T[8])))))
    b += d.scale(56, 230, 1060, 34) + d.scale(1096, 230, 1060, 34).replace('h10', 'h8').replace('h18', 'h14') + d.grid(-60, 1260, -760, 2240)
    return card('furnace', b, d.R(150, 194, 900, 900, T[5]) + d.R(158, 202, 884, 884, T[7]) + d.R(170, 214, 860, 860, '#fff8dc'), T[1], '#a3123f', ('Oxanium', 800, 150, T[8], 'style="text-shadow:0 0 8px #e8402f"'), ("'Exo 2'", 700, 58, '#fffdf0'), ('Oxanium', 800, 118, T[8]), y=(146, 1166, 1306, 1440))


def bones():
    import tract_bones as d
    b = d.film(-60, 1260, -760, 2240, 3) + d.glow('qbo', 600, -420, 620, '#2f6079', .9); e, fs = d.loose('qbl'); s, S_ = d.used('qbs', d.standing(.95)); b += e + s
    b += d.pane(-760, 14, d.dim(''.join(S_(x, -30, 1.3) for x in (70, 1130)), .55) + d.dim(''.join(S_(x, 0, 1.7) for x in (262, 938)), .8) + d.put(d.standing(1, (-24, 24)), 600, 10, 2.02))
    b += d.pane(1500, 2240, d.R(-60, 1500, 1320, 740, d.FILM) + d.dim(d.strewn(fs, 5, -40, 1260, ((1556, 1.2, 130), (1640, 1.4, 150))), .7) + d.strewn(fs, 6, -40, 1270, ((1750, 1.9, 200), (1890, 2.2, 230), (2050, 2.5, 260))))
    b += d.R(84, 176, 1032, 936, '#eaf5f9', x_='opacity=".16"') + d.clips(-60, 1260, 178, 330, 330)
    return card('bones', b, d.R(140, 184, 920, 920, '#b9d6e4') + d.R(154, 198, 892, 892, '#f4fbfd'), d.DEEP, '#0f4260', ('Oswald', 700, 158, d.WHITE), ('Roboto Condensed', 700, 62, d.WHITE), ('Oswald', 700, 124, d.WHITE), y=(144, 1172, 1312, 1448))


def jonah():
    import tract_jonah as d
    b = d.chart(-60, 1260, -760, 2240, 3) + d.rhumbs(600, -380, 32, 2600, .05, .24) + d.pane(-760, 14, d.put(d.cloud(1.5), 150, -640, 1) + d.put(d.cloud(1.4), 1060, -650, 1) + d.blast(260, -690, 300, 1, 3) + d.storm('qj1', -330, 1.5, '#c4d5bd', -80, 1280, 4) + d.turn(d.ship(), 560, -270, -10, 1.62) + d.storm('qj2', -160, 1.6, d.SEA, -80, 1280, 5) + d.turn(d.dove(), 1010, -190, 60, 1.5) + d.storm('qj3', -40, 1.5, '#8fb5a6', -80, 1280, 6))
    b += d.R(-60, 12, 1320, 1500, d.PAPER) + d.chart(-60, 1260, 12, 1510, 6) + d.rhumbs(600, 640, 32, 1500, .05, .2)
    b += d.pane(1504, 2240, d.R(-60, 1504, 1320, 740, d.DEEP) + d.rippled(-60, 1260, 1520, 2110, 7, 130, .5) + d.turn(d.great_fish(), 610, 1826, -8, 1.96) + d.storm('qj6', 2090, 1.5, d.SEA, -80, 1280, 9, low=2300))
    b += d.border(1488, 30, -60, 1260, 60) + d.border(2, 30, -60, 1260, 60)
    t = f'stroke="{d.PAPER}" stroke-width="10" paint-order="stroke"'
    return card('jonah', b, d.R(140, 184, 920, 920, d.INK) + d.R(147, 191, 906, 906, d.OCHRE) + d.R(158, 202, 884, 884, d.INK) + d.R(163, 207, 874, 874, '#fbf4e0'), '#2b190d', '#8f2d18', ('IM Fell DW Pica SC', 400, 168, '#8f2d18', t), ('IM Fell DW Pica', 400, 66, d.INK, t), ('IM Fell DW Pica SC', 400, 134, '#8f2d18', t), y=(154, 1166, 1304, 1440))


def crucifixion():
    import tract_crucifixion as d
    b = d.pats() + d.cloth(d.NIGHT, -60, 1260, -760, 2240)
    c = d.curtain('qxc', -760, 20, -60, 1260, (-60,), 1.16, 580).replace('translate(300 ', 'translate(300 ')
    b += d.pane(-760, 16, d.cloth(d.VIOLET, -60, 1260, -760, 20) + f'<defs><g id="qxc">{d.cherub()}</g></defs>' + ''.join(f'<use href="#qxc" transform="translate({x} -64) scale(1.16)"/>' for x in (286, 914, -250, 1450)) + d.turn(d.stripes(0, -60, 1260), 0, -718, 0, 1) + d.turn(d.stripes(0, -60, 1260), 0, -34, 0, 1) + d.R(-60, -760, 1320, 780, 'url(#xf)') + d.split('qx1', -770, 24, 60, 130, 4, 600, 15))
    b += d.R(-60, 12, 1320, 1500, d.DARK) + d.R(-60, 12, 1320, 1500, 'url(#xw)')
    b += d.pane(1504, 2240, d.cloth('#3a3346', -60, 1260, 1504, 2240) + d.P('#ffe7a6', 'M470 2060H730L860 2240H340Z') + d.cloth(d.VIOLET, -60, 1260, 1504, 2060) + ''.join(f'<use href="#qxc" transform="translate({x} 1956) scale(1.02)"/>' for x in (286, 914, -250, 1450)) + d.turn(d.stripes(0, -60, 1260), 0, 1512, 0, 1) + d.band(1976, 40, 'xG', -60, 1260) + d.stripes(2022, -60, 1260) + d.R(-60, 1504, 1320, 556, 'url(#xf)') + ''.join(d.L(''.join(f'M{x} 2060v{44+(x*7)%13}' for x in range(-60 + 11 * j, 1260, 44)), k, 5) for j, k in enumerate(('#4a48b4', '#c32a3e', '#8a3f94', '#e8dcc0'))) + d.split('qx2', 1496, 2108, 150, 210, 9, 600, 15))
    return card('crucifixion', b, d.R(140, 184, 920, 920, 'url(#xG)') + d.R(152, 196, 896, 896, d.SCARLET) + d.R(163, 207, 874, 874, '#faf3e3'), '#2a1030', '#8c1526', ('Cormorant SC', 700, 172, '#ffe7a6'), ('EB Garamond', 700, 62, '#f1e6cf'), ('Cormorant SC', 700, 136, '#ffe7a6'), y=(150, 1170, 1312, 1450))


def tomb():
    import tract_tomb as d
    b = d.sky(-60, 1260, -760, 200, 900, d.DAWN[:1] + d.DAWN, 3, 190, 46) + d.pane(-760, 14, d.rockface(-60, 1260, lambda x: -330 - 250 * d.math.exp(-((x - 560) / 420) ** 2) + 30 * d.math.sin(x / 150), 30, 4, (820, -330)) + d.door(380, -40, 130, 400) + d.mass('M-70 -52C300 -70 800 -40 1270 -58V40H-70Z', '#e0bf9e', d.EARTH, (-60, 1260, -60, 30), 160, 90, 20, -3, 9, .55) + d.put(d.stone(182, 3), 800, -212, 1) + d.light(800, -492, 1.4))
    b += d.R(-60, 12, 1320, 1500, '#4b4f8f') + d.chalk(-60, 1260, 20, 1500, d.fade(('#6b68a8', '#565a9a', '#4b4f8f', '#43447f'), 12, 1500, .2), 620, 170, 40, -10, 6, .4)
    k, K = d.used('qtk', d.keeper()); q, Q = d.used('qtq', d.keeper('#8f4a78', '#b97a9c')); s, S_ = d.used('qts', d.shield())
    b += d.pane(1504, 2240, d.mass('M-70 1500H1270V2250H-70Z', '#a9b98c', d.SAGE, (-60, 1260, 1500, 2240), 620, 90, 24, -6, 11, .5) + d.mass('M-70 1640C300 1610 800 1660 1270 1626V1960C800 1990 300 1940 -70 1970Z', '#e0bf9e', d.EARTH, (-60, 1260, 1610, 1990), 360, 120, 26, -3, 12, .55) + k + q + s + d.L('M120 1690L620 1780M700 1930L1130 1820', '#7a5a62', 10) + K(330, 1800, 2.3) + Q(860, 1910, 2.3, -1) + S_(660, 1700, 1.7, 1, 74) + d.grass(-60, 1260, 1560, 1650, 220, 13, h=44) + d.grass(-60, 1260, 2010, 2200, 620, 14, h=54) + d.blooms(-40, 1240, 1540, 1620, 24, 15, 2.6) + d.blooms(-40, 1240, 2000, 2130, 44, 16, 3))
    return card('tomb', b, d.R(138, 182, 924, 924, '#f3b8a8', x_='rx="26"') + d.R(152, 196, 896, 896, '#fffaf0', x_='rx="16"'), '#2f2c5c', '#8a3a6a', ('Philosopher', 700, 168, '#fff3cf'), ('Philosopher', 700, 62, '#ffffff'), ('Philosopher', 700, 132, '#fff3cf'), y=(150, 1172, 1312, 1448))


def ananias():
    import tract_ananias as d
    b = d.pats() + d.paper(-60, 1260, -760, 2240) + ''.join(d.braid(y, 70, -60, 1260, '#9db39a', '#dcb79c', 180, 7, 1.4) for y in range(-700, 2240, 140))
    s = d.R(60, -712, 1080, 740, d.PALE) + d.R(60, -712, 1080, 500, 'url(#aT)', x_='opacity=".75"') + d.E('M40 -214H1160V60H40Z', 'S', '#e4ead2', 3) + d.ln(''.join(f'M{600+(x-600)*.6:.0f} -212L{x} 30' for x in range(-400, 1700, 150)), 1.6, d.INK, .6) + d.put(d.hem(330, 58, 'A', '#dfe7cf', d.RUST, 3), 270, -150, 1.75) + d.put(d.hem(330, 58, 'R', '#f3dcc6', d.INK, 4), 930, -150, 1.75) + d.put(d.hem(330, 62, 'S', d.PALE, d.RUST, 5), 600, -166, 1.75) + d.put(d.pile(330, 100, 5, 27), 640, -30, 1) + d.put(d.turn(d.purse(1.9), 0, 0, -72), 440, -50, 1)
    b += d.pane(-760, 14, d.clip('qac', 'M60 -712H1140V40H60Z', s)) + d.R(60, -712, 1080, 752, 'none', 34, d.INK) + d.R(60, -712, 1080, 752, 'none', 2, d.PALE, 'stroke-dasharray="16 7"') + d.R(48, -724, 1104, 776, 'none', 2, d.PALE, 'stroke-dasharray="11 6"') + d.R(72, -700, 1056, 728, 'none', 2, d.PALE, 'stroke-dasharray="11 6"')
    b += d.R(-60, 18, 1320, 1486, d.PAPER) + d.R(-60, 18, 1320, 10, d.INK) + d.R(-60, 1494, 1320, 10, d.INK)
    b += d.pane(1504, 2240, ''.join(d.put(d.star(r, d.INK, d.RUST, 24, 1.6), x, y, 1) for x, y, r in ((600, 1820, 300), (60, 1820, 220), (1140, 1820, 220))) + d.C(600, 1820, 118, d.PALE, 3, d.INK) + d.put(d.coin(110, 0), 600, 1820, 1) + d.put(d.coin(74, 1), 60, 1820, 1) + d.put(d.coin(74, 2), 1140, 1820, 1) + ''.join(d.put(d.coin(64, k, k == 1), x, y, 1) for x, y, k in ((300, 1600, 1), (900, 1600, 2), (300, 2050, 2), (900, 2050, 1))))
    return card('ananias', b, ''.join(d.R(*q) for q in ((136, 180, 928, 928, d.INK), (143, 187, 914, 914, d.PAPER), (150, 194, 900, 900, d.RUST), (154, 198, 892, 892, d.PALE))), d.INK, d.RUST, ('Playfair Display SC', 900, 152, d.INK), ('Libre Caslon Text', 700, 52, d.INK), ('Playfair Display SC', 900, 120, d.INK), y=(148, 1172, 1308, 1444))


def whitethrone():
    import tract_whitethrone as d
    c, F = d.folk('tq'); b = d.tones() + c + d.R(-60, -760, 1320, 3000, '#ffffff')
    s = d.light('qL', 600, -560, 1000, '#c3ced8', -60, 1260, -760, 60) + ''.join(d.turn(d.scroll(210, 128, 2, 6, i + 3, 3), x, y, a, 1) for i, (x, y, a) in enumerate(((150, -500, -8), (1050, -500, 8), (380, -590, -4), (820, -590, 4)))) + d.put(d.scroll(290, 176, 2, 7, 40, 3.4), 600, -470, 1)
    b += d.pane(-760, 26, s + d.crowd(F, ((-210, 1.5, .4, 82), (-120, 2.1, .6, 112), (10, 3, .8, 160), (190, 4.2, 1, 226)), -60, 1260, 5)) + d.lin('qW', ((0, ('#ffffff', 0)), (1, '#ffffff')), 0, -60, 0, 26) + d.R(-60, -60, 1320, 88, 'url(#qW)')
    b += d.pane(1500, 2240, d.lin('qF', ((0, '#ffffff'), (1, '#f6d9c4')), 0, 1500, 0, 1640) + d.R(-60, 1500, 1320, 150, 'url(#qF)') + d.lake(1636, 2240, -60, 1260, 4, 3, 14))
    return card('whitethrone', b, d.R(136, 180, 928, 928, '#15191e') + d.R(150, 194, 900, 900, '#ffffff'), '#15191e', '#c4260e', ('Bodoni Moda', 900, 158, '#15191e', 'style="font-variation-settings:\'opsz\' 13"'), ('Newsreader', 700, 56, '#22272d'), ('Bodoni Moda', 900, 124, '#c4260e', 'style="font-variation-settings:\'opsz\' 13"'), y=(148, 1174, 1310, 1446))


DRAW = {'poster': poster, 'mountain': mountain, 'scroll': scroll, 'cards': cards, 'list': list_, 'newspaper': newspaper,
        'stone': stone, 'road': road, 'neon': neon, 'letter': letter, 'chat': chat, 'comic': comic, 'blocks': blocks, 'portal': portal,
        'dinosaurs': dinosaurs, 'horses': horses, 'spy': spy, 'stage': stage, 'revelation': revelation, 'ark': ark, 'temple': temple, 'wilderness': wilderness, 'sodom': sodom, 'eden': eden, 'babel': babel, 'goliath': goliath, 'spirits': spirits, 'ezekiel10': ezekiel10, 'code': code, 'soap': soap, 'masks': masks, 'noir': noir, 'clock': clock, 'bats': bats, 'stripes': stripes, 'lanes': lanes, 'ducts': ducts, 'desert': desert, 'slime': slime, 'circus': circus, 'shark': shark, 'sword': sword, 'submarine': submarine, 'swing': swing, 'garland': garland, 'camp': camp, 'coin': coin, 'radio': radio, 'ward': ward, 'arcade': arcade, 'diner': diner, 'levels': levels, 'camper': camper, 'midnight': midnight, 'toon': toon, 'jerusalem': jerusalem, 'daniel7': daniel7, 'daniel2': daniel2, 'redsea': redsea, 'writing': writing, 'carmel': carmel, 'plagues': plagues, 'passover': passover, 'bush': bush, 'sinai': sinai, 'korah': korah, 'serpent': serpent, 'jericho': jericho, 'sunstill': sunstill, 'samson': samson, 'assyria': assyria, 'furnace': furnace, 'bones': bones, 'jonah': jonah, 'crucifixion': crucifixion, 'tomb': tomb, 'ananias': ananias, 'whitethrone': whitethrone}
SHOOT = """
const {chromium}=require('playwright');(async()=>{const j=JSON.parse(require('fs').readFileSync(0,'utf8')),b=await chromium.launch();
await Promise.all(j.map(async([o,h])=>{const p=await b.newPage({viewport:{width:1190,height:2800},deviceScaleFactor:1.2});await p.setContent(h,{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:o});await p.close()}));await b.close()})()
"""


def draw(names):
    jobs = []
    for n in names:
        load(address(n))
        jobs.append([file(n), f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={FONT[n]}&display=swap"><body style="margin:0">'
                     f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{X} {Y} {W} {H}" style="display:block">{DRAW[n]()}</svg>'])
    subprocess.run(['node', '-e', SHOOT], input=json.dumps(jobs), text=True, check=True)
    from PIL import Image
    for n in names:
        im = Image.open(file(n)).convert('RGB')
        im.resize((540, 1271), Image.LANCZOS).save(re.sub(r'\.png$', '-small.jpg', file(n)), quality=86)
        if os.path.getsize(file(n)) > 5_000_000: im.quantize(256).save(file(n), optimize=True)   # the granite, in gray grain; bands would show in a glow


def check(names):
    import cv2, numpy as np, zxingcpp
    def second(i, url):
        try: return cv2.QRCodeDetector().detectAndDecode(i)[0] == url
        except cv2.error: return False
    def seen(im, shape):  # what is left when the picture fills a screen of this shape
        h, w = im.shape[:2]; cw, ch = min(w, round(h * shape)), min(h, round(w / shape)); x, y = (w - cw) // 2, (h - ch) // 2
        return im[y:y + ch, x:x + cw]
    for n in names:
        im = cv2.imread(file(n)); url = address(n); small = lambda i, w: cv2.resize(i, (w, w * i.shape[0] // i.shape[1]), interpolation=cv2.INTER_AREA)
        phone = seen(im, 9 / 19.5); a = small(phone, 700); h, w = a.shape[:2]
        m = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32([[60, 40], [w - 20, 0], [w - 70, h - 40], [10, h - 90]]))
        ways = {'whole': im, 'narrow phone': small(seen(im, 9 / 21), 1080), 'phone': phone, 'old phone': small(seen(im, 9 / 16), 750), 'tablet': small(seen(im, 3 / 4), 1200),
                '350 wide': small(phone, 350), '250 wide': small(phone, 250), 'blurred': cv2.GaussianBlur(a, (0, 0), 4), 'tilted': cv2.warpPerspective(a, m, (w, h), borderValue=(128, 128, 128)),
                'dim': np.clip(a * .45 + 40 + np.random.default_rng(1).normal(0, 14, a.shape), 0, 255).astype('uint8'),
                'warm light': np.clip(a * np.array([.55, .8, 1]), 0, 255).astype('uint8')}
        res = {k: (any(r.text == url for r in zxingcpp.read_barcodes(i)), second(i, url)) for k, i in ways.items()}
        print(n, ' '.join(f'{k}:{"yes" if x else "NO"}/{"yes" if y else "no"}' for k, (x, y) in res.items()))
        if not all(x for x, _ in res.values()): sys.exit(f'the code for {n} does not scan')


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--to' in args: i = args.index('--to'); OUT = args[i + 1]; del args[i:i + 2]
    names = args or list(DRAW)
    draw(names); check(names)
