import json
import unittest
from pathlib import Path

import benchmark as b
import penalty_sensitivity as ps


class PenaltySensitivity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = ps.audit()

    def test_frozen_run_matches_canonical_and_globals_are_restored(self):
        canonical = json.loads((Path(__file__).parent / "RESULT.json").read_text())
        for p, v in canonical["stress_primary"].items():
            self.assertAlmostEqual(self.a["frozen"]["mean_regret"][p], v["mean_regret"], places=12)
        self.assertEqual(b.COMPLEXITY_PENALTY_PER_INPUT, 0.0035)
        self.assertEqual(b.POLICY_COMPLEXITY["TWO_RULE_SIMPLE"], 3)

    def test_without_penalty_best_simple_changes_and_v3_still_loses(self):
        r = self.a["no_penalty"]
        self.assertEqual(r["best_simple"], "MINIMAL_4VAR")
        self.assertLess(r["mean_regret"]["PROJECT_V3"], r["mean_regret"]["TWO_RULE_SIMPLE"])
        self.assertAlmostEqual(r["project_v3_relative_excess_vs_best_simple"], 0.2621, places=4)

    def test_declared_counts_differ_from_action_affecting_inputs(self):
        used = self.a["inputs_affecting_action"]
        mismatch = {p for p, v in used.items() if len(v) != b.POLICY_COMPLEXITY[p]}
        self.assertEqual(mismatch, {"MAK_PLUS_POINTWISE", "TWO_RULE_SIMPLE"})

    def test_verdict_is_unchanged_in_every_variant(self):
        for key in ("frozen", "no_penalty", "counts_action_affecting"):
            self.assertFalse(self.a[key]["survival_criteria"]["project_v3_residual_survives"])


if __name__ == "__main__":
    unittest.main()
