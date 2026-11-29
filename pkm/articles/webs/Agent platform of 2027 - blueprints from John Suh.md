---
title: Agent platform of 2027 - blueprints from John Suh
created: Sunday 29th November 2026 02:50
aliases:
  - Agent platform 2027
  - Everything agentic OS
tags:
  - agents
  - orchestration
  - agentic-workflows
  - architecture
  - ai
---
- https://x.com/john_ssuh/status/2124336124172935336
- Type: article
- Source: John Suh (@john_ssuh) · 22 November 2026

---

# TL;DR

A thesis, not a tutorial: the application layer collapses into one agentic operating system, every other piece of software becomes a database underneath it, and customers plant their own "seeds" — agents, workflows and apps — on a shared platform base. The text is one paragraph of vision; the substance is in four diagram pages that read like a requirements document: agents as isolated actors, environments with N agents over M machines, an RBAC-ed POSIX filesystem, conversation separated from session, an inbox, per-tenant event listeners, durable code-defined workflows and per-user app clones.

# Summary

The post argues that the winning agent platform works like the base of a garden rather than a factory of factories: a substrate where each customer grows their own thing, tended by agents, humans and signals from the business. Everything else — ADE vendors, "enterprise agent platforms", vertical SaaS — is, in the author's view, aimed too narrowly and without the technical vision to see the endpoint.

The four diagrams are where it becomes concrete:

1. **Agents as actors.** The status quo is deploying agents through something Temporal-shaped. The proposal: each agent harness gets an independent runtime — actor-model isolation — because a self-improving harness writes its own extensions and hooks and must not be able to break the platform underneath. A platform should also separate an agent's *definition* from its *instances*, and allow different implementations of the loop to run on the same backend, even inside one tenant. Named prior art: Cloudflare Durable Objects, Pi-Durable x Extensions, Vercel Eve, Rivet, DeepSeek Agent.
2. **Environments and computers.** Two kinds must exist: clones of checkpointed sandboxes, and people's actual computers. **N agents over M machines** — one agent farming five sandboxes, one VM per coding agent, or a thousand agents over a hundred VMs as a swarm — and the environments have to be configurable by the agents themselves.
3. **RBAC-ed filesystem.** Swarms work on a shared cloud POSIX filesystem with access control attached to the filesystem rather than the computer. It behaves partly like GitHub (generated code, extensions, definitions), partly like Drive (uploads, downloads, apps), supports `.env` files per directory and `.git`/journaling per directory, and the permission model has to cover "agents as users" and "permission granted by whoever started the run".
4. **Session ≠ conversation.** The human talks to a *conversation* (Slack/iMessage-shaped), never to the agent's session; direct session access is a debugging tool. Underneath: an **inbox** of approvals and questions per tenant, and **listeners/monitors** — WSS streams, Kafka, CDC — buildable per tenant on the fly.
5. **Workflows and apps.** Durable workflows are code-defined, not drag-and-drop. Apps converge with artifacts: every user gets an editable clone of a codebase, and the argument over generative UI (JSON), DSL/HTML and a runtime like Rune is really an argument about whether the platform becomes the OS. Interfaces land in five shapes: tmux-like, embedded in messages, app-centric with chat in the sidebar (Claude in Excel), infinite canvas (tldraw, ComfyUI, Figma/Paper), and fixed canvas with resizable layers (Metabase).

# Key takeaways

- **Isolation is an architectural requirement, not hygiene.** If harnesses can rewrite themselves, they need actor-level runtime isolation or one bad extension takes the platform down.
- **N agents over M machines is the sizing dimension.** Most platforms assume 1:1; the interesting ones treat sandboxes as a pool.
- **The filesystem is the multi-tenant boundary.** Permissions attached to files (and to who started the run), not to a container, is what lets swarms share state safely.
- **Never expose the session.** Chat-shaped conversations on top, sessions for debugging — the opposite of how agent UIs are built today.
- **Code-defined workflows beat visual builders** once agents are the authors; drag-and-drop is for humans who will not be writing them.
- **Vertical SaaS shrinks to configuration** if every customer gets an editable clone of the app plus agents to customize it.

# Tools and concepts

- [[AI Agents]] — the note that holds the agent-loop side; this post is the platform side.
- **Actor model / Durable Objects** — the isolation primitive behind "agents as actors".
- **Cloudflare Durable Objects, Rivet, Vercel Eve, Pi-Durable** — named prior art for agent runtimes.
- **Temporal, Zapier, Replit, Claude Artifacts** — the incumbents each layer is measured against.
- **CDC / Kafka / WSS listeners** — the event path from a business's systems into the platform.

# When to use

Useful as a design checklist when building anything multi-tenant with agents: does each agent get isolated runtime, can one definition run many instances, is the filesystem permissioned per directory, does the human see a conversation instead of a session, are approvals an inbox rather than a modal, and are workflows durable code. It is a vision post, so treat the predictions as opinions and the requirement lists as the reusable part.

# Caveats

- The claim that "every other software becomes a database for this layer" is an assertion with no evidence in the post; the diagrams are far more careful than the prose.
- Almost all the substance is in four images. This note exists because they were transcribed and spot-checked against the original — the text alone says almost nothing.
- The author names an independent company as the likely owner of this layer without saying which interests he holds; treat the vendor list as prior art, not endorsement.
- Diagram references are point-in-time (November 2026) and several products named are early or internal.
