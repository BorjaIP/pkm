---
title: LLM Code Review
created: Wednesday 30th December 2026 15:00
aliases:
  - LLM pull request reviewer
  - AI code review
  - LLM PR review
tags:
  - llm
  - agents
  - prompt-engineering
part_of:
  - "[[Prompt Engineering]]"
---

How to design an LLM pull-request reviewer that is fast and accurate: review only what changed, do not redo the work of CI, send a small context, and make every finding carry evidence. No published source isolates the effect of each rule, so the ranking is a judgment to validate with the protocol below.

**How to read the evidence.** ✔ means the number was checked against the source page on 2026-12-30. Everything else was extracted by an automated reader and is **not independently checked**. *Vendor* means self-reported; *inference* means a conclusion drawn here.

# Rules, ranked

| # | Rule | Speed and cost | Quality |
|---|---|---|---|
| 1 | Do not build or run test suites by default; leave that to CI. Allow at most one targeted, time-limited command to confirm a blocking candidate | High | May lose some recall |
| 2 | Route by risk before starting: skip or go light on trivial diffs, go deep on large or security-sensitive ones | High | Neutral to positive |
| 3 | On a new push, review only the new commits plus the status of earlier findings. Full review on open, after a rebase and on request | High on multi-push pull requests | Fewer repeated comments |
| 4 | Pre-compute a small context pack, batch the reads, cap the turns | High | Positive if the pack stays small |
| 5 | One agent by default; specialists only in the deep tier | Medium to high | Neutral |
| 6 | Choose model and effort per tier by measurement | Medium to high | Depends on the data |
| 7 | Separate finding from filtering: report all candidates with confidence and severity, then one batched verifier rejects. With a single pass, state a concrete threshold | Small cost | High |
| 8 | Require evidence: `file:line`, the triggering input or state, the wrong result, why this change causes it. No evidence, no comment | Neutral | High |
| 9 | List what to ignore and fix the output format: no style, linter or pre-existing issues; strict JSON; short bodies; capped nits; an empty result is valid | Small | High |
| 10 | Gate every change on a paired replay, and drop finding categories that authors ignore | None directly | Compounds |

If only a few are done first: 1, 3 and 4 for speed, with 8 as the quality guard (inference).

# Decision table

| Situation | Do | Avoid |
|---|---|---|
| Docs, lockfiles, generated code only | Skip | Running an agent |
| Trivial diff (about 10 lines or fewer) | One light pass, no execution | Fan-out |
| Ordinary diff | One finder, small context pack, a few targeted reads | Full test suites |
| Large diff | Split by file group, deep tier | One pass over everything |
| Security-sensitive paths or migrations | Always the deep tier | Size-based routing alone |
| New push on a reviewed pull request | New commits, callers of changed symbols, open findings | Repeating the full review |
| Candidate findings exist | One verifier call with all of them | One call per finding, or a model self-score |
| No candidates | Return an empty result | A verifier pass |
| Tests are not run by CI | Add them to CI first, then remove them from the review | Silently losing that coverage |

# Prompt design

- **Scope.** Only defects introduced by the change, discrete and actionable, that the author would fix if told. The [Codex review rubric](https://github.com/openai/codex/blob/main/codex-rs/prompts/templates/review/rubric.md) also asks to identify the code that is provably affected; [Anthropic's review plugin](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-review/commands/code-review.md) excludes pre-existing, linter-catchable and nitpick issues. Neither publishes an ablation.
- **Severity** by consequence, not adjectives (broken behaviour, data leak, blocked rollback), with a cap on nits ([Anthropic](https://code.claude.com/docs/en/code-review-customize)).
- **No self-score filter.** Greptile found the model's own severity ratings nearly random ([vendor](https://www.greptile.com/blog/make-llms-shut-up)). The same post says few-shot examples made its reviewer worse, so test examples before keeping them.
- **Coverage, then filtering.** "Be conservative" can lower recall because the model finds a bug and withholds it ([Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-4-8)); [Cursor](https://cursor.com/blog/building-bugbot) reports the same. A precision-first prompt only fits with these if no later filter exists.

# Evidence

## Time and cost

- **Cloudflare**, risk-tiered multi-agent, 131,246 runs ✔ ([source](https://blog.cloudflare.com/ai-code-review/), vendor telemetry): median 3m39s, P90 6m27s, P99 10m21s ✔; median $0.98, mean $1.19 ✔; about 1.2 findings per review ✔; 2.7 reviews per merge request ✔; cache hit rate 85.7% ✔.
- Its tiers ✔: trivial (10 lines or fewer, 2 agents) $0.20; lite (100 lines or fewer, 4 agents) $0.67; full (7 or more agents) $1.68. Task timeout 5 minutes (10 for code quality), run cap 25. Sharing one context file avoids multiplying token cost by about 7 across seven reviewers ✔.
- **Turns cost more than reads.** In 819.3M turns of GitHub Copilot's coding agent ✔ ([source](https://arxiv.org/html/2608.00101)): median model call 5.4 s, median tool call 0.168 s ✔; tool mean 13.9 s, P90 5 s, P99 98.5 s ✔. A few slow commands make the tail.
- **Caching.** Same traces ✔: median 61K prompt tokens, 49.5K cached, 179 output; hit rate about 43% on the first call, 93 to 98% from the third, about 6% after switching model.
- **More turns are not better reviews.** One study saw 90.8% accuracy at 17 steps or fewer and 69.4% above 28 ([SWE-Review](https://arxiv.org/html/2607.06065)), confounded by difficulty.

## Running code

- [Anthropic's managed reviewer](https://code.claude.com/docs/en/code-review) reads code without building or running it.
- Against: [OpenAI](https://openai.com/safety-alignment/scaling-code-verification/) says repository access plus execution caught more with fewer false alarms than diff-only review (vendor, factors not separated), and in SWE-Review running a reproducer predicted accuracy across models (a patch accept or reject task, not open review).

## Context

- The evidence conflicts. [SWE-PRBench](https://arxiv.org/html/2603.26130) found diff plus summary beat richer pushed context; SWE-Review found added context generally helps and agentic retrieval beats both.
- Inference: context the model asks for helps; context pushed in bulk dilutes attention. Pre-compute per-file patches without lockfiles or generated files (keep migrations), title and description, the rules for the touched paths, CI status, callers of changed public symbols and earlier findings.
- **Diff size matters.** For Haiku 4.5 the [source](https://arxiv.org/html/2606.15689v1) abstract gives F1 0.657 under 10 lines and 0.043 above 150 ✔, but its own section 4.5 gives 0.657 to 0.800 under 50 lines and 0.043 to 0.070 above 50 ✔. The direction holds; the thresholds do not agree.
- False positives mostly come from missing context: 48% of 100 sampled ones in [SWR-Bench](https://arxiv.org/html/2509.01494v2).

## Models, verifiers, fan-out

- **Bigger is not automatically better** ✔ (150 samples, no significance test, [source](https://arxiv.org/html/2606.15689v1)):

| Model | F1 | Precision | Recall | Cost per review |
|---|---|---|---|---|
| Haiku 4.5 | 0.365 | 0.486 | 0.293 | $0.003 |
| Sonnet 4.6 | 0.343 | 0.558 | 0.248 | $0.010 |

- **Union without a filter hurts** ✔: merging Haiku's findings with another model gave F1 0.304 to 0.333 against 0.365 alone.
- **A trained filter trades recall for precision** ✔ ([BitsAI-CR](https://arxiv.org/html/2501.15134), fine-tuned models): precision 57.03% to 65.59%, recall 45.50% to 39.77%. Its conclusion-first variant beat reasoning-first on precision (77.09% against 65.80%) and time (1.7 s against 31.0 s) but not recall (69.00% against 81.80%). The paper reports other figures elsewhere (54.50% to 67.12%, peak 75%) without reconciling them.
- **Aggregating drafts** raised F1 by up to 43.67% on a weak base model, flattening after five (SWR-Bench).
- **Fan-out.** Cursor replaced eight parallel passes and majority voting with one agentic design ([vendor](https://cursor.com/blog/building-bugbot)). Parallel agents are not inherently slow, but tokens grow with their number.

# Evaluation protocol

**Dataset:** past pull requests that introduced a bug later fixed or reverted, frozen at the reviewed commit; a similar number of healthy ones, matched on size and language; some with several pushes for incremental mode. Hold out a third.

| Metric type | Measure |
|---|---|
| Recall | Known defects caught, by severity |
| Precision | Valid findings over all findings, human-labelled sample |
| Noise | Comments per clean pull request |
| Speed | p50 and p90 wall-clock, turns, slowest command |
| Cost | Per pull request and per valid finding, cache hit rate |
| Online | Share of commented lines fixed before merge |

1. Run the current version twice to measure run-to-run variation.
2. Change one thing. Run both versions on the same pull requests, 3 times each, same model version, interleaved.
3. Compare per-pull-request differences: average repeats first, and cluster by pull request ([method](https://arxiv.org/html/2411.00640)).
4. Fix the ship rule in advance, for example p50 down 30% or more, recall down no more than 5 points, noise not up.
5. Shadow mode, then A/B by repository.

| Goal (95% confidence, 80% power, approximate) | Needed |
|---|---|
| Smoke test; at 50% recall the interval is about ±22 points | 20 defect pull requests |
| Detect a 20-point paired change in recall | about 56 defects |
| Detect a 10-point paired change | about 155 to 235 defects |
| Detect precision moving from 60% to 70% | about 355 labelled findings per arm |
| p50 latency | 50 runs |
| p90 latency | 100 to 200 runs |

With fewer than about 150 defects, judge speed and cost statistically and treat quality as a check for obvious regressions.

**Borrowed from a coding benchmark** ([[Uber SWE Benchmark - Scoring Coding Agents on Our Own Merged Pull Requests]], vendor): check each task before using it (the test must fail without the fix), freeze the commit and hide the later history, let only machine checks fail a result while a judge grades it, and treat overlapping intervals as a tie. It scores code generation, so its model ranking does not transfer to review.

# Caveats

- Quality numbers do not transfer between studies: the best F1 on SWR-Bench is about 20%, while [Anthropic](https://claude.com/blog/code-review) reports under 1% of findings marked incorrect.
- Synthetic bugs mislead ✔: Haiku 4.5 scored F1 0.847 on synthetic bugs and 0.066 on real pull requests.
- No controlled latency ablation of a reviewer was found (tests on against off). Rules 1 and 4 rest on trace data and inference.

# Related

- [[Prompt Engineering]]
- [[LLM Cost Optimization]]
- [[AI Agents]]
- [[Claude]]
