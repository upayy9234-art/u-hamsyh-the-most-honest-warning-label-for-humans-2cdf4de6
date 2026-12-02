import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


class WarningLabelTests(unittest.TestCase):
    def test_label_matches_the_gate(self) -> None:
        label = main.validate_label(main.build_label())

        self.assertTrue(label.startswith("Warning:"))
        self.assertNotIn("\n", label)
        self.assertNotIn("\r", label)
        self.assertGreaterEqual(len(label), 1)
        self.assertLessEqual(len(label), 180)
        self.assertLessEqual(len(label.split()), 25)
        self.assertEqual(label.count("."), 1)
        self.assertTrue(label.endswith("."))

    def test_label_names_the_memory_contrast(self) -> None:
        label = main.build_label()

        self.assertIn("awkward sentence from 2011", label)
        self.assertIn("entered the room", label)

    def test_write_entry_creates_exact_entry_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            written = main.write_entry(target)

            self.assertEqual(written, target)
            self.assertEqual(
                target.read_text(encoding="utf-8"),
                main.validate_label(main.build_label()),
            )

    def test_entry_path_uses_output_environment_variable(self) -> None:
        with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": "/tmp/example"}):
            self.assertEqual(main.entry_path(), Path("/tmp/example/entry.txt"))

    def test_validation_rejects_multiline_text(self) -> None:
        with self.assertRaises(ValueError):
            main.validate_label("Warning: first line.\nSecond line.")

    def test_validation_rejects_too_many_words(self) -> None:
        text = "Warning: " + " ".join(["human"] * 25) + "."
        with self.assertRaises(ValueError):
            main.validate_label(text)

    def test_validation_rejects_control_characters_and_double_spaces(self) -> None:
        with self.assertRaises(ValueError):
            main.validate_label("Warning: humans\tforget rooms.")
        with self.assertRaises(ValueError):
            main.validate_label("Warning: humans  forget rooms.")


if __name__ == "__main__":
    unittest.main()
