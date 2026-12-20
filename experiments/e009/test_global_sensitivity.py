import json
import unittest
from pathlib import Path

import benchmark as b
import global_sensitivity as gs

HERE = Path(__file__).parent


class GlobalSensitivity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases, cls.counts = gs.stress_decisions()
        cls.saved = json.loads((HERE / "GLOBAL_SENSITIVITY.json").read_text())

    def test_unperturbed_criteria_match_canonical_result(self):
        got = gs.evaluate(self.cases, self.counts, b.consequence,
                          list(b.WEIGHT_PROFILES.values()))[0.0035]
        canonical = json.loads((HERE / "RESULT.json").read_text())["survival_criteria"]
        self.assertEqual(list(got.values()), [
            canonical["criterion_regret_5pct_better_than_best_simple"],
            canonical["criterion_recovery_no_more_than_2pct_worse_than_best_C_or_M4"],
            canonical["criterion_severe_harm_no_more_than_2pp_worse_than_best_C_or_M4"],
            canonical["criterion_no_weight_profile_regret_over_10pct_worse_than_best_simple"],
        ])

    def test_zero_spread_engine_rewrite_is_identity(self):
        engine = gs._engine(lambda: 1.0)
        for case in self.cases:
            for action in b.ACTIONS:
                self.assertEqual(engine(case, action), b.consequence(case, action))

    def test_saved_table_reproduces(self):
        fresh = gs.audit()
        self.assertEqual(fresh["seed"], self.saved["seed"])
        self.assertEqual(
            [(r["mode"], r["spread"], r["penalty_rate"], r["passes"], r["all_four_passes"])
             for r in fresh["rows"]],
            [(r["mode"], r["spread"], r["penalty_rate"], r["passes"], r["all_four_passes"])
             for r in self.saved["rows"]])


if __name__ == "__main__":
    unittest.main()
