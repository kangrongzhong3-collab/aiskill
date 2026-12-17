import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from factory import sync

SKILL = sync.ROOT / "skills" / sync.NAME


class ImpactTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_install_and_rollback(self):
        old = self.root / "skills" / sync.NAME
        shutil.copytree(SKILL, old, ignore=shutil.ignore_patterns("scripts"))
        entry = old / "SKILL.md"
        entry.write_text(entry.read_text().replace("<!-- impact-tools-v1 -->", ""))
        before = sync.validate(old)
        result = sync.switch(self.root, SKILL)
        self.assertEqual(sync.validate(old), sync.validate(SKILL))
        extra = old / "scripts/extra.py"
        extra.touch()
        with self.assertRaises(ValueError):
            sync.validate(old)
        extra.unlink()
        sync.rollback(self.root, result["backup"])
        self.assertEqual(before, sync.validate(old))

    @unittest.skipUnless(importlib.util.find_spec("PIL") and shutil.which("ffmpeg")
                         and shutil.which("ffprobe"), "requires Pillow and FFmpeg")
    def test_grid_and_order(self):
        from PIL import Image
        sheet = Image.new("RGB", (205, 121), "red")
        for i in range(9):
            x, y = i % 3 * 68 + 2, i // 3 * 40 + 2
            sheet.paste((i * 25,) * 3, (x, y, x + 64, y + 36))
        sheet.save(self.root / "in.png")

        def run(name, *args, ok=True):
            result = subprocess.run([sys.executable, SKILL / "scripts" / (name + ".py"),
                                     *args], cwd=self.root, capture_output=True)
            self.assertEqual(result.returncode == 0, ok, result.stderr)

        run("split_impact_grid", "in.png", "out")
        for i in range(9):
            with Image.open(self.root / f"out/{i+1:02}.png") as im:
                self.assertEqual(im.getcolors(), [(64 * 36, (i * 25,) * 3)])
        args = ["--size", "128x72", "--fps", "24000/1001"]
        run("build_impact_video", "out", "clip.mp4", "9", "1", "9", *args)
        run("validate_impact_assets", "out", "clip.mp4", "--frames", "3", *args)
        run("validate_impact_assets", "out", "clip.mp4", "--frames", "2", *args, ok=False)
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", "clip.mp4",
                                       "-f", "rawvideo", "-pix_fmt", "gray", "-"], cwd=self.root)
        self.assertEqual([v > 100 for v in raw[::128 * 72]], [True, False, True])
        (self.root / "out/01.png").write_bytes(b"broken")
        run("validate_impact_assets", "out", "clip.mp4", "--frames", "3", *args, ok=False)
