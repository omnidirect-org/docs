/* Omnidirectional Foundation Docs — EN/ZH i18n */
(function () {
  "use strict";

  var STORAGE_KEY = "of_lang";
  var LOCALES = [
    { code: "en", name: "English" },
    { code: "zh-CN", name: "简体中文" }
  ];

  var TRANSLATIONS = {
    en: {
      "meta.title": "Documentation · Omnidirectional Foundation",
      "meta.description": "Documentation for the Omnidirectional Foundation -yn suite: Foundation, Burryn, Emberyn, and DNSyn.",
      "a11y.skip": "Skip to content",
      "nav.aria": "Primary",
      "lang.aria": "Language",
      "theme.aria": "Toggle theme",
      "brand.badge": "/ Docs",
      "nav.portal": "Portal",
      "nav.docs": "Docs",
      "nav.code": "Code",
      "nav.downloads": "Downloads",
      "nav.changelog": "Changelog",
      "footer.tagline": "Open-source software for self-hosted networking, publishing, and language tooling.",
      "footer.github": "GitHub",

      "home.eyebrow": "Documentation",
      "home.title": "Documentation for the -yn suite.",
      "home.lead": "Guides, references, and project manuals for the Omnidirectional Foundation, Burryn, Emberyn, and DNSyn. Everything here is compiled directly from the source documents in each repository.",
      "home.search.label": "Search documentation",
      "home.search.placeholder": "Search documentation…",
      "home.search.status": "Search across Foundation, Burryn, Emberyn, and DNSyn docs.",
      "home.projects.heading": "Projects",
      "home.projects.desc": "Pick a project to read its manual, reference material, or security policy.",

      "home.burryn.badge": "Language · Compiler",
      "home.burryn.tagline": "Explicitly typed systems programming language for LLM agents",
      "home.burryn.desc": "Burryn is a statically typed systems programming language for LLM agents: fully explicit Rust-style syntax, zero type inference, call-scoped borrows, explicit effects, and executable contract assertions. The v0.1.0 compiler frontend provides bur check, bur test, and bur iface.",

      "home.emberyn.badge": "Blog · Go",
      "home.emberyn.tagline": "Single-binary self-hosted blog platform",
      "home.emberyn.desc": "Emberyn pairs a pure Go backend using SQLite, static export, native RSS/Sitemap, and a local media library with an embedded unified React frontend for public reading and administration.",

      "home.dnsyn.badge": "DDNS · Go",
      "home.dnsyn.tagline": "Multi-provider, self-hosted dynamic DNS client",
      "home.dnsyn.desc": "DNSyn supports 3 generic protocols and 16 native DNS providers, with an interactive Bubble Tea TUI, headless CLI and daemon modes, and 12-language runtime switching.",

      "home.foundation.badge": "Organization",
      "home.foundation.tagline": "Portal, downloads, security, and OpenPGP key",
      "home.foundation.desc": "Omnidirectional Foundation maintains the shared properties, disclosure process, and signing key for the -yn software suite.",

      "link.overview": "Overview",
      "link.architecture": "Architecture",
      "link.grammar": "Grammar",
      "link.goals": "Goals",
      "link.security": "Security",
      "link.portal": "Portal",
      "link.downloads": "Downloads",
      "link.discussions": "Discussions",
      "link.zh": "中文",
      "link.github": "GitHub",

      "search.loading": "Loading search index…",
      "search.unavailable": "Search index is unavailable.",
      "search.noResults": "No results for “{q}”.",
      "search.resultOne": "1 result for “{q}”.",
      "search.results": "{n} results for “{q}”.",

      "sidebar.label": "Documentation",
      "sidebar.home": "Docs home",
      "sidebar.aria": "Documentation navigation",
      "toc.label": "On this page",
      "breadcrumb.aria": "Breadcrumb",
      "breadcrumb.home": "Docs",
      "docfooter.source": "Source on GitHub",
      "docfooter.repo": "Repository",
      "docfooter.releases": "Releases",
      "docfooter.security": "Security",
      "docfooter.downloads": "Downloads",
      "docfooter.www": "www.ofqfw.org",

      "docnav.overview": "Overview",
      "docnav.architecture": "Architecture",
      "docnav.grammar": "Grammar",
      "docnav.goals": "Goals",
      "docnav.zh": "中文 (zh-CN)",
      "docnav.security": "Security"
    },

    "zh-CN": {
      "meta.title": "文档 · Omnidirectional Foundation",
      "meta.description": "Omnidirectional Foundation -yn 套件文档：Foundation、Burryn、Emberyn 与 DNSyn。",
      "a11y.skip": "跳转到正文",
      "nav.aria": "主导航",
      "lang.aria": "语言",
      "theme.aria": "切换主题",
      "brand.badge": "/ 文档",
      "nav.portal": "门户",
      "nav.docs": "文档",
      "nav.code": "代码",
      "nav.downloads": "下载",
      "nav.changelog": "更新日志",
      "footer.tagline": "面向自托管网络、内容发布与语言工具的开源软件。",
      "footer.github": "GitHub",

      "home.eyebrow": "文档",
      "home.title": "-yn 套件文档。",
      "home.lead": "Omnidirectional Foundation、Burryn、Emberyn 与 DNSyn 的指南、参考与项目手册。此处所有内容均直接编译自各仓库的源文档。",
      "home.search.label": "搜索文档",
      "home.search.placeholder": "搜索文档…",
      "home.search.status": "在 Foundation、Burryn、Emberyn 与 DNSyn 文档中搜索。",
      "home.projects.heading": "项目",
      "home.projects.desc": "选择一个项目，阅读其手册、参考资料或安全策略。",

      "home.burryn.badge": "语言 · 编译器",
      "home.burryn.tagline": "面向 LLM Agent 的显式类型系统编程语言",
      "home.burryn.desc": "Burryn 是面向 LLM Agent 的静态类型系统编程语言：全显式 Rust 风格语法、零类型推断、调用期借用、显式效果与可执行断言契约。v0.1.0 编译器前端提供 bur check、bur test 与 bur iface。",

      "home.emberyn.badge": "博客 · Go",
      "home.emberyn.tagline": "单二进制自托管博客平台",
      "home.emberyn.desc": "Emberyn 将纯 Go 后端（SQLite、静态导出、原生 RSS/Sitemap 与本地媒体库）与内嵌统一 React 前端相结合，用于公开阅读与管理。",

      "home.dnsyn.badge": "DDNS · Go",
      "home.dnsyn.tagline": "多服务商、自托管动态 DNS 客户端",
      "home.dnsyn.desc": "DNSyn 支持 3 种通用协议与 16 个原生 DNS 服务商，提供交互式 Bubble Tea TUI、无头 CLI 与守护进程模式，并支持 12 种语言运行时切换。",

      "home.foundation.badge": "组织",
      "home.foundation.tagline": "门户、下载、安全与 OpenPGP 密钥",
      "home.foundation.desc": "Omnidirectional Foundation 维护 -yn 软件套件的共享站点资产、披露流程与签名密钥。",

      "link.overview": "概览",
      "link.architecture": "架构",
      "link.grammar": "语法",
      "link.goals": "目标",
      "link.security": "安全",
      "link.portal": "门户",
      "link.downloads": "下载",
      "link.discussions": "讨论",
      "link.zh": "中文",
      "link.github": "GitHub",

      "search.loading": "正在加载搜索索引…",
      "search.unavailable": "搜索索引不可用。",
      "search.noResults": "未找到与“{q}”相关的结果。",
      "search.resultOne": "找到 1 条与“{q}”相关的结果。",
      "search.results": "找到 {n} 条与“{q}”相关的结果。",

      "sidebar.label": "文档",
      "sidebar.home": "文档首页",
      "sidebar.aria": "文档导航",
      "toc.label": "本页目录",
      "breadcrumb.aria": "面包屑导航",
      "breadcrumb.home": "文档",
      "docfooter.source": "GitHub 源码",
      "docfooter.repo": "仓库",
      "docfooter.releases": "发布版本",
      "docfooter.security": "安全",
      "docfooter.downloads": "下载",
      "docfooter.www": "www.ofqfw.org",

      "docnav.overview": "概览",
      "docnav.architecture": "架构",
      "docnav.grammar": "语法",
      "docnav.goals": "目标",
      "docnav.zh": "中文 (zh-CN)",
      "docnav.security": "安全"
    }
  };

  var current = "en";

  function normalizeLocale(value) {
    if (!value) return null;
    var v = String(value).toLowerCase();
    if (v === "zh" || v.indexOf("zh-") === 0) return "zh-CN";
    if (v === "en" || v.indexOf("en-") === 0) return "en";
    return null;
  }

  function safeGet(key) {
    try {
      return window.localStorage.getItem(key);
    } catch (e) {
      return null;
    }
  }

  function safeSet(key, value) {
    try {
      window.localStorage.setItem(key, value);
    } catch (e) {}
  }

  function detectLocale() {
    var candidates = [];
    try {
      var query = new URLSearchParams(window.location.search).get("lang");
      if (query) candidates.push(query);
    } catch (e) {}
    var stored = safeGet(STORAGE_KEY);
    if (stored) candidates.push(stored);
    if (typeof navigator !== "undefined" && navigator.language) {
      candidates.push(navigator.language);
    }
    for (var i = 0; i < candidates.length; i += 1) {
      var matched = normalizeLocale(candidates[i]);
      if (matched) return matched;
    }
    return "en";
  }

  function lookup(locale, key) {
    var dict = TRANSLATIONS[locale] || TRANSLATIONS.en;
    if (Object.prototype.hasOwnProperty.call(dict, key)) return dict[key];
    if (Object.prototype.hasOwnProperty.call(TRANSLATIONS.en, key)) return TRANSLATIONS.en[key];
    return null;
  }

  function t(key) {
    var value = lookup(current, key);
    return value === null ? key : value;
  }

  function dualValue(el, base) {
    var enValue = el.getAttribute(base + "-en");
    var zhValue = el.getAttribute(base + "-zh");
    if (enValue === null && zhValue === null) return null;
    if (current === "zh-CN") return zhValue !== null ? zhValue : enValue;
    return enValue !== null ? enValue : zhValue;
  }

  function translateAttribute(el, attr, dataAttr) {
    var key = el.getAttribute(dataAttr);
    if (key) {
      var value = lookup(current, key);
      if (value !== null) el.setAttribute(attr, value);
      return;
    }
    var dual = dualValue(el, dataAttr);
    if (dual !== null) el.setAttribute(attr, dual);
  }

  function applyLocale(locale) {
    current = normalizeLocale(locale) || "en";
    document.documentElement.lang = current;

    var elements = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < elements.length; i += 1) {
      var el = elements[i];
      var key = el.getAttribute("data-i18n");
      if (!key) continue;
      var value = lookup(current, key);
      if (value !== null) el.textContent = value;
    }

    var dualElements = document.querySelectorAll("[data-i18n-en], [data-i18n-zh]");
    for (var j = 0; j < dualElements.length; j += 1) {
      var node = dualElements[j];
      if (node.hasAttribute("data-i18n")) continue;
      var text = dualValue(node, "data-i18n");
      if (text !== null) node.textContent = text;
    }

    var attrSpecs = [
      ["placeholder", "data-i18n-placeholder"],
      ["aria-label", "data-i18n-aria-label"],
      ["title", "data-i18n-title"],
      ["content", "data-i18n-content"]
    ];
    for (var a = 0; a < attrSpecs.length; a += 1) {
      var attr = attrSpecs[a][0];
      var dataAttr = attrSpecs[a][1];
      var nodes = document.querySelectorAll(
        "[" + dataAttr + "], [" + dataAttr + "-en], [" + dataAttr + "-zh]"
      );
      for (var n = 0; n < nodes.length; n += 1) {
        translateAttribute(nodes[n], attr, dataAttr);
      }
    }

    var select = document.getElementById("lang-select");
    if (select) select.value = current;
    return current;
  }

  function setLocale(locale, persist) {
    var next = normalizeLocale(locale) || "en";
    applyLocale(next);
    if (persist) {
      safeSet(STORAGE_KEY, next);
      try {
        var url = new URL(window.location.href);
        url.searchParams.set("lang", next);
        window.history.replaceState(
          window.history.state,
          "",
          url.pathname + url.search + url.hash
        );
      } catch (e) {}
    }
    try {
      document.dispatchEvent(new CustomEvent("of:langchange", { detail: { language: next } }));
    } catch (e) {
      var event = document.createEvent("CustomEvent");
      event.initCustomEvent("of:langchange", false, false, { language: next });
      document.dispatchEvent(event);
    }
    return next;
  }

  function initLanguageSelect() {
    var select = document.getElementById("lang-select");
    if (!select) return;
    if (!select.options.length) {
      for (var i = 0; i < LOCALES.length; i += 1) {
        var option = document.createElement("option");
        option.value = LOCALES[i].code;
        option.textContent = LOCALES[i].name;
        select.appendChild(option);
      }
    }
    select.value = current;
    select.addEventListener("change", function () {
      var target = normalizeLocale(select.value) || "en";
      var translations = window.OF_TRANSLATIONS;
      if (translations && translations[target] && translations[target] !== window.location.pathname) {
        safeSet(STORAGE_KEY, target);
        window.location.assign(translations[target]);
        return;
      }
      setLocale(target, true);
    });
  }

  function dispatchLanguageChange() {
    try {
      document.dispatchEvent(new CustomEvent("of:langchange", { detail: { language: current } }));
    } catch (e) {
      try {
        var event = document.createEvent("CustomEvent");
        event.initCustomEvent("of:langchange", false, false, { language: current });
        document.dispatchEvent(event);
      } catch (ignored) {}
    }
  }

  function init() {
    var translations = window.OF_TRANSLATIONS;
    var initial = translations
      ? normalizeLocale(document.documentElement.lang) || "en"
      : detectLocale();
    applyLocale(initial);
    initLanguageSelect();
    dispatchLanguageChange();
  }

  window.OF = {
    t: t,
    getLanguage: function () {
      return current;
    },
    setLanguage: function (locale) {
      return setLocale(locale, true);
    },
    applyLocale: applyLocale,
    locales: LOCALES
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
})();
