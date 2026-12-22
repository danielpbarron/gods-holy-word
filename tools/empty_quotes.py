# Some of Darwin's pages carry empty <blockquote> wrappers left over from his page editor
# (e.g. driscoll.html has "<blockquote><div align="left"></div></blockquote>" under the title).
# On atruechurch.info they're invisible; with the site's quote bar they show as an empty quote box
# (Daniel spotted one on Driscoll, 2026-12-19). This removes every blockquote that holds no text
# and no image or media. Safe to run again. Run on its own or through tools/cachebust.py.
import glob, os, re
import exact

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
# innermost blockquote (no nested blockquote) whose content is only tags without media, spaces, &nbsp;
EMPTY = re.compile(r'<blockquote\b[^>]*>(?:(?!</?blockquote)(?:\s|&nbsp;|\xa0|&#160;|<(?!/?(?:img|iframe|video|audio|embed|object|svg|picture|source)\b)[^>]*>))*</blockquote>\n?')


def clean(html):
    while True:
        t = EMPTY.sub('', html)
        if t == html:
            return html
        html = t


def apply_all():
    n = 0
    for page in exact.skip(glob.glob(f'{D}/atc/**/*.html', recursive=True)) + glob.glob(f'{D}/claude/**/*.html', recursive=True):
        s = open(page, encoding='utf-8').read()
        t = clean(s)
        if t != s:
            open(page, 'w', encoding='utf-8').write(t); n += 1
    return n


if __name__ == '__main__':
    print('pages with empty quote boxes removed:', apply_all())
