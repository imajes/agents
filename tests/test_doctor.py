"""Check the doctor through its CLI with isolated repositories and Codex settings."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class DoctorTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.repo = self.base / ".agents"
        self.runtime = self.base / "codex"
        self.runtime.mkdir()
        self.repo.mkdir()
        self.env = dict(os.environ, CODEX_HOME=str(self.runtime), GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_CONFIG_NOSYSTEM="1", GIT_ALLOW_PROTOCOL="", GIT_AUTHOR_NAME="Test",
                        GIT_COMMITTER_NAME="Test", GIT_AUTHOR_EMAIL="test@example.invalid",
                        GIT_COMMITTER_EMAIL="test@example.invalid")
        self.git(self.repo, "init", "-q", "-b", "main")
        scripts = self.repo / "scripts"
        scripts.mkdir()
        for filename in ("doctor.py", "product_skills.py"):
            shutil.copyfile(SCRIPTS / filename, scripts / filename)

    def git(self, repo, *args):
        return subprocess.run(["git", "-C", repo, *args], env=self.env, check=True,
                              text=True, capture_output=True).stdout.strip()

    def doctor(self, section, expected):
        result = subprocess.run([sys.executable, "-B", self.repo / "scripts/doctor.py", section],
                                env=self.env, text=True, capture_output=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_local_gitlink_requires_portable_mapping(self):
        child = self.repo / "plugins/example"
        child.mkdir(parents=True)
        self.git(child, "init", "-q", "-b", "main")
        self.git(child, "commit", "-q", "--allow-empty", "-m", "Initial")
        pin = self.git(child, "rev-parse", "HEAD")
        self.git(self.repo, "update-index", "--add", "--cacheinfo", f"160000,{pin},plugins/example")
        index = self.repo / ".git/index"
        before = index.read_bytes()
        self.assertIn("no mapping in .gitmodules (no local remote available)", self.doctor("submodules", 1))
        modules = self.repo / ".gitmodules"
        modules.write_text('[submodule "example"]\n\tpath = plugins/example\n')
        self.assertIn("mapping has no URL", self.doctor("submodules", 1))
        with modules.open("a") as handle:
            handle.write("\turl = https://example.invalid/plugin.git\n")
        self.assertIn("no local remote-tracking ref", self.doctor("submodules", 0))
        self.git(child, "update-ref", "refs/remotes/origin/main", pin)
        self.assertIn("0 error(s), 0 warning(s)", self.doctor("submodules", 0))
        self.assertEqual(before, index.read_bytes())

    def test_missing_indexed_link_directory(self):
        link = self.repo / "skills/custom/example"
        link.parent.mkdir(parents=True)
        target = self.repo / "incubator/example"
        target.mkdir(parents=True)
        link.symlink_to("../../incubator/example")
        self.git(self.repo, "add", "--", "skills")
        self.assertIn("0 error(s)", self.doctor("links", 0))
        target.rmdir()
        self.assertIn("broken link", self.doctor("links", 1))
        link.unlink()
        link.parent.rmdir()
        self.assertIn("indexed symlink is missing", self.doctor("links", 1))

    def test_local_marketplace_uses_registered_root_and_checks_package_links(self):
        catalog = self.repo / "plugins/marketplace.json"
        catalog.parent.mkdir()
        package_root = self.base / "catalog-root"
        catalog.write_text(json.dumps({"name": "test", "plugins": [
            {"name": "example", "source": {"source": "local", "path": "./packages/example"}}
        ]}))
        (self.runtime / "config.toml").write_text(
            f'[marketplaces.test]\nsource_type = "local"\nsource = "{package_root}"\n')
        self.assertIn("local marketplace source is missing", self.doctor("marketplace", 1))
        package = package_root / "packages/example"
        metadata = package / ".codex-plugin"
        metadata.mkdir(parents=True)
        (metadata / "plugin.json").write_text('{"name":"example","version":"1.0.0"}')
        self.assertIn("0 error(s), 0 warning(s)", self.doctor("all", 0))
        (package / "example-link").symlink_to(".codex-plugin")
        self.assertIn("contains a symlink: example-link", self.doctor("marketplace", 1))

    def test_local_registrations_and_exit_status(self):
        script = self.repo / "hooks/workstream-bootstrap/workstream_bootstrap.py"
        script.parent.mkdir(parents=True)
        script.touch()
        missing = self.repo / "skills/old/SKILL.md"
        (self.runtime / "config.toml").write_text(
            f'[[skills.config]]\npath = "{missing}"\nenabled = false\n')
        skills = self.runtime / "skills"
        skills.mkdir()
        (skills / "old").symlink_to(missing.parent)
        self.assertIn("0 error(s), 2 warning(s)", self.doctor("registrations", 0))
        declaration = self.runtime / "hooks.json"
        declaration.write_text(json.dumps({"hooks": {"SessionStart": [
            {"hooks": [{"type": "command", "command": f'python3 "{script}" session-start'}]}
        ]}}))
        self.assertIn("0 error(s), 2 warning(s)", self.doctor("registrations", 0))
        script.unlink()
        self.assertIn("SessionStart references missing script", self.doctor("registrations", 0))
        declaration.unlink()
        declaration.symlink_to("missing-hooks.json")
        self.assertIn("broken Codex hooks link", self.doctor("registrations", 0))
