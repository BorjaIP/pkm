#!/usr/bin/env python3
"""Turn a YouTube link into the raw material for a video note in the vault.

The note itself is written by the agent; this script does only the part that must be exact:
fetch the caption track, keep the timestamps, store the transcript outside the published tree and
print the video in fixed windows so the agent can write one chapter per window without re-reading
the whole thing.

    python3 .claude/scripts/video_note.py "https://www.youtube.com/watch?v=VIDEO_ID"
    python3 .claude/scripts/video_note.py URL --chunk 180 --lang en,es

Options that matter:
  --chunk SECONDS   size of the window printed for summarising (default 150)
  --no-store        do not write the private transcript note, only print
  --json            machine-readable output

The transcript goes to `pkm/private/videos/transcripts/<id>.md` because it is the publisher's
words, not ours: it must never land under `notes/` or `articles/`, which are published.

Requires `youtube-transcript-api` (already installed for the media skill). No LLM call, no audio
download, no Whisper: captions are free and carry the timestamps the note needs.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
VAULT = REPO / "pkm"
TRANSCRIPTS = VAULT / "private" / "videos" / "transcripts"


def video_id(url: str) -> str:
    patterns = (
        r"(?:v=|/v/|youtu\.be/|/embed/|/shorts/|/live/)([A-Za-z0-9_-]{11})",
        r"^([A-Za-z0-9_-]{11})$",
    )
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    raise SystemExit(f"no video id in {url!r}")


def clock(seconds: float) -> str:
    total = int(seconds)
    hours, rest = divmod(total, 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}" if hours else f"{minutes}:{secs:02d}"


def fetch(vid: str, languages: list[str]):
    from youtube_transcript_api import YouTubeTranscriptApi

    api = YouTubeTranscriptApi()
    try:
        fetched = api.fetch(vid, languages=languages)
    except Exception as first:
        try:  # a video may only carry a translation of its track
            transcript_list = api.list(vid)
            track = next(iter(transcript_list))
            fetched = track.fetch()
        except Exception:
            raise SystemExit(f"no transcript available for {vid}: {first}")
    return [(float(s.start), s.text.strip()) for s in fetched if s.text and s.text.strip()]


def windows(cues, size: int):
    """Group caption cues into fixed windows, keeping the first timestamp of each."""
    out, start, buf = [], None, []
    for start_time, text in cues:
        if start is None:
            start = start_time
        if start_time - start >= size and buf:
            out.append((start, buf))
            start, buf = start_time, []
        buf.append(text)
    if buf:
        out.append((start, buf))
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--chunk", type=int, default=150)
    parser.add_argument("--lang", default="en,en-US,en-GB,es")
    parser.add_argument("--no-store", action="store_true", help="print only, write nothing")
    parser.add_argument("--force", action="store_true", help="overwrite an existing transcript")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    vid = video_id(args.url)
    cues = fetch(vid, [lang.strip() for lang in args.lang.split(",") if lang.strip()])
    duration = cues[-1][0] if cues else 0
    words = sum(len(text.split()) for _, text in cues)
    groups = windows(cues, args.chunk)

    stored = None
    target = TRANSCRIPTS / f"{vid}.md"
    if not args.no_store and target.exists() and not args.force:
        target = None
    if not args.no_store and target is not None:
        TRANSCRIPTS.mkdir(parents=True, exist_ok=True)
        body = "\n".join(f"{clock(t)} {text}" for t, text in cues)
        target.write_text(
            "---\n"
            f"title: Transcript — {vid}\n"
            f"created: {__import__('datetime').datetime.now().strftime('%A %-d %B %Y %H:%M')}\n"
            f"aliases:\n  - {vid} transcript\ntags:\n  - video\n  - transcript\n---\n"
            f"- Video: https://www.youtube.com/watch?v={vid}\n"
            f"- Captions: auto-generated, {len(cues)} cues\n"
            f"- Duration: {clock(duration)}\n\n"
            "> Automatic captions, one line per cue. Timestamps are the video clock.\n"
            "> Do not quote this file verbatim in a public note.\n\n```\n" + body + "\n```\n",
            encoding="utf-8",
        )
        stored = target

    if args.json:
        print(json.dumps({
            "video_id": vid, "duration": clock(duration), "cues": len(cues),
            "words": words, "tokens_estimate": round(words * 1.35),
            "windows": [{"at": clock(t), "text": " ".join(buf)} for t, buf in groups],
            "transcript": str(stored) if stored else None,
        }, ensure_ascii=False))
        return 0

    print(f"video      {vid}")
    print(f"duration   {clock(duration)}  ·  {len(cues)} cues  ·  {words} words  ·  ~{round(words * 1.35)} tokens")
    if stored:
        print(f"transcript {stored.relative_to(REPO)}")
    print(f"windows    {len(groups)} of {args.chunk}s\n")
    for at, buf in groups:
        text = " ".join(buf)
        print(f"[{clock(at)}] {text}\n")
    print("Write one chapter per window in the note, keep the timestamp, and summarise what was "
          "said rather than transcribing it. The raw text stays in the private transcript.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
