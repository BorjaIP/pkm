---
title: If your team is too busy doing their normal job to experiment with AI you are preparing them to be replaced
created: Monday 7th December 2026 17:21
aliases:
  - ghuntley replaced
  - preparing your team to be replaced
tags:
  - ai
  - agents
---
- https://ghuntley.com/replaced/
- Type: article
- Source: ghuntley.com · Geoffrey Huntley

---

# TL;DR

Huntley argues that a manager who lets a team stay buried in delivery work, with no room to experiment with AI, is quietly preparing that team for redundancy, and that the fix is to carve out professional-development time and to become the first role model of the new baseline.

# Key takeaways

1. **Protect the experimentation time explicitly.** The concrete assignment he recommends is for every developer to build their own coding agent and explain how Claude Code works under the hood. Time for that does not appear on its own.
2. **Model the new baseline before demanding it.** A manager who has not used the tools cannot set expectations for people who must.
3. **Rank on vitality, then act.** He says the hard conversations about moving people out are coming within six months and that waiting for the review cycle makes them worse.
4. **Screen for curiosity, not for tool names.** In the hiring section the disqualifier is attitude plus the absence of anything demonstrable, not a particular subscription.
5. **Curiosity is the current edge.** His claim to candidates: the market is hard only for people whose expertise stops at typing code into an IDE; someone with a talk, a repo or a working agent can move fast.

# The hiring rubric

The most reusable part of the post is the three buckets he proposes on top of the standard engineering interview.

| Bucket | Signal |
|---|---|
| **Unacceptable** | A poor attitude toward using AI. Any deceptive use of AI during the interview. No tangible, demonstrable experience with it |
| **Acceptable** | Can explain on a whiteboard how a coding agent works: context window, tokenisation, inference, from a systems-design point of view. If the depth stops at "skill packs", they are a consumer, not a producer |
| **Ideal** | Side projects they want to show. Either "all harnesses are fungible, I use whatever gets tokens cheapest", or they light up and show you the one they built. You learn something about AI in the interview. For leads: can go deep on the processes that failed during adoption, and can cite what they personally changed |

He extends it outward: if your interviewers cannot tell those categories apart, they should leave the interviewer pool too, because the candidate is also evaluating you.

# What the evidence is and is not

- The 3x output, six-months-in-two and seven-minute incident figures come from a quoted industry report (`lookahead-state-of-ai-engineering-2026.pdf`), not from his own measurements.
- The "100K of development for 3K of tokens" claim is a reader's direct message, reproduced without verification.
- The Bill Gates quote is a podcast paraphrase about demand elasticity, and it is the bleaker half of the argument: once a task is fully automatable it moves from the salary budget to the token budget.
- The "quit if your employer bans AI" line is advice, not a finding.

# When to use

1. Arguing for protected learning time on a platform or data team.
2. Designing an interview loop for AI-era engineering roles.
3. Reviewing your own gap: what can you demonstrate, and can you explain an agent's internals?

# What this changes for Medha and Chakshu

The article is about managing people, so most of it does not port. Four claims do, and each one lands on a task that already exists.

| Claim | Where it lands |
|---|---|
| "Demonstrable, not claimed" is the line between a producer and a consumer | **Medha's receipts wedge**: the `Medha-Task` trailer, the verify gate, `touch::` and `medha-audit`. The article is the external argument for why the wedge is worth having: the same reason you do not hire on a claim is the reason a task cannot close on one |
| Explaining the harness internals is the baseline for seniority | `medha-run-parallel-execution-via-git-worktrees`: the table of what each harness brings against what Medha requires. Medha implements none of those features, so the table is the product, not documentation |
| Managers will rank people on vitality and move the rest out | `medha review`: failed outcomes are listed first and cannot be accepted without `--force`. It is the same curve, applied to tasks instead of people |
| Once a task is fully automatable its cost moves from the salary budget to the token budget | `task-budget`: `budget::80k,20m,3a,50c` measured by the runner, never written by the model |
| Protected experimentation time does not appear on its own | `first-overnight-run` and `evaluate-medha-week` are the experiment; if they stay in the backlog there is no loop |

For **Chakshu** the transfer is narrower and sharper: the tool exists because a match is not an answer. The article's rule for candidates, "if their knowledge depth taps out and they can only talk about skill packs, pass on them", is the same rule the `coverage-verdict` applies to a note. Two consequences:

1. **False coverage is the number to publish first.** The eval already reports recall@1 0.88 and false coverage 0.12; the article's epistemology says the 0.12 belongs above the 0.88 in the README, because a tool that claims coverage it does not have is the thing being replaced.
2. **"You learn something in the interview" is the success metric.** For a recall tool that means the answer carries evidence the reader did not already have, measured by citations actually read, not by how many notes are listed.

---

Related: [[Ralph Wiggum - the Claude Code loop that keeps going]] · [[AI Agents]] · [[Prompt Engineering]]