/**
 * CipherMind Lab — home page: the results table, each result against the previous best.
 * Every row opens that result's report page. Shared chrome lives in site.js.
 */
(function () {
  "use strict";

  const S = window.YISHAN_SITE;
  const { cfg, t, pick, el, setFormattedText, svgFromMarkup, ICONS } = S;
  const algorithms = window.YISHAN_ALGORITHMS || [];
  const results = (window.YISHAN_RESULTS || []).filter((item) => item.overview?.listed !== false);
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

  // ---------- 2. Algorithm filter ----------
  let activeAlgorithm = "all";
  const filterGroupEl = document.getElementById("filter-group");

  function countByAlg(algId) {
    return algId === "all" ? results.length : results.filter((r) => r.algorithm === algId).length;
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
        const btn = el("button", "filter-btn");
        btn.type = "button";
        btn.dataset.filterAlg = d.id;
        if (d.tone) btn.dataset.tone = d.tone;
        btn.setAttribute("aria-pressed", String(d.id === activeAlgorithm));
        btn.append(el("span", null, d.label), el("span", "filter-count", String(countByAlg(d.id))));
        btn.addEventListener("click", () => setAlgorithmFilter(d.id));
        return btn;
      })
    );
  }

  // ---------- 3. Results grouped by collision type ----------
  const groups = Array.from(document.querySelectorAll("[data-result-group]"), (section) => {
    const table = el("table", "overview-table");
    table.setAttribute("aria-labelledby", section.getAttribute("aria-labelledby"));
    const header = table.createTHead().insertRow();
    for (const key of ["colTarget", "colSota", "colGain"]) {
      const cell = el("th", null, t(key));
      cell.scope = "col";
      header.append(cell);
    }
    const body = table.createTBody();
    const panel = el("div", "list-panel");
    panel.append(table);
    section.append(panel);
    return { section, body };
  });

  function resultGroup(item) {
    if (item.theoretical) return "theoretical";
    return item.fullRound ? "full" : "practical";
  }

  function dataCell(cls, labelKey) {
    const td = el("td", cls);
    td.dataset.label = t(labelKey); // column label for the stacked phone layout
    return td;
  }

  function resultRow(item) {
    const alg = algMap.get(item.algorithm);
    const ov = item.overview || {};
    const tr = el("tr", "ov-row");
    tr.dataset.tone = alg ? alg.tone : "indigo";

    const name = el("th", "ov-name");
    name.scope = "row";
    const link = el("a", "ov-link");
    link.href = S.reportHref(item.id);
    link.title = t("openReportHint");
    link.append(el("span", null, pick(ov.name) || pick(item.title)), svgFromMarkup(ICONS.arrow));
    const nameWrap = el("div", "ov-name-wrap");
    nameWrap.append(el("span", "ov-dot"), link);
    name.append(nameWrap);

    const sota = dataCell("ov-sota", "colSota");
    if (ov.sota) {
      const count = ov.sota.steps ?? ov.sota.rounds;
      const unit = ov.sota.steps != null ? "stepCount" : "roundCount";
      const baseline = pick(ov.sota.value) || (count != null ? t(unit, count) : "—");
      const value = setFormattedText(el("span", "ov-sota-value"), baseline);
      const sources = (ov.sota.cite || "").split(",").map((key) => S.citationLink(key.trim())).filter(Boolean);
      // Link the baseline text to its source without nesting any inline citation links.
      const primary = value.querySelector("a") ? null : sources.shift();
      if (primary) primary.replaceChildren(value);
      sota.append(primary || value);
      for (const source of sources) sota.append(" ", source);
    } else {
      sota.append("—");
    }

    const gain = dataCell("ov-gain", "colGain");
    gain.append(pick(ov.gain) ? el("span", "ov-gain-value", pick(ov.gain)) : "—");

    tr.append(name, sota, gain);
    // A click anywhere on the row opens the report (citation links keep their own target;
    // selecting text does not navigate).
    tr.addEventListener("click", (e) => {
      if (e.target.closest("a") || String(window.getSelection())) return;
      link.click();
    });
    return tr;
  }

  function renderList() {
    const filtered = results.filter((item) => activeAlgorithm === "all" || item.algorithm === activeAlgorithm);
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

  S.setupReveal([".section-header", ".toolbar", ".result-group"]);
})();
