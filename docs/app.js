{
const app = document.getElementById('app');
let BOOKS = [], BY = {};
const cache = {};
const roman = n => { n = +n; let r = ''; for (const [v, t] of [[1000,'m'],[900,'cm'],[500,'d'],[400,'cd'],[100,'c'],[90,'xc'],[50,'l'],[40,'xl'],[10,'x'],[9,'ix'],[5,'v'],[4,'iv'],[1,'i']]) while (n >= v) { r += t; n -= v; } return r; };
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ABBR = {gen:'genesis',ge:'genesis',gn:'genesis',ex:'exodus',exo:'exodus',exod:'exodus',lev:'leviticus',le:'leviticus',lv:'leviticus',num:'numbers',nu:'numbers',nm:'numbers',deut:'deuteronomy',dt:'deuteronomy',de:'deuteronomy',deu:'deuteronomy',josh:'joshua',jos:'joshua',judg:'judges',jdg:'judges',jg:'judges',ru:'ruth',rut:'ruth',
 '1sam':'1-samuel','1sa':'1-samuel','2sam':'2-samuel','2sa':'2-samuel','1kgs':'1-kings','1ki':'1-kings','1kin':'1-kings','2kgs':'2-kings','2ki':'2-kings','2kin':'2-kings','1chr':'1-chronicles','1ch':'1-chronicles','2chr':'2-chronicles','2ch':'2-chronicles',ezr:'ezra',neh:'nehemiah',ne:'nehemiah',esth:'esther',est:'esther',jb:'job',
 ps:'psalms',psa:'psalms',psalm:'psalms',pss:'psalms',prov:'proverbs',pr:'proverbs',pro:'proverbs',eccl:'ecclesiastes',ecc:'ecclesiastes',ec:'ecclesiastes',qoh:'ecclesiastes',song:'song-of-songs',sos:'song-of-songs',ss:'song-of-songs',songofsolomon:'song-of-songs',canticles:'song-of-songs',
 isa:'isaiah',is:'isaiah',jer:'jeremiah',je:'jeremiah',lam:'lamentations',la:'lamentations',ezek:'ezekiel',eze:'ezekiel',ezk:'ezekiel',dan:'daniel',da:'daniel',dn:'daniel',hos:'hosea',ho:'hosea',joe:'joel',jl:'joel',am:'amos',amo:'amos',obad:'obadiah',ob:'obadiah',oba:'obadiah',jon:'jonah',jnh:'jonah',mic:'micah',mi:'micah',nah:'nahum',na:'nahum',hab:'habakkuk',zeph:'zephaniah',zep:'zephaniah',hag:'haggai',zech:'zechariah',zec:'zechariah',mal:'malachi',
 matt:'matthew',mt:'matthew',mat:'matthew',mk:'mark',mar:'mark',mrk:'mark',lk:'luke',luk:'luke',jn:'john',joh:'john',jhn:'john',ac:'acts',act:'acts',rom:'romans',ro:'romans',rm:'romans',
 '1cor':'1-corinthians','1co':'1-corinthians','2cor':'2-corinthians','2co':'2-corinthians',gal:'galatians',ga:'galatians',eph:'ephesians',phil:'philippians',php:'philippians',col:'colossians','1thess':'1-thessalonians','1th':'1-thessalonians','2thess':'2-thessalonians','2th':'2-thessalonians','1tim':'1-timothy','1ti':'1-timothy','2tim':'2-timothy','2ti':'2-timothy',tit:'titus',philem:'philemon',phm:'philemon',heb:'hebrews',jas:'james',jam:'james',
 '1pet':'1-peter','1pe':'1-peter','2pet':'2-peter','2pe':'2-peter','1jn':'1-john','1jo':'1-john','1john':'1-john','2jn':'2-john','2jo':'2-john','2john':'2-john','3jn':'3-john','3jo':'3-john','3john':'3-john',jud:'jude',jude:'jude',rev:'revelation',re:'revelation',revelations:'revelation'};

function parseRoute(h) {
  h = (h || '').replace(/^#/, '');
  if (!h || h === 'home') return {view: 'home'};
  if (h === 'books' || h === 'about' || h === 'welcome') return {view: h};
  if (h.startsWith('search=')) { let q = h.slice(7); try { q = decodeURIComponent(q); } catch (e) {} return {view: 'search', q}; }
  let best = null;
  for (const b of BOOKS) if ((h === b.s || h.startsWith(b.s + '-')) && (!best || b.s.length > best.s.length)) best = b;
  if (!best) return {view: 'home'};
  const rest = h.slice(best.s.length + 1).split('-').filter(Boolean).map(Number);
  return {view: rest.length ? 'chapter' : 'book', b: best, c: rest[0], v: rest[1]};
}
function parseRef(q) {
  q = q.trim().toLowerCase().replace(/\s+/g, ' ');
  // loose forms too (Daniel 2026-12-20): "john 3 16", "jn3.16", "john 3v16", "john 3:16-18" (goes to the first verse)
  const m = q.match(/^([1-3]?\s?[a-z][a-z .]*?)\.?\s*(\d+)?(?:(?:\s*[:.v]\s*|\s+)(\d+))?(?:\s*[-–]\s*\d+)?\s*$/);
  if (!m) return null;
  const key = m[1].replace(/[ .]/g, '');
  let b = BOOKS.find(x => x.s.replace(/-/g, '') === key || x.n.toLowerCase().replace(/ /g, '') === key);
  if (!b && ABBR[key]) b = BY[ABBR[key]];
  if (!b) b = BOOKS.find(x => x.s.replace(/-/g, '').startsWith(key) && key.length >= 3);
  if (!b) return null;
  let c = m[2] ? +m[2] : null, v = m[3] ? +m[3] : null;
  if (c && !v && b.c === 1) { v = c; c = 1; }
  return '#' + b.s + (c ? '-' + c : '') + (v ? '-' + v : '');
}
async function load(slug) {
  if (!cache[slug]) cache[slug] = fetch('data/' + slug + '.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
  return cache[slug];
}
// Book list subtitles for books without one (Daniel 2026-12-19): shown only in the book list, never on Darwin's pages
const LIST_SUB = {"Judges": "Those Who Judged", "Ruth": "In the Days the Judges Judged", "1 Samuel": "Kingdoms, First", "2 Samuel": "Kingdoms, Second", "1 Kings": "Kingdoms, Third", "2 Kings": "Kingdoms, Fourth", "Ezra": "In Year One of Cyrus", "Nehemiah": "Words of Nehemiah", "Esther": "In the Days of Ahasuerus", "Job": "A Man Was in the Land of Uz", "Psalms": "Praises", "Proverbs": "Proverbs of Solomon", "Ecclesiastes": "Words of the Preacher", "Song of Songs": "Which Is Solomon's", "Isaiah": "The Vision of Isaiah", "Jeremiah": "Words of Jeremiah", "Lamentations": "How", "Ezekiel": "Visions of Gods", "Daniel": "In Babylon", "Hosea": "Take a Wife of Harlotry", "Joel": "Hear This, You Elders", "Amos": "Among the Herdsmen of Tekoa", "Obadiah": "The Vision of Obadiah", "Jonah": "Arise, Go to Nineveh", "Micah": "Hear, All You Peoples", "Nahum": "The Burden of Nineveh", "Habakkuk": "The Burden Habakkuk Saw", "Zephaniah": "The Day of Yehvah Is Near", "Haggai": "Build the House", "Zechariah": "Return to Me", "Malachi": "My Messenger", "Romans": "To Romans", "1 Corinthians": "To Corinthians, First", "2 Corinthians": "To Corinthians, Second", "Galatians": "To Galatians", "Ephesians": "To Ephesians", "Philippians": "To Philippians", "Colossians": "To Colossians", "1 Thessalonians": "To Thessalonians, First", "2 Thessalonians": "To Thessalonians, Second", "1 Timothy": "To Timothy, First", "2 Timothy": "To Timothy, Second", "Titus": "To Titus", "Philemon": "To Philemon", "Hebrews": "To Hebrews", "James": "Letter of James", "1 Peter": "Letter of Peter, First", "2 Peter": "Letter of Peter, Second", "1 John": "Letter of John, First", "2 John": "Letter of John, Second", "3 John": "Letter of John, Third", "Jude": "Letter of Jude", "Revelation": "Revelation of Joshua Christ"};
function bookCard(b) {
  const sub = (b.sub || '').replace(/\d+$/, '') || LIST_SUB[b.n] || '';
  return `<a class="bk ${b.d ? 'd' : 'c'}" href="#${b.s}"><span class="n">${esc(b.n)}</span><em>${esc(sub)}</em><i></i><small>${b.d ? '' : 'Claude · '}${b.c} ch.</small></a>`;
}
function booksGrid() {
  const ot = BOOKS.filter(b => b.t === 'ot'), nt = BOOKS.filter(b => b.t === 'nt');
  return `<h2 class="t" id="ot">Old Testament</h2><div class="blist">${ot.map(bookCard).join('')}</div>
  <h2 class="t" id="nt">New Testament</h2><div class="blist">${nt.map(bookCard).join('')}</div>`;
}
function books() {
  document.title = "Books · God's Holy Word";
  app.innerHTML = `<div class="read books"><h1 class="book">Books</h1><p class="legend"><span><b>Upright names</b>: Darwin Fish's translation</span><span><b><i>Italic names</i></b>: Claude's rendering in his style</span></p></div>${booksGrid()}`;
}
// Invite link for the God's Holy Word Discord bot. Permissions 274877991936 =
// View Channels, Send Messages, Send Messages in Threads, Embed Links, Read Message History.
const DISCORD_APP = '1582534907207483525';
const DISCORD_INVITE = `https://discord.com/oauth2/authorize?client_id=${DISCORD_APP}&permissions=274877991936&integration_type=0&scope=bot+applications.commands`;
// Invite to our own Discord server (people), as opposed to DISCORD_INVITE (adds the bot to someone's server).
const DISCORD_SERVER = 'https://discord.gg/beUt2e5VGY';
const DISCORD_ICON = '<svg class="dc" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.32 4.37a19.8 19.8 0 0 0-4.89-1.52.07.07 0 0 0-.08.04c-.21.38-.44.86-.61 1.25a18.27 18.27 0 0 0-5.49 0 12.6 12.6 0 0 0-.62-1.25.08.08 0 0 0-.08-.04 19.74 19.74 0 0 0-4.89 1.52.07.07 0 0 0-.03.03C.53 9.05-.32 13.58.1 18.06a.08.08 0 0 0 .03.06 19.9 19.9 0 0 0 5.99 3.03.08.08 0 0 0 .08-.03c.46-.63.87-1.29 1.23-1.99a.08.08 0 0 0-.04-.1 13.1 13.1 0 0 1-1.87-.9.08.08 0 0 1-.01-.13l.37-.29a.07.07 0 0 1 .08-.01c3.93 1.79 8.18 1.79 12.06 0a.07.07 0 0 1 .08.01l.37.29a.08.08 0 0 1-.01.13c-.6.35-1.22.65-1.87.9a.08.08 0 0 0-.04.1c.36.7.77 1.36 1.22 1.99a.08.08 0 0 0 .08.03 19.84 19.84 0 0 0 6-3.03.08.08 0 0 0 .03-.06c.5-5.18-.84-9.67-3.55-13.66a.06.06 0 0 0-.03-.03ZM8.02 15.33c-1.18 0-2.16-1.09-2.16-2.42 0-1.33.96-2.42 2.16-2.42 1.21 0 2.18 1.1 2.16 2.42 0 1.33-.96 2.42-2.16 2.42Zm7.97 0c-1.18 0-2.15-1.09-2.15-2.42 0-1.33.95-2.42 2.15-2.42 1.21 0 2.18 1.1 2.16 2.42 0 1.33-.95 2.42-2.16 2.42Z"/></svg>';
function discordBox() {
  return `<div class="discord"><p>The God's Holy Word bot answers any Scripture reference typed in your server, like Joshua 24:19, with the verse from this translation. It also has /verse, /search, /study (a passage with its footnotes), /random, and /setdailyverse, which posts the reading in a channel at each sunrise and sunset in Jerusalem, from Genesis to Revelation.</p><p class="dcrow"><a class="btn dcbtn" href="${DISCORD_INVITE}" target="_blank" rel="noopener">${DISCORD_ICON}<span class="lg">Add this translation to your Discord server</span><span class="sm">Add to your Discord server</span></a></p><p>You can also talk with us in our own Discord server, A True Church.</p><p class="dcrow"><a class="btn dcbtn" href="${DISCORD_SERVER}" target="_blank" rel="noopener">${DISCORD_ICON}<span>Join our Discord server</span></a></p></div>`;
}
// Welcome page and home page (Daniel 2026-12-22). The welcome page explains the site; the home page, where the site's
// name in the header goes, is for getting to work: search, continue reading, articles, My Notes, the books.
// The bare address shows the welcome page the first time it is opened on a device and the home page after that. Which of
// the two it showed is kept with that entry in the browser's history, so Back and refresh show the same page again, while
// the address itself stays bare for bookmarks and home screen icons. #welcome and #home always open their own page.
function bareView() {
  if (history.state && history.state.view) return history.state.view;
  if (location.hash) return 'welcome'; // "#~hl=...": a link to words of the introduction, from when the home page had it
  try { return localStorage.getItem('ghw-welcome') ? 'home' : 'welcome'; } catch (e) { return 'welcome'; }
}
function welcome() {
  document.title = "God's Holy Word";
  try { localStorage.setItem('ghw-welcome', '1'); } catch (e) {}
  app.innerHTML = `<div class="read welcome" id="welcome">
  <img class="photo" src="img/titus.jpg" width="1920" height="720" alt="Relief on the Arch of Titus in Rome: men carry the lampstand, the table and the trumpets from the temple in Jerusalem">
  <h1 class="book">God's Holy Word</h1>
  <p class="sub">A translation with footnotes<br>by Darwin Fish</p>
  <p>Darwin Fish translated Genesis through 2 Kings from the Hebrew and Matthew through Romans from the Greek Majority Text, with footnotes on the original words, names and passages. His translation is given here in full, with every footnote.</p>
  <p>The remaining books are Claude's renderings, made from the Hebrew and Greek to follow Darwin's conventions as closely as possible. They are marked on every page and are not Darwin Fish's translation.</p>
  <p>Tap any small raised numeral to read its footnote. The magnifying glass finds a verse, a word or an article. The menu has the list of books, Darwin's articles and Claude's.</p>
  <p class="btns"><a class="btn" href="#genesis-1">Begin at Genesis 1</a><a class="btn" href="#matthew-1">Begin at Matthew 1</a><a class="btn wide" href="#books">See all the books</a></p></div>`;
}
// The last chapter opened on this device (saved by chapter())
function lastRead() {
  let h = ''; try { h = localStorage.getItem('ghw-last'); } catch (e) {}
  const {b, c} = parseRoute(h);
  return c >= 1 && c <= b.c ? {h: `#${b.s}-${c}`, n: b.n + (b.c > 1 ? ' ' + c : '')} : null;
}
function home() {
  document.title = "God's Holy Word";
  const last = lastRead();
  app.innerHTML = `<section class="home" id="home"><h1 class="vh">God's Holy Word</h1>
  <form class="find" role="search"><input type="search" placeholder="Search, or Joshua 24:19" aria-label="Search Scripture and articles" autocomplete="off" enterkeyhint="search"><button class="btn">Search</button></form>
  <p class="btns">${last ? `<a class="btn wide" href="${last.h}">Continue at ${esc(last.n)}</a>` : '<a class="btn wide" href="#genesis-1">Begin at Genesis 1</a>'}<a class="btn" href="atc/articles/">Articles</a><button type="button" class="btn mine-link">My Notes</button></p></section>${booksGrid()}`;
  app.querySelector('.find').addEventListener('submit', e => { e.preventDefault(); submitQuery(e.target.querySelector('input').value); });
}
function about() {
  document.title = "About · God's Holy Word";
  app.innerHTML = `<div class="read about"><h1 class="book">About this site</h1>
  <p>The <a href="#welcome">welcome page</a> explains this site in a few lines.</p>
  <p><b>God's Holy Word, A Translation with Footnotes</b>, by Darwin Fish (Copyright © 2024 by Darwin Fish). <a href="download/GodsHolyWord1.pdf">Volume 1</a> contains Genesis through 2 Kings; <a href="download/GodsHolyWord2.pdf">Volume 2</a> contains Matthew through Romans. This site follows the October 28, 2026 editions of both volumes. "This book or parts thereof may be reproduced in any form so long as it is faithful to the text, and author and his contact information are included." Contact: Darwin Fish, P. O. Box 130, Moodys, OK 74444, USA · 1-800-HOW-TRUE · <a href="https://www.atruechurch.info">www.atruechurch.info</a> · <a href="https://www.800howtrue.com">www.800howtrue.com</a></p>
  <h2 class="t">Preface</h2>
  <p>The following is a translation combination of the Biblia Hebraica Stuttgartensia (BHS), Leningrad (WTT), and Ginsburg edition of the Bomberg/Ben Chayyim Masoretic Hebrew text with consideration of the Greek Septuagint (LXX) of the Old Testament in the footnotes (e.g. <a href="#genesis-11-12">Genesis 11:12</a>). Books translated are Genesis, Exodus, Leviticus, Numbers, Deuteronomy, Joshua, Judges, Ruth, 1 and 2 Samuel and 1 and 2 Kings. In Volume 2 in the New Testament, Matthew, Mark, Luke, John, Acts, and Romans are translated from <i>The Greek New Testament According to The Majority Text</i>, by Hodges and Farstad (2nd Edition) and the Robinson-Pierpont Majority Text (1995) with footnotes of other readings. Although not in these editions, <a href="#luke-17-36">Luke 17:36</a> (Scrivener, TR) is included.</p>
  <h2 class="t">Claude's renderings</h2>
  <p>The books Darwin has not yet translated (1 Chronicles through Malachi, and 1 Corinthians through Revelation) are Claude's renderings, written to follow the conventions of his translation as closely as possible: the Hebrew and Greek word order, "Gods" for אֱלֹהִים, "Yehvah," "Joshua," lowercase pronouns for God, and footnotes on the original words in his manner. Each book opens with a note on how it was made. They are not Darwin Fish's translation and should not be quoted as his work.</p>
  <p>Hebrew words in Darwin's footnotes are typed text, read from the letter shapes in the printed volumes and checked against the Masoretic Hebrew text, so they can be copied and searched. They keep all their vowel points; accent marks and other marks are left out, as Darwin asked.</p>
  <h2 class="t">Translation notes</h2>
  <dl><dt>AF</dt><dd>years After the Flood</dd><dt>A&amp;G</dt><dd><i>A Greek-English Lexicon of the New Testament</i>, Arndt &amp; Gingrich</dd><dt>BCL</dt><dd>years Before Christ, that is, Lunar years. The dates given are mathematically figured. Because there are no specifics in the text regarding what time of year is indicated, these numbers may not be accurate. Also, Scriptural years are lunar years which are 5 days shorter (6 on leap years) than the 365 days of the solar calendar.</dd><dt>BDB</dt><dd><i>Brown, Driver, and Briggs Hebrew-English Lexicon of the Old Testament</i></dd><dt>BSB</dt><dd>Berean Study Bible</dd><dt>BLB</dt><dd>Berean Literal Bible</dd><dt>CT</dt><dd>Critical Text</dd><dt>DRB</dt><dd>Douay-Rheims Bible</dd><dt>ESV</dt><dd>English Standard Version</dd><dt>HCSB</dt><dd>Holman Christian Standard Bible</dd><dt>JB2000</dt><dd>Jubilee Bible 2000</dd><dt>Louw-Nida</dt><dd><i>Greek-English Lexicon of the New Testament Based on Semantic Domains</i>, Nida &amp; Louw</dd><dt>LXX</dt><dd>Septuagint, Greek translation of the Old Testament</dd><dt>MT</dt><dd>Majority Text</dd><dt>SC</dt><dd>Since Creation</dd><dt>TR or RT</dt><dd>Textus Receptus or Received Text</dd><dt>YLT</dt><dd>Young's Literal Translation</dd><dt>H</dt><dd>Hebrew. Sometimes the chapter and verses are not the same in the Hebrew text as they are in the English text. Thus, H is used to indicate the coinciding Hebrew verse.</dd><dt>TT</dt><dd>This translation</dd></dl>
  <p>Most names are spelled as they have been handed down through the English Bibles. The first time a name appears, a footnote is given with the original language, a phonetic transliteration, and often where that name can be found elsewhere.</p>
  <p>The name of the Savior, Joshua, is used rather than "Jesus," since this is, or should be, His name in English; since the "Joshua" of the OT is the same exact name. For details, see footnote on <a href="#matthew-1-1">Matthew 1:1</a>. Likewise, the betrayer of Christ, "Judas," is "Judah." For details, see footnote for <a href="#matthew-1-2">Matthew 1:2</a>.</p>
  <p>The tetragrammaton, God's personal name, <span class="he" lang="he" dir="rtl">יְהוָה</span> Yehvah (according to modern Hebrew pronunciation), or as some assert, Yahweh (what is supposed to be ancient pronunciation), or Jehovah (as the KJV translates in a few passages), is transliterated "Yehvah." See footnote for <a href="#genesis-2-4">Genesis 2:4</a>.</p>
  <p>The New Testament translates <span class="he" lang="he" dir="rtl">יְהוָה</span> Yehvah as "the Lord," <span class="gr" lang="grc">ὁ κύριος</span> (ha kurios). For example, compare <a href="#psalms-110-1">Psalm 110:1</a>, which has Yehvah (<span class="he" lang="he" dir="rtl">יְהוָה</span>) and "my Lord" (<span class="he" lang="he" dir="rtl">אֲדֹנִי</span>, adoniy), with <a href="#matthew-22-44">Matthew 22:44</a>; <a href="#mark-12-36">Mark 12:36</a>; <a href="#luke-20-42">Luke 20:42</a>; &amp; <a href="#acts-2-34">Acts 2:34</a>. Some modern translations use all capitals "LORD" to distinguish Yehvah (<span class="he" lang="he" dir="rtl">יְהוָה</span>) from the Hebrew word "Lord" (<span class="he" lang="he" dir="rtl">אָדוֹן</span>, adon) as is found, for example, in <a href="#joshua-3-11">Joshua 3:11, 13</a> &amp; <a href="#psalms-114-7">Psalm 114:7</a>. See also, for example, <a href="#psalms-97-5">Psalm 97:5</a> where both <span class="he" lang="he" dir="rtl">יְהוָה</span> (yehvah) and <span class="he" lang="he" dir="rtl">אָדוֹן</span> (adon) are used.</p>
  <p>The plural noun <span class="he" lang="he" dir="rtl">אֱלֹהִים</span> ('elohiym), although most often used in a singular context (e.g. singular verb, singular pronoun), is translated "Gods" (e.g. <a href="#genesis-1-1">Genesis 1:1</a>) to distinguish it from the singular nouns <span class="he" lang="he" dir="rtl">אֱלוֹהַּ</span> ('eloah) "God" (e.g. <a href="#deuteronomy-32-15">Deuteronomy 32:15, 17</a>) and <span class="he" lang="he" dir="rtl">אֵל</span> ('êl) "God" (e.g. <a href="#genesis-14-18">Genesis 14:18-20</a>). See also in the appendix "<a href="atc/heisholygods/">He is Holy Gods</a>" for the Bible's teaching of monopolytheism (Gods in one God).</p>
  <p>Pronouns referring to God are <i>not</i> capitalized in an effort to bring across how it is in the original language, since in neither Hebrew, Aramaic, nor Greek is there any such distinction.</p>
  <p>In the footnotes, sometimes italics are used to indicate how a word is used, but to distinguish it from the translation of that particular word. For example, in the footnote for <a href="#genesis-6-9">Genesis 6:9</a> a list of Scriptures are given for the passages in which the Hebrew word "perfect" [<span class="he" lang="he" dir="rtl">תָּמִים</span> (tâmiym)] is used. It gives "Leviticus 3:9 (whole <i>fat tail</i>)." The word "whole" is the translation of the Hebrew word <span class="he" lang="he" dir="rtl">תָּמִים</span> (tâmiym), and the "<i>fat tail</i>" describes to which the "whole" is referring.</p>
  <p>Original language words are not always translated with the identical (same) English word. Context often weighs heavily on a proper translation for any particular word.</p>
  <h2 class="t">Appendix</h2>
  <p>Volume 1 closes with the appendix "He is Holy Gods." Darwin Fish publishes it on his site; read the <a href="atc/heisholygods/">mirrored copy here</a> or the original at <a href="https://www.atruechurch.info/heisholygods.html">atruechurch.info/heisholygods.html</a>.</p>
  <p>The <a href="atc/articles/">articles from atruechurch.info</a> are mirrored on this site, and footnotes that name an article link to the mirrored copy. The list also has articles written by Claude, marked "(by Claude)".</p>
  <h2 class="t">Discord bot</h2>
  ${discordBox()}
  <h2 class="t">Download for AI</h2>
  <p>The translation with every footnote, and the articles, are offered as plain text files, ready to load into an AI (for example as a source in a Claude Project, ChatGPT or NotebookLM) or any other software. The files are too long to paste into a single chat, so upload them as files. There are files with Darwin Fish's work only, and files that also hold Claude's renderings and article. Each file says at the top who wrote what, and every book, chapter, footnote list and article names its author.</p>
  <p><b><a href="download/start-here.txt">start-here.txt</a></b> is a short file to paste into any AI. It tells the AI what is here, has it ask you whether you want the Scripture, the articles or both, and Darwin Fish's work only or Claude's too, and explains how to load them.</p>
  <p><b>The Scripture.</b> Each verse is on its own line with its full reference, the footnotes follow each chapter, and the Hebrew and Greek are real text. Each file opens with Darwin's preface and translation notes.</p>
  <ul class="dl"><li>Darwin Fish's translation only (18 books): <a href="download/gods-holy-word-darwin.txt" download>text file</a> (4 MB) · <a href="download/gods-holy-word-darwin.zip">zip</a> (1.4 MB) · <a href="download/gods-holy-word-darwin-by-book.zip">one file per book</a> (1.4 MB)</li><li>All 66 books, with Claude's renderings: <a href="download/gods-holy-word.txt" download>text file</a> (9 MB) · <a href="download/gods-holy-word.zip">zip</a> (3 MB) · <a href="download/gods-holy-word-by-book.zip">one file per book</a> (3 MB)</li></ul>
  <p><b>The articles.</b> Every article on the <a href="atc/articles/">Articles list</a>, grouped as on the list, each with its footnotes and web address.</p>
  <ul class="dl"><li>Darwin Fish's 227 articles only: <a href="download/gods-holy-word-articles-darwin.txt" download>text file</a> (5 MB) · <a href="download/gods-holy-word-articles-darwin.zip">zip</a> (1.7 MB) · <a href="download/gods-holy-word-articles-darwin-by-section.zip">one file per section</a> (1.7 MB)</li><li>All the articles, with Claude's: <a href="download/gods-holy-word-articles.txt" download>text file</a> (6 MB) · <a href="download/gods-holy-word-articles.zip">zip</a> (1.8 MB) · <a href="download/gods-holy-word-articles-by-section.zip">one file per section</a> (1.8 MB)</li></ul>
</div>`;
}
function chapterGrid(b) {
  // Chapter list (Daniel 2026-12-19, sample d1 + e1): number, the chapter's first words, verse count; filled in by chapterWords()
  return `<nav class="chs chrows" aria-label="Chapters">${Array.from({length: b.c}, (_, i) => `<a href="#${b.s}-${i + 1}"><span>${i + 1}</span><em id="chw-${i + 1}"></em><small id="chv-${i + 1}"></small></a>`).join('')}</nav>`;
}
function paraHtml(p) { return p.l ? p.l.join(' ') : (p.h || ''); }
function firstWords(ch, n) {
  const t = document.createElement('div');
  t.innerHTML = (ch.paras || []).filter(p => !(p.t === 'h' && /^Book [A-Z][a-z]+$/.test(p.h || ''))).slice(0, 3).map(paraHtml).join(' ');
  t.querySelectorAll('sup, span.v, .chnum').forEach(e => e.remove());
  const w = t.textContent.replace(/\s+/g, ' ').trim().split(' ');
  return w.length > n ? w.slice(0, n).join(' ').replace(/[,;:.]$/, '') + '…' : w.join(' ');
}
function chapterWords(d) {
  (d.chapters || []).forEach(ch => { const el = document.getElementById('chw-' + ch.n); if (el) el.textContent = firstWords(ch, 16); const vc = document.getElementById('chv-' + ch.n); if (vc) { const t = document.createElement('div'); t.innerHTML = (ch.paras || []).map(paraHtml).join(' '); const v = Math.max(0, ...[...t.querySelectorAll('span.v')].map(e => parseInt(e.textContent, 10) || 0)); if (v) vc.textContent = v + ' v.'; } });
}
function label(b) {
  return b.d ? '' : `<div class="claude-label">Claude's rendering in the style of Darwin Fish's <i>God's Holy Word</i>. This is not Darwin Fish's translation.</div>`;
}
async function book(r) {
  const b = r.b;
  document.title = `${b.n} · God's Holy Word`;
  const sub = (b.sub || '').replace(/\d+$/, '');
  app.innerHTML = `<div class="read bookpg"><p class="crumbs"><a href="#home">Home</a> / <a href="#books">Books</a></p><h1 class="book">${esc(b.n)}</h1>${sub ? `<p class="sub">${esc(sub)}</p>` : ''}${label(b)}${chapterGrid(b)}<div class="intro" id="intro"></div></div>`;
  try {
    const d = await load(b.s);
    chapterWords(d);
    if (!b.d) { const el = document.getElementById('intro'); if (el) el.innerHTML = d.intro || ''; }
  } catch (e) {}
}
function sprite(d, html) { return html;
  return d.sprite ? html.replace(/class="hx"/g, `class="hx" style-bg="1"`).replace(/style-bg="1" role="img" aria-label="Hebrew" style="/g, `role="img" aria-label="Hebrew" style="background-image:url(${d.sprite});`) : html;
}
// Reader settings: show or hide verse numbers and footnote markers in chapters (remembered on this device)
const PREFS = [['v', 'Verse numbers'], ['fn', 'Footnote markers']];
function prefHidden(k) { try { return localStorage.getItem('ghw-hide-' + k) === '1'; } catch (e) { return false; } }
function applyPrefs() { PREFS.forEach(([k]) => document.documentElement.classList.toggle('hide-' + k, prefHidden(k))); }
function toggles() {
  return `<div class="toggles" role="group" aria-label="Show in text">${PREFS.map(([k, t]) => `<button type="button" class="tg" data-pref="${k}" aria-pressed="${!prefHidden(k)}">${t}</button>`).join('')}</div>`;
}
document.addEventListener('click', e => {
  const b = e.target.closest('button.tg[data-pref]'); if (!b) return;
  const k = b.dataset.pref, hide = !prefHidden(k);
  try { localStorage.setItem('ghw-hide-' + k, hide ? '1' : '0'); } catch (e) {}
  b.setAttribute('aria-pressed', String(!hide)); applyPrefs();
});
applyPrefs();
async function chapter(r) {
  const b = r.b, at = location.hash;
  app.innerHTML = '<p class="loading">Loading…</p>';
  let d;
  try { d = await load(b.s); } catch (e) {}
  if (location.hash !== at) return; // the reader went to another page while the book was loading
  if (!d) { app.innerHTML = '<p class="loading">Could not load this book.</p>'; return; }
  const ch = d.chapters.find(c => c.n === r.c);
  if (!ch) { location.hash = '#' + b.s; return; }
  try { localStorage.setItem('ghw-last', `#${b.s}-${ch.n}`); } catch (e) {}
  document.title = `${b.n} ${ch.n} · God's Holy Word`;
  const i = BOOKS.indexOf(b);
  const prev = ch.n > 1 ? [b, ch.n - 1] : i > 0 ? [BOOKS[i - 1], BOOKS[i - 1].c] : null;
  const next = ch.n < b.c ? [b, ch.n + 1] : i < BOOKS.length - 1 ? [BOOKS[i + 1], 1] : null;
  // a note with the same text as an earlier one in this chapter is listed once; its markers point to the first
  // (Daniel 2026-12-20; the note's "back to" then lists every verse that points to it)
  const same = {}, seenNote = {}, ntext = h => h.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
  const notesShown = ch.notes.filter(([n, h]) => { const t = ntext(h); if (t in seenNote) { same[n] = seenNote[t]; return false; } seenNote[t] = n; return true; });
  const dd = h => h.replace(/data-n="(\d+)"/g, (m, n) => same[n] ? `data-n="${same[n]}"` : m);
  const ix = {}; notesShown.forEach(([n], i) => { ix[n] = i + 1; });
  const rn = n => roman(ix[n] || n);
  const fnsup = refs => refs.map(n => `<sup class="fn"><a data-n="${same[n] || n}">${rn(same[n] || n)}</a></sup>`).join('');
  let head = '';
  if (ch.n === 1) head = `<h1 class="book">${esc(b.n)}${fnsup(d.title_refs || [])}</h1>${d.sub ? `<p class="sub">${esc(d.sub[0])}${fnsup(d.sub[1] || [])}</p>` : ''}`;
  else head = `<h1 class="book">${esc(b.n)} ${ch.n}</h1>`;
  let first = true;
  // Darwin marks verses whose Hebrew numbering differs as "[1,H21:37]": treat them as verse numbers too
  const vb = h => h.replace(/\[(\d+),H[\d:]+\]/g, (m, v) => `<span class="v vb" id="v${v}">${m}</span>`);
  const body = ch.paras.map(p => {
    if (typeof p === 'string') p = {t: 'p', h: p};
    p = p.t === 'poem' ? {...p, l: p.l.map(l => vb(dd(l)))} : {...p, h: vb(dd(p.h))};
    let h;
    if (p.t === 'poem') h = `<div class="poem">${p.l.map(l => `<div>${l}</div>`).join('')}</div>`;
    else if (p.t === 'h') return `<p class="h">${p.h}</p>`;
    else h = `<p>${p.h}</p>`;
    if (first) {
      first = false;
      const num = `<span class="chnum" aria-hidden="true">${ch.n}</span>`;
      // a chapter that opens with poetry gets the big number too (class "pc" makes room for the poem's hanging indent)
      h = (p.t === 'poem' ? num.replace('chnum', 'chnum pc') : num) + h;
    }
    return h;
  }).join('');
  const notes = ch.notes.length ? `<section class="notes" aria-label="Footnotes"><h3>Footnotes to ${esc(b.n)} ${ch.n}${b.d ? '' : ' (Claude\'s notes)'}</h3><ol>${notesShown.map(([n, h]) => `<li id="fn-${n}"><a class="n" data-back="${n}">${rn(n)}</a><div>${fnlinks(h)}</div></li>`).join('')}</ol></section>` : '';
  const nav = `<nav class="pn">${prev ? `<a href="#${prev[0].s}-${prev[1]}">← ${esc(prev[0].n)} ${prev[1]}</a>` : '<span></span>'}<a href="#${b.s}">All chapters</a>${next ? `<a href="#${next[0].s}-${next[1]}">${esc(next[0].n)} ${next[1]} →</a>` : '<span></span>'}</nav>`;
  app.innerHTML = sprite(d, `<div class="read"><p class="crumbs"><a href="#home">Home</a> / <a href="#${b.s}">${esc(b.n)}</a></p>${head}${label(b)}${toggles()}<article class="chapter">${body}</article>${nav}${notes}</div>`);
  app.querySelectorAll('.chapter sup.fn a[data-n]').forEach(a => { a.textContent = rn(a.dataset.n); });
  // "↩ back to 2:16" at the end of each footnote (Daniel 2026-12-20): the verse(s) whose markers point to the note,
  // each going back to its marker like the note's number; the one the reader came from is bold (setCur)
  { let cur = 0; FNM = {};
    app.querySelectorAll('.chapter span.v, .chapter sup.fn a[data-n]').forEach(el => {
      if (el.matches('span.v')) cur = parseInt((el.id || '').slice(1), 10) || parseInt(el.textContent, 10) || cur;
      else (FNM[el.dataset.n] = FNM[el.dataset.n] || []).push({el, v: cur});
    });
    const lab = v => v ? `${ch.n}:${v}` : b.s === 'psalms' ? 'title' : 'text';
    app.querySelectorAll('.notes li[id^="fn-"]').forEach(li => {
      const n = li.id.slice(3), ms = FNM[n]; if (!ms) return;
      // two markers in one verse are told apart by letter: "4:1a, 4:1b"
      const per = {}, k = {}; ms.forEach(m => per[m.v] = (per[m.v] || 0) + 1);
      const links = ms.map((m, i) => `<a class="fb" data-back="${n}" data-i="${i}">${lab(m.v)}${per[m.v] > 1 ? 'abcdefghij'[k[m.v] = (k[m.v] ?? -1) + 1] : ''}</a>`);
      const bk = document.createElement('span'); bk.className = 'fnback'; bk.innerHTML = 'back to ' + links.join(', ');
      const box = li.querySelector(':scope > div'), last = box.lastElementChild;
      (last && last.matches('p') ? last : box).append(' ', bk);
    });
  }
  whereBar(`${b.n} ${ch.n}`);
  if (r.v) {
    const v = app.querySelector(`.chapter #v${r.v}`);
    if (v) { v.classList.add('on'); v.scrollIntoView({block: 'center'}); }
    // "#book-c-v~fn": go to that verse's footnotes (the markers between this verse number and the next)
    if (v && r.fn) {
      let first = null, inV = false;
      app.querySelectorAll('.chapter span.v, .chapter sup.fn a[data-n]').forEach(el => {
        if (el.matches('span.v')) inV = el === v;
        else if (inV) { const li = document.getElementById('fn-' + el.dataset.n); if (li) { li.classList.add('on'); setCur(el.dataset.n, el); first = first || li; } }
      });
      if (first) first.scrollIntoView({block: 'center'});
    }
  } else window.scrollTo(0, 0);
}
// "footnote for <Leviticus 17:7>": the word "footnote" links to that verse's footnotes, the reference to the verse
function fnlinks(h) {
  return h.replace(/\b(footnotes?)((?:\s+(?:for|on|in|at|to))?\s+(?:<b>\s*)?(?:(?:[1-3] )?[A-Z][a-z]+ )?<a class="ref" href="#([a-z0-9-]+-\d+-\d+)")/gi, (m, w, rest, t) => `<a class="ref" href="#${t}~fn">${w}</a>${rest}`);
}
let pop = null, popFrom = null, FNM = {};
// bold the "back to" entry for the marker the reader came from (only when a note has more than one)
function setCur(n, el) {
  const ms = FNM[n] || [], i = ms.findIndex(m => m.el === el);
  document.querySelectorAll(`#fn-${n} .fnback a.fb`).forEach(x => x.classList.toggle('cur', ms.length > 1 && +x.dataset.i === i));
}
function closePop() { if (pop) { pop.remove(); pop = null; } }
app.addEventListener('click', e => {
  const a = e.target.closest('sup.fn a');
  if (a) {
    e.preventDefault();
    const n = a.dataset.n; const li = document.getElementById('fn-' + n);
    if (!li) return;
    closePop();
    pop = document.createElement('div'); pop.className = 'pop';
    const body = li.querySelector('div').cloneNode(true); body.querySelectorAll('.fnback').forEach(x => x.remove());
    pop.innerHTML = `<span class="n">${li.querySelector('a.n').textContent}</span>${body.innerHTML.replace(/\s+$/, '')} <a href="#" class="go" data-n="${esc(n)}">Show in notes</a>`;
    document.body.appendChild(pop);
    const r = a.getBoundingClientRect();
    const w = pop.offsetWidth;
    pop.style.left = Math.max(8, Math.min(window.scrollX + r.left - w / 2, window.scrollX + document.documentElement.clientWidth - w - 8)) + 'px';
    pop.style.top = (window.scrollY + r.bottom + 8) + 'px';
    a.id = 'ref-' + n; popFrom = a;
    return;
  }
  // the footnote number goes back to its marker; so does any leftover "↩" link inside a note (its #rN href isn't a route)
  const back = e.target.closest('a.n[data-back], .fnback a.fb, .notes a.back');
  if (back) {
    e.preventDefault();
    const n = back.dataset.back || (back.closest('li[id^="fn-"]') || {id: ''}).id.slice(3);
    const s = back.dataset.i ? FNM[n][+back.dataset.i].el : app.querySelector(`sup.fn a[data-n="${n}"]`);
    if (s) {
      // mark the marker (and show it even when footnote markers are hidden)
      app.querySelectorAll('.chapter sup.fn.on').forEach(x => x.classList.remove('on'));
      s.closest('sup').classList.add('on');
      s.scrollIntoView({block: 'center'});
    }
  }
});
document.addEventListener('click', e => {
  if (!pop) return;
  const go = e.target.closest('.pop a.go');
  if (go) { e.preventDefault(); const li = document.getElementById('fn-' + go.dataset.n); setCur(go.dataset.n, popFrom); closePop(); if (li) { document.querySelectorAll('.notes li.on').forEach(x => x.classList.remove('on')); li.classList.add('on'); li.scrollIntoView({block: 'center'}); } return; }
  if (!e.target.closest('.pop') && !e.target.closest('sup.fn')) closePop();
  if (e.target.closest('.pop a.ref')) closePop();
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') closePop();
  if (e.target.closest('input')) return;
  const pn = app.querySelectorAll('.pn a');
  if (e.key === 'ArrowLeft' && pn.length && pn[0].textContent.startsWith('←')) location.hash = pn[0].getAttribute('href');
  if (e.key === 'ArrowRight' && pn.length) { const l = pn[pn.length - 1]; if (l.textContent.endsWith('→')) location.hash = l.getAttribute('href'); }
});
// ---------- search (header box on every page; Daniel 2026-12-19) ----------
// A reference ("John 3:16", "Ruth", "1 Cor 13") goes to the passage; anything else is searched in
// Scripture and the articles. Like Bible Gateway: every word typed must appear, whole or partial, in any order.
function refFor(q) {
  if (/["“”„]/.test(q)) return null;
  const h = parseRef(q); if (!h) return null;
  if (/\d/.test(q)) return h;
  // a word alone opens a book only when it is the book's name or abbreviation, not just the start of one ("judge" is searched)
  const key = q.trim().toLowerCase().replace(/[ .]/g, '');
  return BOOKS.some(b => b.s.replace(/-/g, '') === key || b.n.toLowerCase().replace(/ /g, '') === key) || ABBR[key] ? h : null;
}
function submitQuery(q) {
  q = q.trim(); if (!q) return;
  const ref = refFor(q);
  location.hash = ref || '#search=' + encodeURIComponent(q);
  const box = document.getElementById('q'); box.blur(); if (ref) { box.value = ''; document.querySelector('header.top').classList.remove('searching'); }
}
document.getElementById('go').addEventListener('submit', e => { e.preventDefault(); submitQuery(document.getElementById('q').value); });
const fold = s => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ');
// Text in quotes ("..." or “...”) is one fragment, words in that order (Daniel 2026-12-19), and whole words only
// (Daniel 2026-12-20: "vessel" in quotes finds vessel, not vessels). Other words are separate and match partly.
// A term is {t: folded text, w: whole words only}.
const QUOTE = /["“”„]([^"“”„]*)["“”„]?/g;
const terms = q => {
  const out = new Map();
  for (const m of q.matchAll(QUOTE)) { const t = fold(m[1]).trim(); if (t) out.set('w' + t, {t, w: true}); }
  // words with an apostrophe (Daniel 2026-12-20: "God's love" matched "Gods"): a possessive finds the word itself,
  // whole (God's -> God and God's, not Gods); other ones are found as typed (don't)
  const rest = q.replace(QUOTE, ' ').replace(/[\p{L}\p{N}]+(?:['’‘][\p{L}\p{N}]+)+/gu, m => {
    const pos = /['’‘]s$/i.test(m), t = fold(pos ? m.slice(0, -2) : m).trim();
    if (t && !out.has('w' + t)) out.set('w' + t, {t, w: true});
    return ' ';
  });
  for (const t of fold(rest).split(' ')) if (t && !out.has('w' + t)) out.set('p' + t, {t, w: false});
  return [...out.values()];
};
// a search term as a regular expression on the original text (a quoted fragment allows any spaces or punctuation between its words)
const termRe = ({t, w}) => (w ? '(?<![\\p{L}\\p{N}])' : '') + t.split(' ').map(reEsc).join('[^\\p{L}\\p{N}]+') + (w ? '(?![\\p{L}\\p{N}])' : '');
// does folded text (padded with a space at each end) contain the term
const has = (hay, {t, w}) => hay.includes(w ? ' ' + t + ' ' : t);
let SV = null, SA = null;
function loadSearch() {
  if (!SV) SV = fetch('data/search-verses.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(d => ({b: d.b, v: d.v.map(x => [...x, ' ' + fold(x[3]) + ' '])})).catch(e => { SV = null; throw e; });
  if (!SA) SA = fetch('data/search-articles.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(d => d.map(([u, t, x]) => ({u, t, x, ft: ' ' + fold(t) + ' ', fx: ' ' + fold(x) + ' '}))).catch(e => { SA = null; throw e; });
  return Promise.all([SV, SA]);
}
const reEsc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
// <mark> every place a search word appears (case-insensitive; text is escaped first)
function marks(text, ts) {
  if (!ts.length) return esc(text);
  const re = new RegExp(ts.slice().sort((a, b) => b.t.length - a.t.length).map(termRe).join('|'), 'giu');
  let out = '', i = 0;
  for (const m of text.matchAll(re)) { out += esc(text.slice(i, m.index)) + '<mark>' + esc(m[0]) + '</mark>'; i = m.index + m[0].length; }
  return out + esc(text.slice(i));
}
function count(hay, {t, w}) { if (w) t = ' ' + t + ' '; let n = 0, i = 0; while ((i = hay.indexOf(t, i)) >= 0) { n++; i += t.length - (w ? 1 : 0); } return n; }
// a piece of the article around the first place a search word appears, and that word for a #:~:text= link
function snippet(x, ts) {
  const re = new RegExp(ts.map(termRe).join('|'), 'iu');
  const m = re.exec(x); const at = m ? m.index : 0;
  let a = Math.max(0, at - 90), z = Math.min(x.length, at + 170);
  if (a > 0) a = x.indexOf(' ', a) + 1; if (z < x.length) z = Math.max(x.lastIndexOf(' ', z), at + 1);
  let word = '';
  if (m) { let s = at, e = at + m[0].length; while (s > 0 && /[\p{L}\p{N}'’]/u.test(x[s - 1])) s--; while (e < x.length && /[\p{L}\p{N}'’]/u.test(x[e])) e++; word = x.slice(s, e); }
  return {html: (a > 0 ? '… ' : '') + marks(x.slice(a, z), ts) + (z < x.length ? ' …' : ''), word};
}
// "Did you mean this verse?" (Daniel 2026-12-20): when this translation has fewer than ALT_UNDER verses with all the
// words, look for verses that have them in another translation's wording (KJV, KJV in modern words, BSB, YLT, BLB; all public domain), and
// show those verses in this translation's own text. data/search-alt.json holds, per verse and translation, only the
// words that translation uses there and this one doesn't (tools/search_alt.py); the reader never sees its text.
const ALT_UNDER = 5;
let SALT = null;
function loadAlt() {
  if (!SALT) SALT = fetch('data/search-alt.json').then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(d => { const m = d.t.indexOf('KJV (in modern words)'), k = d.t.indexOf('KJV');
      // the modern-words column holds only what it adds to the KJV's words
      return {t: d.t, v: d.v.map(row => row.map((x, i) => i === m && row[k] ? row[k] + ' ' + x : x).map(x => x.trim() ? ' ' + x.trim() + ' ' : ''))}; }).catch(e => { SALT = null; throw e; });
  return SALT;
}
// verses (not already found) where every word is in this translation's verse or in one other translation's words for it;
// quoted phrases count as their separate whole words there, since the word order isn't kept.
// Ranking (Daniel 2026-12-20, after "the Lord is a man" offered Isaiah 6:11 before Exodus 15:3): the other translations'
// word order isn't kept, so closeness is judged on this translation's own wording: first the longest run of the search
// words standing together in order in the verse ("is a man"), then how many search words the verse itself has, then how
// many translations have them all, then shorter verses.
// The KJV column holds the whole KJV verse in order, so quoted phrases are checked against it too, and the run counts
// the longer of this translation's and the KJV's ("the Lord is a man" -> Exodus 15:3 first).
function run(text, qw) {
  const sw = text.trim().split(' '); let best = 0;
  for (let j = 0; j < sw.length; j++) for (let i = 0; i < qw.length; i++) {
    let k = 0; while (i + k < qw.length && j + k < sw.length && sw[j + k].startsWith(qw[i + k])) k++;
    if (k > best) best = k;
  }
  return best;
}
function altHits(V, ALT, ts, skip, q) {
  const ws = ts.flatMap(t => t.w ? t.t.split(' ').map(x => ({t: x, w: true})) : [t]);
  const qw = fold(q.replace(/["“”„]/g, ' ')).trim().split(' ');
  const phrases = ts.filter(t => t.w && t.t.includes(' ')), ki = ALT.t.indexOf('KJV');
  const out = [];
  V.v.forEach((x, i) => {
    if (skip.has(i)) return;
    const own = ws.map(t => has(x[4], t));
    if (own.every(Boolean)) return;
    const row = ALT.v[i], names = [];
    row.forEach((bag, k) => { if (bag && ws.every((t, j) => own[j] || has(bag, t))) names.push(ALT.t[k]); });
    // the KJV in modern words has every KJV word, so name it only when the KJV itself didn't match
    if (names.includes('KJV')) names.splice(names.indexOf('KJV (in modern words)'), names.includes('KJV (in modern words)') ? 1 : 0);
    if (!names.length) return;
    const kjv = row[ki] || '';
    const ph = phrases.filter(t => has(x[4], t) || has(kjv, t)).length;
    out.push({i, names, ph, r: Math.max(run(x[4], qw), kjv ? run(kjv, qw) : 0), o: own.filter(Boolean).length});
  });
  return out.sort((a, b) => b.ph - a.ph || b.r - a.r || b.o - a.o || b.names.length - a.names.length || V.v[a.i][3].length - V.v[b.i][3].length || a.i - b.i);
}
// How closely an article matches (Daniel 2026-12-20), best first:
//  ph   the words as typed, in that order (how many times)
//  near the most of the words close together (within a stretch about as long as the search, so slightly different
//       wording, like a verse quoted in another translation, still counts)
//  ti   words in the title
//  pos  where that close group first appears, in rough steps (an article that opens with the words is likely about them)
//  w    the shortest stretch holding every word, in rough steps
// and last, how often the words appear.
function closeness(a, ts, q) {
  const phrase = ts.length > 1 ? fold(q.replace(/["“”„]/g, ' ')).trim() : '';
  let ph = 0;
  if (phrase) for (let i = a.fx.indexOf(phrase); i >= 0; i = a.fx.indexOf(phrase, i + 1)) ph++;
  const ti = ts.filter(t => a.ft.includes(' ' + t.t + (t.w ? ' ' : ''))).length; // words that start a word of the title
  if (ts.length < 2) return {ph, near: 0, pos: 0, w: 0, ti};
  // every place each word appears in the body, then the shortest stretch that has one of each
  const at = [];
  // here a word counts only where a word starts with it ("he" in "her", not in "the"), so short words don't match everywhere
  ts.forEach((t, k) => { const n = ' ' + t.t + (t.w ? ' ' : ''); for (let i = a.fx.indexOf(n); i >= 0; i = a.fx.indexOf(n, i + 1)) at.push([i, k]); });
  if (!at.length) return {ph, near: 0, pos: 0, w: 99, ti};
  at.sort((x, y) => x[0] - y[0]);
  const seen = new Array(ts.length).fill(0); let have = 0, best = Infinity;
  for (let i = 0, j = 0; j < at.length; j++) {
    if (!seen[at[j][1]]++) have++;
    while (have === ts.length) { best = Math.min(best, at[j][0] - at[i][0]); if (!--seen[at[i][1]]) have--; i++; }
  }
  // the most of the words found together in a stretch about as long as the search (wording that's close but not the same)
  const span = Math.round(phrase.length * 1.5) + 20; seen.fill(0); have = 0; let near = 0, pos = 0;
  for (let i = 0, j = 0; j < at.length; j++) {
    if (!seen[at[j][1]]++) have++;
    while (at[j][0] - at[i][0] > span) { if (!--seen[at[i][1]]) have--; i++; }
    if (have > near) { near = have; pos = at[i][0]; }
  }
  // pos: where that closest group first appears, in rough steps (an article that opens with the words is likely about them)
  return {ph, near, pos: Math.ceil(Math.log2(pos / 200 + 1)), w: Math.ceil(Math.log2(best + 2) * 2), ti};
}
// Spelling: a typed word (not in quotes, 4+ letters) that's in no verse of this translation and in none of the other
// translations' words is replaced by the nearest word of this translation (1 letter off, 2 for words of 7+ letters,
// a swap of two letters counting as 1); see the order below. Returns the new query, the query to show with
// the changed words in bold, and the original with those words in quotes (quoted words are never changed).
let VOCAB = null;
function vocab(V) {
  if (!VOCAB) { const m = new Map(); for (const x of V.v) for (const w of x[4].trim().split(' ')) if (w) m.set(w, (m.get(w) || 0) + 1); VOCAB = {m, all: ' ' + [...m.keys()].join(' ') + ' '}; }
  return VOCAB;
}
let ALTWORDS = null;
function dist(a, b, max) {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  const d = [...Array(a.length + 1)].map((_, i) => [i, ...Array(b.length).fill(0)]);
  for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) {
    let low = Infinity;
    for (let j = 1; j <= b.length; j++) {
      const c = a[i - 1] === b[j - 1] ? 0 : 1;
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c);
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
      low = Math.min(low, d[i][j]);
    }
    if (low > max) return max + 1;
  }
  return d[a.length][b.length];
}
async function spellFix(V, ts, q) {
  const vb = vocab(V);
  let odd = ts.filter(t => !t.w && t.t.length >= 4 && !vb.all.includes(t.t));
  if (!odd.length) return null;
  try {
    if (!ALTWORDS) { const ALT = await loadAlt(); ALTWORDS = ' ' + [...new Set(ALT.v.flatMap(r => r.join(' ').split(' ')))].join(' ') + ' '; }
    odd = odd.filter(t => !ALTWORDS.includes(t.t));
  } catch (e) {}
  if (!odd.length) return null;
  let nq = q, html = esc(q), orig = q, n = 0;
  for (const t of odd) {
    const max = t.t.length >= 7 ? 2 : 1;
    // nearest first; then same first letter, length closest, and more common. Words used only once or twice (often a
    // typo in the text itself, like "sheperd" in Mark 6:34) lose to any commoner candidate.
    let cands = [];
    for (const [w, c] of vb.m) {
      const d = dist(t.t, w, max);
      if (d <= max) cands.push({w, c, k: d * 10 + (w[0] !== t.t[0] ? 5 : 0) + 2 * Math.abs(w.length - t.t.length) - 2 * Math.log(c)});
    }
    if (cands.some(x => x.c >= 3)) cands = cands.filter(x => x.c >= 3);
    if (!cands.length) continue;
    const best = cands.sort((a, b) => a.k - b.k)[0].w;
    const re = new RegExp(`(?<![\\p{L}\\p{N}])${reEsc(t.t)}(?![\\p{L}\\p{N}])`, 'giu');
    if (!re.test(fold(q))) continue;
    const wre = () => new RegExp(`(?<![\\p{L}\\p{N}])${reEsc(t.t)}(?![\\p{L}\\p{N}])`, 'giu');
    const cased = m => m[0] !== m[0].toLowerCase() ? best[0].toUpperCase() + best.slice(1) : best;
    nq = nq.replace(wre(), cased); html = html.replace(wre(), m => '<b>' + esc(cased(m)) + '</b>'); orig = orig.replace(wre(), m => '"' + m + '"'); n++;
  }
  return n ? {q: nq, html, orig} : null;
}
const SHOW = {v: 100, a: 25, d: 10};
async function searchView(r) {
  const q = r.q || '';
  document.title = `${q ? q + ' · ' : ''}Search · God's Holy Word`;
  const box = document.getElementById('q'); if (box && document.activeElement !== box) box.value = q;
  let ts = terms(q), sq = q, spell = '';
  const ref = refFor(q);
  const top = `<div class="read search"><h1 class="book">Search</h1>${ref ? `<p class="go-ref">Go to <a href="${ref}">${esc(q)}</a></p>` : ''}`;
  if (!ts.length) { app.innerHTML = top + '<p class="sum">Type words to find in Scripture and the articles, or a reference like Joshua 24:19. Words match partly (vessel also finds vessels); put a word or phrase in quotes to find exactly that ("vessel").</p></div>'; return; }
  app.innerHTML = top + '<p class="loading">Searching…</p></div>';
  window.scrollTo(0, 0);
  let V, A;
  try { [V, A] = await loadSearch(); } catch (e) { app.innerHTML = top + '<p class="loading">Could not load the search data.</p></div>'; return; }
  if (parseRoute(location.hash.split('~hl=')[0]).q !== q) return; // a newer search has started
  // a word found nowhere is likely misspelled: search the nearest word instead, and say so (Daniel 2026-12-20, "shepard")
  const fx = await spellFix(V, ts, q);
  if (parseRoute(location.hash.split('~hl=')[0]).q !== q) return;
  if (fx) {
    sq = fx.q; ts = terms(sq);
    spell = `<p class="spell">Showing results for <a href="#search=${encodeURIComponent(sq)}">${fx.html}</a>. Search instead for <a href="#search=${encodeURIComponent(fx.orig)}">${esc(fx.orig)}</a>.</p>`;
  }
  // Scripture results, closest first (Daniel 2026-12-20): the words as typed, then the longest run of them standing
  // together in order, then Bible order
  const qw = fold(sq.replace(/["“”„]/g, ' ')).trim().split(' '), phr = ' ' + qw.join(' ') + ' ';
  const vh = V.v.filter(x => ts.every(t => has(x[4], t)));
  if (qw.length > 1) vh.splice(0, vh.length, ...vh.map((x, i) => ({x, i, p: x[4].includes(phr) ? 1 : 0, r: run(x[4], qw)}))
    .sort((a, b) => b.p - a.p || b.r - a.r || a.i - b.i).map(o => o.x));
  const ah = A.filter(a => ts.every(t => has(a.ft, t) || has(a.fx, t)))
    .map(a => ({a, ...closeness(a, ts, sq), s: ts.reduce((n, t) => n + count(a.fx, t) + 20 * count(a.ft, t), 0)}))
    .sort((p, q) => q.ph - p.ph || q.near - p.near || q.ti - p.ti || p.pos - q.pos || p.w - q.w || q.s - p.s).map(p => p.a);
  const more = (k, n) => n > SHOW[k] ? `<button type="button" class="btn more" data-more="${k}">Show all ${n.toLocaleString()}</button>` : '';
  let dh = [];
  if (vh.length < ALT_UNDER) {
    try { const ALT = await loadAlt(); if (parseRoute(location.hash.split('~hl=')[0]).q !== q) return; dh = altHits(V, ALT, ts, new Set(vh.map(x => V.v.indexOf(x))), sq); } catch (e) { dh = []; }
  }
  const list = n => n.length < 3 ? n.join(' and ') : n.slice(0, -1).join(', ') + ' and ' + n[n.length - 1];
  const verse = (x, names) => { const b = BY[V.b[x[0]]]; const id = `${b.s}-${x[1]}-${x[2]}`;
    return `<li><a class="vref" href="#${id}"><span class="dot ${b.d ? 'd' : 'c'}" title="${b.d ? "Darwin Fish's translation" : "Claude's rendering"}"></span>${esc(b.n)} ${x[1]}:${x[2]}</a><span class="vt">${marks(x[3], ts)}</span>${names ? `<span class="alt">Your words match this verse in the ${list(names)}.</span>` : ''}</li>`; };
  const dverse = h => verse(V.v[h.i], h.names);
  const dym = dh.length ? `<div class="dym"><h3>Did you mean ${dh.length === 1 ? 'this verse' : 'one of these verses'}?</h3><p class="dsum">${vh.length ? 'Few verses' : 'No verses'} in this translation have ${ts.length > 1 ? 'all of ' : ''}those words, but ${dh.length === 1 ? 'this one has' : 'these have'} them in another translation's wording. Shown here as this translation reads.</p><ol class="hits" id="hd">${dh.slice(0, SHOW.d).map(dverse).join('')}</ol>${more('d', dh.length)}</div>` : '';
  const art = a => { const sn = snippet(a.x, ts);
    return `<li><a class="at" href="${a.u}${sn.word ? '#:~:text=' + encodeURIComponent(sn.word) : ''}">${marks(a.t, ts)}</a>${a.u.startsWith('claude/') ? ' <span class="by">(by Claude)</span>' : ''}<span class="vt">${sn.html}</span></li>`; };
  const plural = (n, w) => `${n.toLocaleString()} ${w}${n === 1 ? '' : 's'}`;
  app.innerHTML = top + spell + `<p class="sum"><a href="#" data-jump="s-scripture">${plural(vh.length, 'verse')}</a> and <a href="#" data-jump="s-articles">${plural(ah.length, 'article')}</a> with ${ts.length > 1 ? 'all of ' : ''}${ts.map(t => `“${esc(t.t)}”${t.w ? ' (whole word' + (t.t.includes(' ') ? 's' : '') + ')' : ''}`).join(', ')}</p>
  <h2 class="t" id="s-scripture">Scripture</h2>${vh.length ? `<ol class="hits" id="hv">${vh.slice(0, SHOW.v).map(x => verse(x)).join('')}</ol>${more('v', vh.length)}` : `<p class="none">No verses found${dh.length ? ' in this translation' : ''}.</p>`}${dym}
  <h2 class="t" id="s-articles">Articles</h2>${ah.length ? `<ol class="hits" id="ha">${ah.slice(0, SHOW.a).map(art).join('')}</ol>${more('a', ah.length)}` : '<p class="none">No articles found.</p>'}</div>`;
  app.querySelectorAll('[data-jump]').forEach(l => l.addEventListener('click', e => { e.preventDefault(); document.getElementById(l.dataset.jump).scrollIntoView({block: 'start'}); }));
  app.querySelectorAll('button[data-more]').forEach(btn => btn.addEventListener('click', () => {
    const k = btn.dataset.more, all = {v: vh, a: ah, d: dh}[k];
    document.getElementById('h' + k).insertAdjacentHTML('beforeend', all.slice(SHOW[k]).map({v: x => verse(x), a: art, d: dverse}[k]).join(''));
    btn.remove();
  }));
}
// Book and chapter bar (Daniel 2026-12-22): once a chapter's title has scrolled up behind the site header, a slim line
// with the same words stays under the header; tapping it goes back to the top. It hangs from the header itself, so it
// follows whatever height the header has.
let where = null;
function whereBar(text) {
  if (where) { where.remove(); where = null; }
  document.documentElement.classList.toggle('has-where', !!text);
  if (!text) return;
  where = document.createElement('button');
  where.type = 'button'; where.className = 'where'; where.title = 'Back to the top of the chapter';
  where.innerHTML = `<span>${esc(text)}</span>`;
  where.addEventListener('click', () => window.scrollTo({top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'}));
  document.querySelector('header.top').appendChild(where);
  whereShow();
}
function whereShow() {
  const h = where && app.querySelector('h1.book'); if (!h) return;
  where.classList.toggle('on', h.getBoundingClientRect().bottom < where.parentNode.getBoundingClientRect().bottom);
}
window.addEventListener('scroll', whereShow, {passive: true});
window.addEventListener('resize', whereShow);
function route() {
  closePop(); whereBar('');
  const h0 = location.hash.split("~hl=")[0];
  const r = parseRoute(h0.replace(/~fn$/, ''));
  r.fn = h0.endsWith('~fn');
  if (h0.length < 2) r.view = bareView();
  // the search box stays open across the header while its results are shown
  document.querySelector('header.top').classList.toggle('searching', r.view === 'search');
  if (r.view === 'search') { searchView(r); return; }
  const box = document.getElementById('q'); if (box && document.activeElement !== box) box.value = '';
  const page = {home, welcome, books, about}[r.view];
  if (page) {
    page();
    // A new page starts at the top. One reached by Back was marked here when it was new, and opens at the place where the
    // reader followed a link (saved below); the browser's own try comes too early, before the page is drawn again.
    const was = history.state || {};
    if (!was.view || 'y' in was) { window.scrollTo(0, was.y || 0); history.replaceState({view: r.view}, ''); }
  }
  else if (r.view === 'book') { book(r); window.scrollTo(0, 0); }
  else chapter(r);
}
document.addEventListener('click', e => {
  if (history.state && history.state.view && e.target.closest('a[href]')) history.replaceState({...history.state, y: window.scrollY}, '');
});
fetch('data/books.json').then(r => r.json()).then(bs => {
  BOOKS = bs; bs.forEach(b => BY[b.s] = b);
  // the header box on other pages sends "?q=..." here
  const sq = new URLSearchParams(location.search).get('q');
  if (sq !== null) history.replaceState(null, '', location.pathname + (sq.trim() ? refFor(sq) || '#search=' + encodeURIComponent(sq.trim()) : location.hash));
  window.addEventListener('hashchange', route);
  route();
}).catch(() => { app.innerHTML = '<p class="loading">Could not load the book list.</p>'; });
}
