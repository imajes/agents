#!/usr/bin/env python3
"""Capture and compare private Codex Desktop settings locally."""
import argparse
import sqlite3
import sys
from pathlib import Path

from storage import InvalidState, capture, project, snapshot
from review import render


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    save = commands.add_parser("capture", help="create a new private directory with SQLite and scoped JSON")
    save.add_argument("source", type=Path)
    save.add_argument("destination", type=Path)
    convert = commands.add_parser("textconv", help="render a content-minimized Git view of a SQLite path")
    convert.add_argument("source", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "capture":
            capture(args.source, args.destination.absolute())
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
