"""Deterministic SQLite DDL for private captures and the Codex Git hooks.

Source: ~/.agents/incubator/codex-state/scripts/schema_sql.py
The copy in ~/.codex/bin is standalone so a checkout needs no installed skill.
"""
import sqlite3
from contextlib import closing


def definitions(db):
    rows = db.execute("""
        SELECT type, name, sql FROM sqlite_schema
        WHERE name NOT GLOB 'sqlite_*' AND sql IS NOT NULL
        ORDER BY CASE type WHEN 'table' THEN 0 WHEN 'view' THEN 1
                           WHEN 'index' THEN 2 WHEN 'trigger' THEN 3 ELSE 4 END,
                 name COLLATE BINARY
    """).fetchall()
    if not rows or any(kind not in ("table", "index", "view", "trigger")
                       or ddl.upper().startswith("CREATE VIRTUAL TABLE")
                       for kind, _, ddl in rows):
        raise ValueError("unsupported or empty SQLite schema")
    return rows


def schema_sql(db):
    """Use a pinned read. Exclude row data, file paths, schema cookies and timestamps."""
    objects = definitions(db)
    header = [f"PRAGMA {key} = {db.execute('PRAGMA ' + key).fetchone()[0]};"
              for key in ("application_id", "user_version")]
    body = "\n\n".join(ddl + ";" for _, _, ddl in objects)
    return ("\n".join(header) + "\n\n" + body + "\n").encode("utf-8")


def read_schema(path):
    with closing(sqlite3.connect(path.resolve(strict=True).as_uri() + "?mode=ro",
                                 uri=True, timeout=3)) as db:
        db.execute("PRAGMA trusted_schema=OFF")
        db.execute("PRAGMA query_only=ON")
        db.execute("BEGIN")
        return schema_sql(db)


def operational_schema(path):
    """A dormant WAL store may have no shared-memory file in a read-only sandbox."""
    try:
        return read_schema(path)
    except sqlite3.OperationalError as exc:
        if getattr(exc, "sqlite_errorcode", None) != sqlite3.SQLITE_CANTOPEN:
            raise

    def signature():
        result = []
        for suffix in ("", "-wal", "-shm", "-journal"):
            try:
                info = path.with_name(path.name + suffix).stat()
            except FileNotFoundError:
                result.append(None)
                continue
            if suffix and (info.st_size or suffix == "-shm"):
                raise ValueError("unreadable database with live journal or shared memory")
            result.append((info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns))
        return result

    before = signature()
    with closing(sqlite3.connect(path.resolve(strict=True).as_uri() + "?mode=ro&immutable=1",
                                 uri=True)) as db:
        db.execute("PRAGMA trusted_schema=OFF")
        result = schema_sql(db)
    if before != signature():
        raise ValueError("dormant database changed while reading schema")
    return result
