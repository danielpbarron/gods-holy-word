// Plays the clip of a quote on the page itself (Daniel 2026-12-24). In the page's own HTML each quote only has a plain
// link: <a href="where it was said" data-clip="audio/its-words.mp3">, written by tools/play_clips.py. This script puts a
// play button before the quoted words, and only when the browser says that it can play the clips. So with scripts off, or in a
// browser that can't, a reader sees just the link. If a clip doesn't start after all, the buttons go away and the link is
// followed, as if there had been no button. Written in old-style JavaScript, so that old browsers get as far as asking.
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
    '@media (hover:hover){.clip button:hover .disc{fill:var(--acc)}.clip button:hover{color:var(--paper)}}' +
    '.clip .wait .sign{animation:clipwait 1s ease-in-out infinite alternate}@keyframes clipwait{to{opacity:.25}}' +
    '@media print{.clip button{display:none}}';
  document.head.appendChild(css);

  var PLAY = 'M9.3 7.2v9.6l7.8-4.8z', PAUSE = 'M8.4 7.6h2.7v8.8H8.4zM12.9 7.6h2.7v8.8h-2.7z';
  var now = null, timer = 0, frame = 0;   // the button whose clip is loaded, the wait for its start, the ring's next step

  function face(b, state) {               // '', 'wait' or 'play'
    b.className = state;
    b.querySelector('.sign').setAttribute('d', state === 'play' ? PAUSE : PLAY);
    b.setAttribute('aria-label', state ? 'Pause this clip' : 'Play this clip');
    b.title = state ? 'Pause' : 'Play here';
  }
  function ring(b, part) { var c = b.querySelector('.ring'); c.style.display = part ? '' : 'none'; c.style.strokeDashoffset = 100 - 100 * part; }
  function step() {
    cancelAnimationFrame(frame);
    if (!now || au.paused) return;
    if (au.duration > 0 && isFinite(au.duration)) ring(now, Math.min(1, au.currentTime / au.duration));
    frame = requestAnimationFrame(step);
  }
  function rest() { clearTimeout(timer); if (now) { face(now, ''); ring(now, 0); } now = null; }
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
    if (b !== now) { au.pause(); rest(); now = b; au.src = b.clipLink.getAttribute('data-clip'); start(); }
    else if (au.paused) start();
    else { clearTimeout(timer); au.pause(); }
  }
  au.addEventListener('playing', function () { clearTimeout(timer); if (now) face(now, 'play'); step(); });
  au.addEventListener('pause', function () { clearTimeout(timer); if (now) face(now, ''); });
  au.addEventListener('ended', rest);
  au.addEventListener('error', giveUp);

  Array.prototype.forEach.call(links, function (a) {
    var box = document.createElement('span'), b = document.createElement('button'), before = a.previousSibling;
    box.className = 'clip'; b.type = 'button'; b.clipLink = a;
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle class="disc" cx="12" cy="12" r="11"/><path class="sign"/><circle class="ring" cx="12" cy="12" r="11" pathLength="100"/></svg>';
    face(b, ''); ring(b, 0);
    b.addEventListener('click', function () { press(b); });
    box.appendChild(b);
    // a block quote's link is its source, at the end: the button goes to the start, before the words (Daniel 2026-12-27)
    var para = a.closest('blockquote') && a.closest('p,blockquote');
    if (para && para.querySelectorAll('a[data-clip]').length === 1) { box.className = 'clip first'; para.insertBefore(box, para.firstChild); }
    else {
      // before the quotation mark, and never parted from it at the end of a line
      if (before && before.nodeType === 3 && /["\u201c]$/.test(before.data)) box.appendChild(before.splitText(before.data.length - 1));
      a.parentNode.insertBefore(box, a);
      if (!/\s/.test(a.textContent)) box.appendChild(a);   // a one-word link ("listen") stays on the button's line
    }
    // a link that is only the clip itself plays it here too; a link to the source still goes there
    if (a.getAttribute('href') === a.getAttribute('data-clip')) a.addEventListener('click', function (e) {
      if (off || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
      e.preventDefault(); press(b);
    });
  });
})();
