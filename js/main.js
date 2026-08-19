(function () {
  const yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());

  // Cached pages share HTML; keep CSRF tokens in sync with this browser's cookie.
  (function syncCsrfTokens() {
    const match = document.cookie.match(/(?:^|; )csrftoken=([^;]+)/);
    if (!match) return;
    const token = decodeURIComponent(match[1]);
    document.querySelectorAll("input[name=csrfmiddlewaretoken]").forEach(function (el) {
      el.value = token;
    });
  })();

  // Mobile navigation
  const toggle = document.getElementById("nav-toggle");
  const menu = document.getElementById("mobile-menu");
  const iconOpen = document.getElementById("nav-icon-open");
  const iconClose = document.getElementById("nav-icon-close");

  function setMenuOpen(open) {
    if (!toggle || !menu) return;
    if (open) {
      menu.classList.remove("hidden");
      menu.classList.add("is-open");
    } else {
      menu.classList.add("hidden");
      menu.classList.remove("is-open");
    }
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    if (iconOpen) iconOpen.classList.toggle("hidden", open);
    if (iconClose) iconClose.classList.toggle("hidden", !open);
  }

  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      const currentlyHidden = menu.classList.contains("hidden");
      setMenuOpen(currentlyHidden);
    });

    menu.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        setMenuOpen(false);
      });
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !menu.classList.contains("hidden")) {
        setMenuOpen(false);
        toggle.focus();
      }
    });
  }

  // Mark active nav link (Django paths)
  (function markActiveNav() {
    const path = location.pathname || "/";
    document.querySelectorAll("[data-nav]").forEach(function (link) {
      let href = link.getAttribute("href") || "";
      try {
        href = new URL(href, location.origin).pathname;
      } catch (e) {
        /* keep relative */
      }
      const exact = href === path;
      const prefix =
        href !== "/" &&
        (path === href ||
          path.startsWith(href.endsWith("/") ? href : href + "/"));
      if (exact || prefix) {
        link.classList.add(
          "text-accent",
          "font-bold",
          "bg-orange-50",
          "hover:bg-orange-50",
          "hover:text-accent"
        );
        link.classList.remove("text-slate-700", "hover:text-brand", "hover:bg-stone-100");
        link.setAttribute("aria-current", "page");
      }
    });
  })();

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

  // Testimonials / generic carousel
  (function initCarousels() {
    document.querySelectorAll("[data-carousel]").forEach(function (root) {
      const track = root.querySelector("[data-carousel-track]");
      const slides = Array.prototype.slice.call(
        root.querySelectorAll("[data-carousel-slide]")
      );
      if (!track || !slides.length) return;

      const id = root.id || "";
      const prevBtn =
        document.querySelector(
          '[data-carousel-prev][aria-controls="' + id + '"]'
        ) || root.querySelector("[data-carousel-prev]");
      const nextBtn =
        document.querySelector(
          '[data-carousel-next][aria-controls="' + id + '"]'
        ) || root.querySelector("[data-carousel-next]");
      const nav =
        (prevBtn && prevBtn.closest("[data-carousel-nav]")) ||
        root.querySelector("[data-carousel-nav]");
      const dotsWrap = root.querySelector("[data-carousel-dots]");
      const countEl = root.querySelector("[data-carousel-count]");
      const footer = root.querySelector("[data-carousel-footer]");
      const desktopView = parseInt(root.getAttribute("data-per-view") || "3", 10);
      const interval = parseInt(root.getAttribute("data-interval") || "7000", 10);
      const reduceMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
      ).matches;

      let index = 0;
      let view = 1;
      let pages = 1;
      let timer = null;
      let startX = 0;
      let dragging = false;

      function getView() {
        if (window.matchMedia("(min-width: 1024px)").matches) {
          return Math.min(desktopView, slides.length);
        }
        if (window.matchMedia("(min-width: 768px)").matches) {
          return Math.min(2, slides.length);
        }
        return 1;
      }

      function maxIndex() {
        return Math.max(0, slides.length - view);
      }

      function offsetFor(i) {
        const gap = parseFloat(getComputedStyle(track).gap) || 0;
        const width = slides[0].getBoundingClientRect().width;
        return i * (width + gap);
      }

      function syncDots() {
        if (!dotsWrap) return;
        dotsWrap.innerHTML = "";
        pages = maxIndex() + 1;
        if (pages <= 1) return;
        for (let i = 0; i < pages; i += 1) {
          const dot = document.createElement("button");
          dot.type = "button";
          dot.className = "t-carousel__dot" + (i === index ? " is-active" : "");
          dot.setAttribute("role", "tab");
          dot.setAttribute("aria-label", "Show reviews starting at " + (i + 1));
          dot.setAttribute("aria-selected", i === index ? "true" : "false");
          dot.tabIndex = i === index ? 0 : -1;
          dot.addEventListener("click", function () {
            goTo(i);
            start();
          });
          dotsWrap.appendChild(dot);
        }
      }

      function setControls(enabled) {
        if (nav) nav.classList.toggle("is-hidden", !enabled);
        if (footer) footer.classList.toggle("is-hidden", !enabled);
        if (prevBtn) prevBtn.disabled = !enabled;
        if (nextBtn) nextBtn.disabled = !enabled;
      }

      function goTo(i) {
        const max = maxIndex();
        if (max <= 0) {
          index = 0;
          track.style.transform = "translateX(0)";
          slides.forEach(function (slide) {
            slide.removeAttribute("aria-hidden");
          });
          setControls(false);
          if (countEl) countEl.textContent = "";
          return;
        }

        index = ((i % (max + 1)) + (max + 1)) % (max + 1);
        track.style.transform = "translateX(-" + offsetFor(index) + "px)";
        setControls(true);

        slides.forEach(function (slide, si) {
          const visible = si >= index && si < index + view;
          if (visible) slide.removeAttribute("aria-hidden");
          else slide.setAttribute("aria-hidden", "true");
        });

        if (dotsWrap) {
          Array.prototype.forEach.call(dotsWrap.children, function (dot, di) {
            const active = di === index;
            dot.classList.toggle("is-active", active);
            dot.setAttribute("aria-selected", active ? "true" : "false");
            dot.tabIndex = active ? 0 : -1;
          });
        }
        if (countEl) {
          countEl.textContent = index + 1 + " / " + (max + 1);
        }
      }

      function next() {
        goTo(index + 1);
      }

      function prev() {
        goTo(index - 1);
      }

      function stop() {
        if (timer) {
          clearInterval(timer);
          timer = null;
        }
      }

      function start() {
        if (reduceMotion || interval <= 0 || maxIndex() <= 0) return;
        stop();
        timer = setInterval(next, interval);
      }

      function layout() {
        view = getView();
        if (index > maxIndex()) index = maxIndex();
        syncDots();
        goTo(index);
      }

      if (prevBtn) {
        prevBtn.addEventListener("click", function () {
          prev();
          start();
        });
      }
      if (nextBtn) {
        nextBtn.addEventListener("click", function () {
          next();
          start();
        });
      }

      root.addEventListener("keydown", function (e) {
        if (e.key === "ArrowLeft") {
          e.preventDefault();
          prev();
          start();
        } else if (e.key === "ArrowRight") {
          e.preventDefault();
          next();
          start();
        }
      });

      root.addEventListener("pointerdown", function (e) {
        if (e.target.closest("button")) return;
        if (e.pointerType === "mouse" && e.button !== 0) return;
        dragging = true;
        startX = e.clientX;
        stop();
      });

      root.addEventListener("pointerup", function (e) {
        if (!dragging) return;
        dragging = false;
        const deltaX = e.clientX - startX;
        if (deltaX > 40) prev();
        else if (deltaX < -40) next();
        start();
      });

      root.addEventListener("pointercancel", function () {
        dragging = false;
        start();
      });

      const hoverRoot = root.closest("section") || root;
      hoverRoot.addEventListener("mouseenter", stop);
      hoverRoot.addEventListener("mouseleave", start);

      window.addEventListener("resize", function () {
        layout();
      });

      document.addEventListener("visibilitychange", function () {
        if (document.hidden) stop();
        else start();
      });

      layout();
      start();
    });
  })();

  // Smooth-scroll for same-page anchors (estimate forms, etc.)
  document.querySelectorAll('a[href^="#"]').forEach(function (link) {
    link.addEventListener("click", function (e) {
      const id = link.getAttribute("href");
      if (!id || id === "#") return;
      const target = document.querySelector(id);
      if (!target) return;
      e.preventDefault();
      target.scrollIntoView({ behavior: "smooth", block: "start" });
      // focus first input in target for keyboard users
      const field = target.querySelector("input, select, textarea, button, a");
      if (field) {
        try {
          field.focus({ preventScroll: true });
        } catch (err) {
          field.focus();
        }
      }
    });
  });
})();
