---
title: Claude Token Usage - How to Get 3x More From Every Limit (15 Fixes From Anthropic Engineers)
created: Monday 7th December 2026 18:05
aliases:
  - claude token usage
  - 15 fixes token limit
  - limit equation
tags:
  - llm
  - prompt-engineering
  - cost
---
- https://x.com/0xShoopy/article/2120510217741861073
- Type: article
- Source: X · @0xShoopy

---

# TL;DR

Your weekly limit is spent mostly on re-reading, not on work, and it follows one equation: **price of the model × tokens per turn × number of turns**. Fifteen habits pulled from Anthropic engineers, Claude Code's authors, Karpathy and Lauren Tan cut each of those three factors.

# Key takeaways

1. **Route by task, not by taste.** Haiku reads and summarises, Sonnet is the everyday default, Opus takes multi-file changes and long runs, Fable gets the hard 10% and migrations. Using the top model for a rename is taking a taxi to the fridge.
2. **Low effort on a strong model beats high effort on a weak one.** Anthropic's own support benchmark went from 74.4% accuracy at 4.6¢ per ticket on a top model at high effort to 98.9% at 1¢ on a mid model at low effort with a better prompt.
3. **The cache only covers a byte-identical prefix.** No dates or status lines near the top of `CLAUDE.md`, never switch models mid-session, and finish the step before walking away.
4. **Give a finish line, not a list of steps.** Agents loop until checks pass and guess everything else, so the checks are the spec: 3 to 6 ways to prove it is done, written first and shown to fail.
5. **Label every claim measured, inferred or guessed.** Anything guessed is not done. It is cheaper than a retry and it is the same rule as a receipt.

# The equation

```text
limit spent ≈ model price × tokens per turn × number of turns
```

The three factors multiply, which is why one leak compounds: a session on the wrong model, with a bloated context, stuck in a retry loop costs many times more, not slightly more. The article's own illustration of a two-hour session: 25K tokens of floor at minute zero, 65K after reading eight files, 80K after three retries, 90K again when it switches model and pays its own cache, and 90K once more after a coffee break expires the cache. Only one of those five steps was the work.

# The fifteen fixes

| Lever | Fix | The change |
|---|---|---|
| Model | 01 Route by task | `/model` per task; put the rule in `CLAUDE.md` so it asks before escalating |
| Model | 02 Low effort first | Try low before paying for high on a stronger model |
| Model | 03 Fast mode off | 2.5x speed at 2x price, on for one task, off after |
| Context | 04 Delete 2024 prompt habits | Removing six habits cut cost 14.6% and raised accuracy 5.3% |
| Context | 05 Keep the cache warm | Stable at the top, changing at the bottom; no dates, no mid-session model switch |
| Context | 06 Memory under 200 lines | `MEMORY.md` past line 200 is never read; a "dream pass" checks notes against transcripts |
| Context | 07 Haiku scouts | A subagent with Read, Grep, Glob returns 5 lines instead of 5,000 tokens |
| Turns | 08 Plan first | Plan mode, iterate the plan, then let it write |
| Turns | 09 Finish line, not steps | Convert the request into 3 to 6 checks, show them failing, loop until green |
| Turns | 10 Prove it with a real run | A test, a command or the app in a browser; no check, not done |
| Turns | 11 Slash commands | A workflow asked for twice is a command, not a prompt |
| Turns | 12 Label every claim | measured / inferred / guessed, with the proof |
| Hygiene | 13 `/compact` warm, `/clear` between tasks | Compacting after a break pays full price to summarise |
| Hygiene | 14 Parallel sessions | One task per session in its own worktree; five small chats beat one giant |
| Hygiene | 15 Format hook and `/permissions` | Stop paying turns to fix lint and to re-approve the same safe command |

# The prompt worth keeping

The cheapest first step is to let the agent find its own leaks before changing anything:

```text
Audit how this project burns my Claude usage. Don't change anything yet.
1. Read CLAUDE.md, its imports, MEMORY.md and everything in .claude/.
2. Estimate tokens loaded at the start of every session; list the 5 biggest.
3. Find old prompt habits: "think step by step", ALL CAPS, "be thorough", contradictions.
4. Check what breaks the prompt cache between sessions.
5. Check which model and effort my agents and commands use.
Output a table: leak · where · rough tokens per session · fix, sorted by cost.
Then wait for my go before fixing.
```

# Caveats

- The 2-3x, the 14.6%, the 5.3% and the 74.4% to 98.9% all come from Anthropic's own benchmarks and the author's summary of them. Your repository is not their benchmark; the article says so itself and asks you to measure your own week.
- The Claude Pokémon memory study, the Karpathy rule and Boris Cherny's workflow are summarised from the quoted posts, six of which the article itself truncates behind "show more".
- Model names and prices are the article's, not verified here, and they are the part of this note that ages fastest. The equation is the part that does not.
- The one-prompt installer at the end of the article writes six files (`CLAUDE.md`, a scout agent, two commands, `settings.json`, a status line). Useful, but it is a change to someone's repository, so it is left out of this note as text.

# When to use

1. A session that burns a week of limit in two days.
2. Writing or auditing a project's `CLAUDE.md` or `AGENTS.md`.
3. Designing a subagent that reads, so the expensive model only decides.
4. Explaining to someone why a clean context makes the output better, not only cheaper.

---

Related: [[Claude Can Do All of This - Most People Have No Idea]] · [[Cut Your Agent Bill by 90 Percent With Jev and Kimi K3]] · [[Prompt Engineering]]