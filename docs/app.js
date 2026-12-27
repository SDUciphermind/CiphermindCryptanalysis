/**
 * CipherMind Lab results. Cryptanalysis tables and mathematical research share the same layout.
 */
(function () {
  "use strict";

  const S = window.YISHAN_SITE;
  const { cfg, t, pick, el, setFormattedText, svgFromMarkup, ICONS } = S;
  const algorithms = window.YISHAN_ALGORITHMS || [];
  const algMap = new Map(algorithms.map((a) => [a.id, a]));

  // ---------- 1. Hero ----------
  document.title = t("pageTitle");
  const siteTitle = document.getElementById("site-title");
  if (siteTitle) siteTitle.textContent = pick(cfg.projectName);
  const subtitle = document.getElementById("hero-subtitle");
  if (subtitle) subtitle.textContent = pick(cfg.subtitle);
  const paperBtn = document.getElementById("hero-paper-link");
  if (paperBtn && cfg.paperUrl) {
    paperBtn.href = cfg.paperUrl;
    paperBtn.hidden = false;
  }

  const categoryOf = (item) => algMap.get(item.algorithm)?.category || "hash";
  const listed = (window.YISHAN_RESULTS || []).filter((item) => item.overview?.listed !== false);
  const hashResults = listed.filter((item) => categoryOf(item) === "hash");

  // ---------- 2. Research areas, with an independent algorithm filter for hashes ----------
  const categoryButtons = document.querySelectorAll("[data-filter-category]");
  const categories = Array.from(document.querySelectorAll(".analysis-category"));

  function showCategory(key) {
    const active = categories.some((section) => section.dataset.category === key) ? key : "all";
    for (const button of categoryButtons) {
      button.setAttribute("aria-pressed", String(button.dataset.filterCategory === active));
    }
    for (const section of categories) {
      section.hidden = active !== "all" && section.dataset.category !== active;
    }
    if (active === "all" && activeAlgorithm !== "all") setAlgorithmFilter("all");
  }

  for (const button of categoryButtons) {
    button.addEventListener("click", () => {
      const key = button.dataset.filterCategory;
      showCategory(key);
      // Retain the selection on reload and language switches without jumping to a hidden heading.
      if (location.protocol === "file:") return;
      const url = new URL(location.href);
      if (key === "all") url.searchParams.delete("category");
      else url.searchParams.set("category", key);
      url.hash = "results-title";
      history.replaceState(history.state, "", url);
      for (const link of document.querySelectorAll("[data-lang-switch]")) {
        link.href = window.YISHAN_I18N.localizedHref(link.dataset.langSwitch);
      }
    });
  }

  // The algorithm filter belongs to the hash section only.
  let activeAlgorithm = "all";
  const filterGroupEl = document.getElementById("filter-group");

  function countByAlg(algId) {
    return algId === "all" ? hashResults.length : hashResults.filter((r) => r.algorithm === algId).length;
  }

  function setAlgorithmFilter(algId) {
    activeAlgorithm = algId;
    for (const btn of filterGroupEl.querySelectorAll("[data-filter-alg]")) {
      btn.setAttribute("aria-pressed", String(btn.dataset.filterAlg === algId));
    }
    renderList();
  }

  function buildFilterPills() {
    // Only algorithms that have results get a pill, so no filter can ever show an empty table.
    const defs = [{ id: "all", label: t("filterAll") }].concat(
      algorithms.filter((a) => countByAlg(a.id) > 0).map((a) => ({ id: a.id, label: a.shortName, tone: a.tone }))
    );
    filterGroupEl.replaceChildren(
      ...defs.map((d) => {
        const btn = el("button", "analysis-filter");
        btn.type = "button";
        btn.dataset.filterAlg = d.id;
        if (d.tone) btn.dataset.tone = d.tone;
        btn.setAttribute("aria-pressed", String(d.id === activeAlgorithm));
        btn.append(el("span", null, d.label), el("span", "analysis-count", String(countByAlg(d.id))));
        btn.addEventListener("click", () => setAlgorithmFilter(d.id));
        return btn;
      })
    );
  }

  // ---------- 3. Results grouped by collision type ----------
  function appendTable(section, columns = ["colTarget", "colSota", "colGain", "colUploadTime"]) {
    const table = el("table", "analysis-table");
    table.setAttribute("aria-labelledby", section.getAttribute("aria-labelledby"));
    const header = table.createTHead().insertRow();
    for (const key of columns) {
      const cell = el("th", null, t(key));
      cell.scope = "col";
      header.append(cell);
    }
    const body = table.createTBody();
    const panel = el("div", "analysis-panel");
    panel.append(table);
    section.append(panel);
    return body;
  }

  const groups = Array.from(document.querySelectorAll("#result-list [data-result-group]"), (section) => ({
    section, body: appendTable(section),
  }));

  function resultGroup(item) {
    if (item.theoretical) return "theoretical";
    return item.fullRound ? "full" : "practical";
  }

  function dataCell(cls, labelKey) {
    const td = el("td", cls);
    td.dataset.label = t(labelKey); // column label for the stacked phone layout
    return td;
  }

  function uploadCell(item) {
    const td = dataCell("analysis-upload", "colUploadTime");
    const stamp = item.uploadTimeUtc;
    if (!stamp) {
      td.append("—");
      return td;
    }
    const time = el("time", "analysis-upload-value");
    time.dateTime = stamp;
    time.append(el("span", "analysis-upload-date", stamp.slice(0, 10)));
    time.append(el("span", "analysis-upload-clock", stamp.slice(11, 19)));
    if (item.uploadRef) {
      const link = el("a", "analysis-upload-link");
      link.href = `${cfg.repoUrl}/${item.uploadRef}`;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.title = t("uploadSourceHint");
      link.append(time);
      td.append(link);
    } else {
      td.append(time);
    }
    return td;
  }

  function resultRow(item) {
    const alg = algMap.get(item.algorithm);
    const ov = item.overview || {};
    const tr = el("tr", "analysis-row");
    tr.dataset.tone = alg ? alg.tone : "indigo";

    const name = el("th", "analysis-name");
    name.scope = "row";
    const href = item.noReport ? item.url : S.reportHref(item.id);
    const link = el(href ? "a" : "span", "analysis-link");
    link.append(el("span", null, pick(ov.name) || pick(item.title)));
    if (href) {
      link.href = href;
      link.title = t(item.noReport ? "openPaperHint" : "openReportHint");
      if (item.noReport) {
        link.target = "_blank";
        link.rel = "noopener noreferrer";
      }
      link.append(svgFromMarkup(ICONS.arrow));
    }
    const nameWrap = el("div", "analysis-name-wrap");
    nameWrap.append(el("span", "analysis-dot"), link);
    name.append(nameWrap);

    const sota = dataCell("analysis-sota", "colSota");
    if (ov.sota) {
      const count = ov.sota.steps ?? ov.sota.rounds;
      const unit = ov.sota.steps != null ? "stepCount" : "roundCount";
      const baseline = pick(ov.sota.value) || (count != null ? t(unit, count) : "—");
      const value = setFormattedText(el("span", "analysis-sota-value"), baseline);
      const sources = (ov.sota.cite || "").split(",").map((key) => S.citationLink(key.trim())).filter(Boolean);
      const primary = value.querySelector("a") ? null : sources.shift();
      if (primary) primary.replaceChildren(value);
      sota.append(primary || value);
      for (const source of sources) sota.append(" ", source);
    } else {
      sota.append("—");
    }

    const gain = dataCell("analysis-gain", "colGain");
    const improvement = pick(ov.gain);
    gain.append(improvement ? setFormattedText(el("span", "analysis-gain-value"), improvement) : "—");

    tr.append(name, sota, gain, uploadCell(item));
    if (!href) return tr;
    // A click anywhere on the row opens the report (citation links keep their own target;
    // selecting text does not navigate).
    tr.addEventListener("click", (e) => {
      if (e.target.closest("a") || String(window.getSelection())) return;
      link.click();
    });
    return tr;
  }

  function renderList() {
    const filtered = hashResults.filter((item) => activeAlgorithm === "all" || item.algorithm === activeAlgorithm);
    for (const { section, body } of groups) {
      const items = filtered.filter((item) => resultGroup(item) === section.dataset.resultGroup);
      const firstIndex = items.findIndex((item) => item.id === section.dataset.firstResult);
      if (firstIndex > 0) {
        const [firstItem] = items.splice(firstIndex, 1);
        items.unshift(firstItem);
      }
      section.hidden = items.length === 0;
      body.replaceChildren(...items.map(resultRow));
    }
  }

  buildFilterPills();
  renderList();

  for (const category of ["pqc", "block"]) {
    const section = document.querySelector(`[data-result-group="${category}"]`);
    const items = listed.filter((item) => categoryOf(item) === category);
    appendTable(section).replaceChildren(...items.map(resultRow));
  }

  // Each math column links to a different document, independently of the hash filters.
  const mathSection = document.querySelector('[data-result-group="math"]');
  const mathBody = appendTable(mathSection, ["colQuestion", "colKnown", "colContribution", "colUploadTime"]);
  for (const item of window.YISHAN_MATH_RESULTS) {
    const { question, known, contribution } = item;
    const row = mathBody.insertRow();
    row.className = "math-row";
    const name = el("th", "analysis-name");
    name.scope = "row";
    const wrap = el("div", "analysis-name-wrap");
    wrap.append(el("span", "analysis-dot"), mathLink(question, true));
    name.append(wrap);
    const prior = dataCell(null, "colKnown");
    prior.append(mathLink(known));
    const progress = dataCell(null, "colContribution");
    progress.append(mathLink(contribution));
    row.append(name, prior, progress, uploadCell(item));
  }

  function mathLink(resource, isQuestion = false) {
    const link = el("a", isQuestion ? "analysis-link" : "analysis-gain-value");
    link.href = resource.href;
    link.title = pick(resource.hint);
    if (resource.download) {
      link.download = "";
    } else {
      link.target = "_blank";
      link.rel = "noopener noreferrer";
    }
    link.append(el("span", null, pick(resource.title)));
    if (isQuestion) link.append(svgFromMarkup(ICONS.arrow));
    return link;
  }

  // Count the complete tables once, before applying any filters.
  const areaCounts = new Map();
  let total = 0;
  for (const section of categories) {
    const count = section.querySelectorAll("tbody tr").length;
    areaCounts.set(section.dataset.category, count);
    total += count;
  }
  areaCounts.set("all", total);
  for (const button of categoryButtons) {
    const count = areaCounts.get(button.dataset.filterCategory) ?? 0;
    button.append(el("span", "area-count", String(count)));
    button.style.setProperty("--area-count", count);
    button.style.setProperty("--area-total", Math.max(1, total));
  }

  showCategory(new URLSearchParams(location.search).get("category"));
  S.setupReveal([".section-header", ".analysis-toolbar", ".analysis-group"]);

  // Fragment navigation can run before the tables have their final height.
  const anchor = document.getElementById(window.location.hash.slice(1));
  if (anchor && document.getElementById("results").contains(anchor)) {
    anchor.scrollIntoView({ behavior: "instant" });
  }
})();
