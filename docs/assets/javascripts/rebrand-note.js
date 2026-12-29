// "davescli.com is now Dave's CLI" note that slides in on whichever page
// a visitor opens first.
// Desktop: above the left nav, between the logo and the first category.
// Phones, tablets, a collapsed nav and full-screen reading: bottom left corner,
// so it is on screen even when a link jumps partway down the page.
// Each browser sees it on one page only: it goes away when the visitor opens
// another page, or right away with the X.
(function () {
  const TITLE = "davescli.com is now Dave's\u00a0CLI"; // \u00a0 keeps "Dave's CLI" on one line
  const TEXT = "More labs, less blog!";
  const LAST_DAY = "2027-03-31"; // not shown after this day
  const DELAY = 3000; // milliseconds before it slides in

  const KEY = "pt-rebrand-note-seen";
  const root = document.documentElement;
  const desktop = window.matchMedia("(min-width: 76.25em)");
  let note = null;
  let timer = 0;
  let done = alreadySeen() || new Date() > new Date(LAST_DAY + "T23:59:59");

  function alreadySeen() {
    try {
      return localStorage.getItem(KEY) === "true";
    } catch (e) {
      return false;
    }
  }

  function markSeen() {
    try {
      localStorage.setItem(KEY, "true");
    } catch (e) {
      /* storage unavailable: the note just shows again next time */
    }
  }

  function add(parent, tag, className, text) {
    const el = document.createElement(tag);
    el.className = className;
    if (text) el.textContent = text;
    parent.appendChild(el);
    return el;
  }

  function build() {
    note = document.createElement("aside");
    note.className = "pt-rebrand";
    note.setAttribute("aria-label", "Site news");
    const box = add(add(note, "div", "pt-rebrand__clip"), "div", "pt-rebrand__box");
    add(box, "strong", "pt-rebrand__title", TITLE);
    add(box, "span", "pt-rebrand__text", TEXT);
    const close = add(box, "button", "pt-rebrand__close", "\u00d7");
    close.type = "button";
    close.setAttribute("aria-label", "Close this message");
    close.addEventListener("click", () => {
      done = true;
      note.classList.remove("is-open");
      setTimeout(() => note.remove(), 500);
    });
  }

  // Put the note where it can be seen
  function place() {
    if (done || !note) return;
    const nav = document.querySelector(".md-sidebar--primary:not([hidden])");
    const inNav = nav && desktop.matches &&
      !root.classList.contains("pt-nav-collapsed") &&
      !root.classList.contains("pt-reading");
    const parent = inNav ? nav : document.body;
    note.classList.toggle("pt-rebrand--corner", !inNav);
    if (note.parentElement !== parent) parent.prepend(note);
  }

  function open() {
    if (done) return;
    note.classList.add("is-open");
    markSeen();
  }

  // Runs on the first page and again each time another page opens
  function start() {
    if (done) return;
    if (note && note.classList.contains("is-open")) {
      done = true;
      note.remove();
      return;
    }
    if (!note) build();
    place();
    // Left before it slid in? Start the wait again on the new page.
    // Animation frames hold it until the tab is actually being looked at.
    clearTimeout(timer);
    timer = setTimeout(() => requestAnimationFrame(open), DELAY);
  }

  desktop.addEventListener("change", place);
  new MutationObserver(place).observe(root, { attributeFilter: ["class"] });

  if (typeof document$ !== "undefined") {
    document$.subscribe(start);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
