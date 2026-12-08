#!/usr/bin/env python3
"""Build and query a lock-free, plain-file BM25 index for the vault.

The index is derived state under ``wiki/.index``. Each build is written to a unique
immutable generation; a single atomic manifest replacement makes it visible to readers.
No database or shared writer lock is used.

Usage (from the repository root):
  python3 .claude/scripts/index.py --build
  python3 .claude/scripts/index.py --query "dataset versioning"
"""
import argparse
import hashlib
import json
import math
import os
import re
import shutil
import time
import unicodedata
import uuid
from pathlib import Path

from pkmlib import VAULT, utf8_stdout

VERSION = 2
# A build writes a new immutable generation and leaves the old ones readable for
# queries in flight. Nobody pruned them, so seventeen builds had left 172 MB of dead
# index trees behind; keep the published generation plus two for readers.
KEEP_GENERATIONS = 3
META = {
    "wiki/log.md", "wiki/catalog.md", "wiki/tag-index.md",
    "wiki/roadmap.md", "wiki/ontology.md",
}
META_PREFIX = ("wiki/logs/", "wiki/lint-reports/", "wiki/.index/", "wiki/briefs/")
SKIP_PARTS = {".obsidian", ".git", "templates", ".index"}
FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n?(.*)$", re.S)
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.M)
TOKEN = re.compile(r"[a-z0-9][a-z0-9.+#-]*")
SPECIAL_SINGLE = {"c#", "c++", "r"}
SPANISH_SUFFIXES = (
    "ando", "iendo", "ados", "adas", "idos", "idas", "ado", "ada", "ido", "ida",
    "amos", "emos", "imos", "aron", "ieron", "ar", "er", "ir", "as", "o",
)
STOPWORDS = set("""
de la el los las un una unos unas y o que en con por para del al se su sus mi mis tu tus
lo como mas menos pero si no es son esta estan hay tengo tiene cuando donde quien
cual cuales cuanto cuanta cuantos cuantas sobre entre desde hasta muy ya tambien
the a an and or of to in on for with about from by is are was were be been being do does
did have has had how what when where which who whom why not no yes my me i you we they it
this that these those there their than then too very can could should would may might
know tell show say said
""".split())


def tokenize(text):
    """Fold accents and return searchable terms, retaining common code names."""
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"\bdata\W+sets?\b", "dataset", text)
    out = []
    for raw in TOKEN.findall(text):
        term = raw.strip(".-")
        if term not in SPECIAL_SINGLE:
            if term.endswith("ing") and len(term) > 7:
                term = term[:-3]
            else:
                for suffix in SPANISH_SUFFIXES:
                    if term.endswith(suffix) and len(term) - len(suffix) >= 4:
                        term = term[:-len(suffix)]
                        break
            if len(term) > 5 and term.endswith("es"):
                term = term[:-2]
            elif len(term) > 4 and term.endswith("s"):
                term = term[:-1]
        if len(term) >= 2 or term in SPECIAL_SINGLE:
            out.append(term)
    return out


def _allowed(path, vault):
    rel = path.relative_to(vault).as_posix()
    if rel in META or rel.startswith(META_PREFIX):
        return False
    if rel != "index.md" and path.relative_to(vault).parts[0] not in {"notes", "articles", "wiki", "private"}:
        return False
    return not any(part in SKIP_PARTS or part.startswith(".") for part in path.relative_to(vault).parts)


def _metadata(frontmatter, fallback_title):
    """Keep the title, aliases and tags searchable without depending on a YAML package."""
    values = [fallback_title]
    in_list = False
    for line in frontmatter.splitlines():
        key = re.match(r"^(title|aliases|tags)\s*:\s*(.*)$", line, re.I)
        if key:
            raw = key.group(2).strip().strip("\"'")
            if raw:
                values.append(raw.strip("[]"))
            in_list = key.group(1).lower() in {"aliases", "tags"}
        elif in_list:
            item = re.match(r"^\s+-\s*(.*?)\s*$", line)
            if item:
                values.append(item.group(1).strip("\"'#"))
            elif line.strip() and not line.startswith(" "):
                in_list = False
    return " ".join(values)


def _sections(text, fallback_title):
    match = FRONTMATTER.match(text)
    frontmatter, body = (match.group(1), match.group(2)) if match else ("", text)
    metadata = _metadata(frontmatter, fallback_title)
    headings = list(HEADING.finditer(body))
    if not headings:
        content = (metadata + "\n" + body).strip()
        if content:
            yield fallback_title, content
        return
    preamble = body[:headings[0].start()].strip()
    metadata_added = False
    if preamble:
        yield fallback_title, (metadata + "\n" + preamble).strip()
        metadata_added = True
    for number, heading in enumerate(headings):
        end = headings[number + 1].start() if number + 1 < len(headings) else len(body)
        content = body[heading.start():end].strip()
        if not metadata_added:
            content = (metadata + "\n" + content).strip()
            metadata_added = True
        if content:
            yield heading.group(1).strip(), content


def _write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp-" + uuid.uuid4().hex)
    temporary.write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    os.replace(temporary, path)


def build_index(vault=VAULT, index_dir=None):
    """Build an immutable generation and atomically publish its manifest."""
    vault = Path(vault).resolve()
    index_dir = Path(index_dir) if index_dir else vault / "wiki" / ".index"
    index_dir = index_dir.resolve()
    generation = uuid.uuid4().hex
    staging = index_dir / (".staging-" + generation)
    published = index_dir / "generations" / generation
    docs, postings, sources = {}, {}, {}

    for path in sorted(vault.rglob("*.md")):
        if not _allowed(path, vault):
            continue
        rel = path.relative_to(vault).as_posix()
        text = path.read_text(encoding="utf-8")
        stat = path.stat()
        sources[rel] = hashlib.sha256(text.encode("utf-8")).hexdigest()
        for section_no, (heading, content) in enumerate(_sections(text, path.stem)):
            terms = tokenize(content)
            if not terms:
                continue
            identity = "%s\0%d\0%s" % (rel, section_no, heading)
            docid = hashlib.sha256(identity.encode("utf-8")).hexdigest()[:20]
            frequencies = {}
            for term in terms:
                frequencies[term] = frequencies.get(term, 0) + 1
            snippet = re.sub(r"\s+", " ", content).strip()
            if len(snippet) > 240:
                snippet = snippet[:240].rsplit(" ", 1)[0].rstrip(" ,;:-") + "…"
            docs[docid] = {
                "path": rel,
                "heading": heading,
                "length": len(terms),
                "mtime_ns": stat.st_mtime_ns,
                "snippet": snippet,
            }
            for term, frequency in frequencies.items():
                shard = term[:2]
                postings.setdefault(shard, {}).setdefault(term, []).append([docid, frequency])

    staging.mkdir(parents=True)
    _write_json(staging / "docs.json", docs)
    shard_names = []
    for shard in sorted(postings):
        shard_names.append(shard)
        _write_json(staging / "terms" / (shard + ".json"), postings[shard])
    published.parent.mkdir(parents=True, exist_ok=True)
    os.replace(staging, published)
    manifest = {
        "version": VERSION,
        "generation": generation,
        "built_ns": time.time_ns(),
        "documents": len(docs),
        "average_length": (sum(doc["length"] for doc in docs.values()) / len(docs)) if docs else 0.0,
        "shards": shard_names,
        "sources": sources,
    }
    _write_json(index_dir / "manifest.json", manifest)
    _prune_generations(index_dir, generation)
    return manifest


def _prune_generations(index_dir, current):
    """Delete superseded generations and stale staging dirs; the published one always stays."""
    root = Path(index_dir)
    for stale in root.glob(".staging-*"):
        try:
            if time.time() - stale.stat().st_mtime > 3600:
                shutil.rmtree(stale, ignore_errors=True)
        except OSError:
            continue
    generations = root / "generations"
    if not generations.is_dir():
        return
    found = []
    for path in generations.iterdir():
        if not path.is_dir() or path.name.startswith("."):
            continue
        try:
            found.append((path.stat().st_mtime_ns, path))
        except OSError:
            continue
    found.sort(reverse=True)
    keep = {current} | {path.name for _mtime, path in found[:KEEP_GENERATIONS - 1]}
    for _mtime, path in found:
        if path.name not in keep:
            shutil.rmtree(path, ignore_errors=True)


def index_is_fresh(index_dir, source_hashes):
    """True only when the published index covers exactly these source contents."""
    manifest_path = Path(index_dir) / "manifest.json"
    if not manifest_path.exists():
        return False
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        return manifest.get("version") == VERSION and manifest.get("sources") == source_hashes
    except (OSError, ValueError, TypeError):
        return False


def search_index(query, index_dir=None, limit=10, k1=1.5, b=0.75):
    """Return top matching sections using BM25 over only the query's term shards."""
    index_dir = Path(index_dir) if index_dir else VAULT / "wiki" / ".index"
    manifest_path = index_dir / "manifest.json"
    if not manifest_path.exists():
        raise FileNotFoundError("BM25 index not found; run index.py --build first")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("version") != VERSION:
        raise ValueError("unsupported BM25 index version: %r" % manifest.get("version"))
    terms = sorted({term for term in tokenize(query) if term not in STOPWORDS})
    if not terms:
        return []
    generation = index_dir / "generations" / manifest["generation"]
    docs = json.loads((generation / "docs.json").read_text(encoding="utf-8"))
    n_docs = len(docs)
    if not n_docs:
        return []
    average_length = manifest.get("average_length") or 1.0
    shard_cache = {}
    scores = {}
    for term in terms:
        shard = term[:2]
        if shard not in shard_cache:
            shard_path = generation / "terms" / (shard + ".json")
            shard_cache[shard] = json.loads(shard_path.read_text(encoding="utf-8")) if shard_path.exists() else {}
        rows = shard_cache[shard].get(term, [])
        df = len(rows)
        if not df:
            continue
        inverse = math.log(1.0 + (n_docs - df + 0.5) / (df + 0.5))
        for docid, frequency in rows:
            length = docs[docid]["length"]
            denominator = frequency + k1 * (1.0 - b + b * length / average_length)
            scores[docid] = scores.get(docid, 0.0) + inverse * frequency * (k1 + 1.0) / denominator
    ranked = sorted(scores.items(), key=lambda item: (-item[1], docs[item[0]]["path"], docs[item[0]]["heading"]))
    return [dict(docs[docid], score=score) for docid, score in ranked[:max(0, limit)]]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--build", action="store_true", help="build/publish the index")
    action.add_argument("--query", help="search the index with BM25")
    parser.add_argument("--vault", type=Path, default=VAULT, help="vault root (default: detected vault)")
    parser.add_argument("--index-dir", type=Path, help="index location (default: <vault>/wiki/.index)")
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args(argv)
    index_dir = args.index_dir or args.vault / "wiki" / ".index"
    if args.build:
        result = build_index(args.vault, index_dir)
        print("BM25 index built: %d sections, %d shards" % (result["documents"], len(result["shards"])))
        return 0
    try:
        results = search_index(args.query, index_dir, limit=args.limit)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print("BM25 query failed: %s" % exc)
        return 1
    for result in results:
        print("%.4f  %s#%s\n        %s" % (result["score"], result["path"], result["heading"], result["snippet"]))
    if not results:
        print("No indexed section matched the query.")
    return 0


if __name__ == "__main__":
    utf8_stdout()
    raise SystemExit(main())
