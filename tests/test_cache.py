import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skill/career-consultant/scripts/cache.py"
FILE = "knowledge/perfil.md"


class CacheTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.tmp = Path(temporary.name)
        self.env = dict(os.environ, CAREER_CACHE=str(self.tmp / "cache"))
        self.download = self.tmp / "download.md"
        self.download.write_text("v1", encoding="utf-8")

    def run_cache(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(SCRIPT), *args], env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout.strip()

    def cached(self):
        return Path(self.run_cache("path", FILE))

    def test_unknown_file_is_stale_and_becomes_fresh_after_put(self):
        self.assertTrue(self.run_cache("check", FILE, "id1", "t1").startswith("stale"))
        self.run_cache("put", FILE, "id1", "t1", str(self.download))
        self.assertTrue(self.run_cache("check", FILE, "id1", "t1").startswith("fresh"))

    def test_new_remote_version_is_stale(self):
        self.run_cache("put", FILE, "id1", "t1", str(self.download))
        self.assertTrue(self.run_cache("check", FILE, "id2", "t1").startswith("stale"))
        self.assertTrue(self.run_cache("check", FILE, "id1", "t2").startswith("stale"))

    def test_download_never_overwrites_a_local_edit(self):
        self.run_cache("put", FILE, "id1", "t1", str(self.download))
        self.cached().write_text("edited", encoding="utf-8")
        self.assertIn("local edit", self.run_cache("check", FILE, "id2", "t2"))
        self.run_cache("put", FILE, "id2", "t2", str(self.download), ok=False)
        self.assertEqual(self.cached().read_text(encoding="utf-8"), "edited")

    def test_commit_records_the_uploaded_edit(self):
        self.run_cache("put", FILE, "id1", "t1", str(self.download))
        self.cached().write_text("edited", encoding="utf-8")
        self.assertIn("size:6", self.run_cache("ref", FILE))
        self.run_cache("commit", FILE, "id2", "t2")
        self.assertTrue(self.run_cache("check", FILE, "id2", "t2").startswith("fresh"))

    def test_paths_cannot_escape_the_cache(self):
        self.run_cache("put", "../../outside.md", "id1", "t1", str(self.download), ok=False)
        self.assertFalse((self.tmp / "outside.md").exists())

    def test_root_and_folder_ids_persist(self):
        self.run_cache("root", "R")
        self.run_cache("folder", "knowledge", "K")
        self.assertEqual(self.run_cache("root"), "R")
        self.assertEqual(self.run_cache("folder", "knowledge"), "K")


if __name__ == "__main__":
    unittest.main()
