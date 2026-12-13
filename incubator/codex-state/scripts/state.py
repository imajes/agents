#!/usr/bin/env python3
"""Capture Codex Desktop's settings without modifying the source or an older capture."""
import argparse
import hashlib
import json
import sqlite3
import sys
import time
from contextlib import closing
from pathlib import Path

from policy import Number, credential, recognized_cache


class InvalidState(Exception):
    """Only fixed, content-free messages are safe for the CLI."""


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise InvalidState("duplicate JSON field")
    return obj


def invalid_constant(_):
    raise InvalidState("non-finite JSON number")


def parse(raw):
    return json.loads(raw, object_pairs_hook=unique, parse_int=Number, parse_float=Number,
                      parse_constant=invalid_constant)


def encode(value, depth=0, *, pretty=True):
    """Emit strict JSON. Object ordering is stable, array order and numeric tokens are original."""
    if isinstance(value, Number):
        return str(value)
    if not isinstance(value, (dict, list)) or not value:
        return json.dumps(value, ensure_ascii=False, allow_nan=False)
    indent = "\n" + "  " * depth if pretty else ""
    child = indent + "  " if pretty else ""
    space = ": " if pretty else ":"
    if isinstance(value, dict):
        left, right = "{", "}"
        items = (json.dumps(k, ensure_ascii=False) + space + encode(value[k], depth+1, pretty=pretty)
                 for k in sorted(value))
    else:
        left, right = "[", "]"
        items = (encode(v, depth+1, pretty=pretty) for v in value)
    return left + child + ("," + child).join(items) + indent + right


def checked(db):
    db.execute("PRAGMA trusted_schema=OFF")
    db.execute("PRAGMA query_only=ON")
    db.execute("PRAGMA temp_store=MEMORY")
    if db.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
        raise InvalidState("SQLite integrity check failed")


def schema(db):
    return (db.execute("SELECT type,name,tbl_name,sql FROM sqlite_schema ORDER BY type,name").fetchall(),
            db.execute("PRAGMA application_id").fetchone(), db.execute("PRAGMA user_version").fetchone())


def validate_schema(db):
    objects = schema(db)[0]
    if len(objects) != 1 or objects[0][:3] != ("table", "settings", "settings"):
        raise InvalidState("unexpected SQLite objects")
    expected = "CREATE TABLE settings(scope TEXT NOT NULL,key TEXT NOT NULL,value TEXT NOT NULL,PRIMARY KEY(scope,key)) WITHOUT ROWID"
    if "".join(objects[0][3].lower().split()) != "".join(expected.lower().split()):
        raise InvalidState("settings schema changed")


def rows(db):
    return db.execute("SELECT scope,key,value FROM settings ORDER BY scope,key").fetchall()


def snapshot(source, target=None):
    """Pin one read transaction including committed WAL pages. Never open the source writable."""
    deadline = time.monotonic() + 15

    def limit(status, remaining, total):
        if status != sqlite3.SQLITE_DONE and time.monotonic() > deadline:
            raise InvalidState("SQLite backup timed out")

    uri = source.resolve(strict=True).as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True, timeout=3)) as src, \
            closing(sqlite3.connect(target or ":memory:")) as dst:
        src.execute("PRAGMA query_only=ON")
        src.execute("PRAGMA trusted_schema=OFF")
        src.execute("PRAGMA temp_store=MEMORY")
        src.execute("BEGIN")
        original = schema(src)
        src.backup(dst, pages=256, progress=limit)
        checked(dst)
        if schema(dst) != original:
            raise InvalidState("backup metadata mismatch")
        validate_schema(dst)
        result = rows(dst)
        if rows(src) != result:
            raise InvalidState("backup row mismatch")
    return result


def digest(value):
    return hashlib.sha256(encode(value, pretty=False).encode("utf-8")).hexdigest()


def protect(key, value):
    if credential(key):
        return {"$codex-state-private-sha256": digest(value)}
    if isinstance(value, dict):
        return {k: protect(k, v) for k, v in value.items()}
    if isinstance(value, list):
        return [protect("", v) for v in value]
    return value


def project(records):
    scopes = {}
    for scope, key, raw in records:
        if any(type(x) is not str for x in (scope, key, raw)):
            raise InvalidState("non-text settings row")
        value = parse(raw)
        if recognized_cache(scope, key, value):
            continue
        if key.startswith("chatgpt-search-results-"):
            print("codex-state: unfamiliar search store retained", file=sys.stderr)
        scopes.setdefault(scope, {})[key] = protect(key, value)
    return scopes


def capture(source, destination):
    # A new directory is the no-clobber boundary. Publish the JSON last.
    destination.mkdir(mode=0o700)
    pending = destination / "pending.sqlite"
    pending.touch(mode=0o600, exist_ok=False)
    records = snapshot(source, pending)
    with closing(sqlite3.connect(pending.as_uri() + "?mode=ro", uri=True)) as db:
        checked(db)
        validate_schema(db)
        if rows(db) != records:
            raise InvalidState("reopened backup differs")
    pending.rename(destination / "state.sqlite")
    data = (encode(project(records)) + "\n").encode("utf-8")
    text = destination / "pending.json"
    text.touch(mode=0o600, exist_ok=False)
    text.write_bytes(data)
    text.rename(destination / "state.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    save = commands.add_parser("capture", help="create a new private directory with SQLite and scoped JSON")
    save.add_argument("source", type=Path)
    save.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        capture(args.source, args.destination.absolute())
    except InvalidState as error:
        print(f"codex-state: {error}", file=sys.stderr)
        return 1
    except FileExistsError:
        print("codex-state: destination exists, choose a fresh directory", file=sys.stderr)
        return 1
    except (OSError, sqlite3.Error, ValueError, RecursionError, TypeError):
        print("codex-state: unable to read, validate or write state", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
