---
title: Decisions
project: meridian
type: note
updated: 2026-11-02
---
# Decisions

> Durable decisions about how Meridian works, with the reason. Migrated on 2026-11-02 from the original design note and the recent sessions.

| Decision | Why |
|---|---|
| Tasks are inline checkboxes in `project.md`, with `key::value` fields | One file per project is readable by humans and trivial for any agent to parse; the regex `\b(\w+)::(\S+)` is enough. |
| The contract is five primitives: READ, GREP, EDIT, INSERT, WRITE | No plugin, API or runtime is needed, so any agent can implement an adapter. |
| gentle-ai ODD plus Engram do the work; Meridian only records it | Meridian is a human traceability ledger, not a second workflow engine. SDD was retired in gentle-ai v4. |
| `/mdn-run` is the single trigger of the flow | One entry point keeps Run and Trace metadata consistent. |
| Only the human sets `status::done` | The review checkpoint is the point of the protocol. |
| The Obsidian plugin is the board; there is no generated dashboard | Dataview and canvas dashboards were fragile and were removed. |
| `odd/`, `.atl/`, `.codegraph/` and `reviews/` stay local and git-ignored | They are working state; the vault and Engram keep what must survive. |
| Text written to the vault is in English, and tag-like tokens go in backticks | Obsidian stops rendering at a bare unclosed HTML tag. |
| Monthly history goes to `logs/YYYY-MM.md` through `mdn-log.sh` | Done tasks can be archived without losing their Run and Trace. |

Related: [[vision]], [[open-questions]].
