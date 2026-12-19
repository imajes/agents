"""Private, all-or-nothing publication of independent SQLite snapshots."""
from contextlib import ExitStack, closing
from datetime import datetime, timezone
import hashlib
import json
import sqlite3
import struct
import sys
from uuid import uuid4

from review import summary
from schema_sql import definitions, schema_sql
from storage import (InvalidState, checked, copy_database, encode, pinned, project,
                     rows, validate_schema)

STORES = {"desktop": ".codex-global-state.sqlite", "runtime": "db/state_5.sqlite",
          "service": "db/codex.db"}
LEGACY = {**STORES, "service": "sqlite/codex.db"}
SPLIT = {**STORES, "service_sqlite": LEGACY["service"]}


def inventory(home):
    primary = home / STORES["service"]
    other = home / LEGACY["service"]
    if not primary.exists() and not primary.is_symlink():
        return LEGACY
    if other.exists() and not primary.samefile(other):
        return SPLIT
    return STORES


def stamp():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def write(path, data):
    path.touch(mode=0o600, exist_ok=False)
    path.write_bytes(data)


def fingerprint(db):
    """Compare typed rows without saving text or blobs in the manifest."""
    result = {}
    for kind, name, _ in definitions(db):
        if kind != "table":
            continue
        table = '"' + name.replace('"', '""') + '"'
        # Sorting row digests keeps duplicates and ignores scan order, including
        # WITHOUT ROWID tables. Never put arbitrary table names in CLI output.
        hashes = []
        for row in db.execute(f"SELECT * FROM {table}"):
            digest = hashlib.sha256()
            for value in row:
                if value is None:
                    digest.update(b"N")
                elif isinstance(value, int):
                    digest.update(b"I" + struct.pack(">q", value))
                elif isinstance(value, float):
                    digest.update(b"F" + struct.pack(">d", value))
                else:
                    text = isinstance(value, str)
                    data = value.encode() if text else value
                    digest.update((b"T" if text else b"B") + struct.pack(">Q", len(data)))
                    digest.update(data)
            hashes.append(digest.digest())
        total = hashlib.sha256()
        for item in sorted(hashes):
            total.update(item)
        result[name] = [len(hashes), total.hexdigest()]
    return result


def inspect_store(db, label):
    ddl = schema_sql(db)
    if label == "desktop":
        validate_schema(db)
        return ddl, rows(db)
    return ddl, fingerprint(db)


def file_hash(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def save_store(label, source, directory):
    target = directory / (label + ".sqlite")
    target.touch(mode=0o600, exist_ok=False)
    with closing(sqlite3.connect(target)) as destination:
        copy_database(source, destination, timeout=90)
    with closing(sqlite3.connect(target.as_uri() + "?mode=ro&immutable=1", uri=True)) as reopened:
        checked(reopened)
        ddl, contents = inspect_store(reopened, label)
        if inspect_store(source, label) != (ddl, contents):
            raise InvalidState("reopened backup differs from source")
    write(directory / (target.name + ".schema.sql"), ddl)
    if label == "desktop":
        write(directory / "desktop.json", (encode(project(contents)) + "\n").encode())


def bundle(home, parent):
    home = home.resolve(strict=True)
    parent = parent.resolve(strict=True)
    if parent.is_relative_to(home):
        raise InvalidState("choose a private destination outside the operational home")
    generation = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-") + uuid4().hex
    staging = parent / (".pending-" + generation)
    staging.mkdir(mode=0o700)
    sources = inventory(home)
    if sources == SPLIT:
        print("codex-state: distinct db/codex.db and sqlite/codex.db detected, capturing both", file=sys.stderr)
    pins = {}
    with ExitStack() as stack:
        views = {}
        for label, relative in sources.items():
            source = home / relative
            if source.resolve(strict=True) != source or not source.is_file():
                raise InvalidState("expected regular operational databases")
            start = stamp()
            views[label] = stack.enter_context(pinned(source))
            pins[label] = [start, stamp()]
        for label, source in views.items():
            save_store(label, source, staging)
    if inventory(home) != sources:
        raise InvalidState("service database layout changed during capture")
    files = {path.name: file_hash(path) for path in staging.iterdir()}
    manifest = dict(version=2, generation=generation, sources=sources,
                    read_windows_utc=pins, sha256=files)
    write(staging / "manifest.json", (encode(manifest) + "\n").encode())
    final = parent / generation
    if final.exists() or final.is_symlink():
        raise FileExistsError()
    staging.rename(final)
    return final


def verified(directory):
    directory = directory.resolve(strict=True)
    manifest = json.loads((directory / "manifest.json").read_bytes())
    if not isinstance(manifest, dict) or manifest.get("version") not in (1, 2):
        raise InvalidState("unsupported generation")
    sources = LEGACY if manifest["version"] == 1 else manifest.get("sources")
    if sources not in (LEGACY, STORES, SPLIT):
        raise InvalidState("unknown database layout")
    names = {"desktop.json"} | {label + suffix for label in sources
                                for suffix in (".sqlite", ".sqlite.schema.sql")}
    if (not isinstance(manifest.get("read_windows_utc"), dict)
            or set(manifest["read_windows_utc"]) != set(sources)
            or manifest.get("generation") != directory.name
            or not isinstance(manifest.get("sha256"), dict)
            or set(manifest["sha256"]) != names
            or {p.name for p in directory.iterdir()} != names | {"manifest.json"}):
        raise InvalidState("invalid or incomplete generation")
    for name in names:
        path = directory / name
        if path.is_symlink() or not path.is_file() or file_hash(path) != manifest["sha256"][name]:
            raise InvalidState("generation checksum mismatch")
    data = {}
    for label in sources:
        target = directory / (label + ".sqlite")
        with closing(sqlite3.connect(target.as_uri() + "?mode=ro&immutable=1", uri=True)) as db:
            checked(db)
            ddl, contents = inspect_store(db, label)
            if ddl != (directory / (target.name + ".schema.sql")).read_bytes():
                raise InvalidState("schema sidecar mismatch")
            if label == "desktop":
                contents = project(contents)
                if (encode(contents) + "\n").encode() != (directory / "desktop.json").read_bytes():
                    raise InvalidState("scoped settings mismatch")
            # The old three-store format called sqlite/codex.db "service".
            # Compare by actual path across migrations and split layouts.
            key = "service_sqlite" if sources[label] == LEGACY["service"] else label
            data[key] = (ddl, contents)
    return data


def compare(before, after):
    old, new = verified(before), verified(after)
    lines = []
    for label in sorted(old.keys() | new.keys()):
        if label not in old or label not in new:
            action = "added" if label in new else "absent"
            lines.append(f"{SPLIT[label]} {action} in newer capture\n")
            continue
        ddl, left = old[label]
        updated, right = new[label]
        if ddl != updated:
            lines.append(f"{label} schema changed\n")
        if label == "desktop":
            lines.append(summary(left, right))
        else:
            changed = sum(left.get(k) != right.get(k) for k in left.keys() | right.keys())
            if changed:
                lines.append(f"{label} tables changed: {changed}\n")
    return "".join(lines)
