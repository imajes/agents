"""Check the installed naming contract without calling providers or operating a lab host."""
import json
import os
from pathlib import Path
import re
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
NAME = "homelab-deployments"
PACKAGE = Path(os.environ.get("HOMELAB_PLUGIN_ROOT", ROOT / "plugins" / NAME))
LAB = Path(os.environ.get("HOMELAB_CHECKOUT", Path.home() / "Projects/homelab/docker.foxes.mn"))
STEPS = {"archive", "catalog", "compose", "databases", "dns", "environments",
         "gatus", "network", "release", "verify", "worktrees"}


class DeploymentPlugin(unittest.TestCase):
    def test_manifest_and_marketplace(self):
        manifest = json.loads((PACKAGE / "plugin.json").read_text())
        self.assertEqual(manifest["name"], NAME)
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(set(manifest["extensions"]["com.openai"]), {"interface"})
        catalog = json.loads((ROOT / "plugins/marketplace.json").read_text())
        self.assertEqual(catalog["name"], "imajes")
        entry, = [p for p in catalog["plugins"] if p["name"] == NAME]
        self.assertEqual(entry["source"], {"source": "local", "path": "./.agents/plugins/" + NAME})
        self.assertEqual(entry["policy"]["installation"], "AVAILABLE")

    def test_complete_routes_and_skills(self):
        skills = PACKAGE / "skills"
        start = (skills / "homelab-start/SKILL.md").read_text()
        self.assertEqual(set(re.findall(r"\(\.\./homelab-([a-z]+)/SKILL.md\)", start)), STEPS)
        self.assertEqual({p.name for p in skills.iterdir() if p.is_dir()},
                         {"homelab-" + s for s in STEPS | {"start"}})
        for step in STEPS | {"start"}:
            with self.subTest(step=step):
                folder = skills / ("homelab-" + step)
                _, front, body = (folder / "SKILL.md").read_text().split("---", 2)
                metadata = yaml.safe_load(front)
                self.assertEqual(metadata["name"], folder.name)
                self.assertTrue(metadata["description"].strip())
                self.assertIn("imajes/docker.foxes.mn", body)
                self.assertIn("docs/WORKING_AGREEMENT.md", body)
                self.assertNotIn("TODO", body)
                ui = yaml.safe_load((folder / "agents/openai.yaml").read_text())
                self.assertTrue(ui.get("policy", {}).get("allow_implicit_invocation", True))
                self.assertTrue(25 <= len(ui["interface"]["short_description"]) <= 64)
                for link in re.findall(r"\]\(([^)]+)\)", body):
                    dest = (folder / link).resolve()
                    self.assertTrue(dest.is_relative_to(PACKAGE.resolve()) and dest.is_file(), link)
                if step != "start":
                    self.assertIn(f"docs/workflows/{step}.md", body)
                    self.assertIn("read-only review", body)
                    self.assertIn("grants no", body)

    def test_operation_scope_and_reuse(self):
        def guide(step):
            return (PACKAGE / f"skills/homelab-{step}/SKILL.md").read_text()

        for step in ("start", "release", "verify"):
            self.assertNotIn("before each interruption", guide(step))
            self.assertNotIn("needs its own approval", guide(step))
        start, release = guide("release").split("**New or changed release.**")
        self.assertIn("Komodo Start", start)
        self.assertIn("holds", start)
        self.assertNotIn("just release-plan", start)
        self.assertIn("Ask James once", release)
        self.assertIn("uncovered scope", release)
        self.assertIn("reuse the release preview", guide("verify"))
        self.assertIn("Stop on failed recovery", guide("verify"))

    def test_checkout_contract(self):
        if not (LAB / "justfile").is_file():
            self.skipTest("Point HOMELAB_CHECKOUT at docker.foxes.mn to check the integration")
        recipes = set(re.findall(r"^([a-z-]+)(?: [^:\n]*)?:", (LAB / "justfile").read_text(), re.M))
        index = (LAB / "docs/OPERATIONS.md").read_text()
        for step in STEPS:
            body = (PACKAGE / f"skills/homelab-{step}/SKILL.md").read_text()
            self.assertIn(f"[`homelab-{step}`](workflows/{step}.md)", index)
            self.assertTrue((LAB / f"docs/workflows/{step}.md").is_file())
            examples = set(re.findall(r"`just ([a-z-]+)", body))
            self.assertTrue(examples and examples <= recipes, (step, examples - recipes))
            self.assertFalse({"generate", "deploy", "pull", "restart"} & examples)
        self.assertFalse(list((LAB / ".agents/skills").glob("docker-*/SKILL.md")))


if __name__ == "__main__":
    unittest.main()
