---
title: How Uber Evals 1 Million Agent Skill Invocations a Month
created: Saturday 28th November 2026 16:31
aliases:
  - Skills at Enterprise Scale
tags:
  - agents
  - llm
  - evaluation
  - observability
  - tool-use
---
- https://x.com/ubereng/article/2125008806249930999
- Type: article
- Source: Uber Engineering (@UberEng) · 24 November 2026

---

# TL;DR

Uber runs a single Git-hosted skills marketplace for every agent surface — 5,000+ skills and more than 1 million invocations a month — and treats skills as software: spec first, linter, evals, cost per invocation and a bug loop where agents file their own tickets.

# Summary

**Skills** are Markdown workflows that teach an agent one job, and at Uber they became the atomic unit of the software factory: the marketplace grew from 1 skill in October 2025 to over 5,000 in a year. The problem that follows is not authoring but governing — quality, cost and distribution across [[Claude|Claude Code]], Codex, OpenCode and an internal agent. Their answer is a Git repository as the single registry, split into three tiers (**domain**, **core**, **always-on**), installed through one CLI (`aifx`) that normalises skill distribution and MCP across agents. Quality is measured, not asserted: a **linter** distilled from prompting research, **evals** built on trajectories and blind A/B against no-skill baselines, and **cost per invocation** computed from telemetry. The headline finding is that skills usually pay for themselves: a warehouse-query skill cut tool calls by 13% and time by 31%, winning 87% of blind comparisons. The flywheel closes with **papercuts** — agents filing structured friction reports that owners triage into fixes.

# Key takeaways

- **Load skills in three stages** so thousands cost almost nothing: name plus description (~100 tokens) always loaded, body under 500 lines on invocation, scripts and resources only when a step needs them.
- **Write the spec first.** A `spec.md` holds intent and target agents; `SKILL.md` is compiled from it, so a model upgrade recompiles instead of silently breaking the skill.
- **Eval suite shape**: ~5% golden prompts with tool mocks, ~90% real prompts graded on trajectory, remainder author-graded — and 70% pass rate is healthier than 100%, because 100% means the eval is not discriminating.
- **Ablate before trusting a skill.** Run real prompts with and without it and let a blind judge decide; the biggest wins came from skills that expose something the model cannot reach, such as internal documents or warehouse queries.
- **Measure cost per invocation** as the delta in running session cost across the invocation, then attack it with four levers: code over LLMs, cheaper worker models, load-time scripts, polling moved to a background agent.
- **Code Mode over tool definitions**: 100+ MCP tools preload 50,000–70,000 tokens before the user types anything; routing calls through utility scripts and a tool gateway keeps definitions out of context.
- **Let agents file their own bugs.** A `log-papercut` skill produced thousands of structured reports in three months; hundreds became fixes.

# Tools and concepts

| Item | Role in the page |
|---|---|
| [[Agent Skills]] | The format being governed: a folder with `SKILL.md` plus scripts |
| [[AI Agents]] | The surfaces skills run on: Claude Code, Codex, OpenCode, internal agent |
| [[MCP]] | Tool servers whose definitions bloat context; blocked from skills and plugins |
| [[Observability]] | OpenTelemetry hooks emitting session and tool events that drive the metrics |
| [[Prompt Engineering]] | Source material distilled into the skill linter |
| aifx | CLI that installs skills and plugins for every agent surface |
| Skill Workshop | Authoring tool with a page per skill: usage, cost, lifecycle |
| Minion, AES, devpods | Background agent, managed sandbox and dev pods where evals run |
| Papercut | Structured friction report an agent files about its own tooling |

# When to use

1. When designing a skill library for a team and deciding how to split always-on, core and domain tiers.
2. When a skill feels expensive and you need the levers to cut cost per invocation without losing quality.
3. When setting up evals for agent workflows: trajectory grading, golden sets, blind A/B against no-skill baselines.
4. When arguing for skills as software — ownership, linter, lifecycle and telemetry — instead of a prompt dump.

# Caveats

- Vendor account of an internal platform: no eval datasets, judge prompts or absolute cost figures are published, only relative deltas.
- The 5,000-skill and 1M-invocation figures are unverified outside Uber; the "70% beats 100%" guidance is experience, not a measured law.
- Several links in the article are internal-only (Skill Workshop, Fawkes, Minion), so the tooling cannot be inspected.

---

[[Agent Skills]] [[AI Agents]] [[MCP]] [[Observability]] [[Prompt Engineering]]
