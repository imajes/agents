import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing

from fixtures import OWNER, sample, write

SCRIPT = Path(__file__).resolve().parents[2] / "incubator/codex-state/scripts/state.py"
sys.path.insert(0, str(SCRIPT.parent))
import state


class StateTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(dir=os.environ["CODEX_STATE_TEST_ROOT"], prefix="state test "))
        self.source = self.root / "original #?.sqlite"
        self.dest = self.root / "private capture"
        self.data = sample()
        write(self.source, self.data)

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, "-B", SCRIPT, *args], capture_output=True, timeout=25)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        self.assertNotIn(b"PRIVATE_", result.stdout + result.stderr)
        return result

    def test_capture(self):
        before = self.source.read_bytes()
        self.cli("capture", self.source, self.dest)
        second = self.root / "repeat"
        self.cli("capture", self.source, second)
        self.assertEqual(self.source.read_bytes(), before)
        out = self.dest / "state.json"
        self.assertEqual(out.read_bytes(), (second / out.name).read_bytes())
        self.assertEqual(self.dest.stat().st_mode & 0o777, 0o700)
        for file in self.dest.iterdir():
            self.assertEqual(file.stat().st_mode & 0o077, 0)
        scopes = json.loads(out.read_bytes())
        self.assertEqual(list(scopes), sorted(scopes))
        self.assertIsNone(scopes["atom"]["future-option"])
        self.assertNotIn("theme", scopes["atom"])
        self.assertEqual(scopes["global"]["future-option"], self.data["global", "future-option"])
        self.assertEqual(scopes[OWNER]["project-order"], ["two", "one", "two"])

    def test_failure_preserves_prior_capture(self):
        self.cli("capture", self.source, self.dest)
        original = {f.name: f.read_bytes() for f in self.dest.iterdir()}
        self.cli("capture", self.source, self.dest, ok=False)
        for idx, sql in enumerate(["UPDATE settings SET value='PRIVATE_INVALID'",
                                   """UPDATE settings SET value='{"a":1,"a":2}'""",
                                   "UPDATE settings SET value='NaN'",
                                   "UPDATE settings SET value=x'ff'",
                                   "ALTER TABLE settings ADD COLUMN other TEXT",
                                   "CREATE TABLE extra(x)"]):
            path = self.root / f"bad{idx}.sqlite"
            write(path, sample())
            with closing(sqlite3.connect(path)) as db, db:
                db.execute(sql)
            out = self.root / f"failed{idx}"
            self.cli("capture", path, out, ok=False)
            self.assertFalse((out / "state.json").exists())
        missing = self.root / "missing"
        self.cli("capture", missing, self.root / "failed", ok=False)
        self.assertFalse(missing.exists())
        self.assertEqual(original, {f.name: f.read_bytes() for f in self.dest.iterdir()})

    def test_committed_wal_and_isolated_restore(self):
        with closing(sqlite3.connect(self.source)) as writer:
            writer.execute("PRAGMA journal_mode=WAL")
            writer.execute("PRAGMA wal_autocheckpoint=0")
            main = self.source.read_bytes()
            writer.execute("INSERT INTO settings VALUES('atom','committed','true')")
            writer.commit()
            self.assertEqual(main, self.source.read_bytes())
            writer.execute("INSERT INTO settings VALUES('atom','uncommitted','true')")
            self.cli("capture", self.source, self.dest)
            writer.rollback()
            writer.execute("INSERT INTO settings VALUES('atom','later','true')")
            writer.commit()
        backup = self.dest / "state.sqlite"
        with closing(sqlite3.connect(backup.as_uri() + "?mode=ro", uri=True)) as src, \
                closing(sqlite3.connect(self.root / "restored.sqlite")) as restored:
            src.backup(restored)
            self.assertEqual(restored.execute("PRAGMA integrity_check").fetchall(), [("ok",)])
            with closing(sqlite3.connect(self.source)) as source:
                self.assertEqual(state.schema(restored), state.schema(source))
                self.assertEqual(state.rows(restored), [r for r in state.rows(source) if r[1] != "later"])
            atom = state.project(state.rows(restored))["atom"]
            self.assertIs(atom["committed"], True)
            self.assertNotIn("uncommitted", atom)
            self.assertNotIn("later", atom)

    def test_numbers(self):
        raw = '[0.123456789012345678901,-0,1e400,12345678901234567890,"1",true,null]'
        self.assertEqual(state.encode(state.parse(raw), pretty=False), raw)

    def test_cache_only(self):
        from fixtures import CACHE
        self.cli("capture", self.source, self.dest)
        other = self.root / "new.sqlite"
        write(other, dict(reversed(list(sample(2).items()))))
        self.cli("capture", other, self.root / "other")
        first = (self.dest / "state.json").read_bytes()
        self.assertNotIn(CACHE.encode(), first)
        self.assertEqual(first, (self.root / "other/state.json").read_bytes())
        self.assertNotEqual((self.dest / "state.sqlite").read_bytes(),
                            (self.root / "other/state.sqlite").read_bytes())
