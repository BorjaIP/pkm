---
title:  MeMo - Memory as a Model
created: Sunday 29th November 2026 03:08
aliases:
tags:
  - llm
  - rag
  - agents
---
- https://arxiv.org/pdf/2605.15156
- Source: arxiv

---

# TL;DR

Encodes new knowledge into a **dedicated memory model** while the base LLM stays frozen, so refreshing a corpus costs a training job on the memory module instead of a fine-tune or a retrieval index.

# Summary

Models frozen after pretraining cannot absorb timely domain knowledge, while fine-tuning risks **catastrophic forgetting** and retrieval pipelines depend on chunk quality, top-k and embeddings that blur **cross-document relationships**. MeMo adds a modular memory model trained on the new corpus and leaves the LLM's parameters untouched, so the base model needs neither weights nor logits and works equally with open and closed APIs. Retrieval cost at inference becomes independent of **corpus size** instead of a search that grows with it. Reported benchmarks are **BrowseComp-Plus**, **NarrativeQA** and **MuSiQue**, chosen because long documents and multi-hop questions are where naive retrieval fails first.

# Key contributions

1. Proposes **memory as a model**: a separately trained component holds the new knowledge while the LLM stays frozen.
2. Avoids **catastrophic forgetting** structurally, since the base weights are never updated.
3. Removes the need for weight and logit access, which makes the method **plug-and-play with closed-source LLMs**.
4. Makes **inference retrieval cost independent of corpus size**, unlike index search that scales with the collection.
5. Demonstrates **robustness to retrieval noise** and better use of cross-document relationships against existing methods on three benchmarks.

# When to cite

1. When arguing that top-k and embedding quality are the weak link of RAG on multi-hop questions.
2. When explaining why a frozen model plus an external memory module can beat fine-tuning for fresh domain knowledge.
3. When a system must stay on a closed LLM whose weights are inaccessible but whose knowledge still has to be refreshed.
4. When comparing architectures for agent memory: retrieval index, knowledge graph or trained memory module.

---

[[LLM]]
[[RAG]]
[[AI Agents]]
[[Graph Engineering with Kimi K3 - A to Z Guide]]
