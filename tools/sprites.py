import json, os, re
from PIL import Image
used = json.load(open('/tmp/site/raw/frag_used.json'))
OUT = '/tmp/site/out/sprites'; os.makedirs(OUT, exist_ok=True)
K = 0.36  # css px per sprite px (4x render, ~1.44px per pt)
maps = {}
for slug, ids in used.items():
    ids = list(dict.fromkeys(ids))
    ims = {i: Image.open(f'/tmp/site/frag/{i}.png') for i in ids}
    W = 2000; x = y = rowh = 0; pos = {}
    for i in sorted(ids, key=lambda i: -ims[i].height):
        im = ims[i]
        if x + im.width > W: x = 0; y += rowh + 2; rowh = 0
        pos[i] = (x, y, im.width, im.height); x += im.width + 2; rowh = max(rowh, im.height)
    H = y + rowh
    sp = Image.new('LA', (W, H), (0, 0))
    for i, (px, py, w, h) in pos.items(): sp.paste(ims[i], (px, py))
    sp.save(f'{OUT}/{slug}.webp', lossless=True, quality=100, method=6)
    maps[slug] = {'w': W, 'h': H, 'pos': pos}
    print(slug, len(ids), W, H, os.path.getsize(f'{OUT}/{slug}.webp') // 1024, 'KB')
json.dump(maps, open('/tmp/site/raw/sprites.json', 'w'))
