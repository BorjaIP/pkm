#!/usr/bin/env python3
"""Smoke tests for the plain-file BM25 index."""
import hashlib
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from index import KEEP_GENERATIONS, build_index, index_is_fresh, search_index, tokenize


class IndexTests(unittest.TestCase):
    def test_tokenize_normalizes_spanish_verb_forms_and_plural_nouns(self):
        self.assertEqual(
            ["version", "version", "version", "version", "version", "dataset"],
            tokenize("versiono versionar versionado versionando versioning datasets"),
        )
        self.assertEqual(["dataset"], tokenize("data** sets"))

    def test_bm25_ranks_the_relevant_section_and_returns_its_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            vault = Path(tmp) / "vault"
            index_dir = Path(tmp) / "index"
            (vault / "notes").mkdir(parents=True)
            (vault / "notes" / "Dvc.md").write_text(
                "---\ntitle: Dvc\naliases:\n  - data versioning\ntags:\n  - metatoken\n---\n"
                "# Dvc\n\n## Dataset versioning\n\n"
                "DVC tracks dataset versions and data artifacts.\n\n"
                "## Unrelated\n\nA separate section without the metadata term.\n",
                encoding="utf-8",
            )
            (vault / "notes" / "Python.md").write_text(
                "---\ntitle: Python\n---\n# Python\n\n"
                "A general purpose programming language.\n",
                encoding="utf-8",
            )

            manifest = build_index(vault, index_dir)
            self.assertEqual(2, manifest["version"])
            results = search_index("dataset versioning", index_dir)

            self.assertTrue(results)
            self.assertEqual("notes/Dvc.md", results[0]["path"])
            self.assertEqual("Dataset versioning", results[0]["heading"])
            self.assertIn("DVC tracks", results[0]["snippet"])

            metadata_hits = search_index("metatoken", index_dir)
            self.assertEqual(["Dvc"], [hit["heading"] for hit in metadata_hits])
            self.assertEqual([], search_index("for the", index_dir))
            dvc_path = vault / "notes" / "Dvc.md"
            python_path = vault / "notes" / "Python.md"
            source_hashes = {
                "notes/Dvc.md": hashlib.sha256(dvc_path.read_bytes()).hexdigest(),
                "notes/Python.md": hashlib.sha256(python_path.read_bytes()).hexdigest(),
            }
            self.assertTrue(index_is_fresh(index_dir, source_hashes))
            original_mtime = dvc_path.stat().st_mtime_ns
            os.utime(dvc_path, ns=(original_mtime + 1, original_mtime + 1))
            self.assertTrue(index_is_fresh(index_dir, source_hashes))
            dvc_path.write_text(dvc_path.read_text(encoding="utf-8") + " Added content.", encoding="utf-8")
            os.utime(dvc_path, ns=(original_mtime + 1, original_mtime + 1))
            source_hashes["notes/Dvc.md"] = hashlib.sha256(dvc_path.read_bytes()).hexdigest()
            self.assertFalse(index_is_fresh(index_dir, source_hashes))

    def test_index_skips_working_directories_outside_the_routed_corpus(self):
        with tempfile.TemporaryDirectory() as tmp:
            vault = Path(tmp) / "vault"
            index_dir = Path(tmp) / "index"
            (vault / "notes").mkdir(parents=True)
            (vault / "odd").mkdir()
            (vault / "notes" / "Dvc.md").write_text("DVC datasets", encoding="utf-8")
            (vault / "odd" / "Scratch.md").write_text("secretoddterm", encoding="utf-8")

            build_index(vault, index_dir)

            self.assertEqual([], search_index("secretoddterm", index_dir))

    def test_rebuilds_prune_old_generations_but_keep_the_published_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            vault = Path(tmp) / "vault"
            index_dir = Path(tmp) / "index"
            note = vault / "notes" / "Dvc.md"
            note.parent.mkdir(parents=True)
            for round_no in range(KEEP_GENERATIONS + 3):
                note.write_text("DVC revision %d" % round_no, encoding="utf-8")
                manifest = build_index(vault, index_dir)

            generations = sorted(p.name for p in (index_dir / "generations").iterdir())
            self.assertIn(manifest["generation"], generations)
            self.assertLessEqual(len(generations), KEEP_GENERATIONS)
            self.assertEqual(["Dvc"], [hit["heading"] for hit in search_index("revision", index_dir)][:1])


if __name__ == "__main__":
    unittest.main()
