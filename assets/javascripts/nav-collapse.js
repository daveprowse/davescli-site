// Collapsible left navigation column (open by default).
// The collapsed state lives on <html> so it survives instant navigation,
// and is remembered per browser in localStorage.
(function () {
  const KEY = "pt-nav-collapsed";
  const root = document.documentElement;

  function readState() {
    try {
      return localStorage.getItem(KEY) === "true";
    } catch (e) {
      return false;
    }
  }

  function saveState(collapsed) {
    try {
      localStorage.setItem(KEY, String(collapsed));
    } catch (e) {
      /* storage unavailable: state just won't persist */
    }
  }

  function render(btn) {
    const collapsed = root.classList.contains("pt-nav-collapsed");
    const label = collapsed ? "Expand" : "Collapse";
    btn.dataset.label = label;
    btn.setAttribute("aria-label", label + " navigation");
    btn.setAttribute("aria-expanded", String(!collapsed));
  }

  // Apply saved state as early as possible to avoid a flash of the sidebar
  root.classList.toggle("pt-nav-collapsed", readState());

  function initNavToggle() {
    let btn = document.querySelector(".pt-nav-toggle");
    if (!btn) {
      btn = document.createElement("button");
      btn.type = "button";
      btn.className = "pt-nav-toggle";
      // Double chevron pointing left; CSS rotates it when collapsed
      btn.innerHTML =
        '<svg viewBox="0 0 24 24" aria-hidden="true">' +
        '<path d="M11.4 6 5.4 12l6 6 1.4-1.4L8.2 12l4.6-4.6L11.4 6Zm6 0-6 6 6 6 1.4-1.4-4.6-4.6 4.6-4.6L17.4 6Z"/></svg>';
      btn.addEventListener("click", () => {
        const collapsed = !root.classList.contains("pt-nav-collapsed");
        root.classList.toggle("pt-nav-collapsed", collapsed);
        saveState(collapsed);
        render(btn);
      });
      document.body.appendChild(btn);
    }
    render(btn);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(initNavToggle);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initNavToggle);
  } else {
    initNavToggle();
  }
})();
