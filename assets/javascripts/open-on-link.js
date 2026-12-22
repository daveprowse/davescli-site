/* Open a collapsed box when a link points at it.
   Works for appendices (lab_appendices.py) and lab scripts (lab_scripts.py):
   the heading sits just above its collapsed box, so a link to the heading
   opens the box right below it. A link to anything inside a closed box
   opens that box (and any boxes around it) too. */
(function () {
  function openFor(hash) {
    if (!hash || hash.length < 2) return;
    var id;
    try { id = decodeURIComponent(hash.slice(1)); } catch (e) { return; }
    var target = document.getElementById(id);
    if (!target) return;

    var opened = false;
    // Boxes around the target
    for (var el = target.parentElement; el; el = el.parentElement) {
      if (el.tagName === "DETAILS" && !el.open) { el.open = true; opened = true; }
    }
    // The box right under a heading
    if (/^H[1-6]$/.test(target.tagName)) {
      var next = target.nextElementSibling;
      if (next && next.tagName === "DETAILS" && !next.open) { next.open = true; opened = true; }
    }
    if (opened) target.scrollIntoView();
  }

  function onHash() { openFor(window.location.hash); }

  window.addEventListener("hashchange", onHash);
  // Same-page links to the current hash don't fire hashchange
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href*="#"]');
    if (!a || a.origin !== window.location.origin || a.pathname !== window.location.pathname) return;
    setTimeout(function () { openFor(a.hash); }, 0);
  });

  // First load and every page change with navigation.instant
  if (window.document$ && window.document$.subscribe) {
    window.document$.subscribe(function () { setTimeout(onHash, 0); });
  } else {
    document.addEventListener("DOMContentLoaded", onHash);
  }
})();
