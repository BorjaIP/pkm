#!/usr/bin/env python3
"""Tests for the per-concept briefs."""
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))

from briefs import brief_is_current, brief_path, concept_slug, first_paragraph, render_brief, write_brief


class BriefTests(unittest.TestCase):
    def test_slug_is_a_safe_filename(self):
        self.assertEqual("architecture-patterns", concept_slug("Architecture Patterns"))
        self.assertEqual("rag", concept_slug("RAG"))
        self.assertEqual("c", concept_slug("Ç"))

    def test_brief_filename_cannot_shadow_a_note_name(self):
        self.assertEqual("concept-kubernetes.md", brief_path("Kubernetes", "/tmp").name)

    def test_first_paragraph_skips_tables_headings_and_lists(self):
        body = "# Dvc\n\n| a | b |\n|---|---|\n\n- bullet\n\nDVC versions data and models.\n\n## Next\n"

        self.assertEqual("DVC versions data and models.", first_paragraph(body))

    def test_brief_carries_owner_hash_aliases_tags_sections_and_relations(self):
        page = SimpleNamespace(rel="notes/Dvc.md", body="# Dvc\n\nDVC versions data.\n\n## Pipelines\n\n## Storage\n",
                               tags=["ml", "mlops"], source_hash="abc123")

        text = render_brief("DVC", ["versionado de datos"], "notes/Dvc.md", page,
                            related=["notes/MLOps.md"])

        self.assertIn("owner: notes/Dvc.md", text)
        self.assertIn("source_hash: abc123", text)
        self.assertIn("aliases: [versionado de datos]", text)
        self.assertIn("tags: [ml, mlops]", text)
        self.assertIn("- Pipelines", text)
        self.assertIn("- [[MLOps]]", text)
        self.assertIn("DVC versions data.", text)
        self.assertLess(len(text.splitlines()), 20)

    def test_a_brief_is_current_only_for_the_note_it_was_built_from(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = SimpleNamespace(source_hash="abc123")
            path = Path(tmp) / "brief.md"
            write_brief(path, "---\nsource_hash: abc123\n---\n# DVC\n")

            self.assertTrue(brief_is_current(path, page))
            self.assertFalse(brief_is_current(path, SimpleNamespace(source_hash="def456")))
            self.assertFalse(brief_is_current(Path(tmp) / "missing.md", page))


if __name__ == "__main__":
    unittest.main()