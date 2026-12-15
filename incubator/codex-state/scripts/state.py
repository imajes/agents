#!/usr/bin/env python3
"""Capture and compare private Codex Desktop settings locally."""
import argparse
import sqlite3
import sys
from pathlib import Path

import generations
from storage import InvalidState, capture, parse, project, snapshot
from review import render, summary


def load(path):
    with path.open("rb") as stream:
        if stream.read(16) == b"SQLite format 3\x00":
            return project(snapshot(path))
        stream.seek(0)
        data = parse(stream.read().decode("utf-8"))
    if not isinstance(data, dict) or not all(isinstance(group, dict) for group in data.values()):
        raise InvalidState("expected a scoped JSON export or SQLite snapshot")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    save = commands.add_parser("capture", help="create a new private directory with SQLite and scoped JSON")
    save.add_argument("source", type=Path)
    save.add_argument("destination", type=Path)
    bundle = commands.add_parser("bundle", help="publish a private generation outside the operational home")
    bundle.add_argument("home", type=Path)
    bundle.add_argument("parent", type=Path)
    verify = commands.add_parser("verify", help="verify one complete private generation")
    verify.add_argument("directory", type=Path)
    compare_all = commands.add_parser("compare", help="verify and compare two private generations")
    compare_all.add_argument("before", type=Path)
    compare_all.add_argument("after", type=Path)
    convert = commands.add_parser("textconv", help="render a content-minimized Git view of a SQLite path")
    convert.add_argument("source", type=Path)
    compare = commands.add_parser("summary", help="compare two SQLite snapshots or scoped JSON exports offline")
    compare.add_argument("before", type=Path)
    compare.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "capture":
            capture(args.source, args.destination.absolute())
        elif args.command == "bundle":
            print(generations.bundle(args.home, args.parent).name)
        elif args.command == "verify":
            generations.verified(args.directory)
        elif args.command == "compare":
            sys.stdout.write(generations.compare(args.before, args.after))
        elif args.command == "summary":
            sys.stdout.write(summary(load(args.before), load(args.after)))
        else:
            sys.stdout.write(render(project(snapshot(args.source))))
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
