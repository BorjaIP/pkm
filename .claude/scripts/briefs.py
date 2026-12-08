#!/usr/bin/env python3
"""Write one fifteen-line brief per concept, so answering costs 300 tokens, not 3,000.

The owner note is still the authority; a brief is its table of contents, its TL;DR and its
relations, nothing more. Each brief records the content hash of the note it was built from,
so `--build` only rewrites what actually changed and `--check` can fail when it lags.

Living under `wiki/briefs/` (not Git, not published, excluded from the search index, and
rebuilt from the registry) keeps them derived state: delete the folder and nothing is lost.

Usage (from the repository root):
  python3 .claude/scripts/briefs.py --build        # refresh what changed
  python3 .claude/scripts/briefs.py --check        # exit 1 if any brief lags its note
  python3 .claude/scripts/briefs.py --list         # concept -> brief path
"""
import argparse
import hashlib
import os
import re
import sys
import unicodedata
from pathlib import Path

from pkmlib import VAULT, Page, utf8_stdout

BRIEFS = Path("wiki") / "briefs"
H2 = re.compile(r"^##\s+(.+?)\s*$", re.M)
MAX_SECTIONS = 8


def concept_slug(concept):
    """Filename-safe concept name: 'Architecture Patterns' -> 'architecture-patterns'."""
    folded = unicodedata.normalize("NFKD", concept)
    folded = "".join(ch for ch in folded if not unicodedata.combining(ch)).lower()
    slug = re.sub(r"[^a-z0-9]+", "-", folded).strip("-")
    return slug or "concept"


def brief_path(concept, out_dir=None):
    # `concept-` keeps the stem unique: a brief called `kubernetes.md` would shadow
    # `[[Kubernetes]]` for every wikilink resolver, including the privacy check.
    return Path(out_dir or (VAULT / BRIEFS)) / ("concept-" + concept_slug(concept) + ".md")


def excerpt(text, limit=300):
    text = re.sub(r"\s+", " ", text or "").strip()
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(" ,;:-") + "…"


def first_paragraph(body):
    """The prose after the title, before the first heading: the note's own summary."""
    for block in re.split(r"\n\s*\n", body or ""):
        text = block.strip()
        if not text or text.startswith(("#", "|", "!", "```", ">", "-", "*", "1.", "<")):
            continue
        return excerpt(text.replace("\n", " "))
    return ""


def render_brief(concept, aliases, owner_rel, page, related=()):
    """The brief text. Pure function of its inputs, so a test can pin it down."""
    stem = Path(owner_rel).with_suffix("").as_posix().split("/")[-1]
    sections = [heading for heading in H2.findall(page.body or "") if heading][:MAX_SECTIONS]
    lines = [
        "---",
        "title: Brief — %s" % concept,
        "concept: %s" % concept,
        "owner: %s" % owner_rel,
        "source_hash: %s" % page.source_hash,
        "aliases: [%s]" % ", ".join(aliases),
        "tags: [%s]" % ", ".join(page.tags),
        "---",
        "**Owner:** [[%s]] · `%s`" % (stem, owner_rel),
    ]
    summary = first_paragraph(page.body) or excerpt(page.body)
    if summary:
        lines += ["", summary]
    if sections:
        lines += ["", "## Where it is covered"] + ["- %s" % heading for heading in sections]
    if related:
        lines += ["", "## Related"] + ["- [[%s]]" % Path(rel).with_suffix("").as_posix().split("/")[-1]
                                       for rel in related]
    return "\n".join(lines).rstrip() + "\n"


def brief_is_current(path, page):
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        return False
    match = re.search(r"^source_hash:\s*(\S+)$", text, re.M)
    return bool(match and match.group(1) == page.source_hash)


def write_brief(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    staging = path.with_name(".tmp-" + hashlib.sha1(text.encode("utf-8")).hexdigest()[:12])
    staging.write_text(text, encoding="utf-8")
    os.replace(staging, path)


def build(concepts, out_dir=None, force=False):
    """Return (written, skipped, missing) counts."""
    written = skipped = 0
    missing = []
    for concept in concepts:
        owner_rel = concept.get("owner")
        if not owner_rel:
            continue
        owner = VAULT / (owner_rel if owner_rel.endswith(".md") else owner_rel + ".md")
        if not owner.exists():
            missing.append(owner_rel)
            continue
        page = Page(owner)
        target = brief_path(concept["concept"], out_dir)
        if not force and brief_is_current(target, page):
            skipped += 1
            continue
        write_brief(target, render_brief(concept["concept"], concept.get("aliases", []),
                                         page.rel, page, concept.get("related", [])))
        written += 1
    return written, skipped, missing


def stale(concepts, out_dir=None):
    """Concepts whose brief is missing or lags its owner note."""
    behind = []
    for concept in concepts:
        owner_rel = concept.get("owner")
        if not owner_rel:
            continue
        owner = VAULT / (owner_rel if owner_rel.endswith(".md") else owner_rel + ".md")
        if not owner.exists():
            continue
        if not brief_is_current(brief_path(concept["concept"], out_dir), Page(owner)):
            behind.append(concept["concept"])
    return behind


def main(argv=None):
    utf8_stdout()
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--build", action="store_true", help="write or refresh briefs")
    action.add_argument("--check", action="store_true", help="exit 1 when a brief lags its note")
    action.add_argument("--list", action="store_true", help="concept -> brief path")
    parser.add_argument("--out", type=Path, help="output folder (default: <vault>/wiki/briefs)")
    parser.add_argument("--force", action="store_true", help="rewrite every brief")
    args = parser.parse_args(argv)

    from answerable import load_registry
    concepts = load_registry()
    if args.list:
        for concept in concepts:
            print("%-40s %s" % (concept["concept"], brief_path(concept["concept"], args.out)))
        return 0
    if args.check:
        behind = stale(concepts, args.out)
        if behind:
            print("stale briefs (%d): %s" % (len(behind), ", ".join(behind[:10])))
            return 1
        print("all %d briefs match their owner notes" % len(concepts))
        return 0
    written, skipped, missing = build(concepts, args.out, force=args.force)
    print("briefs: %d written, %d unchanged, %d owner notes missing"
          % (written, skipped, len(missing)))
    return 0


if __name__ == "__main__":
    sys.exit(main())