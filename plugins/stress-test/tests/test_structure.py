import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAMES = {"stress-test", "stress-inspect", "stress-steer", "stress-freeze",
         "stress-resume", "stress-finalize", "stress-help"}


class StructureTests(unittest.TestCase):
    def test_manifest_and_skills(self):
        manifest = json.loads((ROOT / "plugin.json").read_text())
        self.assertEqual(manifest["name"], "stress-test")
        self.assertEqual({p.name for p in (ROOT / "skills").iterdir()}, NAMES)
        for name in NAMES:
            d = ROOT / "skills" / name
            skill = (d / "SKILL.md").read_text()
            self.assertRegex(skill, rf"^---\nname: {name}\ndescription: .+\n---")
            self.assertIn(f"${name}", (d / "agents/openai.yaml").read_text())
            self.assertIn("allow_implicit_invocation: " + str(name == "stress-test").lower(),
                          (d / "agents/openai.yaml").read_text())

    def test_relative_doc_links(self):
        for file in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
                if "://" in link or link.startswith("#"):
                    continue
                target = file.parent / link.split("#")[0]
                self.assertTrue(target.exists(), f"{file.relative_to(ROOT)}: {link}")


if __name__ == "__main__":
    unittest.main()
