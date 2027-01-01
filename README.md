English | [中文](README.zh-CN.md)

# docs

Bilingual documentation site generator for [docs.ofqfw.org](https://docs.ofqfw.org/).

## Build

Requires Python 3 (standard library only). Clone the sibling sources `burryn`, `emberyn`, `dnsyn`, and `omnidirect-org.github.io` next to this repository, then run:

```sh
python3 build.py
```

The static site is written to `dist/`. Project manuals are compiled from the sibling repositories; Foundation pages live under `content/`.

## Layout

- `build.py` — static generator with Markdown rendering, search index, and EN/ZH navigation.
- `content/` — bilingual Foundation pages.
- `static/` — stylesheet and client scripts.

## License

Code (including scripts, configuration, templates, and CI) is licensed under Apache-2.0 (see [LICENSE](LICENSE)). Documentation, text, images, data, and other non-code content are licensed under CC BY-NC-SA 4.0 (see [LICENSE-CONTENT](LICENSE-CONTENT)).
