"""Force the vault-first rule mechanically.

Borja's standing order: ALWAYS consult the Second Brain before answering or acting.
A prompt rule can be skipped; a hook cannot. On every turn this plugin greps ALL of
``pkm/`` (wiki/, wiki/logs/, private/, notes/, articles/, ...) for the user's terms and
injects the standing order plus the matching *paths* (never file contents) as context.
It is read-only and fails open: any error leaves the turn untouched.

Since 0.2.0 it also reads the concept registry (``wiki/ontology.md``): a Spanish word
such as "calefacción", "reservas" or "apuntes" is routed to the note that *owns* the
concept, which a raw grep of the English notes never finds. When neither the registry
nor the grep matches, the context says so explicitly instead of leaving an empty list —
an empty result reads like silence, and silence gets filled by invention.
"""
from __future__ import annotations

import json
import logging
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

_HERE = Path(__file__).resolve()


def _repo_root() -> Path:
    """The vault repository, wherever this plugin is loaded from.

    Installed as `<repo>/integrations/hermes/vault-first-guard/`, the repository is three
    parents up; a copy dropped straight into `~/.hermes/plugins/` falls back to the default
    checkout so the hook still works on this machine.
    """
    candidate = _HERE.parents[3] if len(_HERE.parents) >= 4 else None
    if candidate and (candidate / "pkm").is_dir() and (candidate / ".claude").is_dir():
        return candidate
    return Path("/home/bis/pkm")


REPO = _repo_root()
VAULT = Path(os.environ.get("PKM_VAULT_DIR", str(REPO / "pkm")))
EXTRA = (REPO / "AGENTS.md",)
ONTOLOGY = VAULT / "wiki" / "ontology.md"
MAX_TERMS = 8
MAX_FILES = 8
MAX_REGISTRY = 4
BUDGET_S = 1.5
MAX_BYTES = 400_000
STOP = frozenset("""
para como pero porque cuando donde desde hasta sobre entre este esta estos estas esto eso esa
ese esos esas tengo tienes tiene hacer haz hace quiero puedes puede poder vale ahora luego
gracias sabes dime dame mira revisa mismo siempre nunca todo toda todos todas algo nada mismo misma tambien tambi\u00e9n solo s\u00f3lo cada
with that this have from what when where which would could should about there their them
then than into your just like also need want make does please
""".split())
ORDER = (
    "[vault-first-guard] Borja's standing order: ALWAYS consult the Second Brain before "
    "answering or acting, on every request (also 'do you have access to X', integrations, "
    "config, prior decisions). Never answer 'there is nothing / I have no access' without "
    "reading the paths below and searching all of pkm/ (wiki/logs, private, notes, articles). "
    "Cite the paths you actually read."
)

_CELL = re.compile(r"(?<!\\)\|")
_link = re.compile(r"\[\[([^\]|#]+)")

_ontology_cache: tuple[float, list[dict]] = (0.0, [])


def _norm(text: str) -> str:
    import unicodedata

    text = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def _registry() -> list[dict]:
    """Certified concept rows, cached on the file's mtime. Never raises."""
    global _ontology_cache
    try:
        mtime = ONTOLOGY.stat().st_mtime
    except OSError:
        return []
    if _ontology_cache[0] == mtime:
        return _ontology_cache[1]
    rows, header = [], None
    try:
        for line in ONTOLOGY.read_text(encoding="utf-8", errors="ignore").split("\n"):
            if not line.startswith("|"):
                header = None
                continue
            cells = [c.strip() for c in _CELL.split(line)[1:-1]]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            if header is None:
                header = [c.lower() for c in cells]
                continue
            if len(cells) != len(header):
                continue
            row = dict(zip(header, cells))
            if not row.get("concept") or not row.get("certified"):
                continue
            names = [row["concept"].lower()]
            names += [a.strip().lower() for a in re.split(r",(?![^(]*\))", row.get("aliases", "")) if a.strip()]
            rows.append({"concept": row["concept"], "names": [_norm(n) for n in names],
                         "owner": row.get("owner note", "").strip().strip("`"),
                         "related": [t for t in _link.findall(row.get("related", ""))]})
    except OSError:
        return []
    _ontology_cache = (mtime, rows)
    return rows


def _route(text: str) -> list[dict]:
    """Registry rows whose concept name or alias appears as a word in the message."""
    padded = " " + _norm(text) + " "
    hits = []
    for row in _registry():
        for name in row["names"]:
            if not name:
                continue
            if re.search(r"(?<![a-z0-9])" + re.escape(name) + r"(?![a-z0-9])", padded):
                hits.append(row)
                break
    return hits[:MAX_REGISTRY]


def _owner_path(raw: str) -> str:
    """'wiki/catalog' or 'Kubernetes' -> absolute path of the owning note, or ''."""
    if not raw:
        return ""
    direct = VAULT / (raw + ".md")
    if direct.exists():
        return str(direct)
    stem = raw.split("/")[-1].lower()
    for path in VAULT.rglob("*.md"):
        if path.stem.lower() == stem and ".obsidian" not in path.parts:
            return str(path)
    return ""


def _terms(text: str) -> list[str]:
    seen: dict[str, None] = {}
    for tok in re.findall(r"[\w\-\.]{4,}", text.lower()):
        tok = tok.strip(".-_")
        if len(tok) < 4 or tok in STOP or tok.isdigit():
            continue
        seen.setdefault(tok, None)
    return sorted(seen, key=len, reverse=True)[:MAX_TERMS]


def _scan(terms: list[str]) -> list[tuple[str, int]]:
    deadline = time.monotonic() + BUDGET_S
    hits: list[tuple[str, int]] = []
    files = list(EXTRA)
    for root, _dirs, names in os.walk(VAULT):
        if "/.obsidian" in root or "/templates" in root or "/assets" in root:
            continue
        files.extend(Path(root, n) for n in names if n.endswith(".md"))
    docs: list[tuple[str, str]] = []
    for path in files:
        if time.monotonic() > deadline:
            break
        try:
            if path.stat().st_size > MAX_BYTES:
                continue
            low = path.read_text(encoding="utf-8", errors="ignore").lower()
        except OSError:
            continue
        docs.append((str(path), low + " " + path.stem.lower()))
    total = len(docs) or 1
    df = {t: sum(1 for _p, low in docs if t in low) for t in terms}
    # Rare terms carry the signal ("raindrop"); a term in >25% of files is noise ("acceso").
    weight = {t: math.log(total / n) for t, n in df.items() if 0 < n <= total * 0.25}
    for path, low in docs:
        score = sum(w for t, w in weight.items() if t in low)
        if score:
            hits.append((path, round(score, 1)))
    hits.sort(key=lambda item: (-item[1], item[0]))
    return hits[:MAX_FILES]


ANSWERABLE = REPO / ".claude" / "scripts" / "answerable.py"
_context_cache: dict[str, str] = {}


def _coverage(text: str) -> str:
    """The canonical context block, exactly as `docs/retrieval-protocol.md` defines it.

    `answerable.py --context` is the single implementation: the hook injects its stdout
    verbatim, so any other agent (Claude Code, Codex, a cron script) gets the same words.
    Called out-of-process so a slow vault fails open, and cached per question so a retry
    does not pay for it twice.
    """
    key = text[:200].lower()
    if key in _context_cache:
        return _context_cache[key]
    if not ANSWERABLE.exists():
        return ""
    rerank = (os.environ.get("PKM_JEV_RERANK") == "1"
              and len(text.split()) >= 4 and not text.startswith("/"))
    cmd = [sys.executable, str(ANSWERABLE), "--context"]
    if rerank:
        cmd.append("--rerank")
    cmd.append(text)
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True, text=True, timeout=9 if rerank else 6,
            cwd=str(ANSWERABLE.parent),
        )
        block = (proc.stdout or "").strip()
    except Exception:  # noqa: BLE001 - coverage is an optimisation, never a blocker
        return ""
    if block:
        _context_cache[key] = block
        if len(_context_cache) > 64:
            _context_cache.clear()
    return block


def on_pre_llm_call(session_id: str = "", user_message: str = "", **_: Any):
    try:
        text = (user_message or "").strip()
        if not text or text.startswith("/") or not VAULT.is_dir():
            return None
        block = _coverage(text)
        if block:
            return {"context": block}

        # Fallback when answerable.py is unavailable: registry routing plus a rarity grep.
        routed = _route(text)
        terms = _terms(text)
        lines = [ORDER]
        owner_paths = [(row["concept"], _owner_path(row["owner"])) for row in routed]
        owner_paths = [(c, p) for c, p in owner_paths if p]
        owner_set = {p for _c, p in owner_paths}

        if routed:
            if owner_paths:
                lines.append("Concept registry (wiki/ontology.md) routes this question to:")
                lines.extend(f"- {concept} -> {path}" for concept, path in owner_paths)
                lines.append("The owner note is the answer's home; read it before anything else.")

        if terms:
            found = [hit for hit in _scan(terms) if hit[0] not in owner_set]
            shown = ", ".join(terms)
            if found:
                lines.append(f"Vault matches for [{shown}] (best first, path :: rarity score):")
                lines.extend(f"- {p} :: {n}" for p, n in found)
            elif not routed:
                lines.append(
                    f"No vault file matched [{shown}] and no concept covers it. That is a real "
                    "gap: say the vault does not cover this, or go outside it deliberately — "
                    "never fill the gap by inference. Before concluding, check "
                    "pkm/wiki/catalog.md and pkm/wiki/ontology.md yourself."
                )
        return {"context": "\n".join(lines)}
    except Exception:  # noqa: BLE001 - fail open, never break a turn
        logger.warning("vault-first-guard left the turn untouched", exc_info=True)
        return None


def register(ctx):
    ctx.register_hook("pre_llm_call", on_pre_llm_call)
    return None
