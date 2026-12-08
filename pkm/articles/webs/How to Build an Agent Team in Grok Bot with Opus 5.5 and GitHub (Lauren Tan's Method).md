---
title: How to Build an Agent Team in Grok Bot with Opus 5.5 and GitHub (Lauren Tan's Method)
created: Monday 7th December 2026 19:14
aliases:
  - pstack team
  - agent engineering team
  - verification skill
tags:
  - agents
  - testing
  - github
---
- https://x.com/0xChonsy/article/2115445646169694321
- Type: article
- Source: X · @0xChonsy

---

# TL;DR

Ten agents that each leave you a PR to verify by hand are ten hours of review, not ten agents. The method answers that with a **verification skill stored in the repository**: instructions that let any agent launch the app, prove it is testing the right instance, drive the feature, keep the evidence and clean up. The roles (Chief, Lead, Builder, Reviewer) exist to route that skill, and only a human merges.

# Key takeaways

1. **Automate the verification before automating the work.** A typecheck can pass while login fails in the browser, so the first deliverable is not code, it is the ability to run the application and check it.
2. **Store lasting instructions in the repository, not in the chat.** `.cursor/skills/<name>/SKILL.md` is read by the next agent in a fresh session; a group chat is only for progress and handoffs.
3. **The generator must prove it works before handing over.** pstack's `create-verification-skill` requires an end-to-end trial: the skill is only accepted once the generated commands actually ran and produced evidence.
4. **The reviewer checks out the exact head commit, and a new commit invalidates its verdict.** Without that rule you approve a diff nobody tested.
5. **A workflow is not a gate until you make it one.** CI that runs is advice; a merge requirement is enforcement.
6. **Every repeated correction becomes the strongest enforcement that fits:** a type error, then a lint rule, then a regression test, then documentation. In that order, and only then the doc.
7. **Measure four things per cycle:** human review time, correction rounds, completion against acceptance criteria, usage or spend. If review time rises as you add parallelism, the next bottleneck is a missing check or a slow handoff, not capacity.

# The five things the skill must explain

| Part | What it answers |
|---|---|
| Launch | Which commands start frontend and API, and how seeded data is prepared |
| Doctor | How to identify the correct instance and detect an unusable environment |
| Drive | Which browser actions or existing tests exercise the feature |
| Evidence | Where results are saved and what demonstrates success |
| Cleanup | Which processes and temporary state belong to this run |

The rule underneath: **processes stop, evidence stays**. Statuses stop being prose and become a browser test with a confirmed rejection, a terminal log and an exit code.

# The feature map

A table per feature, in the same directory, with required behaviour and not recorded results:

| Scenario | Starting state | User action | Expected result | Evidence |
|---|---|---|---|---|
| Invalid credentials | Signed out | Submit incorrect details | Authentication error appears | Assertion + screenshot |
| Corrected retry | Error visible | Correct details and submit again | User signs in, error disappears | Test log + assertion |
| Protected page | Signed out | Open a protected route | Redirect to sign-in | URL assertion |

Three instructions the columns encode: specify the starting state, describe an observable result, name the evidence to preserve.

# The four roles

| Role | Owns | Forbidden / stops when |
|---|---|---|
| Chief | Receives requests, routes to Lead, tracks owners and blockers, keeps issue/run/PR links | Merge is `human_only`; escalates on scope expansion or unresolved blocker |
| Lead | Turns a request into a plan with acceptance criteria, inspects code before planning, one writer per branch | Stops when requirements conflict or scope needs a human decision |
| Builder | Runs the cloud agent in its own branch, passes acceptance criteria and the verification skill, reports blockers with errors | `forbidden: [merge, push_to_default_branch]` |
| Reviewer | Reads the issue, criteria, diff and Builder's evidence; runs the checks on the exact head SHA | `merge_authority: none`; verdict is PASS, FAIL or BLOCKED, and a new commit invalidates the previous verdict |

The group contract that holds it together has seven required fields on every handoff: issue URL, current owner, acceptance criteria, branch and commit, run or PR links, verification results and blockers. Missing evidence is `BLOCKED`, never `PASS`.

# The measurements

| Measurement | How |
|---|---|
| Human review time | Time yourself checking the PR and the evidence |
| Correction rounds | Count returns from Reviewer to Builder |
| Completion | Compare against every acceptance criterion |
| Usage or spend | Read the billing records, and record an estimate as an estimate |

The task template caps it explicitly: `correction_rounds: 2`, `scope_expansion: human_approval`, `merge: false`, and the finish condition is a reviewable PR **or a documented blocker**. A run that stalls is a result as long as it is written down.

# Caveats

- **The title oversells the model.** Grok Bot picks its own backend model and you cannot force Opus 5.5 or inspect which model served a request; the explicit model selection happens in the Cursor cloud agent, and only if your account has it.
- The 2,500 pull requests in a month is Lauren Tan's own claim, quoted by the author and not verified here. The method is what is documented; the number is the hook.
- The walkthrough uses the Cypress Real-World App, with `yarn types`, `yarn cypress:run` and its seed data. The commands are that repository's.
- `create-verification-skill` and `/correct` are pstack workflows from Lauren Tan's project, referenced by name; their source is not in this article.
- The screenshots of the skill, the feature map and the pull request are illustrations of the structure, not output from a real run.

# When to use

1. Building any multi-agent coding loop: the four roles and the seven-field handoff are a checklist for what the handoff is missing.
2. Writing a project skill for a repository: the five parts (launch, doctor, drive, evidence, cleanup) are the skeleton.
3. Reviewing an agent's PR: check the reviewed SHA against the current head before believing anything.
4. Deciding when a rule is done: enforcement ladder before documentation.

---

Related: [[AI Agents]] · [[Claude Token Usage - How to Get 3x More From Every Limit (15 Fixes From Anthropic Engineers)]] · [[HarnessTax - How Much Does the Harness Matter for Coding Agents]] · [[Grok Bot Agents - How to Automate Your Life in 10 Steps (Full Tutorial)]]