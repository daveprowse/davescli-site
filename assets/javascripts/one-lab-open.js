/* Opening a lab closes any other open lab on the page.
   Works on the boxes made by extensions/repo_labs.py (class pt-repo-lab).
   Boxes inside a lab, such as scripts, are left alone. */
(function () {
  // "toggle" doesn't bubble, so listen in the capture phase
  document.addEventListener("toggle", function (ev) {
    var lab = ev.target;
    if (!lab.open || !lab.matches || !lab.matches("details.pt-repo-lab")) return;

    var others = document.querySelectorAll("details.pt-repo-lab[open]");
    if (others.length < 2) return;

    // Closing a long lab above would pull the page up, so put the new one
    // back where it was on the screen
    var before = lab.getBoundingClientRect().top;
    others.forEach(function (other) { if (other !== lab) other.open = false; });
    var moved = lab.getBoundingClientRect().top - before;
    if (moved) window.scrollBy({ top: moved, behavior: "instant" });
  }, true);
})();
