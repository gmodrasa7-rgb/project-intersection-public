#!/usr/bin/env python3
"""Verify the public continuity checkpoint using the actual GitHub event context.

The checkpoint is the main/base SHA observed before the state update. PR events
use the current PR base/head SHAs; main push events use the webhook's before SHA.
This verifies Git provenance only, not scientific validity.
"""
from __future__ import annotations

import json
import os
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
        raise StateHeadError(
            "GIT_COMMAND_FAILED:" + " ".join(args) + ":" + result.stderr.strip()
        )
    return result.stdout.strip()


def require_sha(value: str | None, label: str) -> str:
    if not isinstance(value, str) or not SHA_RE.fullmatch(value):
        raise StateHeadError(label + "_INVALID_OR_MISSING")
    git("cat-file", "-e", value + "^{commit}")
    return value


def require_ancestor(ancestor: str, descendant: str, label: str) -> None:
    try:
        git("merge-base", "--is-ancestor", ancestor, descendant)
    except StateHeadError:
        raise StateHeadError(label) from None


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
    event_name = os.environ.get("PI_EVENT_NAME", "")
    event_ref = os.environ.get("PI_EVENT_REF", "")

    if event_name == "pull_request":
        base = require_sha(os.environ.get("PI_PR_BASE_SHA"), "PR_BASE_SHA")
        pr_head = require_sha(os.environ.get("PI_PR_HEAD_SHA"), "PR_HEAD_SHA")
        if checkpoint != base:
            raise StateHeadError(
                "STALE_PR_BASE_CHECKPOINT: expected " + base + " but state records " + checkpoint
            )
        state_commit = git("log", "-1", "--format=%H", pr_head, "--", STATE_PATH)
        require_sha(state_commit, "PR_STATE_FILE_COMMIT")
        require_ancestor(base, state_commit, "PR_STATE_COMMIT_NOT_DESCENDED_FROM_BASE")
        require_ancestor(state_commit, pr_head, "PR_STATE_COMMIT_NOT_IN_HEAD_HISTORY")
        context = "PULL_REQUEST_EVENT"

    elif event_name == "push" and event_ref == "refs/heads/main":
        before = require_sha(os.environ.get("PI_EVENT_BEFORE"), "PUSH_BEFORE_SHA")
        if checkpoint != before:
            raise StateHeadError(
                "STALE_PUSH_BASE_CHECKPOINT: expected " + before + " but state records " + checkpoint
            )
        state_commit = git("log", "-1", "--format=%H", head, "--", STATE_PATH)
        changed_in_push = git(
            "log", "-1", "--format=%H", before + ".." + head, "--", STATE_PATH
        )
        if not state_commit or changed_in_push != state_commit:
            raise StateHeadError("STATE_FILE_NOT_REFRESHED_IN_PUSH_RANGE")
        require_ancestor(before, state_commit, "PUSH_STATE_COMMIT_NOT_DESCENDED_FROM_BEFORE")
        require_ancestor(state_commit, head, "PUSH_STATE_COMMIT_NOT_IN_HEAD_HISTORY")
        context = "MAIN_PUSH_EVENT"

    else:
        # Manual runs lack the webhook's before/base fields. Keep a bounded
        # structural fallback, but do not pretend it is equivalent to event proof.
        head_parents = git("show", "-s", "--format=%P", head).split()
        state_commit = git("log", "-1", "--format=%H", head, "--", STATE_PATH)
        require_sha(state_commit, "STATE_FILE_COMMIT")
        if len(head_parents) >= 2:
            base, side_head = head_parents[0], head_parents[1]
            if checkpoint != base:
                raise StateHeadError("STALE_MANUAL_MERGE_BASE_CHECKPOINT")
            require_ancestor(base, state_commit, "STATE_COMMIT_NOT_DESCENDED_FROM_BASE")
            require_ancestor(state_commit, side_head, "STATE_COMMIT_NOT_IN_SECOND_PARENT_HISTORY")
            context = "MANUAL_MERGE_STRUCTURAL_ONLY"
        else:
            if state_commit != head:
                raise StateHeadError("STALE_MANUAL_SINGLE_PARENT_CHECKPOINT")
            require_ancestor(checkpoint, head, "MANUAL_CHECKPOINT_NOT_ANCESTOR_OF_HEAD")
            context = "MANUAL_SINGLE_PARENT_STRUCTURAL_ONLY"

    return {
        "status": "AUTONOMOUS_RESEARCH_STATE_HEAD_PASS",
        "context": context,
        "checkpoint": checkpoint,
        "state_file_commit": state_commit,
        "current_head": head,
        "check_scope": "GITHUB_EVENT_AND_GIT_PROVENANCE_ONLY_NOT_RESEARCH_VALIDITY",
    }


def main() -> None:
    try:
        print(json.dumps(audit(), ensure_ascii=False, sort_keys=True))
    except (OSError, ValueError, TypeError, KeyError, json.JSONDecodeError) as exc:
        raise SystemExit("AUTONOMOUS_RESEARCH_STATE_HEAD_FAIL:" + str(exc)) from None


if __name__ == "__main__":
    main()
