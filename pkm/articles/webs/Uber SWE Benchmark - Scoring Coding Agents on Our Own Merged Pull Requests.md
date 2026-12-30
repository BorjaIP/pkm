---
title: Uber SWE Benchmark - Scoring Coding Agents on Our Own Merged Pull Requests
created: Wednesday 30th December 2026 19:42
aliases:
  - UberBench
  - Uber SWE Benchmark
tags:
  - evaluation
  - agents
  - llm
  - code-generation
---
- https://www.uber.com/us/en/blog/uber-swe-benchmark/
- Type: article
- Source: Uber Engineering (Medisetty, Gehrke, Wang, Liu, Tang, Yao) · 16 December 2026

---

# TL;DR

Uber turns its own merged pull requests into a private exam for coding agents, and picks the model for each job by score and cost per task instead of by leaderboard or list price.

# Summary

Public leaderboards use small open-source repositories and mostly check that tests pass, so they do not say which model works best on a company's own code. **UberBench** replays 1,075 merged pull requests from three monorepos (Go, Java, Python) in sandboxes. **Machine-checked gates** decide whether a patch is correct; a review checklist and an LLM judge then score how good a correct patch is. Across 19 models from 5 vendors, many scores cannot be told apart while cost per task differs more than fivefold. The benchmark covers code generation only; Uber plans one per type of managed agent.

# Key takeaways

1. **Build tasks from merged pull requests**: keep the base commit, hold out the fix and its tests, and rewrite the description as a goal so it does not give away the solution.
2. **Validate the task before any model runs**: the original tests must fail without the fix, and the original patch must build, test and lint clean. One rejected task had a test that only renamed fixtures.
3. **Separate correct from good**: score `S = gate pass rate × mean quality of passing patches`. Only a gate can zero a patch; the judge cannot.
4. **Gates used**: build and lint; hidden tests pass; existing tests pass and are not edited; file and line scope; at least 80% of changed Go lines covered.
5. **Report the interval**: about ±0.035 on Go, so gaps under about 0.07 are not a difference, and models whose intervals overlap share a rank. Run-to-run flakiness is about 3.8%.
6. **Measure cost per task, not token price**: at the same $2/$10 list price, Sonnet 5.5 costs $0.20 per Go task and Sonnet 5 $1.40. For Opus 5.5, going from medium to max effort adds 0.037 of score for 6.8 times the cost.
7. **Block the answer leaks**: an early run showed a model reading the solution commit, so history commands such as `log`, `reflog` and `blame` are blocked.

# Tools and concepts

| Item | Role in the page |
|---|---|
| [[AI Agents]] | What is being scored, run in Claude Code, Codex or OpenCode |
| [[LLM Code Review]] | uReview, Uber's review agent, supplies half of the quality score |
| [[Kubernetes]] | Runs each task as an ephemeral agent job |
| Michelangelo, Uniflow, AES | ML platform, workflow orchestration and agent runtime with sandbox and credential isolation |
| Minion | Managed agent that turns an intent into a pull request; its tasks come next |

# When to use

1. When choosing a model or effort level for an agent and needing evidence from your own code.
2. When building an evaluation set out of merged pull requests.
3. When deciding which checks can block a change and which should only grade it.
4. When someone proposes changing models because of token price or a small leaderboard gap.

# Caveats

- **Self-reported.** Tasks, judge prompts and dashboards are not published, so nothing can be reproduced.
- **It does not evaluate reviewers.** Results do not say which model reviews code best.
- The judge is a single Claude model and may favour Claude output; the authors say so. A panel of judges is planned.
- Costs marked with an asterisk are list price times tokens. Reasoning effort was swept on Go only, and GPT-6.3 Astra's Java and Python scores are projected.
- The page disagrees with itself on the Go top rank: its description says seven models share it, the body says eleven.
- Survivorship: tasks come from merged pull requests, and those without a human review comment were dropped.

---

[[LLM Code Review]] [[AI Agents]] [[Leading AI Evaluation - A Field Guide to LLM and Agent Evaluation]] [[HarnessTax - How Much Does the Harness Matter for Coding Agents]] [[How Uber Evals 1 Million Agent Skill Invocations a Month]] [[SWE-CI Evaluating Agent Capabilities in Maintaining Codebases via Continuous Integration]]
