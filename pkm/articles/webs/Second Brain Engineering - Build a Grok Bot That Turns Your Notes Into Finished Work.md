---
title: Second Brain Engineering - Build a Grok Bot That Turns Your Notes Into Finished Work
created: Tuesday 8th December 2026 18:40
aliases:
  - Second Brain Engineering
  - Grok Bot second brain
tags:
  - agents
  - llm
  - prompt-engineering
  - automation
  - memory
---
- https://x.com/tsukiema_/status/2112947495059743047
- Type: tutorial
- Source: @tsukiema_ · 2026 (guide built on Grok Bot and xAI's documentation)

---

# TL;DR

Most "second brain" builds die because they live on a laptop that closes; this guide moves the brain into a Grok Bot on an always-on cloud computer and makes it work instead of answer — intake, traceable summaries and drafts left for approval in `out/`.

# Summary

The premise: Karpathy's knowledge base that an AI writes for you is popular, but the popular builds depend on a local app being open, so nothing runs while the machine sleeps. Grok Bot gives each bot **its own cloud computer**, and the guide gives it a **job and a folder**: `/workspace/brain` with `raw/` for originals, `people/`, `projects/`, `out/` for drafts, plus `me.md`, `voice.md`, `attention.md`, `rules.md`, `INDEX.md` and `log.md`. Every consequential claim carries a **source link and a last-checked date**; visits, drafts and commitments stay separated by kind. The workflow is built in one order — do the task by hand, fix it until you would send it, save the method as a **skill**, and only then put it on a schedule. Corrections become scoped rules in `rules.md` rather than prompt tweaks that evaporate.

# Key takeaways

1. **Give the bot a job and a folder, not a chat**: the bot description holds the standing rules — read `INDEX.md` and `rules.md` first, keep originals in `raw/`, drafts in `out/`, ask before sending, publishing or paying.
2. **Separate files by kind, one job each**: confirmed background in `me.md`, writing rules in `voice.md` with a real quoted line per rule, current priorities in `attention.md`, approved corrections in `rules.md`. Mixing them is what makes a brain answer with yesterday's assumption.
3. **Make every claim traceable and dated**: source plus `Status checked` with time zone; when two sources disagree, keep both and flag the conflict; an inaccessible source is written as a visible gap, never filled in.
4. **Draft in your voice and leave the decision outside**: request in one sentence, commitments with a source each, what is missing, then the draft — anything that needs a decision stays a marked question above the text, unsent.
5. **Run intake on five messages before automating it**: stable filename, duplicate check by message ID, processed IDs recorded only after the save succeeded, second run must create zero copies. A quiet schedule should mean "checked and found nothing", not "failed silently".
6. **Corrections get a home and an audit**: turn a recurring mistake into a scoped rule with an example, propose the change before saving, and review weekly for stale summaries, conflicting commitments and repeated corrections.

# The brain, file by file

| Path | Job |
|---|---|
| `raw/` | Original messages, notes and exports, untouched |
| `people/` | Working context per collaborator |
| `projects/` | Project summaries and decisions |
| `out/` | Drafts, plans and briefs awaiting review |
| `me.md` | Confirmed background, goals, commitments |
| `voice.md` | Up to 10 writing rules, each with a line you wrote |
| `attention.md` | Current priorities and next actions |
| `rules.md` | Approved workflow corrections, scoped |
| `INDEX.md` / `log.md` | File map and dated record of changes |

# When to use

1. Designing a personal knowledge base that keeps working when your laptop is closed.
2. Converting an existing notes vault into something that produces drafts rather than pages.
3. Writing the standing instructions for any assistant that owns a folder — the file layout and the traceability rules are tool-agnostic.
4. Setting up recurring intake (mail, saved links) with an audit trail and a duplicate check.
5. Deciding when to automate: after one reviewed manual cycle, saved as a skill, never before.

# Caveats

A guide to a vendor product: every prompt is written for Grok Bot's cloud computer, its connectors and its skills, and links point to xAI documentation. No measurements are given for any claim — not quality, not reliability, not cost. The traction figures (Karpathy's 21.9 million views, a build with 85,000 bookmarks) are stated without a link and I could not verify them. The "check four things" step of the draft review is announced in prose but the four items live in an image, so they are missing here rather than paraphrased. The layout maps almost one to one onto a Markdown vault, which is why it reads familiar: the transferable part is the discipline — source, check date, conflict kept, decision left to the human.

---

Related: [[Grok Bot - The Ultimate Guide (From Your First Bot to a Team That Works While You Sleep)]] · [[Grok Bot Agents - How to Automate Your Life in 10 Steps (Full Tutorial)]] · [[How to Build an Agent Team in Grok Bot with Opus 5.5 and GitHub (Lauren Tan's Method)]] · [[GBrain Review - An Honest Assessment of Garry Tan's Brain]] · [[AI Agents]] · [[Knowledge Graph]] · [[Prompt Engineering]] · [[Obsidian]]
