---
title: GPRM GitHub Profile Readme Maker
created: Sunday 29th November 2026 02:03
aliases:
  - GPRM
  - github profile builder
tags:
  - web
  - tools
---
- https://gprm.itsvg.in/
- Type: article
- Source: itsvg.in · Vishwa Gaurav

---

# TL;DR

A free, no-code **generator for a GitHub profile README**: fill a form, it emits the Markdown, you paste it into the repository that carries your username (`github.com/<user>/<user>`).

# What it generates

The form covers the pieces that most profile READMEs assemble by hand: social links, a tech-stack picker (300+ options), GitHub stats cards, most-used languages, streak stats, a visitor counter, trophies, random memes and quotes, and donation links. Only the username is mandatory. Output is plain Markdown and HTML, so nothing ties the result to the service.

# Key takeaways

1. **Treat it as a checklist, not a destination.** The value is the list of sections a profile can carry; the generated file is a starting skeleton.
2. **It composes other people's services.** The stats come from `anuraghazra/github-readme-stats`, the streaks from `DenverCoder1/github-readme-streak-stats`, the trophies from `ryo-ma/github-profile-trophy`, the quotes from `PiyushSuthar/github-readme-quotes`. All are free public deployments, so images can blank out or rate-limit.
3. **A profile repo is just a repo.** Name it exactly like the account, keep it public, and the README renders above the pinned repositories.
4. **Link out.** A profile that does not route to a site, a blog or a contact is a dead end; the generator has a social-links section precisely because that is the highest-value part.

# Tools and concepts

| Item | What it is |
|---|---|
| [GPRM](https://gprm.itsvg.in/) | The generator itself, GPL-3.0, source at `VishwaGauravIn/github-profile-readme-maker` |
| [github-readme-stats](https://github.com/anuraghazra/github-readme-stats) | The stats and top-languages cards |
| [github-readme-streak-stats](https://github.com/DenverCoder1/github-readme-streak-stats) | Contribution streak card |
| [github-profile-trophy](https://github.com/ryo-ma/github-profile-trophy) | Trophy row |
| Special repository | `github.com/<user>/<user>`, the repo GitHub renders on the profile page |

# When to use

1. Starting a profile README and wanting the full menu of optional sections before choosing.
2. Auditing an existing profile against what a visitor expects to find in the first screen.
3. Producing a readable Markdown baseline that you then edit by hand, rather than building badges from scratch.

---

Related: [[Hugo]] · [[A technical SEO and GEO prompt for a personal site]]