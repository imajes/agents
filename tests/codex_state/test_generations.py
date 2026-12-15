from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import json
import sqlite3
import subprocess
import sys
import unittest
from unittest.mock import patch

if __package__:
    from .fixtures import CACHE, OWNER, SCRIPT, retained_directory, sample, write
else:
    from fixtures import CACHE, OWNER, SCRIPT, retained_directory, sample, write

sys.path.insert(0, str(SCRIPT.parent))
import generations as g


class Generations(unittest.TestCase):
    def setUp(self):
        self.root = retained_directory("generation ")
        self.home = self.root / "home"
        for name in ("db", "sqlite", "db/to-merge"):
            (self.home / name).mkdir(parents=True)
        self.out = self.root / "snapshots"
        self.out.mkdir()
        self.desktop, self.runtime, self.service = (self.home / p for p in g.STORES.values())
        write(self.desktop, sample())
        for path in (self.runtime, self.service):
            with closing(sqlite3.connect(path)) as db:
                db.executescript("""
                    PRAGMA user_version=23;
                    CREATE TABLE "PRIVATE_name"(k INTEGER PRIMARY KEY, v) WITHOUT ROWID;
                    INSERT INTO "PRIVATE_name" VALUES (1, 'PRIVATE_body'), (2, x'00ff'), (3, NULL);
                    CREATE VIEW v AS SELECT k FROM "PRIVATE_name";
                    CREATE INDEX ix ON "PRIVATE_name"(v);
                    CREATE TRIGGER tr AFTER INSERT ON "PRIVATE_name" BEGIN SELECT 1; END;
                """)
        (self.home / "db/to-merge/state_5.sqlite").write_bytes(b"invalid")
        (self.home / "state_5.sqlite").write_bytes(b"invalid")

    def cli(self, *args, ok=True):
        proc = subprocess.run([sys.executable, "-B", SCRIPT, *args], capture_output=True, timeout=20)
        self.assertEqual(proc.returncode == 0, ok, proc.stderr)
        self.assertNotIn(b"PRIVATE", proc.stderr + proc.stdout)
        return proc.stdout.decode()

    def test_generation_and_ddl(self):
        folder = self.out / self.cli("bundle", self.home, self.out).strip()
        self.assertEqual(self.cli("verify", folder), "")
        self.assertEqual(len(list(folder.iterdir())), 8)
        self.assertEqual(folder.stat().st_mode & 0o777, 0o700)
        for p in folder.iterdir():
            self.assertFalse(p.stat().st_mode & 0o077)
        meta = json.loads((folder / "manifest.json").read_bytes())
        self.assertEqual(set(meta["read_windows_utc"]), set(g.STORES))
        for label in g.STORES:
            ddl = (folder / (label + ".sqlite.schema.sql")).read_bytes()
            self.assertNotIn(b"PRIVATE_body", ddl)
            with closing(sqlite3.connect(":memory:")) as db:
                db.executescript(ddl.decode())
                self.assertEqual(g.schema_sql(db), ddl)
        (folder / "service.sqlite").write_bytes(b"tampered")
        self.cli("verify", folder, ok=False)

    def test_wal_views_pinned_before_first_backup(self):
        original = g.save_store
        with closing(sqlite3.connect(self.runtime)) as writer:
            writer.executescript("PRAGMA journal_mode=WAL; PRAGMA wal_autocheckpoint=0; CREATE TABLE one(x);")

            def save(label, db, dest):
                if label == "desktop":
                    writer.executescript("CREATE TABLE two(y);")
                original(label, db, dest)

            with patch.object(g, "save_store", save):
                folder = g.bundle(self.home, self.out)
            ddl, _ = g.verified(folder)["runtime"]
            self.assertIn(b"TABLE one", ddl)
            self.assertNotIn(b"TABLE two", ddl)
            second = g.bundle(self.home, self.out)
            self.assertIn("runtime schema changed", self.cli("compare", folder, second))

    def test_same_count_different_type_and_cache_noise(self):
        first = g.bundle(self.home, self.out)
        with closing(sqlite3.connect(self.desktop)) as db, db:
            db.execute("UPDATE settings SET value=? WHERE key=?", (json.dumps(sample(20)[OWNER, CACHE]), CACHE))
        second = g.bundle(self.home, self.out)
        self.assertEqual(self.cli("compare", first, second), "")
        with closing(sqlite3.connect(self.runtime)) as db, db:
            db.execute('UPDATE "PRIVATE_name" SET v=CAST(v AS BLOB) WHERE k=1')
        third = g.bundle(self.home, self.out)
        self.assertEqual(self.cli("compare", second, third), "runtime tables changed: 1\n")

    def test_failures_do_not_publish(self):
        good = g.bundle(self.home, self.out)
        self.cli("bundle", self.home, self.home / "db", ok=False)
        self.service.write_bytes(b"corrupt")
        self.cli("bundle", self.home, self.out, ok=False)
        self.assertEqual([p for p in self.out.iterdir() if not p.name.startswith(".")], [good])
        self.cli("verify", good)
        pending = next(self.out.glob(".pending-*"))
        self.cli("verify", pending, ok=False)

    def test_concurrent_publication(self):
        with ThreadPoolExecutor(max_workers=2) as executor:
            paths = list(executor.map(lambda _: g.bundle(self.home, self.out), range(2)))
        self.assertNotEqual(*paths)
        self.assertEqual(self.cli("compare", *paths), "")

    def test_split_catalog_preserves_both_and_compares_by_source(self):
        first = g.bundle(self.home, self.out)
        second_source = self.home / "sqlite/codex.db"
        with closing(sqlite3.connect(second_source)) as db:
            db.executescript("CREATE TABLE other(k); INSERT INTO other VALUES(42);")
        second = self.out / self.cli("bundle", self.home, self.out).strip()
        self.assertEqual(set(g.verified(second)), set(g.SPLIT))
        self.assertEqual(self.cli("compare", first, second), "sqlite/codex.db added in newer capture\n")
        with closing(sqlite3.connect((second / "service_sqlite.sqlite").as_uri() +
                                     "?immutable=1", uri=True)) as db:
            self.assertEqual(db.execute("SELECT k FROM other").fetchall(), [(42,)])
        manifest = second / "manifest.json"
        meta = json.loads(manifest.read_bytes())
        self.assertEqual(meta["sources"], g.SPLIT)
        meta["sources"]["service_sqlite"] = "../private.sqlite"
        manifest.write_text(json.dumps(meta))
        self.cli("verify", second, ok=False)

    def test_original_path_and_version_one_generation(self):
        self.service.rename(self.home / "sqlite/codex.db")
        original = g.bundle(self.home, self.out)
        manifest = original / "manifest.json"
        meta = json.loads(manifest.read_bytes())
        self.assertEqual(meta.pop("sources"), g.LEGACY)
        meta["version"] = 1
        manifest.write_text(json.dumps(meta))
        self.cli("verify", original)
        self.assertEqual(self.cli("compare", original, g.bundle(self.home, self.out)), "")
        with closing(sqlite3.connect(self.service)) as db:
            db.execute("CREATE TABLE moved(k)")
        split = g.bundle(self.home, self.out)
        self.assertEqual(self.cli("compare", original, split), "db/codex.db added in newer capture\n")

    def test_alias_captured_once(self):
        (self.home / "sqlite/codex.db").symlink_to(self.service)
        self.assertEqual(set(g.verified(g.bundle(self.home, self.out))), set(g.STORES))
