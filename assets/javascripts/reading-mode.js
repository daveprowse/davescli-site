// Full-screen reading toggle at the top of each post.
// Off by default. Hides the header, both side columns and the support bar
// so the post fills the window. Esc or the same button switches it back.
// Stays on while moving between posts in the same tab (sessionStorage).
(function () {
  const KEY = "pt-reading";
  const root = document.documentElement;
  const ICON_ON =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3H5a2 2 0 0 0-2 2v3m18 0V5a2 2 0 0 0-2-2h-3m0 18h3a2 2 0 0 0 2-2v-3M3 16v3a2 2 0 0 0 2 2h3"/></svg>';
  const ICON_OFF =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3v3a2 2 0 0 1-2 2H3m18 0h-3a2 2 0 0 1-2-2V3m0 18v-3a2 2 0 0 1 2-2h3M3 16h3a2 2 0 0 1 2 2v3"/></svg>';

  function isOn() {
    return root.classList.contains("pt-reading");
  }

  function render() {
    const btn = document.querySelector(".pt-reading-toggle");
    if (!btn) return;
    const on = isOn();
    btn.innerHTML = on ? ICON_OFF : ICON_ON;
    btn.title = on ? "Exit full screen (Esc)" : "Full screen";
    btn.setAttribute("aria-label", btn.title);
    btn.setAttribute("aria-pressed", String(on));
  }

  function set(on) {
    root.classList.toggle("pt-reading", on);
    try {
      sessionStorage.setItem(KEY, String(on));
    } catch (e) {}
    render();
    window.dispatchEvent(new Event("resize"));
  }

  try {
    root.classList.toggle("pt-reading", sessionStorage.getItem(KEY) === "true");
  } catch (e) {}

  function init() {
    const inner = document.querySelector(".md-content__inner");
    const isHome = document.querySelector(".pt-terminal");
    if (!inner || inner.querySelector(".pt-reading-toggle")) return render();
    if (isHome && !isOn()) return;
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "pt-reading-toggle";
    btn.addEventListener("click", () => set(!isOn()));
    inner.prepend(btn);
    render();
  }

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && isOn() && !document.querySelector(".md-search__input:focus")) set(false);
  });

  if (window.document$) {
    window.document$.subscribe(init);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
