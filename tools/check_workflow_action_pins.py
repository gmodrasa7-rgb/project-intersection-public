#!/usr/bin/env python3
"""Require immutable commit-SHA references for every external GitHub Action.

This checks direct workflow references only. A generated GitHub Actions dependency
lockfile is still required to pin and verify transitive action dependencies.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_DIR = ROOT / ".github" / "workflows"
USES = re.compile(r"^\s*(?:-\s*)?uses:\s*([^\s#]+)")
FULL_SHA = re.compile(r"^[0-9a-fA-F]{40}$")


def audit_text(path: str, content: str) -> list[str]:
    errors = []
    for line_no, line in enumerate(content.splitlines(), 1):
        match = USES.match(line)
        if not match:
            continue
        target = match.group(1)
        if target.startswith(("./", "$/")):
            continue
        if "${{" in target:
            errors.append(f"{path}:{line_no}:DYNAMIC_ACTION_REFERENCE")
            continue
        if "@" not in target:
            errors.append(f"{path}:{line_no}:ACTION_REF_MISSING_COMMIT_SHA")
            continue
        repository, revision = target.rsplit("@", 1)
        if "/" not in repository:
            errors.append(f"{path}:{line_no}:ACTION_REPOSITORY_INVALID")
        elif not FULL_SHA.fullmatch(revision):
            errors.append(f"{path}:{line_no}:ACTION_REF_NOT_FULL_COMMIT_SHA")
    return errors


def audit(root: Path = ROOT) -> dict:
    directory = root / ".github" / "workflows"
    files = sorted(list(directory.glob("*.yml")) + list(directory.glob("*.yaml")))
    if not files:
        return {"status": "BLOCKED_NO_WORKFLOWS", "workflows": 0,
                "external_action_refs": 0, "errors": ["WORKFLOW_DIRECTORY_EMPTY"]}
    errors = []
    references = 0
    for path in files:
        content = path.read_text(encoding="utf-8")
        refs = [m.group(1) for line in content.splitlines() if (m := USES.match(line))]
        references += sum(not ref.startswith(("./", "$/")) for ref in refs)
        errors.extend(audit_text(path.relative_to(root).as_posix(), content))
    return {
        "status": "ACTION_PIN_AUDIT_PASS" if not errors else "BLOCKED_UNPINNED_ACTION",
        "workflows": len(files),
        "external_action_refs": references,
        "errors": errors,
        "scope": "DIRECT_ACTION_REFERENCES_ONLY_TRANSITIVE_DEPENDENCIES_NOT_LOCKED",
    }


def main() -> None:
    import json
    result = audit()
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    if result["status"] != "ACTION_PIN_AUDIT_PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
