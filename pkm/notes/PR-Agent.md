---
title: PR-Agent
created: Wednesday 9th December 2026 20:05
aliases:
  - pr_agent
  - Qodo Merge
tags:
  - agents
  - tools
  - pr
  - review
part_of:
  - "[[Tools]]"
  - "[[AI Agents]]"
verified: 2026-12-09
---
An automated reviewer that runs on every pull request and publishes a **verdict as a CI check** rather than as prose in a comment — which is what makes it usable as a merge gate: branch protection can read a check, and it cannot read a paragraph.

It ships as a GitHub Action (`Codium-ai/pr-agent`) plus a `.pr_agent.toml` policy file. Open source, bring your own model key.

## The four pieces

| Piece | What it is |
| ----- | ---------- |
| Trigger | `on: pull_request: [opened, synchronize, reopened, ready_for_review]` — `synchronize` is the load-bearing one: every push re-reviews |
| Reviewer | the PR-Agent Action, pinned by commit sha |
| Verdict | a check on the head sha (`PR Agent - Review`), `require_merge_recommendation = true` |
| Human | one approving review; a bot cannot approve its own PR |

## Policy that keeps it useful

Block only on guardrails — secrets in the diff, authentication removed, injection, data loss, a trust boundary crossed without validation. Everything structural (architecture, file size, a missing test) is a comment that lets the merge through. A reviewer that reddens on taste gets tuned until it reddens on nothing.

## Pitfalls

- `.pr_agent.toml` is read from the **default branch**, so the PR that introduces it cannot see it — mirror the settings as `SECTION__KEY` environment variables in the workflow for that first run.
- `synchronize` is skipped by default: without `github_action_config.pr_actions` naming it, only the first push is reviewed and the check keeps reporting a stale verdict.
- `inline_key_issues = true` creates one thread per finding that nobody ever resolves; `false` plus `persistent_comment = true` keeps it a single comment edited in place.
- Turning the required check on is retroactive: PRs opened before the workflow existed have no such check on their head, so GitHub reads them as failed until something fires `synchronize`.

## Related

Self-hosted alternatives that solve the same problem with more control: [[Open Capture]] covers the visual half — the part a diff reviewer cannot see.