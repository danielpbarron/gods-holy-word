// Addresses of the Scripture pages. A chapter is <book>/<chapter>/ and a verse is #16 on it: john/3/#16. Until December 2026
// they were # addresses on the home page (#john-3-16); those keep working, here. Also reads a reference as people type it
// ("John 3:16", "1 cor 13"). Loaded before anything is drawn on the bare address, the home page, the search page and the
// 404 page, and by mine.js for the passages in a note. tools/pages.py keeps the BOOKS line: address, name, number of chapters, whether it is Darwin's translation.
const GHW = (() => {
  const BOOKS = {"genesis":["Genesis",50,1],"exodus":["Exodus",40,1],"leviticus":["Leviticus",27,1],"numbers":["Numbers",36,1],"deuteronomy":["Deuteronomy",34,1],"joshua":["Joshua",24,1],"judges":["Judges",21,1],"ruth":["Ruth",4,1],"1-samuel":["1 Samuel",31,1],"2-samuel":["2 Samuel",24,1],"1-kings":["1 Kings",22,1],"2-kings":["2 Kings",25,1],"1-chronicles":["1 Chronicles",29,0],"2-chronicles":["2 Chronicles",36,0],"ezra":["Ezra",10,0],"nehemiah":["Nehemiah",13,0],"esther":["Esther",10,0],"job":["Job",42,0],"psalms":["Psalms",150,0],"proverbs":["Proverbs",31,0],"ecclesiastes":["Ecclesiastes",12,0],"song-of-songs":["Song of Songs",8,0],"isaiah":["Isaiah",66,0],"jeremiah":["Jeremiah",52,0],"lamentations":["Lamentations",5,0],"ezekiel":["Ezekiel",48,0],"daniel":["Daniel",12,0],"hosea":["Hosea",14,0],"joel":["Joel",3,0],"amos":["Amos",9,0],"obadiah":["Obadiah",1,0],"jonah":["Jonah",4,0],"micah":["Micah",7,0],"nahum":["Nahum",3,0],"habakkuk":["Habakkuk",3,0],"zephaniah":["Zephaniah",3,0],"haggai":["Haggai",2,0],"zechariah":["Zechariah",14,0],"malachi":["Malachi",4,0],"matthew":["Matthew",28,1],"mark":["Mark",16,1],"luke":["Luke",24,1],"john":["John",21,1],"acts":["Acts",28,1],"romans":["Romans",16,1],"1-corinthians":["1 Corinthians",16,0],"2-corinthians":["2 Corinthians",13,0],"galatians":["Galatians",6,0],"ephesians":["Ephesians",6,0],"philippians":["Philippians",4,0],"colossians":["Colossians",4,0],"1-thessalonians":["1 Thessalonians",5,0],"2-thessalonians":["2 Thessalonians",3,0],"1-timothy":["1 Timothy",6,0],"2-timothy":["2 Timothy",4,0],"titus":["Titus",3,0],"philemon":["Philemon",1,0],"hebrews":["Hebrews",13,0],"james":["James",5,0],"1-peter":["1 Peter",5,0],"2-peter":["2 Peter",3,0],"1-john":["1 John",5,0],"2-john":["2 John",1,0],"3-john":["3 John",1,0],"jude":["Jude",1,0],"revelation":["Revelation",22,0]};
  // the books that are also in Spanish: the name and the address of each (tools/spanish.py keeps this line)
  const SPANISH = {"genesis":["Génesis","espanol/genesis"],"exodus":["Éxodo","espanol/exodo"],"leviticus":["Levítico","espanol/levitico"],"numbers":["Números","espanol/numeros"],"deuteronomy":["Deuteronomio","espanol/deuteronomio"],"joshua":["Josué","espanol/josue"],"judges":["Jueces","espanol/jueces"],"ruth":["Rut","espanol/rut"],"1-samuel":["1 Samuel","espanol/1-samuel"],"2-samuel":["2 Samuel","espanol/2-samuel"],"1-kings":["1 Reyes","espanol/1-reyes"],"2-kings":["2 Reyes","espanol/2-reyes"],"1-chronicles":["1 Crónicas","espanol/1-cronicas"],"2-chronicles":["2 Crónicas","espanol/2-cronicas"],"ezra":["Esdras","espanol/esdras"],"nehemiah":["Nehemías","espanol/nehemias"],"esther":["Ester","espanol/ester"],"job":["Job","espanol/job"],"psalms":["Salmos","espanol/salmos"],"proverbs":["Proverbios","espanol/proverbios"],"ecclesiastes":["Eclesiastés","espanol/eclesiastes"],"song-of-songs":["Cantar de los Cantares","espanol/cantares"],"isaiah":["Isaías","espanol/isaias"],"jeremiah":["Jeremías","espanol/jeremias"],"lamentations":["Lamentaciones","espanol/lamentaciones"],"ezekiel":["Ezequiel","espanol/ezequiel"],"daniel":["Daniel","espanol/daniel"],"hosea":["Oseas","espanol/oseas"],"joel":["Joel","espanol/joel"],"amos":["Amós","espanol/amos"],"obadiah":["Abdías","espanol/abdias"],"jonah":["Jonás","espanol/jonas"],"micah":["Miqueas","espanol/miqueas"],"nahum":["Nahúm","espanol/nahum"],"habakkuk":["Habacuc","espanol/habacuc"],"zephaniah":["Sofonías","espanol/sofonias"],"haggai":["Hageo","espanol/hageo"],"zechariah":["Zacarías","espanol/zacarias"],"malachi":["Malaquías","espanol/malaquias"],"matthew":["Mateo","espanol/mateo"],"mark":["Marcos","espanol/marcos"],"luke":["Lucas","espanol/lucas"],"john":["Juan","espanol/juan"],"acts":["Hechos","espanol/hechos"],"romans":["Romanos","espanol/romanos"],"1-corinthians":["1 Corintios","espanol/1-corintios"],"2-corinthians":["2 Corintios","espanol/2-corintios"],"galatians":["Gálatas","espanol/galatas"],"ephesians":["Efesios","espanol/efesios"],"philippians":["Filipenses","espanol/filipenses"],"colossians":["Colosenses","espanol/colosenses"],"1-thessalonians":["1 Tesalonicenses","espanol/1-tesalonicenses"],"2-thessalonians":["2 Tesalonicenses","espanol/2-tesalonicenses"],"1-timothy":["1 Timoteo","espanol/1-timoteo"],"2-timothy":["2 Timoteo","espanol/2-timoteo"],"titus":["Tito","espanol/tito"],"philemon":["Filemón","espanol/filemon"],"hebrews":["Hebreos","espanol/hebreos"],"james":["Santiago","espanol/santiago"],"1-peter":["1 Pedro","espanol/1-pedro"],"2-peter":["2 Pedro","espanol/2-pedro"],"1-john":["1 Juan","espanol/1-juan"],"2-john":["2 Juan","espanol/2-juan"],"3-john":["3 Juan","espanol/3-juan"],"jude":["Judas","espanol/judas"],"revelation":["Apocalipsis","espanol/apocalipsis"]};
  const ABBR = {gen:'genesis',ge:'genesis',gn:'genesis',ex:'exodus',exo:'exodus',exod:'exodus',lev:'leviticus',le:'leviticus',lv:'leviticus',num:'numbers',nu:'numbers',nm:'numbers',deut:'deuteronomy',dt:'deuteronomy',de:'deuteronomy',deu:'deuteronomy',josh:'joshua',jos:'joshua',judg:'judges',jdg:'judges',jg:'judges',ru:'ruth',rut:'ruth',
   '1sam':'1-samuel','1sa':'1-samuel','2sam':'2-samuel','2sa':'2-samuel','1kgs':'1-kings','1ki':'1-kings','1kin':'1-kings','2kgs':'2-kings','2ki':'2-kings','2kin':'2-kings','1chr':'1-chronicles','1ch':'1-chronicles','2chr':'2-chronicles','2ch':'2-chronicles',ezr:'ezra',neh:'nehemiah',ne:'nehemiah',esth:'esther',est:'esther',jb:'job',
   ps:'psalms',psa:'psalms',psalm:'psalms',pss:'psalms',prov:'proverbs',pr:'proverbs',pro:'proverbs',eccl:'ecclesiastes',ecc:'ecclesiastes',ec:'ecclesiastes',qoh:'ecclesiastes',song:'song-of-songs',sos:'song-of-songs',ss:'song-of-songs',songofsolomon:'song-of-songs',canticles:'song-of-songs',
   isa:'isaiah',is:'isaiah',jer:'jeremiah',je:'jeremiah',lam:'lamentations',la:'lamentations',ezek:'ezekiel',eze:'ezekiel',ezk:'ezekiel',dan:'daniel',da:'daniel',dn:'daniel',hos:'hosea',ho:'hosea',joe:'joel',jl:'joel',am:'amos',amo:'amos',obad:'obadiah',ob:'obadiah',oba:'obadiah',jon:'jonah',jnh:'jonah',mic:'micah',mi:'micah',nah:'nahum',na:'nahum',hab:'habakkuk',zeph:'zephaniah',zep:'zephaniah',hag:'haggai',zech:'zechariah',zec:'zechariah',mal:'malachi',
   matt:'matthew',mt:'matthew',mat:'matthew',mk:'mark',mar:'mark',mrk:'mark',lk:'luke',luk:'luke',jn:'john',joh:'john',jhn:'john',ac:'acts',act:'acts',rom:'romans',ro:'romans',rm:'romans',
   '1cor':'1-corinthians','1co':'1-corinthians','2cor':'2-corinthians','2co':'2-corinthians',gal:'galatians',ga:'galatians',eph:'ephesians',phil:'philippians',php:'philippians',col:'colossians','1thess':'1-thessalonians','1th':'1-thessalonians','2thess':'2-thessalonians','2th':'2-thessalonians','1tim':'1-timothy','1ti':'1-timothy','2tim':'2-timothy','2ti':'2-timothy',tit:'titus',philem:'philemon',phm:'philemon',heb:'hebrews',jas:'james',jam:'james',
   '1pet':'1-peter','1pe':'1-peter','2pet':'2-peter','2pe':'2-peter','1jn':'1-john','1jo':'1-john','1john':'1-john','2jn':'2-john','2jo':'2-john','2john':'2-john','3jn':'3-john','3jo':'3-john','3john':'3-john',jud:'jude',jude:'jude',rev:'revelation',re:'revelation',revelations:'revelation'};
  for (const o of [BOOKS, ABBR]) Object.setPrototypeOf(o, null);   // so that a word like "constructor" isn't found in them
  const ROOT = new URL('.', document.currentScript.src).href;      // the site's front address

  // a book's page, a chapter or a verse; a chapter that the book doesn't have gives the book's page
  function page(b, c, v) {
    if (!c || c > BOOKS[b][1]) return b + '/';
    return `${b}/${c}/` + (v ? '#' + v : '');
  }
  // The page for an address from before (what stood after the "#"): "john-3-16", "john-3-16~fn" (that verse's footnotes),
  // "john-3~hl=..." (words someone shared), "books", "search=..."; null if it never was one
  function old(h) {
    const [at, hl] = h.split(/(?=~hl=)/);
    const add = (p, x) => p + (x || hl ? '#' + (x || '') + (hl || '') : '');
    if (/^(home|books|about)$/.test(at)) return add(at === 'books' ? 'english/' : at + '/');
    if (at.startsWith('search=')) return add('search/?q=' + at.slice(7));
    const m = at.toLowerCase().match(/^((?:[1-3]-)?[a-z]+(?:-[a-z]+)*?)(?:-(\d+))?(?:-(\d+))?(?:-\d+)*(~fn)?$/);
    if (!m || !BOOKS[m[1]]) return null;
    const [p, v] = page(m[1], +m[2], +m[3]).split('#');
    return add(p, v && v + (m[4] || ''));
  }
  // The page for a reference as typed: also loose forms (Daniel 2026-12-20): "john 3 16", "jn3.16", "john 3v16",
  // "john 3:16-18" (goes to the first verse). Null for anything else, which is searched. A word alone is a reference only
  // when it is a book's name or abbreviation, not just the start of one ("judge" is searched), and nothing in quotes is.
  function ref(q) {
    if (/["“”„]/.test(q)) return null;
    const m = q.trim().toLowerCase().replace(/\s+/g, ' ').match(/^([1-3]?\s?[a-z][a-z .]*?)\.?\s*(\d+)?(?:(?:\s*[:.v]\s*|\s+)(\d+))?(?:\s*[-–]\s*\d+)?\s*$/);
    if (!m) return null;
    const key = m[1].replace(/[ .]/g, ''), all = Object.keys(BOOKS), bare = b => b.replace(/-/g, '');
    let b = all.find(x => bare(x) === key) || ABBR[key];
    if (!b && /\d/.test(q) && key.length >= 3) b = all.find(x => bare(x).startsWith(key));
    if (!b) return null;
    let c = +m[2] || 0, v = +m[3] || 0;
    if (c && !v && BOOKS[b][1] === 1) { v = c; c = 1; }   // "Jude 5"
    return page(b, c, v);
  }
  // A search inside one book or chapter, asked for in the box itself (Daniel 2026-12-27; he didn't want a menu): "faith in
  // hebrews", "faith in heb 11", "love in 1 john 3-4", "faith in the book of hebrews chapter 11". With a chapter number the
  // "in" can be left out and the place can come first ("faith hebrews 11", "hebrews 11 faith"); without one it can't, since
  // "mark of the beast" is only words. A place in quotes is searched as words: faith in "acts". Null when there is no place;
  // otherwise {words, b: book, c, to: first and last chapter (0: the whole book), name, typed: a place without a chapter
  // as it was typed after "in", over: the chapter asked for, when the book doesn't have it}.
  const WORDS = /^(?:is|am|song|act|de|la|le|he|re|pro|jam|mar|mat|ex|ho|je)$/;   // short forms that are also words need a chapter and "in"
  function place(s, loose) {
    const m = s.toLowerCase().replace(/\s+/g, ' ').trim().replace(/^(?:the )?(?:book|gospel|letter|epistle) (?:of|to) (?:the )?/, '').replace(/ (?:chapters?|ch\.?) (?=\d)/, ' ')
      .match(/^([1-3]?\s?[a-z][a-z .]*?)\.?\s*(?:(\d+)(?:\s*[-–]\s*(\d+)|(?:\s*[:.v]\s*|\s+)\d+(?:\s*[-–]\s*\d+)?)?)?$/);
    if (!m) return null;
    const key = m[1].replace(/[ .]/g, ''), all = Object.keys(BOOKS), bare = b => b.replace(/-/g, '');
    if (WORDS.test(key) && !(loose && m[2])) return null;
    let b = all.find(x => bare(x) === key) || ABBR[key];
    if (!b && loose && m[2] && key.length >= 3) b = all.find(x => bare(x).startsWith(key));
    if (!b) return null;
    const n = BOOKS[b][1], p = {b, c: +m[2] || 0, to: 0, over: 0};
    if (n === 1) p.c = 0;                                     // "Jude 5": there is only the one chapter
    if (p.c > n) { p.over = p.c; p.c = 0; }
    if (p.c) p.to = Math.min(Math.max(+m[3] || p.c, p.c), n);
    p.name = (b === 'psalms' && p.c && p.to === p.c ? 'Psalm' : BOOKS[b][0]) + (p.c ? ' ' + p.c + (p.to > p.c ? '-' + p.to : '') : '');
    return p;
  }
  function scope(q) {
    q = q.trim();
    const found = (words, p, typed) => { words = words.replace(/^[\s,;:]+|[\s,;:]+$/g, ''); return p && /[\p{L}\p{N}]/u.test(words) ? {...p, words, typed: typed || ''} : null; };
    for (const m of q.matchAll(/\s(?:with)?in(?=\s)/gi)) {
      const rest = q.slice(m.index + m[0].length).trim(), p = place(rest, true), s = found(q.slice(0, m.index), p, p && !p.c && !p.over && rest);
      if (s) return s;
    }
    const gaps = [...q.matchAll(/\s+/g)].map(m => m.index), ok = p => p && p.c ? p : null;
    for (const i of gaps) { const s = found(q.slice(0, i), ok(place(q.slice(i)))); if (s) return s; }
    for (const i of gaps.reverse()) { const s = found(q.slice(i), ok(place(q.slice(0, i).replace(/^in\s+|[,;:]$/gi, '')))); if (s) return s; }
    return null;
  }
  // The passages mentioned in a reader's own words, for the links in their notes (Daniel 2026-12-27): "see John 3:16, 18; 4:2
  // and 1 cor 13". A list of [from, to, address] into the text. A book with no number after it is only a word. ("Service is
  // 6:30" is not Isaiah: short forms that are also words need a capital, and "mark 3 things" is not a chapter.)
  const NUMBERED = {i: 1, ii: 2, iii: 3, first: 1, second: 2, third: 3, '1st': 1, '2nd': 2, '3rd': 3}, ALSO = /^(?:mark|job|numbers|acts|judges|kings|james|daniel|joel|amos)$/;
  function mentions(text) {
    const out = [], L = /[\p{L}\p{N}]/u, bare = b => b.replace(/-/g, ''), all = Object.keys(BOOKS);
    const re = /(?:([1-3]|(?:I{1,3}|1st|2nd|3rd|first|second|third)(?=\s))\s*)?(song of (?:songs|solomon)|\p{L}+)\.?\s*(?:(?:chapter|ch\.?)\s*)?(\d{1,3})(?:(?:\s*[:.v]\s*|,?\s*(?:verses?|vv?\.)\s*|\s+)(\d{1,3})(?![\d:]))?/giu;
    let m;
    while ((m = re.exec(text))) {
      const again = i => { re.lastIndex = i; };
      const from = m.index, word = from + m[0].indexOf(m[2], (m[1] || '').length);
      if (from && L.test(text[from - 1])) { again(m[1] ? word : from + m[2].length); continue; }
      const name = m[2].toLowerCase().replace(/ /g, ''), n = m[1] ? NUMBERED[m[1].toLowerCase()] || m[1] : '';
      const find = k => all.find(b => bare(b) === k) || ABBR[k], es = !n && {juan: 'john', 'génesis': 'genesis', 'gén': 'genesis'}[name];
      const b = es || find(n + name);
      if (!b) { again(n ? word : from + m[2].length); continue; }
      let c = +m[3], v = +m[4] || 0, end = re.lastIndex;
      const apart = m[4] && !/[:.v]/i.test(m[0].slice(m[0].lastIndexOf(m[3], m[0].length - m[4].length - 1) + m[3].length));      // "john 3 16"
      const next = i => /^\s+\p{L}/u.test(text.slice(i));
      const big = i => /^,\d{3}(?!\d)/.test(text.slice(i));      // the 1 of "1,335" is no chapter or verse (Daniel 2026-12-28)
      if (!m[4] && big(end)) { again(end); continue; }
      if (apart && (next(end) || big(end))) { v = 0; end = from + m[0].length - m[4].length; while (/\s/.test(text[end - 1])) end--; }      // "John 3 1 Peter 2", "John 3 12 men"
      const small = m[2][0] === m[2][0].toLowerCase();
      if (small && !n && (WORDS.test(name) || (ALSO.test(name) && !v && next(end)))) { again(from + m[2].length); continue; }
      if (BOOKS[b][1] === 1 && !v) { v = c; c = 1; }
      if (!c || c > BOOKS[b][1]) { again(end); continue; }
      const to = (c, v) => es ? SPANISH[b][1] + '/' + c + '/' + (v ? '#' + v : '') : page(b, c, v);
      const tail = /^(?:[a-c](?!\p{L}))?(?:\s*[-–—]\s*\d{1,3}(?::\d{1,3})?(?!\d)(?:[a-c](?!\p{L}))?)?/u;
      end += tail.exec(text.slice(end))[0].length;
      out.push([from, end, to(c, v)]);
      // what follows in the same book: ", 18" and "; 4:2"
      for (let k; (k = /^(\s*(?:[,;&]|,?\s+and\s)\s*)(\d{1,3})(?::(\d{1,3}))?(?![\d:])/.exec(text.slice(end)));) {
        const at = end + k[1].length, stop = end + k[0].length;
        if (k[3] ? +k[2] > BOOKS[b][1] || !+k[2] : k[1].includes(';') || big(stop) || (next(stop) && !/^\s+(?:and|or|says?)\b/i.test(text.slice(stop)))) break;
        if (!k[3] && !v && +k[2] > BOOKS[b][1]) break;
        if (k[3]) { c = +k[2]; v = +k[3]; } else if (v) v = +k[2]; else c = +k[2];      // "Psalm 23, 24" are two chapters
        end = stop + tail.exec(text.slice(stop))[0].length;
        out.push([at, end, to(c, v)]);
      }
      again(end);
    }
    return out;
  }
  const search = q => ref(q) || 'search/?q=' + encodeURIComponent(q.trim());
  // Leave for another page of the site; what is here is not drawn meanwhile
  function go(to) { document.documentElement.style.visibility = 'hidden'; location.replace(ROOT + to); }

  // The bare address: the welcome page the first time it is opened on a device, the home page after that (Daniel 2026-12-22).
  // Back and refresh show the welcome page again if that is what it showed (kept with that entry in the browser's history).
  // "#welcome" always shows it, and so does "#~hl=...", words someone shared from it.
  function front() {
    const q = new URLSearchParams(location.search).get('q');   // the header's search box before December 2026
    if (q && q.trim()) return go(search(q));
    const h = location.hash.slice(1);
    if (h && !/^(welcome)?(~hl=|$)/.test(h)) return go(old(h) || 'home/');
    let known = false; try { known = localStorage.getItem('ghw-welcome'); } catch (e) {}
    if (!h && known && (history.state || {}).view !== 'welcome') return go('home/');
    try { localStorage.setItem('ghw-welcome', '1'); } catch (e) {}
    history.replaceState({view: 'welcome'}, '');
  }
  // The search page: a reference goes to its passage instead
  function passage() { const q = new URLSearchParams(location.search).get('q'), to = q && ref(q); if (to) go(to); }
  // An address that isn't there, typed by hand: /john/3/16, /psalm/23, /John/3
  function lost() {
    let p = location.pathname; try { p = decodeURIComponent(p); } catch (e) {}
    p = p.toLowerCase().split('/').filter(Boolean);
    const to = p.length && (ref(p.join(' ')) || old(p.join('-')));
    if (to && !/^(home|english|about)\//.test(to) && ROOT + to.split('#')[0] !== location.origin + location.pathname) go(to);
  }
  // The last chapter opened on this device (saved by app.js as "#john-3", or "#spanish/john-3" for a Spanish chapter)
  function last() {
    let h = ''; try { h = localStorage.getItem('ghw-last') || ''; } catch (e) {}
    const es = h.startsWith('#spanish/'), p = old(h.slice(es ? 9 : 1)), m = p && p.match(/^(.+)\/(\d+)\//);
    if (es) return m && SPANISH[m[1]] && {page: ROOT + SPANISH[m[1]][1] + '/' + m[2] + '/', name: SPANISH[m[1]][0] + ' ' + m[2]};
    return m && {page: ROOT + p, name: BOOKS[m[1]][0] + (BOOKS[m[1]][1] > 1 ? ' ' + m[2] : '')};
  }
  return {ROOT, BOOKS, page, ref, scope, mentions, front, passage, lost, last};
})();
