#!/usr/bin/env python3
"""Verify that the public continuity state points to the parent of its own Git commit.

The JSON cannot contain its own commit SHA without changing that SHA. Therefore
current_public_head must equal the first parent of the commit that last changed
AUTONOMOUS_RESEARCH_STATE.json. This check verifies Git history, not science.
"""
from __future__ import annotations
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = "AUTONOMOUS_RESEARCH_STATE.json"
SHA_RE = re.compile(r"^[0-9a-f]{40}$")


class StateHeadError(ValueError):
    pass


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise StateHeadError("GIT_COMMAND_FAILED:" + " ".join(args) + ":" + result.stderr.strip())
    return result.stdout.strip()


def audit() -> dict:
    state = json.loads((ROOT / STATE_PATH).read_text(encoding="utf-8"))
    checkpoint = state.get("current_public_head")
    if not isinstance(checkpoint, str) or not SHA_RE.fullmatch(checkpoint):
        raise StateHeadError("CURRENT_PUBLIC_HEAD_INVALID")
    semantics = state.get("current_public_head_semantics", "")
    if "Head observed immediately before this state-file write" not in semantics:
        raise StateHeadError("HEAD_POINTER_SEMANTICS_MISSING")
    updated = state.get("updated_at")
    if not isinstance(updated, str):
        raise StateHeadError("UPDATED_AT_MISSING")
    try:
        parsed = datetime.fromisoformat(updated.replace("Z", "+00:00"))
    except ValueError:
        raise StateHeadError("UPDATED_AT_INVALID") from None
    if parsed.tzinfo is None:
        raise StateHeadError("UPDATED_AT_MUST_INCLUDE_TIMEZONE")

    state_commit = git("log", "-1", "--format=%H", "--", STATE_PATH)
    if not SHA_RE.fullmatch(state_commit):
        raise StateHeadError("STATE_FILE_COMMIT_NOT_FOUND")
    parents = git("show", "-s", "--format=%P", state_commit).split()
    if not parents:
        raise StateHeadError("STATE_FILE_COMMIT_HAS_NO_PARENT")
    if parents[0] != checkpoint:
        raise StateHeadError(
            "STALE_HEAD_CHECKPOINT: expected first parent "
            + parents[0] + " but state records " + checkpoint
        )
    git("cat-file", "-e", checkpoint + "^{commit}")
    git("merge-base", "--is-ancestor", state_commit, "HEAD")
    return {
        "status": "AUTONOMOUS_RESEARCH_STATE_HEAD_PASS",
        "checkpoint": checkpoint,
        "state_file_commit": state_commit,
        "current_head": git("rev-parse", "HEAD"),
        "check_scope": "GIT_STATE_POINTER_INTEGRITY_ONLY_NOT_RESEARCH_VALIDITY",
    }


def main() -> None:
    try:
        print(json.dumps(audit(), ensure_ascii=False, sort_keys=True))
    except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
        raise SystemExit("AUTONOMOUS_RESEARCH_STATE_HEAD_FAIL:" + str(exc)) from None


if __name__ == "__main__":
    main()
