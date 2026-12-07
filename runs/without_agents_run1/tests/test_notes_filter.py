"""Tests for notes_filter. Run from the project root:
    python -m unittest discover -s tests -v
"""
import os
import sys
import tempfile
import unittest

# Make the src folder importable
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src"))

import notes_filter  # noqa: E402

SAMPLE_NOTES_PATH = os.path.join(PROJECT_ROOT, "data", "sample_notes.txt")


def write_temporary_notes_file(file_contents):
    """Write text to a temporary file and return its path (caller deletes it)."""
    temporary_file = tempfile.NamedTemporaryFile(
        "w", suffix=".txt", delete=False, encoding="utf-8"
    )
    temporary_file.write(file_contents)
    temporary_file.close()
    return temporary_file.name


class ParseNoteLineTests(unittest.TestCase):
    def test_valid_line_is_split_into_label_and_text(self):
        self.assertEqual(notes_filter.parse_note_line("NOTE|hello"), ("NOTE", "hello"))

    def test_blank_line_is_skipped(self):
        self.assertIsNone(notes_filter.parse_note_line("   \n"))

    def test_line_without_separator_is_skipped(self):
        self.assertIsNone(notes_filter.parse_note_line("no separator here"))

    def test_note_text_may_contain_pipe_characters(self):
        self.assertEqual(notes_filter.parse_note_line("NOTE|a|b"), ("NOTE", "a|b"))


class FilterNotesByLabelTests(unittest.TestCase):
    def test_only_matching_label_is_kept_ignoring_case(self):
        all_notes = [("NOTE", "a"), ("TODO", "b"), ("note", "c")]
        self.assertEqual(
            notes_filter.filter_notes_by_label(all_notes, "Note"),
            [("NOTE", "a"), ("note", "c")],
        )


class RepeatedNotesTests(unittest.TestCase):
    """These tests fail while the duplicate-dropping bug is present."""

    def test_repeated_notes_are_all_kept(self):
        path = write_temporary_notes_file("NOTE|hello\nNOTE|hello\n")
        try:
            notes = notes_filter.read_notes_from_file(path)
        finally:
            os.remove(path)
        self.assertEqual(notes, [("NOTE", "hello"), ("NOTE", "hello")])

    def test_sample_file_filtered_by_note_keeps_both_hello_lines(self):
        notes = notes_filter.read_notes_from_file(SAMPLE_NOTES_PATH)
        note_texts = [
            text for _label, text in notes_filter.filter_notes_by_label(notes, "NOTE")
        ]
        self.assertEqual(note_texts, ["hello", "hello", "meeting at noon"])

    def test_order_of_notes_is_preserved(self):
        path = write_temporary_notes_file("TODO|b\nNOTE|a\nTODO|b\n")
        try:
            notes = notes_filter.read_notes_from_file(path)
        finally:
            os.remove(path)
        self.assertEqual(notes, [("TODO", "b"), ("NOTE", "a"), ("TODO", "b")])


if __name__ == "__main__":
    unittest.main()
