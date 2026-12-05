"""Inspect or prepare one explicitly selected project directory for Git and Beads."""

import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

POINTER = "Use Beads for all project work. Follow the user-wide beads-guide skill at `~/.agents/skills/workflow/beads-guide/SKILL.md`."


def run(cwd, *args, check=True):
    result = subprocess.run(args, cwd=cwd, text=True, capture_output=True, check=False)
    if check and result.returncode:
        raise ValueError(result.stderr.strip() or result.stdout.strip() or f"{args[0]} exited {result.returncode}")
    return result


def locate(path):
    p = run(path, "bd", "--sandbox", "--readonly", "where", "--json", check=False)
    data = json.loads(p.stdout or "{}")
    if p.returncode == 0:
        return Path(data["path"]).resolve()
    if data.get("error") != "no_beads_directory":
        raise ValueError(p.stderr.strip() or data.get("message") or "bd where failed")
    return None


def git_root(path):
    p = run(path, "git", "rev-parse", "--show-toplevel", check=False)
    if p.returncode == 0:
        return Path(p.stdout.strip()).resolve()
    if "not a git repository" in p.stderr.lower():
        return None
    raise ValueError(p.stderr.strip())


def verify_store(path):
    run(path, "bd", "--sandbox", "--readonly", "list", "--limit", "1", "--json")


def pointer_file(path, apply):
    # Inherited instructions already serve nested projects in the same checkout.
    root = git_root(path)
    for parent in (path, *path.parents):
        f = parent / "AGENTS.md"
        if f.is_file() and POINTER in f.read_text().splitlines():
            return
        if parent == root or parent == Path.home() or not root:
            break
    target = path / "AGENTS.md"
    if target.is_symlink():
        raise ValueError(f"Inspect the symlink before changing {target}")
    old = target.read_bytes() if target.exists() else b""
    if any(token in old.lower() for token in (b"begin beads", b"bd prime", b"beads tracker", b"beads-guide")):
        print(f"Existing Beads instructions need the guided migration in {target}")
        return
    print(f"Add global guide pointer to {target}")
    if apply:
        newline = b"\r\n" if b"\r\n" in old else b"\n"
        with target.open("ab") as out:
            if old:
                out.write(newline if old.endswith(b"\n") else newline * 2)
            out.write(POINTER.encode() + newline)


def prepare(args):
    path = args.folder.expanduser().resolve(strict=True)
    if not path.is_dir() or path in (Path.home(), Path("/")) or any(part in (".git", ".beads") for part in path.parts):
        raise ValueError("Choose the intended project directory outside Git and Beads metadata.")
    root = git_root(path)
    tracker = locate(path)
    new_tracker = tracker is None
    marker = None
    for directory in (path, *path.parents):
        if directory == Path.home():
            break  # ~/.beads holds machine state even without a project tracker.
        if os.path.lexists(directory / ".beads"):
            marker = directory / ".beads"
            break
    print(f"Project {path}\nGit {root or '(new)'}\nBeads {tracker or '(unresolved)'}")
    if marker and (not tracker or (not (marker / "redirect").is_file() and marker.resolve() != tracker)):
        raise ValueError(f"Repair the unresolved or shadowed marker {marker} before setup.")
    if tracker:
        if args.new_root:
            raise ValueError("An existing tracker resolves. Review its ownership before splitting the workspace.")
        verify_store(path)
    else:
        if os.environ.get("BEADS_DIR") or os.environ.get("BEADS_DB"):
            raise ValueError("Resolve the explicit Beads workspace override before initializing.")
        if root and root != path and not args.new_root:
            raise ValueError(f"Choose the shared Git root {root}, or specify --new-root for an intentional independent project.")
        if root == path:
            if run(path, "git", "ls-files", "--", ".beads").stdout:
                raise ValueError("Git tracks an existing Beads deployment. Restore the original tracker.")
            if run(path, "git", "diff", "--cached", "--name-only").stdout:
                raise ValueError("bd init can commit the existing index. Finish or isolate the staged work first.")
            if run(path, "git", "status", "--porcelain", "--", ".gitignore", ".gitattributes").stdout:
                raise ValueError("The init commit could absorb pending ignore/attributes edits. Preserve them separately first.")
            remotes = run(path, "git", "remote").stdout.splitlines()
            if remotes and not args.allow_remote_check:
                raise ValueError("bd init can check remote history. Identify the configured endpoint and obtain approval for that check first.")
        elif any((path / f).exists() for f in (".gitignore", ".gitattributes")):
            raise ValueError("The new Git repo would adopt existing ignore/attributes files in the init commit. Isolate them first.")
        print("Initialize local Git and Beads with prefix b and enable interaction capture. bd init creates a local setup commit.")
        if args.apply:
            if root != path:
                run(path, "git", "init")
            run(path, "bd", "--sandbox", "init", "--init-if-missing", "--non-interactive", "--role", "maintainer",
                "--skip-agents", "--skip-hooks", "--prefix", "b")
            tracker = locate(path)
            if tracker != path / ".beads":
                raise ValueError(f"Unexpected tracker after initialization: {tracker}")
            verify_store(path)
    if tracker:
        owner = tracker.parent
        if git_root(owner) in (None, Path.home()) and owner != Path.home():
            raise ValueError(f"Establish the intended Git owner for the audit file at {tracker}.")
        enabled = run(owner, "bd", "--sandbox", "config", "get", "audit.enabled").stdout.strip().lower()
        if new_tracker and enabled != "true":
            print(f"Enable interaction auditing in {tracker}")
            if args.apply:
                run(owner, "bd", "--sandbox", "config", "set", "audit.enabled", "true")
                if run(owner, "bd", "--sandbox", "config", "get", "audit.enabled").stdout.strip().lower() != "true":
                    raise ValueError("The audit setting did not persist.")
        lock = tracker.name + ".gate.lock"
        if run(owner, "git", "ls-files", "--", lock).stdout:
            raise ValueError(f"Remove {owner / lock} from the Git index and keep it on disk.")
        gate_ignore = run(owner, "git", "check-ignore", "-q", "--", lock, check=False)
        if gate_ignore.returncode == 1:
            raise ValueError(f"Add an effective Git ignore rule for {owner / lock} and leave the lock on disk.")
        if gate_ignore.returncode:
            raise ValueError(gate_ignore.stderr.strip())
        log = str(Path(tracker.name) / "interactions.jsonl")
        ignore = run(owner, "git", "check-ignore", "--no-index", "-q", "--", log, check=False)
        if ignore.returncode == 0:
            detail = run(owner, "git", "check-ignore", "--no-index", "-v", "--", log)
            raise ValueError(f"Resolve the audit file ignore rule: {detail.stdout.strip()}")
        if ignore.returncode != 1:
            raise ValueError(ignore.stderr.strip())
        if (owner / log).is_file():
            status = run(owner, "git", "status", "--porcelain", "--untracked-files=all", "--", log)
            if status.stdout:
                print(f"Commit the pending interaction log in {git_root(owner)}: {owner / log}")
    pointer_file(path, args.apply)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--apply", action="store_true", help="apply the inspected setup, including bd init's local commit when required")
    parser.add_argument("--new-root", action="store_true", help="make a deliberately independent Git root inside an uninitialized ancestor checkout")
    parser.add_argument("--allow-remote-check", action="store_true", help="allow bd init's remote history check after authorization for the endpoint")
    try:
        args = parser.parse_args()
        if args.apply:
            if not os.environ.get("BEADS_ACTOR", "").strip():
                raise ValueError("Set BEADS_ACTOR to the acting agent’s identity before setup.")
            # Serialize two make-ready invocations for the same project.
            key = hashlib.sha256(os.fsencode(args.folder.expanduser().resolve())).hexdigest()
            lock_dir = Path(tempfile.gettempdir()) / f"make-ready-{os.getuid()}"
            lock_dir.mkdir(mode=0o700, exist_ok=True)
            if lock_dir.is_symlink() or lock_dir.stat().st_uid != os.getuid() or lock_dir.stat().st_mode & 0o077:
                raise ValueError("The make-ready lock directory is not private to the current user.")
            with (lock_dir / key).open("a") as lock:
                fcntl.flock(lock, fcntl.LOCK_EX)
                prepare(args)
        else:
            prepare(args)
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(f"make-ready: {exc}")
