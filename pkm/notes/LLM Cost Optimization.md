---
title: LLM Cost Optimization
created: Monday 28th December 2026 12:15
aliases:
  - LLM cost
  - Batch API
  - Message Batches API
  - Advisor tool
tags:
  - llm
  - agents
  - cost
  - co-anthropic
part_of:
  - "[[LLM]]"
---

How to spend less on LLM calls without losing quality: which technique fits which kind of work. The short version: use **batches** for many independent requests nobody is waiting for, use **caching** for agents, and run **plain code** wherever no judgment is needed.

# Which technique fits

| Work | Best lever | Why |
|---|---|---|
| Hundreds of independent items (classify, extract, summarize, score) | Batch processing | Half price, and nobody waits |
| Offline evaluations of a prompt or a model | Batch processing | Many single requests with a shared prefix |
| One-off backfill over a large backlog | Batch processing | Large volume and no deadline |
| Agent loop (read, decide, act, repeat) | Prompt caching, fewer turns, fewer runs | Each step needs the previous answer |
| Scheduled agent that often finds nothing to do | Check with code first, start the agent only if there is work | An empty run costs nothing |
| Agent that fails on hard decisions | More effort or a stronger model, then a fixed review step | More predictable than an optional consultation |
| A person waiting for the answer | Normal requests | Batches have no latency guarantee |

# Prompt caching

[Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) lets the API reuse the start of a prompt it has just processed. An agent resends its whole conversation on every step, so this is the first lever to turn on. It does not change the answer.

| Token | Price against normal input |
|---|---|
| Cache write, 5 minutes | 1.25 times |
| Cache write, 1 hour | 2 times |
| Cache read, most models | 0.1 times |
| Cache read, Sonnet and Opus 5.5 and 5.6 | 0.05 times |
| Cache read, Fable 5.1 and 5.2 | 0.025 times |

- **It matches exact prefixes**, in the order tools, system, messages. A change invalidates everything after it.
- **Put stable content first** and what changes (dates, ids, the question) last. A timestamp at the top breaks the cache on every call.
- **The 5 minutes count from the start of the last request that used the entry**, and each use renews them for free.
- **What breaks it:** changing tools, model, system prompt or, on some models, the effort level in the middle of a conversation.
- **Minimum size:** 512 tokens on recent models, up to 4,096 on older ones. Below it, nothing is cached and there is no error.
- **Parallel requests:** wait for the first response to start before sending the rest, or each one pays for its own write.
- **Isolation:** caches are not shared between organizations, nor between workspaces on the Claude API.

## Is it working?

Hit rate = `cache_read / (cache_read + cache_creation + input)`. Anthropic [reports](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence#cache-repeated-context) a median of 84% for agent loops, and 94% or more for the best 10%. Below about 80%, look for what is breaking it.

## 5 minutes or 1 hour?

The 1-hour cache makes **every** write 60% more expensive, so it only pays when pauses are common. Anthropic's rule: about 1 turn in 20 comes after a pause of 5 to 60 minutes. That fits a person who comes back to a chat. It rarely fits an unattended agent, whose steps are seconds apart.

[Claude Code](https://code.claude.com/docs/en/prompt-caching) handles caching by itself. With an API key it uses 5 minutes, and `CLAUDE_CODE_PROMPT_CACHE_TTL=1h` changes it for the main conversation.

# Batch processing

The [Message Batches API](https://platform.claude.com/docs/en/build-with-claude/batch-processing) takes many requests at once and returns the results later at **50% of the normal price**, for input and output.

- **Size:** up to 100,000 requests or 256 MB per batch.
- **Time:** most batches end within 1 hour. The limit is 24 hours, and what was not processed by then expires without being billed.
- **Results:** kept for 29 days and returned in any order, so match them by `custom_id`.
- **Limits:** separate from the normal rate limits.
- **Caching:** its discount adds to the batch discount, but hits are best effort (30% to 98%). The docs suggest the 1-hour cache for shared context.
- **Not supported:** streaming, fast mode and server-side fallbacks. It is not eligible for zero data retention.

## Why an agent does not fit

Server tools (web search, code execution, MCP connectors) run inside a batch. **Your own tools do not**: when the model asks for one, the request ends and your code must send another one with the result. Every step becomes a new batch.

Thirty steps with a 10-minute wait each take 5 hours. With a 1-hour wait, 30 hours.

## How to make a scheduled agent batchable

Split the job so that only the independent part goes through the batch:

1. **Collect, with code.** Gather the items and write one self-contained prompt per item, with everything the model needs.
2. **Submit the batch.** Same instructions first in every request, for caching. Ask for structured output.
3. **Collect the results in a later run.** Match by `custom_id`, validate, and retry what failed or expired.
4. **Act.** Code, or one short agent run, combines the results and does the writes.

For a report due on Monday at 09:00, submit on Sunday night and collect in the morning. Keep a fallback to normal requests for what has not finished.

It is worth building when these are true:

- There are hundreds of items, or the batchable part costs enough to pay for the extra moving parts.
- One item does not depend on another.
- The prompt can hold all the context, with no tools of your own.
- A delay of up to a day is acceptable.

# Advisor tool

The [advisor tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool) lets a cheaper model (the executor) ask a stronger one (the advisor) for guidance in the middle of a task. The executor decides when to ask. The advisor reads the conversation and answers with a short plan, billed at its own price.

Anthropic's [measurements](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence#advisor-strategy-escalate-hard-decisions) are modest on recent models:

| Test | Quality | Cost | Consultations |
|---|---|---|---|
| Coding, Opus 5.5 with a Fable 5.1 advisor | +1.7 points, close to noise | about 2.1 times | about 1.4 per attempt |
| Science questions, Sonnet 5.5 with an Opus 5.5 advisor | Same | +25% | None in 198 questions |
| Chart reading, Opus 5.5 with a Fable 5.1 advisor | 7 points lower | About the same | 1 in 300 tasks |

- It only helps when the executor asks, and some recent models almost never do.
- It helped an older, weaker setup more: Sonnet 5 at low effort gained 23 points on one coding benchmark.
- [Claude Code](https://code.claude.com/docs/en/advisor) deprecates its advisor and turns it off in January 2027. In the API it is still in beta.

# Agents that cannot finish

An agent that is not allowed to stop is the most expensive bug, because every attempt sends the whole conversation again.

- **Stop hooks** that hold an agent until the checks pass only suit agents that can fix the code. A read-only agent, such as a reviewer, will loop.
- **Limit the attempts**, and alert on runs with many turns that did nothing.
- **Look for calls nobody asked for.** Claude Code guesses the user's next message after a turn. In unattended runs, `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false` turns it off.
- **Check the price table.** A client that does not know a new model may price it like an older one, so compare with the gateway.

# Checklist before optimizing

1. Measure the cost per job, not only the total. One job often dominates.
2. Separate steady cost from one-off cost. A finished backfill needs no optimization.
3. Ask whether the run needs a model at all.
4. Reduce how often it runs, and the turns in each run.
5. Only then look at batches or a different model.

# Gateways

[LiteLLM](https://docs.litellm.ai/docs/pass_through/anthropic_completion) passes Anthropic batches through and tracks their cost. Fixes in [July](https://github.com/BerriAI/litellm/pull/32307) and [August 2026](https://github.com/BerriAI/litellm/pull/36468) corrected batches recorded at $0 and cost assigned to the wrong key, so check the version first.

# Related

- [[Claude]]
- [[AI Agents]]
- [[Prompt Engineering]]
- [[LLM Code Review]]
