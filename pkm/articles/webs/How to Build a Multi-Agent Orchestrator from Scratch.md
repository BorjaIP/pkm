---
title: How to Build a Multi-Agent Orchestrator from Scratch
created: Tuesday 8th December 2026 19:45
aliases:
  - Multi-agent orchestrator architecture
  - RPC vs mailbox orchestration
tags:
  - agents
  - architecture
  - llm
---
- https://x.com/ErwinWu000/status/2127418399672463751
- Type: reference
- Source: @ErwinWu000 · 2026-11-30 (systems deep dive on T3 Code and Orca)

---

# TL;DR

A **harness** runs a model; an **orchestrator** wraps harnesses that cannot see each other. Cross-harness work creates four problems in a fixed order — capability injection, message delivery, state under crashes, context handoff — and each has two named solutions with a real trade-off, not a winner.

# Summary

The distinction the piece opens with is the one worth keeping: Claude Code and Codex are **native agent harnesses** (tool chain, prompt format, agentic loop around a model), and OpenCode or DeepSeek Harness can drive several providers but still inside **one** harness sharing **one** tool set. T3 Code and Orca sit a layer above and wrap isolated harnesses into a team, and they exist precisely because "several models in one harness" is easy and "several harnesses at one table" is not. The rest is four layers built bottom-up, each presented as a pair of designs with costs: MCP tool injection against CLI plus a skill manual; RPC execution trees against persistent mailboxes; transactional outbox against task/dispatch fencing; and a dual-layer thread ledger for switching models without losing caches.

# Key takeaways

1. **Harness ≠ orchestrator.** One harness, many models, one tool set — that is not orchestration. Orchestration is cross-harness: separate sessions, separate caches, no shared context.
2. **Capability injection has two shapes.** MCP registers `delegate_task` as a real tool with a JSON schema, so the model's constrained decoding makes malformed calls nearly impossible; CLI plus a skill manual is leaner in context and composes into a Unix pipeline (`git diff | jq | for …`), at the price of hand-written shell strings and skipped manual reading.
3. **RPC trees are simple and capped by the coordinator.** A worker that needs one field name from another worker must return a partial result, bounce through the coordinator and get resumed — so the coordinator becomes a relay and the team's ceiling is one thread.
4. **Mailboxes are the actor model and cost you a scheduler.** A blocked worker addresses its teammate directly and suspends in place; the orchestrator owns routing, queuing and wake-up. Everyone is converging on this: Claude Code's Agent Teams uses local JSON inboxes, Codex Multi-Agent V2 uses in-memory queues, Orca persists to SQLite for durability and dependency triggers.
5. **Two different failure windows need two different guards.** Before dispatch, a crash between "marked running" and "process spawned" leaves a zombie — fixed by a transactional outbox (state change and dispatch command committed together, background loop executes them). After dispatch, a timed-out worker that wakes late can overwrite fresh output — fixed by separating the logical **Task** from each **Dispatch ID** and dropping reports whose ID has expired. Outbox retries create duplicates, so fencing is the second line, not an alternative.
6. **Model switching needs a cursor, not a replay.** Keep an `AppThread` (the user-facing ledger) and a `ProviderThread` per harness with its native session ID plus a cursor of the last synced turn; on return, append only the missing turns as a delta — the native session and its prompt cache survive. Mind the cache TTL, minutes to an hour.

# The four layers

| Layer | Option A | Option B | What decides it |
|---|---|---|---|
| Capability injection | MCP tools (strict, schema in context) | CLI + skill (flexible, lazy-loaded) | Compliance vs composition, context tax |
| Communication | RPC execution tree | Persistent mailbox queue | How much peer-to-peer work there is |
| State & faults | Transactional outbox | Task/Dispatch ID fencing | Before vs after dispatch |
| Context handoff | Replay the thread | Dual-layer ledger with delta sync | Whether the provider cache matters |

# When to use

1. Choosing between MCP tools and a CLI for any agent that must call other agents.
2. Designing retries or timeouts for delegated work — the zombie and the late worker are separate bugs.
3. Explaining why a multi-model setup inside one harness is not the same as a team.
4. Deciding how much state an agent system needs before it can survive a crash.
5. Reading a claim like "our orchestrator supports N models" and asking which of the four layers it actually solved.

# Caveats

Architecture by reverse engineering, not measurements: the author says himself that he tore apart T3 Code and Orca, and no numbers are given for any trade-off — no latency, no token cost, no failure rates. The claims about internal designs (Claude Code's JSON inboxes, Codex's in-memory queues, Orca's SQLite mailboxes, the outbox and the cursor table) are stated without links, so they are as reliable as the author's reading of those codebases. Part 2 — driving the harness, conflicts between agents, permissions — is announced and not written. The article's own text says "necessarity", and one table was reassembled from tab-separated cells, so formatting is interpretation while content is literal.

---

Related: [[Gemini 4 Neon - Build an AI Agent team with the best Google model in 8 Steps (Full-course)]] · [[Google Antigravity + Gemini 4 Neon - How To Master Agent Teams in Claude Code KILLER (Full Course)]] · [[How Google engineers build production AI agent loops]] · [[AutoGen - Enabling Next-Gen LLM Applications via Multi-Agent Conversation]] · [[HarnessTax - How Much Does the Harness Matter for Coding Agents]] · [[AI Agents]] · [[LLM]]
