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
import storage as state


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
        self.assertEqual({p.name for p in self.dest.iterdir()}, {"state.json", "state.sqlite"})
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

    def test_authored_and_organization_round_trip(self):
        from fixtures import CACHE
        self.cli("capture", self.source, self.dest)
        scoped = json.loads((self.dest / "state.json").read_bytes())
        with closing(sqlite3.connect(self.dest / "state.sqlite")) as src, \
                closing(sqlite3.connect(self.root / "restore.sqlite")) as dst:
            src.backup(dst)
            restored = {(s, k): json.loads(v) for s, k, v in state.rows(dst)}
        self.assertEqual(restored, self.data)
        self.assertEqual({(s, k): v for s in scoped for k, v in scoped[s].items()},
                         {p: v for p, v in self.data.items() if p[1] != CACHE})
        store = scoped[OWNER]
        self.assertNotIn("PRIVATE_HALF_WRITTEN", json.dumps(store["prompt-history"]))
        thread = store["draft-thread-identities-v1"]["draft"]
        self.assertEqual(store["orbit-message-draft-documents-v1"][thread]["document"],
                         store["composer-prompt-drafts-v2"]["draft"]["document"])
        self.assertEqual(store["thread-project-assignments"][thread]["projectId"], "two")

    def test_positive_changes(self):
        base = state.encode(state.project(state.snapshot(self.source)))
        edits = [
            ("prompt-history", {"group": [{"markdown": "changed", "document": {"v": 1}}]}),
            ("composer-prompt-drafts-v2", {"draft": {"text": "one more character"}}),
            ("future", {"unique": {"novel": 42}}),
            ("heartbeat-thread-permissions-by-id", {"thread": {"networkAccess": True}}),
            ("project-order", ["two", "two", "one"]),
            ("thread-project-assignments", {"thread": {"projectId": "one"}}),
        ]
        for i, (key, value) in enumerate(edits):
            path = self.root / f"edit{i}"
            write(path, {**self.data, (OWNER, key): value})
            self.assertNotEqual(base, state.encode(state.project(state.snapshot(path))))

    def test_unfamiliar_cache_is_visible(self):
        from fixtures import CACHE
        for i, (scope, key, level, field, new) in enumerate([
            (OWNER, CACHE, 0, "draft", "PRIVATE_NEW"),
            (OWNER, CACHE, 1, "extra", 4),
            (OWNER, CACHE, 2, "future", True),
            (OWNER, CACHE, 2, "kind", "unknown"),
            (OWNER, CACHE, 1, "snippet", {"draft": "PRIVATE_NEW"}),
            ("global", CACHE, 0, "cachedAt", 2),
            (OWNER, CACHE[:-1] + "3", 0, "cachedAt", 2),
        ]):
            cache = sample()[OWNER, CACHE]
            entry = cache["hit"]
            [entry, entry["item"], entry["item"]["payload"]][level][field] = new
            db = self.root / f"unfamiliar{i}"
            write(db, {(scope, key): cache})
            out = self.root / f"out{i}"
            result = self.cli("capture", db, out)
            self.assertIn(b"unfamiliar", result.stderr)
            self.assertEqual(json.loads((out / "state.json").read_bytes())[scope][key], cache)

    def test_credentials_only_in_native_backup(self):
        data = {("atom", "chatgpt-conversation-resume-tokens-v1"): {"thread": "PRIVATE_RESUME"},
                ("global", "electron-mac-push-deregistration-token"): "PRIVATE_PUSH",
                ("global", "future"): [{"apiKey": "PRIVATE_API", "access_token": "PRIVATE_TOKEN",
                                        "password": "PRIVATE_PASSWORD", "token-count": 17}]}
        db = self.root / "secrets"
        write(db, data)
        self.cli("capture", db, self.dest)
        raw = (self.dest / "state.json").read_bytes()
        self.assertNotIn(b"PRIVATE_", raw)
        self.assertEqual(json.loads(raw)["global"]["future"][0]["token-count"], 17)
        self.assertEqual({(s, k): json.loads(v) for s, k, v in state.snapshot(self.dest / "state.sqlite")}, data)

    def test_no_cache_header_or_empty_scope(self):
        from fixtures import CACHE
        only = [("global", "future", "true")]
        self.assertEqual(state.project(only),
                         state.project(only + [(OWNER, CACHE, json.dumps(sample()[OWNER, CACHE]))]))

    def test_offline_summary(self):
        self.cli("capture", self.source, self.dest)
        other = self.root / "current"
        self.data[OWNER, "prompt-history"]["group"][0]["markdown"] = "PRIVATE_NEW"
        self.data[OWNER, "thread-project-assignments"]["thread"]["PRIVATE_PROPERTY"] = 1
        self.data[OWNER, "heartbeat-thread-permissions-by-id"]["thread"]["networkAccess"] = True
        self.data[OWNER, "project-order"] = ["two", "two", "one"]
        self.data[OWNER, "manually-named-thread:PRIVATE_ID"] = "PRIVATE_TITLE"
        self.data["PRIVATE_SCOPE", "PRIVATE_SECRET"] = {"PRIVATE_KEY": "PRIVATE_TOKEN"}
        self.data["global", "theme"] = "light"
        self.data["atom", "future-option"] = 1
        write(other, self.data)
        self.cli("capture", other, self.root / "after")
        inputs = [self.source, other, self.dest / "state.json", self.root / "after/state.json"]
        original = [p.read_bytes() for p in inputs]
        result = self.cli("summary", *inputs[:2])
        self.assertEqual(result.stdout, self.cli("summary", *inputs[2:]).stdout)
        self.assertEqual(result.stderr, b"")
        for label in (b"manually-named-thread", b"prompt-history", b"entry shape changed", b"reordered", b"dark -> light",
                      b"networkAccess=disabled -> networkAccess=enabled", b"value type changed"):
            self.assertIn(label, result.stdout)
        self.assertEqual([p.read_bytes() for p in inputs], original)
        bad = self.root / "bad"
        for content in (b'{"PRIVATE_KEY":[]}', b"PRIVATE_CORRUPT", b'{"a":{},"a":{}}'):
            bad.write_bytes(content)
            result = self.cli("summary", inputs[0], bad, ok=False)
            self.assertEqual(result.stdout, b"")
            self.assertTrue(result.stderr)

    def test_quiet_and_type_sensitive(self):
        other = self.root / "other"
        write(other, sample(2))
        result = self.cli("summary", self.source, other)
        self.assertEqual(result.stdout + result.stderr, b"")
        self.cli("capture", self.source, self.dest)
        result = self.cli("summary", self.source, self.dest / "state.json")
        self.assertEqual(result.stdout + result.stderr, b"")
        previous = None
        for i, value in enumerate(["1", "true", "null", "1.0", '"1"']):
            test = self.root / f"typed{i}"
            test.write_text('{"global":{"flag":' + value + '}}')
            missing = self.root / "absent"
            missing.write_text('{"global":{}}')
            self.assertIn(b"+1 -0 ~0", self.cli("summary", missing, test).stdout)
            if previous:
                self.assertIn(b"+0 -0 ~1", self.cli("summary", previous, test).stdout)
            previous = test

    def test_abrupt_writer_exit(self):
        code = """
import os, sqlite3, sys, json
db = sqlite3.connect(sys.argv[1])
db.execute("PRAGMA journal_mode=WAL")
db.execute("PRAGMA wal_autocheckpoint=0")
db.execute("UPDATE settings SET value=? WHERE key='composer-prompt-drafts-v2'",
           (json.dumps({"draft": {"text": "persisted"}}),))
db.commit()
db.execute("UPDATE settings SET value=? WHERE key='composer-prompt-drafts-v2'",
           (json.dumps({"draft": {"text": "never committed"}}),))
editor = "never sent to SQLite"
os._exit(0)
"""
        subprocess.run([sys.executable, "-B", "-c", code, self.source], check=True, timeout=10)
        self.assertGreater(Path(str(self.source) + "-wal").stat().st_size, 0)
        self.cli("capture", self.source, self.dest)
        data = json.loads((self.dest / "state.json").read_bytes())
        self.assertEqual(data[OWNER]["composer-prompt-drafts-v2"], {"draft": {"text": "persisted"}})
        self.assertEqual(self.cli("summary", self.dest / "state.sqlite", self.dest / "state.json").stdout, b"")
