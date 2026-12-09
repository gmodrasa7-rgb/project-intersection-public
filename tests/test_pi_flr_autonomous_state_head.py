import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_autonomous_research_state_head as guard

H = "a" * 40
B = "b" * 40
M = "c" * 40
S = "d" * 40
T = "e" * 40


class AutonomousStateHeadTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old_root = guard.ROOT
        guard.ROOT = Path(self.tmp.name)
        self.addCleanup(setattr, guard, "ROOT", self.old_root)
        (guard.ROOT / guard.STATE_PATH).write_text(json.dumps({
            "current_public_head": B,
            "current_public_head_semantics": "Head observed immediately before this state-file write.",
            "updated_at": "2026-12-09T02:07:54Z"
        }), encoding="utf-8")

    def test_main_head_requires_state_file_in_current_commit(self):
        def fake(*args):
            if args == ("rev-parse", "HEAD"): return H
            if args == ("show", "-s", "--format=%P", H): return B
            if args == ("log", "-1", "--format=%H", "--", guard.STATE_PATH): return H
            if args == ("cat-file", "-e", B + "^{commit}"): return ""
            raise AssertionError(args)
        with patch.object(guard, "git", side_effect=fake):
            self.assertEqual(guard.audit()["context"], "MAIN_HEAD")

    def test_pull_request_requires_checkpoint_equal_current_base(self):
        def fake(*args):
            if args == ("rev-parse", "HEAD"): return M
            if args == ("show", "-s", "--format=%P", M): return B + " " + T
            if args == ("log", "-1", "--format=%H", "--", guard.STATE_PATH): return S
            if args == ("show", "-s", "--format=%P", S): return B
            if args == ("cat-file", "-e", B + "^{commit}"): return ""
            if args == ("merge-base", "--is-ancestor", B, S): return ""
            if args == ("merge-base", "--is-ancestor", S, T): return ""
            raise AssertionError(args)
        with patch.object(guard, "git", side_effect=fake):
            self.assertEqual(guard.audit()["context"], "PULL_REQUEST_MERGE")

    def test_stale_main_state_is_rejected(self):
        def fake(*args):
            if args == ("rev-parse", "HEAD"): return H
            if args == ("show", "-s", "--format=%P", H): return B
            if args == ("log", "-1", "--format=%H", "--", guard.STATE_PATH): return S
            if args == ("show", "-s", "--format=%P", S): return B
            if args == ("cat-file", "-e", B + "^{commit}"): return ""
            raise AssertionError(args)
        with patch.object(guard, "git", side_effect=fake):
            with self.assertRaisesRegex(guard.StateHeadError, "STALE_MAIN_CHECKPOINT"):
                guard.audit()

    def test_stale_pull_request_base_is_rejected(self):
        def fake(*args):
            if args == ("rev-parse", "HEAD"): return M
            if args == ("show", "-s", "--format=%P", M): return H + " " + T
            if args == ("log", "-1", "--format=%H", "--", guard.STATE_PATH): return S
            if args == ("show", "-s", "--format=%P", S): return B
            if args == ("cat-file", "-e", B + "^{commit}"): return ""
            raise AssertionError(args)
        with patch.object(guard, "git", side_effect=fake):
            with self.assertRaisesRegex(guard.StateHeadError, "STALE_PR_BASE_CHECKPOINT"):
                guard.audit()


if __name__ == "__main__":
    unittest.main()
