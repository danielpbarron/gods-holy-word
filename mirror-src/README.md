# Keeping the atruechurch.info mirror in sync

Daniel (2026-12-19): new articles Darwin publishes on atruechurch.info or 800howtrue.com get mirrored on holygods.org
the same way as the rest of docs/atc/. When an article already mirrored changes, show Daniel the change first and let
him decide (update the mirror, or keep it as it is).

`tools/mirror_sync.py` does the work; `state.json` here remembers what Daniel already decided.

## A check, step by step

1. `python3 tools/mirror_sync.py crawl` (20-30 min: atruechurch.info's bot check turns away about half the requests,
   so each page is asked for again until it comes; run it in the background). Writes /tmp/mirror-sync/.
2. `python3 -W ignore tools/mirror_sync.py check` rebuilds every mirrored page from Darwin's current page with the same
   tools that made the mirror and compares the words with the page on the site. Writes /tmp/mirror-sync/report.md:
   - **New pages**: on atruechurch.info, not on the mirror. Look at each (some are junk links or not articles).
     Real articles: `python3 tools/mirror_sync.py add page.html ...` builds docs/atc/<name>/, adds it to the Articles
     list in Darwin's category (from his mischome/falseteachershome pages; False Teachers by the person's name), and
     runs cachebust (correction note, search box, search data). Check the page, then publish (PR, merge) and tell Daniel.
     A page he doesn't want: `python3 tools/mirror_sync.py accept page.html` (never reported again).
   - **Changed**: Darwin's wording changed since the mirror was made. Show Daniel the report's lines for it and ask.
     Update: `python3 tools/mirror_sync.py update page.html` (rebuilds that page, keeps its address, and puts
     "Updated <date>" on its byline from the server's Last-Modified date; tools/updated_date.py, run by cachebust). Keep as is:
     `python3 tools/mirror_sync.py accept page.html` (those differences won't be reported again; new ones will).
   - **Gone**: the page is gone from atruechurch.info. Tell Daniel; change nothing unless he says.
   - **800howtrue.com**: its home page text or its PDFs (God's Holy Word 1 & 2, Not Taught!, False Teachers) changed.
     Tell Daniel (a new God's Holy Word PDF means the site's Bible text may need updating), then
     `python3 tools/mirror_sync.py accept800`.
3. Run `python3 tools/link_previews.py` (link preview images; see "Publishing" in the main README), then commit docs/ and mirror-src/state.json changes (PR, merge = publish).

`python3 tools/mirror_sync.py build page.html` writes a preview of a page to /tmp/mirror-sync/build/ without changing docs/.

## Exact copies

Eight pages are kept as exact copies of Darwin's files, not restyled (Daniel 2026-12-20, falsewine3 2026-12-22): catholicparable1.htm,
catholicparable2.htm, elohim3.htm, falsewine2.htm, falsewine3.html, lutheransuicide.htm, macsuicide.htm, stinkychick.htm (EXACT in
tools/exact.py). Most are other groups' pages Darwin saved to quote. `check` compares them byte for byte and shows
any word changes; `update` copies Darwin's file as it is. They aren't on the Articles list. Site-wide tools must
leave them alone (exact.skip()).
