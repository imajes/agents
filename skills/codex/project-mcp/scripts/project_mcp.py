"""Preview or apply a single project-local MCP switch. Requires Python 3.11+."""

import argparse
import hashlib
from contextlib import contextmanager
import json
import os
import re
import stat
import sys
import tomllib
from pathlib import Path
from uuid import uuid4

SERVERS = {
    "komodo": ("mcp_servers", "komodo"),
    "unifi": ("mcp_servers", "unifi-mcp"),
    "1password": ("plugins", "1password@1password-plugins", "mcp_servers", "1password"),
}


def lookup(document, path):
    for part in path:
        if not isinstance(document, dict):
            raise ValueError("Unexpected configuration shape")
        document = document.get(part, {})
    if not isinstance(document, dict):
        raise ValueError("Expected a server table")
    return document


def header(server):
    return ".".join(json.dumps(k) if "@" in k else k for k in SERVERS[server])


@contextmanager
def project_directory(path, create=False):
    """Hold the actual directory open through publication, even if renamed."""
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    root = os.open(path.parent.parent, flags)
    directory = None
    try:
        if create:
            try:
                os.mkdir(".codex", 0o700, dir_fd=root)
            except FileExistsError:
                pass
        try:
            directory = os.open(".codex", flags, dir_fd=root)
        except FileNotFoundError:
            if create:
                raise
        yield directory
    finally:
        if directory is not None:
            os.close(directory)
        os.close(root)


def read_config(directory):
    if directory is None:
        return None, 0o600
    try:
        fd = os.open("config.toml", os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW, dir_fd=directory)
    except FileNotFoundError:
        return None, 0o600
    with os.fdopen(fd, "rb") as file:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != os.getuid():
            raise ValueError("Expected a regular project file owned by this user with one link")
        return file.read(), stat.S_IMODE(info.st_mode) & 0o777


def parse(data):
    try:
        return tomllib.loads(data.decode("utf-8"))
    except (tomllib.TOMLDecodeError, UnicodeError):
        raise ValueError("Invalid TOML or UTF-8. Inspect the file locally") from None


def change(raw, server, action):
    doc = parse(raw)
    keys = SERVERS[server]
    local = lookup(doc, keys)
    old = local.get("enabled")
    if "enabled" in local and type(old) is not bool:
        raise ValueError("Expected a boolean enabled setting")
    states = {"on": True, "off": False, "inherit": None}
    if action == "status" or states[action] is old:
        return old, raw
    eol = "\r\n" if b"\r\n" in raw else "\n"
    # Own only exact, self-contained blocks. A second parse proves the semantic delta.
    def block(value):
        return (eol + f"# project-mcp {server}" + eol + f"[{header(server)}]" + eol
                + f"enabled = {str(value).lower()}" + eol).encode()

    new = states[action]
    if old is None:
        if local:
            raise ValueError("Existing custom server settings require a manual review")
        candidate = raw + block(new)
    else:
        if raw.count(block(old)) != 1 or set(local) != {"enabled"}:
            raise ValueError("Existing override is hand-maintained. Leave it intact")
        candidate = raw.replace(block(old), b"" if new is None else block(new), 1)
    updated = parse(candidate)
    if lookup(updated, keys).get("enabled") is not new:
        raise ValueError("Override did not resolve to the requested value")
    for tree in (doc, updated):
        lookup(tree, keys).pop("enabled", None)
        for i in reversed(range(len(keys))):
            parent = lookup(tree, keys[:i])
            if parent.get(keys[i]) == {}:
                del parent[keys[i]]
    if doc != updated:
        raise ValueError("Change would affect other settings")
    return old, candidate


def apply(path, before, data, workspace):
    work = workspace.resolve(strict=True)
    if (work.parent.name != ".workspaces" or work.parent.parent not in path.parents
            or not re.fullmatch(r"[a-f0-9]{8}--[a-z0-9-]+", work.name)
            or work in path.parents):
        raise ValueError("Use the owning checkout's retained thread workspace")
    with project_directory(path, create=True) as directory:
        if read_config(directory) != before:
            raise ValueError("Project configuration changed. Preview again")
        if work.stat().st_dev != os.fstat(directory).st_dev:
            raise ValueError("The workspace and project must share a filesystem")
        staged = work / f"project-mcp-{uuid4().hex}.toml"
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
        with os.fdopen(os.open(staged, flags, 0o600), "wb", buffering=0) as file:
            try:
                if file.write(data) != len(data):
                    raise OSError("Incomplete write")
                os.fsync(file.fileno())
                if read_config(directory) != before:
                    raise ValueError("Configuration changed during staging. Preview again")
                if before[0] is None:
                    os.link(staged, "config.toml", dst_dir_fd=directory)
                else:
                    os.replace(staged, "config.toml", dst_dir_fd=directory)
            except BaseException:
                # Leave a blank record of a failed attempt, never a duplicate config.
                # If publication completed just before an interrupt, preserve the target.
                if staged.exists() and os.fstat(file.fileno()).st_nlink == 1:
                    os.ftruncate(file.fileno(), 0)
                raise
            if before[0] is None:
                staged.unlink()  # Complete publication after the exclusive link succeeded.
            else:
                os.fchmod(file.fileno(), before[1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("action", choices=["status", "on", "off", "inherit"])
    parser.add_argument("server", nargs="?", choices=SERVERS)
    parser.add_argument("--apply", metavar="PREVIEW_ID")
    parser.add_argument("--workspace", type=Path)
    args = parser.parse_args()
    if not args.server and args.action != "status":
        parser.error("Specify one server")
    if args.apply and (args.action == "status" or not args.workspace):
        parser.error("Apply requires a switch and --workspace")
    root = args.project.expanduser().resolve(strict=True)
    home = Path.home().resolve()
    codex = Path(os.environ.get("CODEX_HOME", home / ".codex")).resolve()
    if (not root.is_dir() or root in (home, Path("/")) or ".codex" in root.parts
            or root.is_relative_to(codex) or (root / ".codex").resolve() == codex):
        raise ValueError("Choose a project directory outside the Codex home")
    path = root / ".codex/config.toml"
    with project_directory(path) as directory:
        before = read_config(directory)
    raw = before[0] or b""
    print(path)
    for server in [args.server] if args.server else SERVERS:
        old, data = change(raw, server, args.action)
        state = {True: "on", False: "off", None: "inherit"}[old]
        print(f"{header(server)}.enabled  project override = {state}")
        if data == raw:
            continue
        token = hashlib.sha256(repr((str(path), server, args.action, before)).encode()).hexdigest()
        if not args.apply:
            print(f"Preview {state} -> {args.action}\nPreview ID {token}")
            continue
        if args.apply != token:
            raise ValueError("Preview does not match this file, scope or request")
        apply(path, before, data, args.workspace)
        print(f"Saved project override = {args.action}. Check the effective configuration separately.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(f"project-mcp: {exc}")
