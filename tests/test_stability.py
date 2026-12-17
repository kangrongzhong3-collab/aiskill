from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from factory.cli import lint_text, read_skill, size_warnings
from factory.sync import inventory, rollback, switch

HEADER = "---\nname: fight-director\ndescription: test\n---\n"


class Stability(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.dest = self.home / "skills/fight-director"
        self.src = self.home / "source"
        for path, version in [(self.dest, "old"), (self.src, "new")]:
            (path / "references").mkdir(parents=True)
            (path / "SKILL.md").write_text(HEADER + "- [test](references/a.md)\n")
            (path / "references/a.md").write_text(version)
        self.old = inventory(self.dest)

    def test_switch_and_restore(self):
        result = switch(self.home, self.src)
        self.assertEqual(inventory(self.dest), inventory(self.src))
        self.assertFalse(switch(self.home, self.src)["changed"])
        rollback(self.home, result["backup"])
        self.assertEqual(inventory(self.dest), self.old)

    def test_fail_after_backup(self):
        rename = Path.rename
        def fail_stage(path, target):
            if path.name == "stage":
                raise OSError("simulated install failure")
            return rename(path, target)
        with patch.object(Path, "rename", fail_stage), self.assertRaises(OSError):
            switch(self.home, self.src)
        self.assertEqual(inventory(self.dest), self.old)

    def test_missing_module(self):
        (self.src / "references/a.md").unlink()
        with self.assertRaises(ValueError):
            switch(self.home, self.src)
        self.assertEqual(inventory(self.dest), self.old)

    def test_tampered_backup(self):
        result = switch(self.home, self.src)
        previous = self.home / "fight-director-backups" / result["backup"] / "previous"
        (previous / "references/a.md").write_text("modified")
        with self.assertRaises(ValueError):
            rollback(self.home, result["backup"])
        self.assertEqual(inventory(self.dest), inventory(self.src))

    def test_lengths(self):
        path = self.src / "SKILL.md"
        path.write_text(path.read_text() + "y"*16000)
        ref = self.src / "references/a.md"
        ref.write_text("x"*16000)
        text = read_skill(path)
        self.assertTrue(size_warnings(text))
        self.assertFalse(lint_text(text))
        ref.write_text("x"*31000)
        self.assertIn("a.md", lint_text(read_skill(path))[0])
        self.assertTrue(lint_text(HEADER + "x"*31000))

    def test_conflicts(self):
        for line in ["所有镜头必须使用滑动变焦，人物向摄影机靠近。", "固定机位，摄影机横移",
                     "锁定人物站位，人物滑步", "禁用速度线，同时添加速度线",
                     "接触点必须清晰，强光完全遮住接触点", "全程静音，保留环境声"]:
            with self.subTest(line=line):
                self.assertTrue(lint_text(HEADER + line))
        for line in ["固定机位，下一镜摄影机横移", "禁止速度线，使用衣摆表现速度",
                     "全程静音，不保留环境声", "禁配乐，保留环境声", "错误示例：固定镜头，镜头前移"]:
            self.assertFalse(lint_text(HEADER + line))
