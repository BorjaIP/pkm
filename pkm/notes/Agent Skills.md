---
title: Agent Skills
created: Tuesday 13th October 2026 10:00
aliases:
  - Skills
tags:
  - agents
  - ai
part_of:
  - "[[AI Agents]]"
verified: 2026-11-28

---
Agent Skills are self-contained folders (a `SKILL.md` plus scripts and resources) that an AI coding agent loads on demand for specialized tasks. They work across Claude Code, Codex, Cursor and others. Install with `npx skills add <repo>` or as a Claude Code plugin; see [[Claude]] for the marketplace flow and [[AI Agents]] for the wider tooling.

## Official and registries

| Skill | Description | Install |
| ----- | ----------- | ------- |
| [anthropics/skills](https://github.com/anthropics/skills) | Official Anthropic repository of Agent Skills — self-contained skill folders Claude loads dynamically for specialized tasks. |  |
| [awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) | Curated collection of 5,400+ OpenClaw skills filtered and categorized from the official OpenClaw Skills Registry. |  |

## Development workflow

| Skill | Description | Install |
| ----- | ----------- | ------- |
| [create-agentsmd](https://skills.sh/github/awesome-copilot/create-agentsmd) | Generates standardized AGENTS.md files to help AI coding agents understand and work with your repository. Covers setup, workflow, testing, code style, and deployment. Compatible with 20+ AI coding tools. | `npx skills add https://github.com/github/awesome-copilot --skill create-agentsmd` |
| [agent-governance](https://skills.sh/github/awesome-copilot/agent-governance) | Declarative policies, intent classification, and audit trails for controlling AI agent tool access and behavior. Includes threat detection, rate limiting, trust scoring, and immutable audit logs. | `npx skills add https://github.com/github/awesome-copilot --skill agent-governance` |
| [agentic-eval](https://skills.sh/github/awesome-copilot/agentic-eval) | Iterative evaluation and refinement patterns for improving AI agent outputs through self-critique loops. Supports reflection, evaluator-optimizer architecture, and test-driven refinement. | `npx skills add https://github.com/github/awesome-copilot --skill agentic-eval` |
| [team-communication-protocols](https://skills.sh/wshobson/agents/team-communication-protocols) | Structured messaging protocols for coordinating agent teams through direct messages, broadcasts, plan approvals, and graceful shutdown. Includes teammate discovery and anti-pattern documentation. | `npx skills add https://github.com/wshobson/agents --skill team-communication-protocols` |
| [code-reviewer](https://skills.sh/google-gemini/gemini-cli/code-reviewer) | Automated code review for local changes and remote PRs with structured analysis across correctness, maintainability, security, efficiency, and test coverage. Supports GitHub CLI checkout. | `npx skills add https://github.com/google-gemini/gemini-cli --skill code-reviewer` |
| [planning-with-files](https://github.com/OthmanAdi/planning-with-files) | Claude Code skill that implements persistent markdown-based planning using a three-file pattern (task_plan.md, findings.md, progress.md) to maintain structured task tracking across context resets. |  |
| [eidos](https://github.com/agenticnotetaking/eidos) | Claude Code plugin that keeps Markdown specs and code in sync for spec-driven development | `/plugin marketplace add agenticnotetaking/eidos` then `/plugin install eidos@eidos` |
| [ponytail](https://github.com/DietrichGebert/ponytail) | Skill that makes AI coding agents write minimal code, favoring reuse over extra features | `/plugin marketplace add DietrichGebert/ponytail` then `/plugin install ponytail@ponytail` |
| [untangle-codebase](https://github.com/caldoai/skills/blob/main/skills/untangle-codebase/SKILL.md) | Manual-invocation skill that refactors a whole codebase in one pass: lists hidden links, needless links and surplus code, redesigns, fixes and repeats with subagents. |  |
| [security-audit-skill](https://github.com/cloudflare/security-audit-skill) | Cloudflare's skill for multi-phase security audits that produce independently verified, machine-readable findings |  |
| [thermo-nuclear-code-quality-review](https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/thermo-nuclear-code-quality-review/SKILL.md) | Cursor's skill for a deliberately harsh code-quality review pass over a diff or module |  |
| [modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | Chrome's skills that embed web platform expertise, best practices and browser compatibility data in coding agents, steering them away from legacy patterns; ships the `modern-web-guidance` CLI to search and retrieve guides | `npx modern-web-guidance@latest install` |

## Design and frontend

| Skill                                                               | Description                                                                                                           | Install                                                                                                                          |
| ------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| [impeccable](https://github.com/pbakaus/impeccable)                 | Design skill system for AI coding assistants; teaches typography, color, and UX anti-patterns via 20+ slash commands. |                                                                                                                                  |
| [taste-skill](https://github.com/Leonxlnx/taste-skill)              | Portable skills that steer AI coding agents away from generic frontend design                                         | `npx skills add https://github.com/Leonxlnx/taste-skill`                                                                         |
| [ai-design-skills](https://github.com/elayadesign/ai-design-skills) | Design skills for AI coding tools, currently a landing-page-design skill                                              | Copy the skill folder into `.claude/skills`                                                                                      |
| [frontend-slides](https://github.com/zarazhangrui/frontend-slides)  | Skill that generates HTML slide presentations from scratch or converts PowerPoint files                               | `/plugin marketplace add https://github.com/zarazhangrui/frontend-slides` then `/plugin install frontend-slides@frontend-slides` |
| [anatomy](https://github.com/wheresryan22/anatomy)                  | Agent skill that explains a technical idea as an interactive isometric figure (SVG, WebGL)                            | `npx skills add wheresryan22/anatomy -g -a claude-code`                                                                          |
| [archify](https://github.com/tt-a1i/archify)                        | Agent skill that turns an idea, plan or codebase into an interactive architecture diagram                             | `npx skills add tt-a1i/archify -g`                                                                                               |
| [senior-frontend](https://www.aitmpl.com/component/skills/development/senior-frontend) | Skill for building and reviewing UI code: reuses project components, covers every UI state, accessibility and phone layouts, and verifies in a browser | `npx claude-code-templates@latest --skill development/senior-frontend` |

## Diagrams and Obsidian visuals

| Skill | Description | Install |
| ----- | ----------- | ------- |
| [axton-obsidian-visual-skills](https://github.com/axtonliu/axton-obsidian-visual-skills) | Pack of three: `excalidraw-diagram` (v1.2.1, three output modes — Obsidian `.md`, standard `.excalidraw`, animated `.excalidraw` — and a design system: Excalifont, minimum sizes, semantic palette, 1200×800 canvas), `mermaid-visualizer` and `obsidian-canvas-creator` (JSON Canvas). MIT, 3.7k stars. | `/plugin marketplace add axtonliu/axton-obsidian-visual-skills` |
| [obsidian-skills (zpankz)](https://github.com/zpankz/obsidian-skills) | **Same `excalidraw-diagram` file, same version 1.2.1** — a republication of the pack above, not a second skill. Useful only as an `npx skills add` entry point. Note this is a different repo from kepano's `obsidian-skills`. | `npx skills add https://github.com/zpankz/obsidian-skills --skill excalidraw-diagram` |

How this vault uses them: one `.excalidraw.md` per topic in `private/diagrams/`, edited in place and never duplicated. The cross-agent contract (format, design rules, verification) is in `.claude/WIKI.md` at the repository root.

## Domain-specific

| Skill | Description | Install |
| ----- | ----------- | ------- |
| [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 142 ready-to-use scientific research skills for AI coding agents covering bioinformatics, genomics, drug discovery, proteomics, and multi-omics. | `npx skills add https://github.com/K-Dense-AI/scientific-agent-skills` |
| [marketingskills](https://github.com/coreyhaines31/marketingskills) | 40+ marketing skills for Claude Code and other AI coding agents: conversion optimization, copywriting, SEO, paid ads, analytics, A/B testing, retention, and growth engineering. |  |
| [Data-engineering-skills](https://github.com/AltimateAI/data-engineering-skills) | A curated list of skills and resources for data engineers |  |
| [obsidian-skills](https://github.com/kepano/obsidian-skills) | Agent skills by Obsidian's CEO following the Agent Skills spec: Obsidian Flavored Markdown, Bases, JSON Canvas, the Obsidian CLI (needs a running Obsidian), Defuddle and Knap. Works in Claude Code, Codex and OpenCode. | `npx skills add https://github.com/kepano/obsidian-skills` |
| [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | Claude Code skill bundle for bug hunting and red-team work | `/plugin install claude-bughunter@elementalsouls` |
| [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | Claude Code skills for academic research, writing, peer review and revision | `/plugin install academic-research-skills` |
| [personal-os-skills](https://github.com/ArtemXTech/personal-os-skills) | Claude Code skills linking Obsidian with meeting notes, voice dictation, tasks and NotebookLM | `/plugin marketplace add ArtemXTech/personal-os-skills` |

## Code migration and performance

| Skill | Description | Install |
| ----- | ----------- | ------- |
| [migrate-to-rust](https://github.com/google/skills/tree/main/skills/developers/migrate-to-rust) | Google's skill (v1.0.0, Apache-2.0) that clones and analyses a legacy codebase (C++, Fortran, Java, Python, C, Shell, from a GitHub URL or a local path) and migrates it to `#![forbid(unsafe_code)]` Rust: architectural blueprint, SoA/SIMD kernels, `cargo test` + `proptest` with a bounded 5-iteration self-healing loop, A/B differential parity across seeds, LLVM PGO (`llvm-profdata`, `lto = "fat"`), and a `migration_telemetry.json` ledger that renders an interactive HTML infographic. Ships `scripts/telemetry.py` (11 subcommands) and `references/pgo_and_telemetry_guide.md`. Part of the broader [google/skills](https://github.com/google/skills) collection. | Copy the skill folder to `~/.hermes/skills/software-development/` (installed on lilith) or `npx skills add https://github.com/google/skills` |

Two things worth knowing before running it: its frontmatter description is 876 characters, so it has to be cut to the 60-character index limit and the long version moved into a *When to Use* section; and it needs a Rust toolchain, which lilith does not have (`rustc` and `cargo` are absent), so the migration itself has to run on the PC or after installing `rustup`.

## Articles

- [[How Google engineers build production AI agent loops]] — Las skills como tercera pieza de la capa de contexto: empaquetadas en disco y cargadas **solo cuando el bucle las necesita**, en vez de instrucciones de cada herramienta en cada turno
- [[How Uber Evals 1 Million Agent Skill Invocations a Month]] — Uber's marketplace at 5,000+ skills and 1M invocations/month: tiers, `aifx`, linter, evals, cost per invocation and agent-filed papercuts.
- [[Ralph Wiggum - the Claude Code loop that keeps going]] — the Stop-hook pattern that turns one prompt into a bounded loop: completion promise plus iteration cap.
- [[How to Get Dangerously Good With AI Agents]] — El mismo modelo para todos; la ventaja está en la configuración alrededor: briefs de seis líneas (con «pregúntame hasta cinco dudas»), una carpeta de memoria de texto que cada agente lee antes de empezar, skills escritas desde una sesión ya corregida, evals de veinte casos con juez de otro modelo, y `taste.md` como el único activo que casi nadie escribe

---
Related: [[AI Agents]], [[Claude]], [[OpenClaw]], [[Data Engineering]], [[Software Design Methodology]], [[Obsidian]], [[Design Skills]]
