# Draws the site's icon files from two pictures (Daniel 2026-12-28: the Discord server's new icon is the website's icon too):
#   python3 tools/icon_files.py <icon with see-through corners.png> <full square version.png>
# Writes docs/favicon.ico (16, 32 and 48 pixels) and docs/favicon.png (192) from the first, and docs/apple-touch-icon.png (180)
# from the second, because iPhones show see-through parts of a home screen picture as black.
# Today's pictures: 6-rings-black-cover.png and bot-rings-black-cover.png (project files, discord-server/breakout/).
import os, sys
from PIL import Image

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))


def trimmed(im):
    """The drawing without its empty margins, centered in a square, so that it is as large as a tab allows."""
    im = im.crop(im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox())
    n = max(im.size)
    sq = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    sq.paste(im, ((n - im.width) // 2, (n - im.height) // 2))
    return sq


if __name__ == '__main__':
    icon = trimmed(Image.open(sys.argv[1]).convert('RGBA'))
    small = [icon.resize((n, n), Image.LANCZOS) for n in (48, 32, 16)]
    small[0].save(f'{D}/favicon.ico', sizes=[im.size for im in small], append_images=small[1:])
    icon.resize((192, 192), Image.LANCZOS).save(f'{D}/favicon.png', optimize=True)
    Image.open(sys.argv[2]).convert('RGB').resize((180, 180), Image.LANCZOS).save(f'{D}/apple-touch-icon.png', optimize=True)
