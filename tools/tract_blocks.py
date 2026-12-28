"""Pixel art for the block world tract (docs/tract/blocks/, Daniel 2026-12-27: "a minecraft themed tract"): textures, lettering,
small pictures and the landscape, all drawn here from scratch, so nothing of the game's own art is copied.
Used by tools/tracts.py and tools/tract_codes.py. Everything comes out as small PNG pictures inside the page, to be shown
enlarged with image-rendering:pixelated."""
import base64, functools, random, struct, zlib


def png(rows):
    """Rows of colors ('#rrggbb', or None for see-through) as the address of a PNG with a palette."""
    pal = [None] + sorted({c for r in rows for c in r if c}); at = {c: i for i, c in enumerate(pal)}
    assert len(pal) <= 256
    chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    data = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', len(rows[0]), len(rows), 8, 3, 0, 0, 0))
            + chunk(b'PLTE', b''.join(bytes.fromhex((c or '#000000')[1:]) for c in pal)) + chunk(b'tRNS', b'\0')
            + chunk(b'IDAT', zlib.compress(b''.join(b'\0' + bytes(at[c] for c in r) for r in rows), 9)) + chunk(b'IEND', b''))
    return 'data:image/png;base64,' + base64.b64encode(data).decode()


# ---------- blocks, 16 x 16
def speckle(seed, colors, clump=.45):
    r = random.Random(seed); g = [[None] * 16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            near = [g[y][x - 1]] * (x > 0) + [g[y - 1][x]] * (y > 0)
            g[y][x] = r.choice(near) if near and r.random() < clump else r.choice(colors)
    return g
STONE = ['#7d7d7d', '#858585', '#747474', '#8b8b8b']; DEEP = ['#3e3e46', '#46464f', '#36363d', '#4d4d57']
DIRT = ['#8a6042', '#7a5236', '#966c4c', '#6b472e']; NETHER = ['#6a1f1f', '#7b2828', '#581717', '#872f2c']
def ore(base, seed, colors):
    g = speckle(seed, base); r = random.Random(seed + 50)
    for cx, cy in ((3, 4), (10, 3), (6, 9), (12, 11), (3, 13)):
        for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (-1, 1)):
            if r.random() < .8: g[(cy + dy) % 16][(cx + dx) % 16] = colors[0] if r.random() < .6 else colors[1]
        g[(cy + 2) % 16][(cx + 1) % 16] = colors[2]
    return g
@functools.cache
def tile(name):
    if name == 'stone': return speckle(1, STONE, .6)
    if name == 'dirt': return speckle(2, DIRT)
    if name == 'deep': return speckle(3, DEEP, .6)
    if name == 'nether': return speckle(4, NETHER, .5)
    if name == 'leaves': return speckle(5, ['#2f7a2b', '#3c8f35', '#27661f', '#4aa040'], .3)
    if name == 'quartz': return speckle(6, ['#f3f1ea', '#eeebe2', '#f8f6f1', '#f3f1ea'], .7)
    if name == 'red': return speckle(7, ['#c2211b', '#d42d24', '#a81812', '#e03c30'], .6)
    if name == 'lava': return speckle(8, ['#e8590c', '#f27a12', '#ffa41f', '#d94a06', '#ffc53a'], .72)
    if name == 'glow': return speckle(9, ['#ffd873', '#f5b942', '#c98a2b', '#ffeeb0'], .4)
    if name == 'coal': return ore(STONE, 11, ('#26262a', '#36363c', '#5c5c5c'))
    if name == 'iron': return ore(STONE, 12, ('#d8ab8c', '#e8c3a6', '#5f5f5f'))
    if name == 'gold': return ore(DEEP, 13, ('#f7d23e', '#fff08a', '#26262c'))
    if name == 'gem': return ore(DEEP, 14, ('#4fe3dc', '#a8fff7', '#26262c'))
    if name == 'ruby': return ore(DEEP, 15, ('#e0201b', '#ff6a5a', '#26262c'))
    if name == 'grass':
        g = [list(r) for r in tile('dirt')]; r = random.Random(20); top = speckle(21, ['#5fae3a', '#6fbf46', '#4f9830', '#7ccb52'], .4)
        for x in range(16):
            for y in range(r.choice((3, 4, 4, 5, 6))): g[y][x] = top[y][x]
        return g
    if name == 'log':
        r = random.Random(22); cols = [r.choice(['#5a4227', '#6b5030', '#4b361f', '#755936']) for _ in range(16)]
        return [[cols[x] if (y * 7 + x * 3) % 11 else '#3f2d19' for x in range(16)] for y in range(16)]
    if name == 'plank':
        g = speckle(23, ['#b78d55', '#bd945b', '#b1874f'], .8)
        for y in range(16):
            for x in range(16):
                if y % 8 == 7 or x == (3 if y < 8 else 11): g[y][x] = '#93693a'
        return g
    raise KeyError(name)
def lay(names):
    """A picture from rows of block names (None: nothing there)."""
    return [[tile(n)[y][x] if n else None for n in row for x in range(16)] for row in names for y in range(16)]


def ground(seed, base, extras, w=8, h=8, share=.13):
    r = random.Random(seed); return lay([[r.choice(extras) if r.random() < share else base for _ in range(w)] for _ in range(h)])
def seam(seed, above, below, w=24):
    """Two rows where one kind of ground gives way to the next."""
    r = random.Random(seed); return lay([[below if r.random() < k else above for _ in range(w)] for k in (.35, .75)])


# ---------- the landscape at the top: 40 blocks wide, so it can repeat
def landscape(rows=12, seed=5):
    r = random.Random(seed); W = 40
    top = [5, 5, 4, 4, 4, 3, 3, 4, 5, 5, 6, 6, 5, 5, 5, 6, 6, 5, 5, 5, 5, 6, 6, 5, 5, 4, 4, 3, 2, 2, 3, 3, 4, 4, 5, 6, 6, 6, 5, 5]
    m = [[None] * W for _ in range(rows)]
    for x in range(W):
        for y in range(top[x], rows):
            d = y - top[x]
            m[y][x] = 'grass' if d == 0 else 'dirt' if d < 3 else r.choice(['coal', 'iron']) if r.random() < .1 else 'stone'
    for cx in (17, 6, 34):   # trees
        g = top[cx]
        for y in range(g - 3, g): m[y][cx] = 'log'
        for dy, half in ((-5, 1), (-4, 2), (-3, 2)):
            for x in range(cx - half, cx + half + 1):
                if 0 <= g + dy and m[g + dy][x % W] in (None, 'log') and not (dy == -3 and x == cx): m[g + dy][x % W] = 'leaves'
    for x, y in ((20, 9), (21, 9), (22, 9), (19, 10), (20, 10), (21, 10), (22, 10), (23, 10)):   # a cave with lava in it
        m[y][x] = 'dark' if y == 9 else 'lava'
    g = [[None] * (16 * W) for _ in range(16 * rows)]
    for y, row in enumerate(m):
        for x, n in enumerate(row):
            for j in range(16):
                for i in range(16): g[16 * y + j][16 * x + i] = None if not n else '#1b1b1f' if n == 'dark' else tile(n)[j][i]
    return g


# ---------- lettering made of blocks
FONT = {'J': '..### ...#. ...#. ...#. ...#. #..#. .##..', 'E': '##### #.... #.... ####. #.... #.... #####', 'S': '.#### #.... #.... .###. ....# ....# ####.',
        'U': '#...# #...# #...# #...# #...# #...# .###.', 'K': '#...# #..#. #.#.. ##... #.#.. #..#. #...#', 'I': '### .#. .#. .#. .#. .#. ###', 'L': '#.... #.... #.... #.... #.... #.... #####',
        '!': '# # # # # . #', 'R': '####. #...# #...# ####. #.#.. #..#. #...#', 'P': '####. #...# #...# ####. #.... #.... #....', 'N': '#...# ##..# #.#.# #..## #...# #...# #...#',
        'T': '##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..', 'B': '####. #...# #...# ####. #...# #...# ####.', 'F': '##### #.... #.... ####. #.... #.... #....', 'O': '.###. #...# #...# #...# #...# #...# .###.',
        'A': '.###. #...# #...# ##### #...# #...# #...#', "'": '# # . . . . .', ' ': '... ... ... ... ... ... ...'}
def lettering(words, blocks, k=8, deep=6):
    """The words in letters of k-pixel squares, cut from the block named for each word, with their undersides showing."""
    cols = []
    for w, b in zip(words.split(' '), blocks):
        if cols: cols += [('', None)] * 3
        for i, ch in enumerate(w):
            if i: cols.append(('', None))
            f = FONT[ch].split(' '); cols += [(''.join(r[x] for r in f), b) for x in range(len(f[0]))]
    on = lambda x, y: 0 <= x < len(cols) and 0 <= y < 7 and cols[x][0][y:y + 1] == '#'
    W, H = len(cols) * k + 2, 7 * k + deep + 2; g = [[None] * W for _ in range(H)]
    shade = lambda c, f: '#' + ''.join(f'{min(255, int(int(c[i:i+2], 16) * f)):02x}' for i in (1, 3, 5))
    for x in range(len(cols)):
        for y in range(7):
            if not on(x, y): continue
            t = tile(cols[x][1])
            for j in range(k + deep):
                for i in range(k):
                    px, py = x * k + i, y * k + j
                    if j >= k:
                        if not on(x, y + 1): g[py + 1][px + 1] = shade(t[py % 16][px % 16], .42)
                        continue
                    f = 1.12
                    if (j == 0 and not on(x, y - 1)) or (i == 0 and not on(x - 1, y)): f = 1.45
                    elif (j == k - 1 and not on(x, y + 1)) or (i == k - 1 and not on(x + 1, y)): f = .72
                    g[py + 1][px + 1] = shade(t[py % 16][px % 16], f)
    out = [r[:] for r in g]                                 # a black line around it all
    for y in range(H):
        for x in range(W):
            if g[y][x] is None and any(0 <= y + b < H and 0 <= x + a < W and g[y + b][x + a] for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))): out[y][x] = '#0d0d0d'
    return out


# ---------- small pictures, 12 x 12
INK = {'k': '#1a1a1a', 'w': '#ffffff', 'g': '#a9a9a9', 'd': '#666666', 'r': '#e0201b', 'R': '#8f0f0c', 'o': '#ff8a1f', 'y': '#ffd83a', 'Y': '#c99a16', 'b': '#8a5a2c', 'B': '#59381a',
       'n': '#4aa040', 'N': '#27661f', 'c': '#4fe3dc', 'C': '#1c8f9c', 'p': '#f4e6c1', '.': None}
ART = {
 'sword': '..........kk .........kck ........kcck .......kcCk. ......kcCk.. .kk..kcCk... .kCkkcCk.... ..kCkCk..... ...kCk...... ..kbkCk..... .kbk.kkk.... kbk.........',
 'heart': '............ ..kkk..kkk.. .krrrkkrrrk. krwwrrrrrrrk krwrrrrrrrrk krrrrrrrrrrk krrrrrrrrrRk .krrrrrrrRk. ..krrrrrRk.. ...krrrRk... ....krRk.... .....kk.....',
 'flame': '.....r...... .....rr..... ..r.rorr.... ..rrroor..r. .rrooooorrr. .roooyyooor. rrooyyyyoorr rooyyywyyoor rooyywwwyoor .rooywwyoor. ..rrooooorr. ....rrrr....',
 'book': '............ .kkkkkkkkkk. kRrrrrrrrrrk kRrryyyyrrrk kRrryrryrrrk kRrryyyyrrrk kRrrrrrrrrrk kRrrrrrrrrrk kRRRRRRRRRRk kpwwwwwwwwk. kRRRRRRRRRRk .kkkkkkkkkk.',
 'skull': '............ ..kkkkkkkk.. .kwwwwwwwwk. .kwwwwwwwgk. .kkkwwwkkkk. .kkkwwwkkkk. .kwwwkkwwgk. .kwwwwwwwgk. ..kwkwkwkk.. ..kwkwkwkk.. ..kkkkkkkk.. ............',
 'tree': '.....yy..... .....nn..... ....nnnN.... ...nnrnNN... ....nnnN.... ...nnnnyN... ..nnynnnNN.. ...nnnnnN... ..nnnnrnNN.. .nnynnnnnNN. .....bB..... .....bB.....',
 'coin': '............ ...kkkkkk... ..kyyyyyyk.. .kyywwyyyYk. .kywyyYYyYk. .kywyyYYyYk. .kyyyyYYyYk. .kyyyyYYyYk. .kyyyyyyyYk. ..kYYYYYYk.. ...kkkkkk... ............',
 'eye': '............ ............ ...kkkkkk... .kkwwwwwwkk. kwwwCccCwwwk kwwCckkcCwwk kwwCckkcCwwk kwwwCccCwwwk .kkwwwwwwkk. ...kkkkkk... ............ ............',
 'crown': '............ ............ k....kk....k yk..kyyk..ky yyk.kyyk.kyy yyykyyyykyyy yyyyyyyyyyyy yyryyccyyryy yyyyyyyyyyyY YYYYYYYYYYYY kkkkkkkkkkkk ............',
 'clock': '............ ...yyyyyy... ..ywwwwwwY.. .ywwwkwwwwY. .ywwwkwwwwY. .ywwwkwwwwY. .ywwwkkkwwY. .ywwwwwwwwY. .ywwwwwwwwY. ..YwwwwwwY.. ...YYYYYY... ............',
 'snake': '............ .......nnnn. ......nnknnn ......nnnnnr ......NNN..r .....NNN.... ..nnnnN..... .nnNN....... .nnnnnnnn... ..NNNNNNnn.. .......nnn.. .nnnnnnnN...',
 'torch': '............ .....yy..... ....yooy.... ....ywoy.... .....oo..... .....bB..... .....bB..... .....bB..... .....bB..... .....bB..... .....bB..... ............',
 'bolt': '......yyyyy. .....yyyyy.. ....yywyy... ...yywyy.... ..yywyyyyy.. ..yyyyywy... .....ywyy... ....yywy.... ....ywy..... ...yyy...... ...yy....... ...y........'}
@functools.cache
def icon(name):
    rows = ART[name].split(' '); assert len(rows) == 12 and all(len(r) == 12 for r in rows), name
    return png([[INK[c] for c in r] for r in rows])
