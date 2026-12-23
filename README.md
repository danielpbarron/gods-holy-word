# God's Holy Word

A reading website for **God's Holy Word, A Translation with Footnotes**, by Darwin Fish
(Genesis through 2 Kings, Matthew through Romans), completed with Claude's renderings of
the remaining books written in his style. Claude's renderings are marked on every page and
are not Darwin Fish's translation.

Darwin Fish · P. O. Box 130, Moodys, OK 74444, USA · 1-800-HOW-TRUE ·
www.atruechurch.info · www.800howtrue.com

## The site

Everything served is in `docs/` (a static site, no build step needed to host it):

- `index.html`, `style.css`, `app.js`: the reader. Pages are addressed by hash, e.g. `#genesis-1`, `#john-3-16`.
- `data/books.json`: the list of books; `data/<book>.json`: each book's chapters and footnotes.
- `sprites/<book>.webp`: Hebrew words from a few of Darwin's footnotes, cropped from the printed
  volumes because the PDF's text layer loses their vowel points.

The header is the same on every page: the site name, a search button and a menu button. `tools/searchbox.py` writes it
into each page (change the markup or the menu's links there), `docs/header.js` opens the search box and the menu, and
the styles are in `style.css`. After changing any page, style or script, run `python3 tools/cachebust.py`: it rewrites the
shared parts of every page and refreshes the `?v=` stamps, so browsers load the new files.

The fonts, colors, corners, buttons and note boxes are set once, at the top of `style.css`, and used by the reader, the
articles (`docs/atc/article.css`) and My Notes (`docs/mine.js`). New styles should use those variables, not their own fonts or colors.

On chapter pages, the bar with the book and chapter that stays under the header is `whereBar` in `app.js`.

The bare address shows the welcome page (`welcome` in `app.js`) the first time it is opened on a device, and the home page
(`home`) after that. `#welcome` and `#home` always open their own page; the site's name in the header goes to `#home`, and
the About page links to `#welcome`. "Continue at" on the home page is the last chapter opened, saved by `chapter`.

The site is live at https://holygods.org. Cloudflare Workers builds it from `main` on every push
(settings in `wrangler.jsonc`), so merging publishes. The old GitHub Pages address forwards there.

The Discord links on the About page are the `DISCORD_*` constants in `docs/app.js`: `DISCORD_INVITE`
adds the bot to someone's server, and `DISCORD_SERVER` is the invite to our own server.

## Publishing

Whenever a page is added or changed, before pushing:

1. Rebuild it with its own tool, then run `python3 tools/cachebust.py`. Its last line says how many link previews are out of date.
2. Run `python3 tools/link_previews.py`. It redraws the link preview image (the picture chat apps show when a link is
   pasted) of every page that changed and updates the page's preview tags. The Articles list changes when something is
   added to it, so it is redrawn too.
3. Run `python3 tools/link_previews.py --check`. It must say every public page is up to date.
4. Commit the pages and `docs/img/previews/` (new images and deleted old ones) together, in the same push.

If `main` moved in the meantime, merge it first and do steps 1 to 3 again: a change to a shared file such as `style.css`
puts every image out of date (a full redraw takes about a minute).

Public pages are the home page (its image shows the welcome page), the Articles list and everything on that list. Unlisted
pages, redirects, the 404 page and the exact copies of Darwin's files (`tools/exact.py`) get no preview. Chapters are `#`
addresses on the home page, so a chapter link shows the home page's image; when chapters get pages of their own, add their
pattern to `EXTRA` in `tools/link_previews.py`.

## How the data was made (`tools/`)

- `extract_runs.py`: dumps every character (font, size, position) from the two PDF volumes.
- `conv.py`: converts Darwin's legacy fonts (HebraicaII Hebrew, OLBGRK/GraecaII Greek) to Unicode.
- `hebfrag.py`, `renderfrag.py`, `sprites.py`: crop the Unicode-font Hebrew fragments as images.
- `darwin.py`, `build_darwin_json.py`, `post_darwin.py`: rebuild verses, paragraphs and footnotes.
- `build_claude_json.py`: converts Claude's rendered books (HTML) into the same format.
- `refs.py`: links every Scripture reference in the footnotes to its chapter and verse on the site.

The scripts were run with working files under `/tmp/site`; adjust the paths to rebuild.

## Mirror of atruechurch.info (`docs/atc/`)

Darwin Fish's articles from www.atruechurch.info, mirrored with their images, CSS and PDFs
(crawled December 15, 2026). Each page's text is restyled to match the site (site header, fonts,
light and dark mode) with a link to the original; `docs/atc/articles.html` lists every page.
`tools/atc_post.py` (run by mirror2.py) shows the articles' footnote numbers as lowercase roman numerals
linked to their endnotes, and links Scripture references to the site's chapters.
Links to pages that could not be fetched still point at the original site.
Footnotes that name an article (for example "He Is Holy Gods" or "The Lord Is A Man") or link to
atruechurch.info now link to the mirrored copy. Scripts: `tools/crawl.py`, `tools/mirror2.py` (restyle; `tools/mirror.py` was the first version),
`tools/link_articles.py`.
