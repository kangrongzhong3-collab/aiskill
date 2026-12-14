import unittest
from pathlib import Path
from factory.cli import lint_text
class ControllerTests(unittest.TestCase):
    def test_controller_metadata(self):
        root=Path(__file__).resolve().parents[1]
        text=(root/".agents/skills/skill-factory/SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(lint_text(text),[])
    def test_referenced_docs(self):
        root=Path(__file__).resolve().parents[1]
        for name in ("optimization","evolution","video-review","usage-zh"):
            self.assertTrue((root/"docs"/(name+".md")).is_file())
