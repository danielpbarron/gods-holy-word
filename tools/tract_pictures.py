"""The QR codes and pictures on docs/tract/: qr.png and look.jpg in each design's folder. Run by hand (not by cachebust.py).
The codes need drawing only once, since the addresses must never change; the pictures when a design's look changes (--looks).
The codes are the pen strokes Daniel picked (2026-12-26). Every code is read back with two programs before the script ends.
Needs: pip install segno zxing-cpp opencv-python-headless, and the node Playwright."""
import json, os, random, re, subprocess, sys
D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'tract'))
NAMES = ['poster', 'mountain', 'scroll', 'cards', 'list', 'newspaper']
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


def svg(url):
    load(url); f = N * 10 + 80
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-40 -40 {f} {f}" width="1200" height="1200" style="display:block">'
            f'<rect x="-40" y="-40" width="{f}" height="{f}" fill="#fff"/><path d="{finders()}" fill-rule="evenodd"/><path d="{strokes()}"/></svg>')


SHOOT = """
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const j=JSON.parse(fs.readFileSync(0,'utf8')),b=await chromium.launch();
for(const [out,svg] of j.codes){const p=await b.newPage({viewport:{width:1200,height:1200}});await p.setContent('<body style="margin:0">'+svg);await p.screenshot({path:out});await p.close()}
const c=await b.newContext({viewport:{width:390,height:780},deviceScaleFactor:1.6});
await Promise.all(j.looks.map(async([out,f])=>{const p=await c.newPage();await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);await p.screenshot({path:out,type:'jpeg',quality:82})}));
await b.close()})()
"""


def check():
    import cv2, numpy as np, zxingcpp
    for n in NAMES:
        im = cv2.imread(f'{D}/{n}/qr.png'); url = address(n); small = lambda s: cv2.resize(im, (s, s), interpolation=cv2.INTER_AREA)
        a = small(600); m = cv2.getPerspectiveTransform(np.float32([[0, 0], [600, 0], [600, 600], [0, 600]]), np.float32([[60, 40], [580, 0], [530, 570], [10, 520]]))
        dim = np.clip(a * .45 + 40 + np.random.default_rng(1).normal(0, 14, a.shape), 0, 255).astype('uint8')
        ways = {'1000': small(1000), '300': small(300), '200': small(200), 'blurred': cv2.GaussianBlur(a, (0, 0), 4),
                'tilted': cv2.warpPerspective(a, m, (600, 600), borderValue=(128, 128, 128)), 'dim': dim}
        res = {k: (any(r.text == url for r in zxingcpp.read_barcodes(i)), cv2.QRCodeDetector().detectAndDecode(i)[0] == url) for k, i in ways.items()}
        print(n, ' '.join(f'{k}:{"yes" if x else "NO"}/{"yes" if y else "no"}' for k, (x, y) in res.items()))
        if not all(x for x, _ in res.values()): sys.exit(f'the code for {n} does not scan')


if __name__ == '__main__':
    codes = [] if '--looks' in sys.argv else [(f'{D}/{n}/qr.png', svg(address(n))) for n in NAMES]
    looks = [(f'{D}/{n}/look.jpg', f'{D}/{n}/index.html') for n in NAMES]
    subprocess.run(['node', '-e', SHOOT], input=json.dumps({'codes': codes, 'looks': looks}), text=True, check=True)
    check()
