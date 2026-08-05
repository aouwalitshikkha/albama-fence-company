(function () {
  const yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());

  const toggle = document.getElementById("nav-toggle");
  const menu = document.getElementById("mobile-menu");
  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      const open = menu.classList.toggle("hidden") === false;
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // Mark active nav link (Django path URLs, e.g. /about/, /blog/)
  (function markActiveNav() {
    let path = location.pathname || "/";
    if (path.length > 1 && path.endsWith("/")) {
      /* keep trailing slash */
    }
    document.querySelectorAll("[data-nav]").forEach(function (link) {
      let href = link.getAttribute("href") || "";
      try {
        href = new URL(href, location.origin).pathname;
      } catch (e) {
        /* keep relative */
      }
      const exact = href === path;
      const prefix =
        href !== "/" && (path === href || path.startsWith(href.endsWith("/") ? href : href + "/"));
      if (exact || prefix) {
        link.classList.add("text-orange-500", "font-semibold");
        link.classList.remove("text-slate-700");
      }
    });
  })();

  // Demo form handler
  document.querySelectorAll("[data-demo-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      const note = form.querySelector("[data-form-note]");
      if (note) {
        note.classList.remove("hidden");
        note.textContent =
          "Thanks! This is a demo form — no data was sent. Connect a backend later.";
      }
      form.reset();
    });
  });

  // Service areas city search
  (function initAreasSearch() {
    const input = document.getElementById("areas-search");
    const items = document.querySelectorAll("[data-area-item]");
    const empty = document.getElementById("areas-empty");
    const countEl = document.getElementById("areas-count");
    if (!input || !items.length) return;

    function filter() {
      const q = (input.value || "").trim().toLowerCase();
      let visible = 0;
      items.forEach(function (el) {
        const name = (el.getAttribute("data-area-name") || "").toLowerCase();
        const show = !q || name.indexOf(q) !== -1;
        el.classList.toggle("hidden", !show);
        if (show) visible += 1;
      });
      if (empty) empty.classList.toggle("hidden", visible > 0);
      if (countEl) {
        countEl.textContent =
          visible === items.length
            ? items.length + " cities"
            : visible + " of " + items.length;
      }
    }

    input.addEventListener("input", filter);
    filter();
  })();

  // Gallery lightbox
  (function initGalleryLightbox() {
    const items = Array.prototype.slice.call(
      document.querySelectorAll("[data-gallery-item]")
    );
    if (!items.length) return;

    const lightbox = document.getElementById("gallery-lightbox");
    if (!lightbox) return;

    const stage = lightbox.querySelector("[data-lightbox-stage]");
    const titleEl = lightbox.querySelector("[data-lightbox-title]");
    const captionEl = lightbox.querySelector("[data-lightbox-caption]");
    const counterEl = lightbox.querySelector("[data-lightbox-counter]");
    const btnClose = lightbox.querySelector("[data-lightbox-close]");
    const btnPrev = lightbox.querySelector("[data-lightbox-prev]");
    const btnNext = lightbox.querySelector("[data-lightbox-next]");

    let index = 0;

    function getItemData(el) {
      const img = el.querySelector("img");
      const ph = el.querySelector(".ph-img");
      const title =
        el.getAttribute("data-title") ||
        (el.querySelector("[data-gallery-title]") &&
          el.querySelector("[data-gallery-title]").textContent.trim()) ||
        (img && img.getAttribute("alt")) ||
        "";
      const caption =
        el.getAttribute("data-caption") ||
        (el.querySelector("[data-gallery-caption]") &&
          el.querySelector("[data-gallery-caption]").textContent.trim()) ||
        "";
      const fullSrc =
        el.getAttribute("data-full-src") ||
        (img && (img.getAttribute("data-full-src") || img.getAttribute("src"))) ||
        "";
      const label =
        el.getAttribute("data-label") ||
        (ph && ph.getAttribute("data-label")) ||
        "Project photo";

      return { title: title, caption: caption, fullSrc: fullSrc, label: label };
    }

    function render() {
      const data = getItemData(items[index]);
      stage.innerHTML = "";

      if (data.fullSrc) {
        const image = document.createElement("img");
        image.src = data.fullSrc;
        image.alt = data.title || "Gallery image";
        stage.appendChild(image);
      } else {
        const ph = document.createElement("div");
        ph.className = "ph-img lightbox__placeholder";
        ph.setAttribute("data-label", data.label);
        stage.appendChild(ph);
      }

      if (titleEl) titleEl.textContent = data.title || "Project photo";
      if (captionEl) {
        captionEl.textContent = data.caption || "";
        captionEl.style.display = data.caption ? "" : "none";
      }
      if (counterEl) {
        counterEl.textContent = index + 1 + " / " + items.length;
      }
    }

    function open(i) {
      index = i;
      render();
      lightbox.classList.add("is-open");
      lightbox.setAttribute("aria-hidden", "false");
      document.body.classList.add("lightbox-open");
      if (btnClose) btnClose.focus();
    }

    function close() {
      lightbox.classList.remove("is-open");
      lightbox.setAttribute("aria-hidden", "true");
      document.body.classList.remove("lightbox-open");
    }

    function prev() {
      index = (index - 1 + items.length) % items.length;
      render();
    }

    function next() {
      index = (index + 1) % items.length;
      render();
    }

    items.forEach(function (el, i) {
      el.setAttribute("role", "button");
      el.setAttribute("tabindex", "0");
      el.setAttribute("aria-haspopup", "dialog");

      el.addEventListener("click", function () {
        open(i);
      });

      el.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          open(i);
        }
      });
    });

    if (btnClose) btnClose.addEventListener("click", close);
    if (btnPrev) btnPrev.addEventListener("click", prev);
    if (btnNext) btnNext.addEventListener("click", next);

    lightbox.addEventListener("click", function (e) {
      if (e.target === lightbox) close();
    });

    document.addEventListener("keydown", function (e) {
      if (!lightbox.classList.contains("is-open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") prev();
      if (e.key === "ArrowRight") next();
    });
  })();
})();
