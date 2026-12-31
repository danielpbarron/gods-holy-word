// Plays the clip of a quote on the page itself (Daniel 2026-12-24). In the page's own HTML each quote only has a plain
// link: <a href="where it was said" data-clip="audio/its-words.mp3">, written by tools/play_clips.py. This script puts a
// play button before the quoted words, and only when the browser says that it can play the clips. So with scripts off, or in a
// browser that can't, a reader sees just the link. If a clip doesn't start after all, the buttons go away and the link is
// followed, as if there had been no button. Written in old-style JavaScript, so that old browsers get as far as asking.
// A longer clip, with the talk around a quote (Daniel 2026-12-28), says how long it is: data-len="48" is its seconds. When it
// has other quotes of the page in it, those have no button: data-in="audio/its-words.mp3" names the clip they are heard in,
// data-at="12.3 15.2" is where in it (also on the clip's own link). Each quote is marked in the text while it is being said.
// A block quote with no button says "in the clip above". The button itself only says the time, not how many quotes the clip
// has (Daniel 2026-12-29). A quote whose clip's button is under another heading, or has other clips between it and the quote,
// gets a button of its own for that same clip, and says "same clip as in section I": until 2026-12-29 it had a link to that
// section, and Daniel could not tell which button there was meant, and had to scroll all the way back to his place.
// A quote in a footnote plays in the footnote's pop-up as well as in the list of notes.
(function () {
  var links = document.querySelectorAll('a[data-clip]'), KEY = 'ghw-noclips', off = false, au;
  try { off = !!sessionStorage.getItem(KEY); } catch (e) {}
  if (off || !links.length || !window.Audio || !document.body.closest) return;
  try { au = new Audio(); } catch (e) { return; }
  if (!au.canPlayType || !au.canPlayType('audio/mpeg')) return;
  au.preload = 'none';

  var css = document.createElement('style');
  css.textContent = '.clip{white-space:nowrap}' +
    '.clip button{position:relative;display:inline-block;width:1.35em;height:1.35em;margin:0 .22em 0 0;padding:0;border:0;border-radius:50%;background:none;color:var(--acc);vertical-align:-.3em;cursor:pointer;-webkit-tap-highlight-color:transparent}' +
    '.clip.first button{margin-right:.4em}' +
    '.clip button::after{content:"";position:absolute;top:-9px;right:-7px;bottom:-9px;left:-7px}' +
    '.clip button:focus-visible{outline:2px solid var(--acc);outline-offset:2px}' +
    '.clip svg{display:block;width:100%;height:100%;overflow:visible}' +
    '.clip .disc{fill:var(--chip);stroke:var(--acc);stroke-width:1.6}.clip .sign{fill:currentColor}' +
    '.clip .ring{fill:none;stroke:var(--acc2);stroke-width:3.4;stroke-dasharray:100;stroke-dashoffset:100;transform:rotate(-90deg);transform-origin:50% 50%}' +
    '.clip.long button{width:auto;height:auto;white-space:nowrap;color:var(--acc);font:600 .78em/1.35 "Source Sans 3",sans-serif;letter-spacing:0;font-style:normal;vertical-align:.02em;margin-right:.5em}' +
    '.clip.long svg{display:inline-block;width:1.73em;height:1.73em;margin-right:.35em;vertical-align:-.52em}' +
    '.clipnote{font-style:normal;color:var(--mute);font-size:.86em}' +
    '.saying{background:var(--chip);box-shadow:0 0 0 .18em var(--chip);border-radius:.1em}' +
    '@media (hover:hover){.clip.long button:hover{color:var(--acc)}.clip.long button:hover .sign{fill:var(--paper)}.clip button:hover .disc{fill:var(--acc)}.clip button:hover{color:var(--paper)}}' +
    '.clip .wait .sign{animation:clipwait 1s ease-in-out infinite alternate}@keyframes clipwait{to{opacity:.25}}' +
    '@media print{.clip button{display:none}}';
  document.head.appendChild(css);

  var PLAY = 'M9.3 7.2v9.6l7.8-4.8z', PAUSE = 'M8.4 7.6h2.7v8.8H8.4zM12.9 7.6h2.7v8.8h-2.7z';
  var parts = {};   // clip -> [link of a quote in it, from, to]
  function each(list, f) { Array.prototype.forEach.call(list, f); }
  each(document.querySelectorAll('[data-at]'), function (a) {
    var at = a.getAttribute('data-at').split(' '), clip = a.getAttribute('data-in') || a.getAttribute('data-clip');
    (parts[clip] = parts[clip] || []).push([a.closest('blockquote') && a.closest('p') || a, +at[0], +at[1]]);
  });
  function saying(clip, t) {
    each((parts[clip] || []).concat(now && now.clipParts || []), function (p) { p[0].classList.toggle('saying', t >= p[1] - .15 && t < p[2] + .15); });
  }
  function time(a) {                      // how long a longer clip is: "0:48"
    var n = +a.getAttribute('data-len');
    return n ? Math.floor(n / 60) + ':' + ('0' + n % 60).slice(-2) : '';
  }
  var now = null, timer = 0, frame = 0;   // the button whose clip is loaded, the wait for its start, the ring's next step

  function face(b, state) {               // '', 'wait' or 'play'
    b.className = state;
    b.querySelector('.sign').setAttribute('d', state === 'play' ? PAUSE : PLAY);
    var more = b.clipTime ? ' (' + b.clipTime + ', with what was said around it)' : '';
    b.setAttribute('aria-label', (state ? 'Pause this clip' : 'Play this clip') + more);
    b.title = state ? 'Pause' : 'Play here' + more;
  }
  function ring(b, part) { var c = b.querySelector('.ring'); c.style.display = part ? '' : 'none'; c.style.strokeDashoffset = 100 - 100 * part; }
  function step() {
    cancelAnimationFrame(frame);
    if (!now || au.paused) return;
    if (!document.documentElement.contains(now)) { au.pause(); rest(); return; }   // its pop-up was closed
    if (au.duration > 0 && isFinite(au.duration)) ring(now, Math.min(1, au.currentTime / au.duration));
    saying(now.clipSrc, au.currentTime);
    frame = requestAnimationFrame(step);
  }
  function rest() { clearTimeout(timer); if (now) { face(now, ''); ring(now, 0); saying(now.clipSrc, -9); } now = null; }
  function giveUp() {
    if (!now) return;
    var link = now.clipLink;
    rest(); au.pause();
    if (navigator.onLine === false) return;   // no connection: the link would not open either
    try { sessionStorage.setItem(KEY, '1'); } catch (e) {}
    off = true;
    Array.prototype.forEach.call(document.querySelectorAll('.clip button'), function (b) { b.parentNode.removeChild(b); });
    location.href = link.href;
  }
  function start() {
    var b = now, going;
    face(b, 'wait');
    clearTimeout(timer); timer = setTimeout(giveUp, 12000);
    try { going = au.play(); } catch (e) { giveUp(); return; }
    if (going && going.then) going.then(null, function (e) { if (now === b && e.name !== 'AbortError') giveUp(); });
  }
  function press(b) {
    if (b !== now) { au.pause(); rest(); now = b; au.src = b.clipSrc; start(); }
    else if (au.paused) start();
    else { clearTimeout(timer); au.pause(); }
  }
  au.addEventListener('playing', function () { clearTimeout(timer); if (now) face(now, 'play'); step(); });
  au.addEventListener('pause', function () { clearTimeout(timer); if (now) face(now, ''); });
  au.addEventListener('ended', rest);
  au.addEventListener('error', giveUp);

  function button(a, lead) {             // a: the quote's link; lead: the link that names its clip (a itself, or the quote the clip was cut for)
    var box = document.createElement('span'), b = document.createElement('button'), before = a.previousSibling;
    box.className = 'clip'; b.type = 'button'; b.clipLink = a; b.clipSrc = lead.getAttribute('data-clip');
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle class="disc" cx="12" cy="12" r="11"/><path class="sign"/><circle class="ring" cx="12" cy="12" r="11" pathLength="100"/></svg>';
    b.clipTime = time(lead);
    if (b.clipTime) b.appendChild(document.createTextNode(b.clipTime));
    face(b, ''); ring(b, 0);
    b.addEventListener('click', function () { press(b); });
    box.appendChild(b);
    // a block quote's link is its source, at the end: the button goes to the start, before the words (Daniel 2026-12-27)
    var para = a.closest('blockquote') && a.closest('p,blockquote');
    if (para && para.querySelectorAll(a === lead ? 'a[data-clip]' : 'a[data-clip],a[data-in]').length === 1) { box.className = b.clipTime ? 'clip first long' : 'clip first'; para.insertBefore(box, para.firstChild); }
    else {
      // before the quotation mark, and never parted from it at the end of a line
      if (before && before.nodeType === 3 && /["\u201c]$/.test(before.data)) box.appendChild(before.splitText(before.data.length - 1));
      a.parentNode.insertBefore(box, a);
      if (b.clipTime) box.className = 'clip long';
      if (!/\s/.test(a.textContent)) box.appendChild(a);   // a one-word link ("listen") stays on the button's line
    }
    // a link that is only the clip itself plays it here too; a link to the source still goes there
    if (a.getAttribute('href') === b.clipSrc) a.addEventListener('click', function (e) {
      if (off || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
      e.preventDefault(); press(b);
    });
  }
  var owners = [];                       // the links that have a button
  each(links, function (a) { button(a, a); owners.push(a); });

  // A footnote's pop-up (app.js) shows a copy of the note, so a button in it is a copy too. It is made to work when it is
  // first pressed: it plays the clip of the link that follows it, and that quote is marked while it is said.
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.clip button'), box, a = null, lead = null, at;
    if (!b || b.clipLink || off) return;
    box = b.parentNode;
    each(box.parentNode.querySelectorAll('a[data-clip],a[data-in]'), function (l) { if (!a && (box.contains(l) || (box.compareDocumentPosition(l) & 4))) a = l; });
    if (!a) return;
    b.clipLink = a; b.clipSrc = a.getAttribute('data-clip') || a.getAttribute('data-in');
    each(links, function (l) { if (l.getAttribute('data-clip') === b.clipSrc) lead = l; });
    b.clipTime = time(lead || a);
    b.clipParts = [];                    // every quote of the copied note that is heard in this clip lights up there
    each(box.parentNode.querySelectorAll('[data-at]'), function (l) {
      at = l.getAttribute('data-at').split(' ');
      if ((l.getAttribute('data-in') || l.getAttribute('data-clip')) === b.clipSrc && at.length === 2) b.clipParts.push([l.closest('blockquote') && l.closest('p') || l, +at[0], +at[1]]);
    });
    press(b);
  });

  var heads = document.querySelectorAll('h2[id].sec');
  function section(el) { var h = null; each(heads, function (x) { if (x.compareDocumentPosition(el) & 4) h = x; }); return h; }
  each(document.querySelectorAll('[data-in]'), function (a) {
    var block = a.closest('blockquote'), lead = null, note = document.createElement('span'), after = a.nextSibling, at = a.parentNode, clip = a.getAttribute('data-in'), near = null, between = 0, h, num;
    each(links, function (l) { if (l.getAttribute('data-clip') === clip) lead = l; });
    if (!lead) return;
    // the nearest button above the quote that plays its clip, and how many other buttons lie between the two
    each(owners, function (o) {
      if ((o.compareDocumentPosition(a) & 4) && (o.getAttribute('data-clip') || o.getAttribute('data-in')) === clip && (!near || (near.compareDocumentPosition(o) & 4))) near = o;
    });
    each(owners, function (o) { if (near && (near.compareDocumentPosition(o) & 4) && (o.compareDocumentPosition(a) & 4)) between++; });
    if (near && !between && section(near) === section(a)) {
      if (!block) return;
      note.appendChild(document.createTextNode('in the clip above'));
    } else {
      h = section(lead); num = h && /^\s*([IVXL]+)\./.exec(h.textContent);
      note.appendChild(document.createTextNode('same clip as ' + (h === section(a) ? 'above' : num ? 'in section ' + num[1] : 'at the top')));
      button(a, lead); owners.push(a);
    }
    note.className = 'clipnote';
    if (block) { note.insertBefore(document.createTextNode(', '), note.firstChild); at.insertBefore(note, after); return; }
    // in a sentence: after the closing quotation mark
    note.insertBefore(document.createTextNode(' ('), note.firstChild); note.appendChild(document.createTextNode(')'));
    if (after && after.nodeType === 3) { num = /^[^\s"\u201d]*["\u201d]/.exec(after.data); if (num) after = after.splitText(num[0].length); }
    at.insertBefore(note, after);
  });
})();
