/* Contact form: remember which page a message was sent from, so the button
   on the "Message sent!" page goes back there instead of the home page.
   Kept only in this browser tab (sessionStorage). */
(function () {
  var KEY = "pt-sent-from";

  document.addEventListener("submit", function (ev) {
    if (!ev.target.matches("form.pt-contact")) return;
    var h1 = document.querySelector(".md-content h1");
    var title = h1 ? h1.cloneNode(true) : null;
    if (title) title.querySelectorAll(".headerlink").forEach(function (a) { a.remove(); });
    try {
      sessionStorage.setItem(KEY, JSON.stringify({
        path: location.pathname,
        title: title ? title.textContent.trim() : ""
      }));
    } catch (e) { /* storage blocked: the button keeps its normal link */ }
  });

  function setButton() {
    var button = document.querySelector("a.pt-back");
    if (!button) return;
    var from = null;
    try { from = JSON.parse(sessionStorage.getItem(KEY)); } catch (e) { return; }
    // Same-site paths only; the Contact page itself isn't worth going back to
    if (!from || !/^\/(?!\/)/.test(from.path) || /\/contact\/$/.test(from.path)) return;
    button.href = from.path;
    if (from.title) button.textContent = "Back to " + from.title;
  }

  if (window.document$) document$.subscribe(setButton);
  else document.addEventListener("DOMContentLoaded", setButton);
})();
