/**
 * Renders the bundled Markdown report and links to the matching repository source when available.
 */
(function () {
  "use strict";

  const S = window.YISHAN_SITE;
  const MD = window.YISHAN_MD;
  const { t, pick, el, githubPathUrl, svgFromMarkup, ICONS } = S;
  const results = (window.YISHAN_RESULTS || []).filter((item) => !item.noReport);
  const algorithms = window.YISHAN_ALGORITHMS || [];
  const algMap = new Map(algorithms.map((a) => [a.id, a]));

  const url = new URL(window.location.href);
  const id = url.searchParams.get("id");
  const item = results.find((r) => r.id === id || r.previousId === id);
  if (item && item.id !== id) {
    url.searchParams.set("id", item.id);
    window.location.replace(url.href);
    return;
  }
  const body = document.getElementById("doc-body");

  function showMessage(text) {
    body.replaceChildren(el("p", "doc-message", text));
    body.setAttribute("aria-busy", "false");
  }

  // ---------- Other results (sidebar) ----------
  const others = document.getElementById("doc-others");
  others.replaceChildren(
    ...results.map((r) => {
      const li = el("li");
      const a = el("a", r.id === id ? "is-current" : null, pick(r.title));
      a.href = S.reportHref(r.id);
      if (r.id === id) a.setAttribute("aria-current", "page");
      li.append(a);
      return li;
    })
  );

  if (!item) {
    document.title = t("reportPageTitle", t("reportNotFound"));
    document.getElementById("doc-title").textContent = t("reportNotFound");
    document.getElementById("doc-github").hidden = true;
    document.getElementById("doc-toc-wrap").hidden = true;
    showMessage(t("reportNotFound"));
    return;
  }

  // ---------- Header ----------
  const alg = algMap.get(item.algorithm);
  document.title = t("reportPageTitle", pick(item.title));
  document.getElementById("crumb-current").textContent = pick(item.shortTitle) || pick(item.title);
  document.getElementById("doc-title").textContent = pick(item.title);
  document.getElementById("doc-badges").replaceChildren(
    el("span", `badge badge-tone-${alg ? alg.tone : "indigo"}`, alg ? alg.shortName : item.algorithm),
    el("span", "badge badge-model badge-on-dark", pick(item.model))
  );
  document.getElementById("doc-meta").textContent = pick(item.parameters);
  const ghLink = document.getElementById("doc-github");
  if (item.reportPath) ghLink.href = githubPathUrl(item.reportPath, false);
  else ghLink.hidden = true;
  if (item.pdfPath) {
    const pdf = el("a", "btn btn-primary", t("readPdfReport"));
    pdf.href = item.pdfPath;
    pdf.target = "_blank";
    pdf.rel = "noopener noreferrer";
    ghLink.before(pdf);
  }
  if (item.downloadPath) {
    const download = el("a", "btn btn-ghost-dark", t("downloadResultPackage"));
    download.href = item.downloadPath;
    download.download = "";
    ghLink.after(download);
  }

  // ---------- Link and image resolution (relative to the report's folder in the repo) ----------
  const baseDir = (item.reportPath || "").split("/").slice(0, -1);

  function resolvePath(rel) {
    const parts = baseDir.slice();
    for (const seg of rel.split("/")) {
      if (!seg || seg === ".") continue;
      if (seg === "..") parts.pop();
      else parts.push(seg);
    }
    return parts.join("/");
  }

  function resolveLink(href) {
    if (/^[a-z][a-z0-9+.-]*:/i.test(href)) return { href, external: /^https?:/i.test(href) };
    if (href.startsWith("#")) return { href };
    if (!item.reportPath) return { href: resolveImage(href) };
    const [pathPart, hash] = href.split("#");
    const full = resolvePath(pathPart);
    const other = results.find((r) => r.reportPath === full);
    if (other) return { href: S.reportHref(other.id, hash ? `#${hash}` : "") };
    const isDir = !/\.[A-Za-z0-9]+$/.test(full);
    return { href: githubPathUrl(full, isDir) + (hash ? `#${hash}` : ""), external: true };
  }

  function resolveImage(src) {
    if (/^[a-z][a-z0-9+.-]*:/i.test(src) || src.startsWith("/")) return src;
    return `reports/${item.id}/${src.replace(/^\.\//, "")}`;
  }

  // ---------- Render ----------
  function render(doc) {
    const reserved = Array.from(document.querySelectorAll("[id]"), (n) => n.id);
    const out = MD.render(pick(doc.markdown), { skipTitle: true, resolveLink, resolveImage, reservedIds: reserved });
    body.innerHTML = out.html; // renderer escapes everything except its own markup
    body.setAttribute("aria-busy", "false");

    // Copy buttons on shell snippets
    for (const pre of body.querySelectorAll('pre[data-lang="bash"], pre[data-lang="sh"], pre[data-lang="shell"]')) {
      const btn = el("button", "copy-btn md-copy", t("copyBtn"));
      btn.type = "button";
      btn.addEventListener("click", () => S.copyText(pre.querySelector("code").textContent, btn));
      pre.append(btn);
    }

    // Figures open in the viewer
    for (const img of body.querySelectorAll(".md-figure img")) {
      const btn = el("button", "figure-zoom md-zoom");
      btn.type = "button";
      btn.setAttribute("aria-label", `${t("imageEnlarge")}: ${img.alt}`);
      img.replaceWith(btn);
      btn.append(img);
      const hint = el("span", "figure-zoom-hint");
      hint.append(svgFromMarkup(ICONS.expand), el("span", null, t("figureZoom")));
      btn.append(hint);
      btn.addEventListener("click", () => S.openImage({ src: img.currentSrc || img.src, alt: img.alt, title: img.alt }));
    }

    // Table of contents
    const toc = document.getElementById("doc-toc");
    const h2s = out.headings.filter((h) => h.level === 2);
    toc.replaceChildren(
      ...h2s.map((h) => {
        const li = el("li");
        const a = el("a", null, h.text);
        a.href = `#${h.id}`;
        li.append(a);
        return li;
      })
    );
    document.getElementById("doc-toc-wrap").hidden = h2s.length === 0;

    if ("IntersectionObserver" in window && h2s.length) {
      const links = new Map(Array.from(toc.querySelectorAll("a"), (a) => [a.getAttribute("href").slice(1), a]));
      const spy = new IntersectionObserver(
        (entries) => {
          for (const entry of entries) {
            if (!entry.isIntersecting) continue;
            for (const [hid, a] of links) a.classList.toggle("is-active", hid === entry.target.id);
          }
        },
        { rootMargin: "-20% 0px -70% 0px" }
      );
      for (const h of h2s) {
        const node = document.getElementById(h.id);
        if (node) spy.observe(node);
      }
    }

    // The content arrived after load, so honour #fragment links now.
    if (window.location.hash) {
      const target = document.getElementById(decodeURIComponent(window.location.hash.slice(1)));
      if (target) target.scrollIntoView();
    }
  }

  const loaded = window.YISHAN_REPORT_CONTENT && window.YISHAN_REPORT_CONTENT[item.id];
  if (loaded) {
    render(loaded);
    return;
  }
  const script = document.createElement("script");
  script.src = `reports/${encodeURIComponent(item.id)}/content.js${new URL(document.currentScript.src).search}`;
  script.onload = () => {
    const doc = window.YISHAN_REPORT_CONTENT && window.YISHAN_REPORT_CONTENT[item.id];
    if (doc) render(doc);
    else showMessage(t("reportLoadError"));
  };
  script.onerror = () => showMessage(t("reportLoadError"));
  document.head.append(script);
})();
