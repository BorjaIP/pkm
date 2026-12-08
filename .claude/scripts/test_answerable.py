#!/usr/bin/env python3
"""Tests for ranking fusion in the vault answerability router."""
import sys
import hashlib
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

import answerable
from answerable import expand, json_matches, occurrences, reciprocal_rank_fusion, score, title_alias_ranking, tokens
from pkmlib import Page, VAULT


class ReciprocalRankFusionTests(unittest.TestCase):
    def test_query_tokens_share_the_index_morphology(self):
        self.assertEqual(["version", "dataset"], tokens("¿Cómo versiono datasets?"))

    def test_body_terms_use_the_same_morphology_as_queries(self):
        self.assertEqual(1, occurrences("version", "data versioning"))

    def test_page_exposes_hash_of_the_text_already_read_for_scoring(self):
        page = Page(VAULT / "notes" / "Dvc.md")

        expected = hashlib.sha256(page.path.read_text(encoding="utf-8").encode("utf-8")).hexdigest()

        self.assertEqual(expected, page.source_hash)

    def test_score_tokenizes_each_page_field_once(self):
        page = SimpleNamespace(rel="notes/Dvc.md", name="Dvc", aliases=[], tags=[],
                               body="Versioning tracks datasets", area="notes", title="Dvc")
        with patch.object(answerable, "index_tokens", wraps=answerable.index_tokens) as tokenize_spy:
            ranked = score([page], tokens("versiono datasets"), {})

        self.assertLessEqual(tokenize_spy.call_count, 4)
        self.assertEqual(["dataset", "version"], ranked[0][2])

    def test_score_can_be_restricted_to_the_candidate_set(self):
        keep = SimpleNamespace(rel="notes/Dvc.md", name="Dvc", aliases=[], tags=[],
                               body="Versioning tracks datasets", area="notes", title="Dvc")
        skip = SimpleNamespace(rel="notes/Python.md", name="Python", aliases=[], tags=[],
                               body="Versioning tracks datasets too", area="notes", title="Python")

        ranked = score([keep, skip], tokens("versiono"), {}, only={"notes/Dvc.md"})

        self.assertEqual(["notes/Dvc.md"], [row[1] for row in ranked])

    def test_a_restricted_score_keeps_the_coverage_ceiling_of_a_title_hit(self):
        page = SimpleNamespace(rel="notes/Dvc.md", name="Dvc", aliases=[], tags=[],
                               body="", area="notes", title="Dvc")

        ranked = score([page], tokens("dvc"), {}, only={"notes/Dvc.md"})

        self.assertEqual(3.0, ranked[0][0])

    def test_expand_reads_owner_body_only_for_aliases_sharing_query_terms(self):
        class TrackedPage:
            def __init__(self, name, rel, body):
                self.name = name
                self.rel = rel
                self.aliases = []
                self._body = body
                self.body_reads = 0

            @property
            def body(self):
                self.body_reads += 1
                return self._body

        pages = [TrackedPage("Dvc", "notes/Dvc.md", "Version control for data sets"),
                 TrackedPage("MLOps", "notes/MLOps.md", "Containers and deployment pipelines")]
        concepts = [
            {"concept": "DVC", "aliases": ["versionar datos"],
             "owner": "notes/Dvc", "related": []},
            {"concept": "MLOps", "aliases": ["container infrastructure"],
             "owner": "notes/MLOps", "related": []},
        ]

        expand("versiono datasets", concepts, pages)

        self.assertEqual(0, pages[1].body_reads)

    def test_registry_alias_and_owner_evidence_combine_for_mixed_language_query(self):
        page = SimpleNamespace(name="Dvc", rel="notes/Dvc.md", aliases=[],
                               body="Data Version Control models data sets")
        concepts = [{"concept": "DVC", "aliases": ["versionar datos"],
                     "owner": "notes/Dvc", "related": []}]

        hits, boosts = expand("versiono datasets", concepts, [page])

        self.assertEqual(["DVC"], hits)
        self.assertGreater(boosts["notes/Dvc"], 0)

    def test_partial_registry_alias_requires_second_term_in_owner_note(self):
        page = SimpleNamespace(name="Dvc", rel="notes/Dvc.md", aliases=[],
                               body="Version control for source code")
        concepts = [{"concept": "DVC", "aliases": ["versionar datos"],
                     "owner": "notes/Dvc", "related": []}]

        hits, _boosts = expand("versiono datasets", concepts, [page])

        self.assertEqual([], hits)

    def test_canonical_alias_owner_leads_the_title_alias_list(self):
        hub = SimpleNamespace(name="Istio", rel="notes/Istio.md", aliases=[], body="Service mesh")
        article = SimpleNamespace(name="How to set up Istio service mesh", rel="articles/webs/istio.md",
                                  aliases=[], body="A tutorial")
        concepts = [{"concept": "Istio", "aliases": ["service mesh"],
                     "owner": "notes/Istio", "related": []}]

        ranked = title_alias_ranking("service mesh", [hub, article], concepts)

        self.assertEqual("notes/Istio.md", ranked[0])

    def test_title_alias_ranking_uses_precomputed_concept_hits(self):
        hub = SimpleNamespace(name="Istio", rel="notes/Istio.md", aliases=[], body="Service mesh")
        concepts = [{"concept": "Istio", "aliases": ["service mesh"],
                     "owner": "notes/Istio", "related": []}]

        with patch.object(answerable, "expand", side_effect=AssertionError("should reuse concept hits")):
            ranked = title_alias_ranking("service mesh", [hub], concepts, concept_hits=["Istio"])

        self.assertEqual(["notes/Istio.md"], ranked)


    def test_consensus_candidate_wins_over_single_list_leaders(self):
        rankings = [
            ["notes/RAG.md", "notes/Dvc.md"],
            ["notes/Dvc.md", "notes/Python.md"],
            ["notes/Dvc.md", "notes/RAG.md"],
        ]

        fused = reciprocal_rank_fusion(rankings)

        self.assertEqual("notes/Dvc.md", fused[0][0])
        self.assertGreater(fused[0][1], fused[1][1])

    def test_json_keeps_legacy_score_scale_and_exposes_rrf_separately(self):
        fused = [(1.0 / 61, "notes/Dvc.md", ["registry"], True)]
        legacy = [(4.25, "notes/Dvc.md", ["version"], True)]

        result = json_matches(fused, legacy)

        self.assertEqual(4.25, result[0]["score"])
        self.assertEqual(round(1.0 / 61, 6), result[0]["rrf"])


if __name__ == "__main__":
    unittest.main()
