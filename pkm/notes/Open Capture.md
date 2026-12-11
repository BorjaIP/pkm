---
title: Open Capture
created: Wednesday 9th December 2026 20:05
aliases:
  - open-capture
  - PR demo video
tags:
  - agents
  - tools
  - pr
part_of:
  - "[[Tools]]"
  - "[[AI Agents]]"
verified: 2026-12-09
---
An open-source plugin that turns a UI change into something a reviewer can watch instead of pulling the branch: it records the screen or the browser, zooms into the interaction, speeds past the waiting, masks sensitive data and hands back a local draft — `.mp4`, `.webm` or `.gif`, plus a Before/After stitch — ready to post as a PR comment.

It runs as a plugin for **Antigravity, Claude Code, Codex and Cursor**, or as a plain MCP server. Source: [Shubhamsaboo/awesome-llm-apps → plugins/open-capture](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/plugins/open-capture).

## Why it exists

An automated reviewer reads diffs and tests; it cannot see pixels. A CSS or layout change passes every check and still ships broken, and the human reviewer has to run the branch to find out. Putting the before and the after inside the PR comment closes that gap.

## Requirements

| Piece | Value |
| ----- | ----- |
| Node | ≥ 22 (pure ESM, zero npm dependencies) |
| ffmpeg / ffprobe | on `PATH` |
| macOS | screen-recording permission |

`node src/cli/index.mjs doctor --json` checks all three before anything else.

## Install

```bash
cd open-capture && npm link          # exposes the open-capture binary

claude mcp add open-capture -- open-capture mcp    # Claude Code
codex mcp add open-capture -- open-capture mcp     # Codex
```

Cursor and any other MCP client take the same command in their `mcpServers` block. Antigravity loads it by symlinking the folder into `~/.gemini/config/plugins`.

## Bundled skills

| Skill | Purpose |
| ----- | ------- |
| `capture-plan` | Drafts a three-shot plan and flags sensitive data |
| `capture-video` | Native OS capture or Playwright/CDP browser recording |
| `capture-edit` | Writes `screenplay.json`: zoom, speedups, captions, redactions, cover frame |
| `capture-screenshot` | Capture, annotate, redact, stitch Before/After |
| `capture-share` | Uploads approved media to GitHub PRs and GitLab MRs |
| `capture-pr-offer` | Local heuristics for when to offer a recording (`ask` / `always` / `never`) |

## Worth knowing

The recording is a **draft** until a human reviews it — the redaction is two-pass (mask before resampling, mask again after overlays) so nothing bleeds across zooms, but tokens or customer names on screen are still the sort of thing to catch by eye before it reaches a public PR. Desktop capture is built for macOS and Linux; on Windows the browser/CDP path is the reliable one.