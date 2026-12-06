import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_workflow_action_pins import audit, audit_text


class WorkflowActionPinTests(unittest.TestCase):
    def test_full_commit_sha_is_accepted(self):
        self.assertEqual(
            audit_text("workflow.yml",
                       "steps:\n  - uses: actions/checkout@"
                       "0123456789abcdef0123456789abcdef01234567\n"),
            [])

    def test_movable_tag_is_rejected(self):
        errors = audit_text("workflow.yml", "  - uses: actions/checkout@v4\n")
        self.assertTrue(any("ACTION_REF_NOT_FULL_COMMIT_SHA" in x for x in errors))

    def test_dynamic_action_reference_is_rejected(self):
        errors = audit_text("workflow.yml", "  - uses: ${{ inputs.action }}\n")
        self.assertTrue(any("DYNAMIC_ACTION_REFERENCE" in x for x in errors))

    def test_local_action_is_allowed(self):
        self.assertEqual(audit_text("workflow.yml", "  - uses: ./.github/actions/local\n"), [])

    def test_missing_revision_is_rejected(self):
        errors = audit_text("workflow.yml", "  - uses: actions/checkout\n")
        self.assertTrue(any("ACTION_REF_MISSING_COMMIT_SHA" in x for x in errors))

    def test_repository_workflows_are_all_directly_pinned(self):
        result = audit()
        self.assertEqual(result["status"], "ACTION_PIN_AUDIT_PASS", result["errors"])
        self.assertGreater(result["workflows"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
