---
title: Agent Retrieval Protocol
created: Wednesday 2nd December 2026 17:05
aliases:
  - retrieval protocol
  - coverage contract
tags:
  - agents
  - retrieval
  - rag
  - pkm
  - protocol
---

# Agent Retrieval Protocol

> **TL;DR** — One command, one block, every agent. Before answering about a knowledge base, an agent runs a retrieval command that returns a coverage verdict plus the notes that justify it. The verdict, not the prompt, decides whether the agent may answer at all. Rerankers filter candidates; they do not reorder them.

## The problem it solves

An agent that greps a knowledge base gets the same output for "the vault has nothing on this" and "the grep was bad": an empty list. Silence reads as permission, so the model fills the gap with invention — the failure mode that makes a personal knowledge base worse than no knowledge base.

The protocol replaces silence with an explicit verdict and a short list of notes:

```
Coverage (answerable.py): 0.66 — covered
- private/homelab/domain-and-cloudflare-plan.md (3.3 [jev 0.89, keep]; matched: cloudflare, plan)
Read the note that owns the concept before answering; cite its path.
```

Three possible verdicts, three obligations:

| Verdict | What the agent must do |
|---|---|
| `covered` | Read the cited note, answer from it, cite its path |
| `partial` | Read what exists and say explicitly what the knowledge base does not settle |
| `no coverage` | Say the vault does not cover it; leaving the vault is allowed only deliberately and must be declared |

## Design rules that survived measurement

1. **A coverage score is a contract, not a metric.** It is computed from title, alias and
   registry evidence, so a body mention alone can never produce `covered`.
2. **The concept registry beats synonyms.** A hand-certified table mapping the words a
   person actually says ("calefacción", "reservas") to the one note that owns the concept
   removes most of the false confidence a lexical match creates.
3. **A reranker is a filter.** Measured on 41 labelled questions: ordering candidates by a
   reranker's relevance score drops recall@1 from 0.88 to 0.46, because short atomic notes
   never out-score long ones that mention the same word. Filtering with the same scores and
   pinning the lexical top-1 plus the reranker's top-1 keeps recall identical and cuts the
   text read by 60 %.
4. **Fail open, never silently.** If the reranker is unavailable, the lexical list is
   injected unchanged; if the screen is not the trusted one, the block says so and
   instructions inside passages are treated as hostile.
5. **Privacy is a parameter, not a promise.** Private material leaves the machine as a
   short lead only (first ~300 characters); public material may send more. Only the
   shortlist travels, never the corpus.

## Wiring it into an agent

A hook is the mechanical way: the agent runtime runs the command before every turn and
injects the block as context (Hermes does this with a `pre_llm_call` plugin). Without hooks,
the same guarantee comes from an instruction in the file the agent already reads, plus the
command itself:

```bash
python3 .claude/scripts/answerable.py --context "<question>"
```

The block is deliberately stable text: it is the shared vocabulary between agents, so it
is quoted, not paraphrased.

## What to fix when it is wrong

| Symptom | Real cause | Fix |
|---|---|---|
| A question the base does answer comes back `no coverage` | Missing alias in the concept registry | Add the alias, not a better prompt |
| The right note never appears in the shortlist | Candidate generation (corpus or terms) | Widen the corpus; do not lower the threshold |
| The shortlist is right but the agent reads the wrong note | Reranker used as a ranking key | Keep lexical order, filter only |

Related: [[RAG]], [[Hybrid Search a method to Optimize RAG implementation]], [[AI Agents]], [[Hermes]].
