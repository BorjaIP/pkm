---
title: Open questions
project: meridian
type: note
updated: 2026-11-02
---
# Open questions

> Carried over from the original design note on 2026-11-02, with their current state.

- [x] Inline tasks or separate task files? Resolved: inline, see [[decisions]].
- [x] Is the vault status enough for multi-session continuity? Resolved: the status is the state machine and Engram keeps the working context.
- [x] Which subfolders does a project get? Resolved: `notes/` and `logs/`; the older `plans/`, `meeting-notes/` and `docs/` are gone.
- [ ] How should an agent behave on a project with no agent tasks: exit silently or report? `/mdn-run next` currently reports it and stops; confirm that is the wanted behavior.
- [ ] What belongs in `notes/` and who writes it? See the notes tasks in the backlog.

Related: [[vision]], [[decisions]].
