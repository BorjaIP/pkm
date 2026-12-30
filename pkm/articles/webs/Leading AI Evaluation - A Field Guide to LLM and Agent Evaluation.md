---
title: Leading AI Evaluation - A Field Guide to LLM and Agent Evaluation
created: Wednesday 30th December 2026 14:38
aliases:
  - Leading AI Evaluation
tags:
  - evaluation
  - llm
  - agents
---
- https://xjli1972.github.io/leading-ai-evaluation/
- Type: reference
- Source: xjli1972 (GitHub Pages) · no publication date on the page; it cites sources up to October 2026

---

# TL;DR
Read real failures first, turn each recurring one into a yes/no check, prove every automated judge against human labels, and treat each score as an estimate with an error bar that exists to support a decision.

# Summary
A long single-page guide to evaluating [[LLM]] products and [[AI Agents]]. It starts with **error analysis** of about 100 traces, groups failures by the fix they need, and builds evaluators only for failures that a clearer prompt does not solve. LLM judges are binary and are checked with **TPR and TNR** on held-out human labels. Scores carry standard errors, comparisons are **paired**, and releases pass a **non-inferiority gate** with a margin fixed beforehand. The last chapters cover agent suites, CI, production monitoring, a judge service and the operating model for an evaluation team.

# Key takeaways
- Fix specification gaps in the prompt first; build an evaluator only for failures that remain.
- Use kappa for agreement between people, and TPR/TNR for a judge against people. Plain accuracy hides a judge that passes everything.
- 80 correct out of 100 means roughly ±8 points. Detecting a 5-point change takes about 300 paired cases when 10% of cases differ.
- Grade the outcome of an agent, not its path, and let any forbidden action veto the result.
- "Not enough evidence" (hold) and "could not measure" (blocked) are separate verdicts from pass and fail.
- Keep a sealed test set: picking the best of many variants on the same cases inflates the score.

# Tools and concepts
| Item | Role in the page |
|---|---|
| Open and axial coding | Turn free notes on traces into a failure taxonomy |
| Rogan-Gladen correction | Estimate the true pass rate from a judge with known TPR and TNR |
| Clustered standard errors | Correct intervals when cases share a source |
| McNemar and sign tests | Compare two versions on the same cases |
| Judge card | Record a judge's version, evidence and allowed uses |
| A/A runs and injected regressions | Test the evaluation platform itself |

# When to use
- Starting evaluations for an LLM feature that has none.
- Deciding whether an LLM judge can be trusted, and for which decision.
- Sizing a regression suite or a release gate.

# Caveats
- It is mostly a synthesis of other authors, and many figures are marked as illustrative. No end-to-end test of the whole method is presented.
- The small golden sets it recommends for CI (20 to 200 cases) cannot support the 2-point margin its release chapter sizes at about 2,000 paired cases.
- Correcting a judge's score assumes its error rates are the same in calibration, in production and in both versions compared. When they are not, [the sign of the difference can flip](https://arxiv.org/abs/2605.06939).

---
[[Evaluating Large Language Model (LLM) systems - Metrics, challenges, and best practices]] [[How Uber Evals 1 Million Agent Skill Invocations a Month]] [[Evaluating RAG pipelines with Ragas + LangSmith]] [[SWE-CI Evaluating Agent Capabilities in Maintaining Codebases via Continuous Integration]] [[Observability]]
