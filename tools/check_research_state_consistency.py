#!/usr/bin/env python3
"""Fail-closed consistency check for the public research-state prior-art claim.

This verifies metadata agreement only. It does not perform or certify a literature
search, establish topic-specific saturation, or validate scientific claims.
"""
from __future__ import annotations
import json
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = "FINAL_PURPOSE_EXECUTION_STATE.json"
README = "README.md"
ROADMAP = "research/RESEARCH_ROADMAP_v0_1_EN_KO.md"
POLICY = "research/PRIOR_ART_FIRST_RESEARCH_POLICY.md"
AUTONOMOUS_STATE = "AUTONOMOUS_RESEARCH_STATE.json"

class StateConsistencyError(ValueError):
    pass

def require(ok: bool, reason: str) -> None:
    if not ok:
        raise StateConsistencyError(reason)

def audit_continuity(state: dict, root: Path = ROOT) -> dict:
    """Validate the public continuity pointer's shape and local policy target only.

    This does not prove that the pointer is the newest remote main commit, nor
    that research activity occurred. The referenced commit must be read back
    separately against the repository's default branch.
    """
    require(type(state) is dict, "CONTINUITY_STATE_NOT_OBJECT")
    require(state.get("schema_version") == "1.1", "CONTINUITY_SCHEMA_UNSUPPORTED")
    require(state.get("status") == "ACTIVE_CONTINUITY", "CONTINUITY_STATUS_INVALID")
    head = state.get("current_public_head", "")
    require(isinstance(head, str) and re.fullmatch(r"[0-9a-f]{40}", head) is not None,
            "CONTINUITY_PUBLIC_HEAD_INVALID")
    updated = state.get("updated_at", "")
    require(isinstance(updated, str), "CONTINUITY_UPDATED_AT_INVALID")
    try:
        parsed = datetime.fromisoformat(updated.replace("Z", "+00:00"))
    except ValueError:
        raise StateConsistencyError("CONTINUITY_UPDATED_AT_INVALID") from None
    require(parsed.tzinfo is not None, "CONTINUITY_UPDATED_AT_MUST_BE_TIMEZONE_AWARE")
    policy = state.get("execution_policy", {}).get("research_work_policy", "")
    require(isinstance(policy, str) and bool(policy.strip()), "CONTINUITY_POLICY_PATH_MISSING")
    target = (root / policy).resolve()
    require(target.is_relative_to(root.resolve()) and target.is_file(),
            "CONTINUITY_POLICY_TARGET_MISSING_OR_UNSAFE")
    return {
        "status": "CONTINUITY_POINTER_SHAPE_PASS",
        "current_public_head": head,
        "timestamp_timezone_aware": True,
        "policy_target_exists": True,
        "latest_remote_head_verified": False
    }


def require(ok: bool, reason: str) -> None:
    if not ok:
        raise StateConsistencyError(reason)


def audit(state: dict, readme: str, roadmap: str, policy: str) -> dict:
    require(type(state) is dict, "STATE_NOT_OBJECT")
    hard = state.get("hard_limits")
    require(type(hard) is dict, "HARD_LIMITS_NOT_OBJECT")
    require(hard.get("first_order_prior_art") == "NOT_ESTABLISHED",
            "GLOBAL_PRIOR_ART_SATURATION_MUST_REMAIN_OPEN")
    scope = hard.get("prior_art_scope")
    require(type(scope) is dict and scope.get("status") == "NOT_ESTABLISHED",
            "PRIOR_ART_SCOPE_STATUS_MISSING_OR_PROMOTED")
    require(scope.get("scope") == "PROJECT_WIDE", "PRIOR_ART_SCOPE_NOT_EXPLICIT")
    rule = scope.get("operational_saturation_rule", "")
    require("two successive documented search rounds" in rule,
            "TOPIC_SPECIFIC_STOP_RULE_MISSING")
    require(scope.get("unsearched_languages_databases_and_access_limits") == "MUST_BE_RECORDED",
            "SEARCH_COVERAGE_LIMITS_NOT_REQUIRED")
    require(scope.get("reopen_on") == "NEW_RELEVANT_SOURCE_OR_COUNTEREVIDENCE",
            "REOPEN_CONDITION_MISSING")
    require("Literature saturation has not been established." in readme,
            "README_PRIOR_ART_BOUNDARY_MISSING")
    require("two successive documented search rounds" in roadmap,
            "ROADMAP_OPERATIONAL_SATURATION_RULE_MISSING")
    require("topic-specific" in policy.lower() and "literature saturation" in policy.lower(),
            "PRIOR_ART_FIRST_POLICY_NOT_LINKED")
    require("PRIOR_ART_FIRST" in state.get("priority_order_scope", ""),
            "RESEARCH_CYCLE_PRIORITY_SCOPE_NOT_EXPLAINED")
    return {
        "status": "RESEARCH_STATE_METADATA_CONSISTENCY_PASS",
        "global_prior_art_saturation": "NOT_ESTABLISHED",
        "topic_specific_saturation": "REQUIRES_TWO_DOCUMENTED_ROUNDS_WITHIN_DECLARED_SCOPE",
        "scientific_or_literature_validation": "NOT_PERFORMED"
    }

def main() -> None:
    try:
        state=json.loads((ROOT/STATE).read_text(encoding="utf-8"))
        readme=(ROOT/README).read_text(encoding="utf-8")
        roadmap=(ROOT/ROADMAP).read_text(encoding="utf-8")
        policy=(ROOT/POLICY).read_text(encoding="utf-8")
        continuity=json.loads((ROOT/AUTONOMOUS_STATE).read_text(encoding="utf-8"))
        result=audit(state,readme,roadmap,policy)
        result["continuity_pointer"]=audit_continuity(continuity)
        print(json.dumps(result,ensure_ascii=False,sort_keys=True))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        raise SystemExit("RESEARCH_STATE_CONSISTENCY_FAIL:"+str(exc)) from None

if __name__ == "__main__":
    main()
