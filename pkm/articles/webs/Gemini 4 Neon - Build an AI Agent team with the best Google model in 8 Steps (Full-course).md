---
title: Gemini 4 Neon - Build an AI Agent team with the best Google model in 8 Steps (Full-course)
created: Tuesday 8th December 2026 19:20
aliases:
  - Gemini 4 Neon agent team
  - Neon 8 steps
tags:
  - agents
  - llm
  - code-generation
  - prompt-engineering
  - evaluation
---
- https://x.com/0xMovez/status/2125577359269019791
- Type: tutorial
- Source: @0xMovez · 2026-11-25 (full course on Antigravity, T3 Code, Gemini API and ADK)

---

# TL;DR

Gemini 4 Neon is meant to be a **planner, not a chat**: pick Orchestrator (Neon plans, Hydrogen types), write the team into `.agents/` with a read-only verifier, and run `/swarm` on a read-only audit before letting anyone touch code.

# Summary

The article is the practical half of the same launch the Antigravity piece covers: same model, same 12.8 % → 39.0 % benchmark gap, but here it is spent on **setup**. Four doors into Neon — the Antigravity app or `agy` CLI on a subscription, T3 Code through the ACP runtime, the Gemini API and ADK per token, plus the ~$19.99 plan — and all of them read the same `AGENTS.md` and `.agents/` folder, so moving between them costs nothing. The team is three seats with different jobs: **Neon High** reads the repo, writes briefs and signs off; **Hydrogen** does one scoped job per brief in its own working copy; a **verifier on a different model** opens every cited path, re-runs the claimed commands and rejects anything without a command behind it. The strongest section is the read-only first swarm: three numbered tracks, workers report, verifier cross-checks paths and line numbers, one ranked summary — the pattern to copy before letting a swarm write.

# Key takeaways

1. **The planner is the setting, not the prompt**: Orchestrator pairs Neon (planning, judgement, sign-off) with Hydrogen (keystrokes at half the price), and hands control back to Neon when a worker hits friction. Leave the defaults a week; swap the planner to Carbon only for multi-day work.
2. **Thinking level is a cost curve, not a dial**: per task, low/medium/high/xhigh runs about 1×, 2.5×, 5×, 8.6×. High→xhigh costs ~72 % more and buys +4.3 on Terminal-Bench Science, +1.1 on FrontierCode, **−5.4 on GDP.pdf**. Start on High. `thinking_budget` and `MINIMAL` are gone: they now return HTTP 400.
3. **Write the team into the repo**: `AGENTS.md` with commands, ownership and *done means*, then `.agents/agents/{planner,implementer,verifier}.md`, `.agents/rules/`, `.agents/skills/<name>/SKILL.md`. A swarm without written rules re-learns your repository on every run.
4. **The verifier is the part that pays for itself**, and it must be read-only and on a different model: open every cited path, re-run every claimed test, flag every number with no command behind it, and only then post `[accepted]`.
5. **First swarm audits, never edits**: three independent read-only tracks plus a verifier and one ranked summary. In the documented run the verifier caught two wrong claims in one report; the corrected version landed 9m42s later.
6. **Media belongs inside the tool result**: since 2026-11-23 function results accept video, audio and documents, so a subagent can record a bug as an mp4 and the planner watches it — as long as you do not paste the media back as a new user turn.
7. **Same team as code**: `Interactions API` (`previous_interaction_id` so the plan is not resent) and ADK 2.0 workflows — planner, fans out to workers, `JoinNode`, verifier, conditional edge back to the planner on `revise`.

# The team, as files

| File | Job |
|---|---|
| `AGENTS.md` | Commands an agent may run, path ownership, what "done" means, what is never touched |
| `.agents/agents/verifier.md` | Read-only reviewer; `tools`, `model`, `commandExecutionPolicy: sandbox` |
| `.agents/agents/{planner,implementer}.md` | Who splits the job and who executes one brief |
| `.agents/rules/*.md` | Standing corrections |
| `.agents/skills/<name>/SKILL.md` | Reusable method, same folder T3 Code loads |
| `.agents/mcp_config.json`, `hooks.json` | Tools and hooks |

# When to use

1. Setting up a coding agent on a real repository where a wrong claim costs more than a slow run.
2. Writing `AGENTS.md` so briefs inherit ownership and a definition of done instead of being re-explained.
3. Designing a read-only audit before trusting any multi-agent run with write access.
4. Deciding where to spend thinking budget (and where xhigh actively hurts).
5. Giving a shell-capable agent (Claude Code, Codex) Gemini's media and Deep Research tools without adopting Antigravity.

# Caveats

Same genre as its siblings: creator funnel, substack CTA, other people's demos. **The Theo numbers disagree with the other article covering this launch** — both say 5.95× smaller, but here the win is a "48.6 % faster test suite" and there it is "up to 20× faster". One of the two is loose with a number and I cannot tell which.

Everything is dated 2026-11-25 and the facts move fast: model tiers, the ~$19.99 plan, CLI versions, the `thinking_budget` removal. The ADK sketch says itself to check node names against the docs for your version. The "$19.99" and the 1×/2.5×/5×/8.6× cost curve are attributed to third parties (Adam Holter, arguably Philipp Schmid) rather than measured here. The read-only swarm's findings are one run on one site.

The 21 valid / 5 minor / 0 wrong code-review result is Theo's, and it sits next to "10 of 72 claims wrong on architecture questions" — the honest reading is that Neon reviews well and reasons about architecture weakly, which is why the verifier runs on a different model.

---

Related: [[Google Antigravity + Gemini 4 Neon - How To Master Agent Teams in Claude Code KILLER (Full Course)]] · [[AI Agents]] · [[Agent Skills]] · [[Prompt, Context, Harness, Loop, Graph - The Full Agent Stack in One Course]] · [[HarnessTax - How Much Does the Harness Matter for Coding Agents]] · [[How Google engineers build production AI agent loops]] · [[Claude]]
