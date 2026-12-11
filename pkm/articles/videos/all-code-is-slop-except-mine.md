---
title: All Code Is Slop (Except Mine) · Lauren Tan
created: Tuesday 8th December 2026 23:37
aliases:
  - Lauren Tan AI Engineer talk
  - Slop into gold
tags:
  - video
  - agents
  - verification
  - software-engineering
---
- Type: talk
- Source: https://www.youtube.com/watch?v=O_zcc6Xl12g
- Speaker: Lauren Tan (poteto), Grok Bot at SpaceX AI
- Found via: https://x.com/poteto/status/2130046873268334977
- Duration: 17:16

---

# TL;DR

You do not fix agent slop with better prompts. You fix it by pushing the correction into
something deterministic: a type, a lint rule, a banned API, a test, a model of the system, so
the same mistake cannot come back and nobody has to review for it again. Lauren Tan shipped
3,000 pull requests in a month on that principle; her team shipped 11,000 with a revert rate
holding at about 0.5 %.

# Summary

The talk is an argument against the phrase *software factory* and for a narrower idea: trust is
something you build into the agent's environment, not something you ask for in the prompt. Her
model is an inverted pyramid. At the base sit the two deterministic layers, the shape of the
code and the static analysis that guards it, then verification (runtime and formal) and only at
the thin top does prose live: rules, skills, `AGENTS.md`.

The middle of the talk is the proof that this pays: concrete bans (no `useEffect` in product
code, no imports across the Electron main/renderer boundary, almost no comments), lint rules whose
error messages tell the agent to fix the root cause, a feature map that gives agents the user's
vocabulary, custom CLIs they can reuse instead of re-deriving commands every time and formal
tools (TLA+, Lean) on the parts where a bug is expensive. The payoff is measured: velocity up,
releases daily, performance better than launch and code review shrinking to looking at
verification artifacts instead of reading diffs.

# Chapters

**0:00 · The hook.** A room full of engineers admits other people's code looks like slop. Her
counter-claim: slop can be turned into gold and she did it at scale, 3,000 pull requests to
production in one month.

**1:23 · Trust, not a factory.** The job of a software engineer becomes keeping quality while
multiplying throughput. Not blind trust in the agent: investment in its environment. It took her
six months, "and it will take you much less time than I did".

**2:03 · The inverted pyramid.** Two deterministic layers first (codebase design, then lint, types,
compilers, tests), verification layered on top and the smallest possible amount of prose
(rules, skills, `AGENTS.md`) for what only judgment can decide.

**2:59 · The codebase is the biggest input.** Agents copy what they see. Anti-patterns, dead APIs
and workarounds are read as the established pattern and spread like weeds. In 2024 she reviewed
three pull requests a day from colleagues; now it is around 300. The job starts to look like
gardening: your constraints are the concrete the new code grows around.

**3:12 · Every correction should become a check.** When you correct an agent, the default move is
another paragraph in `AGENTS.md`; the durable move is a deterministic check that makes the
correction reproducible and reviewable once.

**4:58 · Dune and banning `useEffect`.** Their Electron client framework is "Next.js for Electron
apps" and its real value is the encoded lessons: anything that needs nuance to use well produces
slop, so `useEffect` is banned in product code and only allowed inside Dune's own APIs. The class
of bug is eliminated, not reviewed.

**6:10 · Context through directory structure.** Two top-level folders (`electron-renderer`,
`electron-main`) and imports between them are banned by the dependency graph analyzer and lint
rules. A rendering bug that used to be a review comment is now a build error.

**6:56 · Agents weaponise Markdown.** Comments, docs and rules become the place where an agent
writes its justification for not doing the right thing, or over-rotates on a small correction and
treats it as an unbreakable law. In Cursor, agents loved `setTimeout`, `requestAnimationFrame`,
`requestIdleCallback` as quick fixes for a clash between VS Code's imperative style and React's
declarative one; hundreds of timers caused GC jank and the comments explaining each fix made it
worse. Grok Bot now bans 99 % of comments: they go stale, nobody reads them and they are not
enforceable.

**8:55 · Error messages as steering.** The lint rules carry messages that name the root cause and
tell the agent to fix it rather than patch around it. Enough of these and the review queue drains:
"at some point you'll realize there's nothing left to review" and agents merge most of their own
pull requests.

**9:40 · Review becomes artifact review.** What is left to look at is verification: videos,
screenshots, diagrams, formal proofs. Runtime verification means the agent runs the app itself
through the Chrome DevTools protocol, guided by a *feature map*, a sitemap of the product in the
user's words and by custom CLIs it can reuse, which cuts tokens and is testable.

**10:50 · Formal methods, honestly scoped.** TLA+ model checks major user flows (notifications
across devices and platforms); Lean proves properties of their own virtualization library (no
flicker, no jitter). It found real bugs, it is not a silver bullet and it is treated as one more
layer. Property-based UI testing with Bombadil has already caught UI bugs.

**11:51 · Why now.** Six months ago Cindy could not trust her agents because subtle bugs kept
merging; today 70 % of her token spend goes to verification. None of these techniques is new.
They were just too expensive to write and maintain before. Agents cut that cost, so we are in "a
golden age of software testing and verification".

**13:21 · The payoff.** 11,000 pull requests to production in a month, a stable release about once
a day, 227 people contributing at least one pull request in October, revert rate steady near 0.5 % and
startup, typing, new-chat and chat-switching all faster than at launch, still on Electron.

**15:11 · What to do on Monday.** Fix the codebase before automating the loop: add the lint rule
that stops new occurrences, then clean the old ones. Strengthen verification. If the inner loop
produces slop, automating it produces more slop and burns more tokens.

**16:07 · The outer loop.** Grok Bot runs routines that spin up cloud agents; when a release is
cut, it fuzzes the whole app as a real user, opens a fix for each bug and auto-merges. That is only
safe because the foundations make an ordinary pull request good by default.

# Key takeaways

1. **Correct once, enforce forever.** Each correction is worth more as a lint rule, a type or a
   deleted API than as a sentence in a rules file.
2. **Your codebase is the prompt.** Whatever pattern exists will be copied, including the bad ones.
3. **Ban what needs nuance.** `useEffect` and imperative timers are not "risky", they are removed
   from the vocabulary of product code.
4. **Comments are not enforcement.** They go stale and they give the agent a place to argue.
5. **Review artifacts, not diffs.** Video, screenshots, state charts and formal proofs scale;
   reading 300 diffs a day does not.
6. **Formal methods are one more layer**, useful where a bug costs more than the proof.
7. **Automating a sloppy loop multiplies the slop.** Foundations first, factory second.

# Quotes

- "Anything that requires nuance to use well often leads to slop."
- "Every time we correct our agents, it turns into one of these deterministic checks."
- "At some point you'll realize there's nothing left to review."
- "If your inner coding loop produces slop, then automating that loop just produces more slop."
- "We are entering a golden age of software testing and verification."

# Caveats

- The talk is a case study from one team with an unusually strict codebase; the 11,000 PRs number
  comes from an organisation where most product code is no longer deeply reviewed by humans, which
  is exactly the claim being argued, not independent evidence of quality.
- Auto-generated captions garble names ("Potato" for Poteto, "Grokbot"/"Graph Bot" for Grok Bot);
  they are corrected here from the talk's own card and context.
- The virtualisation library, `Dune`, `Bombadil`, the state-chart skill are internal or
  third-party tools mentioned in passing; treat the details as reported, not verified.

# Where this connects to my own setup

Cindy Sridharan's map of testing, drawn long before agents, is a map of what can be delegated.
Everything in the left column is a promise the code makes about itself before anyone runs it. The
three columns to the right are what tells you the promise was wrong.

![Testing in production, Cindy Sridharan (@copyconstruct)](../assets/testing-in-production-cindy-sridharan.png)

The argument I keep coming back to: tests are not there to prove the agent's work, they are there
so the work can be delegated at all. A suite that finishes in one CI run, a lint whose message
names the root cause, a fixture built from scratch on every run: that is the difference between
"read this diff" and "look at the artifact and merge". Lauren Tan's 3,000 PRs a month are not a
model choice, they are the shape of a codebase that can absorb them.

## One suite, two implementations

The clearest test of the thesis arrived by accident. I spent this month rewriting a small runtime for
agent tasks, 20 shell scripts and a Python CLI, as a single Rust binary with 28 commands. Nothing
about the rewrite was clever. The only reason it could happen without a behaviour inventory was that
the suite already existed (144 assertions over 80 files) and a thin shim directory let the same
assertions run against either implementation. The port was finished the day the gate went green in
Rust mode, 144 ok and zero failures, with the same suites that used to judge the shell code.

Two things I would not skip the next time. The negative control: running the suite against an
implementation that cannot work, `/bin/false`, has to go red. A suite that has never been seen to
fail is decoration. And the assertion has to know where a number lands, not only that it exists. One
agent reported the budget accounting as done while writing the spend to the wrong file and the suite
was right to stay red.

That is the review comment problem in one line. The rewrite did not need anyone to remember what the
shell did, because the shell could not disagree with the suite without the suite saying so.

## Where my own setup stands, honestly

| Column | What exists | What is missing |
|---|---|---|
| Pre-production | 144 assertions through one suite, a lint that runs in CI on a fixture vault, a review contract behind a required check, a nightly that builds a vault end to end | property-based tests, mutation testing and a CI job that builds the binary: `tests.yml` still runs the shell path on a clean runner |
| Deploy | nothing | no staging vault, no config tests |
| Release | a nightly prerelease and a versioned release | no canary, no feature flags; the prerelease is the whole rollout |
| Post release | nothing useful | nothing answers whether a closed task actually landed |

The loop itself stopped being prose this week. Closing an agent task now goes through one command
that refuses when there is no trace, no lesson, or a verdict that no longer matches the head.
Reviewing refuses a task whose receipt says nothing, or whose pass was valid at another commit. The
verdict lives on the run line, 42 passed and 12 failed across 206 runs in the real vault and a new
commit invalidates it by construction.

What is still prose is the part that matters most. The acceptance command lives in a Markdown file
and runs through `bash -c`, so whoever can write that file can run anything. The baseline proves the
command was red before the work, which is a real check and it does not answer the question of who is
allowed to write it. That one belongs in the protocol, not in a patch and it is the next thing I
write down instead of fixing silently.

# Related

- [[Testing]], the layer this talk argues is now cheap enough to over-invest in.
- [[Software Architecture]], "the right thing is the easy thing" is an architecture property.
- [[Architecture Patterns]], the inverted pyramid is a way of choosing where constraints live.
- [[Agent Skills]], prose is the thinnest layer and it needs evals to justify itself.
- [[AI Agents]], environment design as the actual lever on agent quality.
