#!/usr/bin/env python3
"""Fail closed when the public continuity checkpoint is stale.

On a main checkout, the state file must be changed in the current HEAD commit.
On a pull_request merge checkout, its checkpoint must equal the PR base (HEAD^1),
and the state-file commit must be in the PR head (HEAD^2) history.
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

    head = git("rev-parse", "HEAD")
    head_parents = git("show", "-s", "--format=%P", head).split()
    state_commit = git("log", "-1", "--format=%H", "--", STATE_PATH)
    if not SHA_RE.fullmatch(state_commit):
        raise StateHeadError("STATE_FILE_COMMIT_NOT_FOUND")
    state_parents = git("show", "-s", "--format=%P", state_commit).split()
    if not state_parents:
        raise StateHeadError("STATE_FILE_COMMIT_HAS_NO_PARENT")
    git("cat-file", "-e", checkpoint + "^{commit}")

    if len(head_parents) >= 2:
        # GitHub pull_request checkout: first parent is base, second is PR head.
        base, pr_head = head_parents[0], head_parents[1]
        if checkpoint != base:
            raise StateHeadError(
                "STALE_PR_BASE_CHECKPOINT: expected " + base + " but state records " + checkpoint
            )
        git("merge-base", "--is-ancestor", checkpoint, state_commit)
        git("merge-base", "--is-ancestor", state_commit, pr_head)
        context = "PULL_REQUEST_MERGE"
    else:
        # Main/push checkout: the checkpoint must be refreshed in this exact HEAD commit.
        if state_commit != head:
            raise StateHeadError(
                "STALE_MAIN_CHECKPOINT: state file last changed in "
                + state_commit + " but current HEAD is " + head
            )
        if state_parents[0] != checkpoint:
            raise StateHeadError(
                "STALE_MAIN_BASE_CHECKPOINT: expected first parent "
                + state_parents[0] + " but state records " + checkpoint
            )
        context = "MAIN_HEAD"

    return {
        "status": "AUTONOMOUS_RESEARCH_STATE_HEAD_PASS",
        "context": context,
        "checkpoint": checkpoint,
        "state_file_commit": state_commit,
        "current_head": head,
        "check_scope": "HEAD_FRESHNESS_AND_GIT_PROVENANCE_ONLY_NOT_RESEARCH_VALIDITY",
    }


def main() -> None:
    try:
        print(json.dumps(audit(), ensure_ascii=False, sort_keys=True))
    except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
        raise SystemExit("AUTONOMOUS_RESEARCH_STATE_HEAD_FAIL:" + str(exc)) from None


if __name__ == "__main__":
    main()
