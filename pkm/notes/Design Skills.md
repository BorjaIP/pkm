---
title: Design Skills
created: Tuesday 1st December 2026 22:40
aliases:
  - Design skill files
  - Frontend design skills
tags:
  - design
  - frontend
  - agent
  - tools
---

# Design Skills

Agent skill files for web design that are worth pulling into a project, and what each one is actually good at. All three are MIT and public.

## The three sources

| Skill | Source | What it gives you |
|---|---|---|
| **Web Interface Guidelines** | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) | A review checklist: accessibility, focus states, forms, motion, contrast. Terse `file:line — rule — fix` findings. Best used as a gate before merging. |
| **tasteskill v2** | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Art direction for public-facing pages: one section per screen, equal content edges, quiet motion, real assets, an explicit type scale. Diagnoses the "AI-made" look precisely. Ships Node scripts and a headless-Chrome consistency checker. |
| **TypeUI registry** | [bergside/awesome-design-skills](https://github.com/bergside/awesome-design-skills) | 67 ready design systems (`minimal`, `mono`, `editorial`, `modern`, `levels`…) with `SKILL.md` plus a human `DESIGN.md`. Pull one with `npx typeui.sh pull minimal`. Use as **token reference** — type scale, spacing rhythm, colour ramp — not as a skin to copy. |

## UI/UX improvement

Sources for polishing an interface that already exists or removing the generated look.

| Source | What it gives you | Licence |
|---|---|---|
| [Impeccable](https://github.com/pbakaus/impeccable) | Commands to critique, audit and polish existing UI, plus deterministic detector rules. Strongest on interfaces that already exist. | Apache 2.0 |
| [Hallmark](https://github.com/Nutlope/hallmark) | Design skill that refuses the generated look; `redesign` and `audit` for existing pages. | MIT |
| [unslop](https://github.com/heydamir/unslop) | Finds the slop, sets a direction from the product and fixes the screen pass by pass. | CC BY 4.0 |
| [unslop-anything](https://github.com/erkamyaman/unslop-anything) | Detects and fixes template-looking UI and UX on web and mobile. | MIT |
| [Astryx](https://github.com/meta/astryx) | React 19 + StyleX design system with 150+ accessible components; useful as a reference even without adopting it. | MIT |
| [Stageshow](https://github.com/benjitaylor/skills/tree/main/stageshow) | Builds faux product UI and cursor demos for marketing pages and docs, not for the product itself. | MIT |

## The ideas that survive being distilled

- A page looks machine-made when nothing in it was *decided*: centred headline, a small label above it, a row of icon cards, a soft gradient, thin rules, a monospace caption.
- One section per screen at 1440×900, one measure, one gutter, equal left and right edges.
- Motion is mechanical and quiet: 2px lift, 1.02 zoom inside a frame, an underline that draws. Enter once on load. Never tilt, carousels or timed tabs.
- No caption under an image; if the picture needs explaining, the picture is wrong.
- Real product icons and real screenshots, never a placeholder block standing in for a project.
- Two typefaces at most. Body measure 60–72 characters. An explicit scale beats fourteen ad-hoc sizes.
- 3–4 current projects beat 12; the rest goes behind one "everything else" line.

## What they found on a real page

Run against borjaip.com, both skills together, measuring in the browser instead of judging by eye:

- **Contrast is where a "finished" design usually fails.** Nav, tags, dates and footer sat at `#666` on `#0a0a0a`: 3.45:1, under the 4.5:1 body minimum. They all came from one SCSS variable, so one line fixed four findings.
- **Touch targets are invisible until you measure them.** Nav links 19 px tall, two social glyphs 20×21, a `posts →` link 15 px. The rule is 24×24; padding, not font size, is what closes the gap.
- **The default focus ring is not enough on near-black.** `outline: auto 1px` disappears. Two pixels of the accent colour with an offset reads as deliberate.
- **Icon fonts are the hidden cost.** 296 KB of the 539 KB page were three Font Awesome woff2 files, for two glyphs. Two inline SVGs remove more than half the page.
- **Two visual languages in one list** — hairline rows for one group, bordered cards for the next — reads as two components that happen to share a page. One system, one page.

The lesson worth keeping: a page can look right and still fail on measurement. Contrast, target size, weight and focus are numbers, not opinions.

## Where they are installed

- `web-design-guidelines` — Hermes skill, full rule list in `references/command.md`.
- `design-taste-frontend` — Hermes skill, source bundled in `references/taste-skill.md`.
- The registry is a CLI, not a file: it is pulled per project.

See also [[Agent Skills]], [[Hugo]] and the web note in `notes/Web.md`.
