/**
 * CipherMind — shared site chrome for index.html and report.html.
 * Applies static i18n, localises the brand, wires the mobile menu, scroll progress,
 * back-to-top and in-page scrollspy, provides the image viewer, and exposes small helpers.
 */
(function () {
  "use strict";

  const cfg = window.YISHAN_CONFIG;
  const i18n = window.YISHAN_I18N;
  const t = i18n.t;
  const pick = i18n.pick;
  const reduceMotion = Boolean(
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches
  );

  // ---------- helpers ----------
  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text != null) node.textContent = text;
    return node;
  }

  function githubPathUrl(relPath, isDir) {
    if (!relPath) return cfg.repoUrl;
    if (/^https?:\/\//i.test(relPath)) return relPath;
    const clean = relPath.replace(/^\/+/, "");
    return `${cfg.repoUrl}/${isDir ? "tree" : "blob"}/${cfg.branch}/${clean}`;
  }

  const references = window.YISHAN_REFERENCES || {};
  const CITE_RE = /\[([A-Z][A-Za-z0-9+]*(?:,\s*[A-Z][A-Za-z0-9+]*)*)\]/g;

  /** Append plain text; known citation keys such as [CHCW26] become links to the paper. */
  function appendWithCitations(node, str) {
    let last = 0;
    let match;
    CITE_RE.lastIndex = 0;
    while ((match = CITE_RE.exec(str)) !== null) {
      const keys = match[1].split(/,\s*/);
      if (!keys.every((k) => references[k] && references[k].url)) continue;
      if (match.index > last) node.append(str.slice(last, match.index));
      const cite = el("span", "cite");
      cite.append("[");
      keys.forEach((k, i) => {
        if (i) cite.append(", ");
        const a = el("a", "cite-link", k);
        a.href = references[k].url;
        a.target = "_blank";
        a.rel = "noopener noreferrer";
        if (references[k].title) a.title = references[k].title;
        cite.append(a);
      });
      cite.append("]");
      node.append(cite);
      last = CITE_RE.lastIndex;
    }
    if (last < str.length) node.append(str.slice(last));
  }

  /** Safely render plain text with `^{...}` superscripts and linked citations into DOM nodes. */
  function setFormattedText(node, text) {
    node.replaceChildren();
    const str = String(text || "");
    const re = /\^\{([^}]+)\}/g;
    let last = 0;
    let match;
    while ((match = re.exec(str)) !== null) {
      if (match.index > last) appendWithCitations(node, str.slice(last, match.index));
      const sup = document.createElement("sup");
      sup.textContent = match[1];
      node.append(sup);
      last = re.lastIndex;
    }
    if (last < str.length) appendWithCitations(node, str.slice(last));
    return node;
  }

  function plainText(text) {
    return String(text || "").replace(/\^\{([^}]+)\}/g, "^$1");
  }

  /** Static, trusted SVG markup only (never data-file input). */
  function svgFromMarkup(markup) {
    const tpl = document.createElement("template");
    tpl.innerHTML = markup.trim();
    return tpl.content.firstElementChild;
  }

  const ICONS = {
    // Keccak-f[1600]: a 5 × 5 array of 64-bit lanes.
    sha3: (function () {
      const lit = new Set([0, 6, 12, 18, 24, 3, 9, 15]);
      let rects = "";
      for (let r = 0; r < 5; r++) {
        for (let c = 0; c < 5; c++) {
          rects += `<rect x="${(2 + c * 4.1).toFixed(1)}" y="${(2 + r * 4.1).toFixed(1)}" width="3.3" height="3.3" rx="0.8"${lit.has(r * 5 + c) ? "" : ' opacity="0.32"'}/>`;
        }
      }
      return `<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">${rects}</svg>`;
    })(),
    // Ascon: a 320-bit state of five 64-bit words.
    ascon:
      '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">' +
      '<rect x="3" y="2.6" width="18" height="2.7" rx="1.35"/>' +
      '<rect x="3" y="7.05" width="18" height="2.7" rx="1.35" opacity="0.45"/>' +
      '<rect x="3" y="11.5" width="18" height="2.7" rx="1.35"/>' +
      '<rect x="3" y="15.95" width="18" height="2.7" rx="1.35" opacity="0.45"/>' +
      '<rect x="3" y="20.4" width="18" height="2.7" rx="1.35" opacity="0.75"/></svg>',
    expand:
      '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3h5v5M8 17H3v-5M17 3l-6 6M3 17l6-6"/></svg>',
    arrow:
      '<svg viewBox="0 0 20 20" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M4 10h12m-5-5 5 5-5 5"/></svg>',
    doc:
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>',
  };

  function langSuffix(sep) {
    return i18n.isZh ? `${sep}lang=zh` : "";
  }
  function reportHref(id, hash) {
    return `report.html?id=${encodeURIComponent(id)}${langSuffix("&")}${hash || ""}`;
  }
  function homeHref(hash) {
    return `index.html${langSuffix("?")}${hash || ""}`;
  }

  async function copyText(text, button, statusEl) {
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.append(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
    }
    const prev = button.textContent;
    button.textContent = t("copiedBtn");
    button.classList.add("is-copied");
    if (statusEl) statusEl.textContent = t("copiedBtn");
    window.setTimeout(() => {
      button.textContent = prev;
      button.classList.remove("is-copied");
    }, 1500);
  }

  // ---------- 1. Brand & static i18n ----------
  const brandName = pick(cfg.projectName);
  const brandMark = pick(cfg.brandMark);

  for (const id of ["brand-mark", "footer-mark"]) {
    const node = document.getElementById(id);
    if (node) node.textContent = brandMark;
  }
  for (const id of ["brand-title", "footer-brand"]) {
    const node = document.getElementById(id);
    if (node) node.textContent = brandName;
  }
  for (const node of document.querySelectorAll("[data-brand-name]")) node.textContent = brandName;

  for (const node of document.querySelectorAll("[data-i18n]")) {
    const text = t(node.dataset.i18n);
    if (node.dataset.i18nAttr) node.setAttribute(node.dataset.i18nAttr, text);
    else node.textContent = text;
  }

  for (const link of document.querySelectorAll("[data-lang-switch]")) {
    const target = link.dataset.langSwitch;
    link.href = i18n.localizedHref(target);
    if (target === i18n.lang) link.setAttribute("aria-current", "true");
    else link.removeAttribute("aria-current");
  }

  // GitHub links ("repo" or "verify") and cross-page links that keep the language.
  for (const node of document.querySelectorAll("[data-repo-link]")) {
    node.href = node.dataset.repoLink === "verify" ? `${cfg.repoUrl}${cfg.verifyAnchor}` : cfg.repoUrl;
  }
  for (const node of document.querySelectorAll("[data-home-link]")) {
    node.href = homeHref(node.dataset.homeLink);
  }

  // ---------- 2. Image viewer ----------
  const dialog = document.getElementById("figure-dialog");
  function openImage({ src, alt, title, width, height }) {
    if (!dialog || typeof dialog.showModal !== "function") {
      window.open(src, "_blank", "noopener");
      return;
    }
    document.getElementById("figure-dialog-title").textContent = title || alt || "";
    const img = document.getElementById("figure-dialog-img");
    img.removeAttribute("width");
    img.removeAttribute("height");
    img.src = src;
    img.alt = alt || "";
    if (width) img.width = width;
    if (height) img.height = height;
    dialog.showModal();
  }
  if (dialog) {
    document.getElementById("figure-dialog-close").addEventListener("click", () => dialog.close());
    dialog.addEventListener("click", (e) => {
      if (e.target === dialog) dialog.close();
    });
  }

  // ---------- 3. Topbar: mobile menu, scrollspy, progress, back-to-top ----------
  const topbar = document.getElementById("topbar");
  const menuBtn = document.getElementById("menu-toggle");
  const topnav = document.getElementById("topnav");

  function setMenu(open) {
    topbar.classList.toggle("is-menu-open", open);
    menuBtn.setAttribute("aria-expanded", String(open));
  }
  if (topbar && menuBtn && topnav) {
    menuBtn.addEventListener("click", () => setMenu(!topbar.classList.contains("is-menu-open")));
    topnav.addEventListener("click", (e) => {
      if (e.target.closest("a")) setMenu(false);
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && topbar.classList.contains("is-menu-open")) {
        setMenu(false);
        menuBtn.focus();
      }
    });
    document.addEventListener("click", (e) => {
      if (topbar.classList.contains("is-menu-open") && !topbar.contains(e.target)) setMenu(false);
    });
  }

  const spyLinks = topnav ? Array.from(topnav.querySelectorAll('a[href^="#"]')) : [];
  function setActiveNav(id) {
    for (const a of spyLinks) {
      const on = id !== null && a.getAttribute("href") === `#${id}`;
      a.classList.toggle("is-active", on);
      if (on) a.setAttribute("aria-current", "location");
      else a.removeAttribute("aria-current");
    }
  }
  if ("IntersectionObserver" in window && spyLinks.length) {
    const spy = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) if (entry.isIntersecting) setActiveNav(entry.target.id);
      },
      { rootMargin: "-40% 0px -55% 0px" }
    );
    for (const a of spyLinks) {
      const section = document.getElementById(a.getAttribute("href").slice(1));
      if (section) spy.observe(section);
    }
  }

  const progressBar = document.getElementById("scroll-progress-bar");
  const toTop = document.getElementById("to-top");
  const firstSpySection = spyLinks.length ? document.getElementById(spyLinks[0].getAttribute("href").slice(1)) : null;
  let ticking = false;
  function onScroll() {
    ticking = false;
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const y = window.scrollY;
    if (progressBar) progressBar.style.transform = `scaleX(${max > 0 ? Math.min(1, y / max) : 0})`;
    if (toTop) toTop.classList.toggle("is-visible", y > 900);
    if (topbar) topbar.classList.toggle("is-scrolled", y > 8);
    if (firstSpySection && y + window.innerHeight * 0.45 < firstSpySection.offsetTop) setActiveNav(null);
  }
  window.addEventListener(
    "scroll",
    () => {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(onScroll);
      }
    },
    { passive: true }
  );
  window.addEventListener("resize", onScroll, { passive: true });
  onScroll();

  // ---------- 4. Reveal on scroll (classes are added here only, so nothing hides without JS) ----------
  function setupReveal(selectors) {
    const nodes = Array.from(document.querySelectorAll(selectors.join(",")));
    const perParent = new Map();
    for (const node of nodes) {
      const idx = perParent.get(node.parentElement) || 0;
      perParent.set(node.parentElement, idx + 1);
      node.style.setProperty("--reveal-delay", `${Math.min(idx, 4) * 70}ms`);
      node.classList.add("reveal");
    }
    if (reduceMotion || !("IntersectionObserver" in window)) {
      for (const node of nodes) node.classList.add("is-visible");
      return;
    }
    const io = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          }
        }
      },
      { rootMargin: "0px 0px -6% 0px", threshold: 0.06 }
    );
    for (const node of nodes) io.observe(node);
  }

  window.YISHAN_SITE = {
    cfg,
    t,
    pick,
    reduceMotion,
    el,
    githubPathUrl,
    setFormattedText,
    plainText,
    svgFromMarkup,
    ICONS,
    reportHref,
    homeHref,
    copyText,
    openImage,
    setupReveal,
  };
})();
