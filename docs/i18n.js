/**
 * Bilingual EN / ZH UI dictionary and URL ?lang=zh controller.
 * Site brand in both languages: CipherMind Lab.
 */
(function () {
  const params = new URLSearchParams(window.location.search);
  const lang = params.get("lang") === "zh" ? "zh" : "en";
  document.documentElement.lang = lang === "zh" ? "zh-Hans" : "en";

  const MESSAGES = {
    en: {
      pageTitle: "CipherMind Lab · AI for Crypto",
      skip: "Skip to main content",
      heroTagline: "A Platform for Sharing AI‑Assisted Research Results",
      navResults: "Results",
      navLabHome: "Lab Home",
      repoBtn: "GitHub Repo",
      browseResults: "Browse Results",
      verifyResultsBtn: "Verify Results",
      readPaperBtn: "Read Paper",
      menuLabel: "Open menu",
      backToTop: "Back to top",
      affiliationAlt: "Shandong University · School of Cyber Science and Technology",

      resultsTitle: "Results",
      fullRoundCollisions: "Full-Round Collisions",
      reducedPracticalCollisions: "Round-Reduced Practical Collision",
      theoreticalCollisions: "Theoretical Collision Attacks",
      filterByArea: "Filter by research area",
      filterByAlgorithm: "Filter by algorithm",
      hashSecurity: "Hash Function Security Analysis",
      blockSecurity: "Block Cipher Security Analysis",
      postQuantum: "Post-Quantum Cryptography",
      theoreticalMath: "Theoretical Mathematics",
      colQuestion: "Research question",
      colKnown: "Known results",
      colContribution: "This work",
      siteCodeLicense: "Website code released under the MIT License.",
      openPaperHint: "Open the paper on IACR ePrint",
      filterAll: "All",
      colTarget: "Target",
      colUploadTime: "Upload Time (UTC)",
      uploadSourceHint: "View the original upload record on GitHub",
      colSota: "Previous best (SOTA)",
      roundCount: (n) => n === 1 ? "1 round" : `${n} rounds`,
      stepCount: (n) => n === 1 ? "1 step" : `${n} steps`,
      colGain: "Improvement",
      openReportHint: "Open the full report",

      figureZoom: "Click to enlarge",
      imageEnlarge: "Enlarge figure",
      closeBtn: "Close",
      copyBtn: "Copy",
      copiedBtn: "Copied",

      reportPageTitle: (title) => `${title} · CipherMind Lab`,
      crumbResults: "Results",
      viewOnGithub: "View source on GitHub",
      readPdfReport: "Read report (PDF)",
      downloadResultPackage: "Download result package (ZIP)",
      backToResults: "Back to results",
      tocTitle: "On this page",
      otherReports: "Other results",
      reportLoading: "Loading the report…",
      reportNotFound: "This report does not exist.",
      reportLoadError: "The report content could not be loaded.",

      footerNote: "AI for Crypto",
      footerRepo: "Repository",
      footerVerify: "Verify Results",
      footerLicense: "Released under the MIT License.",
      footerNavLabel: "Footer navigation",
    },
    zh: {
      pageTitle: "CipherMind Lab · AI for Crypto",
      skip: "跳到正文",
      heroTagline: "AI辅助成果发布平台",
      navResults: "分析结果",
      navLabHome: "实验室主页",
      repoBtn: "GitHub 仓库",
      browseResults: "查看结果列表",
      verifyResultsBtn: "验证说明",
      readPaperBtn: "阅读论文",
      menuLabel: "打开菜单",
      backToTop: "回到顶部",
      affiliationAlt: "山东大学 网络空间安全学院",

      resultsTitle: "结果",
      fullRoundCollisions: "全轮碰撞",
      reducedPracticalCollisions: "缩减轮实际碰撞",
      theoreticalCollisions: "理论碰撞攻击",
      filterByArea: "按研究方向筛选",
      filterByAlgorithm: "按算法筛选",
      hashSecurity: "哈希函数安全性分析",
      blockSecurity: "分组密码安全性分析",
      postQuantum: "后量子密码",
      theoreticalMath: "数学理论研究",
      colQuestion: "研究问题",
      colKnown: "已有结果",
      colContribution: "本项进展",
      siteCodeLicense: "网站代码以 MIT 许可证开源。",
      openPaperHint: "在 IACR ePrint 打开论文",
      filterAll: "全部",
      colTarget: "目标",
      colUploadTime: "更新时间（UTC）",
      uploadSourceHint: "在 GitHub 查看原始提交记录",
      colSota: "此前最优（SOTA）",
      roundCount: (n) => `${n} 轮`,
      stepCount: (n) => `${n} 步`,
      colGain: "改进内容",
      openReportHint: "打开完整报告",

      figureZoom: "点击放大",
      imageEnlarge: "放大图片",
      closeBtn: "关闭",
      copyBtn: "复制",
      copiedBtn: "已复制",

      reportPageTitle: (title) => `${title} · CipherMind Lab`,
      crumbResults: "分析结果",
      viewOnGithub: "在 GitHub 查看原文",
      readPdfReport: "查看报告（PDF）",
      downloadResultPackage: "下载结果包（ZIP）",
      backToResults: "返回结果列表",
      tocTitle: "本页目录",
      otherReports: "其他结果",
      reportLoading: "正在加载报告…",
      reportNotFound: "未找到该报告。",
      reportLoadError: "报告内容加载失败。",

      footerNote: "AI for Crypto",
      footerRepo: "代码仓库",
      footerVerify: "验证说明",
      footerLicense: "以 MIT 许可证开源。",
      footerNavLabel: "页脚导航",
    },
  };

  window.YISHAN_I18N = {
    lang,
    isZh: lang === "zh",
    t(key, ...args) {
      const val = MESSAGES[lang][key] ?? MESSAGES.en[key] ?? key;
      return typeof val === "function" ? val(...args) : val;
    },
    pick(localized) {
      if (localized == null) return "";
      if (typeof localized === "string") return localized;
      return localized[lang] ?? localized.en ?? localized.zh ?? "";
    },
    localizedHref(targetLang) {
      const u = new URL(window.location.href);
      if (targetLang === "zh") u.searchParams.set("lang", "zh");
      else u.searchParams.delete("lang");
      return u.href;
    },
  };
})();
