---
title: How to Get Dangerously Good With AI Agents
created: Monday 7th December 2026 21:10
aliases:
  - dangerously good with agents
  - the setup around the model
  - brain folder
tags:
  - agents
  - prompt-engineering
---
- https://x.com/gregisenberg/article/2128546860163879229
- Type: article
- Source: X · @gregisenberg

---

# TL;DR

Everyone has the same model; the difference is the setup around it. Five assets, each one written down where an agent can read it: **briefs** (what you want), **memory** (what you know), **skills** (how you work), **evals** (how you check) and **taste** (what good is). Then run several agents and put the routine on a schedule.

# Key takeaways

1. **A brief is a handover, not a message.** Goal, context, what done looks like, what to avoid, how to check it, and the line that does the most work: *ask me up to five questions first*, because it finds the gaps in your thinking while they are still cheap.
2. **The best thing to put under "avoid" is what you already tried and rejected.** Otherwise the agent serves you last week's idea again.
3. **Memory is a folder of text files read before every task**, each kept to about one page. If you ever have to tell an agent the same thing twice, something is missing from the folder.
4. **Write skills from a session you already corrected**, never from a blank page: when to use it, the steps, the checks, and every mistake you corrected that day.
5. **Evals are the part everyone skips and the part that decides everything else.** Twenty real cases, a third of them hard, PASS or FAIL instead of a 1-to-5 scale, a judge from a different model, three runs to see the spread, and five cases held back that you never look at.
6. **Then hand the loop to the agent:** it may edit only the skill file, keeps a change only when the pass rate goes up, and logs what it tried. That is the source of compounding.
7. **Your review time is the bottleneck of parallelism,** not the model. Worktrees, one reviewer with a different model, and one summary per batch.

# The brief

```text
Goal: [what I want, and why it matters]
Context: [who this is for, what already exists, files to read first]
Done looks like: [the exact output, the format, the length]
Avoid: [mistakes I've seen before, things I don't want]
Check your work: [how to test it before you show me]

Before you start, ask me up to five questions about anything unclear.
```

Filled in, from the article:

```text
Goal: Write the November investor update. Two investors are deciding on the bridge round this month, so it needs to be clear and accurate.
Context: Read brain/projects/fundraise.md and the last three updates in updates/. The numbers are in metrics/november.csv.
Done looks like: One email under 300 words. Numbers first, then two wins, one problem and one ask.
Avoid: Adjectives about growth. Any number that isn't in the CSV. The "exciting month" opening I rejected last time.
Check your work: Every number matches the CSV. Then read it once as a skeptical investor and tell me what they'd push back on.

Before you start, ask me up to five questions about anything unclear.
```

Two habits around it: dictate the brief instead of typing it (two minutes of speech carry the context a one-line prompt lost), and when the result fails, fix the brief and re-run rather than editing the output by hand.

# The memory folder

```text
brain/
  AGENTS.md: the rules (read these files first, never overwrite, always add the date)
  me.md: who I am, how I make decisions, what I care about
  voice.md: how I write, with examples I love and examples I hate
  facts.md: true things about me and the company that agents may say
  decisions.md: what I decided, when, and why
  people/: one page per person I work with
  projects/: one page per project (the goal, the status, what we've tried)
```

```text
Before any task, read me.md, voice.md and facts.md.
If the task names a person or a project, read their page too.
Never delete anything in this folder. Add new facts with today's date.
If two files disagree, tell me and ask which one is right.
If you're unsure whether something is true, ask me instead of guessing.
```

Fill it by talking: an interview prompt, or twenty minutes answering aloud while the agent sorts it into the right files. Then close every task with the same request:

```text
Before you finish, update the brain. What did you learn about me, this project or this person that you'd want to know next time? Add it to the right file with today's date. If something in there is now wrong, fix it and say what changed.
```

And when a session gets long, the handoff that makes a fresh session possible:

```text
We're going to continue this in a new session. Write handoff.md with:
- what we decided, and why
- what's finished and what's left
- the files that matter
- what we tried that didn't work
Keep it under one page.
```

# Skills

```text
Turn what we just did into a skill. Include:
- when to use it
- the steps, in order
- the checks to run before calling it finished
- every mistake I corrected you on today
Keep it to one page and save it as skills/[name]/SKILL.md.
```

```text
---
name: weekly-update
description: Write the weekly team update. Use when I ask for "the weekly update" or "Friday's update".
---
1. Read projects/ for anything that changed this week.
2. Pull the numbers from metrics/this-week.csv. Never estimate a number, because people forward this email.
3. Write it in this order: numbers, wins, problems, what I need.
4. Keep it under 250 words and follow voice.md.

Before you finish:
- Every number matches the CSV.
- No sentence starts with "Excited to share".

Mistakes to avoid:
- Nov 14: listed a deal as closed when it was only verbal. Count signed deals only.
- Nov 21: used last week's CSV. Check the date on the file first.
```

Three details that decide whether the skill works: the `description` line is the trigger (write it with the words you say out loud), a rule with its reason survives a situation you did not anticipate, and a folder with three examples beats another paragraph of rules. The test for "done": open a fresh session with no history, ask for the work, and see whether the skill alone is enough. Context you have to add in chat belongs in the file.

# Evals

Twenty real cases, each a folder with `input.md`, `great.md` and `notes.md`; at least a third difficult, including ones where the agent failed before.

```text
You are grading [type of work].
Here is the input, the output, and an example of a great answer.

Answer each question with PASS or FAIL and one sentence of reasoning:
1. Is every fact and number correct?
2. Does it follow voice.md?
3. Does it avoid [the failure I see most often]?
4. Would I send this without editing it?

Be strict. If you're unsure, it's a FAIL.
```

Then the loop that lets the setup improve without you:

```text
Your job is to improve skills/weekly-update/SKILL.md.
That is the only file you may edit. Never touch the cases or the grader.

Repeat this up to 20 times:
1. Run the eval and record the pass rate.
2. Read the failures and pick the most common one.
3. Make one small change to the skill that should fix it.
4. Run the eval again. If the pass rate went up, commit the change. If it didn't, undo it.
5. Add a line to evals/weekly-update/log.md saying what you tried and what happened.

Stop early if the pass rate reaches 95 percent. Then run the five held-back cases once and report the result.
```

The narrowness is the point: one file it may edit, one number to move, one change at a time. Block the cases and the grader, or the agent will make the test easier instead of the skill better. And the held-back cases are what tell you whether it improved or memorised your examples.

# Taste and agency

`taste.md` gets good through rejections: every time you reject something, one sentence on why. Five things you love, five you cannot stand, always, never, and the bar ("I'd put my name on this and send it to someone I respect"). Then the editor pass uses it to give a verdict instead of rewriting.

Agency is a list of everything that annoys you at work, with the most expensive annoyance turned into a build every week, and a standing refusal to accept "this can't be done" without three alternative routes.

# More than one agent

`git worktree add ../myapp-bug-412 -b bug-412` per task, a reviewer on a different lab's model, and one summary to you. The tasks that parallelise well are the ones with a clear finish line and an eval behind them; the fuzzy, judgement-heavy task stays with you.

```text
Read brain/AGENTS.md and the three briefs in briefs/today/.
Start one agent per brief, each in its own worktree.
When an agent finishes, run the matching eval and the taste review.
Send me one summary: what shipped, what failed, and what needs my decision.
Do not ask me anything until all three are finished or stuck.
```

The question before buying more capacity: are your agents waiting on the limit, or waiting on you? If they are waiting on you, another subscription changes nothing and better briefs do.

# The nightly review

```text
Every night at 11, read today's sessions.
List every correction I made, anything I had to ask for twice, and any job I did more than once.
For each one, propose an exact change to a memory file or a skill.
Put the proposals in brain/proposed/[date].md. Do not change the real files. I'll approve them in the morning.
```

Two rules with teeth once agents can act alone: credentials live in the vault or the password manager, never in a chat; and anything irreversible gets an "ask me first" line. Keep each new routine in draft mode for two weeks and let it send only after ten consecutive drafts you agreed with.

# Where this lands in my own vault

The same five assets already exist here under different names, which is why the article reads less like advice and more like a map of gaps: the brief is the task description, the memory is the private wiki with its catalog and briefs, skills live in the skills folder, evals exist for the retrieval router and for the planners, and `taste.md` is the one asset with no file of its own.

# Caveats

- "Better than 99.9% of people" and the seven-part framing are marketing around a genuinely good checklist; the parts stand on their own without the claim.
- The Grok Bot mapping (bot description, bot memory, routines, group chats) is the author's, and the memory asymmetry he names is real: skills are shared between bots, memory is per bot.
- Model and price mentions ("a couple of hundred dollars per seat") are of December 2026.
- The article also ships a single mega-prompt that sets the whole thing up in eight steps; it is useful, but it installs a folder structure, so it is not reproduced here as text.

# When to use

1. Writing a task for an agent that has no history: the six-line brief, and ask for the plan before the work.
2. Starting a project that will be repeated: write the skill from the first corrected session, not from a blank page.
3. Deciding whether a change to a prompt or a skill helped: the eval, the spread over three runs, the held-back cases.
4. Setting up parallelism: worktrees, a different-model reviewer, one summary.
5. Finding a gap in an existing setup: which of the five assets has no file.

---

Related: [[AI Agents]] · [[Prompt, Context, Harness, Loop, Graph - The Full Agent Stack in One Course]] · [[Agent Skills]] · [[Claude Token Usage - How to Get 3x More From Every Limit (15 Fixes From Anthropic Engineers)]]