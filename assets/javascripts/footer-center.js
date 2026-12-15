// Centre the pinned support bar text under the post column.
// Tracks the column's position so it follows window resizes,
// the collapsible left nav, and instant page navigation.
(function () {
  const root = document.documentElement;

  function update() {
    const col = document.querySelector(".md-content__inner");
    if (!col) return;
    const r = col.getBoundingClientRect();
    root.style.setProperty("--pt-content-left", r.left + "px");
    root.style.setProperty("--pt-content-width", r.width + "px");
  }

  const ro = new ResizeObserver(update);

  function watch() {
    ro.disconnect();
    const content = document.querySelector(".md-content");
    if (content) ro.observe(content);
    ro.observe(document.body);
    update();
  }

  window.addEventListener("resize", update);
  new MutationObserver(update).observe(root, {
    attributes: true,
    attributeFilter: ["class"],
  });

  if (window.document$) {
    window.document$.subscribe(watch);
  } else {
    document.addEventListener("DOMContentLoaded", watch);
  }
})();
