import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "tools" / "check_autonomous_research_state_head.py"
STATE_PATH = "AUTONOMOUS_RESEARCH_STATE.json"


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=repo, capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise AssertionError(
            "git " + " ".join(args) + " failed: " + result.stderr
        )
    return result.stdout.strip()


class RealGitEventContextTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        git(self.repo, "init", "-q", "-b", "main")
        git(self.repo, "config", "user.name", "IVS-0R Test")
        git(self.repo, "config", "user.email", "ivs0r-test@example.invalid")
        (self.repo / "tools").mkdir()
        shutil.copyfile(CHECKER, self.repo / "tools" / CHECKER.name)
        (self.repo / "code.txt").write_text("base\n", encoding="utf-8")
        (self.repo / STATE_PATH).write_text(json.dumps({
            "current_public_head": "0" * 40,
            "current_public_head_semantics": "Head observed immediately before this state-file write.",
            "updated_at": "2026-12-09T00:00:00Z"
        }), encoding="utf-8")
        self.commit("base")
        self.base = git(self.repo, "rev-parse", "HEAD")

    def commit(self, message: str):
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-m", message)

    def refresh_state(self, checkpoint: str):
        state = json.loads((self.repo / STATE_PATH).read_text(encoding="utf-8"))
        state["current_public_head"] = checkpoint
        state["updated_at"] = "2026-12-09T00:01:00Z"
        (self.repo / STATE_PATH).write_text(
            json.dumps(state), encoding="utf-8"
        )
        self.commit("refresh public checkpoint")

    def run_checker(self, **event):
        env = os.environ.copy()
        env.update(event)
        return subprocess.run(
            [sys.executable, "tools/check_autonomous_research_state_head.py"],
            cwd=self.repo, env=env, capture_output=True, text=True, check=False
        )

    def topic_with_state_update(self, checkpoint: str):
        git(self.repo, "checkout", "-q", "-b", "topic")
        (self.repo / "code.txt").write_text("base\nfeature\n", encoding="utf-8")
        self.commit("feature code")
        self.refresh_state(checkpoint)
        return git(self.repo, "rev-parse", "HEAD")

    def test_pull_request_uses_explicit_base_and_head(self):
        pr_head = self.topic_with_state_update(self.base)
        result = self.run_checker(
            PI_EVENT_NAME="pull_request",
            PI_PR_BASE_SHA=self.base,
            PI_PR_HEAD_SHA=pr_head
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("PULL_REQUEST_EVENT", result.stdout)

    def test_main_push_accepts_rebase_merge_history(self):
        self.topic_with_state_update(self.base)
        git(self.repo, "checkout", "-q", "main")
        git(self.repo, "merge", "--ff-only", "topic")
        result = self.run_checker(
            PI_EVENT_NAME="push",
            PI_EVENT_REF="refs/heads/main",
            PI_EVENT_BEFORE=self.base
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("MAIN_PUSH_EVENT", result.stdout)

    def test_main_push_accepts_squash_merge(self):
        self.topic_with_state_update(self.base)
        git(self.repo, "checkout", "-q", "main")
        git(self.repo, "merge", "--squash", "topic")
        self.commit("squash feature")
        result = self.run_checker(
            PI_EVENT_NAME="push",
            PI_EVENT_REF="refs/heads/main",
            PI_EVENT_BEFORE=self.base
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("MAIN_PUSH_EVENT", result.stdout)

    def test_main_push_accepts_merge_commit(self):
        self.topic_with_state_update(self.base)
        git(self.repo, "checkout", "-q", "main")
        git(self.repo, "merge", "--no-ff", "-m", "merge feature", "topic")
        result = self.run_checker(
            PI_EVENT_NAME="push",
            PI_EVENT_REF="refs/heads/main",
            PI_EVENT_BEFORE=self.base
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("MAIN_PUSH_EVENT", result.stdout)

    def test_main_push_rejects_stale_before_checkpoint(self):
        (self.repo / "code.txt").write_text("base\nmain advance\n", encoding="utf-8")
        self.commit("advance main")
        before = git(self.repo, "rev-parse", "HEAD")
        old_base = self.base
        git(self.repo, "checkout", "-q", "-b", "topic")
        self.refresh_state(old_base)
        git(self.repo, "checkout", "-q", "main")
        git(self.repo, "merge", "--ff-only", "topic")
        result = self.run_checker(
            PI_EVENT_NAME="push",
            PI_EVENT_REF="refs/heads/main",
            PI_EVENT_BEFORE=before
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("STALE_PUSH_BASE_CHECKPOINT", result.stderr)

    def test_main_push_rejects_missing_state_update(self):
        (self.repo / "code.txt").write_text("base\ncode-only push\n", encoding="utf-8")
        self.commit("code only")
        result = self.run_checker(
            PI_EVENT_NAME="push",
            PI_EVENT_REF="refs/heads/main",
            PI_EVENT_BEFORE=self.base
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("STATE_FILE_NOT_REFRESHED_IN_PUSH_RANGE", result.stderr)

    def test_pull_request_rejects_stale_base_checkpoint(self):
        (self.repo / "code.txt").write_text("base\nmain advance\n", encoding="utf-8")
        self.commit("advance main")
        current_base = git(self.repo, "rev-parse", "HEAD")
        git(self.repo, "checkout", "-q", "-b", "topic")
        self.refresh_state(self.base)
        pr_head = git(self.repo, "rev-parse", "HEAD")
        result = self.run_checker(
            PI_EVENT_NAME="pull_request",
            PI_PR_BASE_SHA=current_base,
            PI_PR_HEAD_SHA=pr_head
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("STALE_PR_BASE_CHECKPOINT", result.stderr)


if __name__ == "__main__":
    unittest.main()
