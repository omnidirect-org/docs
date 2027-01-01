/* Omnidirectional Foundation Docs — theme toggle and client-side search */

(function () {
  "use strict";

  function translate(key, params) {
    var text =
      window.OF && typeof window.OF.t === "function" ? window.OF.t(key) : key;
    if (params) {
      for (var name in params) {
        if (Object.prototype.hasOwnProperty.call(params, name)) {
          text = text.replace(new RegExp("\\{" + name + "\\}", "g"), params[name]);
        }
      }
    }
    return text;
  }

  function resolvedTheme() {
    var explicit = document.documentElement.getAttribute("data-theme");
    if (explicit === "light" || explicit === "dark") return explicit;
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches
      ? "dark"
      : "light";
  }

  function initTheme() {
    var button = document.getElementById("theme-toggle");
    if (!button) return;
    button.addEventListener("click", function () {
      var next = resolvedTheme() === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      try {
        localStorage.setItem("of_theme", next);
      } catch (e) {}
    });
  }

  function initSearch() {
    var input = document.getElementById("search-input");
    var results = document.getElementById("search-results");
    var status = document.getElementById("search-status");
    if (!input || !results || !status) return;

    var entries = null;
    var loading = null;

    function loadIndex() {
      if (entries) return Promise.resolve(entries);
      if (loading) return loading;
      status.textContent = translate("search.loading");
      loading = fetch("/search-index.json")
        .then(function (response) {
          if (!response.ok) throw new Error("HTTP " + response.status);
          return response.json();
        })
        .then(function (data) {
          entries = Array.isArray(data) ? data : [];
          return entries;
        })
        .catch(function () {
          loading = null;
          entries = [];
          status.textContent = translate("search.unavailable");
          return entries;
        });
      return loading;
    }

    function makeExcerpt(content, terms) {
      var lower = content.toLowerCase();
      var index = -1;
      for (var i = 0; i < terms.length; i++) {
        var found = lower.indexOf(terms[i]);
        if (found !== -1 && (index === -1 || found < index)) index = found;
      }
      if (index === -1) index = 0;
      var start = Math.max(0, index - 70);
      var end = Math.min(content.length, start + 190);
      var excerpt = content.slice(start, end).trim();
      if (start > 0) excerpt = "… " + excerpt;
      if (end < content.length) excerpt = excerpt + " …";
      return excerpt;
    }

    function render(query) {
      var terms = query.toLowerCase().split(/\s+/).filter(Boolean);
      results.textContent = "";
      if (terms.length === 0) {
        results.hidden = true;
        status.textContent = translate("home.search.status");
        return;
      }

      var index = entries || [];
      var matches = [];
      for (var i = 0; i < index.length; i++) {
        var item = index[i];
        var haystack = (item.title + " " + item.project + " " + item.content).toLowerCase();
        var matched = true;
        for (var j = 0; j < terms.length; j++) {
          if (haystack.indexOf(terms[j]) === -1) {
            matched = false;
            break;
          }
        }
        if (!matched) continue;
        var score = 0;
        var titleLower = item.title.toLowerCase();
        for (var k = 0; k < terms.length; k++) {
          if (titleLower.indexOf(terms[k]) !== -1) score += 8;
          if (item.project.toLowerCase().indexOf(terms[k]) !== -1) score += 3;
        }
        score += Math.min(10, haystack.split(terms[0]).length - 1);
        matches.push({ item: item, score: score });
      }

      matches.sort(function (a, b) {
        return b.score - a.score || a.item.title.localeCompare(b.item.title);
      });
      var shown = matches.slice(0, 12);

      if (shown.length === 0) {
        status.textContent = translate("search.noResults", { q: query });
        results.hidden = true;
        return;
      }

      status.textContent = translate(
        shown.length === 1 ? "search.resultOne" : "search.results",
        { n: shown.length, q: query }
      );

      shown.forEach(function (match) {
        var item = match.item;
        var li = document.createElement("li");
        li.className = "search-result";

        var link = document.createElement("a");
        link.href = item.url;

        var title = document.createElement("span");
        title.className = "search-result-title";
        title.textContent = item.title;

        var project = document.createElement("span");
        project.className = "search-result-project";
        project.textContent = item.project;

        link.appendChild(title);
        link.appendChild(project);
        li.appendChild(link);

        var excerpt = document.createElement("p");
        excerpt.className = "search-result-excerpt";
        excerpt.textContent = makeExcerpt(item.content, terms);
        li.appendChild(excerpt);

        results.appendChild(li);
      });
      results.hidden = false;
    }

    input.addEventListener("input", function () {
      var query = input.value.trim();
      if (!query) {
        render("");
        return;
      }
      loadIndex().then(function () {
        render(input.value.trim());
      });
    });

    input.addEventListener("focus", function () {
      loadIndex();
    });

    document.addEventListener("of:langchange", function () {
      var query = input.value.trim();
      if (!query) {
        render("");
      } else if (entries) {
        render(query);
      } else {
        status.textContent = translate("search.loading");
      }
    });
  }

  function start() {
    initTheme();
    initSearch();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
