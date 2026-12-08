---
title: Google Antigravity + Gemini 4 Neon - How To Master Agent Teams in Claude Code KILLER (Full Course)
created: Tuesday 8th December 2026 18:55
aliases:
  - Antigravity agent teams
  - Gemini 4 Neon course
tags:
  - agents
  - llm
  - code-generation
  - evaluation
  - prompt-engineering
---
- https://x.com/0xCodila/status/2125623560689369440
- Type: tutorial
- Source: @0xCodila · 2026 (growth article built on Google Antigravity and Gemini 4 Neon)

---

# TL;DR

Run agents as a **team instead of a chat**: Antigravity gives you seven escalating modes — from one chat to a swarm with verifiers — and the article's real lesson, visible in its own benchmark table, is that the same model scores 3× differently depending on the harness it runs in.

# Summary

The pitch is loud and the substance is narrower, but it exists. Antigravity is Google's desktop app for agents (Mac, Windows, Linux, free), and Gemini 4 comes in four tiers — Hydrogen, Argon, Neon, Carbon — where **Neon** is the agent workhorse and needs a paid AI Pro or Ultra plan. The core is a **seven-rung ladder**: Just Ask, Sub-agents, Orchestrator (Neon plans, Hydrogen executes), Workflows (`/run-workflow`, one job repeated), Swarm (`/swarm`, workers plus a verifier per 2-4), Boost (`/boost`, many agents on one hard bug) and Teamwork (`/teamwork-preview`, running for days). Start at the bottom and climb only when the rung below fails. Two habits carry over to any harness: `/learn` turns a correction into a persistent rule or skill, and no "done" is accepted without a check the agent can run itself.

# Key takeaways

1. **Pick the rung before the model**: a chat for a rewrite, Orchestrator for one big planned job, a swarm only when the work splits into 3-4 independent parts, Teamwork when it must run for days. Climbing costs quota, not quality.
2. **The harness moves the score more than the model**: on SWE-sweep the same model gets **39.0 % in its provider harness and 12.8 % in mini-SWE** — and Opus 5.5 shows the same pattern (10.1 % vs 3.6 %). Read that before quoting any single benchmark number as a model property.
3. **Every worker needs a verifier**: swarms add one checker per 2-4 workers, and the checker runs the tests and returns broken work. The move-planning story is the case in point — the checker caught movers arriving two days after the lease ended.
4. **Make corrections persist**: `/learn` converts a repeated correction into a project rule or a skill, with an approval step, instead of dying with the chat. Same idea as saving a reviewed workflow as a skill before scheduling it.
5. **Never accept "done" without proof**: ask for a check the agent can run — a build, a test, a launched app — and make it launch the thing itself instead of printing terminal commands for you.

# The rungs

| # | Mode | What it is | Cost signal |
|---|---|---|---|
| 1 | Just Ask | one agent, one chat | baseline |
| 2 | Sub-agents | a helper takes a side job | low |
| 3 | Orchestrator | Neon plans, Hydrogen does the grunt work | stretches quota |
| 4 | Workflows `/run-workflow` | one script that runs the same job many times | per run |
| 5 | Swarm `/swarm` | team plus a verifier per 2-4 workers | high |
| 6 | Boost `/boost` | many agents attack one hard bug | paid plan |
| 7 | Teamwork `/teamwork-preview` | runs for hours or days, interviews first | paid plan |

# When to use

1. Deciding how much machinery a task deserves before spending quota on a swarm.
2. Setting up a verifier and a `/learn` habit in any agent harness, not just Antigravity.
3. Explaining why benchmark numbers for "the model" are really numbers for a harness.
4. Cross-model review: one model builds, another checks, in the same swarm or across terminals.
5. Reading marketing-shaped agent articles without swallowing the numbers whole.

# Caveats

**A growth article, not a course.** The tone is a funnel (substack, "bookmark this"), the KILLER/99% framing carries no information, and the author is relaying other people's demos rather than his own measurements. The Theo numbers (5.95× smaller, 47.44 MB → 7.97 MB, up to 20× faster) and the Chase AI blind test (12 min and $2.16 versus 1 h 14 and $15) are quoted without methodology; treat them as anecdotes.

**The prompt pack is empty in the source.** All ten prompts exist only as headings — no bodies — and the section that would make this honest, "What It Can't Do", is empty too. The prompts are therefore missing here rather than reconstructed. Several lists the prose announces ("three things surprised me", "4 settings") live in images; the ladder and the benchmark table were transcribed from them and match the text.

**The benchmark table is Google's own** (methodology at `deepmind.google/models/evals-methodology/gemini-4-neon`), and it is not uniformly pro-Neon: Opus 5.5 wins Terminal-bench 65.8 vs 65.2 and FrontierCode 47.3 vs 46.2. What it does support is the harness claim, which contradicts the average in [[HarnessTax - How Much Does the Harness Matter for Coding Agents]] — there the harness moved success by about ±2 %, here it triples it. Both can be true: the effect is large when one harness is a minimal loop and the benchmark is agentic, and small between three mature harnesses on SWE-bench Lite. Model names, tiers and prices here are dated 2026-12.

---

Related: [[AI Agents]] · [[Agent Skills]] · [[Prompt, Context, Harness, Loop, Graph - The Full Agent Stack in One Course]] · [[HarnessTax - How Much Does the Harness Matter for Coding Agents]] · [[How Google engineers build production AI agent loops]] · [[How to Build an Agent Team in Grok Bot with Opus 5.5 and GitHub (Lauren Tan's Method)]] · [[Claude]]
