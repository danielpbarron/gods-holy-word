# Darwin's blog pages end with a stack of empty ruled lines (up to eleven <hr> in a row, with nothing between or after
# them), left over from his page editor. On the site they show as a block of blank lines above the correction note
# (Daniel spotted them on the Blog, 2026-12-23). This removes the ruled lines after the last words of a mirrored page.
# Ruled lines between emails stay: one between replies, two between conversations.
# Safe to run again. Run on its own or through tools/cachebust.py.
import glob, os, re

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
# one step back from the end: a part the site adds, a space, or a tag that shows nothing by itself
STEP = re.compile(r'(?:<aside class="correction">(?:(?!</aside>).)*</aside>'
                  r'|<section class="trackbacks"(?:(?!</section>).)*</section>'
                  r'|\s|&nbsp;|&#160;'
                  r'|<(?!/?(?:img|iframe|video|audio|embed|object|svg|picture|source|script)\b|aside\b|section\b)[^<>]*>)\Z', re.S)
HR = re.compile(r'<hr\b[^>]*>\n?')


def trim(html, end):
    """Remove the ruled lines between the last words before `end` and `end`."""
    i = end
    while True:
        # the parts the site adds are short, so a small window is enough
        w = max(0, i - 3000)
        m = STEP.search(html[w:i])
        if not m:
            break
        i = w + m.start()
    return html[:i] + HR.sub('', html[i:end]) + html[end:]


def clean(html):
    end = html.rfind('</main>')
    if end < 0:
        return html
    html = trim(html, end)
    notes = html.find('<section aria-label="Footnotes"')
    return trim(html, notes) if notes >= 0 else html


def apply_all():
    n = 0
    for page in glob.glob(f'{D}/atc/*/index.html'):
        s = open(page, encoding='utf-8').read()
        t = clean(s)
        if t != s:
            open(page, 'w', encoding='utf-8').write(t); n += 1
    return n


if __name__ == '__main__':
    print('pages with empty ruled lines at the end removed:', apply_all())
