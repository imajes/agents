"""Invented Codex Desktop settings. No captured app data."""
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "incubator/codex-state/scripts/state.py"


def retained_directory(prefix):
    workspace = os.environ.get("CODEX_STATE_TEST_ROOT")
    if not workspace:
        if not os.environ.get("CODEX_THREAD_ID"):
            raise unittest.SkipTest("Set CODEX_STATE_TEST_ROOT to a private fixture directory")
        resolver = ROOT / "skills/workflow/agent-workspace/scripts/workspace.py"
        workspace = subprocess.check_output(
            [sys.executable, "-B", resolver, "--root", ROOT, "--name", "codex-state", "--create"],
            text=True,
        ).strip()
    return Path(tempfile.mkdtemp(dir=workspace, prefix=prefix))


OWNER = "electron-owner-atoms:" + "a" * 64
CACHE = "chatgpt-search-results-v2"
SCHEMA = """CREATE TABLE settings (
  scope TEXT NOT NULL, key TEXT NOT NULL, value TEXT NOT NULL,
  PRIMARY KEY (scope, key)
) WITHOUT ROWID"""


def sample(clock=1):
    item = dict(id="example", match_kind="match", source_key="source", source_type="conversation",
                title="PRIVATE_TITLE", snippet="PRIVATE_SNIPPET", update_time=2.25,
                payload=dict(kind="conversation", conversation_id="chat", message_id="sent",
                             is_archived=False, is_starred=None))
    draft = {"text": "PRIVATE_HALF_WRITTEN", "document": {"children": [{"text": "unfinished"}]}}
    return {
        (OWNER, CACHE): {"hit": dict(accountId="account", userId="user", cachedAt=clock, item=item)},
        (OWNER, "prompt-history"): {"group": [{"markdown": "PRIVATE_SENT", "document": {"v": 1}}]},
        (OWNER, "composer-prompt-drafts-v2"): {"draft": dict(draft)},
        (OWNER, "draft-thread-identities-v1"): {"draft": "thread"},
        (OWNER, "orbit-message-drafts-v1"): {"thread": "PRIVATE_ORBIT"},
        (OWNER, "orbit-message-draft-documents-v1"): {"thread": dict(draft)},
        (OWNER, "composer-retained-documents-v1"): {"draft": dict(draft)},
        (OWNER, "composer-response-annotation-drafts-v1"): {"thread": dict(draft)},
        (OWNER, "chatgpt-conversation-prompt-drafts-v2"): {"chat": {"prompt": "PRIVATE_UNSENT"}},
        (OWNER, "thread-project-assignments"): {"thread": {"projectId": "two"}},
        (OWNER, "local-projects"): {"two": {"title": "PRIVATE_PROJECT"}},
        (OWNER, "heartbeat-thread-permissions-by-id"): {"thread": {"networkAccess": False}},
        (OWNER, "project-order"): ["two", "one", "two"],
        ("global", "future-option"): {"é": True, "nested": [None, 1, False]},
        ("atom", "future-option"): None,
        ("global", "theme"): "dark",
    }


def write(path, rows):
    db = sqlite3.connect(path)
    with db:
        db.execute(SCHEMA)
        db.execute("PRAGMA application_id=37")
        db.execute("PRAGMA user_version=8")
        db.executemany("INSERT INTO settings VALUES(?,?,?)",
                       [(s, k, json.dumps(v)) for (s, k), v in rows.items()])
    db.close()
