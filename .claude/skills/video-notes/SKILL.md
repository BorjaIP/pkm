---
name: video-notes
description: Turn a YouTube link into a timestamped vault note.
version: 1.0.0
author: Borja Irigoyen, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [pkm, video, youtube, notes, transcripts]
    related_skills: [web-summarizer, second-brain-retrieval, pkm-lint]
---

# Video notes

Turn a talk into an atom of the vault: one note in `articles/videos/<slug>.md` where **every
section carries the minute of the video**, so any claim can be traced back, quoted and linked from
`[[Testing]]` or `[[Agent Skills]]` like any other note.

The point is not the summary. The point is that the summary is *anchored*: a paragraph without its
`MM:SS` cannot be verified later, cannot be cited, and ages into an opinion.

## When to use

- Borja sends a YouTube link (or an X post that links one) and says "resume esto", "sácame las
  ideas", "guárdalo", "hazme una nota".
- He says "apunta este vídeo", "nota de vídeo", "resumen del vídeo", "charla de…".
- An existing video note must be refreshed because the video was re-uploaded or the note was a stub.
- Not for: a link he only wants stored → add it inline to a hub note. Not for a 2-minute clip with
  no content → say so and skip the note.

## What it writes

| File | Published | Holds |
|---|---|---|
| `pkm/articles/videos/<slug>.md` | yes | link, speaker, TL;DR, summary, chapters with `MM:SS`, takeaways, short quotes, caveats, `Related` wikilinks |
| `pkm/private/videos/transcripts/<video_id>.md` | **never** | the verbatim caption track, one line per cue, for re-summarising later |

The transcript is the publisher's words: it stays outside the published tree, always.

## Step 0 — look before writing

```bash
ls pkm/articles/videos/
grep -ril "<video id or title words>" pkm/articles/videos pkm/private/videos 2>/dev/null
```

One note per video, updated in place. A second note for the same talk is the failure mode this
vault punishes hardest; if the transcript already exists the script will refuse to overwrite it.

## Step 1 — fetch the transcript

From the repository root:

```bash
python3 .claude/scripts/video_note.py "https://www.youtube.com/watch?v=VIDEO_ID"
python3 .claude/scripts/video_note.py URL --chunk 180     # longer windows, fewer chapters
python3 .claude/scripts/video_note.py URL --json          # machine-readable
```

It prints the video in fixed windows with the clock in front of each one, and stores the transcript
privately (skip with `--no-store`, overwrite with `--force`). No audio download, no Whisper, no
server, no index: captions already carry the timestamps, and they are free.

If it exits with "no transcript available", the fallback is audio plus Whisper:

```bash
yt-dlp -f bestaudio -x --audio-format m4a -o "/tmp/%(id)s.%(ext)s" "URL"
faster-whisper /tmp/VIDEO.m4a --model base --language en --output_format srt
```

Then read the SRT instead of the script's windows. Do not retry a blocked or age-restricted video
in a loop; report it.

## Step 2 — write the chapters

Read the windows and cut the talk where it actually turns, not where the window ends. Copy the
timestamp of the first sentence that belongs to the section.

- **Format**: `**6:56 — A sentence that states the claim.**` followed by 1-3 sentences of what was
  said, in your words. Bold label, no bullet, blank line between chapters.
- **Summarise, never transcribe.** Three sentences per chapter is the target; a chapter that copies
  the caption text is a bug.
- **Chapters follow the talk**: a chapter may span two windows, and two chapters may sit in one
  window. One chapter per 150 s window is scaffolding, not a format.
- **Every chapter needs a timestamp.** No timestamp, no chapter.
- **Fix the names the captions break.** Auto captions mangle speakers and products ("Potato" for
  Poteto, "Grokbot"/"Graph Bot"/"Grabot" for Grok Bot, "SpaceX SI"). Correct them from the page
  card, the channel or the surrounding context, and say in `Caveats` that the captions are
  automatic.
- **Numbers keep their precision**: "11,000 PRs in a month", "0.5 % revert rate", "227
  contributors". If the caption is unclear, do not round it into something the speaker did not say.
- **Quotes**: at most five, each under ~20 words, with meaning intact. No long verbatim passages.
- **Caveats are mandatory** when the talk makes claims about its own organisation (a case study is
  not evidence of how the world works), when a figure comes from a slide you cannot see, or when
  the tool/paper mentioned is internal and unverifiable.

Then fill, in this order: `TL;DR` (three lines, the argument not the topic), `Summary` (two short
paragraphs), `Key takeaways` (5-7 numbered, each one actionable), `Quotes`, `Caveats`, `Related`.

## Step 3 — frontmatter, tags and links

```yaml
---
title: <Talk title> — <Speaker>
created: Tuesday 8th December 2026 23:37      # dddd Do MMMM YYYY HH:mm
aliases:
  - <Speaker> talk
  - <short handle>
tags:
  - video
  - <topic tags the vault already uses>
---
- Type: talk | conference | tutorial | interview | demo | podcast
- Source: https://www.youtube.com/watch?v=VIDEO_ID
- Speaker: <name>, <role at org>
- Found via: <the post or note that surfaced it, if any>
- Duration: 17:16
```

- Reuse existing tags (`grep -h '^  - ' pkm/notes/*.md | sort | uniq -c | sort -rn | head -40`)
  before inventing one; a new tag is a decision worth reporting.
- `Related` links only to notes that exist. The usual suspects are `[[Testing]]`,
  `[[Software Architecture]]`, `[[Architecture Patterns]]`, `[[Agent Skills]]`, `[[AI Agents]]`,
  `[[Pipelines]]`, `[[CI-Cd]]` — check with `ls pkm/notes | grep -i <word>` first.
- **Never** wikilink the private transcript from the public note: `privacy_check.py` fails on a
  public→private link, and it is right to.
- Add the note to its hub by hand, in the hub's own section (`## Videos` under `## Articles` in
  `notes/Testing.md`, for example). One line, with what the talk argues, not just its title.

## Step 4 — verify

```bash
cd /home/bis/pkm
python3 .claude/scripts/lint.py | grep -E '<slug>|videos/'      # frontmatter, links, catalog
python3 .claude/scripts/catalog.py                              # only if a page was added
python3 .claude/scripts/privacy_check.py                        # public ↔ private boundary
```

Then re-read the note once: every chapter has a timestamp, the order is chronological, no caption
artefacts survived, and every `Related` target exists. Report the video id, the duration, the
number of chapters and the transcript path when you finish.

## Cost

Measured on a 17-minute talk (2,848 words): transcript ≈ 3.8 k tokens in, 7 windows ≈ 4 k in /
1.5 k out for the chapters, ~2 k / 0.5 k for TL;DR and takeaways — **~10 k tokens, 0.002-0.01 $** with
any flash-class model. A hundred videos a month stays under a euro.

The alternative, uploading the video to a multimodal model, costs about 300 tokens per second of
video at default resolution (≈ 306 k tokens for that talk, 0.03-0.09 $) and only pays off when the
slides carry the content and the audio does not. Captions first, always.

## Pitfalls

- **Captions exist in another language only.** Pass `--lang es,en`; if the track is a translation,
  say which language the note is based on.
- **The caption track is missing.** Fallback to Whisper as above; the note is still worth writing,
  but mark it in `Caveats` (whisper can mishear technical terms).
- **YouTube blocks the request** (`IpBlocked`, `RequestBlocked`): stop, report, do not hammer it.
- **The talk is a product demo.** Keep the marketing out of the takeaways; record what was shown,
  not what was promised, and say where the claim came from.
- **Do not publish the transcript**, and do not paste more than a couple of lines of it into the
  public note.
- **Never commit `pkm/`** on your own initiative (see `AGENTS.md`). Lilith commits through
  `pkm-sync.sh`; other agents leave it to Obsidian.

## Reference

- Script: `.claude/scripts/video_note.py`
- Template: `pkm/templates/Video.md`
- Decisions, prior art and the cost table: `pkm/private/videos/pipeline.md`
- First note produced this way: `pkm/articles/videos/all-code-is-slop-except-mine.md`
