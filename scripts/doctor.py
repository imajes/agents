"""Read-only checks of the personal agents checkout and its local Codex registrations."""

import argparse
import filecmp
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tomllib

from product_skills import link_target


ROOT = Path(__file__).resolve().parents[1]


def git(repo, *args, optional=False):
    result = subprocess.run(
        ["git", "--no-optional-locks", "-C", repo, *args], capture_output=True, text=True,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": ""},
    )
    if optional and result.returncode == 1:
        return ""
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"Git exited {result.returncode} in {repo}")
    return result.stdout


def index_entries(repo, mode):
    for entry in git(repo, "ls-files", "--stage", "-z").split("\0"):
        if entry:
            metadata, path = entry.split("\t", 1)
            kind, oid, stage = metadata.split()
            if kind == mode and stage == "0":
                yield Path(path), oid


def submodules(root):
    mappings = {}
    modules = root / ".gitmodules"
    if modules.is_file():
        config = git(root, "config", "--file", str(modules), "--null", "--get-regexp",
                     r"^submodule\..*\.(path|url)$", optional=True)
        for entry in filter(None, config.split("\0")):
            key, value = entry.split("\n", 1)
            name, field = key.rsplit(".", 1)
            mappings.setdefault(name, {})[field] = value
    pins = dict(index_entries(root, "160000"))
    declared = {}
    for name, fields in mappings.items():
        if not fields.get("path"):
            yield "ERROR", f"{name} has no path in .gitmodules"
            continue
        path = Path(fields["path"])
        if path in declared:
            yield "ERROR", f"duplicate .gitmodules path: {path}"
        declared[path] = fields.get("url")
        if path not in pins:
            yield "ERROR", f"{path}: mapping exists without an indexed gitlink"
    for path, pin in pins.items():
        checkout = root / path
        ready = (checkout / ".git").exists()
        if not declared.get(path):
            detail = "no mapping" if path not in declared else "mapping has no URL"
            remotes = git(checkout, "remote").splitlines() if ready else []
            context = f"local remote names: {', '.join(remotes)}" if remotes else "no local remote available"
            yield "ERROR", f"{path}: {detail} in .gitmodules ({context})"
        if not ready:
            yield "ERROR", f"{path}: pinned checkout is uninitialized or missing"
        elif git(checkout, "rev-parse", "HEAD").strip() != pin:
            yield "WARN", f"{path}: checkout differs from the index pin {pin[:12]}"
        elif declared.get(path) and not git(checkout, "for-each-ref", f"--contains={pin}", "refs/remotes"):
            yield "WARN", f"{path}: no local remote-tracking ref contains pin {pin[:12]}"


def links(root):
    for path, _ in index_entries(root, "120000"):
        link = root / path
        if not link.is_symlink():
            yield "ERROR", f"{path}: indexed symlink is missing or was replaced"
        elif not link.exists():
            yield "ERROR", f"{path}: broken link to {link.readlink()}"
        elif path.parts[:2] == ("skills", "product"):
            if len(path.parts) != 4:
                yield "ERROR", f"{path}: expected skills/product/<provider>/<skill>"
                continue
            try:
                target = link_target(link, root / "upstream" / path.parts[2])
                if not (target / "SKILL.md").is_file():
                    yield "ERROR", f"{path}: target has no SKILL.md"
            except ValueError as error:
                yield "ERROR", str(error)


def first_package_link(source):
    # An ignored virtual environment is still part of a local plugin source directory.
    def fail(error):
        raise error
    for folder, directories, files in os.walk(source, onerror=fail):
        directories[:] = sorted(name for name in directories if name != ".git")
        for name in directories + sorted(files):
            if name != ".git" and (path := Path(folder) / name).is_symlink():
                return path.relative_to(source)
    return None


def marketplace(root, runtime, config):
    catalog = json.loads((root / "plugins/marketplace.json").read_text())
    name = catalog["name"]
    registration = config.get("marketplaces", {}).get(name, {})
    if registration.get("source_type") != "local" or not registration.get("source"):
        yield "WARN", f"{name}: local marketplace is not registered in this Codex config"
    market_root = Path(registration.get("source") or root.parent).expanduser()
    for entry in catalog["plugins"]:
        plugin = entry["name"]
        location = entry["source"]
        if location.get("source") != "local":
            continue
        source = market_root / location["path"]
        if not source.is_dir():
            yield "ERROR", f"{plugin}: local marketplace source is missing: {source}"
            continue
        manifests = ["plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json", ".cursor-plugin/plugin.json"]
        manifest = next((source / f for f in manifests if (source / f).is_file()), None)
        if not manifest:
            yield "ERROR", f"{plugin}: no plugin manifest at {source}"
            continue
        try:
            spec = json.loads(manifest.read_text())
        except (OSError, ValueError) as error:
            yield "ERROR", f"{plugin}: cannot read {manifest}: {error}"
            continue
        if spec.get("name") != plugin:
            yield "ERROR", f"{plugin}: source manifest declares {spec.get('name')!r}"
        bad_link = first_package_link(source)
        if bad_link:
            yield "ERROR", f"{plugin}: local package source contains a symlink: {bad_link}"
        if not config.get("plugins", {}).get(f"{plugin}@{name}", {}).get("enabled"):
            continue
        version = spec.get("version")
        if not version:
            yield "WARN", f"{plugin}: source has no version to compare with its installed cache"
            continue
        cache = runtime / "plugins/cache" / name / plugin / version
        if not cache.is_dir():
            yield "WARN", f"{plugin}: enabled, but source version {version} has no matching cache"
        elif (source / ".git").exists():
            # Compare shipped skill and implementation files, excluding ignored development output.
            files = git(source, "ls-files", "-z", "--", "skills", "lib", "scripts", manifest.relative_to(source))
            for filename in filter(None, files.split("\0")):
                a, b = source / filename, cache / filename
                if not a.is_file() or not b.is_file() or not filecmp.cmp(a, b, shallow=False):
                    yield "WARN", f"{plugin}: version {version} differs from its cache, e.g. {filename}"
                    break


def registrations(root, runtime, config):
    for rule in config.get("skills", {}).get("config", []):
        if rule.get("path"):
            path = Path(rule["path"]).expanduser()
            if path.is_relative_to(root / "skills") and not path.is_file():
                yield "WARN", f"stale skill rule (enabled={rule.get('enabled')}): {path.relative_to(root)}"
    for link in sorted((runtime / "skills").glob("*")):
        if link.is_symlink() and not link.exists():
            yield "WARN", f"broken Codex skill link: {link} -> {link.readlink()}"

    script = root / "hooks/workstream-bootstrap/workstream_bootstrap.py"
    groups = list(config.get("hooks", {}).get("SessionStart", []))
    declaration = runtime / "hooks.json"
    if declaration.is_symlink() and not declaration.is_file():
        yield "WARN", f"broken Codex hooks link: {declaration} -> {declaration.readlink()}"
    elif declaration.is_file():
        groups.extend(json.loads(declaration.read_text()).get("hooks", {}).get("SessionStart", []))
    if script.is_file():
        return
    for group in groups:
        for hook in group.get("hooks", []):
            for word in shlex.split(hook.get("command", "")):
                if word.endswith(script.name) and Path(os.path.expandvars(word)).expanduser().resolve() == script:
                    yield "WARN", f"workstream-bootstrap: SessionStart references missing script: {script}"
                    return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("section", nargs="?", default="all",
                        choices=["all", "submodules", "links", "marketplace", "registrations"])
    section = parser.parse_args().section
    runtime = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    errors = warnings = 0
    checks = {"submodules": submodules, "links": links, "marketplace": marketplace, "registrations": registrations}
    for name, check in checks.items():
        if section not in ("all", name):
            continue
        print(f"[{name}]")
        try:
            if name in ("marketplace", "registrations"):
                settings = runtime / "config.toml"
                config = tomllib.loads(settings.read_text()) if settings.is_file() else {}
                findings = check(ROOT, runtime, config)
            else:
                findings = check(ROOT)
            count = 0
            for level, message in findings:
                print(f"  {level}  {message}")
                errors += level == "ERROR"
                warnings += level == "WARN"
                count += 1
            if not count:
                print("  OK")
        except (OSError, ValueError, KeyError, RuntimeError) as error:
            print(f"  ERROR  Cannot complete {name} check: {error}")
            errors += 1
    print(f"{errors} error(s), {warnings} warning(s)")
    return int(errors > 0)


if __name__ == "__main__":
    sys.exit(main())
