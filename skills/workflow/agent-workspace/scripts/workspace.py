"""Resolve retained Codex workspace paths without trusting a title or a short ID."""
import argparse
import os
from pathlib import Path
import re
import sys
import unicodedata
import uuid


def slugify(title):
    text = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return re.sub("[^a-z0-9]+", "-", text.lower()).strip("-")[:64].rstrip("-")


def resolve(args):
    thread = str(uuid.UUID(args.thread or ""))
    if args.adopt and not args.create:
        raise ValueError("Use --adopt only with --create after verifying ownership.")
    if args.projectless:
        parent = Path.home() / "Projects/halfway-house/Codex"
        key = thread
    else:
        root = args.root.expanduser()
        if not root.is_absolute() or not root.is_dir():
            raise ValueError("Supply an existing absolute project root.")
        parent = root.resolve(strict=True) / ".workspaces"
        key = thread[-8:]
    if parent.is_symlink():
        raise ValueError("Workspace container is a symlink. Verify its destination.")
    if args.create:
        parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    matches = [p for p in parent.glob(key + "--*")] if parent.exists() else []
    if len(matches) > 1:
        raise ValueError("Multiple workspaces share this ID. Check the recorded path.")
    if matches:
        target = matches[0]
        if target.is_symlink() or not target.is_dir():
            raise ValueError("Existing entry is not a real directory.")
    else:
        slug = slugify(args.name or "")
        if not slug or args.adopt:
            raise ValueError("No matching workspace. Choose a short name containing letters or digits.")
        target = parent / (key + "--" + slug)
    marker = target / ".thread-id"
    if matches:
        if marker.is_symlink() or (marker.exists() and not marker.is_file()):
            raise ValueError("Unsafe thread marker.")
        if marker.exists():
            if marker.read_text(encoding="utf-8").strip() != thread:
                raise ValueError("Thread ID collision. Preserve the existing workspace.")
            return target
        if not args.adopt:
            raise ValueError("Unmarked directory. Verify its owner before --create --adopt.")
    if args.create:
        if not matches:
            target.mkdir(mode=0o700)
        with marker.open("x", encoding="utf-8") as output:
            output.write(thread + "\n")
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    owner = parser.add_mutually_exclusive_group(required=True)
    owner.add_argument("--root", type=Path)
    owner.add_argument("--projectless", action="store_true")
    parser.add_argument("--thread", default=os.environ.get("CODEX_THREAD_ID"))
    parser.add_argument("--name")
    parser.add_argument("--create", action="store_true")
    parser.add_argument("--adopt", action="store_true")
    try:
        print(resolve(parser.parse_args()))
    except (OSError, ValueError) as exc:
        print(f"Workspace unavailable. {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
