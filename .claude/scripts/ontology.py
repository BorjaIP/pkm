#!/usr/bin/env python3
"""Validate the concept registry in wiki/ontology.md, and suggest rows still missing.

The registry is hand-written on purpose: a concept row is a claim that *this* note owns
*that* word, and only a human can make that claim true. What a script can do is refuse
to let a broken claim stand.

Checks (exit code 1 if any fail):
  - every owner note exists (resolved by file stem, anywhere in the vault)
  - no alias is claimed by two different concepts
  - every row has a definition and a `YYYY-MM-DD` certification date
  - every `Related` wikilink resolves to a note that exists
  - the file parses: every data row has the same number of cells as its header

Usage (from the repository root):
  python .claude/scripts/ontology.py             # validate
  python .claude/scripts/ontology.py --suggest    # hub notes with no concept row yet
  python .claude/scripts/ontology.py --json       # the registry as JSON on stdout
"""
import json
import re
import sys
from pathlib import Path

from pkmlib import VAULT, iter_pages, read_text, utf8_stdout

REGISTRY = VAULT / "wiki" / "ontology.md"
CELL_SPLIT = re.compile(r"(?<!\\)\|")
LINK = re.compile(r"\[\[([^\]|#]+)")


def parse_rows(text):
    """Rows of every table in the file, as dicts keyed by the lowercased header."""
    rows, header = [], None
    for lineno, line in enumerate(text.split("\n"), 1):
        if not line.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in CELL_SPLIT.split(line)[1:-1]]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if len(cells) != len(header):
            rows.append({"__error__": "line %d has %d cells, header has %d"
                         % (lineno, len(cells), len(header))})
            continue
        row = dict(zip(header, cells))
        row["__line__"] = lineno
        rows.append(row)
    return rows


def note_index():
    """stem (lower) -> relative path, for every markdown file in the vault."""
    idx = {}
    for p in VAULT.rglob("*.md"):
        if ".obsidian" in p.parts or ".git" in p.parts:
            continue
        idx.setdefault(p.stem.lower(), p.relative_to(VAULT).with_suffix("").as_posix())
    return idx


def resolve_owner(raw, idx):
    """'wiki/catalog' -> path; 'Catalog' -> path by stem; '' if unknown."""
    raw = raw.strip().strip("`")
    if not raw:
        return ""
    direct = VAULT / (raw + ".md")
    if direct.exists():
        return direct.relative_to(VAULT).with_suffix("").as_posix()
    return idx.get(raw.split("/")[-1].lower(), "")


def split_aliases(raw):
    return [a.strip().lower() for a in re.split(r",(?![^(]*\))", raw or "") if a.strip()]


def validate(rows):
    idx = note_index()
    problems, seen = [], {}
    concepts = set()
    for row in rows:
        if "__error__" in row:
            problems.append(row["__error__"])
            continue
        concept = row.get("concept", "").strip()
        if not concept:
            problems.append("line %d: row with no concept" % row["__line__"])
            continue
        if concept.lower() in concepts:
            problems.append("line %d: duplicate concept %r" % (row["__line__"], concept))
        concepts.add(concept.lower())
        if not resolve_owner(row.get("owner note", ""), idx):
            problems.append("line %d: owner note %r does not exist"
                            % (row["__line__"], row.get("owner note", "")))
        if not row.get("definition", "").strip():
            problems.append("line %d: %r has no definition" % (row["__line__"], concept))
        cert = row.get("certified", "").strip()
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", cert):
            problems.append("line %d: %r certified %r is not a YYYY-MM-DD date"
                            % (row["__line__"], concept, cert))
        for target in LINK.findall(row.get("related", "")):
            if not resolve_owner(target, idx):
                problems.append("line %d: %r relates to missing note %r"
                                % (row["__line__"], concept, target))
        for alias in split_aliases(row.get("aliases", "")):
            owner = seen.get(alias)
            if owner and owner != concept:
                problems.append("line %d: alias %r claimed by both %r and %r"
                                % (row["__line__"], alias, owner, concept))
            seen[alias] = concept
    return problems, len(concepts), len(seen)


def suggest(rows, limit=30):
    """Hub notes (>=3 inbound links) that no concept row owns yet, most linked first."""
    idx = note_index()
    owned = {resolve_owner(r.get("owner note", ""), idx) for r in rows if "concept" in r}
    inbound, titles = {}, {}
    for page in iter_pages():
        titles[page.name.lower()] = page.rel
        for target in set(page.links()):
            inbound[target.lower()] = inbound.get(target.lower(), 0) + 1
    hubs = sorted(inbound.items(), key=lambda kv: -kv[1])
    out = []
    for name, count in hubs:
        if count < 3:
            break
        rel = titles.get(name)
        if not rel or Path(rel).with_suffix("").as_posix() in owned or rel in owned:
            continue
        out.append((count, rel))
    return out[:limit]


def main():
    utf8_stdout()
    if not REGISTRY.exists():
        print("no registry at %s" % REGISTRY)
        return 1
    rows = parse_rows(read_text(REGISTRY))
    if "--json" in sys.argv:
        print(json.dumps([{k: v for k, v in r.items() if not k.startswith("__")} for r in rows],
                         ensure_ascii=False, indent=1))
        return 0
    if "--suggest" in sys.argv:
        pairs = suggest(rows)
        print("Hub notes with no concept row (%d):" % len(pairs))
        for count, rel in pairs:
            print("  %3d inbound  %s" % (count, rel))
        return 0
    problems, nconcepts, naliases = validate(rows)
    if problems:
        print("ontology.md: %d problem(s)" % len(problems))
        for p in problems:
            print("  - " + p)
        return 1
    print("ontology.md ok: %d concepts, %d aliases" % (nconcepts, naliases))
    return 0


if __name__ == "__main__":
    sys.exit(main())
