/* Remembers the last page a reader visited inside a category, so the button
   on the "Message sent!" page (class pt-back) goes back there instead of the
   home page. Kept in this browser only, and ignored after two hours. */
(function () {
  var KEY = "pt-last-page";
  var MAX_AGE = 2 * 60 * 60 * 1000;

  function remember() {
    // Category pages look like /Hands-On-Linux/start-here/. Home, Contact and
    // other single pages aren't inside a category, so they are skipped.
    if (!/^\/[^\/]+\/[^\/]+\//.test(location.pathname)) return;
    var h1 = document.querySelector(".md-content h1");
    if (!h1) return;
    h1 = h1.cloneNode(true);
    h1.querySelectorAll(".headerlink, button").forEach(function (el) { el.remove(); });
    localStorage.setItem(KEY, JSON.stringify({
      path: location.pathname, title: h1.textContent.trim(), time: Date.now()
    }));
  }

  function setButton(button) {
    var last = JSON.parse(localStorage.getItem(KEY));
    if (!last || Date.now() - last.time > MAX_AGE) return;
    if (!/^\/[^\/]/.test(last.path)) return;   // paths on this site only
    button.href = last.path;
    if (last.title) button.textContent = "Back to " + last.title;
  }

  function run() {
    try {
      var button = document.querySelector("a.pt-back");
      if (button) setButton(button); else remember();
    } catch (e) { /* storage blocked: the button keeps its normal link */ }
  }

  if (window.document$) document$.subscribe(run);
  else document.addEventListener("DOMContentLoaded", run);
})();
