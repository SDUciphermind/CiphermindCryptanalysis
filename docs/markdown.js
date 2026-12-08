/**
 * CipherMind Lab — small Markdown + TeX renderer for report.html.
 *
 * Covers the GitHub-flavoured subset used by the result reports: ATX headings, paragraphs,
 * emphasis, inline code, fenced code, GFM tables, lists, block quotes, rules, links, images,
 * HTML comments (dropped), <a id="…"></a> anchors and <br>, plus $inline$ and $$display$$
 * math converted to HTML. No external libraries; every other piece of HTML is escaped.
 */
(function (root) {
  "use strict";

  const ESC = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, (c) => ESC[c]);
  }
  function unescapeHtml(s) {
    return String(s)
      .replace(/&quot;/g, '"')
      .replace(/&#39;/g, "'")
      .replace(/&lt;/g, "<")
      .replace(/&gt;/g, ">")
      .replace(/&amp;/g, "&");
  }
  function has(obj, key) {
    return Object.prototype.hasOwnProperty.call(obj, key);
  }

  // =====================================================================
  // TeX → HTML (the subset used in cryptanalysis write-ups)
  // =====================================================================
  const GREEK = {
    alpha: "α", beta: "β", gamma: "γ", delta: "δ", epsilon: "ϵ", varepsilon: "ε", zeta: "ζ", eta: "η",
    theta: "θ", vartheta: "ϑ", iota: "ι", kappa: "κ", lambda: "λ", mu: "μ", nu: "ν", xi: "ξ", pi: "π",
    rho: "ρ", sigma: "σ", tau: "τ", upsilon: "υ", phi: "ϕ", varphi: "φ", chi: "χ", psi: "ψ", omega: "ω",
    Gamma: "Γ", Delta: "Δ", Theta: "Θ", Lambda: "Λ", Xi: "Ξ", Pi: "Π", Sigma: "Σ", Upsilon: "Υ",
    Phi: "Φ", Psi: "Ψ", Omega: "Ω",
  };
  const SYMBOL = {
    infty: "∞", partial: "∂", nabla: "∇", ldots: "…", cdots: "⋯", dots: "…", ell: "ℓ", emptyset: "∅",
    forall: "∀", exists: "∃", neg: "¬", prime: "′", langle: "⟨", rangle: "⟩", lfloor: "⌊", rfloor: "⌋",
    lceil: "⌈", rceil: "⌉", top: "⊤", bot: "⊥", star: "⋆", dagger: "†",
  };
  const BIN = {
    cdot: "·", times: "×", oplus: "⊕", otimes: "⊗", circ: "∘", pm: "±", mp: "∓", parallel: "∥", "|": "∥",
    cup: "∪", cap: "∩", setminus: "∖", wedge: "∧", land: "∧", vee: "∨", lor: "∨", ast: "∗", bullet: "•",
    div: "÷", bmod: "mod",
  };
  const REL = {
    approx: "≈", ne: "≠", neq: "≠", le: "≤", leq: "≤", ge: "≥", geq: "≥", to: "→", rightarrow: "→",
    longrightarrow: "⟶", leftarrow: "←", longleftarrow: "⟵", leftrightarrow: "↔", Rightarrow: "⇒",
    Leftarrow: "⇐", Leftrightarrow: "⇔", iff: "⟺", implies: "⟹", mapsto: "↦", in: "∈", notin: "∉",
    ni: "∋", subset: "⊂", subseteq: "⊆", supset: "⊃", supseteq: "⊇", equiv: "≡", sim: "∼", simeq: "≃",
    cong: "≅", propto: "∝", gets: "←", ll: "≪", gg: "≫", mid: "∣", perp: "⊥",
  };
  const OPS = {
    log: "log", ln: "ln", lg: "lg", exp: "exp", max: "max", min: "min", sum: "∑", prod: "∏", dim: "dim",
    deg: "deg", Pr: "Pr", lim: "lim", sup: "sup", inf: "inf", det: "det", gcd: "gcd", arg: "arg", ker: "ker",
  };
  const SPACES = { quad: "1em", qquad: "2em", ",": "0.17em", ":": "0.22em", ">": "0.22em", ";": "0.28em", " ": "0.28em", "!": "0" };
  const FONTS = {
    mathtt: "mtt", texttt: "mtt", mathrm: "mrm", textrm: "mrm", operatorname: "mrm", text: "mtext",
    mathbf: "mbf", textbf: "mbf", boldsymbol: "mbf", mathit: "mit", textit: "mit", mathsf: "msf",
    mathbb: "mbb", mathcal: "mcal",
  };
  const SWITCHES = { rm: "mrm", tt: "mtt", bf: "mbf", it: "mit", sf: "msf" };
  const BB = { E: "𝔼", R: "ℝ", N: "ℕ", Z: "ℤ", Q: "ℚ", F: "𝔽", P: "ℙ", C: "ℂ", H: "ℍ" };
  const CAL = {
    A: "𝒜", B: "ℬ", C: "𝒞", D: "𝒟", E: "ℰ", F: "ℱ", G: "𝒢", H: "ℋ", I: "ℐ", J: "𝒥", K: "𝒦", L: "ℒ", M: "ℳ",
    N: "𝒩", O: "𝒪", P: "𝒫", Q: "𝒬", R: "ℛ", S: "𝒮", T: "𝒯", U: "𝒰", V: "𝒱", W: "𝒲", X: "𝒳", Y: "𝒴", Z: "𝒵",
  };

  function texToHtml(src, options) {
    const s = String(src);
    const upright = Boolean(options && options.upright);
    let i = 0;

    function skipSpaces() {
      while (i < s.length && /\s/.test(s[i])) i++;
    }
    function letter(ch) {
      return upright ? ch : `<i>${ch}</i>`;
    }
    function nested(raw, opts) {
      return texToHtml(raw, opts || options);
    }

    /** Raw source of the next argument: a balanced {group}, a \command, or one character. */
    function readRawArg() {
      skipSpaces();
      if (s[i] === "{") {
        const start = i;
        let depth = 0;
        for (; i < s.length; i++) {
          if (s[i] === "\\") {
            i++;
            continue;
          }
          if (s[i] === "{") depth++;
          else if (s[i] === "}" && --depth === 0) {
            i++;
            return s.slice(start + 1, i - 1);
          }
        }
        return s.slice(start + 1);
      }
      if (s[i] === "\\") {
        const m = /^\\([A-Za-z]+|.)/.exec(s.slice(i));
        i += m ? m[0].length : 1;
        return m ? m[0] : "";
      }
      return i < s.length ? s[i++] : "";
    }

    function readDelimiter() {
      skipSpaces();
      if (s[i] === "\\") {
        const m = /^\\([A-Za-z]+|.)/.exec(s.slice(i)) || ["\\", ""];
        i += m[0].length;
        const map = { "{": "{", "}": "}", "|": "‖", langle: "⟨", rangle: "⟩", lfloor: "⌊", rfloor: "⌋", lceil: "⌈", rceil: "⌉" };
        return map[m[1]] || "";
      }
      const c = i < s.length ? s[i++] : "";
      return c === "." ? "" : escapeHtml(c);
    }

    function font(cls, raw) {
      if (cls === "mbb") return Array.from(raw.trim()).map((ch) => BB[ch] || ch).join("");
      if (cls === "mcal") return Array.from(raw.trim()).map((ch) => CAL[ch] || ch).join("");
      if (cls === "mtext") return `<span class="mtext">${escapeHtml(raw)}</span>`;
      const inner = /[\\^_{}]/.test(raw) ? nested(raw, { upright: cls !== "mit" }) : escapeHtml(raw);
      return `<span class="${cls}">${inner}</span>`;
    }

    function command(name) {
      if (has(GREEK, name)) return { html: GREEK[name], type: "ord" };
      if (has(SYMBOL, name)) return { html: SYMBOL[name], type: "ord" };
      if (has(BIN, name)) return { html: BIN[name], type: "bin" };
      if (has(REL, name)) return { html: REL[name], type: "rel" };
      if (has(OPS, name)) return { html: OPS[name], type: "op" };
      if (has(SPACES, name)) return { html: `<span class="mspace" style="width:${SPACES[name]}"></span>`, type: "space" };
      if (has(FONTS, name)) return { html: font(FONTS[name], readRawArg()), type: name === "operatorname" ? "op" : "ord" };
      if (has(SWITCHES, name)) {
        // {\rm text}: the switch applies to the rest of the current group
        const start = i;
        let depth = 0;
        while (i < s.length) {
          if (s[i] === "{") depth++;
          else if (s[i] === "}") {
            if (depth === 0) break;
            depth--;
          }
          i++;
        }
        return { html: font(SWITCHES[name], s.slice(start).trim()), type: "ord" };
      }
      switch (name) {
        case "frac":
        case "dfrac":
        case "tfrac": {
          const num = nested(readRawArg());
          const den = nested(readRawArg());
          return { html: `<span class="mfrac"><span class="mfrac-num">${num}</span><span class="mfrac-den">${den}</span></span>`, type: "ord" };
        }
        case "binom": {
          const n = nested(readRawArg());
          const k = nested(readRawArg());
          return { html: `(<span class="mfrac mbinom"><span class="mfrac-num">${n}</span><span class="mfrac-den">${k}</span></span>)`, type: "ord" };
        }
        case "hat":
        case "widehat":
          return { html: `<span class="mhat">${nested(readRawArg())}</span>`, type: "ord" };
        case "bar":
        case "overline":
          return { html: `<span class="mbar">${nested(readRawArg())}</span>`, type: "ord" };
        case "tilde":
        case "widetilde":
          return { html: `<span class="mtilde">${nested(readRawArg())}</span>`, type: "ord" };
        case "sqrt":
          return { html: `√<span class="mbar">${nested(readRawArg())}</span>`, type: "ord" };
        case "left":
          return { html: readDelimiter(), type: "open" };
        case "right":
          return { html: readDelimiter(), type: "close" };
        case "big":
        case "Big":
        case "bigl":
        case "bigr":
        case "Bigl":
        case "Bigr":
          return { html: readDelimiter(), type: "ord" };
        case "{":
          return { html: "{", type: "open" };
        case "}":
          return { html: "}", type: "close" };
        case "\\":
          return { html: "<br>", type: "space" };
        case "%":
        case "$":
        case "&":
        case "#":
        case "_":
          return { html: escapeHtml(name), type: "ord" };
        case "begin":
        case "end":
          readRawArg();
          return null;
        case "displaystyle":
        case "textstyle":
        case "limits":
        case "nolimits":
          return null;
        default:
          return { html: escapeHtml("\\" + name), type: "ord" };
      }
    }

    function parseAtom() {
      const c = s[i];
      if (/\s/.test(c)) {
        i++;
        return null;
      }
      if (c === "\\") {
        const m = /^\\([A-Za-z]+|.)/.exec(s.slice(i)) || ["\\", ""];
        i += m[0].length;
        return command(m[1]);
      }
      if (c === "{") {
        i++;
        const html = parseExpr("}");
        if (s[i] === "}") i++;
        return { html, type: "ord" };
      }
      if (c === "}") {
        i++;
        return null;
      }
      if (c === "^" || c === "_") return { html: "", type: "ord" };
      if (/[A-Za-z]/.test(c)) {
        i++;
        return { html: letter(c), type: "ord" };
      }
      if (/[0-9.]/.test(c)) {
        const m = /^(?:\d+(?:\.\d+)?|\.\d+|\.)/.exec(s.slice(i));
        i += m[0].length;
        return { html: m[0], type: "ord" };
      }
      if (c === "'") {
        let primes = "";
        while (s[i] === "'") {
          primes += "′";
          i++;
        }
        return { html: primes, type: "ord" };
      }
      i++;
      switch (c) {
        case "=":
          return { html: "=", type: "rel" };
        case "<":
          return { html: "&lt;", type: "rel" };
        case ">":
          return { html: "&gt;", type: "rel" };
        case ":":
          return { html: ":", type: "rel" };
        case "+":
          return { html: "+", type: "bin" };
        case "-":
          return { html: "−", type: "bin" };
        case "*":
          return { html: "∗", type: "bin" };
        case "(":
        case "[":
          return { html: c, type: "open" };
        case ")":
        case "]":
          return { html: c, type: "close" };
        case ",":
        case ";":
          return { html: c, type: "punct" };
        case "&":
          return { html: "", type: "space" };
        case "~":
          return { html: "&nbsp;", type: "space" };
        default:
          return { html: escapeHtml(c), type: "ord" };
      }
    }

    function parseScriptArg() {
      skipSpaces();
      const c = s[i];
      if (c === undefined) return "";
      if (c === "{") {
        i++;
        const html = parseExpr("}");
        if (s[i] === "}") i++;
        return html;
      }
      if (c === "\\") {
        const atom = parseAtom();
        return atom ? atom.html : "";
      }
      i++;
      if (/[A-Za-z]/.test(c)) return letter(c);
      return c === "-" ? "−" : escapeHtml(c);
    }

    function attachScripts(atom) {
      let sub = null;
      let sup = null;
      let primes = "";
      for (;;) {
        let j = i;
        while (j < s.length && /\s/.test(s[j])) j++;
        const c = s[j];
        if (c === "^" && sup === null) {
          i = j + 1;
          sup = parseScriptArg();
        } else if (c === "_" && sub === null) {
          i = j + 1;
          sub = parseScriptArg();
        } else if (c === "'" && sup === null && sub === null) {
          i = j;
          while (s[i] === "'") {
            primes += "′";
            i++;
          }
        } else break;
      }
      if (sub === null && sup === null && !primes) return atom;
      let html = atom.html + primes;
      if (sub !== null && sup !== null) {
        html += `<span class="msubsup"><span class="msup">${sup}</span><span class="msub">${sub}</span></span>`;
      } else if (sup !== null) html += `<sup>${sup}</sup>`;
      else if (sub !== null) html += `<sub>${sub}</sub>`;
      return { html, type: atom.type };
    }

    function wrap(atom) {
      switch (atom.type) {
        case "bin":
          return `<span class="mbin">${atom.html}</span>`;
        case "rel":
          return `<span class="mrel">${atom.html}</span>`;
        case "op":
          return `<span class="mop">${atom.html}</span>`;
        case "punct":
          return `${atom.html}<span class="mthin"></span>`;
        default:
          return atom.html;
      }
    }

    function parseExpr(stop) {
      const out = [];
      let prev = "start";
      while (i < s.length) {
        if (stop && s[i] === stop) break;
        let atom = parseAtom();
        if (!atom) continue;
        atom = attachScripts(atom);
        if (atom.type === "bin" && /^(start|bin|rel|open|punct|op)$/.test(prev)) atom.type = "ord"; // unary
        out.push(wrap(atom));
        if (atom.type !== "space") prev = atom.type;
      }
      return out.join("");
    }

    return parseExpr(null);
  }

  // =====================================================================
  // Markdown
  // =====================================================================
  const LIST_RE = /^(\s*)([-*+]|\d{1,9}[.)])\s+(.*)$/;
  const FENCE_RE = /^\s{0,3}(`{3,}|~{3,})\s*([\w+#.-]*)/;
  const HR_RE = /^\s{0,3}([-*_])(?:\s*\1){2,}\s*$/;
  const HEADING_RE = /^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$/;
  const DELIM_RE = /^\s*\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?\s*$/;

  function render(markdown, options) {
    const opts = Object.assign(
      { resolveLink: (href) => ({ href }), resolveImage: (src) => src, skipTitle: false, reservedIds: [] },
      options || {}
    );
    const lines = String(markdown).replace(/\r\n?/g, "\n").split("\n");
    const headings = [];
    const usedIds = new Set(opts.reservedIds);
    let title = "";
    let titleSkipped = false;

    function slugify(text) {
      const base =
        text
          .toLowerCase()
          .trim()
          .replace(/[^\p{L}\p{N}\s_-]/gu, "")
          .replace(/\s/g, "-") || "section";
      let slug = base;
      for (let n = 1; usedIds.has(slug); n++) slug = `${base}-${n}`;
      usedIds.add(slug);
      return slug;
    }

    // ---------- inline ----------
    function emphasize(s) {
      return s
        .replace(/\*\*(?=\S)([\s\S]*?\S)\*\*/g, "<strong>$1</strong>")
        .replace(/(^|[^*\w])\*(?=\S)([^*]*?\S)\*(?!\*)/g, "$1<em>$2</em>")
        .replace(/~~(?=\S)([\s\S]*?\S)~~/g, "<del>$1</del>");
    }

    function inline(text) {
      const slots = [];
      const put = (html) => `\uE000${slots.push(html) - 1}\uE001`;
      let s = String(text).replace(/<!--[\s\S]*?-->/g, "");

      s = s.replace(/(`+)([\s\S]*?[^`])\1(?!`)/g, (_, ticks, code) =>
        put(`<code>${escapeHtml(code.replace(/^ (.*) $/, "$1"))}</code>`)
      );
      s = s.replace(/\$([^\s$](?:[^$\n]*?[^\s$])?)\$(?!\d)/g, (_, tex) => put(`<span class="math-inline">${texToHtml(tex)}</span>`));
      s = s.replace(/<a\s+id="([\w.:-]+)"\s*>\s*<\/a>/g, (_, id) => {
        usedIds.add(id);
        return put(`<a id="${escapeHtml(id)}" class="md-anchor"></a>`);
      });
      s = s.replace(/<br\s*\/?>/gi, () => put("<br>"));

      s = escapeHtml(s);

      s = s.replace(/!\[([^\]]*)\]\(([^)\s]+)(?:\s+&quot;(.*?)&quot;)?\)/g, (_, alt, src) => {
        const url = opts.resolveImage(unescapeHtml(src));
        return put(`<img src="${escapeHtml(url)}" alt="${alt}" loading="lazy" decoding="async">`);
      });
      s = s.replace(/\[((?:[^[\]]|\[[^[\]]*\])*)\]\(([^)\s]+)(?:\s+&quot;(.*?)&quot;)?\)/g, (_, label, href, linkTitle) => {
        const target = opts.resolveLink(unescapeHtml(href)) || { href: unescapeHtml(href) };
        const external = target.external || /^https?:\/\//i.test(target.href);
        const attrs = [`href="${escapeHtml(target.href)}"`];
        if (external) attrs.push('target="_blank" rel="noopener noreferrer"');
        if (target.className) attrs.push(`class="${escapeHtml(target.className)}"`);
        if (linkTitle) attrs.push(`title="${linkTitle}"`);
        return put(`<a ${attrs.join(" ")}>${emphasize(label)}</a>`);
      });

      s = emphasize(s);
      for (let pass = 0; pass < 4 && s.indexOf("\uE000") !== -1; pass++) {
        s = s.replace(/\uE000(\d+)\uE001/g, (_, n) => slots[Number(n)]);
      }
      return s;
    }

    function plain(text) {
      return unescapeHtml(inline(text).replace(/<[^>]+>/g, "")).replace(/\s+/g, " ").trim();
    }

    // ---------- blocks ----------
    function indentOf(line) {
      return line.length - line.replace(/^\s+/, "").length;
    }

    function startsBlock(line, next) {
      if (/^\s*$/.test(line)) return true;
      return (
        FENCE_RE.test(line) ||
        HEADING_RE.test(line) ||
        HR_RE.test(line) ||
        /^\s*\$\$/.test(line) ||
        /^\s*>/.test(line) ||
        /^\s*<!--/.test(line) ||
        LIST_RE.test(line) ||
        (line.trim().startsWith("|") && next !== undefined && DELIM_RE.test(next) && next.includes("-"))
      );
    }

    function splitRow(row) {
      let s = row.trim();
      if (s.startsWith("|")) s = s.slice(1);
      if (s.endsWith("|") && !s.endsWith("\\|")) s = s.slice(0, -1);
      const cells = [];
      let cur = "";
      let inCode = false;
      for (let k = 0; k < s.length; k++) {
        const ch = s[k];
        if (ch === "\\" && s[k + 1] === "|") {
          cur += "|";
          k++;
          continue;
        }
        if (ch === "`") inCode = !inCode;
        if (ch === "|" && !inCode) {
          cells.push(cur.trim());
          cur = "";
          continue;
        }
        cur += ch;
      }
      cells.push(cur.trim());
      return cells;
    }

    function renderTable(rows) {
      const head = splitRow(rows[0]);
      const aligns = splitRow(rows[1]).map((cell) => {
        const left = cell.startsWith(":");
        const right = cell.endsWith(":");
        return left && right ? "center" : right ? "right" : left ? "left" : "";
      });
      const cell = (tag, text, k) => {
        const align = aligns[k] ? ` style="text-align:${aligns[k]}"` : "";
        return `<${tag}${align}>${inline(text || "")}</${tag}>`;
      };
      const thead = `<thead><tr>${head.map((h, k) => cell("th", h, k)).join("")}</tr></thead>`;
      const body = rows
        .slice(2)
        .map((row) => {
          const cells = splitRow(row);
          return `<tr>${head.map((_, k) => cell("td", cells[k], k)).join("")}</tr>`;
        })
        .join("");
      return `<div class="md-table-wrap"><table>${thead}<tbody>${body}</tbody></table></div>`;
    }

    function renderParagraph(text) {
      if (/^\s*!\[[^\]]*\]\([^)]+\)\s*$/.test(text)) {
        return `<figure class="md-figure">${inline(text.trim())}</figure>`;
      }
      return `<p>${inline(text)}</p>`;
    }

    function parseList(lines, start) {
      const first = LIST_RE.exec(lines[start]);
      const indent = first[1].length;
      const ordered = /\d/.test(first[2]);
      const items = [];
      let i = start;
      while (i < lines.length) {
        const m = LIST_RE.exec(lines[i]);
        if (!m || m[1].length !== indent || /\d/.test(m[2]) !== ordered) break;
        const item = [m[3]];
        i++;
        while (i < lines.length) {
          const line = lines[i];
          if (/^\s*$/.test(line)) {
            const next = lines[i + 1];
            if (next !== undefined && indentOf(next) > indent && !/^\s*$/.test(next)) {
              item.push("");
              i++;
              continue;
            }
            break;
          }
          const lm = LIST_RE.exec(line);
          if (lm && lm[1].length <= indent) break;
          if (!lm && indentOf(line) <= indent && startsBlock(line, lines[i + 1])) break;
          item.push(line.slice(Math.min(indentOf(line), indent + 2)));
          i++;
        }
        items.push(item);
      }
      const tag = ordered ? "ol" : "ul";
      const startNo = ordered ? parseInt(first[2], 10) : 1;
      const html = items
        .map((item) => {
          const blocky = item.slice(1).some((l) => LIST_RE.test(l) || FENCE_RE.test(l) || l === "");
          return `<li>${blocky ? renderBlocks(item) : inline(item.join("\n"))}</li>`;
        })
        .join("");
      return { html: `<${tag}${ordered && startNo !== 1 ? ` start="${startNo}"` : ""}>${html}</${tag}>`, next: i };
    }

    function renderBlocks(lines) {
      const out = [];
      let i = 0;
      while (i < lines.length) {
        const line = lines[i];
        if (/^\s*$/.test(line)) {
          i++;
          continue;
        }
        if (/^\s*<!--/.test(line)) {
          while (i < lines.length && lines[i].indexOf("-->") === -1) i++;
          i++;
          continue;
        }
        let m = FENCE_RE.exec(line);
        if (m) {
          const fence = m[1];
          const lang = m[2];
          const body = [];
          i++;
          while (i < lines.length && !lines[i].trim().startsWith(fence)) body.push(lines[i++]);
          i++;
          out.push(`<pre class="md-pre"${lang ? ` data-lang="${escapeHtml(lang)}"` : ""}><code>${escapeHtml(body.join("\n"))}</code></pre>`);
          continue;
        }
        if (/^\s*\$\$/.test(line)) {
          const rest = line.trim().slice(2);
          let tex;
          if (rest.trim().endsWith("$$")) {
            tex = rest.trim().slice(0, -2);
            i++;
          } else {
            const body = [rest];
            i++;
            while (i < lines.length && !lines[i].trim().endsWith("$$")) body.push(lines[i++]);
            if (i < lines.length) body.push(lines[i++].trim().slice(0, -2));
            tex = body.join("\n");
          }
          out.push(`<div class="math-display">${texToHtml(tex)}</div>`);
          continue;
        }
        m = HEADING_RE.exec(line);
        if (m) {
          i++;
          const level = m[1].length;
          const text = plain(m[2]);
          if (level === 1 && !title) title = text;
          if (level === 1 && opts.skipTitle && !titleSkipped) {
            titleSkipped = true;
            continue;
          }
          const id = slugify(text);
          headings.push({ level, text, id });
          out.push(`<h${level} id="${id}">${inline(m[2])}</h${level}>`);
          continue;
        }
        if (HR_RE.test(line)) {
          out.push("<hr>");
          i++;
          continue;
        }
        if (line.trim().startsWith("|") && i + 1 < lines.length && DELIM_RE.test(lines[i + 1]) && lines[i + 1].includes("-")) {
          const rows = [line, lines[i + 1]];
          i += 2;
          while (i < lines.length && lines[i].trim().startsWith("|")) rows.push(lines[i++]);
          out.push(renderTable(rows));
          continue;
        }
        if (/^\s*>/.test(line)) {
          const body = [];
          while (i < lines.length && /^\s*>/.test(lines[i])) body.push(lines[i++].replace(/^\s*>\s?/, ""));
          out.push(`<blockquote>${renderBlocks(body)}</blockquote>`);
          continue;
        }
        if (LIST_RE.test(line)) {
          const list = parseList(lines, i);
          out.push(list.html);
          i = list.next;
          continue;
        }
        const para = [line];
        i++;
        while (i < lines.length && !startsBlock(lines[i], lines[i + 1])) para.push(lines[i++]);
        out.push(renderParagraph(para.join("\n")));
      }
      return out.join("\n");
    }

    const html = renderBlocks(lines);
    return { html, headings, title };
  }

  root.YISHAN_MD = { render, texToHtml, escapeHtml };
})(typeof window !== "undefined" ? window : globalThis);
