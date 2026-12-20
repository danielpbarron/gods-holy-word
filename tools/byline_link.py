# The byline's "A True Church" link goes to the article's own page on atruechurch.info (Daniel 2026-12-20),
# the same address as the footer's "Mirrored from" link. Safe to run again. Called by tools/cachebust.py.
import glob, os, re

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
CRUMB = re.compile(r'(<p class="crumbs">.*?<a href=")([^"]*)(">A True Church</a>)', re.S)
ORIG = re.compile(r'Mirrored from <a href="([^"]+)"')


def apply_all():
    k = 0
    for f in glob.glob(f'{D}/atc/*/index.html') + glob.glob(f'{D}/atc/*.htm'):
        s = open(f, encoding='utf-8').read()
        o = ORIG.search(s)
        if not o or o.group(1).rstrip('/') in ('https://www.atruechurch.info', 'http://www.atruechurch.info'): continue
        t = CRUMB.sub(lambda m: m.group(1) + o.group(1) + m.group(3), s, count=1)
        if t != s:
            open(f, 'w', encoding='utf-8').write(t); k += 1
    return k


if __name__ == '__main__':
    print('bylines linked to the original article:', apply_all())
