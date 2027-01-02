"""Makes QR code pictures of the tracts into Live Photos for an iPhone:
    python3 tools/live/make.py sodom spirits        draws those, and writes docs/tract/<name>/IMG_....pvt.zip
    ... --work FOLDER                               keeps the frames there (else /tmp/live-photo); with --join as well, uses the ones already there
Each design has a file beside this one (sodom.py and jerusalem.py give Chrome the parts that move, spirits.py paints its own frames); livephoto.py joins
the still and the movie. Under a minute each. Then run check.py, and apple.swift on a Mac: Apple's own software has the last word. The list of designs on
docs/tracts/ needs its link by hand. The zip holds NAME.pvt, a folder that an iPhone and a Mac open as one Live Photo; its name is a passage, IMG_1924 for
Genesis 19:24. On the iPhone: save the zip to Files, tap it, tap the picture it leaves, tap its name at the top, Save to Photos.
Needs: pip install pillow pillow-heif numpy segno; the node Playwright; ffmpeg with libx265; Google Fonts."""
import importlib, json, multiprocessing as mp, os, subprocess, sys, time, uuid
os.environ['TZ'] = 'America/Chicago'; time.tzset()      # the picture is dated by Daniel's clock
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
import livephoto as lp, tract_codes as tc
MOVIE, STILL = (886, 1920), (1290, 2796)      # the movie no longer than 1920, or the lock screen won't move; the still as sharp as the phone's screen


def start(name, over, size): global PAINTER; PAINTER = importlib.import_module(name).Painter(over, size)
def paint(file, t): PAINTER.frame(t).save(file, compress_level=1)
def draw(de, jobs, size, work, tag):
    """Draws the moments [(file, t)] at this size."""
    w, h = size; fam = tc.FONT[de.NAME].split('&family='); faces = [(f'{x.split("wght@")[1].split(";")[0]} ' if 'wght@' in x else '') + f'40px "{x.split(":")[0].replace("+", " ")}"' for x in fam]; own = hasattr(de, 'Painter'); over = f'{work}/{tag}-over.png'
    if own: frames = [[over, {}]]
    else:
        with mp.Pool(4) as pool: frames = [[f, p] for (f, _), p in zip(jobs, pool.map(de.moving, [t for _, t in jobs]))]
    j = f'{work}/{tag}.json'; json.dump(dict(svg=de.still_parts(), w=w, h=h, clear=own, box=f'{tc.X} {de.TOP} {tc.W} {tc.W * h / w:.3f}', fonts=f'https://fonts.googleapis.com/css2?family={tc.FONT[de.NAME]}&display=block', faces=faces, frames=frames), open(j, 'w'))
    subprocess.run(['node', f'{HERE}/render.js', j], check=True); os.remove(j)
    if own:
        with mp.Pool(min(4, len(jobs)), start, (de.__name__, over, size)) as pool: pool.starmap(paint, jobs)


def encode(files, dst, crf, fps):
    """HEVC as the lock screen wants it. Apple shows a BT.709 movie with a plain 1.961 curve and the still with sRGB's, so the
    frames are bent from the one to the other first; without that the oranges jump when the movie stops on the still."""
    import numpy as np; from PIL import Image
    v = np.arange(256) / 255; lin = np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4); bend = np.round(255 * lin ** (1 / 1.961)).astype('uint8')
    w, h = Image.open(files[0]).size
    x = f'bframes=0:keyint={fps}:min-keyint={fps}:scenecut=0:open-gop=0:info=0:vbv-maxrate=16000:vbv-bufsize=16000:colorprim=bt709:transfer=bt709:colormatrix=bt709:range=limited:log-level=error'
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,format=yuv420p',
        '-c:v', 'libx265', '-profile:v', 'main', '-preset', 'medium', '-crf', str(crf), '-x265-params', x, '-tag:v', 'hvc1', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv', '-video_track_timescale', '600', '-an', dst], stdin=subprocess.PIPE)
    for f in files: p.stdin.write(bend[np.asarray(Image.open(f).convert('RGB'))].tobytes())
    p.stdin.close(); assert p.wait() == 0


def main(design, work, join=False):
    from PIL import Image
    de = importlib.import_module(design); work = f'{work}/{design}'; os.makedirs(work, exist_ok=True); fps = getattr(de, 'FPS', 60); n = round(de.D * fps); at = round(de.T0 * fps); name = de.FILE
    files = [f'{work}/f{i:03}.png' for i in range(n)]
    if not (join and os.path.exists(f'{work}/still.png') and os.path.exists(files[-1])): draw(de, [(f, i / fps) for i, f in enumerate(files)], MOVIE, work, 'movie'); draw(de, [(f'{work}/still.png', de.T0)], STILL, work, 'still')
    encode(files, f'{work}/plain.mov', getattr(de, 'CRF', 19), fps); uid = str(uuid.uuid4()).upper(); out = f'{HERE}/../../docs/tract/{de.NAME}/{name}.pvt.zip'
    lp.movie(f'{work}/plain.mov', f'{work}/{name}.MOV', uid, at, fps); lp.still(Image.open(f'{work}/still.png'), f'{work}/{name}.HEIC', uid)
    lp.package(name, f'{work}/{name}.HEIC', f'{work}/{name}.MOV', out); print(design, uid, f'{os.path.getsize(out) / 1e6:.1f} MB', os.path.normpath(out))


if __name__ == '__main__':
    a = sys.argv[1:]; work = '/tmp/live-photo'
    if '--work' in a: i = a.index('--work'); work = a[i + 1]; del a[i:i + 2]
    join = '--join' in a; a = [x for x in a if x != '--join']
    for x in a: main(x, work, join)
