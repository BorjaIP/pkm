---
title: Grok Bot - The Ultimate Guide (From Your First Bot to a Team That Works While You Sleep)
created: Monday 7th December 2026 18:30
aliases:
  - grok bot guide
  - four line first message
tags:
  - agents
  - automation
---
- https://x.com/distortgeekin/article/2119769643749396581
- Type: article
- Source: X · @distortgeekin

---

# TL;DR

A Grok Bot is an agent with its own cloud computer, its own memory and a schedule, and the difference between it being useful and being a chatbot with a nicer sidebar is **the first message**: the job, the sources, the approval line and "remember this". Everything after that is skills, routines and a line it never crosses.

# Key takeaways

1. **One bot, one job.** Split a bot when its memory starts holding two jobs, not when it gets busy; a bot that runs the inbox and the weekly report mixes the rules for both.
2. **The first message has four parts, and most bad bots are missing one.** No job means it does whatever the last message said; no sources means it guesses; no approval line means it asks about everything or about nothing; no "remember" means you repeat yourself every morning.
3. **Do the task once by hand, save it as a skill, put the skill on a routine.** A skill says when to use it, what it needs, the steps, how to check the result and what needs approval. The routine only decides when.
4. **Only your own messages are instructions.** Text on a web page is not an order, and that holds for every agent, not just this one.
5. **Every run, reply and bot-to-bot message spends usage.** An hourly schedule or a busy channel can burn a week of limit in a day, and three forgotten bots ate 71% of the author's.

# The first message

The author's four-line template, which is the whole artifact worth keeping:

| Line | What it does | Example |
|---|---|---|
| Job | One job, with a schedule | Every weekday at 8:00, read the last 24h of inbox and sort into urgent, needs a reply, FYI |
| Sources | Where to look, so it does not guess | Gmail and Google Calendar |
| Approval line | What it may do alone and what it must ask | Draft replies for urgent threads, never send without asking |
| Remember | Turns the message into standing rules | Remember all of this as your standing rules |

The check he gives for a routine before trusting it, straight from the vendor docs: which bot owns it, the schedule and time zone, where the input comes from, what the result should look like, what needs approval, and what happens when a source is missing.

# The five ask-first rules

| Rule | Why day one |
|---|---|
| Sending an email or a message | Anything said as you is said in your name |
| Any payment, purchase or subscription | A card saved in the vault pays without asking again |
| Deleting files, mail or calendar events | The only category with no undo |
| Posting anything public | Same as the first, with a wider audience |
| Creating or changing a routine | An unattended job is a standing order |

Two structural facts behind them: a bot acts **as you**, so every action traces back to you and there is no bot account to blame; and bots **share one computer**, so signing in through one signs in the rest.

# Where the usage goes

Every routine run, every reply including group chats, every message between bots and every Test press. The fixes are the usual ones: narrow triggers ("when an account on my list posts", never "every new message"), read only what is new since the last run, keep last week's numbers instead of rebuilding them, pause what you forgot, and ask the primary bot once a week which bot spent the most.

# Caveats

- Everything here is xAI's product with xAI's vocabulary: Vault, Secure Form, Auto Review, Cursor cloud agents. The mechanics described are the vendor's, not measured here.
- Phone calls are US numbers only and went live in early November 2026; the examples are the author's.
- The "12 bots" and the 71% figure are one person's setup, not a benchmark.
- The 12 jobs and the three team recipes are a menu, not evidence: the guidance that matters is the shape they share, the bot prepares and a human decides.

# When to use

1. Designing a scheduled agent: the four-line first message is a checklist that catches the four ways an unattended job goes wrong.
2. Writing an approval policy: the five ask-first rules and the "Ask first wins on conflict" rule.
3. Explaining why an agent consuming the same account as you is a different risk class from a chatbot.

---

Related: [[AI Agents]] · [[Prompt Engineering]] · [[Grok Bot Agents - How to Automate Your Life in 10 Steps (Full Tutorial)]] · [[Claude Token Usage - How to Get 3x More From Every Limit (15 Fixes From Anthropic Engineers)]]