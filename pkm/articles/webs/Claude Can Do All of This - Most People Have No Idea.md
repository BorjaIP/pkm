---
title: Claude Can Do All of This - Most People Have No Idea
created: Sunday 29th November 2026 02:35
aliases:
  - Claude hidden features
  - Claude feature guide
tags:
  - co-anthropic
  - prompt-engineering
  - workflow
  - tool-use
  - agents
---
- https://x.com/anatolikopadze/article/2057813254617858078
- Type: article
- Source: Anatoli Kopadze (@AnatoliKopadze) · 22 May 2026

---

# TL;DR

A feature tour of the Claude product line with a usable prompt attached to each item: Projects, Artifacts, Extended Thinking, Memory, Claude in Chrome, Cowork, Scheduled Tasks, Skills, CLAUDE.md, Claude Code, Claude Design and prompt caching. The interesting part is not the list — it is that most of it exists to stop re-explaining yourself every session, which is the same problem a personal agent solves with files instead of toggles.

# Summary

The guide is organised the way a power user would explain it to a colleague: what the feature is, where the switch lives, and a prompt that demonstrates it.

- **Projects** hold documents and standing instructions across chats. The example instructions are a good template: assume the reader knows the basics, name the three things to do with any input, fix the tone, and ban the phrases that make output sound generated.
- **Artifacts** build working things inside the conversation (calculators, dashboards, small apps) rather than code to copy elsewhere.
- **Extended Thinking / Adaptive Thinking** makes the model reason visibly before answering; the article's prompt is a decision frame (second- and third-order consequences, what you are overweighting emotionally, downside protection).
- **Memory** builds a profile over time so a new chat already knows who you are — off by default.
- **Role prompts** are the largest block: CBT therapist that asks instead of advising, brutally honest mentor, personal trainer, rehearsal partner for a hard conversation, and a devil's advocate that builds the strongest case against a decision you have already made.
- **Product features**: Claude in Chrome (reads and acts on the active tab), Cowork (desktop app with real file access), Scheduled Tasks (recurring runs saved to a folder), Skills (installable instruction sets), CLAUDE.md (rules read at the start of every session), Claude Code (terminal agent that edits, runs tests and iterates), Claude Design (visual work exported to PPTX/Canva/PDF/HTML).
- **Prompt caching** for API builders: mark the repeated block with `cache_control: {"type": "ephemeral"}`, cache lasts 5 minutes and resets on each use, up to 90% cheaper on cached tokens.

The closing advice is the honest part: pick one feature and set it up today. Knowing what exists is half of it.

# Key takeaways

- **The real theme is persistence.** Projects, Memory, CLAUDE.md, Scheduled Tasks and Skills are five different answers to "stop repeating yourself", which is exactly what a `CLAUDE.md`/`AGENTS.md` plus a skill library does in this vault.
- **Standing instructions beat clever prompts.** The project-instructions example works because it fixes assumptions, format, tone and banned phrases once, instead of per conversation.
- **The role prompts are reusable as-is.** The devil's advocate and the hard mentor are the two that change behaviour most, because both forbid the balancing sentence that makes AI feedback useless.
- **Cache the repeated block, not the question.** The caching example is the cheapest structural win in the whole article and it is one JSON field.

# Tools and concepts

- [[Claude]] — the product surface this article maps; see the note for the API and CLI side.
- [[Prompt Engineering]] — the role and decision prompts are craft examples, not features.
- **CLAUDE.md** — the same contract as this vault's `AGENTS.md`: written once, read every session.
- **Prompt caching** — server-side reuse of a repeated prefix; the API counterpart of keeping a stable system prompt.
- **Cowork / Scheduled Tasks** — the desktop-file and recurring-run counterparts of what [[Hermes]] does with a vault and cron jobs.

# When to use

Use it as a checklist, not a tutorial. The prompt blocks are worth stealing directly for recurring work — especially the mentor and devil's-advocate frames, which are the ones that stop the model from agreeing with a bad plan. Skip the product tour if you already work from a terminal: Claude Code, CLAUDE.md and prompt caching are the three items that matter there, and the rest are the web/desktop equivalents of the same ideas.

# Caveats

- It is a listicle with a commercial rhythm ("save this article"), and several claims are uncited: no numbers for the 90% caching saving beyond Anthropic's own documentation, no benchmarks for the thinking modes.
- Some names will drift: "Adaptive Thinking" and "Extended Thinking" are used interchangeably here, and product names like Cowork change faster than notes do — check the date before trusting a menu path.
- The prompts are written for a newsletter writer and a gym-goer; the structure transfers, the specifics do not.
- Nothing here is verified against Anthropic's docs in this note; treat the menu paths as of May 2026.
