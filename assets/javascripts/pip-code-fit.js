/* While a video is popped out, narrow only the code blocks it covers so
   their right end (and copy button) stays visible beside the video.
   Blocks go back to full width when they scroll past it or on dock. */
(() => {
  const GAP = 8; // px between a code block and the video
  const MIN_REM = 16; // never narrow a code block below this
  let queued = false;

  function fit() {
    queued = false;
    const slot = document.querySelector(".video-frame-slot.is-popped-out");
    const v = slot ? slot.getBoundingClientRect() : null;
    document.querySelectorAll(".md-typeset pre").forEach((pre) => {
      let want = "";
      if (v) {
        // Measure the block's full width, ignoring any narrowing we applied
        const r = pre.getBoundingClientRect();
        const full = pre.parentElement.getBoundingClientRect().right;
        const covered =
          r.bottom > v.top && r.top < v.bottom && full > v.left - GAP && r.left < v.right;
        if (covered) {
          const min = MIN_REM * parseFloat(getComputedStyle(document.documentElement).fontSize);
          want = `${Math.max(min, Math.floor(v.left - GAP - r.left))}px`;
        }
      }
      // Only write on change, so our own edits don't retrigger the observer
      if (pre.style.maxWidth !== want) pre.style.maxWidth = want;
    });
  }

  function queue() {
    if (!queued) {
      queued = true;
      requestAnimationFrame(fit);
    }
  }

  window.addEventListener("scroll", queue, { passive: true });
  window.addEventListener("resize", queue);
  // Pop out, dock, drag and resize all change the video's class or style
  new MutationObserver(queue).observe(document.body, {
    subtree: true,
    attributes: true,
    attributeFilter: ["class", "style"],
  });
})();
