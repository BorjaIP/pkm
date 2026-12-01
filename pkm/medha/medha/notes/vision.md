---
title: Vision
project: meridian
type: note
updated: 2026-11-02
---
# Vision

> Migrated on 2026-11-02 from the original design note, rewritten for the current ODD-based flow.

The vault is the single source of truth for every project and task. Any agent (Claude Code, Cursor, a GPT, a CLI script) reads from it, works against it and hands control back through it. No agent is required and none is privileged.

## Why the name

The Prime Meridian is the fixed reference line every map agrees on; it belongs to no country and no compass. Meridian works the same way:

- **The vault is the reference line.** Agents do not share memory or APIs, they share the vault.
- **Any agent can cross it.** The contract is plain Markdown read and write.
- **Crossing the meridian** is the review checkpoint: the moment work comes back to the human, who decides whether it is done.
- **Meridians carry flow.** Tasks move from human intent, through agent execution, back to a human decision.

## The loop today

1. `/mdn-add` or `/mdn-run "<description>"` records a task in the project note.
2. `/mdn-run` executes it through gentle-ai ODD and writes the Run and Trace metadata.
3. The task waits in `review`; the human closes it with `/mdn-done`.
4. The Obsidian plugin shows the board; everything underneath stays Markdown.

Related: [[decisions]], [[open-questions]].
