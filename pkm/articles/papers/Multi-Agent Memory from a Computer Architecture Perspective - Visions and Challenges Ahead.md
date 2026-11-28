---
title:  Multi-Agent Memory from a Computer Architecture Perspective - Visions and Challenges Ahead
created: Friday 13th November 2026 12:40
aliases:
tags:
  - agents
  - memory
  - multi-agent
  - architecture
---
- https://arxiv.org/abs/2603.10062
- Source: arxiv

---

# TL;DR

A position paper that treats multi-agent memory as a computer architecture problem instead of a prompt or database problem: it separates shared from distributed memory, proposes an I/O–cache–memory hierarchy for agents, and names memory consistency as the open challenge.

# Summary

The authors start from the growth of LLM agents into collaborative multi-agent systems and argue that their memory requirements no longer fit the ad-hoc "vector store plus chat history" pattern. They borrow the vocabulary of computer architecture:

1. **Two paradigms.** *Shared memory*, where agents read and write one common store, and *distributed memory*, where each agent keeps its own and they exchange explicitly.
2. **Three-layer hierarchy.** An I/O layer, a cache layer and a memory layer, mirroring how hardware trades latency against capacity.
3. **Two protocol gaps.** Cache sharing across agents, and structured access control over memory, are named as missing pieces rather than solved problems.
4. **The central claim.** The most pressing open challenge is **multi-agent memory consistency**: several agents writing the same knowledge at once, with no defined rules for what a reader sees.

The paper is a framing and challenge list, not an empirical study: it proposes the vocabulary and the agenda, and leaves the mechanisms for later work.

# Contributions

- Reframes agent memory as a systems/architecture problem.
- A concrete three-layer memory hierarchy for agents.
- Two named protocol gaps: cache sharing and access control.
- Memory consistency as the headline open problem.

# When to use

Read it when designing memory for a system where more than one agent writes: shared vault, shared database, or a fleet of subagents. It gives the questions to answer (who may write, what a reader sees, how caches are shared) before choosing a store such as an agent-memory layer or a shared file tree.

# Related

[[AI Agents]], [[Knowledge Graph]], [[Databases]], [[Software Architecture]]
