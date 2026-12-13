import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest

from fixtures import OWNER, sample, write
from test_state import SCRIPT


class GitTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(dir=os.environ["CODEX_STATE_TEST_ROOT"], prefix="git space "))
        self.path = self.root / "Desktop state.sqlite"
        self.env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                        TMPDIR=str(self.root), SQLITE_TMPDIR=str(self.root))
        self.driver = shlex.join([sys.executable, "-B", str(SCRIPT), "textconv", "--"])
        self.git("init", "-q")
        (self.root / ".gitattributes").write_text('"Desktop state.sqlite" diff=codex-state\n')
        self.git("add", "--", ".gitattributes")
        self.data = sample()
        self.data["PRIVATE_SCOPE", "PRIVATE_LABEL"] = {"token": "PRIVATE_TOKEN", "title": "PRIVATE_TITLE"}
        self.save(1, self.data)
        self.commit("base")

    def git(self, *args):
        proc = subprocess.run(["git", "-C", self.root, "-c", "user.name=Fixture",
                               "-c", "user.email=fixture@example.invalid", "-c", "core.hooksPath=/dev/null",
                               "-c", "diff.codex-state.textconv=" + self.driver, *args],
                              env=self.env, capture_output=True, timeout=15)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertNotIn(b"PRIVATE_", proc.stdout + proc.stderr)
        return proc.stdout

    def save(self, number, data):
        candidate = self.root / f"candidate {number}.sqlite"
        write(candidate, data)
        candidate.replace(self.path)

    def commit(self, name):
        self.git("add", "--", self.path.name)
        self.git("commit", "-qm", name)

    def diff(self, *args):
        return self.git("diff", "--textconv", "-U0", *args, "--", self.path.name)

    def test_textconv(self):
        from fixtures import CACHE
        self.data[OWNER, CACHE] = sample(2)[OWNER, CACHE]
        self.save(2, self.data)
        self.assertEqual(self.diff(), b"")
        self.commit("cache")
        self.assertEqual(self.diff("HEAD~1", "HEAD"), b"")
        self.data["global", "theme"] = "light"
        self.save(3, self.data)
        expected = [b"-global / theme = dark", b"+global / theme = light"]
        self.assertEqual(self.diff().splitlines()[-2:], expected)
        self.commit("preference")
        self.assertEqual(self.diff("HEAD~2", "HEAD").splitlines()[-2:], expected)
        self.assertEqual(self.git("status", "--porcelain", "--", self.path.name), b"")

    def test_permission_and_authored_changes(self):
        self.data[OWNER, "heartbeat-thread-permissions-by-id"]["thread"]["networkAccess"] = True
        self.data[OWNER, "prompt-history"]["group"][0]["markdown"] = "PRIVATE_NEW"
        self.data[OWNER, "composer-prompt-drafts-v2"]["draft"]["text"] = "PRIVATE_EDIT"
        self.data["PRIVATE_SCOPE", "PRIVATE_LABEL"]["token"] = "PRIVATE_ROTATED"
        self.save(2, self.data)
        patch = self.diff()
        for label in (b"networkAccess=enabled", b"networkAccess=disabled", b"prompt-history",
                      b"composer-prompt-drafts-v2", b"other-settings-"):
            self.assertIn(label, patch)

    def test_summary_preserves_partial_index_and_needs_no_external_tools(self):
        self.data["global", "theme"] = "light"
        self.save(2, self.data)
        self.git("add", "--", self.path.name)
        self.data["global", "theme"] = "system"
        self.save(3, self.data)
        before = self.git("ls-files", "--stage"), self.path.read_bytes(), self.git("rev-parse", "HEAD")
        result = subprocess.run([sys.executable, "-B", SCRIPT, "summary", self.path, self.path],
                                env=dict(self.env, PATH=""), cwd=self.root, capture_output=True, timeout=10)
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, b"", b""))
        self.assertEqual(before, (self.git("ls-files", "--stage"), self.path.read_bytes(),
                                  self.git("rev-parse", "HEAD")))
