---
title: Open Factory Spec - Software Factories as Code
created: Friday 11th December 2026 23:31
aliases:
tags:
  - agents
  - agentic-workflows
  - iac
  - orchestration
---
- https://x.com/warpdotdev/article/2131089309084029166
- Type: article
- Source: Warp (@warpdotdev), 2026-12-10 · spec: https://github.com/warpdotdev/open-factory-spec

# TL;DR

Warp publishes, under MIT, a file format for describing an agent software factory as a versioned directory, separating the definition from the infrastructure that runs it.

# Summary

The Open Factory Spec (v0.1) defines a tree rooted at a `factory.yaml` plus directories for **workers** (one must be the `foreman`), **skills** (`SKILL.md`), **stages** (prompt files), **automations** (event, webhook or cron triggers), **runners** (sandboxes), **webhooks**, **scorers** (LLM-as-a-judge rubrics) and **benchmarks** (suites whose tasks pin repositories to exact commit SHAs). Identity is path-derived, so renaming a worker means moving its directory. The core schema is closed and extensions live behind an `x-` prefix. Inheritance is specified field by field: a `null` on a nullable override inherits, the same `null` on a clearable field clears, and lists and maps replace rather than merge. There is **no runtime**: Warp Factories is one implementation, and the spec is the contract others may implement.

# Key takeaways

1. Version the factory, not just the software: an agent system is an engineering artefact whose changes should be reviewable and reversible like any other.
2. Separate the definition from the runtime, and give vendors a namespace (`x-warp:`) instead of letting them add top-level keys.
3. Put an optional **blueprint** over the flow: stages, transitions written in natural language so an agent can judge the path, and **gates** where a human must answer before work continues.
4. Grade finished runs with labelled rubrics: a scorer needs at least one label above and one below `passingScore`, so a judge cannot pass everything.
5. Benchmark on your own tasks, pinned to a 40-character SHA, varying only the model or the harness, so "did this change help" becomes an experiment instead of an opinion.
6. Declare exactly one of `model` or `harness` in the defaults, and let specialists override at worker level; that is where per-agent model routing belongs.

| Concept | What it is |
|---|---|
| `factory.yaml` | Repositories, worker defaults, governance, optional blueprint |
| `workers/<slug>/worker.md` | Agent; exactly one declares `workerRole: foreman` |
| `stages/<slug>.md` | A prompt file a blueprint stage points to |
| `automations/<slug>/automation.md` | Trigger plus the prompt a run starts with |
| `runners/<slug>.yaml` | Sandbox: OS, image, compute, network policy |
| `scorers/<slug>/scorer.md` | Rubric + labels + sampling rate |
| `benchmarks/<slug>/suite.yaml` | Suite of tasks and the configurations compared |

# When to use

1. Design a multi-agent delivery system for a team and you want its shape to be reviewable in a PR.
2. Compare two harnesses or models on your own backlog, with the starting state pinned.
3. Decide whether to adopt a vendor's factory format: read the spec, not the announcement.
4. Borrow one idea only: the scorer, as a cheap rubric over finished runs.

# Caveats

v0.1, maintained by one vendor, and the JSON Schemas are the real contract, so the format will move. The article's directory list exists only as an image; the structure and every rule above come from `SPEC.md` and `docs/` in the repository. "Tens of thousands of PRs" through Warp's factories is a vendor claim, not a measurement. The spec describes how work runs and how runs are scored; it says nothing about the durable record of a task, which is what a ledger solves.

---

- [[AI Agents]]
- [[Agent platform of 2027 - blueprints from John Suh]]
