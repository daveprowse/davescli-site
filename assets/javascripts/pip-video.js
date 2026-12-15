(function () {
// Wrap any plain YouTube iframe (old Ghost embeds) in the pop-out markup
function wrapLooseVideos() {
  document
    .querySelectorAll('.md-content iframe[src*="youtube.com/embed"], .md-content iframe[src*="youtube-nocookie.com/embed"]')
    .forEach((iframe) => {
      if (iframe.closest(".video-lab-wrapper")) return;

      // Replace a sizing <div> that holds only this iframe; otherwise the iframe itself
      const parent = iframe.parentElement;
      const target = parent && parent.tagName === "DIV" && parent.children.length === 1 ? parent : iframe;

      ["width", "height", "frameborder", "style"].forEach((a) => iframe.removeAttribute(a));

      const wrapper = document.createElement("div");
      wrapper.className = "video-lab-wrapper";
      wrapper.innerHTML = `
        <div class="video-lab-toolbar">
          <button type="button" class="video-popout-btn">Pop out video</button>
        </div>
        <div class="video-frame-slot"></div>
      `;
      target.replaceWith(wrapper);
      wrapper.querySelector(".video-frame-slot").append(iframe);
    });
}

function initPopoutVideos() {
  wrapLooseVideos();
  document.querySelectorAll(".video-lab-wrapper").forEach((wrapper) => {
    if (wrapper.dataset.pipBound === "true") return;
    wrapper.dataset.pipBound = "true";

    const slot = wrapper.querySelector(".video-frame-slot");
    const btn = wrapper.querySelector(".video-popout-btn");
    if (!slot || !btn) return;

    // Build drag bar dynamically so Markdown stays simple
    const handle = document.createElement("div");
    handle.className = "video-drag-handle";
    handle.innerHTML = `
      <span>⋮⋮ Drag video</span>
      <button type="button" class="video-dock-mini">Dock</button>
    `;
    slot.prepend(handle);

    // Build top-left corner resize handle
    const resizeHandle = document.createElement("div");
    resizeHandle.className = "video-resize-handle";
    resizeHandle.title = "Drag to resize";
    slot.append(resizeHandle);

    const miniDockBtn = handle.querySelector(".video-dock-mini");

    function resetFloatingStyles() {
      slot.style.width = "";
      slot.style.left = "";
      slot.style.top = "";
      slot.style.right = "";
      slot.style.bottom = "";
    }

    function setPoppedOut(popped) {
      slot.classList.toggle("is-popped-out", popped);
      btn.textContent = popped ? "Dock video" : "Pop out video";
      if (!popped) {
        resetFloatingStyles();
      }
    }

    btn.addEventListener("click", () => {
      setPoppedOut(!slot.classList.contains("is-popped-out"));
    });

    miniDockBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      setPoppedOut(false);
    });

    // Pointer-based dragging (mouse + touch)
    let isDragging = false;
    let offsetX = 0;
    let offsetY = 0;

    handle.addEventListener("pointerdown", (e) => {
      if (e.target === miniDockBtn || e.target === resizeHandle) return;
      isDragging = true;
      slot.classList.add("is-dragging");

      const rect = slot.getBoundingClientRect();
      offsetX = e.clientX - rect.left;
      offsetY = e.clientY - rect.top;

      slot.style.width = `${rect.width}px`;
      slot.style.left = `${rect.left}px`;
      slot.style.top = `${rect.top}px`;
      slot.style.right = "auto";
      slot.style.bottom = "auto";

      handle.setPointerCapture(e.pointerId);
    });

    handle.addEventListener("pointermove", (e) => {
      if (!isDragging) return;
      const maxLeft = window.innerWidth - slot.offsetWidth;
      const maxTop = window.innerHeight - slot.offsetHeight;

      const nextLeft = Math.min(Math.max(0, e.clientX - offsetX), Math.max(0, maxLeft));
      const nextTop = Math.min(Math.max(0, e.clientY - offsetY), Math.max(0, maxTop));

      slot.style.left = `${nextLeft}px`;
      slot.style.top = `${nextTop}px`;
    });

    const stopDrag = () => {
      if (!isDragging) return;
      isDragging = false;
      slot.classList.remove("is-dragging");
    };

    handle.addEventListener("pointerup", stopDrag);
    handle.addEventListener("pointercancel", stopDrag);

    // Pointer-based top-left corner resizing (mouse + touch)
    let isResizing = false;
    let anchorRightX = 0;

    resizeHandle.addEventListener("pointerdown", (e) => {
      e.stopPropagation();
      isResizing = true;
      slot.classList.add("is-resizing");

      const rect = slot.getBoundingClientRect();
      anchorRightX = rect.right;

      // Pin bottom-right position so top-left resizes smoothly
      slot.style.right = `${window.innerWidth - rect.right}px`;
      slot.style.bottom = `${window.innerHeight - rect.bottom}px`;
      slot.style.left = "auto";
      slot.style.top = "auto";

      resizeHandle.setPointerCapture(e.pointerId);
    });

    resizeHandle.addEventListener("pointermove", (e) => {
      if (!isResizing) return;
      const minWidth = 280;
      const maxWidth = Math.max(minWidth, anchorRightX - 12);
      const nextWidth = Math.min(Math.max(minWidth, anchorRightX - e.clientX), maxWidth);

      slot.style.width = `${nextWidth}px`;
    });

    const stopResize = () => {
      if (!isResizing) return;
      isResizing = false;
      slot.classList.remove("is-resizing");
    };

    resizeHandle.addEventListener("pointerup", stopResize);
    resizeHandle.addEventListener("pointercancel", stopResize);
  });
}

if (typeof document$ !== "undefined") {
  document$.subscribe(initPopoutVideos);
} else {
  document.addEventListener("DOMContentLoaded", initPopoutVideos);
}
})();
