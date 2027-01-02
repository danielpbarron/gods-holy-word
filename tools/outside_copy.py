#!/usr/bin/env python3
"""Put an exact copy of someone else's page on the site, under docs/mirror/ (see OUTSIDE in tools/exact.py).

    python3 tools/outside_copy.py <saved page.html> <the page's own address>

The saved page is one self-contained file made with SingleFile (single-file-cli), pictures and fonts inside, scripts taken out.
It is served as it is at /mirror/<host>/<path>/, so the address itself says where the page is from, and its own
<link rel=canonical> still names the original. One thing is taken out: boxes that stay fixed over the text and can't be
closed once the scripts are gone (WordPress.com's cookie notice and its Comment / Reblog / Subscribe bar).
The untouched saved file is kept with our other copies, in the project folder article-copies/."""
import os, re, sys, urllib.parse

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs')
STUCK = ('eu-cookie-law', 'actionbar')


def cut_div(t, ident):
    m = re.search(r'<div[^>]+\bid="?%s"?[ >]' % ident, t)
    if not m: return t
    depth = 0
    for x in re.finditer(r'<(/?)div\b[^>]*>', t[m.start():]):
        depth += -1 if x[1] else 1
        if depth == 0: return t[:m.start()] + t[m.start() + x.end():]
    return t


def main(saved, address):
    u = urllib.parse.urlsplit(address)
    rel = os.path.join('mirror', u.netloc.lower(), *[p for p in u.path.split('/') if p])
    if not rel.endswith(('.htm', '.html')): rel = os.path.join(rel, 'index.html')
    t = open(saved, encoding='utf-8').read()
    for ident in STUCK: t = cut_div(t, ident)
    out = os.path.join(D, rel); os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(t)
    print('https://holygods.org/' + re.sub(r'index\.html$', '', rel))


if __name__ == '__main__':
    main(*sys.argv[1:3])
