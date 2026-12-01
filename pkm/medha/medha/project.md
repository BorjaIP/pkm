---
title: Medha
project: medha
status: active
repo: /home/borja/projects/medha
tags:
  - project
---
# Medha

> A framework for Human ↔ Agent collaboration that uses an Obsidian vault as shared state between humans and any AI agent. The board is for the human; the receipts are for the agent.

---

## Notes

- [[notes/vision]]: what Medha is for and the loop
- [[notes/decisions]]: durable decisions and their reasons
- [[notes/open-questions]]: what is still undecided
- [[notes/integrate-memory-kb]]: references on memory and knowledge bases

## Tasks

- [x] #task owner::agent status::done priority::high type::chore slug::readme-rebuild
  **Title:** Rebuild the README on the Infisical shape
  **Description:** Rewrite the README with hero line, badge row, three captures, a *why* section, a one-block quickstart, the comparison table against Cognee/Mnemosyne/ReMe and the per-agent integrations table. Short: nothing that does not help someone install it or understand the difference in two minutes.
  **Acceptance:** 1. The install is a single copyable block. 2. Hero sentence states the difference in one line. 3. Badges resolve. 4. Every claim links to the file that proves it. 5. Under 200 lines.
  **Run:** started 2026-11-30 23:10 · ended 2026-12-01 00:10 · repo /home/borja/projects/medha · branch feat/brand-assets
  **Trace:** commits 91ec028, 7b5b122, f11500a · README 5,4 KB + secciones Check it/Remove it y Try it · PR #7 y #9

- [x] #task owner::agent status::done priority::high type::chore slug::board-captures
  **Title:** Capture the board, a task trace and a monthly log
  **Description:** Build three screenshots from a demo vault with fictional but coherent tasks: the board with backlog/in-progress/review/done, one task opened showing Run and Trace, and the monthly log. They go in docs/images/ and the README.
  **Acceptance:** 1. Three PNGs at 1600 px wide. 2. The demo vault is reproducible from a script. 3. No real personal data in the captures.
  **Run:** started 2026-11-30 23:15 · ended 2026-11-30 23:23 · repo /home/borja/projects/medha · branch feat/brand-assets
  **Trace:** commit 91ec028 · docs/images/board.png (3120x2260) · mock reproducible en HTML + CSS del plugin · PR #7

- [x] #task owner::agent status::done priority::medium type::chore slug::icon-svg-redraw
  **Title:** Redraw the chosen icon as a hand-written SVG
  **Description:** Take the chosen raster concept (M of three stylus strokes with a dot) and redraw it as a minimal SVG: five stroked paths plus a circle, 419 bytes.
  **Acceptance:** 1. One SVG, under 2 KB. 2. Legible at 16 px. 3. Same silhouette as the chosen concept.
  **Run:** started 2026-11-30 23:00 · ended 2026-11-30 23:05 · repo /home/borja/projects/medha · branch feat/brand-assets
  **Trace:** commit aee93f5 · assets/medha.svg + docs/images/medha-icon.svg · rendered at 320/96/32/16 px and reviewed

- [x] #task owner::agent status::done priority::high type::fix slug::plugin-reconcile-vault-mainjs
  **Title:** Reconcile the plugin main.js with the vault copy
  **Description:** The main.js installed in the vault carries 19 lines the repo does not have (runCommand and the owner::me / in-progress guards in removeTask). Port them into plugin/ and cover them with parser tests so reinstalling never loses them.
  **Acceptance:** 1. The repo main.js has runCommand and the guards. 2. Tests cover the guard behaviour. 3. Reinstalling from the repo keeps the board working.
  **Run:** started 2026-11-30 23:55 · ended 2026-12-01 00:30 · repo /home/borja/projects/medha · branch feat/product
  **Trace:** commit f01b6c8 · 6 tests nuevos (26 en total) · tests/run.sh verde · PR #9

- [x] #task owner::agent status::done priority::medium type::chore slug::env-vars-medha-fallback
  **Title:** Rename MERIDIAN_* variables to MEDHA_* with fallback
  **Description:** install.sh and docs still set MERIDIAN_CLAUDE_LOW/_MEDIUM and MERIDIAN_CODEX_LOW/_MEDIUM. Accept MEDHA_* first and fall back to MERIDIAN_* so existing installs keep working, and note the deprecation in the README.
  **Acceptance:** 1. Both names work. 2. A test covers the fallback. 3. Documented once, not twice.
  **Run:** started 2026-12-01 00:20 · ended 2026-12-01 00:28 · repo /home/borja/projects/medha · branch feat/product
  **Trace:** commit f11500a · MEDHA_* con fallback MERIDIAN_* · PR #9

- [ ] #task owner::agent status::backlog priority::high type::research slug::study-v3-architecture
  **Title:** Re-run the unification study with the Medha name and no .db
  **Description:** The v2 study proposes SQLite in places. Redo the architecture with Markdown as the only source of truth, pluggable retrieval (obsidian-cli, obsidian-skills, BM25, ripgrep) and the board as a projection. Output: pkm/private/agents/medha-study-v3.md.
  **Acceptance:** 1. No SQLite anywhere. 2. Each retrieval engine has a documented trigger and an override flag. 3. Single-writer rule per file is explicit.

- [x] #task owner::agent status::done priority::medium type::chore slug::ci-run-tests
  **Title:** Run tests/run.sh in GitHub Actions
  **Description:** Add a workflow that runs the existing shell test suite on push and pull request, with a job for the plugin parser tests. Badge it in the README.
  **Acceptance:** 1. A workflow runs on PRs. 2. The badge is green. 3. Failing tests block the merge.
  **Run:** started 2026-11-30 23:40 · ended 2026-11-30 23:52 · repo /home/borja/projects/medha · branch feat/ci
  **Trace:** commit 421ebd3 · run 46528861775 success · encontró el .gitignore sin anclar · PR #8

- [ ] #task owner::agent status::backlog priority::medium type::feature slug::adopt-forget-with-redaction
  **Title:** Adopt Cognee's forget and secret redaction
  **Description:** Take two ideas from Cognee: deletion that requires the user's confirmation (list candidates, delete only what is confirmed) and a capture policy that never records calls touching .env or credentials and redacts secrets from what it does record.
  **Acceptance:** 1. Deleting a task or a log entry asks first. 2. The archive routine refuses to store anything from a secret-bearing path. 3. Documented in the privacy section.

- [x] #task owner::agent status::done priority::low type::feature slug::status-command
  **Title:** Add a medha status command
  **Description:** Like reme status: one command that answers "is this healthy?" — projects found, tasks per state, stale logs, projects whose notes folder is empty, and the plugin version the vault is running.
  **Acceptance:** 1. One command, human-readable output. 2. Exits non-zero when the vault is inconsistent. 3. Covered by a test.
  **Run:** started 2026-11-30 23:55 · ended 2026-12-01 00:30 · repo /home/borja/projects/medha · branch feat/product
  **Trace:** commit 1bc38b4 · probado contra vault falso y HOME simulado · PR #9

- [ ] #task owner::agent status::backlog priority::medium type::chore slug::integrations-table
  **Title:** Document one integration row per agent
  **Description:** A table with Claude Code, Codex, Hermes and OpenClaw: what to install, what the agent can do, what it cannot. Adopted from ReMe's README, which is why it gets adopted at all.
  **Acceptance:** 1. Four rows, each with the exact commands. 2. No SDK mentioned. 3. Verified on at least two of the four.

- [ ] #task owner::agent status::backlog priority::low type::research slug::benchmark-november-sessions
  **Title:** Rebuild November from the log and publish the number
  **Description:** Reconstruct the sessions of November from the logs alone, without a database, and publish how many tasks and sessions were auditable. A verifiable number is worth more than a promise.
  **Acceptance:** 1. 42 sessions from November accounted for. 2. The method is reproducible. 3. Stated in the README as one line.

- [ ] #task owner::agent status::backlog priority::medium type::feature slug::hermes-marketplace
  **Title:** Publish Medha in the Hermes marketplace
  **Description:** Package the plugin with its manifest and a clean README so `hermes plugins install medha` works, then submit it. Same shape as the Cognee plugin page.
  **Acceptance:** 1. Install from the catalog copies the plugin. 2. Uninstall leaves no state behind. 3. The listing page shows the captures.

- [ ] #task owner::me status::backlog priority::high type::review slug::evaluate-medha-week
  **Title:** Use the board for a week and write down what breaks
  **Description:** Move personal and agent tasks into pkm/medha for seven days, close everything through the board, and note every friction: missing states, wrong ownership, tasks that do not fit the format.
  **Acceptance:** 1. Seven days of tasks on the board. 2. A list of frictions with the date. 3. At least one change to the protocol from it.

- [ ] #task owner::agent status::backlog priority::high type::feature slug::medha-run-parallel-execution-via-git-worktrees
  **Title:** medha-run: parallel execution via git worktrees
  **Description:** Review the README for the ODD-based flow: say what gentle-ai produces versus what Medha records, and add the flow diagram embedded in the README. **Acceptance:** the gentle-ai section exists; the diagram renders as SVG; its source is committed; tests/run.sh still passes.

- [x] #task owner::agent status::done priority::medium type::chore slug::readme-gentle-ai-flow-diagram
  **Title:** README: document the gentle-ai integration and add the flow diagram
  **Description:** Review the README so it makes sense for the ODD-based flow, state that gentle-ai (ODD + Engram) generates and tracks the work and explain how Medha integrates with it, and add a diagram of the flow (made with the diagram-design skill, styled from the Medha icon) embedded in the README. Doubles as the end-to-end example run of /medha-run on the real vault.
  **Acceptance:** README has a gentle-ai integration section (what gentle-ai produces vs what Medha records, what is not guaranteed); the diagram renders in the README (SVG); the diagram source and project style marker are committed; tests/run.sh still passes.
  **Run:** started 2026-10-10 17:28 · ended 2026-10-10 17:38 · repo /home/borja/projects/medha · branch feat/odd-simplification · base f126182
  **Trace:** [odd/tasks/readme-gentle-ai-flow-diagram.md](\\wsl.localhost\Arch\home\borja\projects\medha\odd\tasks\readme-gentle-ai-flow-diagram.md) · engram odd/readme-gentle-ai-flow-diagram/tasks · commits ee209e5, 2803b2a, 470eb50, 51a608f, 27fd345, 05751bc · PR #3
  **Note:** dirty tree at start (untracked progress-2.md, reviews/)

- [x] #task owner::agent status::done priority::medium type::feature slug::plugin-add-personal-task-button
  **Title:** Add a plugin button to create personal tasks in the project note
  **Description:** Let the user add their own tasks from the Obsidian board, written straight into the project's Markdown note, so personal tasks do not depend on the agent. Agent features keep the normal /medha-run flow.
  **Acceptance:** 1. The board has an "Add task" button that asks for a title, a project and a priority. 2. It writes an `owner::me status::backlog` task line with a Title and Description into that project's `## Tasks` section. 3. The created task shows in the board under My tasks. 4. No AI call is involved; the plugin only writes the note. 5. Parser tests cover the written line and round-trip through parseProject.
  **Run:** started 2026-11-02 10:40 · ended 2026-11-02 10:41 · repo /home/borja/projects/medha · branch feat/plugin-add-task · base 0928c3a
  **Trace:** commits bd33476 · diffstat 4 files changed, 260 insertions(+), 5 deletions(-)

- [ ] #task owner::agent status::backlog priority::high type::feature slug::notes-folder-protocol-and-init
  **Title:** Define the notes folder in the protocol, init and lint
  **Description:** Nothing fills notes/ today. Document its purpose and format, make medha-init create it with a Notes section, and have medha-lint check the frontmatter.
  **Acceptance:** protocol.md has a notes section; a new project gets notes/ and ## Notes; medha-lint flags a note without project:.

- [ ] #task owner::agent status::backlog priority::high type::feature slug::medha-run-write-durable-notes
  **Title:** medha-run writes durable notes when a task finishes
  **Description:** After a run, put decisions and lasting facts into notes/ from the ODD document and Engram, appending to an existing note when the topic exists.
  **Acceptance:** A finished run with a decision adds or updates a note and links it from the project; a run without one writes nothing.

- [ ] #task owner::agent status::backlog priority::medium type::feature slug::medha-note-skill
  **Title:** Add a medha-note skill to create or complete a note on demand
  **Description:** /medha-note with a topic creates or completes `notes/<topic>.md` from Engram and the repository.
  **Acceptance:** Running it twice on one topic updates the same note; the result passes medha-lint.

- [ ] #task owner::agent status::backlog priority::low type::feature slug::plugin-show-project-notes
  **Title:** Show a project's notes in the plugin
  **Description:** List the notes of the selected project in the board and open them in Obsidian.
  **Acceptance:** The board lists notes/ files for the selected project and opens one on click.

- [ ] #task owner::me status::backlog priority::high type::review slug::blog-post-medha
  **Title:** Publish the Medha post on the blog
  **Description:** Draft in pkm/private/medha/blog-post.md. Read it, cut what sounds like a manifesto, decide whether it runs in English or Spanish, add the Hermes engraving as the hero and move it to articles/ when it is ready.
  **Acceptance:** 1. One read-through by me. 2. Image credited. 3. Published and linked from the repo README.

- [ ] #task owner::agent status::backlog priority::medium type::chore slug::marketplace-listing-page
  **Title:** Build the Hermes marketplace listing with the engraving
  **Description:** The listing page uses assets/hermes-hero.png as the hero and assets/hermes-seal.png as the avatar, plus a short mythology paragraph (Medha retains, Hermes delivers) that has nothing to do with the icon. Same shape as the Cognee plugin page.
  **Acceptance:** 1. Hero and avatar render at listing size. 2. Install block is one copyable line. 3. No claim without the file that proves it.
