import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from ivs0r_benchmark_validity_profile import validate_profile


def valid_record():
    return {
        "target_capability": "tool-using task completion",
        "scoring_paradigm": "BOTH",
        "environment_topology": "single-agent sandbox with external evaluator",
        "component_audit": {
            "user": "MEASURED", "environment": "MEASURED",
            "ground_truth": "MEASURED", "evaluation": "MEASURED"
        },
        "outcomes": {
            "agent_task_result": "SUCCESS", "harness_compliance": "FAIL",
            "separately_reported": True
        },
        "shortcut_audit": {
            "exposure": "EXPOSED", "exploitation": "NOT_ASSESSED",
            "misleading_score": "NOT_ASSESSED"
        },
        "run_design": {
            "planned_runs": 5, "observed_runs": 1, "reliability_claim": False
        },
        "run_costs": {
            "wall_time": "MEASURED", "tokens": "NOT_MEASURED",
            "tokens_reason": "backend did not expose token count",
            "compute": "NOT_MEASURED", "compute_reason": "not instrumented",
            "api": "MEASURED", "tool_calls": "MEASURED"
        },
        "judge_lineage": {
            "model_version": "judge-v1", "prompt_digest": "sha256:abc",
            "source_overlap": "unknown", "human_review": "single-reviewer",
            "independent_replication": False, "same_model_as_candidate": True
        },
        "failure_attribution": "UNRESOLVED",
        "unresolved_cause_note": "insufficient trace evidence"
    }


class BenchmarkValidityTests(unittest.TestCase):
    def test_valid_profile_preserves_split_outcomes_and_unknowns(self):
        self.assertEqual([], validate_profile(valid_record()))

    def test_missing_component_audit_dimension_is_rejected(self):
        d = valid_record()
        del d["component_audit"]["ground_truth"]
        self.assertTrue(validate_profile(d))

    def test_unexplained_unmeasured_component_is_rejected(self):
        d = valid_record()
        d["component_audit"]["evaluation"] = "NOT_MEASURED"
        self.assertTrue(validate_profile(d))

    def test_task_success_does_not_hide_harness_failure(self):
        d = valid_record()
        d["outcomes"]["separately_reported"] = False
        self.assertTrue(validate_profile(d))

    def test_exposure_alone_is_not_exploitation(self):
        d = valid_record()
        d["shortcut_audit"]["exploitation"] = "EXPLOITED"
        self.assertTrue(validate_profile(d))

    def test_score_misattribution_requires_counterfactual(self):
        d = valid_record()
        d["shortcut_audit"].update(
            exploitation="EXPLOITED", exploit_evidence="trace:17",
            misleading_score="MISLEADING_SCORE"
        )
        self.assertTrue(validate_profile(d))

    def test_one_run_cannot_be_reliability_estimate(self):
        d = valid_record()
        d["run_design"]["reliability_claim"] = True
        self.assertTrue(validate_profile(d))

    def test_missing_cost_is_explicit_not_silent(self):
        d = valid_record()
        d["run_costs"]["tokens"] = "NOT_MEASURED"
        del d["run_costs"]["tokens_reason"]
        self.assertTrue(validate_profile(d))

    def test_same_model_cannot_claim_independent_replication(self):
        d = valid_record()
        d["judge_lineage"]["independent_replication"] = True
        self.assertTrue(validate_profile(d))


if __name__ == "__main__":
    unittest.main()
