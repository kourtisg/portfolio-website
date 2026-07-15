/* Portfolio interactions — vanilla JS, no libraries. */
(function () {
  "use strict";

  var html = document.documentElement;
  html.classList.add("js"); // gates the reveal animations (content stays visible without JS)

  var reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Theme toggle (persisted) ---------- */
  var stored = null;
  try { stored = localStorage.getItem("theme"); } catch (e) { /* private mode */ }
  if (stored === "light" || stored === "dark") {
    html.dataset.theme = stored;
  } else if (window.matchMedia("(prefers-color-scheme: light)").matches) {
    html.dataset.theme = "light";
  }

  var themeToggle = document.getElementById("theme-toggle");
  if (themeToggle) {
    themeToggle.addEventListener("click", function () {
      var next = html.dataset.theme === "dark" ? "light" : "dark";
      html.dataset.theme = next;
      try { localStorage.setItem("theme", next); } catch (e) { /* ignore */ }
    });
  }

  /* ---------- Mobile navigation ---------- */
  var navToggle = document.getElementById("nav-toggle");
  var navMenu = document.getElementById("nav-menu");
  if (navToggle && navMenu) {
    navToggle.addEventListener("click", function () {
      var open = navMenu.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    navMenu.addEventListener("click", function (event) {
      if (event.target.tagName === "A") {
        navMenu.classList.remove("open");
        navToggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* ---------- Scroll progress bar ---------- */
  var scrollBar = document.getElementById("scroll-bar");
  if (scrollBar) {
    var onScroll = function () {
      var doc = document.documentElement;
      var max = doc.scrollHeight - doc.clientHeight;
      scrollBar.style.width = max > 0 ? (100 * doc.scrollTop / max) + "%" : "0";
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Reveal on scroll ---------- */
  var revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reducedMotion) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });

    revealEls.forEach(function (el) { observer.observe(el); });

    // Safety net: anything already inside the viewport shows immediately, without
    // waiting for the first observer callback (covers first paint, mid-page anchors
    // and environments where the viewport is sized late).
    var revealInViewport = function () {
      revealEls.forEach(function (el) {
        if (el.classList.contains("visible")) { return; }
        var rect = el.getBoundingClientRect();
        if (rect.top < window.innerHeight && rect.bottom > 0) {
          el.classList.add("visible");
          observer.unobserve(el);
        }
      });
    };
    revealInViewport();
    window.addEventListener("load", revealInViewport);
    window.addEventListener("resize", revealInViewport, { passive: true });
    setTimeout(revealInViewport, 900);
  } else {
    revealEls.forEach(function (el) { el.classList.add("visible"); });
  }

  /* ---------- Hero role rotator (typewriter) ---------- */
  var rotator = document.getElementById("rotator");
  if (rotator) {
    var roles = [];
    try { roles = JSON.parse(rotator.dataset.roles || "[]"); } catch (e) { /* keep [] */ }

    if (roles.length > 1 && !reducedMotion) {
      var roleIndex = 0;
      var charIndex = roles[0].length;
      var deleting = true;

      var tick = function () {
        var word = roles[roleIndex];
        if (deleting) {
          charIndex -= 1;
          rotator.textContent = word.slice(0, charIndex);
          if (charIndex === 0) {
            deleting = false;
            roleIndex = (roleIndex + 1) % roles.length;
            setTimeout(tick, 350);
            return;
          }
          setTimeout(tick, 38);
        } else {
          word = roles[roleIndex];
          charIndex += 1;
          rotator.textContent = word.slice(0, charIndex);
          if (charIndex === word.length) {
            deleting = true;
            setTimeout(tick, 2200);
            return;
          }
          setTimeout(tick, 65);
        }
      };
      setTimeout(tick, 2200);
    }
  }

  /* ---------- Contact form character counter ---------- */
  var message = document.getElementById("message");
  var charCount = document.getElementById("char-count");
  if (message && charCount) {
    var updateCount = function () {
      charCount.textContent = message.value.length + "/2000";
    };
    message.addEventListener("input", updateCount);
    updateCount();
  }
})();
