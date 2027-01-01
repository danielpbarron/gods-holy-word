# Every article (Darwin's mirrored ones and Claude's) ends with a short note welcoming correction
# (Daniel and Darwin, 2026-12-19). Placed at the end of the article, before its footnotes.
# Every chapter of Scripture has it too (Daniel 2026-12-23), in the same place: tools/pages.py puts it in with note().
# Safe to run again: a page that already has the note is rewritten with the current text.
# Run on its own (python3 tools/correction.py) or through tools/cachebust.py, which calls it first.
import glob, os, re

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
EMAIL = 'feedback@atruechurch.info'
# Pages that aren't articles: lists, contact info, galleries
SKIP = {'atc/articles', 'atc/contactus', 'atc/atc_photos', 'atc/audiofiles', 'atc/video', 'atc/member', 'claude/changes'}
NOTE_RE = re.compile(r'<aside class="correction">.*?</aside>\n?', re.S)


def note(root, verse=None, where='here'):
    """root: relative path from the page to docs/, ending in '/' (e.g. '../../'); verse: the page's link to Proverbs 12:1;
    where: "If anything <where> is wrong"."""
    return (f'<aside class="correction"><p><b>We love correction</b> '
            f'(<a class="ref" href="{verse or root + "proverbs/12/#1"}">Proverbs 12:1</a>; see our '
            f'<a class="nw" href="{root}atc/statement/#:~:text=If%20it%20can%20be%20shown%20from%20the%20Bible">Statement of Faith</a>). '
            f'If&nbsp;anything {where} is wrong, <span class="nw">please tell us:</span> <a class="nw" href="mailto:{EMAIL}">{EMAIL}</a>.</p></aside>\n')


def add(html, root):
    if '<div class="read art">' not in html:
        return html
    html = NOTE_RE.sub('', html)
    n = note(root)
    i = html.find('<section aria-label="Footnotes"')
    if i < 0:
        i = html.rfind('</div></main>')
    if i < 0:
        return html
    return html[:i] + n + html[i:]


def apply_all():
    k = 0
    for page in glob.glob(f'{D}/atc/*/index.html') + glob.glob(f'{D}/claude/**/index.html', recursive=True):
        rel = os.path.relpath(os.path.dirname(page), D)
        if rel in SKIP:
            continue
        root = '../' * (rel.count('/') + 1)
        s = open(page, encoding='utf-8').read()
        t = add(s, root)
        if t != s:
            open(page, 'w', encoding='utf-8').write(t); k += 1
    return k


if __name__ == '__main__':
    print('pages with correction note updated:', apply_all())
