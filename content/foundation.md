# Omnidirectional Foundation

Omnidirectional Foundation builds the open-source, self-hosted -yn software suite: DNSyn for networking, Emberyn for publishing, and Burryn for language tooling. Every project is designed to run on your own infrastructure with minimal dependencies.

## Properties

| Property | Location | Purpose |
| --- | --- | --- |
| Portal | [www.ofqfw.org](https://www.ofqfw.org/) | Foundation overview and project portal |
| Blog | [blog.ofqfw.org](https://blog.ofqfw.org/) | Engineering notes and release writing |
| Code | [code.ofqfw.org](https://code.ofqfw.org/) | Source search across the -yn repositories |
| Documentation | [docs.ofqfw.org](https://docs.ofqfw.org/) | Guides, references, and project manuals |
| Changelog | [changelog.ofqfw.org](https://changelog.ofqfw.org/) | Release timeline and project milestones |
| Downloads | [dl.ofqfw.org](https://dl.ofqfw.org/) | Distribution entry points and verification steps |
| Playground | [play.ofqfw.org](https://play.ofqfw.org/) | Playground hub and Burryn v0.1.0 local setup guide |
| Burryn Showcase | [burryn.ofqfw.org](https://burryn.ofqfw.org/) | Burryn programming language showcase |
| Status | [status.ofqfw.org](https://status.ofqfw.org/) | Service health and incident history |
| Security | [security.ofqfw.org](https://security.ofqfw.org/) | Security advisories and disclosure process |
| Security Mirror | [security-spare.ofqfw.org](https://security-spare.ofqfw.org/) | Read-only spare mirror of the security portal |
| Discussions | [discuss.ofqfw.org](https://discuss.ofqfw.org/) | Questions, ideas, and community support (GitHub Discussions) |

## Projects

- **Burryn** — statically typed systems programming language for LLM agents with an explicit Rust-style compiler frontend (v0.1.0). Start with the [overview](/burryn/), [grammar](/burryn/grammar.html), [architecture](/burryn/architecture.html), and [goals](/burryn/goals.html).
- **Emberyn** — single-binary self-hosted blog platform built with Go, SQLite, and an embedded React interface. Start with the [overview](/emberyn/) and [security policy](/emberyn/security.html).
- **DNSyn** — multi-provider, self-hosted dynamic DNS client with an interactive TUI and headless CLI/daemon modes. Start with the [overview](/dnsyn/) and [security policy](/dnsyn/security.html).

## Security and disclosure

Report vulnerabilities privately through the [security policy](https://github.com/omnidirect-org/.github/blob/main/SECURITY.md), the [security portal](https://security.ofqfw.org/), or email [security@ofqfw.org](mailto:security@ofqfw.org). Machine-readable contact details live in [security.txt](https://www.ofqfw.org/.well-known/security.txt).

## OpenPGP key

The Foundation OpenPGP key is published through WKD for `security@ofqfw.org` and as a direct download:

- [pgp-key.asc](https://dl.ofqfw.org/pgp-key.asc)
- [www.ofqfw.org/.well-known/pgp-key.asc](https://www.ofqfw.org/.well-known/pgp-key.asc)

Key fingerprint:

```text
DA63 4D3E 5E45 5F14 2971  F090 B7E9 D943 4992 3B0F
```

Look up the key through WKD:

```sh
gpg --auto-key-locate clear,wkd --locate-external-keys security@ofqfw.org
```

Release checksums and signatures on [dl.ofqfw.org](https://dl.ofqfw.org/) can be checked against this key.
