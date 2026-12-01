import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "register.py"


class RegisterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.session = self.root / "active.json"
        self.run_cli(self.session, "init", "--goal", "Evaluate reporting")
        self.batch(
            self.node("A1", "assumption", "Tracker provides equivalent information"),
            self.node("I1", "inference", "Manual report duplicates tracker", ["A1"]),
            self.node("P1", "position", "Remove manual report", ["I1"]),
            {"op": "position", "id": "P1", "reason": "Working thesis"},
            {"op": "focus", "id": "A1", "next_by": "assistant", "reason": "Check scope"},
            {"op": "context", "fields": {"audience": "Product team", "next_step": "Check tracker use"},
             "reason": "Portable context"},
        )

    def tearDown(self):
        self.temp.cleanup()

    def run_cli(self, path, *args, data=None, ok=True):
        r = subprocess.run([sys.executable, str(SCRIPT), str(path), *map(str, args)],
                           input=data, text=True, capture_output=True)
        self.assertEqual(r.returncode == 0, ok, r.stderr)
        return json.loads(r.stdout) if ok else r.stderr

    def node(self, key, kind, text, dependencies=None):
        return {"op": "put", "id": key, "kind": kind, "text": text,
                "owner": "agent-inference", "status": "supported", "priority": "high",
                "depends_on": dependencies or [], "reason": "Synthetic test"}

    def batch(self, *ops, ok=True):
        return self.run_cli(self.session, "apply", "-", data=json.dumps(ops), ok=ok)

    def test_dependency_change_and_reassessment(self):
        self.assertTrue(self.run_cli(self.session, "ready")["ready"])
        report = self.batch({"op": "put", "id": "A1", "status": "contested",
                             "reason": "Risk summary not in tracker"},
                            {"op": "move", "layer": "assumptions", "reason": "Reopen"})
        self.assertEqual(set(report["readiness"]["blocking"]), {"A1", "I1", "P1"})
        report = self.batch({"op": "put", "id": "A1", "text": "Tracker duplicates ticket status",
                             "status": "supported", "reason": "Scope clarified"},
                            {"op": "put", "id": "I1", "text": "Ticket copying is redundant",
                             "status": "supported", "reason": "Reassessed"},
                            {"op": "put", "id": "P1", "text": "Automate ticket copying",
                             "status": "supported", "reason": "Narrowed thesis"})
        self.assertTrue(report["readiness"]["ready"])

    def test_transaction_rolls_back_invalid_cycle(self):
        before = self.session.read_bytes()
        self.batch({"op": "note", "reason": "Would have modified history"},
                   {"op": "put", "id": "A1", "depends_on": ["P1"], "reason": "Cycle"}, ok=False)
        self.assertEqual(self.session.read_bytes(), before)

    def test_inspection_read_only(self):
        before = self.session.read_bytes()
        for args in (("summary",), ("show", "A1"), ("layer", "foundations"),
                     ("history", "--limit", "2"), ("ready",)):
            self.run_cli(self.session, *args)
        self.assertEqual(self.session.read_bytes(), before)

    def test_freeze_resume_preserve_state_and_ancestry(self):
        frozen = self.root / "frozen.json"
        resumed = self.root / "resumed.json"
        before = self.session.read_bytes()
        receipt = self.run_cli(self.session, "freeze", frozen)
        self.assertTrue(receipt["verified"])
        snapshot = json.loads(frozen.read_text())
        self.assertEqual(snapshot["state"]["events"][-1]["op"], "freeze")
        self.assertEqual(self.session.read_bytes(), before)
        self.assertTrue(self.run_cli(frozen, "verify-snapshot")["verified"])
        frozen_before = frozen.read_bytes()
        restored = self.run_cli(resumed, "resume", frozen)
        self.assertTrue(restored["verified"])
        new_state = json.loads(resumed.read_text())
        for k in ("nodes", "focus", "position", "context", "goal", "layer"):
            self.assertEqual(new_state[k], snapshot["state"][k])
        self.assertNotEqual(new_state["session_id"], snapshot["state"]["session_id"])
        self.assertEqual(new_state["events"][:-1], snapshot["state"]["events"])
        self.assertEqual(new_state["events"][-1]["snapshot_id"], snapshot["snapshot_id"])
        self.assertEqual(frozen.read_bytes(), frozen_before)

    def test_no_clobber(self):
        frozen = self.root / "frozen.json"
        self.run_cli(self.session, "freeze", frozen)
        before = frozen.read_bytes()
        self.run_cli(self.session, "freeze", frozen, ok=False)
        self.run_cli(self.session, "resume", frozen, ok=False)
        self.run_cli(self.session, "freeze", self.session, ok=False)
        self.assertEqual(frozen.read_bytes(), before)

    def test_corruption_and_invalid_graph_rejected(self):
        frozen = self.root / "frozen.json"
        self.run_cli(self.session, "freeze", frozen)
        snap = json.loads(frozen.read_text())
        snap["state"]["goal"] = "Changed"
        frozen.write_text(json.dumps(snap))
        self.run_cli(frozen, "verify-snapshot", ok=False)
        # A recomputed digest is not an authenticity guarantee; invalid graph still fails.
        snap["state"]["nodes"]["A1"]["depends_on"] = ["P1"]
        snap.pop("sha256")
        snap["sha256"] = hashlib.sha256(json.dumps(snap, sort_keys=True, separators=(",", ":"),
                                                 ensure_ascii=False).encode()).hexdigest()
        frozen.write_text(json.dumps(snap))
        self.run_cli(frozen, "verify-snapshot", ok=False)
        dest = self.root / "rejected.json"
        self.run_cli(dest, "resume", frozen, ok=False)
        self.assertFalse(dest.exists())

    def test_old_session_can_be_frozen(self):
        state = json.loads(self.session.read_text())
        state.pop("session_id")
        state.pop("context")
        self.session.write_text(json.dumps(state))
        frozen = self.root / "frozen.json"
        self.run_cli(self.session, "freeze", frozen)
        self.assertTrue(self.run_cli(frozen, "verify-snapshot")["verified"])


if __name__ == "__main__":
    unittest.main()
