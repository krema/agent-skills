"""CLI regressions for the read-only plan check."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_plan.py"


def reviewed(path, **fields):
    return dict({"path": path, "status": "reviewed", "basis": "content",
                 "reason": "Keep with the project", "evidence": "Read the title page",
                 "action": "keep"}, **fields)


class PlanCheckTest(unittest.TestCase):
    def setUp(self):
        self.inventory = [{"path": "guide.pdf", "bytes": 42, "sha256": "a"},
                          {"path": "copy.pdf", "bytes": 42, "sha256": "a"},
                          {"path": "hidden", "skipped": "Out of scope"}]

    def run_check(self, plan, *flags):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            for name, rows in (("inventory", self.inventory), ("plan", plan)):
                (directory / name).write_text("".join(json.dumps(row) + "\n" for row in rows))
            result = subprocess.run([sys.executable, SCRIPT, "inventory", "plan", *flags],
                                    cwd=directory, capture_output=True, text=True)
        return result.returncode, json.loads(result.stdout)

    def test_partial_and_blocked_coverage(self):
        plan = [reviewed("guide.pdf")]
        code, result = self.run_check(plan)
        self.assertEqual(code, 2)
        self.assertEqual(result["counts"]["pending"], 1)
        plan.append({"path": "copy.pdf", "status": "blocked", "reason": "Unreadable PDF"})
        code, result = self.run_check(plan)
        self.assertEqual(code, 0)
        self.assertEqual(result["counts"]["blocked"], 1)
        self.assertEqual(result["counts"]["skipped"], 1)
        self.inventory.append({"path": "unreadable-subfolder", "error": "Permission denied"})
        self.assertEqual(self.run_check(plan)[0], 2)

    def test_filename_only_dry_run_and_explicit_rules_mode(self):
        plan = [reviewed(path, basis="metadata", evidence="PDF extension")
                for path in ("guide.pdf", "copy.pdf")]
        self.assertEqual(self.run_check(plan)[0], 1)
        self.assertEqual(self.run_check(plan, "--rules-only")[0], 0)
        plan[1]["action"] = "trash"
        self.assertEqual(self.run_check(plan, "--rules-only")[0], 1)

    def test_duplicate_needs_retained_copy_and_consistent_evidence(self):
        copy = reviewed("copy.pdf", basis="verified-duplicate", action="trash",
                        evidence="Byte comparison against guide.pdf", retained_path="guide.pdf")
        plan = [reviewed("guide.pdf"), copy]
        self.assertEqual(self.run_check(plan)[0], 0)
        self.assertEqual(self.run_check([copy])[0], 1)
        self.inventory[1]["sha256"] = "b"
        self.assertEqual(self.run_check(plan)[0], 1)

    def test_invalid_destinations_rejected(self):
        plan = [reviewed("guide.pdf", action="move", destination="Project/Guide.pdf"),
                reviewed("copy.pdf", action="archive", destination="Project/guide.pdf")]
        for destination in ("Project/guide.pdf", "project/guide.pdf/archive",
                            "../outside", "/absolute", "C:/outside", "Project\\elsewhere"):
            with self.subTest(destination=destination):
                plan[1]["destination"] = destination
                code, result = self.run_check(plan)
                self.assertEqual(code, 1)
                self.assertTrue(result["errors"])

    def test_duplicate_and_out_of_scope_rows_rejected(self):
        self.assertEqual(self.run_check([reviewed("guide.pdf")] * 2)[0], 1)
        self.assertEqual(self.run_check([reviewed("hidden")])[0], 1)
        self.assertEqual(self.run_check([{"path": "guide.pdf", "status": "pending", "action": "trash"}])[0], 1)
