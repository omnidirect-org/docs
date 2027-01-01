[English](README.md) | 中文

# docs

[docs.ofqfw.org](https://docs.ofqfw.org/) 的双语文档站生成器。

## 构建

需要 Python 3（仅标准库）。将同级源仓库 `burryn`、`emberyn`、`dnsyn` 与 `omnidirect-org.github.io` 克隆到本仓库相邻目录，然后运行：

```sh
python3 build.py
```

静态站输出到 `dist/`。各项目手册编译自同级仓库；基金会页面位于 `content/`。

## 目录结构

- `build.py` — 静态生成器，含 Markdown 渲染、搜索索引与中英双语导航。
- `content/` — 双语基金会页面。
- `static/` — 样式表与客户端脚本。

## 许可证

代码（含脚本、配置、模板与 CI）按 Apache-2.0 许可（见 [LICENSE](LICENSE)）。文档、文字、图片、数据及其他非代码内容按 CC BY-NC-SA 4.0 许可（见 [LICENSE-CONTENT](LICENSE-CONTENT)）。
