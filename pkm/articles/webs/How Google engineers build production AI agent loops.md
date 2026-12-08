---
title: How Google engineers build production AI agent loops
created: Tuesday 8th December 2026 18:10
aliases:
  - Google production agent loops
  - Four layers of an agent harness
tags:
  - agents
  - llm
  - prompt-engineering
  - testing
  - code-generation
---
- https://x.com/googlecloudtech/article/2129999268446400616
- https://x.com/GoogleCloudTech/status/2129999268446400616
- Type: article
- Source: Google Cloud Tech (Logan Hennessy and Smrithi Kolan, Developer Relations) · 2026-12-07

---

# TL;DR

A decent model with a great harness beats a great model with a bad harness, and Google splits that harness into four layers — learn, guard, review, score — each one built to fix a specific failure mode of a bare while loop around an LLM.

# Summary

The article argues that the shift from autocomplete to autonomous engineer is **loop engineering**: replacing the human who copied stack traces between chat and editor. A raw loop — model, tools, `while` — is brittle, so four layers wrap it. **Layer 1 (Learn)** manages the context window with a concise map (`AGENTS.md`), on-disk plans for persistent memory and skills loaded only when needed. **Layer 2 (Guard)** adds sandboxing, linters, SAST and real test suites, because a green build is not correctness and the generator should not judge itself. **Layer 3 (Review)** decouples generation from critique: an independent reviewer on the diff plus multimodal screenshot inspection of the UI. **Layer 4 (Score)** evaluates the harness itself with end-to-end benchmarks and fast checks on the session trace, so a change to `AGENTS.md` or a model upgrade is measured instead of guessed.

# Key takeaways

1. **Replace yourself as the loop**: the model is a stateless prediction engine, so anything that carries state between turns — context, plans, tests — is engineering you have to do explicitly.
2. **Feed a map, not a manual**: a lightweight `AGENTS.md` plus markdown plans on disk and modular skills beat a large stale document that rots as the repository moves.
3. **Assume author bias**: if the model that wrote the code decides when it is good enough, it declares victory at the first green build; the fix is deterministic guardrails it cannot argue with.
4. **Decouple generation from critique**: a fresh reviewer context on the diff, and screenshots of the running UI, catch what no unit test asserts — a button that exists in the DOM and renders off-screen.
5. **Score the harness, not just the task**: end-to-end suites (Terminal-Bench, DeepSWE) plus trace-level behavioural checks answer whether a prompt or model change silently regressed ten other tasks.

# Tools and concepts

| Concept | What the article says it solves |
|---|---|
| `AGENTS.md` | Concise repository map instead of an out-of-date manual |
| Markdown plans on disk | Persistent memory across runs; what is done, what failed, what is next |
| Agent skills and plugins | Domain workflows loaded on demand, not every turn |
| Sandboxed execution | A runaway command that cannot touch production |
| Linters, type-checkers, SAST, SCA | Architecture and security enforced mechanically |
| SDD / TDD | A failing test feeds the error back into the loop instead of ending it |
| Independent reviewer agent | Removes the conflict of interest in self-grading a diff |
| Multimodal UI inspection | Headless browser screenshots of how the feature actually looks |
| Terminal-Bench, DeepSWE | Macro end-to-end scoring of the harness |
| Trace checks (`pytest`-style) | Fast behavioural assertions on the sequence of tool calls |

# When to use

1. Designing or auditing an agent harness and deciding which layers are missing.
2. Explaining to a team why a stronger model did not fix an unreliable agent.
3. Setting up a repository so a coding agent works unattended: map, plans, skills, tests.
4. Building an evaluation loop after changing `AGENTS.md`, tools or the model.
5. Justifying a reviewer step or a browser-check step to someone who thinks tests are enough.

# Caveats

Vendor post by Google Cloud Developer Relations: the worked examples lean on Gemini, Gemma, Antigravity and the Google Cloud Developer Plugin with its Developer Knowledge MCP server. No numbers are given — no benchmark results, no success rates for the four layers — so the layering is a design argument, not evidence. The benchmark names are cited without results for any of them.

---

Related: [[AI Agents]] · [[Agent Skills]] · [[Prompt Engineering]] · [[Harness Engineering]] · [[Testing]] · [[MCP]] · [[HarnessTax - How Much Does the Harness Matter for Coding Agents]] · [[Prompt, Context, Harness, Loop, Graph - The Full Agent Stack in One Course]]
