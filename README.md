# God's Holy Word

A reading website for **God's Holy Word, A Translation with Footnotes**, by Darwin Fish
(Genesis through 2 Kings, Matthew through Romans), completed with Claude's renderings of
the remaining books written in his style. Claude's renderings are marked on every page and
are not Darwin Fish's translation.

Darwin Fish · P. O. Box 130, Moodys, OK 74444, USA · 1-800-HOW-TRUE ·
www.atruechurch.info · www.800howtrue.com

## The site

Everything served is in `docs/` (a static site, no build step needed to host it):

- `<book>/<chapter>/index.html`: a page for each chapter, with its text and footnotes in it, at an address like
  https://holygods.org/john/3/. A verse is `/john/3/#16`, and its footnotes are `/john/3/#16~fn`.
- `<book>/index.html`: a page for each book, with its chapters.
- `index.html`: the welcome page. `home/`, `english/` (the list of books, "Books" in the menu;
  `books/` forwards to it), `about/`, `search/`: the other pages.
- `data/books.json`: the list of books; `data/<book>.json`: each book's chapters and footnotes.
- `sprites/<book>.webp`: Hebrew words from a few of Darwin's footnotes, cropped from the printed
  volumes because the PDF's text layer loses their vowel points.
- `download/`: the whole translation and the articles as text files for loading into an AI (see "Files for AI"), and copies
  of Darwin's two PDF volumes.
- `favicon.ico`, `favicon.png`: the icon in browser tabs. `apple-touch-icon.png`: the picture phones use when a reader adds the
  site to the home screen (steps on the About page). `tools/icon_files.py` draws them, `tools/home_icon.py` names them in every page.
- `img/titus-sketch.webp`: the pencil sketch behind the title on the welcome page, drawn by `tools/welcome_sketch.py` from the photo of the Arch of Titus.
- `_headers`: has Cloudflare send the text files as UTF-8, so browsers show their Hebrew and Greek.
- `sitemap.xml`: the list of public pages for search engines, written by `tools/sitemap.py`; `robots.txt` points to it.

`tools/pages.py` writes the book and chapter pages and the list of books from `data/`, so **change the text in `data/`,
never in the pages**. Links in `data/` are short (`#john-3-16`), and `tools/pages.py` turns them into addresses. The tools
that write articles use the short form too (`../../#john-3-16`), and `tools/addresses.py` changes those.

Verses are numbered as in English Bibles. Where the Hebrew text has another number, `data/` gives it in a note on that verse
(ids 700001 and up: "In the Hebrew manuscripts this is verse 5."). `tools/heb_shift.py` puts those together, so the pages and
the files for AI show one note for the whole stretch of verses, saying where it starts and ends, on every verse of it. Change the
numbers in `data/` and the words of the note in `heb_shift.py`; `python3 tools/heb_shift.py` lists every note.

Each book's page ends with a note on how it was translated, and `tools/how_translated.py` puts it there. For Claude's books the note is
`intro` in `data/<book>.json`, and the files for AI have it too. For Darwin's 18 books it is in the tool, so that their data holds nothing
but his own work. Those notes are by Claude and say so in their first line. They only put together what Darwin says in his preface,
translation notes and footnotes, with his words in quotation marks, and give plain facts. The line on the verse numbers is never written
by hand: the tool makes it from the Hebrew numbers in `data/`. `python3 tools/how_translated.py` prints all 66 notes.

Until December 2026 every chapter was a `#` address on the home page (`https://holygods.org/#john-3-16`). Those still work:
`refs.js` sends them to the chapter's page.

What the pages do in the browser: `app.js` runs a chapter (footnotes, marking the verse in the address, hiding numbers),
`search.js` and `near.js` the search page (see "Search"), `refs.js` reads references and old addresses, `share.js` makes links
to selected words, and `mine.js` is My Notes. A reader's notes, highlights and bookmarks can be kept in named groups (Daniel
2026-12-27): while a group is chosen, everything saved goes into it. A group can have a short description (`about`). A group can be turned off, and then doesn't show on the pages (`off`). Several things can be moved from one group to another at once. One group can be sent to someone as a file and added to their own notes, or put on
the website and opened by a link (`holygods.org/notes/<id>`, kept by `worker/index.js`, which also
draws the link's preview card, a Bible with the group's name on a sticky note: `worker/card.js`, `tools/note_card.py`; Daniel can remove any at `/admin/groups`). A group can be one of questions, with an answer box under each and a "Send answers" button; only we can make one, and the answers are kept by the Worker and shown only at `/admin/groups` or with our key (`answers` in `worker/index.js`). How they are stored is at the top of `mine.js`. Passages mentioned in a note are links (`mentions` in `refs.js`).

The header is the same on every page: the site name and three icons, a book (Books), a newspaper (Articles) and an i in a
circle (About). `tools/searchbox.py` writes it into each page (change the markup or the links there), and the styles are in
`style.css`. The search button is in the row of icons under the header (see "Buttons above the title"). The home page and the
search page have a search box of their own instead, and on the welcome page, which has neither, the button is in the header
(`docs/header.js` runs that one). After changing any page, style or script, run `python3 tools/cachebust.py`: it rewrites the
shared parts of every page and refreshes the `?v=` stamps, so browsers load the new files.

The fonts, colors, corners, buttons and note boxes are set once, at the top of `style.css`, and used by the reader, the
articles (`docs/atc/article.css`) and My Notes (`docs/mine.js`). New styles should use those variables, not their own fonts or colors.
Each color there has a day and a night value; the reader's device picks which. Links are underlined only when hovered over.

The bare address shows the welcome page the first time it is opened on a device, and goes on to the home page (`home/`)
after that (`front` in `refs.js`). `#welcome` always shows the welcome page; the About page links to it. The site's name in
the header goes to `home/`. "Continue at" on the home page is the last chapter opened, saved by `app.js`.

The site is live at https://holygods.org. Cloudflare Workers builds it from `main` on every push
(settings in `wrangler.jsonc`), so merging publishes. The old GitHub Pages address forwards there.

The Discord links are on the About page (`about/index.html`): one adds the bot to someone's server, the other is the invite
to our own server.

## Publishing

Whenever a page is added or changed, before pushing:

1. Rebuild it with its own tool (not needed for a change to `docs/data/`), then run `python3 tools/cachebust.py`. It writes the
   book and chapter pages, the files for AI and the sitemap. Its last line says how many link previews are out of date.
2. Run `python3 tools/link_previews.py`. It redraws the link preview image (the picture chat apps show when a link is
   pasted) of every page that changed and updates the page's preview tags. The Articles list changes when something is
   added to it, so it is redrawn too. A chapter's picture is an open Bible turned to it (`tools/chapter_previews.js`), a book's the same Bible at the start of the book (`tools/book_previews.js`), an
   article's is a newspaper with its title as the headline (`tools/article_previews.js`), and the two lists of books have the closed Bible of the note groups' card (`tools/cover_previews.js`); Daniel, December 28, 2026.
3. Run `python3 tools/link_previews.py --check`. It must say every public page is up to date.
4. Commit the pages, `docs/download/` and `docs/img/previews/` (new and changed images) together, in the same push.

If `main` moved in the meantime, merge it first and do steps 1 to 3 again: a change to a shared file such as `style.css`
puts every image out of date (a full redraw takes about five minutes).

Public pages are the welcome page, the Articles list and everything on that list, and the pages in `EXTRA` in
`tools/link_previews.py`: home, Books, About, and every book and chapter. The sitemap lists the same pages. Unlisted pages,
redirects, the search page, the 404 page and the exact copies of Darwin's files (`tools/exact.py`) get no preview and are
not in the sitemap. One exception: the Spanish pages and the tract designs (`UNLINKED` in `tools/link_previews.py`) get a preview, because Daniel
shares their addresses by hand, and still are not in the sitemap. The same goes for Claude's articles that are off the list for now.

**Exact copies of other people's pages (`docs/mirror/`).** Pages about Darwin Fish or A True Church by other writers, mostly
against him, which Daniel asked to have mirrored (January 1, 2027). Each is the page as it was found, one self-contained file,
at `/mirror/<the page's host>/<its path>/`, put there by `python3 tools/outside_copy.py <saved page> <its address>`; a PDF or
other file is copied byte for byte. They are not Darwin's and not approved by him, so they stay off the Articles list, the
search, the downloads, the RSS file and the sitemap and get no link preview; `tools/exact.py` makes the site-wide tools leave
them alone, and `docs/_headers` keeps them out of search engines. A site that is gone (atruecult.com, and atruecult.info
before it) or that refuses our machine (RationalWiki, Bruce Gerencser, Christian Forums) is copied from the Wayback Machine or
through the browser on Daniel's Mac; the copy's first line, a comment, names the Wayback Machine's copy it was made from.
CARM's article shows its whole text only to a reader who has passed the site's "verify" step. That step is a person's, so
Daniel passed it and saved the page in his browser, and the copy is built from the page he saved (its comment says so).
Links from one copy to a page that is also copied go to our copy. The tool's first lines say what else is changed, which is
little: boxes stuck over the text are taken out, the sound players on a page get their addresses back, and a token that a
site handed the browser a page was saved in is blanked.

The folder also holds pages that are not about Darwin, which Daniel asked to have mirrored the same way (January 2, 2027:
the gospel page of www.dontperish2.com, signed "Brother Tupos and Sister Aman"). Its seven players are not the browser's own
but bars that the site's scripts draw and drive, and a copy keeps none of a site's scripts. So `--sound --players` puts the
recordings' addresses back and adds the few lines of `tools/outside_players.js`, ours, at the page's end (the first words
in them say so): each bar plays, pauses, shows the time, jumps, mutes and sets the volume as on the site. The recordings play
from the site's own address, since three of the seven are over the 25 MiB a file here may have. A page of that kind (made
with Tailwind 4) has to be saved with every style rule kept, or its headline comes out another size: the steps and the
checks (`sfsave2.sh`, `cmp.js`, `playtest.js`) are in the project folder, `article-copies/mirror-sources/`.

**Claude's articles and the Articles list.** On December 27, 2026 Daniel took all of them off the list until he has checked every
quote against its source. To put one back: add its address to `CHECKED` in `tools/articles_index.py`, run
`python3 tools/articles_index.py refresh`, then the steps above. The home page, the search, the sitemap and the files for AI follow
the list by themselves.

**Articles that Daniel and Darwin have checked and edited.** Once both of them have gone through a whole article of Claude's, its
byline says "produced by Claude · checked and edited by Daniel and Darwin" (Darwin's words, January 1, 2027) in place of "by Claude,
... not written or reviewed by Darwin Fish". Add the article's address to `BOTH` in `tools/checked_note.py`, then do the steps above.
Daniel's check of the quotes alone doesn't count, and no article has the note until they say they are done with it. `cachebust.py`
then keeps the article's words in `tools/checked_articles/`, and when they are changed later it says so; the next article on what has
changed tells it.

**Bold, italics and underlining in a quote.** Claude's articles keep what the source has, and say so in the parentheses after the
quote, in Darwin's words: "bold in original", "italics in original" (Daniel, December 28, 2026). `tools/claude_articles/source_marks.py`
adds it when an article is written. When the emphasis is ours, write it by hand: "(Luke 8:12, italics added)".

**A quote's clip has only the words quoted.** Where one recording was used for several quotes, `cuts` in
`tools/claude_articles/godlogic_clips.json` names the clip of each.

## Darwin's own verses in Claude's books

Darwin goes over verses of Claude's books and edits or approves them, and each one counts as his translation (January 1, 2027).
Its number stands in a solid blue box, the blue that marks his books. Put his wording in `docs/data/<book>.json` if he changed it,
run `python3 tools/his_verse.py "1 Timothy 2:5"`, then the steps under "Publishing".

## The tract designs (`tract/`)

`docs/tract/<name>/` are the designs of the tract, written by `tools/tracts.py` (run by `cachebust.py`) from the words of
`docs/atc/tract/index.html`; change the words there only. The table `TOPIC` says which article each statement leads to.
`docs/tracts/index.html` lists them by hand (it was at `tract/` until 2026-12-28, which forwards to it). `tools/tract_codes.py` draws the QR codes, each in its tract's style, and
`tools/tract_pictures.py` the pictures (after a change of a design's look). People have the codes saved on their phones, so the
addresses must never change. `tools/tract_previews.js` holds how each design is laid out in its link preview; a new design needs a line there. `tools/tract_blocks.py` draws the pixel pictures of the block world.

**Live versions for iPhone.** Some codes also come as a Live Photo, `docs/tract/<name>/IMG_....pvt.zip`: the picture moves around the code
for three seconds, and the code never moves. Daniel asked for them on January 1, 2027, with the still picture kept beside them.
`python3 tools/live/make.py <name>` makes one, `tools/live/check.py` checks it, and `tools/live/apple.swift` asks Apple's own software on
a Mac. A design needs a file there that says what moves; `tools/live/common.py` has what those files share. A lock screen plays only the
last 13 frames before the still, so everything big happens in those: the clips have 30 frames a second, and `go()` and `left()` count in
the 13. What moves passes behind the title and the code, over the whole picture, and is gone at the still, which is the published code as
it was (Babel's without its fine grid). A design that is drawn again gets a new file name (the name is a passage), so that it can't be
mixed up with the old one on a phone.

Only an iPhone can tell whether its lock screen plays a design. On January 1, 2027, Daniel's refused three Babels in a row ("Motion Not
Available") that `check.py` and a Mac had passed, and two guesses at the reason were wrong. What found it was four test versions at once,
each with one thing changed and a mark in the title: the phone plays everything moving without the fine grid of the published picture, and
the grid with only the bricks or only the tower moving, but not the grid with everything moving. Apple doesn't say why. So have him try a
new design as his lock screen before it goes on the page. Then, by hand in `docs/tracts/index.html`: the link "Save the live version" with
its line under the design, and its name in the section "Live versions for iPhone".

## Translations in progress (`translations/`)

An unlisted page for Daniel with every translation into another language: what is done, links, and what is still to be decided.
Edit `docs/translations/index.html` by hand when a translation is started, finished or changed. Nothing on the site links to it.

## Thank you (`thanks/`)

The site's features and who suggested each (Daniel 2026-12-27). Edit `docs/thanks/index.html` by hand: when a feature is added,
add a line with the person who suggested it, with `class="other"` when that is not Daniel, so that it stands out. Only the About page links to it.

## The RSS file (`rss.xml`)

A feed reader (an app that follows websites) is given https://holygods.org/rss.xml and shows its owner each new entry (Daniel,
January 1, 2027). `tools/feed.py`, run by `cachebust.py`, writes the file from three lists:

- Darwin's articles that are new on the Articles list (`tools/listed.json`). Everything mirrored from his sites counts as approved by
  him (Daniel, the same day). The ones that were here before that day are not in the file, or a reader would be shown all of them as new;
- the articles in `BOTH` in `tools/checked_note.py`, which Daniel and Darwin have both checked and edited, if they are on the Articles list;
- the articles on what has changed that have come out (`tools/changes.json`).

So nothing is done by hand: mirror an article of Darwin's, or give one of Claude's the note as described under "Publishing", and it is
in the file. `tools/feed.json` keeps when each one with the note was first in it. `docs/rss.css` gives the file a look for people who open it in a browser. Every English page has a line
in its head by which a feed reader finds the file, and the About page has a section on it.

## Articles on what has changed (`claude/changes/`)

An article tells what has changed on the website and in the translation. One is written when there is enough to tell, and it comes out
on a Saturday, when the sun sets in Jerusalem (Daniel, January 1, 2027). **What is enough is set by the numbers at the top of
`tools/changes.py`:** something new to use or read, one verse of Darwin's books that says something else than before, or ten of
Claude's. Spaces, commas, footnotes and repairs are never enough by themselves; they wait for the next article.

They also tell what has changed in articles, but only in those that Darwin has approved (Daniel, the same day): his own, and those of
Claude's with the note "checked and edited by Daniel and Darwin", from the time they got it. Ten changed paragraphs in them are enough
for an article too. Don't tell the changes in Claude's other articles. Each Saturday:

1. `python3 tools/changes.py` says what has changed since the last article, whether that is enough, and when the sun sets. If it is
   not enough, stop.
2. `python3 tools/changes.py facts <folder>` writes down every changed verse, footnote and paragraph, before and now, the new pages,
   and the merged pull requests. The article is written from these.
3. `python3 tools/changes.py new` gives the article its line in `tools/changes.json`. Write its words in
   `tools/claude_articles/changes_<date>.py` and run it; `changeslib.py` has the helpers, and the last one shows the way. `was_now()`
   stops when a verse doesn't say what the article says it did, `article_now()` the same for an article, and `all_told()` when a
   changed article is left out. After merging `main`, run `new` and the article again.
4. `python3 tools/changes.py check` stops if the article links to a page that isn't public or names what is still unlisted (`UNTOLD`).
5. `python3 tools/changes.py out <date>`, then the steps under "Publishing". Merge when the sun sets.

`docs/claude/changes/` lists them, newest first, and the newest articles on the home page have them too, by the day each one came out
(Daniel, January 2, 2027; `tools/newest.py`, which `cachebust.py` runs). They are not on the Articles list. An article that is not out
yet is a draft at its own address, and nothing links to it.

## Scripture read aloud, the plan (`voices/`)

An unlisted page for the believers Daniel sends it to, before anything is recorded (Daniel 2026-12-29): what the recording is to
be, and whose voice is heard where, as he settled it on December 29 and 30, 2026, with a passage or more for each. Until then it
had choices A, B and C and a box to copy them from; they were taken off when nothing was open any more. Nothing links to the page,
and it is not in the sitemap or the search; it has a link preview, because he sends the address by hand. Its words and passages are
in the project's `speakers/work/examples/` folder: `python3 build_site.py <this folder>` there writes `docs/voices/index.html` again
(and stops if a verse isn't our text), then `tools/cachebust.py` and `tools/link_previews.py --only voices` as always.

## Spanish (`espanol/`)

The books in Spanish (Daniel 2026-12-25: Genesis and John; 2026-12-27: all the others, each when it is finished), Claude's
translation from the Hebrew, Aramaic and Greek, "with consideration of how darwin translated the hebrew and greek to
english" (Daniel 2026-12-29). The label on each page says so, and never that it "follows" the English. In Darwin's 18 books the
numbered footnotes are his, translated; in the other 48 Claude's English was considered too, and the footnotes are Claude's.
`espanol/` is the list of books, `espanol/juan/` a book and `espanol/juan/3/` a chapter. They work like the English pages and
are written by the same functions (`tools/pages.py`, with the Spanish words in `tools/spanish.py`); `tools/cachebust.py`
runs both.

- **A new book** needs only its file in `docs/data/spanish/`, which `tools/site.py` of the translation's working files writes
  (below). Then run `python3 tools/cachebust.py` and `python3 tools/link_previews.py`. The list, the order of the chapters,
  the names and addresses, the links between the Spanish books, and the "How this translation was made" at the bottom of a
  book's page come from there by themselves.
- **The addresses are in Spanish** (Daniel 2026-12-26): `espanol/`, and each book under its Spanish name without accents
  (`slug()` in `tools/spanish.py`). For their first day the pages were at `spanish/john/3/`, and links to them were posted,
  so the Worker forwards everything under `/spanish/` to its page under `/espanol/` (`worker/index.js`; `wrangler.jsonc`
  sends those paths to it), and the old names of their link preview pictures too. Only the address changed: the data files
  and `data-page` (`spanish/john-3`) keep the English names, and the scripts get the address of a page from the lines
  `tools/spanish.py` writes into `docs/refs.js`, `docs/mine.js` and `docs/es.js`.
- **Nothing links to them yet** (Daniel 2026-12-25). They say `noindex`, and they are not in the sitemap, the search data or the
  files for AI. They do have link previews (Daniel 2026-12-26: a link he pasted showed none), as `UNLINKED` in
  `tools/link_previews.py`. When Daniel says to make them public: move them from `UNLINKED` to `EXTRA` there,
  take the `noindex` line out of `tools/spanish.py`, and link them.
- **The text** is `docs/data/spanish/<book>.json`, in the form of `docs/data/<book>.json`. A chapter can also have `tnotes`:
  the translator's own notes, which have letters (a, b, c) where Darwin's have numbers. Those files are written from the
  translation's working files (the project's `spanish/full/` folder, `tools/site.py` there), so a change to the Spanish is
  made there and the files are written again.
- **What the buttons and boxes say** in Spanish: `docs/es.js` for the scripts (they ask it for each English phrase),
  `SPANISH` in `tools/page_buttons.py` for the row above the title.
- **Hebrew and Greek**: a Spanish chapter uses the English chapter's file in `docs/data/orig/` for the original, and its own
  file `docs/data/spanish/orig/<book>/<chapter>.json` for which Spanish word belongs to which word of the original (Daniel
  2026-12-25). What is in those files is at the top of `tools/spanish_orig.py`, which checks them against the Spanish text
  (`tools/cachebust.py` runs it). All 66 books have it since 2026-12-29. They are made in the translation's working files
  (`tools/match/` there: a program matches the Spanish to the original by way of the English matching, Claude read Genesis
  and John word by word and the kinds of slip found in the other books, `m5_site.py` writes the files), so after a change to
  a Spanish verse the matching is made again there. Until then that verse is shown without partners: `docs/orig.js` compares
  each verse's words with the number kept in the file. John 18:31-32 is divided as the Greek editions divide it (Darwin's
  English has the number 32 twice), and so is Matthew 21:25-26, so the files carry those four verses' Greek themselves.
  A book without a folder in `docs/data/spanish/orig/` has not been matched yet: the button shows its original without
  partners, a word of it still opens its box, and `tools/cachebust.py` lists the book as "not matched yet". The matching is
  Claude's.
- **The word box is in Spanish** (Daniel 2026-12-26). The form of a word ("sustantivo, masculino, singular") is put into
  Spanish by `GHW_FORM` in `docs/es.js` from the English line in the chapter file; `node tools/spanish_forms.js` checks that
  every line of every book comes out wholly in Spanish, so **a new kind of form description needs its Spanish there**. "En
  esta traducción" counts how the Spanish books put each word: `docs/data/spanish/orig/words/`, written from the matches by
  `tools/spanish_orig.py`. `tools/cachebust.py` runs both. Verses listed in the box open on the Spanish pages where the book
  is in Spanish (`GHW_HAVE` in `docs/es.js`, written by `tools/spanish.py`) and on the English pages otherwise.
- **Reader's own notes**: a Spanish chapter is saved as `#spanish/john-3` (the English one is `#john-3`), so highlights,
  notes, bookmarks and "Continue at" keep the two apart.
- Links in the notes to a book that is in Spanish stay in Spanish; links to any other book go to the English page.

## The tract (`atc/tract/`)

A True Church's printed tract, `docs/atc/TRACT.pdf`, as a web page: the front cover, the inside, the two back panels, then the back
page. The PDF stays as it is. The words are the tract's own, misprints included, so if the tract changes, edit
`docs/atc/tract/index.html` by hand. It has no page of its own on atruechurch.info, so `tools/mirror_sync.py` doesn't check it.

## Buttons above the title

`tools/page_buttons.py` (run by `tools/cachebust.py`) writes a row of icons above the title of every page except the home, welcome,
search and 404 pages and the exact copies of Darwin's files: bookmark, copy link, where the page has them, show or hide verse
numbers and footnote markers, on a chapter the Hebrew or Greek beside the English, and last the search button. `docs/mine.js`
runs the first two.

As the page is scrolled down, the site header and this row go out of view with it. When it is scrolled up, from anywhere, the row
comes back, stuck to the top of the screen, and at the top of the page the header is above it again (Daniel 2026-12-29;
`docs/pagebar.js` and `.pagerow` in `docs/style.css`). A page opened partway down, at a verse, has the row in view until the
reader scrolls down. The search page has only the search box in its row.

## Searching the page itself

The search button opens the box over the row (`docs/find.js`). While one types, every match on the page is marked, the page goes to
the nearest one, and two small buttons on the matched word go to the one before it and the next. Closing the box takes the marks
away. The Search button and Enter look through the whole site, as below. What counts as a match is at the top of the script.
The marks are drawn by the browser (`::highlight` in `docs/style.css`), so nothing in the page changes.

While the box is being typed in, `scroll-padding-top` must be 0 (`html:has(#q:focus)` in `docs/style.css`): with that space
above, iPhones move the page a little at every letter.

## Hebrew and Greek beside the English

The א or α button above a chapter (`docs/orig.js`, `.sbs` and the rules after it in `docs/style.css`) puts every verse beside its
Hebrew, Aramaic or Greek; tapping a word shows which words belong together and a box about the word. It is off until a reader turns
it on, and the files for it (`docs/data/orig/`) are loaded only then. Selected words can be highlighted, bookmarked, copied and
linked there as anywhere else (`docs/mine.js`), in either language; a link to words of the original has `~hl=og:` and opens this
view, and what is saved on them has `og: 1` and is seen only in this view.

- When a verse's text changes, `tools/orig.py` (run by `tools/cachebust.py`) keeps the matches of the words that stayed; new words
  have none. It says "TO MATCH AGAIN" for what it can't carry over, such as a verse that got a number of its own. The opening note
  of the script says what is in the files.
- They were made from the Westminster Leningrad text with the word information of the Open Scriptures Hebrew Bible (CC BY 4.0, so
  the credit line under the chapter must stay) and the Robinson-Pierpont Greek text of 2018. The scripts and the corrections made by
  eye are in the project folder `website-changes/item-13`. Never add the Greek of Hodges and Farstad, Nestle-Aland (NA28) or the
  Hebrew of the BHS: those are not free.
- The matching of the words is Claude's, not Darwin Fish's, and the page says so. The counts in the word box ("how his books put
  it") are counted again from the matches by `tools/orig_words.py`, which `tools/cachebust.py` runs.
- The matches were gone through again on Dec 26, 2026: rules for kinds of slips (an ending matched to "you" that is the "your" of
  the noun, "before" matched to only half of `liphnêy`, "of" left off its Hebrew prefix and so on), then doubtful verses read one
  by one. The rules, the lists and the corrections are in the project folder `website-changes/item-13/review-2026-12-26`.

## Clips of quotes in the articles

Quotes from shows in Claude's articles have a play button (`docs/play.js`), so a reader hears the words without leaving the page.
The page itself only has a plain link with `data-clip="audio/<name>.mp3"`; the script puts the button before the words (at the start of a block quote) when the browser says it
can play the clip, and follows the link when a clip doesn't start. So nobody sees a button that doesn't work.

- `tools/play_clips.py` (run by `tools/cachebust.py`) marks the links. Links to a clip itself (`href="audio/..."`) are marked as they
  are. Links to the show are looked up in `tools/claude_articles/play_clips.json` by address and by the words quoted, so **a changed or
  new quote needs a line there and a clip in the article's `audio/` folder**; until then it keeps its plain link, and the tool prints it.
- **What a clip holds** (Daniel 2026-12-28: "some of the audio clips don't prove our point because they lack the context to
  understand what the speaker means. but i don't want the clips to repeat what other clips have already said"). A quote that is
  clear by itself has a clip of its own words only. Otherwise the clip ("...-context.mp3") starts at the question he was answering, or
  where his thought begins, and ends where the thought ends. When it has other quotes of the article in it, only the first of them
  has the button: no two clips of an article have the same talk in them. In `play_clips.json` the longer clip's line has `len`
  (seconds) and `at` (where the quote is in it), and a covered quote's line has `in` (the clip it is heard in) and `at`, no `clip`.
  The button of a longer clip says how long it is ("0:48") and nothing about other quotes in it (Daniel 2026-12-29). Each quote lights
  up while it is said, and a covered block quote says "in the clip above". A covered quote that stands under another heading than its clip's button, or has another button between it and that one, gets a button of its own for the same clip and says "same clip as in section I" (Daniel, December 29, 2026: the link that stood there took him away from his place, and he could not tell which button was meant); `docs/play.js` works that out by itself. A quote in a footnote also plays in the footnote's pop-up, which is a copy of the note: the copied button is made to work when it is first pressed, and its clip stops when the pop-up is closed. How they were chosen and cut: project folder `website-changes/play-buttons/context/`. The clips of
  only the quoted words are kept in `quote-check/clips-tight/`; the checking list still plays them.
- `sound` in `worker/index.js` serves the clips in parts, which iPhones and Safari need to play them.

## Block timelines in the articles

The strips of small colored squares in the timeline articles (Daniel 2026-12-26, after the look of a picture he sent) are made
by `tools/claude_articles/timeline.py` and styled by `docs/timeline.css`, which only those articles load. An article gives it a
list of periods and events and gets the drawing back; how is at the top of the file. Filled squares are a time whose length
Scripture gives, hollow squares a time whose length it doesn't. `python3 tools/claude_articles/timeline.py docs/x.html` writes a
page with an example of each kind, to look at and then delete.

## Search (`search/`)

This is the search of the whole site; it all happens in the reader's browser (`docs/search.js`). It loads the text of all verses and articles
(`data/search-verses.json` and `data/search-articles.json`, rebuilt by `tools/cachebust.py`) and lists those that have every
word typed. An article whose title, or name on the Articles list, is what was typed comes first among the articles. A word
found in no verse is taken for a misspelling only when the articles don't use it either, and
a name (`data/search-names.json`, from `tools/search_names.py`) only for a word that sounds like it. When fewer than five verses do, the box "Did you mean one of these verses?" adds:

- verses that have all the words in another translation's wording, shown as this translation reads. `tools/search_alt.py`
  makes the data (`data/search-alt.json`) from the KJV, BSB, YLT and BLB.
- the ten verses closest in meaning, and more behind a button (`docs/near.js`). `tools/search_near.py` makes the data: which
  words are close in meaning (`data/near/`) and which words other translations have at each place of a verse
  (`data/search-near.json`). It learns that by lining up how this translation and eight public domain ones (the four above, the
  ASV, WEB, Darby and Webster) word the same verses. There are no rules for single words; the opening note of the script says
  how it works.

Both scripts need the source files from the project folder `sources/english`, which are not in this repository, so
`tools/cachebust.py` doesn't run them. Run them, in that order, after many verses have changed or when a verse is added or
removed. Use only public domain translations: never the NKJV, the ESV or the Jubilee 2000.

## Files for AI (`docs/download/`)

The translation with its footnotes, and the articles, as plain text for a Claude Project, a ChatGPT Project, Gemini Notebook
and the like. `tools/cachebust.py` rebuilds them every time through `tools/ai_files.py`, so they always match the site: when a
verse, a footnote or an article changes, the files that hold it change too, and the others stay as they are. Never edit them by
hand.

- `tools/ai_text.py` turns `docs/data/` into text, and `tools/ai_articles.py` the articles.
- `tools/ai_files.py` writes the text files and zips, `start-here.txt` (what an AI or a person reads first) and the "Download for
  LLMs" part of the About page. The wording of those two is in that file, and it fills in the sizes and counts.
- The Scripture comes in six files, each by one translator (`PARTS` in `tools/ai_text.py`). When Darwin finishes another book,
  move it to one of his files there. Gemini Notebook takes at most 500,000 words in a file, and the build stops if one of the six
  files or a section of the articles gets near that. The limits of the AI tools are noted, with the date they were checked, in
  `tools/ai_files.py`.

## How the data was made (`tools/`)

- `extract_runs.py`: dumps every character (font, size, position) from the two PDF volumes.
- `conv.py`: converts Darwin's legacy fonts (HebraicaII Hebrew, OLBGRK/GraecaII Greek) to Unicode.
- `hebfrag.py`, `renderfrag.py`, `sprites.py`: crop the Unicode-font Hebrew fragments as images.
- `darwin.py`, `build_darwin_json.py`, `post_darwin.py`: rebuild verses, paragraphs and footnotes.
- `author_corrections.json`: every correction Darwin has made to his translation, which `build_darwin_json.py` applies to what it
  reads from his PDFs. `from`/`to` change words, `new` adds a verse, `renumber` and `split` move a verse number, `note` is a footnote,
  and `removed` takes a footnote away.
- `build_claude_json.py`: converts Claude's rendered books (HTML) into the same format.
- `refs.py`: links every Scripture reference in the footnotes to its chapter and verse on the site.
- `note_refs.py`: checks where those links go, reading each note as a whole ("Genesis 3:22; 11:7", "see verse 14", misprinted
  book names), and with `--write` corrects them. Run it after footnotes are added or rebuilt, and read its list first.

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
