import json
from pathlib import Path
import tempfile
import unittest

from factory.cli import ROOT, ROUTE, evaluate, read_skill


class ModuleTests(unittest.TestCase):
    path = ROOT / "skills/fight-director/SKILL.md"

    def test_routes_cover_all_modules_once(self):
        names = [name for _, name in ROUTE.findall(self.path.read_text(encoding="utf-8"))]
        self.assertCountEqual(names, [p.name for p in (self.path.parent / "references").glob("*.md")])
        self.assertTrue({"character.md", "scene.md", "impact.md", "audio.md"} <= set(names))

    def test_snapshot_is_standalone(self):
        snapshot = read_skill(self.path)
        self.assertFalse(ROUTE.findall(snapshot))
        self.assertIn("场景多视角设定图", snapshot)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "SKILL.md"
            path.write_text(snapshot, encoding="utf-8")
            self.assertEqual(read_skill(path), snapshot)

    def test_invalid_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "SKILL.md"
            path.write_text("- [示例](references/example.md)", encoding="utf-8")
            ref = path.parent / "references/example.md"
            ref.parent.mkdir()
            with self.assertRaises(FileNotFoundError):
                read_skill(path)
            ref.touch()
            with self.assertRaises(ValueError):
                read_skill(path)
            ref.unlink()
            ref.symlink_to(path)
            with self.assertRaises(ValueError):
                read_skill(path)

    def test_reversed_sync_policies_fail(self):
        text = read_skill(self.path)
        data = json.loads((ROOT / "test_cases/fight_director.json").read_text(encoding="utf-8"))
        for key, old, new in [
            ("sync-source", "每次开始新镜头前", "禁止每次开始新镜头前"),
            ("sync-local", "只读本地入口", "联网后只读本地入口"),
        ]:
            case = next(c for c in data["cases"] if c["id"] == key)
            self.assertTrue(evaluate(text, {"cases": [case]})["passed"])
            self.assertFalse(evaluate(text.replace(old, new), {"cases": [case]})["passed"])
