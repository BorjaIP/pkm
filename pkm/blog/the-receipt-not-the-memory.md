---
title: The receipt, not the memory
created: Sunday 29th November 2026 23:40
aliases:
  - Medha
  - The receipt
tags:
  - agents
  - tooling
  - obsidian
  - product
verified: 2026-11-29
---

# The receipt, not the memory

![A girl with cables running into her neck, sitting beside an old terminal](/assets/medha-hermes-girl.png)

In November I ran forty-two agent sessions. I know the number because I counted them
afterwards, by hand, from my own notes. That should not be how it works.

The problem was never that the agents were bad. It was that I could not answer a simple
question: **what did they actually do?** One session starts in a terminal, another in a
chat window, a third on a laptop I left open. Each leaves a trace somewhere that is not
the place I look. The work happens; the record does not survive. And nobody notices the
sessions that vanish — you just develop a vague suspicion that the machine is doing
things you did not ask for.

So I built the boring thing. A folder of Markdown in the vault I already open, a board
inside Obsidian, and one rule: every action an agent takes is a task with an owner, a
session, a time and a result. Nothing more.

## Two names, one idea

The project is called **Medha**. In Sanskrit, *medhā* is the intellect that retains what
it learns — not wisdom in the abstract, but the capacity to keep hold of it. It is also a
woman's name. I wanted one name I would not change again, so I measured every candidate
against two things: what it means, and how crowded the word already is. Most of the
obvious ones were taken — by other tools, by companies, by a people. *Medha* was almost
empty in this space and says exactly what it has to say.

And the girl in the picture is **Hermes**. Not the god with a beard: the messenger, the
one who carries a word from one place to another and is expected to deliver it intact.
Every agent is that, all day. So I drew her wired into the machine — cables into the back
of her neck, a small winged clasp on her shoulder, the wire curling like a caduceus. She
is not a mascot. She is the part of the system that goes out and comes back.

**Hermes carries the message; the tablet keeps the account.** A thousand years before
Athens, scribes in Uruk pressed wedges into clay because a temple needed to know how much
grain had come in and gone out. Medha is that tablet. Nothing in it is clever. It is just
the part that survives.

## What it is not

Medha gives an agent memory the way a receipt gives you dinner: it does not feed you, it
proves what you bought. A memory cannot be audited. A task with a start time, a branch, a
base commit and an acceptance criterion can.

- **The board is for the human.** The agent never looks at it; the agent writes the task
  and walks away.
- **No agent can close a task.** Moving something to done is a human act. That is the
  whole guarantee — the ledger cannot inflate itself.
- **The vault is the database.** No service, no port, no daemon to keep alive. A folder
  is a poor database and an excellent ledger: I can read it, search it, diff it, back it
  up with rsync, and open it in ten years with nothing installed.

## Four rules I refuse to break

1. **Minimal.** Installing it is copying two folders and enabling a plugin.
2. **Configurable.** Folders, prefixes, models and prompts are settings. My defaults are
   taste, not a cage.
3. **Legible.** If the README takes more than two minutes, I have failed.
4. **Agnostic.** The same Markdown is read by any agent that can read a file. No SDK, no
   lock-in.

## What it looks like

A task lives in a project note:

```
- [ ] #task owner::agent status::in-progress priority::high type::feature slug::readme-rebuild
  **Title:** Rebuild the README
  **Acceptance:** install is one block; every claim links to the file that proves it.
```

The agent picks it up, works, and when it finishes it writes the receipt: when the run
started and ended, the repository, the branch, the base commit, and a trace pointing at
its own working document. I read the board once in the morning. If something moved, I can
follow the thread back to the exact commit that did it.

![The board, in a vault with three projects](/assets/medha-board.png)

That is all it does. It is not a platform. It is a receipt.

## Why I am writing this down

Because the failure mode is quiet, and because "I trust the agent" is not a policy. The
fix is not a better model. It is a smaller question, asked every time: *who did this,
when, and where is the proof?*

Hermes delivers. Medha keeps the book.
