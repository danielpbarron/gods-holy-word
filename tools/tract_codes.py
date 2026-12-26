"""The QR codes on docs/tract/ (qr.png in each design's folder): a 1200x1500 card in the style of its own tract, for people to
keep on their phones (Daniel 2026-12-26). Run by hand, not by cachebust.py:
    python3 tools/tract_codes.py            draws all of them
    python3 tools/tract_codes.py poster     draws the ones named
The addresses in the codes must never change. Every code is read back with two programs, small, blurred, tilted and dimmed; the
script stops if the first can't read one. A new design needs its fonts in FONT and a function named after it in DRAW; keep every
dark square well darker than its background, and leave a plain margin of four squares around the code.
Needs: pip install segno zxing-cpp opencv-python-headless, the node Playwright, and Google Fonts."""
import json, os, random, re, subprocess, sys
D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'tract'))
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


W, H = 1200, 1500
FONT = {'poster': 'Anton&family=Archivo:wght@500;800', 'mountain': 'Grenze:wght@700;900', 'scroll': 'Frank+Ruhl+Libre:wght@500;700;900',
        'cards': 'Archivo:wdth,wght@100..125,400..900', 'list': 'Hanken+Grotesk:wght@600;800', 'newspaper': 'Playfair+Display:wght@900&family=Source+Serif+4:ital,opsz,wght@1,8..60,600'}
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
    b = f'<rect width="{W}" height="{H}" fill="#e10600"/>'
    b += text(56, 268, 262, 'Anton', 400, '#000', 'JESUS KILLS!', 'textLength="1088" lengthAdjust="spacingAndGlyphs"')
    b += f'<rect y="330" width="{W}" height="1040" fill="#fff"/><rect y="1370" width="{W}" height="130" fill="#000"/>'
    b += place(170, 420, 860, f'<path d="{" ".join(sq(r,c) for r,c in cells())}"/><path fill-rule="evenodd" d="{rings()}"/><path fill="#e10600" d="{cores()}"/>')
    return b + text(600, 1455, 46, 'Archivo', 800, '#fff', addr('poster'), 'text-anchor="middle"')

def mountain():
    s = open(D + '/mountain/index.html').read(); i = s.index('<svg class="scene'); sc = s[i:s.index('</svg>', i) + 6]
    b = sc.replace('<svg class="scene" viewBox="0 0 1200 1000"', '<svg width="1200" height="1500" viewBox="0 0 1200 1000"').replace('xMidYMax slice', 'none')
    b += ('<defs><linearGradient id="pan" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff6d8"/><stop offset=".55" stop-color="#ffe08a"/><stop offset="1" stop-color="#ffb84a"/></linearGradient>'
          f'<linearGradient id="ink" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="0" y2="{N*10}"><stop offset="0" stop-color="#0b1020"/><stop offset=".55" stop-color="#2a1218"/><stop offset="1" stop-color="#5c0d04"/></linearGradient>'
          '<filter id="gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="38"/></filter></defs>')
    b = re.sub(r'<g class="bolt">.*?</g>', '', b, flags=re.S)
    rnd = random.Random(5); L, R, top, bot = 150, 1050, 420, 1330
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
    b += fire(62, 150, 150, '#f2590c') + fire(40, 105, 118, '#ff9a1c') + fire(14, 58, 90, 'url(#pan)')
    # the mountain top in front of the fire
    b += ('<path fill="#120a10" d="M0,1500 L0,1420 L70,1372 L118,1310 L205,1296 L300,1322 L390,1304 L505,1328 L640,1306 L742,1324 L850,1300 L960,1318 L1070,1302 L1118,1366 L1200,1408 L1200,1500Z"/>'
          '<path fill="#7d2412" d="M850,1300 L960,1318 L1070,1302 L1118,1366 L1200,1408 L1140,1412 L1076,1378 L1040,1402 L980,1350 L930,1366Z"/>')
    # rough-hewn blocks of rock: each square a slightly uneven four-sided stone
    j = lambda: rnd.uniform(-.9, .9)
    d = ' '.join(f'M{c*10-.4+j():.1f},{r*10-.4+j():.1f} L{c*10+10.4+j():.1f},{r*10-.4+j():.1f} L{c*10+10.4+j():.1f},{r*10+10.4+j():.1f} L{c*10-.4+j():.1f},{r*10+10.4+j():.1f}Z' for r, c in cells())
    b += place(210, 480, 780, f'<path fill="url(#ink)" d="{d}"/><path fill="url(#ink)" fill-rule="evenodd" d="{rings()}"/><path fill="#8a1504" d="{cores()}"/>')
    b += text(600, 215, 250, 'Grenze', 900, '#fff', 'JESUS KILLS!', 'text-anchor="middle" textLength="1080" lengthAdjust="spacingAndGlyphs" style="filter:drop-shadow(0 6px 14px #000a)"')
    return b + text(600, 1462, 48, 'Grenze', 700, '#ffe08a', addr('mountain'), 'text-anchor="middle"')

def scroll():
    b = '''<defs><linearGradient id="rod" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3a1d0c"/><stop offset=".32" stop-color="#a4683a"/><stop offset=".44" stop-color="#d19a62"/><stop offset=".72" stop-color="#7c4722"/><stop offset="1" stop-color="#2d1508"/></linearGradient>
<linearGradient id="edge" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#7a4a1a" stop-opacity=".55"/><stop offset=".06" stop-color="#7a4a1a" stop-opacity="0"/><stop offset=".94" stop-color="#7a4a1a" stop-opacity="0"/><stop offset="1" stop-color="#7a4a1a" stop-opacity=".55"/></linearGradient>
<filter id="n" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".006 .015" numOctaves="5" seed="8"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .26 0 0 0 0 .08 0 0 0 .9 -.28"/></filter></defs>'''
    b += f'<rect width="{W}" height="{H}" fill="#1d120b"/><rect x="70" y="60" width="1060" height="1380" fill="#ecd8ac"/><rect x="70" y="60" width="1060" height="1380" filter="url(#n)" opacity=".5"/><rect x="70" y="60" width="1060" height="1380" fill="url(#edge)"/>'
    for y in (18, 1402):
        b += f'<rect x="14" y="{y}" width="1172" height="80" rx="16" fill="url(#rod)"/>' + ''.join(f'<rect x="{x}" y="{y-10}" width="46" height="100" rx="12" fill="url(#rod)"/>' for x in (44, 1110))
    b += text(1060, 300, 200, 'Frank Ruhl Libre', 700, '#160b05', 'יְהוֹשֻׁעַ', 'direction="rtl" text-anchor="start"')
    b += text(140, 215, 118, 'Frank Ruhl Libre', 900, '#8f1d0f', 'JESUS') + text(140, 325, 118, 'Frank Ruhl Libre', 900, '#8f1d0f', 'KILLS!')
    core = ' '.join(P(x, y, CORE) for x, y in FINDERS); mem = ' '.join(P(x, y, MEM) for x, y in FINDERS)
    b += place(170, 440, 860, f'<g fill="#1d1008"><path fill-rule="evenodd" d="{mem}"/><path d="{strokes()}"/></g><path fill="#8f1d0f" d="{core}"/>')
    return b + text(600, 1376, 42, 'Frank Ruhl Libre', 700, '#4f3018', addr('scroll'), 'text-anchor="middle"')

def cards():
    # a stack of the tract's cards: the code runs down across four of them
    x, y, s = 170, 410, 860; m = s / N
    cuts = [0, 11, 19, 27, N]; pal = [('#ffd9cf', '#5b0f1a'), ('#f2b705', '#1a1200'), ('#e8f4ff', '#0d3b66'), ('#9fe0d0', '#06302b')]
    b = f'<rect width="{W}" height="{H}" fill="#5b0f1a"/>' + ''.join(text(60, yy, 158, 'Archivo', 900, '#ffd9cf', t, 'letter-spacing="-4" style="font-stretch:125%"') for yy, t in ((154, 'JESUS'), (296, 'KILLS!')))
    b += '<defs>'; top = []
    for i, (bg, _) in enumerate(pal):
        a = 330 if i == 0 else y + cuts[i] * m; z = 1360 if i == 3 else y + cuts[i+1] * m; top.append((a, z, bg))
        b += f'<clipPath id="c{i}"><rect x="0" y="{cuts[i]*10}" width="{N*10}" height="{(cuts[i+1]-cuts[i])*10}"/></clipPath>'
    b += '</defs>' + ''.join(f'<rect y="{a:.2f}" width="{W}" height="{z-a+1:.2f}" fill="{bg}"/>' for a, z, bg in top)
    d = ' '.join(sq(r, c) for r, c in cells())
    rr = ' '.join(f'M{X*10+12},{Y*10}h46a12,12 0 0 1 12,12v46a12,12 0 0 1 -12,12h-46a12,12 0 0 1 -12,-12v-46a12,12 0 0 1 12,-12z M{X*10+14},{Y*10+10}a4,4 0 0 0 -4,4v42a4,4 0 0 0 4,4h42a4,4 0 0 0 4,-4v-42a4,4 0 0 0 -4,-4z M{X*10+26},{Y*10+20}h18a6,6 0 0 1 6,6v18a6,6 0 0 1 -6,6h-18a6,6 0 0 1 -6,-6v-18a6,6 0 0 1 6,-6z' for X, Y in FINDERS)
    b += ''.join(place(x, y, s, f'<g clip-path="url(#c{i})" fill="{pal[i][1]}"><path d="{d}"/><path fill-rule="evenodd" d="{rr}"/></g>') for i in range(4))
    return b + text(600, 1448, 46, 'Archivo', 800, '#ffd9cf', addr('cards'), 'text-anchor="middle"')

def list_():
    b = f'<rect width="{W}" height="{H}" fill="#fff"/>' + text(50, 258, 197, 'Hanken Grotesk', 800, '#000', 'JESUS KILLS!', 'letter-spacing="-10"')
    b += f'<rect x="60" y="330" width="1080" height="6"/><rect x="60" y="1368" width="1080" height="6"/>'
    bars = ' '.join(f'M{c*10+4.8},{r*10+.2}h{n*10-9.6}a4.8,4.8 0 0 1 0,9.6h-{n*10-9.6}a4.8,4.8 0 0 1 0,-9.6z' for r, c, n in runs())
    # the tract's yellow marker, drawn behind some of the longest rows
    long_ = sorted((x for x in runs() if x[2] >= 4), key=lambda x: -x[2]); pick = []; 
    for r, c, n in long_:
        if all(abs(r - q[0]) > 2 for q in pick): pick.append((r, c, n))
    mark = ' '.join(f'M{c*10-7},{r*10-2.6}h{n*10+14}v15.2h-{n*10+14}z' for r, c, n in pick[:8])
    b += place(170, 422, 860, f'<path fill="#ffe600" d="{mark}"/><path d="{bars}"/><path fill-rule="evenodd" d="{rings()}"/><path d="{cores()}"/>')
    b += text(60, 1452, 50, 'Hanken Grotesk', 800, '#000', addr('list')) + '<path d="M1090,1414v44M1068,1436h44" stroke="#000" stroke-width="7"/>'
    return b

def newspaper():
    k = '#141414'
    b = f'<rect width="{W}" height="{H}" fill="#f6f3ec"/>'
    for y in (44, 318, 1392): b += f'<rect x="56" y="{y}" width="1088" height="7" fill="{k}"/><rect x="56" y="{y+13}" width="1088" height="3" fill="{k}"/>'
    b += text(600, 246, 168, 'Playfair Display', 900, k, 'JESUS KILLS!', 'text-anchor="middle" letter-spacing="-4"')
    # printed like a newspaper photograph, in halftone dots
    n = N; dots = ''.join(f'<circle cx="{c*10+5}" cy="{r*10+5}" r="{4.75+.75*((c+r)/(2*n)):.2f}"/>' for r, c in cells())
    b += place(170, 432, 860, f'<g fill="{k}">{dots}<path fill-rule="evenodd" d="{rings()}"/><path d="{cores()}"/></g>')
    return b + text(600, 1468, 44, "'Source Serif 4'", 600, k, addr('newspaper'), 'text-anchor="middle" font-style="italic"')


DRAW = {'poster': poster, 'mountain': mountain, 'scroll': scroll, 'cards': cards, 'list': list_, 'newspaper': newspaper}
SHOOT = """
const {chromium}=require('playwright');(async()=>{const j=JSON.parse(require('fs').readFileSync(0,'utf8')),b=await chromium.launch();
await Promise.all(j.map(async([o,h])=>{const p=await b.newPage({viewport:{width:1200,height:1500}});await p.setContent(h,{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:o});await p.close()}));await b.close()})()
"""


def draw(names):
    jobs = []
    for n in names:
        load(address(n))
        jobs.append([f'{D}/{n}/qr.png', f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={FONT[n]}&display=swap"><body style="margin:0">'
                     f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="display:block">{DRAW[n]()}</svg>'])
    subprocess.run(['node', '-e', SHOOT], input=json.dumps(jobs), text=True, check=True)


def check(names):
    import cv2, numpy as np, zxingcpp
    def second(i, url):
        try: return cv2.QRCodeDetector().detectAndDecode(i)[0] == url
        except cv2.error: return False
    for n in names:
        im = cv2.imread(f'{D}/{n}/qr.png'); url = address(n); small = lambda w: cv2.resize(im, (w, w * 5 // 4), interpolation=cv2.INTER_AREA); a = small(600)
        m = cv2.getPerspectiveTransform(np.float32([[0, 0], [600, 0], [600, 750], [0, 750]]), np.float32([[60, 40], [580, 0], [530, 710], [10, 660]]))
        ways = {'full': im, '600': a, '300': small(300), '220': small(220), 'blurred': cv2.GaussianBlur(a, (0, 0), 4),
                'tilted': cv2.warpPerspective(a, m, (600, 750), borderValue=(128, 128, 128)),
                'dim': np.clip(a * .45 + 40 + np.random.default_rng(1).normal(0, 14, a.shape), 0, 255).astype('uint8'),
                'warm light': np.clip(a * np.array([.55, .8, 1]), 0, 255).astype('uint8')}
        res = {k: (any(r.text == url for r in zxingcpp.read_barcodes(i)), second(i, url)) for k, i in ways.items()}
        print(n, ' '.join(f'{k}:{"yes" if x else "NO"}/{"yes" if y else "no"}' for k, (x, y) in res.items()))
        if not all(x for x, _ in res.values()): sys.exit(f'the code for {n} does not scan')


if __name__ == '__main__':
    names = sys.argv[1:] or list(DRAW)
    draw(names); check(names)
