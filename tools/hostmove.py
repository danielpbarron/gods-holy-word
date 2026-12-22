# The site moved to https://holygods.org (2026-12-19, served by Cloudflare from docs/).
# GitHub Pages still serves docs/ at danielpbarron.github.io/gods-holy-word, so every page carries
# this one-line script: on the github.io address it sends the reader to the same page on holygods.org,
# keeping the path and the #verse. On holygods.org it does nothing.
# Safe to run again. Run on its own (python3 tools/hostmove.py) or through tools/cachebust.py.
import glob, os, re
import exact

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
HOST = 'https://holygods.org'
TAG = ('<script data-hostmove>if(/github\\.io$/.test(location.hostname))location.replace("' + HOST +
       '"+location.pathname.replace(/^\\/gods-holy-word/,"")+location.search+location.hash)</script>')
TAG_RE = re.compile(r'<script data-hostmove>.*?</script>\n?')


def add(html):
    html = TAG_RE.sub('', html)
    m = re.search(r'<head[^>]*>\n?', html)
    if not m:
        return html
    return html[:m.end()] + TAG + '\n' + html[m.end():]


def apply_all():
    n = 0
    for page in exact.skip(glob.glob(f'{D}/**/*.html', recursive=True)):
        s = open(page, encoding='utf-8').read()
        t = add(s)
        if t != s:
            open(page, 'w', encoding='utf-8').write(t); n += 1
    return n


if __name__ == '__main__':
    print('pages with host redirect updated:', apply_all())
