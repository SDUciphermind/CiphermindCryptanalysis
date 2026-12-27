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
 *   uploadTimeUtc  UTC timestamp for this result version's first submission.
 *                  Use PR created_at for PR contributions, or the publishing commit time otherwise.
 *   uploadRef    GitHub pull/<number> or commit/<sha> documenting that timestamp.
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
    id: "cvp",
    category: "pqc",
    name: "Exact Euclidean CVP",
    shortName: "CVP",
    tone: "indigo",
    dir: "PQC/exact-euclidean-cvp",
    verifyPath: "PQC/exact-euclidean-cvp/Verify_CVP_0776.py",
    variants: "Exact Euclidean CVP",
    description: {
      en: "Classical randomized search for an exact closest vector in the Euclidean norm.",
      zh: "在欧氏范数下精确求解最近向量问题的经典随机算法。",
    },
  },
  {
    id: "uov",
    category: "pqc",
    name: "UOV",
    shortName: "UOV",
    tone: "blue",
    dir: "PQC/uov-ip-f4",
    verifyPath: "PQC/uov-ip-f4/verify/verify_all.py",
    variants: "uov-Ip",
    description: {
      en: "F4 matrix cost estimates for the multivariate quadratic systems of UOV.",
      zh: "UOV 多变量二次方程组的 F4 矩阵复杂度估计。",
    },
  },
  {
    id: "sha2",
    category: "hash",
    name: "SHA-2",
    shortName: "SHA-2",
    tone: "cyan",
    dir: "HashCollision/sha2",
    verifyPath: "HashCollision/sha2/verify_results.py",
    variants: "SHA-256, SHA-512",
    description: {
      en: "Practical semi-free-start collisions on 43-round SHA-256 and 40-round full 512-bit SHA-512 (plus a companion 40-round strict 512-bit SHA-512 free-start collision).",
      zh: "43 轮 SHA-256 与 40 轮完整 512 比特 SHA-512 的实际半自由起始碰撞（附 40 轮完整 512 比特 SHA-512 自由起始碰撞）。",
    },
  },
  {
    id: "sha3",
    name: "SHA-3",
    shortName: "SHA-3",
    tone: "indigo",
    dir: "HashCollision/sha3",
    verifyPath: "HashCollision/sha3/verify_results.py",
    variants: "SHA3-224, SHA3-256, SHA3-384, SHAKE128",
    description: {
      en: "Reduced-round classical fixed-IV collisions on SHA3-224, SHA3-256, SHA3-384 and SHAKE128.",
      zh: "SHA3-224、SHA3-256、SHA3-384 与 SHAKE128 的缩减轮经典固定 IV 碰撞。",
    },
  },
  {
    id: "aes192dm",
    category: "hash",
    name: "AES-192-DM",
    shortName: "AES-192-DM",
    tone: "blue",
    dir: "HashCollision/aes-192-dm",
    verifyPath: "HashCollision/aes-192-dm/verification/verify_collisions.py",
    variants: "7-round and 8-round AES-192-DM",
    description: {
      en: "Practical fixed-IV collisions on 7- and 8-round AES-192 in Davies–Meyer mode.",
      zh: "Davies–Meyer 模式下 7 轮与 8 轮 AES-192 的实际固定 IV 碰撞。",
    },
  },
  {
    id: "romulus",
    category: "hash",
    name: "Romulus-H",
    shortName: "Romulus-H",
    tone: "teal",
    variants: "11r/12r standard; 13r/15r/16r/17r SFS",
    description: {
      en: "Practical fixed-IV collisions on 11 and 12 rounds and practical semi-free-start collisions on 13, 15, 16 and 17 rounds of Romulus-H v1.3.",
      zh: "Romulus-H v1.3 的 11/12 轮实际固定 IV 碰撞，以及 13/15/16/17 轮实际半自由起始碰撞。",
    },
  },
  {
    id: "ascon",
    name: "ASCON",
    shortName: "ASCON",
    tone: "teal",
    dir: "HashCollision/ascon",
    verifyPath: "HashCollision/ascon/verify_results.py",
    variants: "Ascon-Hash256",
    description: {
      en: "Practical semi-free-start (SFS) collisions on 5- and 6-round Ascon-Hash256.",
      zh: "5 轮和 6 轮 Ascon-Hash256 实际半自由起始碰撞。",
    },
  },
  {
    id: "ripemd",
    name: "RIPEMD",
    shortName: "RIPEMD",
    tone: "blue",
    variants: "RIPEMD-128, RIPEMD-160",
    description: {
      en: "Full 64-step RIPEMD-128 results include a practical semi-free-start collision and a theoretical collision attack with the standard IV. RIPEMD-160 has a practical free-start collision on the first 58 steps.",
      zh: "RIPEMD-128 全 64 步实际半自由起始碰撞和标准初始值下的理论碰撞攻击，以及 RIPEMD-160 前 58 步实际自由起始碰撞。",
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
  ADS15: {
    url: "https://arxiv.org/pdf/1504.01995v2#page=21",
    title: "Aggarwal, Dadush and Stephens-Davidowitz. Solving the Closest Vector Problem in 2^n Time — The Discrete Gaussian Strikes Again! FOCS 2015, Corollary 6.5.",
  },
  UOV: {
    url: "https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/UOV_Specification_R3.pdf",
    title: "The UOV team. UOV: Unbalanced Oil and Vinegar. Specification Document, Round 3, version 3.0, 2026",
  },
  LLW24: {
    url: "https://doi.org/10.1007/978-3-031-58716-0_6",
    title: "Li, Liu and Wang. New Records in Collision Attacks on SHA-2. EUROCRYPT 2024",
  },
  DEM15: {
    url: "https://doi.org/10.1007/978-3-662-48800-3_25",
    title: "Dobraunig, Eichlseder and Mendel. Analysis of SHA-512/224 and SHA-512/256 (including 39-round full SHA-512 SFS collision). ASIACRYPT 2015",
  },
  EMS14: {
    url: "https://doi.org/10.1007/978-3-662-46706-0_24",
    title: "Eichlseder, Mendel and Schläffer. Branching Heuristics in Differential Collision Search with Applications to SHA-512. FSE 2014",
  },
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
  GIKMP21: {
    url: "https://csrc.nist.gov/CSRC/media/Projects/lightweight-cryptography/documents/finalist-round/updated-spec-doc/romulus-spec-final.pdf",
    title: "Guo, Iwata, Khairallah, Minematsu and Peyrin. Romulus v1.3. NIST LWC Finalist Specification, 2021",
  },
  NPE23: {
    url: "https://doi.org/10.46586/tosc.v2023.i1.67-88",
    title: "Nageler, Pallua and Eichlseder. Finding Collisions for Round-Reduced Romulus-H. FSE 2023; IACR ToSC 2023(1), 67-88",
  },
  GLST22: {
    url: "https://doi.org/10.1007/978-3-031-22969-5_22",
    title: "Guo et al. Exploring SAT for Cryptanalysis: (Quantum) Collision Attacks against 6-Round SHA-3. ASIACRYPT 2022",
  },
  TSGWGX26: {
    url: "https://eprint.iacr.org/2026/2107",
    title: "Tu et al. Enhancing SAT Solving to Find (Near) Collisions in 6-Round SHA-3 Variants. IACR ePrint 2026/2107",
  },
  TQHD26: {
    url: "https://eprint.iacr.org/2026/1050",
    title: "Tang, Qin, Hou and Dong. Guess-and-Determine Rebound Revisited: Full Quantum Collision Attack on AES-256 in DM Hash Mode. CRYPTO 2026; IACR ePrint 2026/1050",
  },
  Kol26: {
    url: "https://eprint.iacr.org/2026/3009",
    title: "Kölbl. Practical Fixed-Plaintext Key Collisions on Reduced-Round AES. IACR ePrint 2026/3009",
  },
  "LLH+26": {
    url: "https://eprint.iacr.org/2026/2965",
    title: "Liu et al. Do Alice and Bob Dream of the Oracle? Wishful Cryptanalysis. IACR ePrint 2026/2965",
  },
  QBD25: {
    url: "https://eprint.iacr.org/2025/486",
    title: "Qin, Bi and Dong. Guess-and-Determine Rebound: Applications to Key Collisions on AES. CRYPTO 2025; IACR ePrint 2025/486",
  },
  "TIM+24": {
    url: "https://eprint.iacr.org/2024/1508",
    title: "Taiyama et al. Key Collisions on AES and Its Applications. ASIACRYPT 2024; IACR ePrint 2024/1508",
  },
  FIPS197: {
    url: "https://doi.org/10.6028/NIST.FIPS.197-upd1",
    title: "NIST. Advanced Encryption Standard (AES). FIPS PUB 197-upd1, 2023",
  },
  LLLQS25: {
    url: "https://doi.org/10.46586/tosc.v2025.i3.577-632",
    title: "Liu et al. SAT-Based Space Partitioning and Applications to Ascon-Hash256 Cryptanalysis. IACR ToSC 2025(3); FSE 2026",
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
    id: "exact-euclidean-cvp",
    uploadTimeUtc: "2026-12-20T13:06:29Z",
    uploadRef: "pull/4",
    algorithm: "cvp",
    primitive: "Exact Euclidean CVP",
    theoretical: true,
    title: {
      en: "Exact Euclidean Closest Vector Problem",
      zh: "欧氏范数下的精确最近向量问题",
    },
    shortTitle: { en: "Exact Euclidean CVP", zh: "精确欧氏 CVP" },
    parameters: {
      en: "Kaijie Jiang and Guowei Liu · Arbitrary rational targets · Success probability at least 90%",
      zh: "Kaijie Jiang、Guowei Liu · 任意有理目标向量 · 成功概率至少 90%",
    },
    model: { en: "Classical randomized algorithm", zh: "经典随机算法" },
    overview: {
      name: { en: "Exact Euclidean closest vector problem (CVP)", zh: "精确欧氏最近向量问题（CVP）" },
      time: "2^{0.776n+o(n)}",
      sota: { value: { en: "Time 2^{n+o(n)}", zh: "时间复杂度 2^{n+o(n)}" }, cite: "ADS15" },
      gain: { en: "Reduced to 2^{0.776n+o(n)}", zh: "降至 2^{0.776n+o(n)}" },
    },
    pdfPath: "reports/exact-euclidean-cvp/Exact_CVP_0776.pdf",
    downloadPath: "reports/exact-euclidean-cvp/Exact_CVP_0776_GitHub_upload.zip",
  },
  {
    id: "uov-ip-f4",
    uploadTimeUtc: "2026-12-16T20:29:04Z",
    uploadRef: "commit/4471b8744068e4c251f0b2c63ed34dc4fd8b4ff5",
    algorithm: "uov",
    primitive: "uov-Ip",
    theoretical: true,
    title: {
      en: "F4 Matrix Complexity for uov-Ip with Learning and Replay",
      zh: "uov-Ip 的 F4 矩阵复杂度估计",
    },
    shortTitle: { en: "uov-Ip · F4 matrix complexity", zh: "uov-Ip · F4 矩阵复杂度" },
    parameters: {
      en: "UOV v3.0 · uov-Ip · 45 quadratic equations in 119 variables over GF(256)",
      zh: "UOV v3.0 · uov-Ip · GF(256) 上 119 个变量的 45 个二次方程",
    },
    model: { en: "Classical algebraic attack · Conditional estimate", zh: "经典代数攻击 · 条件性估计" },
    overview: {
      name: { en: "Estimated F4 matrix cost for UOV (uov-Ip)", zh: "UOV（uov-Ip）F4 矩阵复杂度估计" },
      time: "2^{136.05}",
      sota: { value: { en: "PWXL estimate of 2^{146} gates", zh: "PWXL 估计 2^{146} 门等价" }, cite: "UOV" },
      gain: { en: "9.95 bits lower", zh: "降低 9.95 比特" },
    },
    reportPath: "PQC/uov-ip-f4/abstract_uov_ip_f4_matrix_complexity.md",
    pdfPath: "reports/uov-ip-f4/uov-Ip_f4mq.pdf",
    downloadPath: "reports/uov-ip-f4/uov-Ip_f4mq_release.zip",
  },
  {
    id: "sha256-43r-sfs",
    uploadTimeUtc: "2026-12-24T02:40:17Z",
    uploadRef: "commit/7be66225c8b38e34c4cce75b43e35aa6b5c96ed5",
    previousId: "sha256-40r-sfs",
    algorithm: "sha2",
    primitive: "SHA-256",
    witnessCount: 1,
    title: {
      en: "First Practical Semi-Free-Start Collision on 43-Round SHA-256",
      zh: "43 轮 SHA-256 首次实际半自由起始碰撞",
    },
    shortTitle: { en: "43-round SHA-256 · semi-free-start collision", zh: "43 轮 SHA-256 · 半自由起始碰撞" },
    parameters: {
      en: "SHA-256 · first 43 of 64 rounds · 512-bit message blocks · 256-bit output",
      zh: "SHA-256 · 全部 64 轮中的前 43 轮 · 512 比特消息块 · 256 比特输出",
    },
    model: { en: "Semi-Free-Start (SFS) Collision", zh: "半自由起始碰撞" },
    overview: {
      name: { en: "First practical 43-round SHA-256 SFS collision", zh: "首次 43 轮 SHA-256 实际半自由起始碰撞" },
      sota: { rounds: 39, value: { en: "39 rounds, practical semi-free-start collision", zh: "39 轮实际半自由起始碰撞" }, cite: "LLW24" },
      gain: { en: "+4 rounds", zh: "增加 4 轮" },
    },
    reportPath: "HashCollision/sha2/sha256-43r-sfs/abstract_43r_sha256_sfs_practical_collision.md",
    pdfPath: "reports/sha256-43r-sfs/aimind_43r_sha256_sfs.pdf",
    downloadPath: "reports/sha256-43r-sfs/aimind_43r_sha256_sfs.zip",
  },
  {
    id: "sha512-45r-sfs",
    uploadTimeUtc: "2026-12-27T11:09:28Z",
    uploadRef: "pull/11",
    algorithm: "sha2",
    primitive: "SHA-512",
    witnessCount: 1,
    title: {
      en: "First Practical Semi-Free-Start Collision on 45-Round SHA-512",
      zh: "首次 45 轮 SHA-512 实际半自由起始碰撞",
    },
    shortTitle: {
      en: "45-round SHA-512 · semi-free-start collision",
      zh: "45 轮 SHA-512 · 半自由起始碰撞",
    },
    parameters: {
      en: "SHA-512 · first 45 of 80 rounds · 1,024-bit message blocks · full 512-bit output",
      zh: "SHA-512 · 全部 80 轮中的前 45 轮 · 1024 比特消息块 · 完整 512 比特输出",
    },
    model: { en: "Semi-Free-Start (SFS) Collision", zh: "半自由起始碰撞" },
    overview: {
      name: { en: "First practical 45-round SHA-512 SFS collision", zh: "首次 45 轮 SHA-512 实际半自由起始碰撞" },
      sota: { rounds: 39, value: { en: "39 rounds, practical semi-free-start collision", zh: "39 轮实际半自由起始碰撞" }, cite: "DEM15" },
      gain: { en: "+6 rounds", zh: "增加 6 轮" },
    },
    reportPath: "HashCollision/sha2/sha512-45r-sfs/README.md",
    verifyPath: "HashCollision/sha2/sha512-45r-sfs/verification/verify_collisions.py",
    downloadPath: "reports/sha512-45r-sfs/sha512-45r-sfs.zip",
  },
  {
    id: "sha512-44r-sfs",
    uploadTimeUtc: "2026-12-26T12:33:03Z",
    uploadRef: "pull/9",
    previousId: "sha512-40r-sfs",
    algorithm: "sha2",
    primitive: "SHA-512",
    witnessCount: 2,
    title: {
      en: "First Practical Semi-Free-Start Collision on 44-Round SHA-512",
      zh: "首次 44 轮 SHA-512 实际半自由起始碰撞",
    },
    shortTitle: {
      en: "44-round SHA-512 · semi-free-start collision",
      zh: "44 轮 SHA-512 · 半自由起始碰撞",
    },
    parameters: {
      en: "SHA-512 · first 44 of 80 rounds · 1,024-bit message blocks · full 512-bit output",
      zh: "SHA-512 · 全部 80 轮中的前 44 轮 · 1024 比特消息块 · 完整 512 比特输出",
    },
    model: { en: "Semi-Free-Start (SFS) Collision", zh: "半自由起始碰撞" },
    overview: {
      name: {
        en: "First practical 44-round SHA-512 SFS collision",
        zh: "首次 44 轮 SHA-512 实际半自由起始碰撞",
      },
      sota: {
        rounds: 39,
        value: {
          en: "39 rounds, practical semi-free-start collision",
          zh: "39 轮实际半自由起始碰撞",
        },
        cite: "DEM15",
      },
      gain: { en: "+5 rounds", zh: "增加 5 轮" },
    },
    reportPath: "HashCollision/sha2/sha512-44r-sfs/README.md",
    verifyPath: "HashCollision/sha2/sha512-44r-sfs/verification/verify_collisions.py",
    downloadPath: "reports/sha512-44r-sfs/sha512-44r-sfs.zip",
  },
  {
    id: "sha3-384-4r",
    uploadTimeUtc: "2026-11-29T17:59:48Z",
    uploadRef: "commit/288777b4c6e0a19f4aa99a3a82071eb7df13f81a",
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

    reportPath: "HashCollision/sha3/sha3-384-4r/abstract_4r_sha3_384_practical_collision.md",
    routePath: "HashCollision/sha3/sha3-384-4r/figures/technical_route.png",
    verifyPath: "HashCollision/sha3/sha3-384-4r/verification/verify_collisions.py",
    verifyCommand: "python3 -B HashCollision/sha3/sha3-384-4r/verification/verify_collisions.py",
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
      { label: { en: "Full Report", zh: "完整报告" }, path: "HashCollision/sha3/sha3-384-4r/abstract_4r_sha3_384_practical_collision.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "HashCollision/sha3/sha3-384-4r/figures/technical_route.png", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "HashCollision/sha3/sha3-384-4r/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "HashCollision/sha3/sha3-384-4r/tables", isDir: true },
      { label: { en: "Verification", zh: "碰撞见证与验证" }, path: "HashCollision/sha3/sha3-384-4r/verification", isDir: true },
    ],
  },
  {
    id: "aes-192-dm-8r-fixed-iv",
    uploadTimeUtc: "2026-12-19T08:26:28Z",
    uploadRef: "pull/3",
    algorithm: "aes192dm",
    primitive: "AES-192-DM",
    witnessCount: 4,
    title: {
      en: "First Practical Fixed-IV Collision on 8-Round AES-192-DM",
      zh: "首次 8 轮 AES-192-DM 实际固定 IV 碰撞",
    },
    shortTitle: {
      en: "8-round AES-192-DM · fixed-IV collision",
      zh: "8 轮 AES-192-DM · 固定 IV 碰撞",
    },
    parameters: {
      en: "AES-192-DM · 8 of 12 AES rounds · 2-block, 384-bit messages · 128-bit digest",
      zh: "AES-192-DM · 12 轮中的 8 轮 · 两块、384 比特消息 · 128 比特摘要",
    },
    model: {
      en: "Classical fixed-IV collision",
      zh: "经典固定 IV 碰撞",
    },
    overview: {
      name: {
        en: "First practical fixed-IV collision on 8-round AES-192-DM",
        zh: "首次 8 轮 AES-192-DM 实际固定 IV 碰撞",
      },
      sota: {
        rounds: 7,
        value: {
          en: "7-round practical fixed-IV collision",
          zh: "7 轮实际固定 IV 碰撞",
        },
        cite: "TQHD26",
      },
      gain: {
        en: "+1 round",
        zh: "增加 1 轮",
      },
    },
    summary: {
      en: "The first practical fixed-IV full 128-bit collisions for 8-round AES-192 in Davies–Meyer mode, with estimated work of 2^{30.64} 8-round evaluations and four verified pairs. Three additional verified pairs cover 7 rounds. The 8-round pairs were found in 11.52–50.36 seconds on a 64-thread dual Intel Xeon Platinum 8558P server, with 0 B of algorithmic table storage.",
      zh: "首次给出 Davies–Meyer 模式下 8 轮 AES-192 的完整 128 比特实际固定 IV 碰撞，估计工作量为 2^{30.64} 次 8 轮计算，并提供 4 对已验证碰撞；另有 3 对 7 轮碰撞。8 轮碰撞在双路 Intel Xeon Platinum 8558P、64 线程服务器上的实测耗时为 11.52–50.36 秒，算法表存储为 0 B。",
    },
    comparisons: [
      {
        caption: {
          en: "Practical fixed-IV AES-192-DM collision results",
          zh: "AES-192-DM 实际固定 IV 碰撞结果",
        },
        columns: [
          { en: "Attack", zh: "攻击" },
          { en: "Rounds / message blocks", zh: "轮数 / 消息块数" },
          { en: "Total work", zh: "总工作量" },
          { en: "Complete pairs / runtime", zh: "完整碰撞对 / 实测耗时" },
        ],
        rows: [
          { cells: [{ en: "Taiyama et al. [TIM+24]", zh: "Taiyama 等 [TIM+24]" }, "5 / 1", "2^{61}", { en: "Theoretical estimate", zh: "理论估计" }] },
          { cells: [{ en: "Qin et al. [QBD25]", zh: "Qin 等 [QBD25]" }, "5 / 1", "2^{21}", { en: "1 pair reported", zh: "报告 1 对" }] },
          { cells: [{ en: "Kölbl [Kol26] · zero IV", zh: "Kölbl [Kol26] · 零初始值" }, "6 / 1", "2^{48.4}", { en: "1 pair; 43.0 GB peak RAM", zh: "1 对；峰值内存 43.0 GB" }] },
          { cells: [{ en: "Tang et al. [TQHD26]", zh: "Tang 等 [TQHD26]" }, "7 / 3", "2^{54}", { en: "1 pair; about one week", zh: "1 对；约 1 周" }] },
          { ours: true, cells: [{ en: "This work", zh: "本成果" }, "7 / 2", "2^{36.31}", { en: "3 pairs; 78.65–301.12 s", zh: "3 对；78.65–301.12 秒" }] },
          { ours: true, cells: [{ en: "This work", zh: "本成果" }, "8 / 2", "2^{30.64}", { en: "4 pairs; 11.52–50.36 s", zh: "4 对；11.52–50.36 秒" }] },
        ],
      },
    ],
    keyFigures: [
      {
        label: { en: "Estimated work · 8 rounds", zh: "估计工作量 · 8 轮" },
        value: "2^{30.64}",
        note: { en: "8-round AES-192 evaluations", zh: "以 8 轮 AES-192 计算为单位" },
      },
      {
        label: { en: "Verified 8-round pairs", zh: "已验证的 8 轮碰撞对" },
        value: { en: "4 pairs", zh: "4 对" },
        note: { en: "11.52–50.36 s on 64 threads", zh: "64 线程下实测 11.52–50.36 秒" },
      },
      {
        label: { en: "Verified 7-round pairs", zh: "已验证的 7 轮碰撞对" },
        value: { en: "3 pairs", zh: "3 对" },
        note: { en: "Two-block messages; 2^{36.31} estimated work", zh: "两块消息；估计工作量 2^{36.31}" },
      },
      {
        label: { en: "Algorithmic table storage · 8 rounds", zh: "算法表存储 · 8 轮" },
        value: "0 B",
        note: { en: "7-round implementation uses 4.375 MiB of read-only LUTs", zh: "7 轮实现使用 4.375 MiB 只读查找表" },
      },
    ],
    reportPath: "HashCollision/aes-192-dm/abstract_7r_8r_aes_192_dm_practical_collision.md",
    routePath: "HashCollision/aes-192-dm/figures/technical_route.png",
    verifyPath: "HashCollision/aes-192-dm/verification/verify_collisions.py",
    verifyCommand: "python3 -B HashCollision/aes-192-dm/verification/verify_collisions.py --markdown HashCollision/aes-192-dm/abstract_7r_8r_aes_192_dm_practical_collision.md",
    downloadPath: "reports/aes-192-dm-8r-fixed-iv/aes_192_dm_practical_collision.zip",
    figure: {
      src: "reports/aes-192-dm-8r-fixed-iv/figures/technical_route.png",
      width: 1984,
      height: 843,
      alt: {
        en: "Two-block closed-form multi-trail rebound structure for 8-round fixed-IV AES-192-DM, with the prefix connector block removed.",
        zh: "8 轮 AES-192-DM 固定 IV 碰撞的两块消息闭式多路径反弹结构，去除了前缀连接块。",
      },
    },
    materials: [
      { label: { en: "Full Report", zh: "完整报告" }, path: "HashCollision/aes-192-dm/abstract_7r_8r_aes_192_dm_practical_collision.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "HashCollision/aes-192-dm/figures/technical_route.png", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "HashCollision/aes-192-dm/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "HashCollision/aes-192-dm/tables", isDir: true },
      { label: { en: "Collision Witnesses & Verifier", zh: "碰撞见证与验证程序" }, path: "HashCollision/aes-192-dm/verification", isDir: true },
    ],
  },
  {
    id: "ripemd128-64s-std-iv",
    uploadTimeUtc: "2026-12-16T06:55:41Z",
    uploadRef: "commit/0b69a9c471480201b0741cfb38a7911a31c23570",
    algorithm: "ripemd",
    primitive: "RIPEMD-128",
    fullRound: true,
    theoretical: true,
    witnessCount: 0,
    title: {
      en: "Theoretical Collision Attack on Full RIPEMD-128 with the Standard IV",
      zh: "全 64 步 RIPEMD-128 理论碰撞攻击（标准 IV）",
    },
    shortTitle: { en: "64-step RIPEMD-128 · standard IV", zh: "全 64 步 RIPEMD-128 · 标准初始值" },
    parameters: {
      en: "RIPEMD-128 · all 64 steps · standard Merkle–Damgård padding · 128-bit digest",
      zh: "RIPEMD-128 · 全 64 步 · 标准 Merkle–Damgård 填充 · 128 比特摘要",
    },
    model: { en: "Standard IV · Theoretical collision", zh: "标准初始值 · 理论碰撞" },
    overview: {
      name: { en: "Full 64-step RIPEMD-128 standard-IV theoretical collision attack", zh: "全 64 步 RIPEMD-128 标准 IV 理论碰撞攻击" },
      time: "2^{61.51}",
      sota: { steps: 54, value: { en: "54 steps, practical collision", zh: "54 步实际碰撞" }, cite: "LYLY25" },
      gain: { en: "+10 steps (theoretical)", zh: "增加 10 步（理论）" },
    },
    downloadPath: "reports/ripemd128-64s-std-iv/RIPEMD128_Full64_StdIV_PublicClaim_20261216.zip",
  },
  {
    id: "shake128-6r",
    uploadTimeUtc: "2026-11-30T02:34:10Z",
    uploadRef: "commit/cf9c4e79c978646689e16e8e8337ec9aa83f4c10",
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

    reportPath: "HashCollision/sha3/shake128-6r/abstract_6r_shake128_d256_collision_cost.md",
    routePath: "HashCollision/sha3/shake128-6r/figures/technical_route.svg",
    verifyPath: "HashCollision/sha3/shake128-6r/verification/verify_survivor_pair.py",
    verifyCommand: "python3 -B HashCollision/sha3/shake128-6r/verification/verify_survivor_pair.py --markdown HashCollision/sha3/shake128-6r/abstract_6r_shake128_d256_collision_cost.md",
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
      { label: { en: "Full Report", zh: "完整报告" }, path: "HashCollision/sha3/shake128-6r/abstract_6r_shake128_d256_collision_cost.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "HashCollision/sha3/shake128-6r/figures/technical_route.svg", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "HashCollision/sha3/shake128-6r/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "HashCollision/sha3/shake128-6r/tables", isDir: true },
      { label: { en: "Verification", zh: "早停幸存对与验证" }, path: "HashCollision/sha3/shake128-6r/verification", isDir: true },
    ],
  },
  {
    id: "sha3-224-6r",
    uploadTimeUtc: "2026-12-05T17:12:57Z",
    uploadRef: "commit/de89e260c48af177d0cd7cc9f406e69484988e88",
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
    uploadTimeUtc: "2026-12-08T16:39:53Z",
    uploadRef: "commit/bcdc097eaa24d25f98eec140cb2d6d3885fc6863",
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
    uploadTimeUtc: "2026-11-29T17:59:48Z",
    uploadRef: "commit/288777b4c6e0a19f4aa99a3a82071eb7df13f81a",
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
      zh: "半自由起始碰撞",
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
      zh: "首次给出 6 轮 Ascon-Hash256 的实际半自由起始碰撞，将 Liu 等 [LLLQS25] 的 3 轮、4 轮实际半自由起始碰撞推进 2 轮；6 组碰撞见证（5 组使用 NIST Ascon-p[6] 常数，1 组使用 Ascon-p[12] 前 6 轮常数）均实现 320 比特内部状态完全合并。位掩码树求解器将按产出归一化的在线工作量由约 2^{45.30} 降至约 2^{43.15}（以 p[6] 计算等价为单位），另一次运行在 2 块 GPU 上 480.49 s 内捕获 3 组新碰撞（平均每组 2^{43.96} 次 p[6] 计算等价）。",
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

    reportPath: "HashCollision/ascon/6r-ascon-hash256-sfs/abstract_6r_ascon_hash256_sfs_practical_collision.md",
    routePath: "HashCollision/ascon/6r-ascon-hash256-sfs/figures/technical_route.png",
    verifyPath: "HashCollision/ascon/6r-ascon-hash256-sfs/verification/verify_collisions.py",
    verifyCommand: "python3 -B HashCollision/ascon/6r-ascon-hash256-sfs/verification/verify_collisions.py",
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
      { label: { en: "Full Report", zh: "完整报告" }, path: "HashCollision/ascon/6r-ascon-hash256-sfs/abstract_6r_ascon_hash256_sfs_practical_collision.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "HashCollision/ascon/6r-ascon-hash256-sfs/figures/technical_route.png", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "HashCollision/ascon/6r-ascon-hash256-sfs/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "HashCollision/ascon/6r-ascon-hash256-sfs/tables", isDir: true },
      { label: { en: "Verification", zh: "碰撞见证与验证" }, path: "HashCollision/ascon/6r-ascon-hash256-sfs/verification", isDir: true },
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
      zh: "半自由起始碰撞",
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
      zh: "首次给出 5 轮 Ascon-Hash256 的实际半自由起始碰撞，将 Liu 等 [LLLQS25] 的 3 轮、4 轮实际半自由起始碰撞推进到 5 轮。三条新差分特征 A、B、C 共给出 7 组完整碰撞对，时间复杂度约为 2^{37.25}（以 5 轮置换计算为单位）。在 Liu 等人重量为 310 的差分特征上，静态猜测-确定的复杂度由 2^{85} 降至 2^{69}。",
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

    reportPath: "HashCollision/ascon/5r-ascon-hash256-sfs/abstract_5r_ascon_hash256_sfs_practical_collision.md",
    routePath: "HashCollision/ascon/5r-ascon-hash256-sfs/figures/technical_route.png",
    verifyPath: "HashCollision/ascon/5r-ascon-hash256-sfs/verification/verify_collisions.py",
    verifyCommand: [
      "python3 -B HashCollision/ascon/5r-ascon-hash256-sfs/verification/verify_collisions.py \\",
      "  --markdown HashCollision/ascon/5r-ascon-hash256-sfs/abstract_5r_ascon_hash256_sfs_practical_collision.md \\",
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
      { label: { en: "Full Report", zh: "完整报告" }, path: "HashCollision/ascon/5r-ascon-hash256-sfs/abstract_5r_ascon_hash256_sfs_practical_collision.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "HashCollision/ascon/5r-ascon-hash256-sfs/figures/technical_route.png", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "HashCollision/ascon/5r-ascon-hash256-sfs/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "HashCollision/ascon/5r-ascon-hash256-sfs/tables", isDir: true },
      { label: { en: "Verification", zh: "碰撞见证与验证" }, path: "HashCollision/ascon/5r-ascon-hash256-sfs/verification", isDir: true },
    ],
  },
  {
    id: "romulus-h-12r-fixed-iv",
    uploadTimeUtc: "2026-12-21T06:35:42Z",
    uploadRef: "pull/5",
    previousId: "romulus-h-practical-collisions",
    algorithm: "romulus",
    primitive: "Romulus-H",
    fullRound: false,
    witnessCount: 13,
    title: {
      en: "First Practical Fixed-IV Collision on 12-Round Romulus-H",
      zh: "首次 12 轮 Romulus-H 实际固定 IV 碰撞",
    },
    shortTitle: {
      en: "Romulus-H · 12-round fixed-IV collision",
      zh: "Romulus-H · 12 轮实际固定 IV 碰撞",
    },
    parameters: {
      en: "Romulus-H v1.3 · SKINNY-128-384+ · Hirose DBL · 256-bit digest",
      zh: "Romulus-H v1.3 · SKINNY-128-384+ · Hirose 双块长 · 256 比特摘要",
    },
    model: { en: "Standard fixed-IV collision", zh: "固定 IV 碰撞" },
    overview: {
      listed: true,
      name: {
        en: "First practical 12-round collision on Romulus-H",
        zh: "首次 12 轮 Romulus-H 实际碰撞",
      },
      sota: {
        rounds: 10,
        value: { en: "10 rounds practical collision", zh: "10 轮实际碰撞" },
        cite: "NPE23",
      },
      gain: { en: "+2 rounds", zh: "增加 2 轮" },
    },
    summary: {
      en: "The first practical standard fixed-IV collision on 12-round Romulus-H v1.3 matches the full 256-bit digest under standard padding and final-block domain separation. The release contains 13 verified 64-byte collision pairs at 12 rounds and 20 verified pairs at 11 rounds.",
      zh: "首次在标准固定 IV、填充与末块域分离条件下给出 12 轮 Romulus-H v1.3 的完整 256 比特实际碰撞。发布包包含 13 对已验证的 12 轮 64 字节碰撞，以及 20 对已验证的 11 轮碰撞。",
    },
    comparisons: [
      {
        caption: {
          en: "Practical fixed-IV collisions on round-reduced Romulus-H",
          zh: "缩减轮 Romulus-H 实际固定 IV 碰撞结果",
        },
        columns: [
          { en: "Attack", zh: "攻击" },
          { en: "Rounds", zh: "轮数", align: "right" },
          { en: "Model", zh: "模型" },
          { en: "Analytic work / runtime", zh: "分析工作量 / 实测耗时" },
          { en: "Complete pairs", zh: "完整碰撞对" },
        ],
        rows: [
          { cells: [{ en: "Nageler et al. [NPE23]", zh: "Nageler 等 [NPE23]" }, "10", { en: "Standard", zh: "标准" }, { en: "Practical", zh: "实际可行" }, { en: "Published", zh: "已发表" }] },
          { ours: true, cells: [{ en: "This work", zh: "本成果" }, "11", { en: "Standard", zh: "标准" }, "2^{24.1}–2^{26.1}; 0.41–6.77 s", { en: "20 verified", zh: "20 对已验证" }] },
          { ours: true, cells: [{ en: "This work", zh: "本成果" }, "12", { en: "Standard", zh: "标准" }, "2^{24.45}–2^{27.49}; 34.4 s", { en: "13 verified", zh: "13 对已验证" }] },
        ],
      },
    ],
    keyFigures: [
      {
        label: { en: "Fixed-IV collision ceiling", zh: "固定 IV 碰撞实际上限" },
        value: { en: "12 rounds", zh: "12 轮" },
        note: { en: "13 verified 64-byte pairs", zh: "13 对 64 字节已验证碰撞" },
      },
      {
        label: { en: "11-round collision pairs", zh: "11 轮碰撞对" },
        value: { en: "20 verified", zh: "20 对已验证" },
        note: { en: "same standard fixed-IV model", zh: "同一标准固定 IV 模型" },
      },
    ],
  },
  {
    id: "romulus-h-17r-sfs",
    uploadTimeUtc: "2026-12-21T06:35:42Z",
    uploadRef: "pull/5",
    algorithm: "romulus",
    primitive: "Romulus-H",
    fullRound: false,
    witnessCount: 3,
    title: {
      en: "First Practical Semi-Free-Start Collision on 17-Round Romulus-H",
      zh: "首次 17 轮 Romulus-H 实际半自由起始碰撞",
    },
    shortTitle: {
      en: "Romulus-H · 17-round semi-free-start collision",
      zh: "Romulus-H · 17 轮实际半自由起始碰撞",
    },
    parameters: {
      en: "Romulus-H v1.3 · SKINNY-128-384+ · Hirose DBL · 256-bit compression output",
      zh: "Romulus-H v1.3 · SKINNY-128-384+ · Hirose 双块长 · 256 比特压缩函数输出",
    },
    model: { en: "Semi-Free-Start (SFS) collision", zh: "半自由起始碰撞" },
    overview: {
      listed: true,
      name: {
        en: "First practical 17-round semi-free-start collision on Romulus-H",
        zh: "首次 17 轮 Romulus-H 实际半自由起始碰撞",
      },
      sota: {
        rounds: 14,
        value: { en: "14 rounds practical semi-free-start collision", zh: "14 轮实际半自由起始碰撞" },
      },
      gain: { en: "+3 rounds", zh: "增加 3 轮" },
    },
    summary: {
      en: "Practical semi-free-start collisions on 13, 15, 16, and 17-round Romulus-H v1.3 use a shared freely chosen chaining value with Δh = 0. The 17-round result has three verified pairs matching the full 256-bit compression output, with 15, 6, and 2 verified pairs at 13, 15, and 16 rounds respectively.",
      zh: "Romulus-H v1.3 的 13、15、16 和 17 轮实际半自由起始碰撞使用双方共享、可自由选取且满足 Δh = 0 的链接值。17 轮结果包含 3 对完整 256 比特压缩函数输出一致的已验证碰撞，13、15 和 16 轮分别有 15、6 和 2 对已验证碰撞。",
    },
    comparisons: [
      {
        caption: {
          en: "Practical semi-free-start collisions on round-reduced Romulus-H",
          zh: "缩减轮 Romulus-H 实际半自由起始碰撞结果",
        },
        columns: [
          { en: "Attack", zh: "攻击" },
          { en: "Rounds", zh: "轮数", align: "right" },
          { en: "Model", zh: "模型" },
          { en: "Analytic work / runtime", zh: "分析工作量 / 实测耗时" },
          { en: "Complete pairs", zh: "完整碰撞对" },
        ],
        rows: [
          { ours: true, cells: [{ en: "This work", zh: "本成果" }, "13", { en: "SFS, Δh = 0", zh: "半自由起始，Δh = 0" }, "2^{32.8}–2^{52.8}; 7.39 s", { en: "15 verified", zh: "15 对已验证" }] },
          { ours: true, cells: [{ en: "This work", zh: "本成果" }, "15", { en: "SFS, Δh = 0", zh: "半自由起始，Δh = 0" }, { en: "Practical SAT; 12–43.5 s", zh: "实际 SAT；12–43.5 秒" }, { en: "6 verified", zh: "6 对已验证" }] },
          { ours: true, cells: [{ en: "This work", zh: "本成果" }, "16", { en: "SFS, Δh = 0", zh: "半自由起始，Δh = 0" }, { en: "Practical SAT; 82–237 s", zh: "实际 SAT；82–237 秒" }, { en: "2 verified", zh: "2 对已验证" }] },
          { ours: true, cells: [{ en: "This work", zh: "本成果" }, "17", { en: "SFS, Δh = 0", zh: "半自由起始，Δh = 0" }, { en: "Practical SAT; 113–300 s", zh: "实际 SAT；113–300 秒" }, { en: "3 verified", zh: "3 对已验证" }] },
        ],
      },
    ],
    keyFigures: [
      {
        label: { en: "Semi-free-start collision ceiling", zh: "半自由起始碰撞实际上限" },
        value: { en: "17 rounds", zh: "17 轮" },
        note: { en: "3 verified pairs, 113.5–300.1 s CPU", zh: "3 对已验证，CPU 113.5–300.1 秒" },
      },
      {
        label: { en: "Fastest 13-round pair", zh: "最快 13 轮碰撞对" },
        value: "7.39 s",
        note: { en: "single CPU core, asymmetric 10+3 rounds", zh: "单 CPU 核，非对称 10+3 轮" },
      },
    ],
  },
  {
    id: "monolith64-3r-comp",
    uploadTimeUtc: "2026-12-13T08:34:34Z",
    uploadRef: "commit/1ae138f3d5801754dc452ca497d70763c84d925c",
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
    uploadTimeUtc: "2026-12-13T08:34:34Z",
    uploadRef: "commit/1ae138f3d5801754dc452ca497d70763c84d925c",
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
    model: { en: "Semi-free-start collision", zh: "半自由起始碰撞" },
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
    uploadTimeUtc: "2026-12-12T17:22:00Z",
    uploadRef: "commit/464f19dc14d6bfe45b5a39b76702ff654df6c6a7",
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
    reportPath: "HashCollision/ripemd/ripemd160-58s-fs/abstract_58step_ripemd160_fs_practical_collision.md",
    downloadPath: "reports/ripemd160-58s-fs/ripemd160_58step_fs_only_website_package.zip",
  },
  {
    id: "ripemd128-64s-sfs",
    uploadTimeUtc: "2026-12-05T17:12:57Z",
    uploadRef: "commit/de89e260c48af177d0cd7cc9f406e69484988e88",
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
      zh: "半自由起始碰撞",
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
      zh: "首次给出覆盖 RIPEMD-128 压缩函数全部 64 步的实际半自由起始碰撞。在 [LP13] 双分支框架的基础上，把期望复杂度由 2^{61.88} 降至 2^{49.54} 次压缩函数计算；在 8 节点 CPU 集群上用 2.68 小时找到一组完整碰撞对。",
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
          { cells: [{ en: "Landelle–Peyrin [LP13], EUROCRYPT 2013 · SFS", zh: "Landelle–Peyrin [LP13]，EUROCRYPT 2013 · 半自由起始" }, "60", "2^{57.88}", { en: "Theoretical", zh: "理论" }] },
          { cells: [{ en: "Landelle–Peyrin [LP13], EUROCRYPT 2013 · SFS", zh: "Landelle–Peyrin [LP13]，EUROCRYPT 2013 · 半自由起始" }, "64", "2^{61.88}", { en: "Theoretical", zh: "理论" }] },
          { ours: true, cells: [{ en: "Ours · SFS", zh: "我们 · 半自由起始" }, "60", "2^{45.33}", { en: "1 pair in 43.3 min", zh: "43.3 分钟得到 1 对" }] },
          { ours: true, cells: [{ en: "Ours · SFS", zh: "我们 · 半自由起始" }, "64", "2^{49.54}", { en: "1 pair in 2.68 h", zh: "2.68 小时得到 1 对" }] },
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

    reportPath: "HashCollision/ripemd/ripemd128-64s-sfs/abstract_64step_ripemd128_sfs_practical_collision.md",
    routePath: "HashCollision/ripemd/ripemd128-64s-sfs/figures/ripemd128_64step_sfs_geometry.png",
    verifyPath: "HashCollision/ripemd/ripemd128-64s-sfs/verification/verify_collisions.py",
    verifyCommand: "python3 -B HashCollision/ripemd/ripemd128-64s-sfs/verification/verify_collisions.py --markdown HashCollision/ripemd/ripemd128-64s-sfs/abstract_64step_ripemd128_sfs_practical_collision.md",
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
      { label: { en: "Full Report", zh: "完整报告" }, path: "HashCollision/ripemd/ripemd128-64s-sfs/abstract_64step_ripemd128_sfs_practical_collision.md", isDir: false },
      { label: { en: "Technical Route", zh: "技术路线图" }, path: "HashCollision/ripemd/ripemd128-64s-sfs/figures/ripemd128_64step_sfs_geometry.png", isDir: false },
      { label: { en: "Figures", zh: "全部图表" }, path: "HashCollision/ripemd/ripemd128-64s-sfs/figures", isDir: true },
      { label: { en: "Tables", zh: "对比与复杂度表" }, path: "HashCollision/ripemd/ripemd128-64s-sfs/tables", isDir: true },
      { label: { en: "Verification", zh: "碰撞见证与验证" }, path: "HashCollision/ripemd/ripemd128-64s-sfs/verification", isDir: true },
    ],
  },
  {
    id: "present-128-31r",
    uploadTimeUtc: "2026-12-09T08:06:31Z",
    uploadRef: "commit/e960319a7e618c875471f24918f369c37527e3e3",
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
    uploadTimeUtc: "2026-12-09T08:06:31Z",
    uploadRef: "commit/e960319a7e618c875471f24918f369c37527e3e3",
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

// Mathematical questions have qualitative results and their own supporting material.
// Local links here are relative to the Pages root (docs/).
window.YISHAN_MATH_RESULTS = [
  {
    uploadTimeUtc: "2026-12-23T01:40:46Z",
    uploadRef: "commit/cb16b33560d0a7738e4ba5dda9619ae3dab18593",
    question: {
      title: { en: "Same-dimensional algebraic approximation under tilting", zh: "倾斜映射下的同维代数逼近问题" },
      hint: { en: "Draft (PDF) · Not peer-reviewed", zh: "论文草稿（PDF）· 未经同行评审" },
      href: "mathematics/Hexagon-Tilting-Chi-Zhang.pdf",
    },
    known: {
      title: { en: "Local approximation holds", zh: "局部逼近成立" },
      hint: { en: "Scholze · Conjecture 2.15", zh: "Scholze 综述 · 猜想 2.15" },
      href: "https://arxiv.org/pdf/1303.5948#page=9",
    },
    contribution: {
      title: { en: "Candidate counterexample to global approximation (Lean 4 proof code)", zh: "提出全局情形的候选反例（Lean 4 证明代码）" },
      hint: { en: "Download the conditional Lean 4 proof (ZIP)", zh: "下载 Lean 4 条件性证明（ZIP）" },
      href: "mathematics/Tilting-Obstruction-Lean.zip",
      download: true,
    },
  },
  {
    uploadTimeUtc: "2026-12-23T01:40:46Z",
    uploadRef: "commit/cb16b33560d0a7738e4ba5dda9619ae3dab18593",
    question: {
      title: { en: "Proof of the weight-monodromy conjecture for Calabi–Yau threefolds", zh: "三维卡拉比-丘代数簇的权重单值猜想的证明" },
      hint: { en: "Draft (PDF) · Not peer-reviewed", zh: "论文草稿（PDF）· 未经同行评审" },
      href: "mathematics/CY3-Weight-Monodromy.pdf",
    },
    known: {
      title: { en: "Known for certain strictly semistable threefolds", zh: "特定严格半稳定三维簇情形成立" },
      hint: { en: "Ito, IMRN 2004 · Picard number equals the second Betti number on each component", zh: "Ito，IMRN 2004 · 各分量的 Picard 数等于第二 Betti 数" },
      href: "https://doi.org/10.1155/S1073792804130250",
    },
    contribution: {
      title: { en: "Proposed proof for p > 5 (Lean 4 formalization material)", zh: "提出 p>5 情形的证明（Lean 4 形式化材料）" },
      hint: { en: "Download theorem declarations and assumptions (ZIP); not a standalone Lean project", zh: "下载 Lean 4 定理声明与前提（ZIP）；并非可独立编译的工程" },
      href: "mathematics/CY3-Weight-Monodromy-Lean-Materials.zip",
      download: true,
    },
  },
];
