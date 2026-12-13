/**
 * ============================================================================
 * CipherMind Lab — Single Data Interface (唯一数据配置文件)
 * ============================================================================
 *
 * Supports lightweight math superscript notation `^{...}` rendered cleanly as <sup>.
 * Every relative path in `materials`, `reportPath`, `routePath`, `verifyPath`, and `dir`
 * is automatically resolved to a GitHub URL and checked by `verify_all.py`.
 *
 * Optional per-result display fields:
 *   overview     home-page row with its prior round/step record, citation and improvement.
 *                Set overview.listed to false to keep a report available only in the report collection.
 *   shortTitle   compact label used in the report breadcrumb
 *
 * Kept as data, not displayed at present (the full comparison lives in each report page):
 *   summary      two-sentence brief
 *   comparisons  [{ caption, columns, rows }] comparison with prior work; rows with ours: true mark our results
 *   keyFigures   headline numbers
 *   improvements [{ metric, before, after, ... }] log2 before/after exponents
 *   figure       technical-route image inside docs/reports/<id>/ (copied by sync_reports.py)
 *
 * Reports are served from docs/reports/<id>/content.js. Set reportPath only when
 * the same version of the source document is available in the public repository.
 */

window.YISHAN_CONFIG = {
  repoOwner: "SDUciphermind",
  repoName: "CiphermindCryptanalysis",
  repoUrl: "https://github.com/SDUciphermind/CiphermindCryptanalysis",
  branch: "main",
  verifyAnchor: "#verify-the-results",
  paperUrl: "",

  lab: {
    en: "CipherMind Lab",
    zh: "CipherMind Lab",
  },

  projectName: {
    en: "CipherMind Lab",
    zh: "CipherMind Lab",
  },

  subtitle: {
    en: "AI for Crypto",
    zh: "AI for Crypto",
  },

  globalVerifyCommand: [
    "git clone https://github.com/SDUciphermind/CiphermindCryptanalysis.git &&",
    "cd CiphermindCryptanalysis &&",
    "python3 -B verify_all.py",
  ].join("\n"),
};

/**
 * Algorithm families used in the research result tables.
 */
window.YISHAN_ALGORITHMS = [
  {
    id: "sha3",
    name: "SHA-3",
    shortName: "SHA-3",
    tone: "indigo",
    dir: "sha3",
    verifyPath: "sha3/verify_results.py",
    variants: "SHA3-224, SHA3-256, SHA3-384, SHAKE128",
    description: {
      en: "Reduced-round classical fixed-IV collisions on SHA3-224, SHA3-256, SHA3-384 and SHAKE128.",
      zh: "SHA3-224、SHA3-256、SHA3-384 与 SHAKE128 的缩减轮经典固定 IV 碰撞。",
    },
  },
  {
    id: "ascon",
    name: "ASCON",
    shortName: "ASCON",
    tone: "teal",
    dir: "ascon",
    verifyPath: "ascon/verify_results.py",
    variants: "Ascon-Hash256",
    description: {
      en: "First practical 5-round semi-free-start (SFS) and free-start (FS) collisions for Ascon-Hash256.",
      zh: "面向 5 轮 Ascon-Hash256 的首次实际半自由起始（SFS）与自由起始（FS）碰撞分析。",
    },
  },
  {
    id: "ripemd",
    name: "RIPEMD",
    shortName: "RIPEMD",
    tone: "blue",
    variants: "RIPEMD-128, RIPEMD-160",
    description: {
      en: "Practical semi-free-start collision on all 64 steps of RIPEMD-128 and practical free-start collision on the first 58 steps of RIPEMD-160.",
      zh: "RIPEMD-128 完整 64 步实际半自由起始碰撞，以及 RIPEMD-160 前 58 步实际自由起始碰撞。",
    },
  },
  {
    id: "monolith",
    category: "hash",
    name: "Monolith-64",
    shortName: "Monolith-64",
    tone: "amber",
    variants: "Monolith-64",
    description: {
      en: "Practical 3-round collisions on the Monolith-64 compression function and semi-free-start sponge.",
      zh: "3 轮 Monolith-64 压缩函数实际碰撞与海绵模式实际半自由起始碰撞。",
    },
  },
  {
    id: "tip4",
    category: "hash",
    name: "Tip4",
    shortName: "Tip4",
    tone: "rose",
    variants: "Tip4",
    description: {
      en: "Practical 3-round Tip4 collisions in both fixed- and variable-length modes.",
      zh: "3 轮 Tip4 定长与变长模式实际碰撞。",
    },
  },
  {
    id: "present",
    category: "block",
    name: "PRESENT",
    shortName: "PRESENT",
    tone: "blue",
    variants: "PRESENT-128, PRESENT-80",
    description: {
      en: "Multidimensional linear key recovery with spectral puncturing on full-round PRESENT.",
      zh: "基于谱打孔的多维线性密钥恢复，面向全轮 PRESENT。",
    },
  },
];

/**
 * Papers cited on the home page. Any [KEY] or [KEY1, KEY2] in displayed text links to `url`
 * (same references as the reports' References sections).
 */
window.YISHAN_REFERENCES = {
  HWL26: {
    url: "https://doi.org/10.46586/tosc.v2026.i1.318-344",
    title: "Hou, Wang and Liu. Walsh Spectrum Puncturing Revisited. IACR ToSC 2026(1)",
  },
  WLW24: {
    url: "https://doi.org/10.1109/TIT.2024.3474701",
    title: "Wu, Li and Wang. Improved Linear Key Recovery Attacks on PRESENT. IEEE Transactions on Information Theory 70(12), 2024",
  },
  DDS13: {
    url: "https://doi.org/10.1007/978-3-662-43933-3_12",
    title: "Dinur, Dunkelman and Shamir. Collision Attacks on Up to 5 Rounds of SHA-3 Using Generalized Internal Differentials. FSE 2013",
  },
  HBDM22: {
    url: "https://doi.org/10.46586/tosc.v2022.i3.239-270",
    title: "Huang et al. Finding Collisions against 4-Round SHA-3-384 in Practical Time. IACR ToSC 2022(3); FSE 2023",
  },
  CHCW26: {
    url: "https://doi.org/10.1007/978-3-032-22931-1_11",
    title: "Cui et al. Improved Collision Attacks on 4-Round SHA3-384. CT-RSAC 2026",
  },
  GLST22: {
    url: "https://doi.org/10.1007/978-3-031-22969-5_22",
    title: "Guo et al. Exploring SAT for Cryptanalysis: (Quantum) Collision Attacks against 6-Round SHA-3. ASIACRYPT 2022",
  },
  TSGWGX26: {
    url: "https://eprint.iacr.org/2026/2107",
    title: "Tu et al. Enhancing SAT Solving to Find (Near) Collisions in 6-Round SHA-3 Variants. IACR ePrint 2026/2107",
  },
  LLLQS25: {
    url: "https://doi.org/10.46586/tosc.v2025.i3.577-632",
    title: "Liu et al. SAT-Based Space Partitioning and Applications to Ascon-Hash256 Cryptanalysis. IACR ToSC 2025(3); FSE 2026",
  },
  FLYS25: {
    url: "https://doi.org/10.1186/s42400-024-00340-7",
    title: "Fu et al. Preimage and collision attacks on reduced Ascon using algebraic strategies. Cybersecurity 8, 2025",
  },
  DEMS19: {
    url: "https://eprint.iacr.org/2024/908",
    title: "Dobraunig et al. Preliminary Analysis of Ascon-Xof and Ascon-Hash. Technical report, 2019",
  },
  ZHL24: {
    url: "https://eprint.iacr.org/2024/1136",
    title: "Zhang, Hou and Liu. Probabilistic Linearization: Internal Differential Collisions in up to 6 Rounds of SHA-3. CRYPTO 2024",
  },
  "GLL+20": {
    url: "https://doi.org/10.1007/s00145-019-09313-3",
    title: "Guo et al. Practical Collision Attacks against Round-Reduced SHA-3. Journal of Cryptology 33(1), 2020",
  },
  LP13: {
    url: "https://doi.org/10.1007/978-3-642-38348-9_14",
    title: "Landelle and Peyrin. Cryptanalysis of Full RIPEMD-128. EUROCRYPT 2013",
  },
  LYLY25: {
    url: "https://doi.org/10.46586/tosc.v2025.i2.16-33",
    title: "Lu et al. Collision Attacks on Reduced RIPEMD-128. IACR ToSC 2025(2), Table 13",
  },
  "BJGP25": {
    url: "https://doi.org/10.46586/tosc.v2025.i3.337-367",
    title: "Bak et al. Attacking Split-and-Lookup-Based Primitives Using Probabilistic Polynomial System Solving: Applications to Round-Reduced Monolith and Full-Round Skyscraper. IACR ToSC 2025(3), §5.5.2",
  },
  "LKG+24": {
    url: "https://doi.org/10.46586/tosc.v2024.i4.97-137",
    title: "Liu et al. Opening the Blackbox: Collision Attacks on Round-Reduced Tip5, Tip4, Tip4' and Monolith. IACR ToSC 2024(4), §§5.3, 7.3",
  },
  "ZLW+25": {
    url: "https://eprint.iacr.org/2025/1531",
    title: "Zhang et al. Improved Semi-Free-Start Collision Attacks on RIPEMD-160. ASIACRYPT 2025",
  },
};

/**
 * Theoretical results have their own section on the home page. Practical results appear
 * in the full-round section when fullRound is true and in the reduced-round section otherwise.
 * overview.sota.value is the visible label for the cited baseline. The step or round count is the fallback.
 */
window.YISHAN_RESULTS = [
  {
    id: "sha3-384-4r",
    algorithm: "sha3",
    primitive: "SHA3-384",
    witnessCount: 1,

    title: {
      en: "First Practical Collisions on 4-Round SHA3-384",
      zh: "4 轮 SHA3-384 首次实际碰撞",
    },
    parameters: {
      en: "SHA3-384 · 4 rounds · 2 padded blocks · 384-bit digest",
      zh: "SHA3-384 · 4 轮 · 两块填充消息 · 完整 384 比特摘要",
    },
    model: {
      en: "Classical Fixed-IV Collision",
      zh: "经典固定 IV 碰撞",
    },
    shortTitle: {
      en: "4-round SHA3-384 · fixed-IV collision",
      zh: "4 轮 SHA3-384 · 固定 IV 碰撞",
    },
    overview: {
      name: { en: "First practical 4-round SHA3-384 collision", zh: "首次 4 轮 SHA3-384 实际碰撞" },
      time: "≈ 2^{39.9}",
      sota: { rounds: 3, value: { en: "3 rounds, practical collision", zh: "3 轮实际碰撞" }, cite: "DDS13" },
      gain: { en: "+1 round", zh: "增加 1 轮" },
    },
    summary: {
      en: "First practical full 384-bit collisions on 4-round SHA3-384 under the standard fixed IV, domain separation and padding. Jointly selecting the differential trail and the connector, and retaining two disjoint 2-round continuations, reduces the time complexity to ≈ 2^{39.9} 4-round permutation calls, versus 2^{56.11} for the previous best attack [CHCW26].",
      zh: "首次在标准固定 IV、域分离与填充规则下给出 4 轮 SHA3-384 的完整 384 比特实际碰撞。通过联合选取差分路径与连接器，并保留两条互不相交的 2 轮后续差分，时间复杂度降至约 2^{39.9}（以 4 轮置换计算为单位），而此前最优攻击 [CHCW26] 为 2^{56.11}。",
    },
    comparisons: [
      {
        caption: { en: "Comparison with previous collision attacks (time in 4-round permutation calls)", zh: "与已有碰撞攻击的对比（时间复杂度以 4 轮置换计算为单位）" },
        columns: [
          { en: "Attack", zh: "攻击" },
          { en: "Time complexity", zh: "时间复杂度", align: "right" },
          { en: "Memory (prefixes)", zh: "存储复杂度（前缀数）", align: "right" },
          { en: "Full collision pairs", zh: "完整碰撞对" },
        ],
        rows: [
          { cells: [{ en: "Huang et al. [HBDM22], FSE 2023 · 1660-bit messages", zh: "Huang 等 [HBDM22]，FSE 2023 · 1660 比特消息" }, "2^{59.64}", "2^{45.92}", { en: "None reported", zh: "未给出" }] },
          { cells: [{ en: "Cui et al. [CHCW26], CT-RSAC 2026 · 1660-bit messages", zh: "Cui 等 [CHCW26]，CT-RSAC 2026 · 1660 比特消息" }, "2^{56.11}", "2^{45.92}", { en: "None reported", zh: "未给出" }] },
          { ours: true, cells: [{ en: "Ours · 1660-bit messages", zh: "我们 · 1660 比特消息" }, "≈ 2^{39.9}", "2^{28}", { en: "1 pair in 13.50 s", zh: "13.50 s 得到 1 对" }] },
          { ours: true, cells: [{ en: "Ours · 207-byte messages", zh: "我们 · 207 字节消息" }, "≈ 2^{40.4}", "2^{30}", { en: "4 pairs in 20.29 s", zh: "20.29 s 得到 4 对" }] },
        ],
      },
    ],
    improvements: [
      {
        metric: { en: "Time complexity (4-round permutation calls)", zh: "时间复杂度（4 轮置换计算）" },
        before: 56.11,
        after: 39.9,
        beforeLabel: { en: "Previous best [CHCW26]", zh: "此前最优攻击 [CHCW26]" },
        afterLabel: { en: "Ours", zh: "我们" },
      },
      {
        metric: { en: "Memory complexity (stored prefixes, 1660-bit messages)", zh: "存储复杂度（前缀数，1660 比特消息）" },
        before: 45.92,
        after: 28,
        beforeLabel: { en: "Previous attacks", zh: "已有攻击" },
        afterLabel: { en: "Ours", zh: "我们" },
      },
    ],
    keyFigures: [
      { label: { en: "Time complexity", zh: "时间复杂度" }, value: "≈ 2^{39.9}", note: { en: "previous best 2^{56.11} [CHCW26], 16.2 bits lower", zh: "此前最优 2^{56.11} [CHCW26]，降低 16.2 比特" } },
      { label: { en: "Runtime, one 1660-bit pair", zh: "1 对 1660 比特碰撞耗时" }, value: "13.50 s", note: { en: "1× RTX PRO 6000 GPU", zh: "单卡 RTX PRO 6000" } },
      { label: { en: "207-byte messages", zh: "207 字节消息" }, value: { en: "4 pairs", zh: "4 对" }, note: { en: "found in a single 20.29 s run", zh: "单次运行 20.29 s 内得到" } },
      { label: { en: "Memory complexity", zh: "存储复杂度" }, value: "2^{28}", note: { en: "previous best 2^{45.92} [HBDM22, CHCW26], 17.9 bits lower", zh: "此前最优 2^{45.92} [HBDM22, CHCW26]，降低 17.9 比特" } },
    ],

    reportPath: "sha3/sha3-384-4r/abstract_4r_sha3_384_practical_collision.md",
    routePath: "sha3/sha3-384-4r/figures/technical_route.png",
    verifyPath: "sha3/sha3-384-4r/verification/verify_collisions.py",
    verifyCommand: "python3 -B sha3/sha3-384-4r/verification/verify_collisions.py",
    figure: {
      src: "reports/sha3-384-4r/figures/technical_route.png",
      width: 1210,
      height: 546,
      alt: {
        en: "Technical route: a 1-round connector (round 0) followed by a 3-round two-path differential (rounds 1–3), with p_suffix = 2^-39 and a zero 384-bit digest difference.",
        zh: "技术路线：1 轮连接器（第 0 轮）后接 3 轮双分支差分路径（第 1–3 轮），后缀差分概率 2^-39，384 比特摘要差分为零。",
      },
    },

    materials: [
      { label: { en: "Full Report", zh: "完整报告" }, path: "sha3/sha3-384-4r/abstract_4r_sha3_384_practical_collision.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "sha3/sha3-384-4r/figures/technical_route.png", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "sha3/sha3-384-4r/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "sha3/sha3-384-4r/tables", isDir: true },
      { label: { en: "Verification", zh: "碰撞见证与验证" }, path: "sha3/sha3-384-4r/verification", isDir: true },
    ],
  },
  {
    id: "shake128-6r",
    algorithm: "sha3",
    primitive: "SHAKE128",
    witnessCount: 0,
    theoretical: true,

    title: {
      en: "6-Round SHAKE128 Theoretical Collision Attack",
      zh: "6 轮 SHAKE128 理论碰撞攻击",
    },
    parameters: {
      en: "SHAKE128 · 6 rounds · one 1338-bit block · 256-bit digest",
      zh: "SHAKE128 · 6 轮 · 单块 1338 比特消息 · 完整 256 比特摘要",
    },
    model: {
      en: "Classical Collision",
      zh: "经典碰撞",
    },
    shortTitle: {
      en: "6-round SHAKE128 · theoretical collision attack",
      zh: "6 轮 SHAKE128 · 理论碰撞攻击",
    },
    overview: {
      name: { en: "6-round SHAKE128 theoretical collision attack", zh: "6 轮 SHAKE128 理论碰撞攻击" },
      time: "2^{79.70}",
      sota: { rounds: 6, value: { en: "6 rounds, theoretical complexity 2^{121}", zh: "6 轮理论复杂度 2^{121}" }, cite: "TSGWGX26" },
      gain: { en: "41.3 bits lower", zh: "降低 41.3 比特" },
    },
    summary: {
      en: "For 6-round SHAKE128 with the full 256-bit digest and one 1338-bit block, the estimated collision cost drops from 2^{121} [TSGWGX26] and 2^{123.5} [GLST22] to 2^{79.70} 6-round evaluations (standardized 56k-bit operation model, exact early abort), 2^{80.92} in a constructive word-operation model with no early abort, and 2^{84.20}–2^{84.53} after wall-clock calibration. No complete collision is exhibited; 64 oracle-verified early-abort survivors are supplied as witness data.",
      zh: "针对完整 256 比特摘要、单块 1338 比特消息的 6 轮 SHAKE128，碰撞攻击的估计代价由 2^{121} [TSGWGX26] 与 2^{123.5} [GLST22] 降至 2^{79.70} 次 6 轮计算（标准化 56k 比特操作模型，精确早停因子）；在不假设早停的构造性字操作模型下为 2^{80.92}，按实测墙钟校准为 2^{84.20}–2^{84.53}。本结果未给出完整碰撞，仅提供 64 组经独立验证的早停幸存对作为见证数据。",
    },
    comparisons: [
      {
        caption: { en: "Full 256-bit collision attacks on 6-round SHAKE128 (total work in 6-round evaluations)", zh: "6 轮 SHAKE128 完整 256 比特碰撞攻击对比（总工作量以 6 轮计算为单位）" },
        columns: [
          { en: "Attack", zh: "攻击" },
          { en: "Total work", zh: "总工作量", align: "right" },
          { en: "Connectors", zh: "连接器" },
        ],
        rows: [
          { cells: [{ en: "Guo et al. [GLST22], ASIACRYPT 2022", zh: "Guo 等 [GLST22]，ASIACRYPT 2022" }, "2^{123.5}", { en: "2^{105} extrapolated", zh: "2^{105} 个（外推）" }] },
          { cells: [{ en: "Tu et al. [TSGWGX26], ePrint 2026/2107", zh: "Tu 等 [TSGWGX26]，ePrint 2026/2107" }, "2^{121}", { en: "≈ 2^{105} implied", zh: "约 2^{105} 个（由其计算推得）" }] },
          { ours: true, cells: [{ en: "Ours · BitOp-56k, exact early abort", zh: "我们 · BitOp-56k，精确早停因子" }, "2^{79.70}", { en: "4 explicit", zh: "4 个（显式存储）" }] },
          { ours: true, cells: [{ en: "Ours · WordOp-64b, no early abort assumed", zh: "我们 · WordOp-64b，不假设早停" }, "2^{80.92}", { en: "4 explicit", zh: "4 个（显式存储）" }] },
          { ours: true, cells: [{ en: "Ours · wall-clock calibrated (C++17)", zh: "我们 · 墙钟校准（C++17 实现）" }, "2^{84.20}–2^{84.53}", { en: "4 explicit", zh: "4 个（显式存储）" }] },
        ],
      },
    ],
    improvements: [
      {
        metric: { en: "Estimated total work (6-round evaluations)", zh: "估计总工作量（6 轮计算）" },
        before: 121,
        after: 79.70,
        beforeLabel: { en: "Previous best [TSGWGX26]", zh: "此前最优 [TSGWGX26]" },
        afterLabel: { en: "Ours (BitOp-56k)", zh: "我们（BitOp-56k）" },
      },
    ],
    keyFigures: [
      { label: { en: "Time complexity", zh: "时间复杂度" }, value: "2^{79.70}", note: { en: "previous best 2^{121} [TSGWGX26], 41.3 bits lower", zh: "此前最优 2^{121} [TSGWGX26]，降低 41.3 比特" } },
      { label: { en: "No early abort assumed", zh: "不假设早停" }, value: "2^{80.92}", note: { en: "constructive WordOp-64b model (2^{81.95} without BMI2)", zh: "构造性 WordOp-64b 模型（无 BMI2 时为 2^{81.95}）" } },
      { label: { en: "Wall-clock calibrated", zh: "墙钟校准" }, value: "2^{84.20}–2^{84.53}", note: { en: "two x86-64 CPUs", zh: "两款 x86-64 CPU" } },
      { label: { en: "Witness data", zh: "见证数据" }, value: { en: "64 survivors", zh: "64 组幸存对" }, note: { en: "early-abort survivors, not full collisions", zh: "早停幸存对，并非完整碰撞" } },
    ],

    reportPath: "sha3/shake128-6r/abstract_6r_shake128_d256_collision_cost.md",
    routePath: "sha3/shake128-6r/figures/technical_route.svg",
    verifyPath: "sha3/shake128-6r/verification/verify_survivor_pair.py",
    verifyCommand: "python3 -B sha3/shake128-6r/verification/verify_survivor_pair.py --markdown sha3/shake128-6r/abstract_6r_shake128_d256_collision_cost.md",
    figure: {
      src: "reports/shake128-6r/figures/technical_route.svg",
      width: 900,
      height: 360,
      alt: {
        en: "Technical route: an explicitly stored 2-round connector feeds the 3-round colliding tail of GLST22; 38 unabsorbed third-round conditions and a 2^-51 clustered suffix weight lead to a zero 256-bit digest difference.",
        zh: "技术路线：显式存储的 2 轮连接器接入 GLST22 的 3 轮碰撞尾部；剩余 38 个第 3 轮条件与 2^-51 的聚簇后缀重量，最终使 256 比特摘要差分为零。",
      },
    },

    materials: [
      { label: { en: "Full Report", zh: "完整报告" }, path: "sha3/shake128-6r/abstract_6r_shake128_d256_collision_cost.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "sha3/shake128-6r/figures/technical_route.svg", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "sha3/shake128-6r/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "sha3/shake128-6r/tables", isDir: true },
      { label: { en: "Verification", zh: "早停幸存对与验证" }, path: "sha3/shake128-6r/verification", isDir: true },
    ],
  },
  {
    id: "sha3-224-6r",
    algorithm: "sha3",
    primitive: "SHA3-224",
    witnessCount: 0,
    theoretical: true,
    title: { en: "6-Round SHA3-224 Theoretical Collision Attack", zh: "6 轮 SHA3-224 理论碰撞攻击" },
    shortTitle: { en: "6-round SHA3-224", zh: "6 轮 SHA3-224" },
    parameters: {
      en: "SHA3-224 · 6 rounds · one 143-byte message block · 224-bit digest",
      zh: "SHA3-224 · 6 轮 · 单块 143 字节消息 · 224 比特摘要",
    },
    model: { en: "Classical fixed-IV collision", zh: "经典固定 IV 碰撞" },
    overview: {
      name: { en: "6-round SHA3-224 theoretical collision attack", zh: "6 轮 SHA3-224 理论碰撞攻击" },
      time: "2^{108.57}",
      sota: { rounds: 5, value: { en: "5 rounds, practical collision", zh: "5 轮实际碰撞" }, cite: "GLL+20" },
      gain: { en: "+1 round (theoretical)", zh: "增加 1 轮（理论）" },
    },
  },
  {
    id: "sha3-256-6r",
    algorithm: "sha3",
    primitive: "SHA3-256",
    witnessCount: 0,
    theoretical: true,
    title: { en: "6-Round SHA3-256 Theoretical Collision Attack", zh: "6 轮 SHA3-256 理论碰撞攻击" },
    shortTitle: { en: "6-round SHA3-256", zh: "6 轮 SHA3-256" },
    parameters: {
      en: "SHA3-256 · 6 rounds · one 1084-bit message block · 256-bit digest",
      zh: "SHA3-256 · 6 轮 · 单块 1084 比特消息 · 256 比特摘要",
    },
    model: { en: "Classical fixed-IV collision", zh: "经典固定 IV 碰撞" },
    overview: {
      name: { en: "6-round SHA3-256 theoretical collision attack", zh: "6 轮 SHA3-256 理论碰撞攻击" },
      time: "2^{109.43}",
      sota: { rounds: 5, value: { en: "5 rounds, practical collision", zh: "5 轮实际碰撞" }, cite: "GLL+20" },
      gain: { en: "+1 round (theoretical)", zh: "增加 1 轮（理论）" },
    },
  },
  {
    id: "ascon-hash256-6r-sfs",
    algorithm: "ascon",
    primitive: "Ascon-Hash256",
    witnessCount: 6,

    title: {
      en: "First Practical 6-Round Semi-Free-Start Collisions for Ascon-Hash256",
      zh: "6 轮 Ascon-Hash256 首次实际半自由起始碰撞",
    },
    parameters: {
      en: "Ascon-Hash256 · 6 rounds · 2×64-bit blocks · 256-bit digest",
      zh: "Ascon-Hash256 · 6 轮 · 两块 64 比特消息 · 完整 256 比特摘要",
    },
    model: {
      en: "Semi-Free-Start (SFS) Collision",
      zh: "半自由起始（SFS）碰撞",
    },
    shortTitle: {
      en: "6-round Ascon-Hash256 · semi-free-start collision",
      zh: "6 轮 Ascon-Hash256 · 半自由起始碰撞",
    },
    overview: {
      name: { en: "First practical 6-round Ascon-Hash256 SFS collision", zh: "首次 6 轮 Ascon-Hash256 实际半自由起始碰撞" },
      time: "≈ 2^{43.15}",
      sota: { rounds: 4, value: { en: "4 rounds, practical semi-free-start collision", zh: "4 轮实际半自由起始碰撞" }, cite: "LLLQS25" },
      gain: { en: "+2 rounds", zh: "增加 2 轮" },
    },
    summary: {
      en: "First practical semi-free-start (SFS) collisions for 6-round Ascon-Hash256, extending the practical 3- and 4-round SFS collisions of Liu et al. [LLLQS25] by 2 rounds, with 6 collision witnesses (5 for the NIST Ascon-p[6] constants and 1 for the first 6 constants of Ascon-p[12]) that merge the full 320-bit state. A bitmask-tree solver reduces the yield-normalized online work from ≈ 2^{45.30} to ≈ 2^{43.15} p[6]-equivalents, and a separate run captured 3 new collisions in 480.49 s on 2 GPUs (mean 2^{43.96} p[6]-equivalents per collision).",
      zh: "首次给出 6 轮 Ascon-Hash256 的实际半自由起始（SFS）碰撞，将 Liu 等 [LLLQS25] 的 3 轮、4 轮实际 SFS 碰撞推进 2 轮；6 组碰撞见证（5 组使用 NIST Ascon-p[6] 常数，1 组使用 Ascon-p[12] 前 6 轮常数）均实现 320 比特内部状态完全合并。位掩码树求解器将按产出归一化的在线工作量由约 2^{45.30} 降至约 2^{43.15}（以 p[6] 计算等价为单位），另一次运行在 2 块 GPU 上 480.49 s 内捕获 3 组新碰撞（平均每组 2^{43.96} 次 p[6] 计算等价）。",
    },
    comparisons: [
      {
        caption: { en: "Practical semi-free-start collisions on Ascon-Hash256", zh: "Ascon-Hash256 实际半自由起始碰撞对比" },
        columns: [
          { en: "Attack", zh: "攻击" },
          { en: "Rounds", zh: "轮数", align: "right" },
          { en: "Online cost / trail metric", zh: "在线代价 / 差分路径指标" },
          { en: "Complete collisions", zh: "完整碰撞" },
        ],
        rows: [
          { cells: [{ en: "Dobraunig et al. [DEMS19], technical report 2019 · legacy Ascon-Hash", zh: "Dobraunig 等 [DEMS19]，2019 年技术报告 · 旧版 Ascon-Hash" }, "4", { en: "Practical; trail weight 295", zh: "实际可行；路径重量 295" }, { en: "1 pair", zh: "1 对" }] },
          { cells: [{ en: "Liu et al. [LLLQS25], FSE 2026", zh: "Liu 等 [LLLQS25]，FSE 2026" }, "3", { en: "Practical; trail weight 216", zh: "实际可行；路径重量 216" }, { en: "1 pair", zh: "1 对" }] },
          { cells: [{ en: "Liu et al. [LLLQS25], FSE 2026", zh: "Liu 等 [LLLQS25]，FSE 2026" }, "4", { en: "Practical; trail weight 250", zh: "实际可行；路径重量 250" }, { en: "1 pair", zh: "1 对" }] },
          { ours: true, cells: [{ en: "Ours · baseline v4.1", zh: "我们 · 基线 v4.1" }, "6", { en: "≈ 2^{45.30} p[6]-equivalents (yield-normalized)", zh: "约 2^{45.30} 次 p[6] 计算等价（按产出归一化）" }, { en: "NIST 1, NIST 2, Prefix 1", zh: "NIST 1、NIST 2、Prefix 1" }] },
          { ours: true, cells: [{ en: "Ours · bitmask tree v6.5", zh: "我们 · 位掩码树 v6.5" }, "6", { en: "≈ 2^{43.15} p[6]-equivalents (yield-normalized)", zh: "约 2^{43.15} 次 p[6] 计算等价（按产出归一化）" }, { en: "3 new NIST witnesses in 480.49 s (mean 2^{43.96})", zh: "480.49 s 得到 3 组新的 NIST 见证（平均 2^{43.96}）" }] },
        ],
      },
    ],
    improvements: [
      {
        metric: { en: "Online cost (p[6]-equivalents, yield-normalized benchmark)", zh: "在线代价（p[6] 计算等价，按产出归一化的基准）" },
        before: 45.30,
        after: 43.15,
        beforeLabel: { en: "Baseline v4.1", zh: "基线 v4.1" },
        afterLabel: { en: "Ours (bitmask tree v6.5)", zh: "我们（位掩码树 v6.5）" },
      },
    ],
    keyFigures: [
      { label: { en: "Time complexity", zh: "时间复杂度" }, value: "≈ 2^{43.15}", note: { en: "p[6]-equivalents, yield-normalized; baseline v4.1 ≈ 2^{45.30}, 2.15 bits lower", zh: "p[6] 计算等价，按产出归一化；基线 v4.1 约 2^{45.30}，降低 2.15 比特" } },
      { label: { en: "Collision witnesses", zh: "碰撞见证" }, value: { en: "6 witnesses", zh: "6 组" }, note: { en: "5 NIST p[6] + 1 prefix-6; 8 message representations", zh: "5 组 NIST p[6] + 1 组前缀 6 轮常数；共 8 种消息形式" } },
      { label: { en: "Runtime, 3 new collisions", zh: "3 组新碰撞耗时" }, value: "480.49 s", note: { en: "RTX 5080 + L20; mean 2^{43.96} p[6]-equivalents per collision", zh: "RTX 5080 + L20；平均每组 2^{43.96} 次 p[6] 计算等价" } },
      { label: { en: "Preprocessing", zh: "预处理" }, value: { en: "< 10 min", zh: "< 10 分钟" }, note: { en: "multicore CPU", zh: "多核 CPU" } },
    ],

    reportPath: "ascon/6r-ascon-hash256-sfs/abstract_6r_ascon_hash256_sfs_practical_collision.md",
    routePath: "ascon/6r-ascon-hash256-sfs/figures/technical_route.png",
    verifyPath: "ascon/6r-ascon-hash256-sfs/verification/verify_collisions.py",
    verifyCommand: "python3 -B ascon/6r-ascon-hash256-sfs/verification/verify_collisions.py",
    figure: {
      src: "reports/ascon-hash256-6r-sfs/figures/technical_route.png",
      width: 1139,
      height: 417,
      alt: {
        en: "Middle-out construction: a 2-round differential prefix (R0–R1, p_{0,1} ≈ 2^-18), a 3-round affine connector (R2–R4, p_4 ≈ 2^-11) and a 1-round tail (R5, p_5 ≈ 2^-8) leave a rate-only difference that the next message block cancels, merging the full 320-bit state.",
        zh: "由中间向两端的构造：2 轮差分前缀（R0–R1，p_{0,1} ≈ 2^-18）、3 轮仿射连接器（R2–R4，p_4 ≈ 2^-11）与 1 轮差分尾部（R5，p_5 ≈ 2^-8）只留下速率部分差分，由下一消息块抵消，实现 320 比特内部状态完全合并。",
      },
    },

    materials: [
      { label: { en: "Full Report", zh: "完整报告" }, path: "ascon/6r-ascon-hash256-sfs/abstract_6r_ascon_hash256_sfs_practical_collision.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "ascon/6r-ascon-hash256-sfs/figures/technical_route.png", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "ascon/6r-ascon-hash256-sfs/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "ascon/6r-ascon-hash256-sfs/tables", isDir: true },
      { label: { en: "Verification", zh: "碰撞见证与验证" }, path: "ascon/6r-ascon-hash256-sfs/verification", isDir: true },
    ],
  },
  {
    id: "ascon-hash256-5r-sfs",
    algorithm: "ascon",
    primitive: "Ascon-Hash256",
    witnessCount: 7,

    title: {
      en: "First Practical 5-Round Semi-Free-Start Collisions for Ascon-Hash256",
      zh: "5 轮 Ascon-Hash256 首次实际半自由起始碰撞",
    },
    parameters: {
      en: "Ascon-Hash256 · 5 rounds · 2×64-bit blocks · 256-bit digest",
      zh: "Ascon-Hash256 · 5 轮 · 两块 64 比特消息 · 完整 256 比特摘要",
    },
    model: {
      en: "Semi-Free-Start (SFS) Collision",
      zh: "半自由起始（SFS）碰撞",
    },
    shortTitle: {
      en: "5-round Ascon-Hash256 · semi-free-start collision",
      zh: "5 轮 Ascon-Hash256 · 半自由起始碰撞",
    },
    overview: {
      listed: false,
      name: { en: "First practical 5-round Ascon-Hash256 SFS collision", zh: "首次 5 轮 Ascon-Hash256 实际半自由起始碰撞" },
      time: "≈ 2^{37.25}",
      sota: { rounds: 4, value: { en: "4 rounds, practical semi-free-start collision", zh: "4 轮实际半自由起始碰撞" }, cite: "LLLQS25" },
      gain: { en: "+1 round", zh: "增加 1 轮" },
    },
    summary: {
      en: "First practical semi-free-start (SFS) collisions for 5-round Ascon-Hash256, extending the practical 3- and 4-round SFS collisions of Liu et al. [LLLQS25] to 5 rounds. Three new differential characteristics A, B and C yield seven complete collision pairs with a time complexity of ≈ 2^{37.25} 5-round permutation calls. Static guess-and-determine on Liu et al.'s weight-310 characteristic drops from 2^{85} to 2^{69}.",
      zh: "首次给出 5 轮 Ascon-Hash256 的实际半自由起始（SFS）碰撞，将 Liu 等 [LLLQS25] 的 3 轮、4 轮实际 SFS 碰撞推进到 5 轮。三条新差分特征 A、B、C 共给出 7 组完整碰撞对，时间复杂度约为 2^{37.25}（以 5 轮置换计算为单位）。在 Liu 等人重量为 310 的差分特征上，静态猜测-确定的复杂度由 2^{85} 降至 2^{69}。",
    },
    comparisons: [
      {
        caption: { en: "Practical semi-free-start collisions on Ascon-Hash256", zh: "Ascon-Hash256 实际半自由起始碰撞对比" },
        columns: [
          { en: "Attack", zh: "攻击" },
          { en: "Rounds", zh: "轮数", align: "right" },
          { en: "Complete collision pairs", zh: "完整碰撞对" },
        ],
        rows: [
          { cells: [{ en: "Liu et al. [LLLQS25], FSE 2026", zh: "Liu 等 [LLLQS25]，FSE 2026" }, "3", { en: "1 pair, weight-216 characteristic", zh: "1 对（差分特征重量 216）" }] },
          { cells: [{ en: "Liu et al. [LLLQS25], FSE 2026", zh: "Liu 等 [LLLQS25]，FSE 2026" }, "4", { en: "1 pair, weight-250 characteristic", zh: "1 对（差分特征重量 250）" }] },
          { ours: true, cells: [{ en: "Ours · characteristics A/B/C", zh: "我们 · 差分特征 A/B/C" }, "5", { en: "7 pairs", zh: "7 对" }] },
        ],
      },
      {
        caption: { en: "Static guess-and-determine on the prior weight-310 characteristic", zh: "原重量 310 差分特征上的静态猜测-确定" },
        columns: [
          { en: "Solver", zh: "求解器" },
          { en: "Remaining conditions", zh: "剩余条件数", align: "right" },
          { en: "Time complexity (candidate checks)", zh: "时间复杂度（候选解检验次数）", align: "right" },
        ],
        rows: [
          { cells: [{ en: "Reconstructed baseline", zh: "复现的基线求解器" }, "85", "2^{85}"] },
          { ours: true, cells: [{ en: "Our improved solver", zh: "我们的改进求解器" }, "69", "2^{69}"] },
        ],
      },
    ],
    improvements: [
      {
        metric: { en: "Static guess-and-determine, weight-310 characteristic [LLLQS25]", zh: "静态猜测-确定（重量 310 差分特征 [LLLQS25]）" },
        before: 85,
        after: 69,
        beforeLabel: { en: "Reconstructed baseline", zh: "复现基线" },
        afterLabel: { en: "Ours", zh: "我们" },
      },
    ],
    keyFigures: [
      { label: { en: "Time complexity", zh: "时间复杂度" }, value: "≈ 2^{37.25}" },
      { label: { en: "Complete collision pairs", zh: "完整碰撞对" }, value: { en: "7 pairs", zh: "7 对" }, note: { en: "differential characteristics A, B, C", zh: "差分特征 A、B、C" } },
      { label: { en: "Runtime, first-5 constants", zh: "耗时（前 5 轮常数）" }, value: "1.2 s", note: { en: "1× RTX PRO 6000 GPU", zh: "单卡 RTX PRO 6000" } },
      { label: { en: "Runtime, NIST last-5 constants", zh: "耗时（NIST 后 5 轮常数）" }, value: "14.6 s", note: { en: "1× RTX PRO 6000 GPU", zh: "单卡 RTX PRO 6000" } },
    ],

    reportPath: "ascon/5r-ascon-hash256-sfs/abstract_5r_ascon_hash256_sfs_practical_collision.md",
    routePath: "ascon/5r-ascon-hash256-sfs/figures/technical_route.png",
    verifyPath: "ascon/5r-ascon-hash256-sfs/verification/verify_collisions.py",
    verifyCommand: [
      "python3 -B ascon/5r-ascon-hash256-sfs/verification/verify_collisions.py \\",
      "  --markdown ascon/5r-ascon-hash256-sfs/abstract_5r_ascon_hash256_sfs_practical_collision.md \\",
      "  --negative-controls",
    ].join("\n"),
    figure: {
      src: "reports/ascon-hash256-5r-sfs/figures/technical_route.png",
      width: 996,
      height: 504,
      alt: {
        en: "Technical route for characteristic A: a 2-round differential prefix (R0–R1, q_DDT = 2^-18) and a 3-round algebraic connector (R2–R4), merging the full 320-bit state.",
        zh: "差分特征 A 的技术路线：2 轮差分前缀（R0–R1，q_DDT = 2^-18）后接 3 轮代数连接器（R2–R4），实现 320 比特内部状态的完全合并。",
      },
    },

    materials: [
      { label: { en: "Full Report", zh: "完整报告" }, path: "ascon/5r-ascon-hash256-sfs/abstract_5r_ascon_hash256_sfs_practical_collision.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "ascon/5r-ascon-hash256-sfs/figures/technical_route.png", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "ascon/5r-ascon-hash256-sfs/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "ascon/5r-ascon-hash256-sfs/tables", isDir: true },
      { label: { en: "Verification", zh: "碰撞见证与验证" }, path: "ascon/5r-ascon-hash256-sfs/verification", isDir: true },
    ],
  },
  {
    id: "ascon-hash256-5r-fs",
    algorithm: "ascon",
    primitive: "Ascon-Hash256",
    witnessCount: 37,

    title: {
      en: "First Practical 5-Round Free-Start Collisions for Ascon-Hash256",
      zh: "5 轮 Ascon-Hash256 首次实际自由起始碰撞",
    },
    parameters: {
      en: "Ascon-Hash256 · 5 rounds · NIST last-5 constants · 256-bit digest",
      zh: "Ascon-Hash256 · 5 轮 · NIST 后 5 轮常数 · 完整 256 比特摘要",
    },
    model: {
      en: "Free-Start (FS) Collision",
      zh: "自由起始（FS）碰撞",
    },
    shortTitle: {
      en: "5-round Ascon-Hash256 · free-start collision",
      zh: "5 轮 Ascon-Hash256 · 自由起始碰撞",
    },
    overview: {
      name: { en: "First practical 5-round Ascon-Hash256 FS collision", zh: "首次 5 轮 Ascon-Hash256 实际自由起始碰撞" },
      time: "2^{22}",
      sota: { rounds: 4, value: { en: "4 rounds, practical free-start collision", zh: "4 轮实际自由起始碰撞" }, cite: "FLYS25" },
      gain: { en: "+1 round", zh: "增加 1 轮" },
    },
    summary: {
      en: "First practical free-start (FS) collisions for 5-round Ascon-Hash256 with a prescribed input difference and full 256-bit digests. Backward partial-word partition absorption (B3PA) and the W299 differential characteristic reduce the time complexity of Fu et al.'s attack [FLYS25] from 2^{41} to 2^{22}; the implementation finds 20 complete collision pairs in 0.181 s.",
      zh: "首次给出指定输入差分、完整 256 比特摘要下 5 轮 Ascon-Hash256 的实际自由起始（FS）碰撞。借助反向部分字划分吸收（B3PA）与 W299 差分特征，Fu 等 [FLYS25] 攻击的时间复杂度由 2^{41} 降至 2^{22}；实现在 0.181 秒内得到 20 组完整碰撞对。",
    },
    comparisons: [
      {
        caption: { en: "Comparison with the previous best 5-round free-start attack", zh: "与此前最优 5 轮自由起始碰撞攻击的对比" },
        columns: [
          { en: "Attack", zh: "攻击" },
          { en: "Absorbed round-3 conditions", zh: "吸收的第 3 轮条件", align: "right" },
          { en: "Time complexity", zh: "时间复杂度", align: "right" },
          { en: "Complete collision pairs", zh: "完整碰撞对" },
        ],
        rows: [
          { cells: [{ en: "Previous best: Fu et al. [FLYS25]", zh: "此前最优：Fu 等 [FLYS25]" }, { en: "0 bits", zh: "0 比特" }, "2^{41}", { en: "None given", zh: "未给出" }] },
          { ours: true, cells: [{ en: "Step 1: original trail + B3PA", zh: "第 1 步：原差分路径 + B3PA" }, { en: "11 bits", zh: "11 比特" }, "2^{30}", { en: "5 pairs in 1.520 s", zh: "1.520 s 得到 5 对" }] },
          { ours: true, cells: [{ en: "Step 2: W299 + B3PA", zh: "第 2 步：W299 差分特征 + B3PA" }, { en: "19 bits", zh: "19 比特" }, "2^{22}", { en: "20 pairs in 0.181 s", zh: "0.181 s 得到 20 对" }] },
        ],
      },
    ],
    improvements: [
      {
        metric: { en: "Time complexity", zh: "时间复杂度" },
        before: 41,
        after: 22,
        beforeLabel: { en: "Fu et al. [FLYS25]", zh: "Fu 等 [FLYS25]" },
        afterLabel: { en: "Ours (W299)", zh: "我们（W299）" },
      },
    ],
    keyFigures: [
      { label: { en: "Time complexity", zh: "时间复杂度" }, value: "2^{22}", note: { en: "previous best 2^{41} [FLYS25], 19 bits lower", zh: "此前最优 2^{41} [FLYS25]，降低 19 比特" } },
      { label: { en: "Time complexity incl. elimination overhead", zh: "时间复杂度（计入消元开销）" }, value: "≈ 2^{23.67}" },
      { label: { en: "Runtime, 20 complete pairs", zh: "20 组完整碰撞耗时" }, value: "0.181 s", note: { en: "W299 implementation", zh: "W299 实现" } },
      { label: { en: "Distinct collision pairs", zh: "不同碰撞对" }, value: { en: "37 pairs", zh: "37 对" }, note: { en: "over four configurations", zh: "四组配置累计" } },
    ],

    reportPath: "ascon/5r-ascon-hash256-fs/abstract_5r_ascon_hash256_fs_practical_collision.md",
    routePath: "ascon/5r-ascon-hash256-fs/figures/technical_route.png",
    verifyPath: "ascon/5r-ascon-hash256-fs/verification/verify_collisions.py",
    verifyCommand: "python3 -B ascon/5r-ascon-hash256-fs/verification/verify_collisions.py",
    figure: {
      src: "reports/ascon-hash256-5r-fs/figures/technical_route.png",
      width: 963,
      height: 391,
      alt: {
        en: "W299 construction: a 2-round prefix (R1–R2), round 3 with absorbed (B3PA) and residual conditions, and a probability-1 connector (R4–R5) that merges the state.",
        zh: "W299 构造：2 轮差分前缀（R1–R2）；第 3 轮条件部分由 B3PA 吸收、其余为剩余条件；再由概率为 1 的连接器（R4–R5）完成内部状态合并。",
      },
    },

    materials: [
      { label: { en: "Full Report", zh: "完整报告" }, path: "ascon/5r-ascon-hash256-fs/abstract_5r_ascon_hash256_fs_practical_collision.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "ascon/5r-ascon-hash256-fs/figures/technical_route.png", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "ascon/5r-ascon-hash256-fs/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "ascon/5r-ascon-hash256-fs/tables", isDir: true },
      { label: { en: "Verification", zh: "碰撞见证与验证" }, path: "ascon/5r-ascon-hash256-fs/verification", isDir: true },
    ],
  },
  {
    id: "monolith64-3r-comp",
    algorithm: "monolith",
    primitive: "Monolith-64",
    witnessCount: 10,
    title: {
      en: "First Practical Collision on the 3-Round Monolith-64 Compression Function",
      zh: "首次 3 轮 Monolith-64 压缩函数实际碰撞",
    },
    shortTitle: { en: "3-round Monolith-64 · compression", zh: "3 轮 Monolith-64 · 压缩函数" },
    parameters: {
      en: "Monolith-64 · 3 of 6 rounds · 2-to-1 compression · 256-bit output",
      zh: "Monolith-64 · 3 轮（全轮 6 轮） · 二合一压缩函数 · 256 比特输出",
    },
    model: { en: "Compression function collision", zh: "压缩函数碰撞" },
    overview: {
      name: { en: "First practical 3-round Monolith-64 compression function collision", zh: "首次 3 轮 Monolith-64 压缩函数实际碰撞" },
      sota: { rounds: 2, value: { en: "2 rounds, theoretical collision", zh: "2 轮理论碰撞" }, cite: "BJGP25" },
      gain: { en: "+1 round", zh: "增加 1 轮" },
    },
    downloadPath: "reports/monolith64-3r-comp/monolith64-3r-comp.zip",
  },
  {
    id: "tip4-3r-official-modes",
    algorithm: "tip4",
    primitive: "Tip4",
    witnessCount: 2,
    title: {
      en: "First Practical Full Collisions on 3-Round Tip4 in Both Fixed- and Variable-Length Modes",
      zh: "首次 3 轮 Tip4 定长与变长模式实际碰撞",
    },
    shortTitle: { en: "3-round Tip4 · both modes", zh: "3 轮 Tip4 · 定长与变长模式" },
    parameters: {
      en: "Tip4 · 3 of 5 rounds · fixed- and variable-length inputs · 256-bit digest",
      zh: "Tip4 · 3 轮（全轮 5 轮） · 定长与变长输入 · 256 比特摘要",
    },
    model: { en: "Full 256-bit collisions", zh: "256 比特完整碰撞" },
    overview: {
      name: { en: "First practical 3-round Tip4 collisions in both fixed- and variable-length modes", zh: "首次 3 轮 Tip4 定长与变长模式实际碰撞" },
      sota: { rounds: 3, value: { en: "3 rounds, practical fixed-length near-collision", zh: "3 轮定长模式实际近碰撞" }, cite: "LKG+24" },
      gain: { en: "First full 3-round collision", zh: "首次3轮完整碰撞" },
    },
    downloadPath: "reports/tip4-3r-official-modes/tip4-3r-official-modes.zip",
  },
  {
    id: "monolith64-3r-sponge-sfs",
    algorithm: "monolith",
    primitive: "Monolith-64",
    witnessCount: 2,
    title: {
      en: "First Practical Semi-Free-Start Collision on the 3-Round Monolith-64 Sponge",
      zh: "首次 3 轮 Monolith-64 海绵模式实际半自由起始碰撞",
    },
    shortTitle: { en: "3-round Monolith-64 · sponge SFS", zh: "3 轮 Monolith-64 · 海绵模式半自由起始碰撞" },
    parameters: {
      en: "Monolith-64 · 3 of 6 rounds · one block · 256-bit digest",
      zh: "Monolith-64 · 3 轮（全轮 6 轮） · 单块消息 · 256 比特摘要",
    },
    model: { en: "Semi-free-start collision", zh: "半自由起始（SFS）碰撞" },
    overview: {
      listed: false,
      name: { en: "First practical 3-round Monolith-64 sponge SFS collision", zh: "首次 3 轮 Monolith-64 海绵模式实际半自由起始碰撞" },
      sota: { rounds: 3, value: { en: "3 rounds, theoretical cost 2^{116.7}", zh: "3 轮理论复杂度 2^{116.7}" }, cite: "LKG+24" },
      gain: { en: "55.96-bit reduction", zh: "降低 55.96 比特" },
    },
    downloadPath: "reports/monolith64-3r-sponge-sfs/monolith64-3r-sponge-sfs.zip",
  },
  {
    id: "ripemd160-58s-fs",
    previousId: "ripemd160-56s-fs",
    algorithm: "ripemd",
    primitive: "RIPEMD-160",
    witnessCount: 1,
    title: {
      en: "First Practical Free-Start Collision on 58-Step RIPEMD-160",
      zh: "58 步 RIPEMD-160 首次实际自由起始碰撞",
    },
    shortTitle: { en: "58-step RIPEMD-160 · free-start collision", zh: "58 步 RIPEMD-160 · 自由起始碰撞" },
    parameters: {
      en: "RIPEMD-160 · first 58 of 80 steps · one 512-bit block · 160-bit output",
      zh: "RIPEMD-160 · 全部 80 步中的前 58 步 · 单块 512 比特消息 · 160 比特输出",
    },
    model: { en: "Free-Start (FS) Collision", zh: "自由起始（FS）碰撞" },
    overview: {
      name: { en: "First practical 58-step RIPEMD-160 FS collision", zh: "首次 58 步 RIPEMD-160 实际自由起始碰撞" },
      time: "2^{49.09}",
      sota: { steps: 42, value: { en: "42 steps, practical semi-free-start collision", zh: "42 步实际半自由起始碰撞" }, cite: "ZLW+25" },
      gain: { en: "+16 steps", zh: "增加 16 步" },
    },
    reportPath: "ripemd/ripemd160-58s-fs/abstract_58step_ripemd160_fs_practical_collision.md",
    downloadPath: "reports/ripemd160-58s-fs/ripemd160_58step_fs_only_website_package.zip",
  },
  {
    id: "ripemd128-64s-sfs",
    algorithm: "ripemd",
    primitive: "RIPEMD-128",
    fullRound: true,
    witnessCount: 2,

    title: {
      en: "First Practical Semi-Free-Start Collision on All 64 Steps of RIPEMD-128",
      zh: "RIPEMD-128 完整 64 步的首个实际半自由起始碰撞",
    },
    parameters: {
      en: "RIPEMD-128 · all 64 steps · one 512-bit block · 128-bit output",
      zh: "RIPEMD-128 · 完整 64 步 · 单块 512 比特消息 · 完整 128 比特输出",
    },
    model: {
      en: "Semi-Free-Start (SFS) Collision",
      zh: "半自由起始（SFS）碰撞",
    },
    shortTitle: {
      en: "64-step RIPEMD-128 · semi-free-start collision",
      zh: "64 步 RIPEMD-128 · 半自由起始碰撞",
    },
    overview: {
      name: { en: "Practical SFS collision on all 64 steps of RIPEMD-128", zh: "全 64 步 RIPEMD-128 实际半自由起始碰撞" },
      time: "2^{49.54}",
      sota: { steps: 54, value: { en: "54 steps, practical collision", zh: "54 步实际碰撞" }, cite: "LYLY25" },
      gain: { en: "+10 steps", zh: "增加 10 步" },
    },
    summary: {
      en: "First practical semi-free-start (SFS) collision on all 64 steps of the RIPEMD-128 compression function. Building on the double-branch framework of [LP13], the expected complexity drops from 2^{61.88} to 2^{49.54} compression equivalents; a complete colliding pair was found in 2.68 hours on an 8-node CPU cluster.",
      zh: "首次给出覆盖 RIPEMD-128 压缩函数全部 64 步的实际半自由起始（SFS）碰撞。在 [LP13] 双分支框架的基础上，把期望复杂度由 2^{61.88} 降至 2^{49.54} 次压缩函数计算；在 8 节点 CPU 集群上用 2.68 小时找到一组完整碰撞对。",
    },
    comparisons: [
      {
        caption: { en: "Collision attacks on the RIPEMD-128 compression function (total work in compression equivalents)", zh: "RIPEMD-128 压缩函数碰撞攻击对比（总工作量以压缩函数计算为单位）" },
        columns: [
          { en: "Attack", zh: "攻击" },
          { en: "Steps", zh: "步数", align: "right" },
          { en: "Total work", zh: "总工作量", align: "right" },
          { en: "Practical result", zh: "实际结果" },
        ],
        rows: [
          { cells: [{ en: "Landelle–Peyrin [LP13], EUROCRYPT 2013 · SFS", zh: "Landelle–Peyrin [LP13]，EUROCRYPT 2013 · SFS" }, "60", "2^{57.88}", { en: "Theoretical", zh: "理论" }] },
          { cells: [{ en: "Landelle–Peyrin [LP13], EUROCRYPT 2013 · SFS", zh: "Landelle–Peyrin [LP13]，EUROCRYPT 2013 · SFS" }, "64", "2^{61.88}", { en: "Theoretical", zh: "理论" }] },
          { ours: true, cells: [{ en: "Ours · SFS", zh: "我们 · SFS" }, "60", "2^{45.33}", { en: "1 pair in 43.3 min", zh: "43.3 分钟得到 1 对" }] },
          { ours: true, cells: [{ en: "Ours · SFS", zh: "我们 · SFS" }, "64", "2^{49.54}", { en: "1 pair in 2.68 h", zh: "2.68 小时得到 1 对" }] },
        ],
      },
    ],
    improvements: [
      {
        metric: { en: "Time complexity, 64 steps (compression equivalents)", zh: "时间复杂度，64 步（压缩函数计算）" },
        before: 61.88,
        after: 49.54,
        beforeLabel: { en: "Previous best [LP13]", zh: "此前最优 [LP13]" },
        afterLabel: { en: "Ours", zh: "我们" },
      },
      {
        metric: { en: "Time complexity, 60 steps (compression equivalents)", zh: "时间复杂度，60 步（压缩函数计算）" },
        before: 57.88,
        after: 45.33,
        beforeLabel: { en: "Previous best [LP13]", zh: "此前最优 [LP13]" },
        afterLabel: { en: "Ours", zh: "我们" },
      },
    ],
    keyFigures: [
      { label: { en: "Time complexity", zh: "时间复杂度" }, value: "2^{49.54}", note: { en: "previous best 2^{61.88} [LP13], 12.34 bits lower", zh: "此前最优 2^{61.88} [LP13]，降低 12.34 比特" } },
      { label: { en: "Runtime, 64-step pair", zh: "64 步碰撞对耗时" }, value: "2.68 h", note: { en: "8-node CPU cluster, 438 threads", zh: "8 节点 CPU 集群，438 线程" } },
      { label: { en: "60-step pair", zh: "60 步碰撞对" }, value: "43.3 min", note: { en: "2^{45.33}; previous best 2^{57.88} [LP13]", zh: "2^{45.33}；此前最优 2^{57.88} [LP13]" } },
      { label: { en: "Memory", zh: "存储" }, value: "O(1)", note: { en: "256 KiB shared table, 17.8 KiB per thread", zh: "256 KiB 共享查找表，每线程 17.8 KiB" } },
    ],

    reportPath: "ripemd/ripemd128-64s-sfs/abstract_64step_ripemd128_sfs_practical_collision.md",
    routePath: "ripemd/ripemd128-64s-sfs/figures/ripemd128_64step_sfs_geometry.png",
    verifyPath: "ripemd/ripemd128-64s-sfs/verification/verify_collisions.py",
    verifyCommand: "python3 -B ripemd/ripemd128-64s-sfs/verification/verify_collisions.py --markdown ripemd/ripemd128-64s-sfs/abstract_64step_ripemd128_sfs_practical_collision.md",
    figure: {
      src: "reports/ripemd128-64s-sfs/figures/ripemd128_64step_sfs_geometry.png",
      width: 2080,
      height: 864,
      alt: {
        en: "Dual-branch geometry of the semi-free-start collision attack on 64-step RIPEMD-128: a probability-1 backward merge from O(1) starting states, M_1-aligned middle-round constraints, filtered forward tails, and Round-4 differences cancelling in the feed-forward.",
        zh: "64 步 RIPEMD-128 半自由起始碰撞攻击的双分支结构：从 O(1) 起始状态出发的概率 1 后向合并、按 M_1 对齐的中间轮约束、经过筛选的前向差分尾部，以及在前馈中相互抵消的第 4 轮差分。",
      },
    },

    materials: [
      { label: { en: "Full Report", zh: "完整报告" }, path: "ripemd/ripemd128-64s-sfs/abstract_64step_ripemd128_sfs_practical_collision.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "ripemd/ripemd128-64s-sfs/figures/ripemd128_64step_sfs_geometry.png", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "ripemd/ripemd128-64s-sfs/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "ripemd/ripemd128-64s-sfs/tables", isDir: true },
      { label: { en: "Verification", zh: "碰撞见证与验证" }, path: "ripemd/ripemd128-64s-sfs/verification", isDir: true },
    ],
  },
  {
    id: "present-128-31r",
    algorithm: "present",
    primitive: "PRESENT-128",
    noReport: true,
    url: "https://eprint.iacr.org/2026/3128",
    title: { en: "Key Recovery on Full-Round PRESENT-128", zh: "全轮 PRESENT-128 密钥恢复" },
    overview: {
      name: { en: "Key recovery on full-round (31-round) PRESENT-128", zh: "全轮（31 轮）PRESENT-128 密钥恢复" },
      time: "2^{126.93}",
      sota: { value: { en: "30 rounds", zh: "30 轮" }, cite: "HWL26" },
      gain: { en: "1 more round", zh: "增加 1 轮" },
    },
  },
  {
    id: "present-80-31r",
    algorithm: "present",
    primitive: "PRESENT-80",
    noReport: true,
    url: "https://eprint.iacr.org/2026/3128",
    title: { en: "Key Recovery on Full-Round PRESENT-80", zh: "全轮 PRESENT-80 密钥恢复" },
    overview: {
      name: { en: "Key recovery on full-round (31-round) PRESENT-80", zh: "全轮（31 轮）PRESENT-80 密钥恢复" },
      time: "2^{79.04}",
      sota: { value: { en: "29 rounds", zh: "29 轮" }, cite: "WLW24" },
      gain: { en: "2 more rounds", zh: "增加 2 轮" },
    },
  },
];
