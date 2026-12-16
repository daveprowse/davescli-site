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
    placeToggle();
  }

    // Push the toggle down by however much of the announcement bar is on
  // screen (shrinks as the bar scrolls away, 0 once it is dismissed).
  function placeToggle() {
    const banner = document.querySelector("[data-md-component=announce]");
    const offset = banner ? Math.max(0, banner.getBoundingClientRect().bottom) : 0;
    root.style.setProperty("--pt-banner-offset", offset + "px");
  }

  window.addEventListener("scroll", placeToggle, { passive: true });
  window.addEventListener("resize", placeToggle);
  document.addEventListener("click", (e) => {
    if (e.target.closest(".md-banner__button")) requestAnimationFrame(placeToggle);
  });

    // The theme scrolls the left nav so the current page sits in the middle.
  // Instead, put the current page's category at the top of the nav, while
  // still keeping the current page itself in view.
  function scrollNavToCategory() {
    const link = document.querySelector(
      ".md-sidebar--primary .md-nav__link--active[href]");
    if (!link || !link.clientHeight) return;
    const wrap = link.closest(".md-sidebar__scrollwrap");
    const category = link.closest(
      ".md-nav--primary > .md-nav__list > .md-nav__item");
    if (!wrap || !category) return;
    const wrapTop = wrap.getBoundingClientRect().top - wrap.scrollTop;
    const catTop = category.getBoundingClientRect().top - wrapTop;
    const linkBottom = link.getBoundingClientRect().bottom - wrapTop;
    const room = wrap.clientHeight - 48;
    wrap.scrollTop = linkBottom - catTop > room ? linkBottom - room : catTop;
  }

  // Run after the theme's own scroll, which waits for the next frame
  function placeNav() {
    requestAnimationFrame(() => requestAnimationFrame(scrollNavToCategory));
    setTimeout(scrollNavToCategory, 150);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(placeNav);
  } else {
    window.addEventListener("load", placeNav);
  }



  if (typeof document$ !== "undefined") {
    document$.subscribe(initNavToggle);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initNavToggle);
  } else {
    initNavToggle();
  }
})();
