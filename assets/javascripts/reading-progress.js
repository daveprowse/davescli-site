/* Reading progress bar along the bottom of the header, under the post column only
   (see reading-progress.css) */
(function () {
  var root = document.documentElement;
  var ticking = false;
  var observer = null;

  function update() {
    ticking = false;
    var max = root.scrollHeight - window.innerHeight;
    var p = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    root.style.setProperty("--pt-progress", p.toFixed(4));
    root.classList.toggle("pt-scrolled", window.scrollY > window.innerHeight);
  }

  function request() {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(update);
    }
  }

  /* Line the bar up with the post column */
  function place() {
    var header = document.querySelector(".md-header");
    var column = document.querySelector(".md-content");
    if (!header || !column) return;
    var h = header.getBoundingClientRect();
    var c = column.getBoundingClientRect();
    root.style.setProperty("--pt-progress-left", (c.left - h.left) + "px");
    root.style.setProperty("--pt-progress-width", c.width + "px");
  }

  function watchColumn() {
    var column = document.querySelector(".md-content");
    if (observer) observer.disconnect();
    if (column && "ResizeObserver" in window) {
      observer = new ResizeObserver(place);
      observer.observe(column);
    }
    place();
  }

  window.addEventListener("scroll", request, { passive: true });
  window.addEventListener("resize", function () { place(); request(); });

  /* The column can move without changing size (nav collapse, reading mode) */
  document.addEventListener("click", function () {
    setTimeout(place, 50);
    setTimeout(place, 450);
  });
  document.addEventListener("transitionend", place);

  /* Re-check after instant navigation loads a new page */
  if (typeof document$ !== "undefined") {
    document$.subscribe(function () { setTimeout(function () { watchColumn(); update(); }, 50); });
  } else {
    watchColumn();
    update();
  }
})();
