"""Emit compact Beads context for Codex SessionStart, including post-compaction."""

import json
import os
from pathlib import Path
import subprocess
import sys

BD = "/opt/homebrew/bin/bd"
GUIDE = "Use the global $beads-guide for project work."
RECOVERY = "Use the current installed bd. Never download or use an older version. Report the blocker if recovery fails."


def read_bd(cwd, *args):
    return subprocess.run(
        [BD, "--readonly", "--sandbox", *args], cwd=cwd,
        capture_output=True, text=True, timeout=10, check=False,
    )


def context(event):
    cwd = Path(event["cwd"])
    if not cwd.is_absolute() or not cwd.is_dir():
        raise ValueError("The working directory is unavailable.")
    location = read_bd(cwd, "where", "--json")
    result = json.loads(location.stdout or "{}")
    if location.returncode:
        if result.get("error") == "no_beads_directory":
            if os.environ.get("BEADS_DIR") or os.environ.get("BEADS_DB"):
                return f"The explicit Beads override did not resolve. Stop project work and check the configured owner. {GUIDE}"
            for directory in (cwd, *cwd.parents):
                if directory == Path.home():
                    break  # ~/.beads is also the user-level machine state directory.
                if os.path.lexists(directory / ".beads"):
                    return f"Beads could not resolve {directory / '.beads'}. Stop project work and repair the tracker. {GUIDE}"
            return f"No Beads tracker resolved here. For project work, establish the owning tracker with $make-ready. {GUIDE}"
        raise RuntimeError(location.stderr.strip() or result.get("message") or "bd where failed")
    tracker = Path(result["path"])
    text = f"Beads tracker {tracker} (prefix {result.get('prefix')}). {GUIDE}"
    override = tracker / "PRIME.md"
    if override.is_file():
        text += f" Read the project workflow at {override}."
    metadata = json.loads((tracker / "metadata.json").read_text())
    if metadata.get("dolt_mode") == "embedded":
        # Limit background work to the local embedded engine. The agent verifies
        # other backends in the working session with that project's permissions.
        probe = read_bd(cwd, "list", "--limit", "1", "--json")
        if probe.returncode:
            raise RuntimeError(probe.stderr.strip() or "bd list failed")
        memories = read_bd(cwd, "prime", "--memories-only", "--max-memories", "3", "--max-memory-chars", "900")
        if memories.returncode:
            raise RuntimeError(memories.stderr.strip() or "bd prime failed")
        heading = memories.stdout.find("\n### ")
        if heading >= 0:
            text += "\nProject memories (browse with bd memories):" + memories.stdout[heading:heading + 1300].rstrip()
    return text


def main():
    try:
        event = json.load(sys.stdin)
        if event.get("hook_event_name") != "SessionStart":
            return
        message = context(event)
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.TimeoutExpired) as error:
        message = f"Beads context failed. Stop project work and resolve the tracker error. {str(error)[:450]} {RECOVERY} {GUIDE}"
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": message}}))


if __name__ == "__main__":
    main()
