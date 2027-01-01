# Omnidirectional Foundation

Omnidirectional Foundation 打造开源自托管的 -yn 软件套件：面向网络的 DNSyn、面向发布与内容管理的 Emberyn，以及面向语言工具链的 Burryn。每个项目都以便于在您自己的基础设施上运行、并保持最少依赖为设计目标。

## 资产

| 资产 | 位置 | 用途 |
| --- | --- | --- |
| 门户 | [www.ofqfw.org](https://www.ofqfw.org/) | 基金会概览与项目门户 |
| 博客 | [blog.ofqfw.org](https://blog.ofqfw.org/) | 工程笔记与发布文章 |
| 代码 | [code.ofqfw.org](https://code.ofqfw.org/) | 跨 -yn 仓库的源码搜索 |
| 文档 | [docs.ofqfw.org](https://docs.ofqfw.org/) | 指南、参考与项目手册 |
| 更新日志 | [changelog.ofqfw.org](https://changelog.ofqfw.org/) | 发布时间线与项目里程碑 |
| 下载 | [dl.ofqfw.org](https://dl.ofqfw.org/) | 分发入口与校验步骤 |
| 演练场 | [play.ofqfw.org](https://play.ofqfw.org/) | 演练场入口与 Burryn v0.1.0 本地指南 |
| Burryn 展示站 | [burryn.ofqfw.org](https://burryn.ofqfw.org/) | Burryn 编程语言展示站 |
| 服务状态 | [status.ofqfw.org](https://status.ofqfw.org/) | 服务健康与事件历史 |
| 安全通告 | [security.ofqfw.org](https://security.ofqfw.org/) | 安全通告与披露流程 |
| 安全通告备站 | [security-spare.ofqfw.org](https://security-spare.ofqfw.org/) | 安全通告门户只读备用镜像 |
| 讨论区 | [discuss.ofqfw.org](https://discuss.ofqfw.org/) | 问题、想法与社区支持（GitHub Discussions） |

## 项目

- **Burryn** — 面向 LLM Agent 的静态类型系统编程语言，提供显式 Rust 风格编译器前端（v0.1.0）。从[概览](/burryn/)、[语法](/burryn/grammar.html)、[架构](/burryn/architecture.html)与[目标](/burryn/goals.html)开始阅读。
- **Emberyn** — 基于 Go、SQLite 与嵌入式 React 界面的单二进制自托管博客平台。从[概览](/emberyn/)与[安全策略](/emberyn/security.html)开始阅读。
- **DNSyn** — 支持多 DNS 服务商的自托管动态 DNS 客户端，提供交互式 TUI 与无头 CLI/守护进程模式。从[概览](/dnsyn/)与[安全策略](/dnsyn/security.html)开始阅读。

## 安全与披露

通过[安全策略](https://github.com/omnidirect-org/.github/blob/main/SECURITY.md)、[安全通告站](https://security.ofqfw.org/)或发送邮件至 [security@ofqfw.org](mailto:security@ofqfw.org) 私密报告漏洞。机器可读的联系方式见 [security.txt](https://www.ofqfw.org/.well-known/security.txt)。

## OpenPGP 密钥

基金会的 OpenPGP 密钥通过 WKD 为 `security@ofqfw.org` 发布，并提供直接下载：

- [pgp-key.asc](https://dl.ofqfw.org/pgp-key.asc)
- [www.ofqfw.org/.well-known/pgp-key.asc](https://www.ofqfw.org/.well-known/pgp-key.asc)

密钥指纹：

```text
DA63 4D3E 5E45 5F14 2971  F090 B7E9 D943 4992 3B0F
```

通过 WKD 查询密钥：

```sh
gpg --auto-key-locate clear,wkd --locate-external-keys security@ofqfw.org
```

[dl.ofqfw.org](https://dl.ofqfw.org/) 上的发布校验和与签名可使用此密钥验证。
