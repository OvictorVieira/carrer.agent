import os
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "install.sh"


class InstallTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.home = Path(temporary.name)
        self.skill = self.home / ".claude/skills/career-consultant"

    def install(self, *args):
        return subprocess.run(["bash", str(SCRIPT), *args], env=dict(os.environ, HOME=str(self.home)),
                              capture_output=True, text=True)

    def test_installs_skill_and_is_repeatable(self):
        self.assertEqual(self.install().returncode, 0)
        self.assertTrue((self.skill / "templates/knowledge/INDEX.md").is_file())
        self.assertEqual(self.install().returncode, 0)

    def test_keeps_a_different_skill_unless_update_is_requested(self):
        self.install()
        (self.skill / "SKILL.md").write_text("local change", encoding="utf-8")
        self.assertEqual(self.install().returncode, 1)
        self.assertEqual((self.skill / "SKILL.md").read_text(encoding="utf-8"), "local change")
        self.assertEqual(self.install("--update").returncode, 0)
        self.assertNotEqual((self.skill / "SKILL.md").read_text(encoding="utf-8"), "local change")
        backups = list((self.home / ".cache/career-consultant/backups").rglob("SKILL.md"))
        self.assertEqual([b.read_text(encoding="utf-8") for b in backups], ["local change"])

    def test_update_replaces_a_symlink_without_touching_its_target(self):
        target = self.home / "old"
        target.mkdir()
        (target / "SKILL.md").write_text("old", encoding="utf-8")
        self.skill.parent.mkdir(parents=True)
        self.skill.symlink_to(target)
        self.assertEqual(self.install("--update").returncode, 0)
        self.assertFalse(self.skill.is_symlink())
        self.assertEqual((target / "SKILL.md").read_text(encoding="utf-8"), "old")

    def test_rejects_unknown_option(self):
        self.assertEqual(self.install("--unknown").returncode, 2)

    def test_installs_for_codex_without_creating_claude_skill(self):
        self.assertEqual(self.install("--codex").returncode, 0)
        self.assertTrue((self.home / ".codex/skills/career-consultant/SKILL.md").is_file())
        self.assertFalse(self.skill.exists())


if __name__ == "__main__":
    unittest.main()
