#!/usr/bin/env python3
"""Tests for the content-addressed answer cache and index generation pruning."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cache import answer_key, entry_is_current, read_cached, write_cached


class AnswerCacheTests(unittest.TestCase):
    def test_a_changed_source_note_changes_the_key(self):
        before = {"notes/Dvc.md": "aaa", "wiki/ontology.md": "rrr"}
        after = {"notes/Dvc.md": "bbb", "wiki/ontology.md": "rrr"}

        self.assertNotEqual(answer_key("¿qué es DVC?", before),
                            answer_key("¿qué es DVC?", after))

    def test_the_same_inputs_in_another_order_reuse_the_key(self):
        one = {"notes/Dvc.md": "aaa", "wiki/ontology.md": "rrr"}
        two = {"wiki/ontology.md": "rrr", "notes/Dvc.md": "aaa"}

        self.assertEqual(answer_key("¿qué es DVC?", one), answer_key("¿qué es DVC?", two))

    def test_question_whitespace_and_case_are_normalised(self):
        inputs = {"notes/Dvc.md": "aaa"}

        self.assertEqual(answer_key("  Que  es   DVC ", inputs),
                         answer_key("que es dvc", inputs))

    def test_entry_round_trips_and_is_served_by_content_not_by_time(self):
        with tempfile.TemporaryDirectory() as tmp:
            inputs = {"notes/Dvc.md": "aaa"}
            write_cached("¿qué es DVC?", inputs, {"verdict": "covered"}, directory=tmp)

            self.assertEqual({"verdict": "covered"}, read_cached("¿qué es DVC?", inputs, tmp))
            self.assertIsNone(read_cached("¿qué es DVC?", {"notes/Dvc.md": "bbb"}, tmp))

    def test_a_corrupt_entry_is_a_miss_and_never_an_exception(self):
        with tempfile.TemporaryDirectory() as tmp:
            inputs = {"notes/Dvc.md": "aaa"}
            path = Path(tmp) / (answer_key("q", inputs) + ".json")
            path.write_text("{not json", encoding="utf-8")

            self.assertIsNone(read_cached("q", inputs, tmp))

    def test_no_staging_file_survives_a_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_cached("q", {"notes/Dvc.md": "aaa"}, {"verdict": "partial"}, directory=tmp)

            self.assertEqual([], [p.name for p in Path(tmp).glob(".tmp-*")])

    def test_an_answer_dies_when_a_cited_note_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            vault = Path(tmp) / "vault"
            note = vault / "notes" / "Dvc.md"
            note.parent.mkdir(parents=True)
            note.write_text("DVC tracks data", encoding="utf-8")
            entries = tmp + "/entries"
            write_cached("¿qué es DVC?", {"registry": "r"}, {"verdict": "covered"},
                         directory=entries, cited={"notes/Dvc.md": "h"})
            entry = {"cited": {"notes/Dvc.md": __import__("cache").content_hash(note)}}

            self.assertTrue(entry_is_current(entry, vault))
            note.write_text("DVC tracks data and models", encoding="utf-8")
            self.assertFalse(entry_is_current(entry, vault))


if __name__ == "__main__":
    unittest.main()