#!/usr/bin/env python3
"""Fail-closed consistency check for the public research-state prior-art claim.

This verifies metadata agreement only. It does not perform or certify a literature
search, establish topic-specific saturation, or validate scientific claims.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = "FINAL_PURPOSE_EXECUTION_STATE.json"
README = "README.md"
ROADMAP = "research/RESEARCH_ROADMAP_v0_1_EN_KO.md"
POLICY = "PRIOR_ART_FIRST_RESEARCH_POLICY_EN_KO.md"

class StateConsistencyError(ValueError):
    pass

def require(ok: bool, reason: str) -> None:
    if not ok:
        raise StateConsistencyError(reason)

def audit(state: dict, readme: str, roadmap: str, policy: str) -> dict:
    require(type(state) is dict, "STATE_NOT_OBJECT")
    require(state.get("date") == "2026-12-06", "STATE_DATE_STALE")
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
    require("topic-specific literature saturation" in policy.lower(),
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
        print(json.dumps(audit(state,readme,roadmap,policy),ensure_ascii=False,sort_keys=True))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        raise SystemExit("RESEARCH_STATE_CONSISTENCY_FAIL:"+str(exc)) from None

if __name__ == "__main__":
    main()
