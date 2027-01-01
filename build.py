#!/usr/bin/env python3
"""Build docs.ofqfw.org from the monorepo Markdown sources.

Standard library only. Reads real project documents from
oss/Omnidirectional-Foundation/{burryn,emberyn,dnsyn} and
content/foundation.md, then writes a static site to dist/.
"""

from __future__ import annotations

import hashlib
import html
import json
import posixpath
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
FOUNDATION_DIR = HERE.parent
WWW_DIR = FOUNDATION_DIR / "omnidirect-org.github.io"
DIST = HERE / "dist"
BASE_URL = "https://docs.ofqfw.org"

BRAND_SVG = """<svg class="brand-mark" viewBox="0 0 256 256" width="28" height="28" aria-hidden="true">
          <defs>
            <mask id="brand-bite">
              <rect width="256" height="256" fill="#fff"/>
              <circle cx="160" cy="104" r="72" fill="#000"/>
            </mask>
            <linearGradient id="brand-trail" gradientUnits="userSpaceOnUse" x1="148" y1="118" x2="240.1" y2="35">
              <stop offset="0" stop-color="#4da3ff"/>
              <stop offset="1" stop-color="#a78bfa"/>
            </linearGradient>
          </defs>
          <circle cx="118" cy="144" r="88" fill="currentColor" mask="url(#brand-bite)"/>
          <g fill="url(#brand-trail)">
            <path d="M161.4 132.9 L241.2 36.1 L239.1 33.9 L134.6 103.1Z"/>
            <circle cx="148" cy="118" r="20"/>
          </g>
        </svg>"""

THEME_INIT = """<script>
    (function () {
      try {
        var saved = localStorage.getItem("of_theme");
        if (saved === "light" || saved === "dark") {
          document.documentElement.setAttribute("data-theme", saved);
        }
      } catch (e) {}
    })();
  </script>"""

THEME_TOGGLE = """<button id="theme-toggle" class="theme-toggle" type="button" aria-label="Toggle theme" data-i18n-aria-label="theme.aria">
          <svg class="icon-moon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">
            <path d="M20.5 14.5A8.5 8.5 0 0 1 9.5 3.5a8.5 8.5 0 1 0 11 11Z"></path>
          </svg>
          <svg class="icon-sun" viewBox="0 0 24 24" aria-hidden="true" focusable="false">
            <circle cx="12" cy="12" r="4"></circle>
            <path d="M12 2v2.5M12 19.5V22M4.93 4.93l1.77 1.77M17.3 17.3l1.77 1.77M2 12h2.5M19.5 12H22M4.93 19.07l1.77-1.77M17.3 6.7l1.77-1.77"></path>
          </svg>
        </button>"""

NAV_PRIMARY = [
    ("https://www.ofqfw.org/", "nav.portal", "Portal", False),
    ("https://docs.ofqfw.org/", "nav.docs", "Docs", True),
    ("https://dl.ofqfw.org/", "nav.downloads", "Downloads", False),
    ("https://code.ofqfw.org/", "nav.code", "Code", False),
]

NAV_TITLE_KEYS = {
    "Overview": "docnav.overview",
    "Architecture": "docnav.architecture",
    "Grammar": "docnav.grammar",
    "Goals": "docnav.goals",
    "中文 (zh-CN)": "docnav.zh",
    "Security": "docnav.security",
}

PROJECT_INFO = {
    "foundation": {"name": "Foundation", "route": "/foundation/"},
    "burryn": {"name": "Burryn", "route": "/burryn/"},
    "emberyn": {"name": "Emberyn", "route": "/emberyn/"},
    "dnsyn": {"name": "DNSyn", "route": "/dnsyn/"},
}

DOCS = [
    {
        "id": "foundation-readme",
        "group": "foundation-overview",
        "project": "Foundation",
        "project_key": "foundation",
        "repo": None,
        "source_path": "content/foundation.md",
        "source_file": HERE / "content" / "foundation.md",
        "route": "/foundation/",
        "title": "Foundation Overview",
        "nav_title": "Overview",
        "description": "Portal, documentation, downloads, security, and OpenPGP key for Omnidirectional Foundation.",
        "lang": "en",
    },
    {
        "id": "foundation-zh",
        "group": "foundation-overview",
        "project": "Foundation",
        "project_key": "foundation",
        "repo": None,
        "source_path": "content/foundation.zh-CN.md",
        "source_file": HERE / "content" / "foundation.zh-CN.md",
        "route": "/foundation/zh-CN.html",
        "title": "Foundation 概览",
        "nav_title": "概览",
        "description": "Omnidirectional Foundation 的门户、文档、下载、安全与 OpenPGP 密钥。",
        "lang": "zh-CN",
    },
    {
        "id": "burryn-readme",
        "group": "burryn-overview",
        "project": "Burryn",
        "project_key": "burryn",
        "repo": "burryn",
        "source_path": "README.md",
        "source_file": FOUNDATION_DIR / "burryn" / "README.md",
        "route": "/burryn/",
        "title": "Burryn Overview",
        "nav_title": "Overview",
        "description": "Burryn is a statically typed systems programming language for LLM agents with explicit syntax, call-scoped borrows, explicit effects, and executable contract assertions.",
        "lang": "en",
    },
    {
        "id": "burryn-zh",
        "group": "burryn-overview",
        "project": "Burryn",
        "project_key": "burryn",
        "repo": "burryn",
        "source_path": "README.zh-CN.md",
        "source_file": FOUNDATION_DIR / "burryn" / "README.zh-CN.md",
        "route": "/burryn/zh-CN.html",
        "title": "Burryn 中文说明",
        "nav_title": "概览",
        "description": "Burryn 是面向 LLM Agent 的静态类型系统编程语言，语法全显式，支持调用期借用、显式效果与可执行契约断言。",
        "lang": "zh-CN",
    },
    {
        "id": "burryn-architecture",
        "group": "burryn-architecture",
        "project": "Burryn",
        "project_key": "burryn",
        "repo": "burryn",
        "source_path": "docs/architecture.md",
        "source_file": FOUNDATION_DIR / "burryn" / "docs" / "architecture.md",
        "route": "/burryn/architecture.html",
        "title": "Architecture — Burryn Architecture and Implementation",
        "nav_title": "Architecture",
        "description": "Burryn v0.1.0 architecture, diagnostic contract, trust boundary, and roadmap.",
        "lang": "en",
    },
    {
        "id": "burryn-architecture-zh",
        "group": "burryn-architecture",
        "project": "Burryn",
        "project_key": "burryn",
        "repo": "burryn",
        "source_path": "docs/architecture.zh-CN.md",
        "source_file": FOUNDATION_DIR / "burryn" / "docs" / "architecture.zh-CN.md",
        "route": "/burryn/architecture.zh-CN.html",
        "title": "Architecture — Burryn 架构与实现",
        "nav_title": "架构",
        "description": "Burryn v0.1.0 架构、诊断契约、信任边界与规划范围。",
        "lang": "zh-CN",
    },
    {
        "id": "burryn-grammar",
        "group": "burryn-grammar",
        "project": "Burryn",
        "project_key": "burryn",
        "repo": "burryn",
        "source_path": "docs/grammar.md",
        "source_file": FOUNDATION_DIR / "burryn" / "docs" / "grammar.md",
        "route": "/burryn/grammar.html",
        "title": "Burryn Grammar",
        "nav_title": "Grammar",
        "description": "Lexical and syntactic reference consistent with the current Burryn parser.",
        "lang": "en",
    },
    {
        "id": "burryn-grammar-zh",
        "group": "burryn-grammar",
        "project": "Burryn",
        "project_key": "burryn",
        "repo": "burryn",
        "source_path": "docs/grammar.zh-CN.md",
        "source_file": FOUNDATION_DIR / "burryn" / "docs" / "grammar.zh-CN.md",
        "route": "/burryn/grammar.zh-CN.html",
        "title": "Burryn 语法 (Grammar)",
        "nav_title": "语法",
        "description": "与当前 Burryn 解析器一致的词法与语法参考。",
        "lang": "zh-CN",
    },
    {
        "id": "burryn-goals",
        "group": "burryn-goals",
        "project": "Burryn",
        "project_key": "burryn",
        "repo": "burryn",
        "source_path": "docs/GOALS.md",
        "source_file": FOUNDATION_DIR / "burryn" / "docs" / "GOALS.md",
        "route": "/burryn/goals.html",
        "title": "GOALS — Burryn Design Goals and Scope",
        "nav_title": "Goals",
        "description": "Burryn design goals, v0.1.0 implemented scope, and planning boundaries.",
        "lang": "en",
    },
    {
        "id": "burryn-goals-zh",
        "group": "burryn-goals",
        "project": "Burryn",
        "project_key": "burryn",
        "repo": "burryn",
        "source_path": "docs/GOALS.zh-CN.md",
        "source_file": FOUNDATION_DIR / "burryn" / "docs" / "GOALS.zh-CN.md",
        "route": "/burryn/goals.zh-CN.html",
        "title": "GOALS — Burryn 设计目标与范围",
        "nav_title": "目标",
        "description": "Burryn 设计目标、v0.1.0 已实现范围与规划边界。",
        "lang": "zh-CN",
    },
    {
        "id": "emberyn-readme",
        "group": "emberyn-overview",
        "project": "Emberyn",
        "project_key": "emberyn",
        "repo": "emberyn",
        "source_path": "README.md",
        "source_file": FOUNDATION_DIR / "emberyn" / "README.md",
        "route": "/emberyn/",
        "title": "Emberyn Overview",
        "nav_title": "Overview",
        "description": "Single-binary self-hosted blog platform built with Go, SQLite, and an embedded React frontend.",
        "lang": "en",
    },
    {
        "id": "emberyn-zh",
        "group": "emberyn-overview",
        "project": "Emberyn",
        "project_key": "emberyn",
        "repo": "emberyn",
        "source_path": "README.zh-CN.md",
        "source_file": FOUNDATION_DIR / "emberyn" / "README.zh-CN.md",
        "route": "/emberyn/zh-CN.html",
        "title": "Emberyn 中文说明",
        "nav_title": "概览",
        "description": "单二进制自托管博客平台：纯 Go 后端与内嵌统一 React 前端。",
        "lang": "zh-CN",
    },
    {
        "id": "emberyn-security",
        "group": "emberyn-security",
        "project": "Emberyn",
        "project_key": "emberyn",
        "repo": "emberyn",
        "source_path": "SECURITY.md",
        "source_file": FOUNDATION_DIR / "emberyn" / "SECURITY.md",
        "route": "/emberyn/security.html",
        "title": "Security Policy / 安全策略",
        "nav_title": "Security",
        "nav_title_zh": "安全",
        "description": "Emberyn supported versions, vulnerability reporting, and security scope.",
        "lang": "en",
    },
    {
        "id": "dnsyn-readme",
        "group": "dnsyn-overview",
        "project": "DNSyn",
        "project_key": "dnsyn",
        "repo": "dnsyn",
        "source_path": "README.md",
        "source_file": FOUNDATION_DIR / "dnsyn" / "README.md",
        "route": "/dnsyn/",
        "title": "DNSyn Overview",
        "nav_title": "Overview",
        "description": "Multi-provider, self-hosted dynamic DNS client with an interactive TUI and headless CLI/daemon modes.",
        "lang": "en",
    },
    {
        "id": "dnsyn-zh",
        "group": "dnsyn-overview",
        "project": "DNSyn",
        "project_key": "dnsyn",
        "repo": "dnsyn",
        "source_path": "README.zh-CN.md",
        "source_file": FOUNDATION_DIR / "dnsyn" / "README.zh-CN.md",
        "route": "/dnsyn/zh-CN.html",
        "title": "DNSyn 中文说明",
        "nav_title": "概览",
        "description": "多 Provider 自托管 DDNS 客户端，内置交互式 TUI 与无头 CLI/daemon 模式。",
        "lang": "zh-CN",
    },
    {
        "id": "dnsyn-security",
        "group": "dnsyn-security",
        "project": "DNSyn",
        "project_key": "dnsyn",
        "repo": "dnsyn",
        "source_path": "SECURITY.md",
        "source_file": FOUNDATION_DIR / "dnsyn" / "SECURITY.md",
        "route": "/dnsyn/security.html",
        "title": "Security Policy / 安全策略",
        "nav_title": "Security",
        "nav_title_zh": "安全",
        "description": "DNSyn supported versions, vulnerability reporting, and security scope.",
        "lang": "en",
    },
]

ROUTES = {
    (doc["repo"], doc["source_path"]): doc["route"]
    for doc in DOCS
    if doc["repo"] is not None
}
PROJECT_ROUTE = {key: info["route"] for key, info in PROJECT_INFO.items()}


def doc_output_path(route: str) -> Path:
    if route.endswith("/"):
        return DIST / route.strip("/") / "index.html" if route != "/" else DIST / "index.html"
    return DIST / route.lstrip("/")


def is_external_url(href: str) -> bool:
    parts = urlsplit(href)
    if not parts.hostname or parts.scheme not in ("http", "https", ""):
        return False
    if not parts.scheme and not href.startswith("//"):
        return False
    host = parts.hostname.lower()
    return not (host == "ofqfw.org" or host.endswith(".ofqfw.org"))


def external_link_attrs(href: str) -> str:
    return ' target="_blank" rel="noopener noreferrer"' if is_external_url(href) else ""


def resolve_url(dest: str, doc: dict, image: bool = False) -> str:
    dest = dest.strip()
    if not dest:
        return "#"
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", dest) or dest.startswith(("/", "#", "//")):
        return dest

    path_part, has_frag, frag = dest.partition("#")
    path_only, has_query, query = path_part.partition("?")
    repo = doc.get("repo")
    if not repo:
        return dest

    base_dir = posixpath.dirname(doc["source_path"])
    norm = posixpath.normpath(posixpath.join(base_dir, path_only))
    suffix = (("?" + query) if has_query else "") + (("#" + frag) if has_frag else "")

    if image:
        return (
            f"https://raw.githubusercontent.com/omnidirect-org/{repo}/main/{norm}{suffix}"
        )

    if norm == "CHANGELOG.md":
        return "https://changelog.ofqfw.org/" + (("#" + frag) if has_frag else "")

    target = ROUTES.get((repo, norm))
    if target is not None:
        return target + (("#" + frag) if has_frag else "")

    return f"https://github.com/omnidirect-org/{repo}/blob/main/{norm}{suffix}"


def plain_text(value: str) -> str:
    text = re.sub(r'<a class="heading-anchor"[^>]*>.*?</a>', " ", value)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


class MarkdownRenderer:
    FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})\s*([^\s`]*)\s*$")
    HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
    HR_RE = re.compile(r"^\s{0,3}(?:-{3,}|\*{3,}|_{3,})\s*$")
    LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
    QUOTE_RE = re.compile(r"^\s*>\s?")
    IMAGE_RE = re.compile(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)')
    LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)')

    def __init__(self, doc: dict):
        self.doc = doc
        self.headings: list[dict] = []
        self.slug_counts: dict[str, int] = {}

    def render(self, text: str) -> str:
        lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        return self.render_blocks(lines)

    # ---------- inline ----------

    def render_inline(self, text: str, tokens: list[str] | None = None) -> str:
        if tokens is None:
            tokens = []

        def stash(fragment: str) -> str:
            tokens.append(fragment)
            return f"\x00T{len(tokens) - 1}\x00"

        # Code spans first, so Markdown syntax inside them stays literal.
        out: list[str] = []
        i = 0
        length = len(text)
        while i < length:
            if text[i] == "`":
                j = i
                while j < length and text[j] == "`":
                    j += 1
                fence = text[i:j]
                end = text.find(fence, j)
                if end != -1:
                    code = text[j:end]
                    if len(code) >= 2 and code.startswith(" ") and code.endswith(" ") and code.strip():
                        code = code[1:-1]
                    out.append(stash("<code>" + html.escape(code, quote=False) + "</code>"))
                    i = end + len(fence)
                    continue
            out.append(text[i])
            i += 1
        value = "".join(out)

        def replace_image(match: re.Match[str]) -> str:
            alt = match.group(1)
            src = resolve_url(match.group(2), self.doc, image=True)
            title = match.group(3)
            alt_text = plain_text(re.sub(r"\x00T\d+\x00", "", alt))
            title_attr = f' title="{html.escape(title, quote=True)}"' if title else ""
            return stash(
                f'<img src="{html.escape(src, quote=True)}" alt="{html.escape(alt_text, quote=True)}"{title_attr} loading="lazy">'
            )

        def replace_link(match: re.Match[str]) -> str:
            label = match.group(1)
            href = resolve_url(match.group(2), self.doc)
            title = match.group(3)
            inner = self.render_inline(label, tokens)
            title_attr = f' title="{html.escape(title, quote=True)}"' if title else ""
            return stash(
                f'<a href="{html.escape(href, quote=True)}"{external_link_attrs(href)}{title_attr}>{inner}</a>'
            )

        value = self.IMAGE_RE.sub(replace_image, value)
        value = self.LINK_RE.sub(replace_link, value)

        value = html.escape(value, quote=False)
        value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value, flags=re.S)
        value = re.sub(
            r"(?<![\w])__(?!\s)(.+?)(?<!\s)__(?![\w])",
            r"<strong>\1</strong>",
            value,
            flags=re.S,
        )
        value = re.sub(
            r"(?<![\w*])\*(?![\s*])([^*\n]+?)(?<![\s*])\*(?![\w*])",
            r"<em>\1</em>",
            value,
        )
        value = re.sub(
            r"(?<![\w_])_(?![\s_])([^_\n]+?)(?<![\s_])_(?![\w_])",
            r"<em>\1</em>",
            value,
        )
        value = re.sub(r"~~(.+?)~~", r"<del>\1</del>", value, flags=re.S)

        previous = None
        while previous != value:
            previous = value
            value = re.sub(
                r"\x00T(\d+)\x00", lambda m: tokens[int(m.group(1))], value
            )
        return value

    # ---------- blocks ----------

    def is_table_start(self, lines: list[str], index: int) -> bool:
        if index + 1 >= len(lines) or "|" not in lines[index]:
            return False
        return self.parse_delimiter_row(lines[index + 1]) is not None

    def parse_delimiter_row(self, line: str) -> list[str | None] | None:
        if "|" not in line or "-" not in line:
            return None
        cells = self.split_table_row(line)
        if not cells:
            return None
        aligns: list[str | None] = []
        for cell in cells:
            cell = cell.strip()
            if not re.fullmatch(r":?-{3,}:?", cell):
                return None
            if cell.startswith(":") and cell.endswith(":"):
                aligns.append("center")
            elif cell.endswith(":"):
                aligns.append("right")
            elif cell.startswith(":"):
                aligns.append("left")
            else:
                aligns.append(None)
        return aligns

    def split_table_row(self, line: str) -> list[str]:
        value = line.strip()
        if value.startswith("|"):
            value = value[1:]
        if value.endswith("|") and not value.endswith("\\|"):
            value = value[:-1]
        cells: list[str] = []
        current: list[str] = []
        i = 0
        while i < len(value):
            ch = value[i]
            if ch == "\\" and i + 1 < len(value) and value[i + 1] == "|":
                current.append("|")
                i += 2
                continue
            if ch == "|":
                cells.append("".join(current).strip())
                current = []
            else:
                current.append(ch)
            i += 1
        cells.append("".join(current).strip())
        return cells

    def render_table(self, lines: list[str], index: int) -> tuple[str, int]:
        header_cells = self.split_table_row(lines[index])
        aligns = self.parse_delimiter_row(lines[index + 1]) or []
        index += 2
        rows: list[list[str]] = []
        while index < len(lines):
            line = lines[index]
            if not line.strip() or "|" not in line:
                break
            if self.FENCE_RE.match(line) or self.HEADING_RE.match(line):
                break
            rows.append(self.split_table_row(line))
            index += 1

        def align_attr(col: int) -> str:
            if col < len(aligns) and aligns[col]:
                return f' style="text-align: {aligns[col]}"'
            return ""

        parts = ['<div class="table-wrap"><table><thead><tr>']
        for col, cell in enumerate(header_cells):
            parts.append(f"<th{align_attr(col)}>{self.render_inline(cell)}</th>")
        parts.append("</tr></thead><tbody>")
        column_count = len(header_cells)
        for row in rows:
            if len(row) < column_count:
                row = row + [""] * (column_count - len(row))
            parts.append("<tr>")
            for col in range(column_count):
                parts.append(f"<td{align_attr(col)}>{self.render_inline(row[col])}</td>")
            parts.append("</tr>")
        parts.append("</tbody></table></div>")
        return "".join(parts), index

    def make_slug(self, inline_html: str) -> str:
        text = plain_text(inline_html).lower()
        text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
        text = re.sub(r"[\s_]+", "-", text)
        text = re.sub(r"-+", "-", text).strip("-")
        if not text:
            text = "section"
        count = self.slug_counts.get(text, 0) + 1
        self.slug_counts[text] = count
        return text if count == 1 else f"{text}-{count}"

    def render_heading(self, level: int, content: str) -> str:
        inline_html = self.render_inline(content)
        slug = self.make_slug(inline_html)
        heading_text = plain_text(inline_html)
        self.headings.append({"level": level, "id": slug, "text": heading_text})
        anchor = (
            f'<a class="heading-anchor" href="#{slug}" aria-label="Permalink">#</a>'
            if level >= 2
            else ""
        )
        return f'<h{level} id="{slug}">{inline_html}{anchor}</h{level}>'

    def parse_list(self, lines: list[str], index: int) -> tuple[str, int]:
        first = self.LIST_RE.match(lines[index])
        assert first is not None
        base_indent = len(first.group(1))
        ordered = first.group(2)[0].isdigit()
        start_number = int(re.match(r"\d+", first.group(2)).group()) if ordered else 1
        items: list[list[str]] = []
        length = len(lines)

        while index < length:
            marker = self.LIST_RE.match(lines[index])
            if marker is None:
                break
            indent = len(marker.group(1))
            if indent != base_indent or marker.group(2)[0].isdigit() != ordered:
                break

            content_indent = len(lines[index]) - len(marker.group(3))
            item_lines = [marker.group(3)]
            index += 1

            while index < length:
                line = lines[index]
                if line.strip() == "":
                    look = index
                    while look < length and lines[look].strip() == "":
                        look += 1
                    if look >= length:
                        index = look
                        break
                    next_line = lines[look]
                    next_indent = len(next_line) - len(next_line.lstrip(" "))
                    next_marker = self.LIST_RE.match(next_line)
                    if next_marker is not None and len(next_marker.group(1)) <= base_indent:
                        index = look
                        break
                    if next_indent <= base_indent and next_marker is None:
                        index = look
                        break
                    item_lines.append("")
                    index = look
                    continue

                list_match = self.LIST_RE.match(line)
                line_indent = len(line) - len(line.lstrip(" "))
                if list_match is not None and line_indent <= base_indent:
                    break
                if line_indent > base_indent:
                    if line_indent >= content_indent:
                        item_lines.append(line[content_indent:])
                    else:
                        item_lines.append(line[line_indent:])
                    index += 1
                    continue

                if re.match(r"^\s{0,3}(#{1,6}\s|```|~~~|>|---|\*\*\*|___|\|)", line):
                    break
                item_lines.append(line.lstrip() if line_indent <= base_indent else line)
                index += 1

            while item_lines and item_lines[-1].strip() == "":
                item_lines.pop()
            items.append(item_lines)

        tag = "ol" if ordered else "ul"
        start_attr = f' start="{start_number}"' if ordered and start_number != 1 else ""
        parts = [f"<{tag}{start_attr}>"]
        for item_lines in items:
            inner = self.render_blocks(item_lines)
            if inner.startswith("<p>") and inner.endswith("</p>") and inner.count("<p>") == 1:
                inner = inner[3:-4]
            parts.append(f"<li>{inner}</li>")
        parts.append(f"</{tag}>")
        return "".join(parts), index

    def is_block_start(self, lines: list[str], index: int) -> bool:
        line = lines[index]
        if not line.strip():
            return True
        if self.FENCE_RE.match(line):
            return True
        if self.HEADING_RE.match(line):
            return True
        if self.HR_RE.match(line):
            return True
        if self.QUOTE_RE.match(line):
            return True
        if self.LIST_RE.match(line):
            return True
        if self.is_table_start(lines, index):
            return True
        return False

    def render_blocks(self, lines: list[str]) -> str:
        blocks: list[str] = []
        index = 0
        length = len(lines)

        while index < length:
            line = lines[index]
            if not line.strip():
                index += 1
                continue

            fence_match = self.FENCE_RE.match(line)
            if fence_match:
                indent = len(fence_match.group(1))
                marker = fence_match.group(2)
                char = marker[0]
                minimum = len(marker)
                language = fence_match.group(3)
                index += 1
                code_lines: list[str] = []
                closing = re.compile(
                    rf"^\s*{re.escape(char)}{{{minimum},}}\s*[A-Za-z0-9_+.-]*\s*$"
                )
                while index < length and not closing.match(lines[index]):
                    code_line = lines[index]
                    if code_line.startswith(" " * indent):
                        code_line = code_line[indent:]
                    code_lines.append(code_line)
                    index += 1
                if index < length:
                    index += 1
                language_class = ""
                if language and re.fullmatch(r"[A-Za-z0-9_+.-]+", language):
                    language_class = f' class="language-{html.escape(language, quote=True)}"'
                code_html = html.escape("\n".join(code_lines), quote=False)
                blocks.append(f"<pre><code{language_class}>{code_html}</code></pre>")
                continue

            heading_match = self.HEADING_RE.match(line)
            if heading_match:
                blocks.append(
                    self.render_heading(
                        len(heading_match.group(1)), heading_match.group(2)
                    )
                )
                index += 1
                continue

            if self.HR_RE.match(line):
                blocks.append("<hr>")
                index += 1
                continue

            if self.QUOTE_RE.match(line):
                quote_lines: list[str] = []
                while index < length and self.QUOTE_RE.match(lines[index]):
                    quote_lines.append(self.QUOTE_RE.sub("", lines[index], count=1))
                    index += 1
                inner = self.render_blocks(quote_lines)
                blocks.append(f"<blockquote>{inner}</blockquote>")
                continue

            if self.is_table_start(lines, index):
                table_html, index = self.render_table(lines, index)
                blocks.append(table_html)
                continue

            if self.LIST_RE.match(line):
                list_html, index = self.parse_list(lines, index)
                blocks.append(list_html)
                continue

            paragraph_lines: list[str] = []
            while index < length:
                current = lines[index]
                if not current.strip():
                    break
                if paragraph_lines and self.is_block_start(lines, index):
                    break
                paragraph_lines.append(current.strip())
                index += 1
            text = "\n".join(paragraph_lines)
            blocks.append(f"<p>{self.render_inline(text)}</p>")

        return "\n".join(blocks)


def render_sidebar(active_doc: dict | None) -> str:
    active_id = active_doc["id"] if active_doc else None
    page_lang = active_doc["lang"] if active_doc else "en"
    parts = ['<aside class="docs-sidebar" aria-label="Documentation navigation" data-i18n-aria-label="sidebar.aria">']
    parts.append('<div class="sidebar-group"><p class="sidebar-label" data-i18n="sidebar.label">Documentation</p><ul>')
    parts.append(
        '<li><a href="/" data-i18n="sidebar.home"'
        + (' aria-current="page"' if active_id == "home" else "")
        + ">Docs home</a></li>"
    )
    parts.append("</ul></div>")
    for project_key, info in PROJECT_INFO.items():
        docs = [doc for doc in DOCS if doc["project_key"] == project_key]
        if not docs:
            continue
        groups: list[str] = []
        for doc in docs:
            if doc["group"] not in groups:
                groups.append(doc["group"])
        parts.append(
            f'<div class="sidebar-group"><p class="sidebar-label">{html.escape(info["name"])}</p><ul>'
        )
        for group in groups:
            group_docs = [doc for doc in docs if doc["group"] == group]
            target = next((doc for doc in group_docs if doc["lang"] == page_lang), None)
            if target is None:
                target = next((doc for doc in group_docs if doc["lang"] == "en"), group_docs[0])
            if page_lang == "zh-CN":
                label = target.get("nav_title_zh", target["nav_title"])
            else:
                label = target["nav_title"]
            current = ' aria-current="page"' if target["id"] == active_id else ""
            parts.append(
                f'<li><a href="{html.escape(target["route"], quote=True)}"{current}>{html.escape(label)}</a></li>'
            )
        parts.append("</ul></div>")
    parts.append("</aside>")
    return "".join(parts)


def render_toc(headings: list[dict]) -> str:
    toc = [h for h in headings if h["level"] == 2]
    if not toc:
        return ""
    parts = ['<div class="sidebar-group sidebar-toc"><p class="sidebar-label" data-i18n="toc.label">On this page</p><ul>']
    for heading in toc:
        parts.append(
            f'<li class="toc-h2"><a href="#{html.escape(heading["id"], quote=True)}">{html.escape(heading["text"])}</a></li>'
        )
    parts.append("</ul></div>")
    return "".join(parts)


def render_header() -> str:
    nav_links = []
    for href, i18n_key, label, current_page in NAV_PRIMARY:
        current = ' aria-current="page"' if current_page else ""
        attrs = external_link_attrs(href)
        nav_links.append(
            f'<a href="{html.escape(href, quote=True)}"{attrs} data-i18n="{i18n_key}"{current}>{html.escape(label)}</a>'
        )
    nav_html = "\n        ".join(nav_links)
    return f"""<a class="skip-link" href="#main" data-i18n="a11y.skip">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="https://www.ofqfw.org/" aria-label="Omnidirectional Foundation">
        {BRAND_SVG}
        <span class="brand-title">Omnidirectional Foundation</span>
        <span class="brand-badge" data-i18n="brand.badge">/ Docs</span>
      </a>
      <nav class="site-nav" aria-label="Primary" data-i18n-aria-label="nav.aria">
        {nav_html}
      </nav>
      <div class="header-controls">
        <select id="lang-select" class="lang-select" aria-label="Language" data-i18n-aria-label="lang.aria">
          <option value="en">English</option>
          <option value="zh-CN">简体中文</option>
        </select>
        {THEME_TOGGLE}
      </div>
    </div>
  </header>"""


def render_footer() -> str:
    return """<footer class="site-footer">
    <div class="footer-inner">
      <p data-i18n="footer.tagline">Open-source software for self-hosted networking, publishing, and language tooling.</p>
      <div class="footer-links">
        <a href="https://www.ofqfw.org/">www.ofqfw.org</a>
        <a href="https://docs.ofqfw.org/" data-i18n="nav.docs">Docs</a>
        <a href="https://dl.ofqfw.org/" data-i18n="nav.downloads">Downloads</a>
        <a href="https://changelog.ofqfw.org/" data-i18n="nav.changelog">Changelog</a>
        <a href="https://github.com/omnidirect-org" data-i18n="footer.github" target="_blank" rel="noopener noreferrer">GitHub</a>
      </div>
    </div>
  </footer>"""


def asset_url(name: str) -> str:
    digest = hashlib.sha256((HERE / "static" / name).read_bytes()).hexdigest()[:12]
    return f"/{name}?v={digest}"


def page_shell(
    title: str,
    canonical: str,
    description: str,
    lang: str,
    body: str,
    title_attrs: str = "",
    description_attrs: str = "",
    translations: dict[str, str] | None = None,
) -> str:
    alternate_links = ""
    translations_script = ""
    if translations:
        for locale in ("en", "zh-CN"):
            route = translations.get(locale)
            if route:
                alternate_links += (
                    f'  <link rel="alternate" hreflang="{locale}" href="{html.escape(BASE_URL + route, quote=True)}">\n'
                )
        default_route = translations.get("en") or translations.get("zh-CN")
        if default_route:
            alternate_links += (
                f'  <link rel="alternate" hreflang="x-default" href="{html.escape(BASE_URL + default_route, quote=True)}">\n'
            )
        translations_script = (
            "  <script>window.OF_TRANSLATIONS = "
            + json.dumps(translations, ensure_ascii=False)
            + ";</script>\n"
        )
    return f"""<!DOCTYPE html>
<html lang="{html.escape(lang, quote=True)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title{title_attrs}>{html.escape(title)}</title>
  <link rel="canonical" href="{html.escape(canonical, quote=True)}">
{alternate_links}  <meta name="description" content="{html.escape(description, quote=True)}"{description_attrs}>
  <meta name="theme-color" content="#f8f9fb" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0b0e14" media="(prefers-color-scheme: dark)">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="stylesheet" href="{asset_url('style.css')}">
{translations_script}  <script src="{asset_url('i18n.js')}" defer></script>
  <script src="{asset_url('app.js')}" defer></script>
  {THEME_INIT}
  <script defer src="https://stats.ofqfw.org/script.js" data-website-id="beb403d9-c3dc-427e-b1e6-cd268d94f25e" data-domains="docs.ofqfw.org"></script>
</head>
<body>
  {render_header()}
  {body}
  {render_footer()}
</body>
</html>
"""


def render_doc_page(doc: dict) -> tuple[str, str, list[dict]]:
    renderer = MarkdownRenderer(doc)
    source = doc["source_file"].read_text(encoding="utf-8")
    body_html = renderer.render(source)
    headings = renderer.headings
    content_text = plain_text(body_html)

    project_route = PROJECT_ROUTE[doc["project_key"]]
    base_overview = next((item for item in DOCS if item["route"] == project_route), None)
    if base_overview is not None:
        overview_group = [item for item in DOCS if item["group"] == base_overview["group"]]
        localized_overview = next((item for item in overview_group if item["lang"] == doc["lang"]), base_overview)
        project_route = localized_overview["route"]
    crumbs = ['<a href="/" data-i18n="breadcrumb.home">Docs</a>']
    if doc["route"] == project_route:
        crumbs.append(f'<span class="sep">/</span><span>{html.escape(doc["project"])}</span>')
    else:
        crumbs.append(
            f'<span class="sep">/</span><a href="{html.escape(project_route, quote=True)}">{html.escape(doc["project"])}</a>'
        )
        crumbs.append(
            f'<span class="sep">/</span><span>{html.escape(doc["nav_title"])}</span>'
        )

    all_docs_en = f'All {doc["project"]} docs'
    all_docs_zh = f'{doc["project"]} 全部文档'
    footer_links = [
        f'<a href="{html.escape(project_route, quote=True)}" data-i18n-en="{html.escape(all_docs_en, quote=True)}" data-i18n-zh="{html.escape(all_docs_zh, quote=True)}">{html.escape(all_docs_en)}</a>'
    ]
    if doc["repo"]:
        repo = doc["repo"]
        source_href = f"https://github.com/omnidirect-org/{repo}/blob/main/{doc['source_path']}"
        repo_href = f"https://github.com/omnidirect-org/{repo}"
        releases_href = f"https://github.com/omnidirect-org/{repo}/releases"
        footer_links.append(
            f'<a href="{html.escape(source_href, quote=True)}"{external_link_attrs(source_href)} data-i18n="docfooter.source">Source on GitHub</a>'
        )
        footer_links.append(
            f'<a href="{html.escape(repo_href, quote=True)}"{external_link_attrs(repo_href)} data-i18n="docfooter.repo">Repository</a>'
        )
        footer_links.append(
            f'<a href="{html.escape(releases_href, quote=True)}"{external_link_attrs(releases_href)} data-i18n="docfooter.releases">Releases</a>'
        )
    else:
        footer_links.append('<a href="https://www.ofqfw.org/" data-i18n="docfooter.www">www.ofqfw.org</a>')
        footer_links.append('<a href="https://dl.ofqfw.org/" data-i18n="docfooter.downloads">Downloads</a>')
        footer_links.append('<a href="https://security.ofqfw.org/" data-i18n="docfooter.security">Security</a>')

    sidebar = render_sidebar(doc)
    toc = render_toc(headings)
    sidebar_html = sidebar[:-len("</aside>")] + toc + "</aside>"

    main_html = f"""<main id="main">
    <div class="docs-shell">
      {sidebar_html}
      <div class="docs-main">
        <nav class="breadcrumb" aria-label="Breadcrumb" data-i18n-aria-label="breadcrumb.aria">
          {''.join(crumbs)}
        </nav>
        <article class="prose">
          {body_html}
        </article>
        <footer class="doc-footer">
          {''.join(footer_links)}
        </footer>
      </div>
    </div>
  </main>"""

    title = f'{doc["title"]} · Omnidirectional Foundation' + (" 文档" if doc["lang"] == "zh-CN" else " Docs")
    translations = {
        item["lang"]: item["route"]
        for item in DOCS
        if item["group"] == doc["group"]
    }
    page = page_shell(
        title=title,
        canonical=BASE_URL + doc["route"],
        description=doc["description"],
        lang=doc["lang"],
        body=main_html,
        translations=translations,
    )
    search_item = {
        "title": doc["title"],
        "project": doc["project"],
        "url": doc["route"],
        "description": doc["description"],
        "lang": doc["lang"],
        "content": content_text,
    }
    return page, content_text, [search_item]


def render_home() -> str:
    body = f"""<main id="main">
    <div class="wrap">
      <section id="projects" aria-labelledby="projects-heading">
        <div class="section-head">
          <span class="section-kicker">01</span>
          <h2 id="projects-heading" data-i18n="home.projects.heading">Projects</h2>
          <p class="section-desc" data-i18n="home.projects.desc">Pick a project to read its manual, reference material, or security policy.</p>
        </div>

        <div class="projects-grid">
          <article class="card project-card">
            <div class="project-title-row">
              <h3>Foundation</h3>
              <span class="project-badge" data-i18n="home.foundation.badge">Organization</span>
            </div>
            <p class="project-tagline" data-i18n="home.foundation.tagline">Portal, downloads, security, and OpenPGP key</p>
            <p class="project-desc" data-i18n="home.foundation.desc">Omnidirectional Foundation maintains the shared properties, disclosure process, and signing key for the -yn software suite.</p>
            <div class="project-links">
              <a href="/foundation/" data-i18n="link.overview">Overview</a>
              <a href="/foundation/zh-CN.html" data-i18n="link.zh">中文</a>
              <a href="https://www.ofqfw.org/" data-i18n="link.portal">Portal</a>
              <a href="https://dl.ofqfw.org/" data-i18n="link.downloads">Downloads</a>
              <a href="https://security.ofqfw.org/" data-i18n="link.security">Security</a>
              <a href="https://discuss.ofqfw.org/" data-i18n="link.discussions" target="_blank" rel="noopener noreferrer">Discussions</a>
            </div>
          </article>

          <article class="card project-card">
            <div class="project-title-row">
              <h3>burryn</h3>
              <span class="project-badge" data-i18n="home.burryn.badge">Language · Compiler</span>
            </div>
            <p class="project-tagline" data-i18n="home.burryn.tagline">Explicitly typed systems programming language for LLM agents</p>
            <p class="project-desc" data-i18n="home.burryn.desc">Burryn is a statically typed systems programming language for LLM agents: fully explicit Rust-style syntax, zero type inference, call-scoped borrows, explicit effects, and executable contract assertions. The v0.1.0 compiler frontend provides bur check, bur test, and bur iface.</p>
            <div class="project-links">
              <a href="/burryn/" data-i18n="link.overview">Overview</a>
              <a href="/burryn/zh-CN.html" data-i18n="link.zh">中文</a>
              <a href="/burryn/architecture.html" data-i18n="link.architecture">Architecture</a>
              <a href="/burryn/grammar.html" data-i18n="link.grammar">Grammar</a>
              <a href="/burryn/goals.html" data-i18n="link.goals">Goals</a>
              <a href="https://github.com/omnidirect-org/burryn" data-i18n="link.github" target="_blank" rel="noopener noreferrer">GitHub</a>
            </div>
          </article>

          <article class="card project-card">
            <div class="project-title-row">
              <h3>emberyn</h3>
              <span class="project-badge" data-i18n="home.emberyn.badge">Blog · Go</span>
            </div>
            <p class="project-tagline" data-i18n="home.emberyn.tagline">Single-binary self-hosted blog platform</p>
            <p class="project-desc" data-i18n="home.emberyn.desc">Emberyn pairs a pure Go backend using SQLite, static export, native RSS/Sitemap, and a local media library with an embedded unified React frontend for public reading and administration.</p>
            <div class="project-links">
              <a href="/emberyn/" data-i18n="link.overview">Overview</a>
              <a href="/emberyn/zh-CN.html" data-i18n="link.zh">中文</a>
              <a href="/emberyn/security.html" data-i18n="link.security">Security</a>
              <a href="https://github.com/omnidirect-org/emberyn" data-i18n="link.github" target="_blank" rel="noopener noreferrer">GitHub</a>
            </div>
          </article>

          <article class="card project-card">
            <div class="project-title-row">
              <h3>dnsyn</h3>
              <span class="project-badge" data-i18n="home.dnsyn.badge">DDNS · Go</span>
            </div>
            <p class="project-tagline" data-i18n="home.dnsyn.tagline">Multi-provider, self-hosted dynamic DNS client</p>
            <p class="project-desc" data-i18n="home.dnsyn.desc">DNSyn supports 3 generic protocols and 16 native DNS providers, with an interactive Bubble Tea TUI, headless CLI and daemon modes, and 12-language runtime switching.</p>
            <div class="project-links">
              <a href="/dnsyn/" data-i18n="link.overview">Overview</a>
              <a href="/dnsyn/zh-CN.html" data-i18n="link.zh">中文</a>
              <a href="/dnsyn/security.html" data-i18n="link.security">Security</a>
              <a href="https://github.com/omnidirect-org/dnsyn" data-i18n="link.github" target="_blank" rel="noopener noreferrer">GitHub</a>
            </div>
          </article>

        </div>
      </section>
      <section class="hero" aria-labelledby="hero-title">
        <p class="eyebrow" data-i18n="home.eyebrow">Documentation</p>
        <h1 id="hero-title" data-i18n="home.title">Documentation for the -yn suite.</h1>
        <p class="lead" data-i18n="home.lead">Guides, references, and project manuals for the Omnidirectional Foundation, Burryn, Emberyn, and DNSyn. Everything here is compiled directly from the source documents in each repository.</p>
        <div class="search-panel" role="search">
          <label class="sr-only" for="search-input" data-i18n="home.search.label">Search documentation</label>
          <input id="search-input" type="search" placeholder="Search documentation…" data-i18n-placeholder="home.search.placeholder" autocomplete="off" spellcheck="false" aria-controls="search-results">
          <p id="search-status" class="search-status" aria-live="polite" data-i18n="home.search.status">Search across Foundation, Burryn, Emberyn, and DNSyn docs.</p>
          <ul id="search-results" class="search-results" hidden></ul>
        </div>
      </section>

    </div>
  </main>"""
    return page_shell(
        title="Documentation · Omnidirectional Foundation",
        canonical=BASE_URL + "/",
        description="Documentation for the Omnidirectional Foundation -yn suite: Foundation, Burryn, Emberyn, and DNSyn.",
        lang="en",
        body=body,
        title_attrs=' data-i18n="meta.title"',
        description_attrs=' data-i18n-content="meta.description"',
    )


def build() -> int:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    shutil.copyfile(HERE / "static" / "style.css", DIST / "style.css")
    shutil.copyfile(HERE / "static" / "i18n.js", DIST / "i18n.js")
    shutil.copyfile(HERE / "static" / "app.js", DIST / "app.js")
    shutil.copyfile(WWW_DIR / "favicon.svg", DIST / "favicon.svg")

    search_index: list[dict] = []
    page_count = 0

    for doc in DOCS:
        page, _text, items = render_doc_page(doc)
        target = doc_output_path(doc["route"])
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8", newline="\n")
        page_count += 1
        search_index.extend(items)

    (DIST / "index.html").write_text(render_home(), encoding="utf-8", newline="\n")
    page_count += 1

    (DIST / "search-index.json").write_text(
        json.dumps(search_index, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    robots = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /cdn-cgi/\n"
        "Sitemap: https://docs.ofqfw.org/sitemap.xml\n"
    )
    (DIST / "robots.txt").write_text(robots, encoding="utf-8", newline="\n")

    urls = [BASE_URL + "/"] + [BASE_URL + doc["route"] for doc in DOCS]
    seen: set[str] = set()
    sitemap_urls = []
    for url in urls:
        if url not in seen:
            seen.add(url)
            sitemap_urls.append(url)
    sitemap_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for url in sitemap_urls:
        sitemap_lines.append(f"  <url><loc>{html.escape(url)}</loc></url>")
    sitemap_lines.append("</urlset>")
    (DIST / "sitemap.xml").write_text(
        "\n".join(sitemap_lines) + "\n", encoding="utf-8", newline="\n"
    )

    print(f"docs: built {page_count} HTML pages into {DIST}")
    return 0


if __name__ == "__main__":
    sys.exit(build())
