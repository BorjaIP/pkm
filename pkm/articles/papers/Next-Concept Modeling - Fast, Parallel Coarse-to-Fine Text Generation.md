---
title: Next-Concept Modeling - Fast, Parallel Coarse-to-Fine Text Generation
created: Saturday 28th November 2026 21:55
aliases:
  - NCM
  - Next-Concept Modeling
tags:
  - llm
  - transformer
  - tokenization
---
- https://arxiv.org/html/2610.14162v1
- Source: arxiv

---

# TL;DR

NCM replaces token-by-token (and step-by-step diffusion) generation with a **two-stage hierarchy**: a multiscale residual VQ-VAE encodes text into coarse-to-fine discrete levels, and a transformer then generates one whole level at a time in parallel, which beats diffusion LMs on perplexity per unit of compute.

# Summary

Diffusion language models buy parallelism by denoising many tokens at once, but they degrade with fewer sampling steps, touch the full sequence every step, and need many passes to reach quality. **Next-Concept Modeling** changes the unit of prediction from token to *concept level*: a **multiscale residual VQ-VAE** compresses text into a stack of discrete codes, short and coarse at the top, long and detailed at the bottom, and a transformer predicts all codes of one level in a single pass, then moves to the next level conditioned on the previous ones. Because early levels are short, the number of function evaluations drops sharply while global structure is decided first. At matched parameter scale it beats the strongest DLM baseline on LM1B in generative perplexity while running faster; it is competitive on OpenWebText, matches the best DLM's ROUGE-L on XSum, and wins across all Sudoku difficulty levels with fewer NFE than either autoregressive or diffusion baselines.

# Key contributions

1. **Introduces Next-Concept Modeling**, a coarse-to-fine generation scheme where the atomic unit is a *concept* (a level of discrete codes), not a token.
2. **Trains a multiscale residual VQ-VAE** that reconstructs text exactly while exposing a hierarchy of levels from short/global to long/local.
3. **Generates level-by-level in parallel**, keeping the early, cheap levels short so total NFE falls well below diffusion sampling.
4. **Demonstrates the quality-per-compute win** on unconditional generation (LM1B, OpenWebText), conditional tasks (XSum, WMT14) and a reasoning task (Sudoku), where it beats AR and diffusion baselines at every difficulty.
5. **Shows the hierarchy is what carries global structure**: qualitative probes indicate coarse levels fix the outline and finer levels add detail, and perplexity improves as levels are added.

# When to cite

1. When arguing that the token is not the right unit for parallel text generation.
2. When comparing sampling cost (NFE, wall clock) of diffusion LMs against hierarchical alternatives.
3. When building a tokenizer whose latent space must support coarse-to-fine decoding.
4. When looking for reasoning benchmarks (Sudoku) that separate AR from non-AR generation.

# Caveats

- Preprint; results are at "matched parameter scales" on LM1B/OWT-scale models, not frontier sizes.
- The HTML render drops the numeric tables (percentages, exact perplexities are rendered as math), so specific figures here are qualitative; read the PDF for the numbers.
- Exact token reconstruction is not perfect (a small fraction of tokens are mis-reconstructed), so the hierarchy adds a reconstruction ceiling the AR baseline does not have.

---
Related: [[LLM]] [[Transformers]] [[Generative AI]] [[NLP]] [[Deep Learning]]
