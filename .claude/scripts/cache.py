#!/usr/bin/env python3
"""Content-addressed answer cache: a cached answer must die when its sources change.

The vault is replicated by Syncthing and read by several agents at once, so the cache
cannot be a database with a writer lock, and it cannot be invalidated by a timer: a
stale answer is worse than a slow one. Each entry is named after the SHA-1 of the
normalised question plus the content hashes of everything the answer depends on
(cited notes and the concept registry). Change a cited note and the key changes, so
the old entry can never be served; nobody has to delete anything.

Entries live under `wiki/.cache/answers/`, not `wiki/queries/`: that folder already
holds hand-written digests and is published territory.

Writes are temp-then-rename, so two agents answering the same question cannot produce
a half-written file; the loser overwrites an identical answer.
"""
import hashlib
import json
import os
import uuid
from pathlib import Path

from pkmlib import VAULT

CACHE_VERSION = 1


def normalise(question):
    return " ".join(question.lower().split())


def answer_key(question, inputs):
    """Deterministic key over the question and the content hashes it depends on."""
    payload = json.dumps(
        {"v": CACHE_VERSION, "q": normalise(question), "inputs": inputs},
        sort_keys=True, separators=(",", ":"), ensure_ascii=False,
    )
    return hashlib.sha1(payload.encode("utf-8")).hexdigest()


def cache_dir(vault=None):
    return Path(vault or VAULT) / "wiki" / ".cache" / "answers"


def entry_path(question, inputs, directory=None):
    return Path(directory or cache_dir()) / (answer_key(question, inputs) + ".json")


def read_entry(question, inputs, directory=None):
    """The whole entry, so the caller can re-verify the notes it was built from."""
    try:
        data = json.loads(entry_path(question, inputs, directory).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if data.get("inputs") != inputs:
        return None
    return data


def read_cached(question, inputs, directory=None):
    """The stored answer, or None when absent, unreadable or built from other inputs."""
    data = read_entry(question, inputs, directory)
    return None if data is None else data.get("answer")


def write_cached(question, inputs, answer, directory=None, cited=None):
    """Publish an entry atomically; returns the path."""
    folder = Path(directory or cache_dir())
    folder.mkdir(parents=True, exist_ok=True)
    target = entry_path(question, inputs, directory)
    staging = folder / (".tmp-" + uuid.uuid4().hex)
    staging.write_text(
        json.dumps({"question": question, "inputs": inputs, "answer": answer,
                    "cited": cited or {}},
                   ensure_ascii=False, sort_keys=True),
        encoding="utf-8",
    )
    os.replace(staging, target)
    return target


def content_hash(path):
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    except OSError:
        return ""


def cited_hashes(rels, vault=None):
    base = Path(vault or VAULT)
    return {rel: content_hash(base / rel) for rel in rels}


def entry_is_current(entry, vault=None):
    """True only when every note the answer cited still has the same content."""
    cited = (entry or {}).get("cited") or {}
    if not cited:
        return True
    return cited_hashes(cited, vault) == cited