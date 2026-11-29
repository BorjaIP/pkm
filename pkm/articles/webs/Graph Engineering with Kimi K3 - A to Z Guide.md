---
title: Graph Engineering with Kimi K3 - A to Z Guide
created: Sunday 29th November 2026 02:20
aliases:
  - Graph engineering
  - GraphRAG con Kimi K3
tags:
  - rag
  - knowledge-graph
  - retrieval
  - llm
  - agents
---
- https://x.com/kirillk_web3/status/2087619214915826155
- Type: article
- Source: Kirill (@kirillk_web3) · 12 August 2026

---

# TL;DR

Vector RAG finds text that *looks* like the question; it cannot find the chain of causes that connects five documents with no shared keywords. Graph engineering stores facts as `subject → relation → object` and answers by walking paths. The claim, backed by the GraphRAG line of research: **a smaller model over a good graph beats a bigger model over poor retrieval**, and Kimi K3 is the useful engine because a 1M context lets the whole subgraph through instead of truncating it.

# Summary

The failure mode the article opens with is concrete: ask *"why did sales drop in March?"* and similarity search returns fragments that mention sales and March, never the four-hop causal chain. Better embeddings do not fix it, because similarity finds documents that look alike, not facts that connect.

The architecture is eight layers, and the article is honest that two of them are the ones people skip: **extraction** (a model reads each source and emits entities and relations with an exact evidence quote and a confidence) and **resolution** (deciding that "Moonshot AI", "Moonshot" and "月之暗面" are one node). Skipping resolution is the most common failure: the graph fragments into duplicates and every query returns partial results. Then storage (Neo4j, Memgraph, Neptune or Postgres), retrieval (five methods together — vector, entity lookup, path, community, temporal filter), an agent layer that writes the queries, a **verification** layer that checks the answer is actually supported by the retrieved paths, and an update layer where contradictions are flagged and superseded facts are timestamped rather than deleted.

The loop closes: extracted facts go into the graph, the graph gives structured context for the next question, each pass improves both. The article calls this Mode 3 (synergized) and argues Modes 1 and 2 — graph feeding model, model feeding graph — are components of it, not alternatives.

Five prompts carry the pipeline: extraction, entity resolution, question → Cypher translation against the literal schema, grounded answer with per-claim citations, and graph maintenance (new / duplicate / contradiction / update / uncertain).

The reason it matters beyond RAG: most teams respond to bad answers by buying a bigger model. The paper cited (26 open models on KG engineering tasks) says the opposite, and that is cheaper to act on.

# Key takeaways

- **The evidence field is not optional.** Requiring an exact quote for every relation is what removes most extraction hallucination; no quote, no edge.
- **Resolution before insertion, never after.** Retrofitting entity resolution onto a polluted graph is much harder than doing it on the way in.
- **Pass the literal schema, not a description of it.** Queries that return everything or nothing are a schema problem, not a model problem.
- **`caused_by` is a claim, `mentioned_alongside` is not.** Make the model cite the relationship type it leans on, and forbid inferring causation from co-occurrence.
- **Timestamp everything.** Contradictions accumulate; a scheduled maintenance pass is the graph equivalent of linting.
- **Limit traversal depth.** Most questions need two or three hops; if tokens per query climb, retrieval is greedy, not the model too expensive.

# Tools and concepts

- **Kimi K3** (Moonshot AI) — 1M-token context, Kimi Delta Attention (reported up to 6.3× faster decoding in million-token contexts), Attention Residuals; OpenAI-SDK compatible API.
- **GraphRAG** (Microsoft) — local search (a node and its neighbourhood) versus global search (patterns across the graph); the two modes a vector store cannot do.
- **Neo4j / Cypher** — the recommended starting store; the article's day-one advice is to write five queries by hand before automating.
- **Kimi Code CLI**, **DSPy** — execution layer with MCP, and optional orchestration that treats the model as a component of a system.
- **This vault** — the same shape as a concept registry plus typed `relations:` in note frontmatter, but stored as flat files rather than a graph database.

# When to use

Reach for this when the questions that matter are multi-hop ("why", "what connects", "what changed") and the answer has to be citable. It is a poor fit for lookup, FAQ, or single-document summarisation, where vector search plus a good prompt is cheaper and enough. The article's own test is honest: one week of work, then measure accuracy, token cost and latency against the RAG you already have.

# Caveats

- The widely quoted "85% lower cost, 18% better accuracy" comes from specific research on specific document sets, and the baseline matters enormously — the article itself flags that "cheaper than pasting files" is a very different claim from "cheaper than your current RAG".
- Moonshot's own blog, quoted here, says K3 still trails Claude Fable 5 and GPT-5.6 Sol overall; the case for K3 is context economics, not benchmark leadership.
- The post is educational content from a creator with an affiliate hosting link; the architecture is well sourced, the numbers are not independently verified here.
- Every hop is a chance to be wrong confidently. The verification layer is what separates this from an expensive hallucination machine, and it is the layer most tutorials leave out.
