---
title: Prompt, Context, Harness, Loop, Graph - The Full Agent Stack in One Course
created: Monday 7th December 2026 20:12
aliases:
  - the full agent stack
  - agent stack
  - harness loop graph
  - the 7 level ladder
tags:
  - agents
  - tool-use
  - cost
---
- https://x.com/seeconvm/article/2120230075496853684
- Type: article
- Source: X · @seeconvm

---

# TL;DR

The model is not the agent; it is the smallest part of the system. Five layers nest, each one fixing a predictable failure of the layer inside it: **prompt** (the words) inside **context** (what it reads) inside **harness** (what it can touch, prove and remember) inside **loop** (how it tries, checks and stops) inside **graph** (which steps exist and who routes). Debug the layer, not the output, and fix from the outside in: no prompt edit repairs a missing check.

# Key takeaways

1. **"Done" must not belong to the model.** A check is only as strong as the weakest thing it accepts as proof, and self-report is the weakest. Watch the test fail once before the fix, or it proves nothing.
2. **The harness is everything left when you erase the model from the diagram.** Same model in a different office is a different agent: tools, walls, memory, traces and a contract.
3. **Rules become infrastructure or they become advice.** "Don't touch migrations" in a markdown file is a wish; a deny rule and a pre-tool hook are a wall, and they hold even when the model is wrong.
4. **Memory lives outside the window, and the `rejected` line pays for itself.** Without it the agent forgets after compaction that the reviewer already said no and tries the same idea again.
5. **A loop needs three honest exits.** Success (evidence says done), budget (you ran out of something you allowed) and stall (two rounds without fewer failures). The dishonest exit is the model deciding it is done.
6. **Graphs are where overlapping work gets fixed, and the gate is priced by undo, not by confidence.** One-click undo ships on green, cleanup undo needs green plus a trace plus a second opinion, and "it already happened" gets a person and no score at all.
7. **Multi-agent buys cleaner context, not magic.** +90% on Anthropic's research eval, but ~80% of the gain is explained by token spend alone, at ~15x the tokens of a chat. Most coding tasks have fewer truly parallel parts than research.
8. **Every harness component encodes an assumption about what the model cannot do.** When the model changes, re-run the evals with each component removed and delete what no longer earns its place.

# The stack

| Layer | Unit of work | You design | When it matters |
|---|---|---|---|
| Prompt | one message | wording, format, examples | one-shot tasks, prototypes |
| Context | one model call | the whole package it reads | multi-turn agents, cost |
| Harness | the runtime | tools, walls, memory, logs | anything with real access |
| Loop | the whole run | check, feedback, exits | autonomy measured in hours |
| Graph | the workflow | steps, routes, gates | multi-step work with stakes |

Read it outside in: the harness holds the graph, every node runs a loop, every turn assembles context, context carries the prompt.

And the sorting rule for context, which is the cheapest thing in the article to adopt: **always** (contract, map, current step), **on demand** (files, docs, skills loaded by path), **compacted** (old turns), **isolated** (subagent work returned as 1-2K tokens), **never** (secrets, raw logs, whole folders "just in case").

# The contract

"Fix issue 412" is a wish. A contract has a goal, limits and a rule for done.

```json
{
  "goal": "Fix #412: login fails when the email has uppercase letters",
  "constraints": ["no schema changes", "public API unchanged"],
  "files_to_change": ["src/auth/service.ts", "tests/auth/login-uppercase.test.ts"],
  "test_first": "test_login_uppercase_email",
  "done_when": [
    "the new test fails before the fix and passes after it",
    "the full suite, lint and typecheck pass",
    "only files_to_change were touched"
  ]
}
```

Anthropic made this physical in their long-running harness: the first session writes a feature list with every feature marked `"passes": false` and later sessions may only flip that field. JSON on purpose, because a model is less likely to tamper with JSON than with markdown.

# The eight harness jobs

1. Turn the request into a contract with a `done_when` the model does not own.
2. Give it a map, not a manual: five lines on what the repo is, how to run it, where things live. Thin prompt, thick artifacts.
3. Build tools like a UI: specific names, capped output, errors that say what to try next. Anthropic fixed repeated path bugs by making one tool demand absolute paths, with zero prompt changes.
4. Engineer the context on every turn, not once.
5. Keep memory outside the model: a progress file, the contract, `git log`, a start script. The state file carries `tried`, `known`, `next`, `rejected`, `never`.
6. Add sensors before autonomy: tests, types, lint, a running app, real requests, data checks, and a note of the blind spots.
7. Walls, not wishes: model proposes, policy checks, tool runs, result logged.
8. Record traces: contract, what got loaded, every call, every check, every retry, the cost. Without traces failure is a mystery; with traces it is input.

| Wish | Wall |
|---|---|
| "don't touch migrations" in `CLAUDE.md` | `"deny": ["Edit(./migrations/**)"]` + a pre-tool hook |
| "never edit old tests" | CI fails when an existing test changes |
| "always open a PR" | deny rule on `git push origin main` + branch protection |

# The loop

Seven parts, and each missing one predicts the bug:

| Missing | Symptom |
|---|---|
| evidence | stops when the model "feels" done |
| feedback | every retry repeats the last mistake |
| state | every round starts from zero |
| stop rule | runs until the money runs out |
| trigger | a human has to remember to start it |
| goal | optimises whatever is easiest to measure |
| policy | finds the shortcut you did not forbid |

Feedback is not "wrong". It is **expected vs saw**, with the file and line, a fence around what may change, and the dead ends already tried.

The evidence ladder, hardest to fake first: deterministic (tests exit 0, build compiles) → observable (the trace: did it really run the test) → independent (a reviewer in its own context) → self-report ("should pass").

# The ladder

| Level | What it adds | How it breaks |
|---|---|---|
| 0 | chat | you are the bottleneck |
| 1 | hands | retries ideas it already tried |
| 2 | memory and walls | "done" means nothing without you |
| 3 | the check | the same error, again |
| 4 | feedback | right steps, slow whole |
| 5 | shape | one failed branch means rework |
| 6 | gates | the same bug every week |
| 7 | learning | the mistake never comes back |

Diagnosis is the other direction: find your *first* symptom in the list below and that is your next level, not the one after it.

| Symptom | Missing level |
|---|---|
| copying between chat and terminal | 1, hands |
| retrying what it already tried | 2, memory |
| "done" means nothing until you check | 3, the check |
| retries burn budget on the same error | 4, feedback |
| every step right, whole thing slow | 5, shape |
| one failure and everything needs you | 6, gates |
| the same mistake returns weekly | 7, learning |

You cannot skip levels, but you design from level 3: write down what green means before building anything. Most tasks stop at level 4; climb when the failure at your level costs more than the next level.

# The graph

Five parts: node (one bounded job), edge (a real dependency that carries data), state, router, gate. Four shapes cover everything public: chain, router, fan-out/join, cycle. Every fan-out needs a join rule decided in advance: ALL, ANY, QUORUM or SETTLED.

| Gate | Example | Rule |
|---|---|---|
| One-click undo | docs, tests, one function | ships on green |
| Cleanup undo | shared helpers, schemas, auth flow | green + trace + second opinion |
| No undo | migrations, deletes, sent emails, money | a person signs, no score |

Two traps worth memorising: **a resumed graph reruns the paused node from the top**, so anything with a side effect before a pause must be safe to run twice (check for an existing PR before creating one). And **free-text edges fail silently**: if the plan arrives without its `test_first`, that should fail in code before a token is spent.

Credit where it is due: the swarm that won in Cursor's runs won because *the planner never writes code*, so its context never fills with junk. Clean context beat parallelism. The 100k-line C compiler built by 16 flat agents worked because it had a perfect oracle (GCC); without one you need planners and judges.

# Security

The lethal trifecta is private data + untrusted input + outside communication in one agent. You cannot make the model immune to instructions inside its input; cut a leg:

- Untrusted text goes to a node with no dangerous tools. The nodes with dangerous tools never see untrusted text.
- The contract written by the model that read the issue is checked by **code**: paths outside `src/` and `tests/`, or an existing test in `files_to_change`, are rejected. Two independent checks on the one field an attacker would aim for.
- The loop that edits the harness is the most powerful agent you run, so it proposes and a human merges.

# Money

`cost per finished task = total spend across all attempts / tasks that passed`. The author's own example: $9 and 20 minutes for a broken game, versus $200 and six hours for one that works. The cheap one bought nothing.

Levers, biggest first: a fast path for small tasks, a cheap model for volume and a strong one for plan and review, caps and stall exits, a stable prefix so it caches, and subagents only where a clean context pays for itself. And the lever that is not about tokens: every failure turned into a lint rule stops costing tokens forever.

# Caveats

- Model names and prices (Fable 5.2 at $8/$40, Sonnet 5.5, Haiku 5.5) are the article's as of 9 November 2026 and age fastest.
- The Anthropic numbers (+90%, 80% explained by tokens, 4x/15x, Cursor's $400 to $10,000 swing) are cited, not measured here.
- Tool-specific commands (`/goal`, `/loop`, `--max-iterations`, hooks with exit 2, `sandbox_mode`) are Claude Code or Codex specifics; the article's tool-comparison table is a map of equivalents, not proof that each exists in every version.
- The 61k-character original covers each section in more depth, with twenty failure modes and a fourteen-section ship checklist.

# When to use

1. Something failed: find the symptom, fix the layer, not the output.
2. Writing a system prompt or a repo map: the contract and the eight harness jobs.
3. Designing a verify loop: the seven parts, the evidence ladder and the three exits.
4. Deciding whether to parallelise: the fan-out/join and the 15x reality check first.
5. Reviewing an agent that touches untrusted input: the trifecta and the node split.

---

Related: [[AI Agents]] · [[HarnessTax - How Much Does the Harness Matter for Coding Agents]] · [[Claude Token Usage - How to Get 3x More From Every Limit (15 Fixes From Anthropic Engineers)]] · [[How to Build an Agent Team in Grok Bot with Opus 5.5 and GitHub (Lauren Tan's Method)]]