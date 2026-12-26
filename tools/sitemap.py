# Writes docs/sitemap.xml, the list of the site's pages for search engines (Daniel 2026-12-22). docs/robots.txt tells them
# where it is. It lists the public pages, the same ones that get a link preview picture (pages() in tools/link_previews.py);
# an unlisted article must never be in it. Pages that have a preview but are linked from nowhere (the Spanish pages,
# unlinked() there) are not public and are not listed either.
# Run on its own (python3 tools/sitemap.py) or through tools/cachebust.py.
import os, sys, urllib.parse
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import link_previews


def build():
    """Returns the number of pages listed."""
    urls = [link_previews.address(p) for p in link_previews.pages()]
    s = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
         + ''.join(f'<url><loc>{escape(u)}</loc></url>\n' for u in urls) + '</urlset>\n')
    open(os.path.join(link_previews.D, 'sitemap.xml'), 'w', encoding='utf-8').write(s)
    return len(urls)


if __name__ == '__main__':
    print('pages in the sitemap:', build())
