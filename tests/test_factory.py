import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from factory import cli

SAMPLE = """---
name: sample-skill
description: "A useful test skill"
---

# Steps
One. Two.
"""

class SkillFactoryTests(unittest.TestCase):
    def test_lint_valid(self):
        self.assertEqual(cli.lint_text(SAMPLE), [])
    def test_lint_invalid(self):
        self.assertTrue(cli.lint_text("No frontmatter"))
    def test_evaluate_pass_and_fail(self):
        self.assertTrue(cli.evaluate(SAMPLE, {"cases":[{"id":"yes","must_include":["One."]}]})["passed"])
        self.assertFalse(cli.evaluate(SAMPLE, {"cases":[{"id":"no","must_include":["Absent"]}]})["passed"])
    def test_create_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(cli, "ROOT", Path(directory)):
                path = cli.create("my-skill", "description")
                self.assertTrue(path.is_file())
                with self.assertRaises(FileExistsError):
                    cli.create("my-skill", "description")

if __name__ == "__main__":
    unittest.main()
