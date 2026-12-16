/* Tux steps out of a little door, waddles across the header above the post column,
   says something, then waddles back home and the door closes.
   5 minutes on the site: "More fish?"   Every 25 minutes: pomodoro break reminder.
   Timing survives page changes within the tab (sessionStorage).
   Test it right away in the browser console: tux("fish") or tux("break") */
(function () {
  var FISH_AT = 5 * 60 * 1000;
  var BREAK_EVERY = 25 * 60 * 1000;
  var FISH_LINES = ["More fish?", "Got any fish?", "Fish break?"];
  var BREAK_LINE = "Take a break, my friend!";

  var script = document.currentScript;
  var imgSrc = script ? script.src.replace(/javascripts\/tux\.js.*$/, "images/tux.webp") : "";
  var store;
  try {
    store = window.sessionStorage;
    store.getItem("pt-tux-active");
  } catch {
    return; // storage blocked: no Tux
  }
  var busy = false;

  

  function lane() {
    var header = document.querySelector(".md-header");
    var column = document.querySelector(".md-content");
    if (!header || !column) return null;
    var el = header.querySelector(".pt-tux-lane");
    if (!el) {
      el = document.createElement("div");
      el.className = "pt-tux-lane";
      el.setAttribute("aria-hidden", "true");
      el.innerHTML =
        '<div class="pt-tux-door"><div class="pt-tux-door-panel"></div></div>' +
        '<div class="pt-tux"><img alt="" src="' + imgSrc + '"><span class="pt-tux-say"></span></div>';
      header.appendChild(el);
    }
    var h = header.getBoundingClientRect();
    var c = column.getBoundingClientRect();
    /* Start at the post column, but never on top of the logo */
    var logo = header.querySelector(".md-logo");
    var start = c.left;
    if (logo) start = Math.max(start, logo.getBoundingClientRect().right + 12);
    var width = c.right - start;
    el.style.left = (start - h.left) + "px";
    el.style.width = width + "px";
    return width >= 320 ? el : null;
  }

  function wait(ms) {
    return new Promise(function (done) { setTimeout(done, ms); });
  }

  function move(tux, from, to, ms, fade) {
    var a = { transform: "translateX(" + from + "px)" };
    var b = { transform: "translateX(" + to + "px)" };
    if (fade === "in") { a.opacity = 0; b.opacity = 1; }
    if (fade === "out") { a.opacity = 1; b.opacity = 0; }
    var anim = tux.animate([a, b], { duration: ms, easing: "linear", fill: "forwards" });
    return new Promise(function (done) { anim.onfinish = done; });
  }

  async function walk(text) {
    var el = lane();
    if (!el || busy) return false;
    busy = true;
    var door = el.querySelector(".pt-tux-door");
    var tux = el.querySelector(".pt-tux");
    var say = el.querySelector(".pt-tux-say");
    say.textContent = text;

    var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var speed = calm ? 0 : 1;
    var rem = parseFloat(getComputedStyle(document.documentElement).fontSize);
    var inside = door.offsetLeft;
    var step = inside + 1.6 * rem;
    var stop = Math.max(Math.round(el.clientWidth * 0.12), step + 3 * rem);
    var walkMs = speed * Math.max(1500, (stop - step) * 9);

    door.classList.add("is-there");
    await wait(400 * speed);
    door.classList.add("is-open");
    await wait(500 * speed);

    tux.classList.add("is-walking");
    await move(tux, inside, step, 700 * speed, "in");
    await move(tux, step, stop, walkMs);
    tux.classList.remove("is-walking");
    tux.classList.add("is-talking");
    await wait(5000);
    tux.classList.remove("is-talking");
    await wait(300);

    tux.classList.add("is-walking");
    await move(tux, stop, step, walkMs);
    await move(tux, step, inside, 700 * speed, "out");
    tux.classList.remove("is-walking");

    door.classList.remove("is-open");
    await wait(600 * speed);
    door.classList.remove("is-there");
    await wait(400 * speed);
    tux.getAnimations().forEach(function (a) { a.cancel(); });
    busy = false;
    return true;
  }

    /* Count only time the page is actually on screen, so a tab left in the
     background (or restored later) doesn't fire both walks back to back. */
    var TICK = 10000;
    var GAP = 2 * 60 * 1000; // at least 2 minutes between walks
    function check() {
      var now = Date.now();
      var last = Number(store.getItem("pt-tux-seen") || now);
      store.setItem("pt-tux-seen", String(now));
      if (document.hidden) return;
      var active = Number(store.getItem("pt-tux-active") || 0) + Math.min(Math.max(now - last, 0), TICK + 5000);
      store.setItem("pt-tux-active", String(active));
      if (busy || now - Number(store.getItem("pt-tux-last") || 0) < GAP) return;
      var breaks = active < BREAK_EVERY ? 0 : Math.floor((active - BREAK_EVERY) / (30 * 60 * 1000)) + 1;
      var say = null;
      if (breaks > Number(store.getItem("pt-tux-breaks") || 0)) {
        if (lane()) { store.setItem("pt-tux-breaks", String(breaks)); say = BREAK_LINE; }
      } else if (active >= FISH_AT && !store.getItem("pt-tux-fish")) {
        if (active > BREAK_EVERY - GAP) store.setItem("pt-tux-fish", "1"); // too close to a break: skip
        else if (lane()) { store.setItem("pt-tux-fish", "1"); say = FISH_LINES[Math.floor(Math.random() * FISH_LINES.length)]; }
      }
      if (say) { store.setItem("pt-tux-last", String(now)); walk(say); }
    }
    
  /* Follow the post column when the nav collapses or the window resizes */
  function relane() {
    if (document.querySelector(".pt-tux-lane")) lane();
  }
  window.addEventListener("resize", relane);
  document.addEventListener("click", function () {
    setTimeout(relane, 50);
    setTimeout(relane, 450);
  });
  document.addEventListener("transitionend", relane);

  setInterval(check, 10000);
  document.addEventListener("visibilitychange", check);

      /* Test from the browser console: tux("fish") or tux("break") */
  window.tux = function (what) { walk(what === "break" ? BREAK_LINE : FISH_LINES[0]); };
})();
