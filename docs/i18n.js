/**
 * Bilingual EN / ZH UI dictionary and URL ?lang=zh controller.
 * Site brand in both languages: CipherMind.
 */
(function () {
  const params = new URLSearchParams(window.location.search);
  const lang = params.get("lang") === "zh" ? "zh" : "en";
  document.documentElement.lang = lang === "zh" ? "zh-Hans" : "en";

  const MESSAGES = {
    en: {
      pageTitle: "CipherMind · AI-Assisted Cryptanalysis of Hash Functions",
      skip: "Skip to main content",
      navResults: "Results",
      repoBtn: "GitHub Repo",
      browseResults: "Browse Results",
      verifyResultsBtn: "Verify Results",
      readPaperBtn: "Read Paper",
      menuLabel: "Open menu",
      backToTop: "Back to top",
      affiliationAlt: "Shandong University · School of Cyber Science and Technology",

      resultsTitle: "Results",
      filterAll: "All",
      colTarget: "Target",
      colTime: "Time complexity",
      colSota: "Previous best (SOTA)",
      colGain: "Improvement",
      openReportHint: "Open the full report",

      figureZoom: "Click to enlarge",
      imageEnlarge: "Enlarge figure",
      closeBtn: "Close",
      copyBtn: "Copy",
      copiedBtn: "Copied",

      reportPageTitle: (title) => `${title} · CipherMind`,
      crumbResults: "Results",
      viewOnGithub: "View source on GitHub",
      backToResults: "Back to results",
      tocTitle: "On this page",
      otherReports: "Other results",
      reportLoading: "Loading the report…",
      reportNotFound: "This report does not exist.",
      reportLoadError: "The report content could not be loaded.",

      footerNote: "AI-Assisted Cryptanalysis of Hash Functions.",
      footerRepo: "Repository",
      footerVerify: "Verify Results",
      footerLicense: "Released under the MIT License.",
      footerNavLabel: "Footer navigation",
    },
    zh: {
      pageTitle: "CipherMind · 面向哈希函数的 AI 辅助密码分析",
      skip: "跳到正文",
      navResults: "分析结果",
      repoBtn: "GitHub 仓库",
      browseResults: "查看结果列表",
      verifyResultsBtn: "验证说明",
      readPaperBtn: "阅读论文",
      menuLabel: "打开菜单",
      backToTop: "回到顶部",
      affiliationAlt: "山东大学 网络空间安全学院",

      resultsTitle: "结果",
      filterAll: "全部",
      colTarget: "目标",
      colTime: "时间复杂度",
      colSota: "此前最优（SOTA）",
      colGain: "改进内容",
      openReportHint: "打开完整报告",

      figureZoom: "点击放大",
      imageEnlarge: "放大图片",
      closeBtn: "关闭",
      copyBtn: "复制",
      copiedBtn: "已复制",

      reportPageTitle: (title) => `${title} · CipherMind`,
      crumbResults: "分析结果",
      viewOnGithub: "在 GitHub 查看原文",
      backToResults: "返回结果列表",
      tocTitle: "本页目录",
      otherReports: "其他结果",
      reportLoading: "正在加载报告…",
      reportNotFound: "未找到该报告。",
      reportLoadError: "报告内容加载失败。",

      footerNote: "面向哈希函数的 AI 辅助密码分析。",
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
