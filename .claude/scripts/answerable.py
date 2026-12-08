#!/usr/bin/env python3
"""Answer one question against the vault's own coverage, before anything else is tried.

This is the `check_answerable` half of the concept registry: give it a question and it
says how much of it the vault can actually cover, with the notes that justify the
answer — or an explicit "no coverage" instead of an empty grep that reads like silence.

The point is the contract, not the search. A question is either answered with citations,
or refused with a reason. Answering as if missing data were zero is the failure mode this
script exists to prevent.

Usage (from the repository root):
  python .claude/scripts/answerable.py "¿qué sé de RAG?"          # human-readable
  python .claude/scripts/answerable.py --json "que se de kafka"    # machine-readable
  python .claude/scripts/answerable.py --root notes/articles "dbt" # limit the corpus
  python .claude/scripts/answerable.py --rerank "¿qué sé de RAG?":   # prune the five
        # candidates with Jev (needs the key and ~/.hermes/jev; falls back to the lexical
        # order on any error). The default path stays offline and dependency-free.

Exit codes: 0 = covered, 2 = partial, 3 = no coverage, 1 = bad arguments.
"""
import hashlib
import json
import os
import re
import sys
import time
import unicodedata
from collections import Counter
from pathlib import Path

from pkmlib import VAULT, Page, iter_pages, summary_of, utf8_stdout
from ontology import REGISTRY, parse_rows, resolve_owner, note_index, split_aliases
from index import STOPWORDS as STOP, index_is_fresh, search_index, tokenize as index_tokens
from cache import content_hash, entry_is_current, read_entry, write_cached
from briefs import brief_path



def reciprocal_rank_fusion(rankings, k=60):
    """Fuse independently ranked path lists without score-scale tuning."""
    fused = {}
    for ranking in rankings:
        seen = set()
        for rank, item in enumerate(ranking, 1):
            if item in seen:
                continue
            seen.add(item)
            fused[item] = fused.get(item, 0.0) + 1.0 / (k + rank)
    return sorted(fused.items(), key=lambda row: (-row[1], row[0]))


def norm(text):
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return text


def tokens(text):
    return [term for term in index_tokens(text) if term not in STOP and len(term) >= 2]


META = ("wiki/log.md", "wiki/catalog.md", "wiki/tag-index.md", "wiki/roadmap.md", "wiki/ontology.md")
META_PREFIX = ("wiki/logs/", "wiki/lint-reports/", "wiki/briefs/")


def is_meta(rel):
    """Generated or log pages: they repeat the questions and the counts, so they match
    everything and answer nothing. Kept out of coverage on purpose."""
    return rel in META or rel.startswith(META_PREFIX)


def private_pages():
    """notes under private/ — not published, but the registry maps real questions there
    (heating, bookings), so coverage has to see them."""
    base = VAULT / "private"
    if not base.exists():
        return []
    return [Page(p) for p in sorted(base.rglob("*.md"))
            if not any(part.startswith(".") for part in p.relative_to(VAULT).parts)]


def load_registry():
    """(concept, aliases, owner_rel, related_rels) for every certified row."""
    if not REGISTRY.exists():
        return []
    idx = note_index()
    concepts = []
    for row in parse_rows(REGISTRY.read_text(encoding="utf-8")):
        if "concept" not in row:
            continue
        owner = resolve_owner(row.get("owner note", ""), idx)
        related = [resolve_owner(t, idx) for t in re.findall(r"\[\[([^\]|#]+)", row.get("related", ""))]
        concepts.append({
            "concept": row["concept"],
            "aliases": split_aliases(row.get("aliases", "")),
            "owner": owner,
            "related": [r for r in related if r],
        })
    return concepts


def expand(query, concepts, pages=None):
    """Owner notes the registry says are relevant, and the matched concept names."""
    q = " " + norm(query) + " "
    query_terms = set(tokens(query))
    hits, boost = [], {}
    matched = []
    owner_pages = {Path(page.rel).with_suffix("").as_posix(): page for page in (pages or [])}
    for c in concepts:
        names = [c["concept"].lower()] + c["aliases"]
        best = max((len(norm(n)) for n in names
                    if re.search(r"(?<![a-z0-9])" + re.escape(norm(n)) + r"(?![a-z0-9])", q)), default=0)
        if not best and len(query_terms) >= 2:
            alias_matches = []
            for alias in c["aliases"]:
                alias_terms = set(tokens(alias))
                overlap = query_terms & alias_terms
                if len(alias_terms) >= 2 and len(overlap) / len(alias_terms) >= 0.5:
                    alias_matches.append(max(map(len, overlap)))
            owner = c.get("owner", "")
            page = owner_pages.get(Path(owner).with_suffix("").as_posix()) if alias_matches else None
            if page:
                owner_terms = set(index_tokens(page.name + " " + " ".join(page.aliases) + " " + page.body))
                if len(query_terms & owner_terms) >= 2:
                    best = max(alias_matches)
        if best:
            matched.append((best, c))
    # "docker compose" matches both `docker` and `docker compose`: keep the specific one,
    # or the general concept steals the question from the note that actually owns it.
    keep = [(size, c) for size, c in matched
            if not any(size < other and size / other < 0.75 for other, _o in matched)]
    for size, c in keep:
        hits.append(c["concept"])
        # Short aliases ("ia", "db", "api") are ambiguous and must not outrank a real term.
        weight = 5.0 if size >= 10 else (4.0 if size >= 4 else 1.5)
        if c["owner"]:
            boost[c["owner"]] = boost.get(c["owner"], 0) + weight
        for r in c["related"]:
            boost[r] = boost.get(r, 0) + weight / 4
    return hits, boost


def occurrences(term, text):
    """Word-boundary hits: 'ia' must not match 'via', 'ColBERTia' or 'familia'."""
    return sum(candidate == term for candidate in index_tokens(text))


def score(pages, terms, boost, only=None):
    """Per page: weighted hits. Title/alias/tag count more than body mentions.

    `only` limits the pass to a candidate set. Tokenising 748 bodies costs ~0.4 s per
    question, and a page that is in no candidate list (BM25, registry, title/alias)
    can neither reach the answer nor set the coverage ceiling, so it need not be paid for.
    """
    scored = []
    for p in pages:
        rel = p.rel
        if only is not None and rel not in only:
            continue
        stem = Path(rel).with_suffix("").as_posix()
        title_terms = Counter(index_tokens(p.name))
        alias_terms = [Counter(index_tokens(alias)) for alias in p.aliases]
        tags = {norm(tag) for tag in p.tags}
        summary_terms = Counter(index_tokens(summary_of(p, 400)))
        body_terms = Counter(index_tokens(p.body))
        total, matched = 0.0, []
        for t in terms:
            w = 0.0
            if title_terms.get(t):
                w = 3.0
            elif any(alias.get(t) for alias in alias_terms):
                w = 2.5
            elif any(t == tag for tag in tags):
                w = 2.0
            if w == 0 and summary_terms.get(t):
                w = 1.0
            elif w == 0:
                n = body_terms.get(t, 0)
                if n:
                    w = 0.5 + min(n, 6) * 0.15
            if w:
                total += w
                matched.append(t)
        extra = boost.get(stem, 0) + boost.get(rel, 0)
        if extra:
            total += extra
            matched.append("registry")
        if total:
            scored.append((total, rel, sorted(set(matched)), extra > 0))
    scored = [row for row in scored if not is_meta(row[1])]
    scored.sort(key=lambda x: (-x[0], x[1]))
    return scored


def title_alias_ranking(query, pages, concepts=None, concept_hits=None):
    """Rank pages by normalized title/alias terms as an independent signal."""
    query_terms = set(tokens(query))
    ranked = []
    for page in pages:
        title_terms = set(index_tokens(page.name))
        alias_terms = {term for alias in page.aliases for term in index_tokens(alias)}
        title_hits = len(query_terms & title_terms)
        alias_hits = len(query_terms & alias_terms)
        weight = title_hits * 3.0 + alias_hits * 2.5
        if weight:
            ranked.append((weight, page.rel))
    ranked.sort(key=lambda row: (-row[0], row[1]))
    ranked_paths = [rel for _weight, rel in ranked]
    if concepts:
        if concept_hits is None:
            concept_hits, _boosts = expand(query, concepts, pages)
        hit_set = set(concept_hits)
        owner_paths = []
        for concept in concepts:
            if concept["concept"] in hit_set and concept.get("owner"):
                owner = Path(concept["owner"]).with_suffix("").as_posix()
                owner_paths.extend(page.rel for page in pages
                                   if Path(page.rel).with_suffix("").as_posix() == owner)
        ranked_paths = list(dict.fromkeys(owner_paths + ranked_paths))
    return ranked_paths


def route(query, pages, concepts, terms, boost, index_dir=None, roots=None, concept_hits=None):
    """Rank with RRF over BM25, registry and title/alias; score only their candidates.

    Returns `(routed, legacy_scores, snippets, fresh)`. When the index no longer matches
    the vault the whole corpus is scored instead: a stale index must never decide an answer.
    """
    if roots:
        legacy = score(pages, terms, boost)
        return legacy, legacy, {}, False
    index_dir = Path(index_dir) if index_dir else VAULT / "wiki" / ".index"
    source_hashes = {
        page.rel: page.source_hash
        for page in pages if not is_meta(page.rel)
    }
    if not index_is_fresh(index_dir, source_hashes):
        legacy = score(pages, terms, boost)
        return legacy, legacy, {}, False

    # The registry list and the title/alias list must both key on the registry saying
    # "this word means that concept" — exact aliases only. Owner-evidence hits are fuzzier
    # and belong to coverage, not to a canonical-title signal.
    _direct_hits, direct_boosts = expand(query, concepts)
    sections = search_index(query, index_dir, limit=1000)
    bm25_paths = []
    snippets = {}
    for section in sections:
        rel = section["path"]
        snippets.setdefault(rel, section.get("snippet", ""))
        if not is_meta(rel) and rel not in bm25_paths:
            bm25_paths.append(rel)

    registry_rows = []
    for page in pages:
        stem = Path(page.rel).with_suffix("").as_posix()
        weight = direct_boosts.get(stem, 0.0) + direct_boosts.get(page.rel, 0.0)
        if weight:
            registry_rows.append((weight, page.rel))
    registry_rows.sort(key=lambda row: (-row[0], row[1]))
    registry_paths = [rel for _weight, rel in registry_rows]
    title_paths = title_alias_ranking(query, pages, concepts, concept_hits=concept_hits)

    candidates = set(title_paths[:CANDIDATE_LIMIT]) | set(registry_paths)
    candidates.update(bm25_paths[:CANDIDATE_LIMIT])
    legacy_scores = score(pages, terms, boost, only=candidates)

    fused = reciprocal_rank_fusion([bm25_paths, registry_paths, title_paths])
    if not fused:
        return legacy_scores, legacy_scores, snippets, True
    legacy = {row[1]: row for row in legacy_scores}
    registry_set = set(registry_paths)
    routed = []
    for rel, fused_score in fused:
        prior = legacy.get(rel)
        matched = prior[2] if prior else (["registry"] if rel in registry_set else ["bm25"])
        via_registry = rel in registry_set or bool(prior and prior[3])
        routed.append((fused_score, rel, matched, via_registry))
    return routed, legacy_scores, snippets, True


# How many entries of each ranking are worth scoring by hand. Everything that can reach
# the answer is inside the first hundred; beyond that only the corpus walk would help.
CANDIDATE_LIMIT = 100


SNIPPET_CHARS = 240


def estimate_tokens(text):
    """Rough but stable: four characters per token, the usual English/Spanish ratio."""
    return max(0, round(len(text or "") / 4))


def json_matches(routed_scores, legacy_scores, snippets=None):
    """Keep the historical score field useful to the guard; expose RRF and a bounded lead."""
    legacy = {row[1]: row[0] for row in legacy_scores}
    snippets = snippets or {}
    return [{
        "note": rel,
        "score": round(legacy.get(rel, 0.0), 2),
        "rrf": round(fused, 6),
        "terms": terms,
        "snippet": (snippets.get(rel) or "")[:SNIPPET_CHARS],
        "tokens": estimate_tokens(snippets.get(rel)),
    } for fused, rel, terms, _via_registry in routed_scores]


def registry_hash():
    """Content hash of the concept registry: routing depends on it, so caching does too."""
    path = VAULT / "wiki" / "ontology.md"
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return ""


JEV_HOME = os.environ.get("HERMES_JEV_SKILLS", "/home/bis/hermes-jev-skills")
PASSAGE_CHARS = int(os.environ.get("PKM_JEV_PASSAGE_CHARS", "900"))
PRIVATE_CHARS = int(os.environ.get("PKM_JEV_PRIVATE_CHARS", "300"))
RERANK_THRESHOLD = float(os.environ.get("PKM_JEV_THRESHOLD", "0.5"))
RERANK_TOP_K = int(os.environ.get("PKM_JEV_TOP_K", "4"))
# bm25 (default) keeps the lexical order and lets Jev prune; jev orders by relevance.
RERANK_ORDER = os.environ.get("PKM_JEV_ORDER", "bm25")
# public-only | private-lead (default) | everything
PRIVACY = os.environ.get("PKM_JEV_PRIVACY", "private-lead")


def _passage(rel):
    """The text a reranker is allowed to see for one note, or '' when it may see none.

    Private notes leave the machine as their lead only: the first 300 characters after the
    frontmatter. Everything else gets 900. `PKM_JEV_PRIVACY=public-only` withholds private
    notes entirely; `everything` sends the same 900 for both.
    """
    private = rel.startswith("private/")
    if private and PRIVACY == "public-only":
        return ""
    limit = PASSAGE_CHARS
    if private and PRIVACY != "everything":
        limit = PRIVATE_CHARS
    try:
        text = (VAULT / rel).read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""
    text = re.sub(r"\A---\n.*?\n---\n", "", text, count=1, flags=re.S)
    return " ".join(text.split())[:limit]


def jev_rerank(query, matches, top_k=None, threshold=None):
    """Relevance and injection gate over the notes `solve` already shortlisted.

    Never raises: a missing Jev, a network error or a sensitive query returns
    ``{"status": "unavailable"}`` and the caller keeps the lexical order.
    """
    if JEV_HOME not in sys.path:
        sys.path.insert(0, JEV_HOME)
    from jevkit import rerank as _rerank  # imported here: the script stays offline by default

    candidates = []
    withheld = []
    for match in matches:
        text = _passage(match["note"])
        if text:
            candidates.append({"id": match["note"], "text": text})
        else:
            withheld.append(match["note"])
    if not candidates:
        return {"status": "skipped", "reason": "no passage could be sent", "withheld": withheld}
    started = time.monotonic()
    try:
        result = _rerank.rerank(query, candidates, top_k=top_k or RERANK_TOP_K,
                                relevance_threshold=threshold or RERANK_THRESHOLD)
    except Exception as exc:  # noqa: BLE001 - the lexical ranking is the fallback
        return {"status": "unavailable", "error": str(exc)[:200], "withheld": withheld}
    elapsed = round(1000 * (time.monotonic() - started))
    scores = result.get("scores") or {}
    ordered = sorted(scores, key=lambda note: (-float(scores[note].get("relevance", 0)), note))
    return {
        "status": result.get("status", "ok"),
        "screening": result.get("screening"),
        "selected": list(result.get("selected_ids") or []),
        "order": ordered,
        "scores": {note: {"relevance": round(float(v.get("relevance", 0)), 2),
                          "injection": round(float(v.get("injection", 0)), 2)}
                   for note, v in scores.items()},
        "answerable": result.get("answerable"),
        "unjudged": result.get("unjudged_ids") or [],
        "dropped_injection": result.get("dropped_injection_ids") or [],
        "withheld": withheld,
        "latency_ms": result.get("latency_ms") or elapsed,
        "usage": result.get("usage") or {},
    }


def apply_rerank(payload, verdict_code, rerank_result):
    """Prune the shortlist with Jev and keep the two guesses that must never be dropped.

    Measured on 41 labelled questions (`.hermes/scripts/vault_retrieval_eval.py`): letting
    Jev reorder costs recall@1 (0.88 → 0.49) because short atomic notes lose against long
    ones. Keeping the lexical order, pinning the lexical first and the Jev first, and
    dropping only what Jev scores below the threshold keeps recall@1 identical, keeps
    recall@5 identical, halves the notes read and cuts the note text read by 60 %.

    The gate closes when nothing clears the threshold and Jev's own `answerable` is low;
    the pinned notes stay visible so a false gate still has somewhere to look.
    """
    result = rerank_result
    matches = payload.get("matches", [])
    by_note = {match["note"]: match for match in matches}
    ordered_jev = [note for note in result.get("order", []) if note in by_note]
    selected = [note for note in result.get("selected", []) if note in by_note]
    if RERANK_ORDER == "jev":
        order = ordered_jev + [m["note"] for m in matches if m["note"] not in by_note]
    else:
        order = [m["note"] for m in matches]
    pinned = [n for n in (order[:1] + ordered_jev[:1]) if n]
    kept = list(dict.fromkeys(pinned + selected))
    ordered = [by_note[n] for n in dict.fromkeys(order) if n in by_note]
    ordered += [m for m in matches if m["note"] not in order]
    for match in ordered:
        score = (result.get("scores") or {}).get(match["note"])
        if score:
            match["jev"] = score
        match["kept"] = match["note"] in kept
        match["pinned"] = match["note"] in pinned
    payload["matches"] = ordered
    payload["jev"] = {key: result.get(key) for key in
                      ("status", "screening", "selected", "answerable", "latency_ms",
                       "usage", "withheld", "dropped_injection")}
    payload["jev"]["order"] = RERANK_ORDER
    payload["jev"]["kept"] = kept
    payload["jev"]["pinned"] = pinned
    gate = (result.get("screening") == "jev+local" and not selected
            and result.get("answerable") is not None and float(result["answerable"]) < 0.35)
    payload["jev"]["gate"] = "closed" if gate else "open"
    if gate:
        payload["verdict"] = "no coverage"
        payload["coverage"] = round(float(result["answerable"]), 2)
        return payload, 3
    return payload, verdict_code


def solve(query, roots=None, rerank_passages=False):
    """The whole answer as data: verdict, concepts, matches with bounded leads and cost."""
    concepts = load_registry()
    terms = tokens(query)
    if not terms:
        return {"query": query, "coverage": 0.0, "verdict": "no coverage",
                "concepts": [], "matches": [], "cost": {"matched_sections": 0,
                                                        "estimated_tokens": 0}}, 3

    pages = (iter_pages(roots=roots) if roots else iter_pages()) + private_pages()
    hits, boost = expand(query, concepts, pages)
    scored, legacy_scores, snippets, fresh = route(query, pages, concepts, terms, boost,
                                                   roots=roots, concept_hits=hits)
    top = scored[:5]
    matches = json_matches(top, legacy_scores, snippets)
    # Point the answering turn at the ~150-token brief when the match owns a concept,
    # so it does not have to open a 3k-token note to say what the vault knows.
    owners = {Path(c["owner"]).with_suffix("").as_posix(): c["concept"]
              for c in concepts if c.get("owner")}
    for match in matches:
        concept = owners.get(Path(match["note"]).with_suffix("").as_posix())
        if concept:
            path = brief_path(concept)
            if path.exists():
                match["brief"] = path.relative_to(VAULT).as_posix()
    best = max((row[0] for row in legacy_scores), default=0.0)
    # A strong title hit plus the registry is enough; body mentions alone never are.
    coverage = min(1.0, best / 6.0)
    verdict = "covered" if coverage >= 0.6 else ("partial" if coverage >= 0.3 else "no coverage")
    code = 0 if verdict == "covered" else (2 if verdict == "partial" else 3)
    payload = {
        "query": query, "coverage": round(coverage, 2), "verdict": verdict,
        "concepts": hits, "matches": matches,
        # False means the file index no longer matches the vault (a peer added or edited
        # a note), so these rankings came from the slower in-memory scorer.
        "index": {"fresh": fresh},
        "cost": {
            "matched_sections": len(scored),
            "estimated_tokens": sum(match["tokens"] for match in matches),
        },
    }
    if rerank_passages:
        payload, code = apply_rerank(payload, code, jev_rerank(query, matches))
    return payload, code


def cached_solve(query, roots=None, rerank_passages=False):
    """Serve from the content-addressed cache when every note it cited is unchanged."""
    scope = {"registry": registry_hash()}
    entry = None if rerank_passages else read_entry(query, scope)
    if entry and entry_is_current(entry):
        payload = entry.get("answer") or {}
        payload["cached"] = True
        verdict = payload.get("verdict", "no coverage")
        code = 0 if verdict == "covered" else (2 if verdict == "partial" else 3)
        return payload, code
    payload, code = solve(query, roots=roots, rerank_passages=rerank_passages)
    if roots or rerank_passages:
        return payload, code
    cited = {match["note"]: content_hash(VAULT / match["note"]) for match in payload["matches"]}
    try:
        write_cached(query, scope, payload, cited=cited)
    except OSError:
        pass
    return payload, code


def render(payload):
    verdict = payload.get("verdict", "")
    print("coverage %.2f — %s%s" % (payload.get("coverage", 0.0), verdict,
                                    "  (cached)" if payload.get("cached") else ""))
    jev = payload.get("jev") or {}
    if jev:
        print("jev: %s gate %s — %s selected, answerable %s, %s ms"
              % (jev.get("screening") or jev.get("status"), jev.get("gate"),
                 len(jev.get("selected") or []), jev.get("answerable"), jev.get("latency_ms")))
    if payload.get("concepts"):
        print("registry: %s" % ", ".join(payload["concepts"]))
    if verdict == "no coverage":
        print("\nno note covers this question: nothing to cite, so nothing to answer.")
        print("say so, or go outside the vault on purpose — do not fill the gap by inference.")
    for match in payload.get("matches", []):
        print("  %5.2f (rrf %.3f)  %s%s\n         %s"
              % (match["score"], match.get("rrf", 0.0), match["note"],
                 "  (registry)" if "registry" in match["terms"] else "",
                 ", ".join(match["terms"])))


STANDING_ORDER = (
    "Borja's standing order: ALWAYS consult the Second Brain before answering or acting, "
    "on every request (also 'do you have access to X', integrations, config, prior "
    "decisions). Never answer 'there is nothing / I have no access' without reading the "
    "paths below and searching all of pkm/ (wiki/logs, private, notes, articles). Cite the "
    "paths you actually read."
)


def context_block(payload):
    """The canonical context block: the same text every agent gets, Hermes or not.

    This is the contract behind `docs/retrieval-protocol.md`; the Hermes plugin
    `vault-first-guard` injects exactly this string, so a Claude Code session, a Codex run
    or a shell script see the same words as an interactive turn.
    """
    verdict = payload.get("verdict", "")
    lines = ["[second-brain] " + STANDING_ORDER,
             "Coverage (answerable.py): %.2f — %s" % (float(payload.get("coverage") or 0), verdict)]
    jev = payload.get("jev") or {}
    if jev.get("screening"):
        kept = jev.get("kept") if jev.get("kept") is not None else (jev.get("selected") or [])
        lines.append(
            "Jev rerank: %s, %s of %d kept, answerable %s, gate %s. %s"
            % (jev["screening"], len(kept), len(payload.get("matches") or []),
               jev.get("answerable"), jev.get("gate"),
               "Read only the kept notes, in this order."
               if jev.get("gate") != "closed" else
               "The gate closed: nothing cleared the threshold, so the pinned notes above "
               "are the only candidates."))
    if payload.get("concepts"):
        lines.append("Registry concepts in this question: " + ", ".join(payload["concepts"]))
    for match in (payload.get("matches") or [])[:4]:
        score = match.get("jev") or {}
        tag = ""
        if score:
            tag = " [jev %.2f, %s]" % (float(score.get("relevance") or 0),
                                       "keep" if match.get("kept") else "filtered out")
        lines.append("- %s (%.1f%s; matched: %s)" % (
            match.get("note"), float(match.get("score") or 0), tag,
            ", ".join((match.get("terms") or [])[:4])))
    if verdict == "no coverage":
        lines.append("The vault does not cover this. Say so, or leave the vault deliberately "
                     "— never fill the gap by inference, and never answer as if missing data "
                     "were zero.")
    else:
        lines.append("Read the note that owns the concept before answering; cite its path.")
    return "\n".join(lines)


def main(argv):
    utf8_stdout()
    as_json = "--json" in argv
    as_stats = "--stats" in argv
    use_cache = "--no-cache" not in argv
    rerank_passages = "--rerank" in argv
    roots = None
    if "--root" in argv:
        i = argv.index("--root")
        try:
            roots = argv[i + 1].split(",")
        except IndexError:
            print("--root needs a comma-separated list of folders")
            return 1
    skip = {"--root"} if "--root" not in argv else {"--root", argv[argv.index("--root") + 1]}
    words = [a for a in argv if not a.startswith("--") and a not in skip]
    query = " ".join(words).strip()
    if not query:
        print((__doc__ or "").strip())
        return 1

    payload, code = (cached_solve(query, roots=roots, rerank_passages=rerank_passages)
                     if use_cache else solve(query, roots=roots, rerank_passages=rerank_passages))
    if "--context" in argv:
        print(context_block(payload))
        return code
    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=1))
    else:
        render(payload)
        if as_stats:
            cost = payload.get("cost") or {}
            print("\ncost: %d matched sections, ~%d tokens of lead text"
                  % (cost.get("matched_sections", 0), cost.get("estimated_tokens", 0)))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
