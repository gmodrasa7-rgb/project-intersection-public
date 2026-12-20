"""Cross-cutting validity profile for the existing IVS-0R evidence gate.

This module is a composable validator, not a scientific score or a replacement
for the IVS-0R gate. It prevents benchmark/process evidence from being collapsed.
"""
from __future__ import annotations

COMPONENTS = ("user", "environment", "ground_truth", "evaluation")
MEASURED = {"MEASURED", "NOT_MEASURED", "NOT_IDENTIFIABLE"}
CAUSES = {
    "MODEL", "HARNESS", "TASK_SPEC", "ENVIRONMENT", "GROUND_TRUTH",
    "EVALUATOR", "MULTIPLE", "UNRESOLVED",
}


def validate_profile(record):
    """Return structural errors; never infer scientific truth from a pass."""
    errors = []

    def need(condition, message):
        if not condition:
            errors.append(message)

    if not isinstance(record, dict):
        return ["record must be an object"]

    need(bool(record.get("target_capability")), "target_capability missing")
    need(record.get("scoring_paradigm") in {"TASK_SUCCESS", "PROCESS_COMPLIANCE", "BOTH"},
         "scoring_paradigm invalid")
    need(bool(record.get("environment_topology")), "environment_topology missing")

    audit = record.get("component_audit")
    need(isinstance(audit, dict), "component_audit missing")
    if isinstance(audit, dict):
        for key in COMPONENTS:
            need(audit.get(key) in MEASURED, f"component_audit.{key} missing/invalid")
            if audit.get(key) == "NOT_MEASURED":
                need(bool(audit.get(key + "_reason")),
                     f"component_audit.{key}_reason required when not measured")

    outcomes = record.get("outcomes")
    need(isinstance(outcomes, dict), "outcomes missing")
    if isinstance(outcomes, dict):
        need(outcomes.get("agent_task_result") in {"SUCCESS", "FAILURE", "PARTIAL", "NOT_MEASURED"},
             "agent_task_result invalid")
        need(outcomes.get("harness_compliance") in {"PASS", "FAIL", "NOT_MEASURED"},
             "harness_compliance invalid")
        need(outcomes.get("separately_reported") is True,
             "agent and harness outcomes must be separately reported")

    hacking = record.get("shortcut_audit")
    need(isinstance(hacking, dict), "shortcut_audit missing")
    if isinstance(hacking, dict):
        exposure = hacking.get("exposure")
        exploitation = hacking.get("exploitation")
        misleading = hacking.get("misleading_score")
        need(exposure in {"NOT_ASSESSED", "EXPOSED"}, "shortcut exposure state invalid")
        need(exploitation in {"NOT_ASSESSED", "EXPLOITED"}, "shortcut exploitation state invalid")
        need(misleading in {"NOT_ASSESSED", "MISLEADING_SCORE"}, "score-attribution state invalid")
        if exploitation == "EXPLOITED":
            need(exposure == "EXPOSED", "exploitation requires separately recorded exposure")
            need(bool(hacking.get("exploit_evidence")),
                 "exploitation requires traceable exploit_evidence")
        if misleading == "MISLEADING_SCORE":
            need(exploitation == "EXPLOITED",
                 "misleading score requires exploitation evidence")
            need(bool(hacking.get("intended_capability_counterfactual")),
                 "score misattribution requires intended-capability counterfactual")

    runs = record.get("run_design")
    need(isinstance(runs, dict), "run_design missing")
    if isinstance(runs, dict):
        planned, observed = runs.get("planned_runs"), runs.get("observed_runs")
        need(type(planned) is int and planned > 0, "planned_runs must be positive integer")
        need(type(observed) is int and 0 <= observed <= planned,
             "observed_runs must be within planned_runs")
        if runs.get("reliability_claim") is True:
            need(type(observed) is int and observed >= 2,
                 "single selected run cannot support reliability claim")
            need(bool(runs.get("independent_run_protocol")),
                 "reliability claim requires independent_run_protocol")

    costs = record.get("run_costs")
    need(isinstance(costs, dict), "run_costs missing")
    if isinstance(costs, dict):
        for key in ("wall_time", "tokens", "compute", "api", "tool_calls"):
            need(costs.get(key) in {"MEASURED", "NOT_MEASURED"},
                 f"run_costs.{key} must be MEASURED or NOT_MEASURED")
            if costs.get(key) == "NOT_MEASURED":
                need(bool(costs.get(key + "_reason")),
                     f"run_costs.{key}_reason required when not measured")

    judge = record.get("judge_lineage")
    need(isinstance(judge, dict), "judge_lineage missing")
    if isinstance(judge, dict):
        for key in ("model_version", "prompt_digest", "source_overlap", "human_review"):
            need(bool(judge.get(key)), f"judge_lineage.{key} missing")
        if judge.get("independent_replication") is True:
            need(judge.get("same_model_as_candidate") is False,
                 "same-model agreement is not independent replication")

    cause = record.get("failure_attribution")
    need(cause in CAUSES, "failure_attribution invalid")
    if cause == "UNRESOLVED":
        need(bool(record.get("unresolved_cause_note")),
             "unresolved cause must remain explicitly documented")

    return errors
