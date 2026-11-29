---
title: Nod
created: Saturday 28th November 2026 15:10
aliases:
  - n8n Nod
  - Nod agent
tags:
  - agents
  - tools
  - security
  - browser-automation
---
**Nod** is n8n's open-source personal agent: it runs on your own machine with the model you choose and does errands on real websites (chase an invoice, cancel a subscription, prep a call brief), asking before it acts on your behalf. Apache-2.0. Repo: https://github.com/n8n-io/nod · Docs: https://nod.n8n.io/docs/

What makes it worth reading is not the errands but **where it puts policy**: the trust check, the Vault, payments and spending limits live in the server, "not in place of" the model's instructions. Related notes: [[Browser Automation]], [[AI Agents]], [[MCP]], [[Agent Skills]], [[Workflow Orchestration]].

## Shape of the thing

One Node process (TypeScript, Node 24, Fastify, React client, PostgreSQL with `pg-boss`) plus Docker containers for the workspace sandbox and a Chromium browser. The agent runtime is **Pi**, a separate agent loop; `agent-browser`, Composio and MCP are the tool surface; Electron wraps the desktop app.

- **Everything is a turn.** Messages, schedule fires, event wakes and resumes become turns stored in Postgres; a `thread-drain` worker picks them up. Turns are never retried.
- **One conversation, independent tasks.** The main chat coordinates; each independent task gets its own saved session, folder and browser. All sessions share the owner's workspace and memory.
- **Untrusted by default.** App, web and browser results reach the model marked as data, not instructions.
- **Keys never enter the sandbox.** Provider keys stay out of the workspace and browser containers.

## The Vault, precisely

This is the piece worth copying conceptually. Vault is a sidebar store of **website logins and cards, scoped by origin**:

- A login is `name + website domain + username + password`, plus an optional `authenticator key` (`otpauth://`), so 2FA codes are generated server-side.
- The domain keeps only scheme, host and port; path, query and fragment are stripped. Loopback addresses may use HTTP.
- **The model never receives the secret.** The server types it into the page; the sign-in form opens beside the conversation and its values never pass through chat.
- **Imports** come from a CSV exported by Chrome, 1Password or another manager, authenticator keys included when the export has them. Passkeys and cookies are not imported.
- **1Password is read through a separate helper process**, so the server never loads 1Password's code.
- Ambiguous sign-in methods expire after 30 minutes; a result that cannot be confirmed stays `unknown` and is **never replayed automatically**.

## What Hermes already has

Reading Nod is mostly a reminder of which ideas are already implemented here, and under which name:

| Nod | Hermes equivalent | Status |
|---|---|---|
| Vault (site logins, 2FA, cards) | `browser_vault` tool: `list`/`fill`/`save_login`/`enter_code`/`unlock`, refuses when the page origin does not match | **exists** |
| Password-manager bridge | `hermes secrets` (Bitwarden, 1Password) | **exists** |
| Keys stay out of the sandbox | `hermes egress` (iron-proxy), a TLS-intercepting proxy that swaps tokens for real credentials | **exists, off by default** |
| Trust check before acting | `hermes approvals` (mine history into allowlists), hooks, `--safe-mode` | **partial** |
| Schedules and background work | `hermes cron` | **exists** |
| Task ledger and independent sessions | subagents, `hermes kanban` | **exists, different shape** |
| Bot-to-bot messaging across machines | `hermes peer dm <peer> "..."` over the API server | **exists** |
| Emergency stop | `hermes pause` | **exists** |
| Spending limits per task | usage accounting, no hard per-task cap | **gap** |
| Outcome verification ("one use, one result") | manual: read back the page after the action | **gap** |

## Where the real gap is

1. **A semantic trust check.** Hermes gates tools by risk and by allowlist; it does not ask "does this specific action serve what the user asked for?". Nod runs that judgement on every app action and every website step that can change something, and routes anything uncovered to a yes. Benchmark caveat, from their own numbers: it is a model's judgement, and a small model let 8 unsafe actions through in 240 decisions.
2. **Hard budget caps.** A per-task ceiling that stops the run, not just a report of what it cost.
3. **Verified outcomes.** Every errand should end by reading the result back from the site ("did the invoice actually get paid?"), with `unknown` as a first-class state that is never retried silently.

## What to port

The cheap version, in this vault's terms, is not a port: it is a **pre-tool hook** that scores the intended action against the original request and blocks or asks, plus a task-level budget cap, plus a rule in the browser skills that no task ends without reading the page back. The expensive version is a Vault of our own — unnecessary while `browser_vault` and `hermes secrets` exist.

## Limits worth remembering

- Schedules only run while the machine running Nod is on.
- The safety check is a model's judgement; Nod is a research preview.
- App connections go through a connection service n8n hosts by default, and basic usage data is shared by default.
