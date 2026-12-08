---
title:  MeMo - Memory as a Model
created: Sunday 29th November 2026 03:08
aliases:
  - MEMO
  - Memory as a Model
tags:
  - llm
  - rag
  - agents
---
- https://arxiv.org/pdf/2605.15156
- Source: arxiv (cs.CL, v2 2026-05-20)

---

# TL;DR

Encodes new knowledge into a **dedicated memory model** while the base LLM stays frozen, so refreshing a corpus costs a training job on the memory module instead of a fine-tune or a retrieval index.

# Summary

Models frozen after pretraining cannot absorb timely domain knowledge, while fine-tuning risks **catastrophic forgetting** and retrieval pipelines depend on chunk quality, top-k and embeddings that blur **cross-document relationships**. MeMo adds a modular memory model trained on the new corpus and leaves the LLM's parameters untouched, so the base model needs neither weights nor logits and works equally with open and closed APIs. Retrieval cost at inference becomes independent of **corpus size** instead of a search that grows with it. Reported benchmarks are **BrowseComp-Plus**, **NarrativeQA** and **MuSiQue**, chosen because long documents and multi-hop questions are where naive retrieval fails first.

Three roles, never one model. A frozen **GENERATOR** turns the corpus into a synthetic question–answer set of *reflections* in five steps — fact extraction (direct and indirect), consolidation of overlapping pairs, verification and rewriting for self-containment, entity surfacing, and cross-document synthesis — with **no document IDs embedded anywhere**, so the memory cannot cheat by memorising provenance. A **MEMORY model** (1B–14B, SFT on those reflections) internalises the corpus and answers only in natural language. At inference the frozen **EXECUTIVE model** drives a three-stage protocol: **Grounding** (decompose the query into atomic clue-probing sub-questions, answered independently), **Entity identification** (narrow candidates until one entity remains or the budget runs out; skip stage three if none), **Answer seeking** (query supporting facts, then synthesise). Everything crosses the text interface, which is what makes a closed API usable as the executive.

# Key results

Accuracy (%), MEMORY = Qwen2.5-14B. Each cell is Qwen2.5-32B-Instruct / Gemini-3-Flash as executive:

| Method | BrowseComp-Plus | NarrativeQA | MuSiQue |
|---|---:|---:|---:|
| Perfect Retrieval (upper bound) | 79.67 / 88.33 | 51.42 / 60.41 | 62.83 / 73.00 |
| NV-Embed-V2 | 50.67 / 57.00 | 20.59 / 26.62 | 37.47 / 46.60 |
| HippoRAG2 | 56.11 / 66.33 | 21.39 / 23.21 | 42.17 / 57.00 |
| Cartridges | 0.00 / — | 3.75 / — | 8.57 / — |
| **MeMo** | **54.22 / 66.67** | **26.85 / 53.58** | **48.30 / 60.20** |

- **Not a uniform win**: on BrowseComp-Plus with the Qwen executive it is 1.89 points *below* HippoRAG2, and with Gemini it is level (66.67 vs 66.33). The wins are NarrativeQA (+5.5 with Qwen, +30.4 with Gemini) and MuSiQue (+6.1 / +3.2).
- **Swapping the executive is the point**: from Qwen2.5-32B to Gemini-3-Flash the same memory gains 12.45, 26.73 and 11.90 points on the three benchmarks, with no retraining.
- **Retrieval noise**: adding one negative document per evidence document costs NV-Embed-V2 and HippoRAG2 up to 6.22 points and 5.16 on MuSiQue; MeMo moves +0.55 and −1.77, inside one standard deviation.
- **Size scales**: 1.5B → 14B memory helps every benchmark, but how much depends on the executive's reasoning — the gap widens on NarrativeQA and narrows on BrowseComp-Plus and MuSiQue.
- **Full SFT beats LoRA badly** for knowledge internalisation: with Qwen2.5-14B, 48.78 vs 54.22 on BrowseComp-Plus and 43.94 vs 50.07 on MuSiQue; LFM2.5-1.2B collapses to 0.78 because a Llama-shaped LoRA target set leaves half its projections frozen.

# Key contributions

1. Proposes **memory as a model**: a separately trained component holds the new knowledge while the LLM stays frozen.
2. Avoids **catastrophic forgetting** structurally, since the base weights are never updated.
3. Removes the need for weight and logit access, which makes the method **plug-and-play with closed-source LLMs**.
4. Makes **inference retrieval cost independent of corpus size**, unlike index search that scales with the collection.
5. **Reflection QA synthesis** as the training signal: compositional, cross-document pairs rather than paraphrases, which is the stated reason it generalises to unseen queries.
6. Demonstrates **robustness to retrieval noise** and better use of cross-document relationships against existing methods on three benchmarks.

# When to cite

1. When arguing that top-k and embedding quality are the weak link of RAG on multi-hop questions.
2. When explaining why a frozen model plus an external memory module can beat fine-tuning for fresh domain knowledge.
3. When a system must stay on a closed LLM whose weights are inaccessible but whose knowledge still has to be refreshed.
4. When comparing architectures for agent memory: retrieval index, knowledge graph or trained memory module.
5. When comparing LoRA against full SFT for knowledge internalisation, where LoRA loses by 5–6 points and can collapse outright.
6. When a corpus is stable and queried often enough that a per-corpus training run amortises — and the cost has to be named.

# Caveats

- **"Plug-and-play" applies to the executive, not the memory.** Every new corpus needs its own synthesis run and SFT; the authors list the upfront training cost as a limitation, with step five scaling as O(k·C²·Q²).
- Memory capacity is a hard bound the paper does not measure: it hypothesises that dense corpora will exceed a fixed-size memory.
- The distance to **perfect retrieval stays wide** — 66.67 against 88.33 on BrowseComp-Plus with Gemini — so this is a better retriever, not a solved problem.
- Three benchmarks, all English, corpora of a few thousand documents; no web scale, and no latency or cost-per-query figures, only the constant-time claim.
- The headline memory is 14B; the 1B–1.5B variants are markedly weaker, so "small memory model" does less work than the framing suggests.

---

[[LLM]]
[[RAG]]
[[AI Agents]]
[[Prompt Engineering]]
[[Graph Engineering with Kimi K3 - A to Z Guide]]
