---
title: Grok Bot Agents - How to Automate Your Life in 10 Steps (Full Tutorial)
created: Monday 7th December 2026 18:52
aliases:
  - grok bot 10 steps
  - charter prompt
  - approval line on reversibility
tags:
  - agents
  - automation
---
- https://x.com/0xCodez/article/2089676836619878567
- Type: article
- Source: X · @0xCodez

---

# TL;DR

The shift is from prompting to delegating. A bot is not a request, it is a role that persists and accumulates memory, so the work becomes writing its charter: what it owns, what good looks like and **where its authority stops**. Everything else in the ten steps is plumbing around that line.

# Key takeaways

1. **Name it after a job someone could hold.** A prompt ends; a role accumulates memory and gets better at one domain precisely because you keep returning to the same thread.
2. **The third section of the charter is the one everyone skips.** "What it must never do without asking" is not paperwork, it is what lets you leave the bot running unattended: you defined in advance where its authority stops.
3. **The bot gets a session, not a secret.** It drives its own cloud browser, hits the login wall, hands you the screen, and resumes on that same browser. If a tool ever asks you to paste a password into a conversation, that is the wrong path.
4. **Draw the approval line on reversibility, not on task size.** Everything undoable the bot finishes alone; anything the world sees, moves money or cannot be taken back is parked. The demo ends at 36 drafts queued and 0 sent.
5. **Give a crew an objective, not a task list.** A task list means you already did the decomposition and the bots are only executing your plan.
6. **Automation rots quietly.** Because it runs while you sleep, nobody notices for weeks. Fifteen minutes a week, three questions per routine: did it run, was the output right, would I miss it if I killed it.

# The charter prompt

The artifact worth stealing, in three blocks, with the third being the one that buys trust:

```text
You are my Inbox Manager.
// what you own
Triage my email every morning. Archive newsletters and receipts.
Draft replies to anything a client sends. Surface anything
that mentions a deadline, an invoice, or a legal question.
// what good looks like
Inbox at zero by 9am. Drafts sound like me: short, direct,
no "I hope this finds you well". Never more than 4 sentences.
// where you stop
Never send anything. Draft only.
Never archive anything from my accountant or my landlord.
If a message asks for money or credentials, stop and ask me.
```

The rule behind it: bots that have to ask about everything are useless, bots that never ask are dangerous, and the charter draws the line once instead of daily.

# The approval line

| Reversible, finish alone | Irreversible, park it |
|---|---|
| draft, file, tag, sort | send, publish, post |
| summarize, research, prepare | spend, move money, commit to a price |
| reconcile, enrich, queue | delete, sign, accept terms |
| anything undone in under a minute | anything a stranger sees |

The tie-breaker in the author's prompt: if you cannot undo it in under a minute, park it and ask.

# A crew split by domain

His example roster, which illustrates the split rule rather than the bots: Chief (coordinates, takes anything without an owner), Inbox Manager (triage, drafts, deadline detection, never sends), Sales Outbound (list building, enrichment, drafts held for review), Account Manager (renewal dates, client threads, CRM hygiene), Talent Scout (sourcing, screening notes, intro drafts in your voice), Expense Manager (receipts, reconciliation, month-end filing).

# The weekly review, run by the bots

```text
List every routine you ran this week. For each one:
- how many times it fired
- what it produced
- anything it skipped, failed, or had to guess at
- anything you parked for me that I never answered
Then tell me which one you think is least useful, and why.
```

With one caveat the author states plainly: a bot reporting on its own work has the same blind spot you do, so spot-check one output per routine by hand.

# Caveats

- The publishing account truncates the conclusion mid-sentence ("not a prompting"), and the truncation is in the article itself, not in the extraction. Several steps are only illustrated by screenshots of the product (the Chief's first run, the plugin panel, the auth handoff, the 36-drafts checklist, the offsite crew), and the roster in step 07 exists only as an image.
- "Bots eventually start working before you ask" is SpaceXAI's own claim. The author himself says to treat it as a direction of travel, not as something to plan around.
- The article also points at the author's Substack, which is where the product framing comes from.
- This and [[Grok Bot - The Ultimate Guide (From Your First Bot to a Team That Works While You Sleep)]] describe the same product from two angles: that one gives the four-line first message and the ask-first rules, this one gives the charter's third block and the reversibility test.

# When to use

1. Writing an agent's charter or system prompt: the three-block shape, especially "where you stop".
2. Deciding which actions need approval: reversibility beats task size as a criterion.
3. Designing a multi-agent setup: give an objective, and let the last bot check the others.
4. Setting up a weekly review that a human actually does: three questions plus one manual spot-check.

---

Related: [[AI Agents]] · [[Grok Bot - The Ultimate Guide (From Your First Bot to a Team That Works While You Sleep)]] · [[Claude Token Usage - How to Get 3x More From Every Limit (15 Fixes From Anthropic Engineers)]]