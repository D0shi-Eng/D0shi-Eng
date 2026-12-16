<a id="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banners/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banners/hero-light.svg">
  <img alt="Abdulrahman AL-Doshi — AI Researcher and Software Systems Architect. Knowledge-centric neural architectures, local-first AI infrastructure and secure agent tooling." src="assets/banners/hero-dark.svg" width="100%">
</picture>

<p align="center">
  <a href="#about">About</a> ·
  <a href="#research">Research</a> ·
  <a href="#engineering-domains">Domains</a> ·
  <a href="#featured-projects">Projects</a> ·
  <a href="#technology-ecosystem">Stack</a> ·
  <a href="#electron-ai-community">Electron AI</a> ·
  <a href="#connect">Connect</a>
</p>

## About

I design AI architectures and the software systems around them. My background spans avionics, electronics and mechanical engineering, and that shapes how I build software: explicit interfaces, stated invariants, failure handling designed in from the start, and claims that are measured before they are made.

My research centres on **ANA-ECC**, an architecture that separates *what a system knows* from *the part that reasons*: knowledge is kept as small, addressable, versioned and repairable atoms, and the reasoner fetches only what each request needs. Around it I build open-source engineering tools: local-first MCP servers, agent tooling, a governed desktop platform, a provenance-aware data pipeline and a benchmarking studio for local LLMs.

On the application-security side I build **Octopus**, a code-audit desk for AI-written and developer-written code. It treats every detector output as a claim to be verified rather than a finding: claims from independent engines are clustered and pass through verification gates (source check, data-flow trace, independent corroboration, sandboxed execution proof) before anything is reported as confirmed, and the precision/recall of each tier is measured on reference corpora, sealed holdouts and OWASP/Juliet suites.

<div dir="rtl" align="right">

**نبذة:** باحث مستقل في الذكاء الاصطناعي ومهندس معماريات أنظمة برمجية، بخلفية في إلكترونيات الطيران والإلكترونيات والهندسة الميكانيكية. أعمل على معمارية **ANA-ECC** التي تفصل المعرفة عن الجزء الذي يستدل، وأطوّر أدوات مفتوحة المصدر للوكلاء والنماذج المحلية وأمن الأنظمة، ومنها **أخطبوط (Octopus)** لتدقيق الشيفرة المولّدة بالذكاء الاصطناعي بالأدلة: تحليل ساكن ودلالي وتتبّع تدفق البيانات، وبوابات تحقق تقلّل النتائج الإيجابية الكاذبة، وتنفيذ معزول لإثبات الثغرات.

</div>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/icons/divider-dark.svg">
    <img alt="" src="assets/icons/divider-light.svg" width="60%">
  </picture>
</p>

## Research

### ANA-ECC — Atomic Neural Architecture with Empty Cognitive Cores

**Research objective.** Can a system keep acquiring and correcting knowledge while the part that computes stays the same size, and without retraining the model?

**Architectural contributions (v0.4)**

- **Knowledge representation.** Knowledge lives in addressable *knowledge atoms* organised as blocks, cells, stem cells and atoms. The reasoner is an *empty cognitive core* that holds no stored facts.
- **Continual learning without model growth.** A *Dynamic Bipolar Atomic Memory* (DBAM) keeps a fixed budget of active slots while dormant knowledge grows in an append-only store.
- **Knowledge integrity.** *Knowledge DNA* (K-DNA) is a deterministic, compressed record with a SHA-256 fingerprint. Migration is crash-safe through a write-ahead journal and the KDAC address index.
- **Knowledge repair.** Answers carry a trace, so wrong atoms can be located from the trace and edited or rolled back without training.
- **Formal grounding.** The paper states nine invariants (I1–I9), argues no-loss under crashes by case analysis, and checks the invariants with 17 tests.

**Experimental validation.** CPU experiments use 5 seeds; language-model experiments use a frozen Llama-3.2 1B/3B (Δθ = 0) with 3 seeds.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/research/ana-ecc-v04-results-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/research/ana-ecc-v04-results-light.svg">
  <img alt="ANA-ECC v0.4 on a frozen Llama-3.2-1B. E17 single-hop accuracy on 2,280 invented facts: closed-book 0.0%, flat RAG 31.9%, ANA-ECC 70.2%, ANA-ECC with verification cell 99.6%. E20 two-hop: flat RAG 1.7%, ANA-ECC 87.0%, with verification cell 99.7%." src="assets/research/ana-ecc-v04-results-light.svg" width="100%">
</picture>

| Experiment | Measured result |
|---|---|
| E12 · fixed active budget | Peak active slots stayed at **64 = K<sub>max</sub>** while dormant knowledge grew to **100,000 atoms** |
| E13 · K-DNA integrity | Lossless round-trip on 100% of atoms, 3.0× compression, **0** silent corruptions under 25,000 bit flips |
| E15 · crash safety | **0** items lost across 2,000 injected crashes |
| E18 · cost of an edit | **4.5 ms** per edit, no training, and rollback restores previous answers |
| E19 · fault localisation | Injected wrong atoms located from answer traces with 100% precision and 100% recall |

**Stated limitations.** The knowledge is synthetic and relational; routing and entity matching are lexical; synonyms are not merged; the verification cell's gain belongs to the system, not to the 1B reader alone. Agents, tools and larger targets were not tested. This is a proof of concept, not a finished answer to continual learning.

#### Publications

- **v0.4 · December 2026** — *ANA-ECC v0.4: Bipolar Atomic Memory — Continual Knowledge Acquisition Without Active Model Growth*<br>DOI [10.5281/zenodo.24737292](https://doi.org/10.5281/zenodo.24737292)
- **v0.3 · November 2026** — *ANA-ECC: Knowledge-Empty Reasoners over Addressable, Repairable Knowledge Atoms — Architecture, a Formal Account of Fault Localization, and a First Experimental Test*<br>DOI [10.5281/zenodo.24635574](https://doi.org/10.5281/zenodo.24635574)

Papers are available in English and Arabic under CC BY 4.0. Code, raw results and reproduction steps are in [D0shi-Eng/ANA-ECC](https://github.com/D0shi-Eng/ANA-ECC). Author record: ORCID [0009-0005-2211-9517](https://orcid.org/0009-0005-2211-9517).

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/icons/divider-dark.svg">
    <img alt="" src="assets/icons/divider-light.svg" width="60%">
  </picture>
</p>

## Engineering Domains

| Domain | Where it shows in public work |
|---|---|
| **Neural architectures & knowledge representation** | ANA-ECC: knowledge atoms, DBAM, K-DNA, hierarchical routing |
| **Continual learning & knowledge editing** | ANA-ECC: training-free edits, rollback, trace-based fault localisation, LoRA reader study |
| **AI agents & the Model Context Protocol** | AgentBridge (OpenAPI → MCP servers), ContextVault (MCP server), 300 agent skills, a Claude Code plugin |
| **Systems architecture** | Clean/hexagonal boundaries enforced by scripts in ContextVault; Fastify API, Next.js dashboard and CLI over shared packages in AgentBridge; Rust-enforced authority in NEXUS |
| **Application security & AI-generated code review** | Octopus: evidence-based audit of AI-written and developer code; model findings must cite inventory files and quote the sink line verbatim before a vote counts |
| **Static program analysis** | Octopus: lexer plus Tree-sitter syntax trees, cross-file call graph with per-parameter summaries, taint tracking, constant-condition path sensitivity, container and receiver-type modelling |
| **Vulnerability detection & verification** | Octopus: multi-engine claims clustered by file·line·class, four verification gates, Docker execution proofs for JS/Python classes, measured precision/recall per tier |
| **Software supply chain security** | Octopus: CycloneDX 1.5 SBOM, osv-scanner and npm audit advisories, gitleaks with redaction, SHA-256-verified release installers; Pure-Data: pinned and hashed sources |
| **Security engineering** | Capability tokens and fail-closed errors (ContextVault), Ed25519-signed certificates and sandboxed checks (AgentBridge), hash-chained audit and Argon2 (NEXUS), secret scanning (Pure-Data, AI-Engineering-Skills), network-less, capability-dropped, read-only Docker sandbox and a sandboxed Electron renderer (Octopus) |
| **Local LLM infrastructure & GPU performance** | LLM Performance Studio: llama.cpp supervision, VRAM estimation, statistically guarded benchmarks, auto-tuning, NVML telemetry |
| **Data engineering & provenance** | Pure-Data: 189 pinned and hashed sources, deduplication, train/eval decontamination, JSONL/Parquet exports |
| **Developer tooling & automation** | Agent Skills library with trigger and quality evals, Precision Enforcer plugin, PowerShell installers and validators |
| **Engineering background** | Avionics, electronics and mechanical engineering |

## Featured Projects

Ordered by research and engineering depth rather than stars. "Verified" means the check was re-run while preparing this profile; "reported" means the figure comes from the project's own documentation.

### [ANA-ECC](https://github.com/D0shi-Eng/ANA-ECC) · Research architecture

Atomic neural architecture that keeps knowledge outside the reasoner as addressable, verifiable and repairable atoms, so a fixed-size model can keep acquiring knowledge.<br>
**Domain** — neural architectures, continual learning, knowledge editing<br>
**Stack** — `Python` `NumPy` `PyTorch` `PEFT/LoRA` `Ollama` `Llama-3.2`<br>
**Status** — v0.4 published on Zenodo · EN/AR papers · CC BY 4.0<br>
**Evidence** — 17/17 invariant tests pass (verified) · E17 means recomputed from the raw JSON results (verified)

### [Octopus · أخطبوط](https://github.com/D0shi-Eng/Octopus) · Application security

Desktop audit desk for AI-written and developer-written code. Independent engines (524 catalog agents, a semantic data-flow analyzer over Tree-sitter syntax trees and a cross-file call graph, optional semgrep, gitleaks, osv-scanner, npm audit, CodeQL and model agents) emit claims; four gates (source, flow, two independent engines, sandboxed execution proof) decide what is confirmed. Exports SARIF 2.1.0 and a CycloneDX 1.5 SBOM, and proposes reversible patches tested in a network-less Docker container.<br>
**Domain** — application security, static analysis, AI-generated code verification, supply chain<br>
**Stack** — `TypeScript` `Electron` `React 19` `Tree-sitter` `Docker` `semgrep` `SARIF` `CycloneDX`<br>
**Status** — v0.7.0 release · Windows installer (unsigned) and source build · Apache-2.0<br>
**Evidence** — 345 tests pass and typecheck clean (verified) · reference corpus: confirmed P/R 1.000/0.905, claims 0.955/1.000 (verified) · sealed holdout blind6: confirmed 1.000/0.111, claims 0.706/0.667; OWASP BenchmarkJava claims Youden 0.444 (reported) · confirmed-tier recall stays low by design without a second engine

### [LLM Performance Studio](https://github.com/D0shi-Eng/LLM-Performance) · Local LLM infrastructure

Windows desktop studio that runs, supervises, fairly benchmarks and auto-tunes local LLMs on NVIDIA GPUs. A verdict needs non-overlapping ranges and at least a 2% effect, otherwise it reports "no real difference".<br>
**Domain** — local inference, GPU performance, desktop engineering<br>
**Stack** — `Python 3.13` `FastAPI` `React 18` `TypeScript` `llama.cpp` `NVML` `pywebview`<br>
**Status** — v0.1.0 · Windows 10/11 · Apache-2.0<br>
**Evidence** — 641 pytest tests and 92% line coverage (reported; Windows-only dependencies)

### [AgentBridge](https://github.com/D0shi-Eng/AgentBridge) · Agent infrastructure

Turns OpenAPI 3.0/3.1 specifications into reviewable TypeScript MCP servers, runs static and sandboxed live checks, and issues an Ed25519-signed certificate only when policy and evidence requirements are met.<br>
**Domain** — AI agents, MCP, code generation, API security<br>
**Stack** — `TypeScript` `Fastify` `Next.js` `PostgreSQL + pgvector` `Redis` `Docker`<br>
**Status** — v0.1.0 · self-hosted, single-user local install · Apache-2.0

### [ContextVault](https://github.com/D0shi-Eng/Context_Vault) · Secure MCP server

Local-first MCP server that gives AI clients capability-scoped, evidence-preserving access to explicitly authorised files: content-free inspection, bounded retrieval, SHA-256 verification and no network surface.<br>
**Domain** — AI security, MCP, clean architecture<br>
**Stack** — `TypeScript` `MCP SDK` `Zod` `Vitest` `Stryker`<br>
**Status** — pre-release · stdio only · Apache-2.0

### [NEXUS](https://github.com/D0shi-Eng/Nexus1) · Governance platform

Local-first Windows desktop platform for obligations, evidence and approvals, with separation of duties and a hash-chained audit trail enforced in the Rust backend.<br>
**Domain** — governance, risk and compliance, desktop systems<br>
**Stack** — `Rust` `Tauri 2` `React 19` `TypeScript` `SQLite`<br>
**Status** — v0.1.0 release candidate · source-only, unsigned · Apache-2.0

### [AI Engineering Skills](https://github.com/D0shi-Eng/AI-Engineering-Skills) · Agent skills library

300 Agent Skills for Claude across 15 engineering domains, built by one generator from reviewable sources, with trigger-accuracy and task-quality evaluations.<br>
**Domain** — AI agents, developer tooling, evaluation<br>
**Stack** — `Agent Skills (SKILL.md)` `Python` `PowerShell`<br>
**Status** — v2.1.1 release · bilingual EN/AR · Apache-2.0<br>
**Evidence** — 300 skills present (verified) · held-out trigger accuracy 60/60 and task quality 86% → 99% (reported)

#### Also open source

- **[Pure-Data](https://github.com/D0shi-Eng/Pure-Data)**: provenance-aware data platform with 189 official sources, downloaded, verified (SHA-256 and revision), deduplicated, decontaminated and exported as JSONL, Parquet and knowledge atoms. `Python`
- **[Precision Enforcer for Claude Code](https://github.com/D0shi-Eng/precision-enforcer-for-claude-code)**: defence-in-depth Claude Code plugin that enforces concise, evidence-preserving responses with a deterministic local Stop gate. Zero dependencies; 22/22 tests pass (verified). `JavaScript`

## Technology Ecosystem

| Area | Tools used in public projects |
|---|---|
| **Programming languages** | TypeScript · Rust · Python · JavaScript · Go · PowerShell · SQL |
| **AI & machine learning** | llama.cpp · Ollama · Hugging Face (Transformers, PEFT/LoRA) · PyTorch · NumPy · GGUF · Model Context Protocol |
| **Systems & infrastructure** | Docker · PostgreSQL + pgvector · Redis · SQLite · NVML · Windows Job Objects · pnpm workspaces |
| **Security & cryptography** | Ed25519 signatures · SHA-256 integrity · Argon2 · hash-chained audit logs · capability tokens · secret scanning |
| **Application security & analysis** | Tree-sitter · taint/data-flow analysis · semgrep · CodeQL (SARIF import) · gitleaks · osv-scanner · npm audit · SARIF 2.1.0 · CycloneDX 1.5 SBOM · OWASP Benchmark · Juliet |
| **Desktop & web engineering** | Tauri 2 · Electron · React · Next.js · Fastify · FastAPI · Vite · Tailwind CSS · pywebview / WebView2 |
| **Developer tools & testing** | Vitest · pytest · Stryker mutation testing · ESLint · uv · electron-builder · GitHub Actions · Claude Code plugins |

## GitHub Analytics

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats/overview-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stats/overview-light.svg">
  <img alt="GitHub overview: public original repositories, stars, published releases and languages by code volume." src="assets/stats/overview-light.svg" width="100%">
</picture>

<sub>Generated inside this repository by <a href="scripts/generate_stats.py"><code>scripts/generate_stats.py</code></a> from the GitHub API, counting public, non-fork repositories only, and refreshed weekly by a GitHub Action. No third-party stats service is used.</sub>

## Electron AI Community

<p align="center">
  <img src="assets/branding/electron-ai-logo.webp" alt="Electron AI | إلكترون logo" width="150">
</p>

<h3 align="center">Electron AI | إلكترون</h3>

<p align="center"><b>Artificial Intelligence · Engineering · Research · Open Source</b></p>

<p align="center">
A technical community for AI research, open-source tools and projects, agent engineering, local models, training, automation and educational content.
</p>

<p align="center">
  <a href="https://t.me/Electron_AI1"><img src="assets/social/join-telegram-button.svg" alt="Join Electron AI on Telegram" height="52"></a>
</p>

<p align="center">
  <a href="https://t.me/Electron_AI1"><img src="assets/social/electron-ai-telegram-qr.svg" alt="QR code linking to https://t.me/Electron_AI1" width="150"></a><br>
  <sub>Scan to join · <a href="https://t.me/Electron_AI1">t.me/Electron_AI1</a></sub>
</p>

## Connect

<p align="center">
  <a href="https://github.com/D0shi-Eng">GitHub</a> ·
  <a href="https://t.me/Electron_AI1">Telegram · Electron AI</a> ·
  <a href="https://x.com/Abdulr3hm33n">X · @Abdulr3hm33n</a> ·
  <a href="https://doi.org/10.5281/zenodo.24737292">Zenodo</a> ·
  <a href="https://orcid.org/0009-0005-2211-9517">ORCID</a>
</p>

<p align="center"><sub>Banner, figures, stats and QR code are generated by scripts in this repository · the Electron AI logo is the community's own mark · <a href="#top">Back to top</a></sub></p>
