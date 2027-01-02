/* Added by holygods.org's copy of this page; not the work of the page's writers.
   The players on this page are bars that the site's own scripts draw and drive. A copy keeps none of a site's scripts, so the
   bars would do nothing. These lines do for each bar what the site's lines did: play and pause, show the time, jump to the
   place where the long bar is pressed, mute, and set the volume. The recordings play from where they always played. */
(function () {
  function clock(s) {
    if (isNaN(s)) return '00:00';
    return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(Math.floor(s % 60)).padStart(2, '0');
  }
  function marked(root, name, value) {          // the site marks its parts with attributes such as @click=toggle()
    return Array.prototype.filter.call(root.querySelectorAll('*'), function (e) { return e.getAttribute(name) === value; })[0];
  }
  function show(e, on) { if (e) e.style.display = on ? '' : 'none'; }
  function part(e, bar) { var r = bar.getBoundingClientRect(); return Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)); }

  Array.prototype.forEach.call(document.querySelectorAll('audio[x-ref="audio"]'), function (audio) {
    var box = audio.parentElement;
    var play = marked(box, '@click', 'toggle()'), mute = marked(box, '@click', 'toggleMute()');
    var long = marked(box, '@click', 'seek($event)'), loud = marked(box, '@click', 'setVolume($event)');
    var now = marked(box, 'x-text', 'formatTime(currentTime)'), whole = marked(box, 'x-text', 'formatTime(duration)');
    if (!play || !long) return;
    var faces = play.querySelectorAll('svg'), horns = mute ? mute.querySelectorAll('svg') : [];
    var volume = 1, muted = false;

    function draw() {
      var d = audio.duration, t = audio.currentTime, known = isFinite(d) && d > 0;
      show(faces[0], audio.paused); show(faces[1], !audio.paused);
      if (now) now.textContent = clock(t);
      if (whole && known) whole.textContent = clock(d);
      if (long.firstElementChild) long.firstElementChild.style.width = (known ? t / d * 100 : 0) + '%';
      show(horns[0], !muted && volume > 0.5); show(horns[1], !muted && volume > 0 && volume <= 0.5); show(horns[2], muted || volume === 0);
      if (loud && loud.firstElementChild) loud.firstElementChild.style.width = (muted ? 0 : volume * 100) + '%';
    }
    ['durationchange', 'timeupdate', 'play', 'pause'].forEach(function (n) { audio.addEventListener(n, draw); });
    audio.addEventListener('ended', function () { audio.currentTime = 0; draw(); });
    play.addEventListener('click', function () { if (audio.paused) audio.play(); else audio.pause(); });
    long.addEventListener('click', function (e) {
      if (isFinite(audio.duration)) { audio.currentTime = part(e, long) * audio.duration; draw(); }
    });
    if (loud) loud.addEventListener('click', function (e) {
      volume = part(e, loud); audio.volume = volume; muted = volume === 0; audio.muted = muted; draw();
    });
    if (mute) mute.addEventListener('click', function () { muted = !muted; audio.muted = muted; draw(); });
    draw();
  });
})();
