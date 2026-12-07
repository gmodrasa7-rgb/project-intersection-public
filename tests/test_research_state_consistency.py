import copy
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import check_research_state_consistency as check

class ResearchStateConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state=json.loads((ROOT/check.STATE).read_text(encoding="utf-8"))
        cls.readme=(ROOT/check.README).read_text(encoding="utf-8")
        cls.roadmap=(ROOT/check.ROADMAP).read_text(encoding="utf-8")
        cls.policy=(ROOT/check.POLICY).read_text(encoding="utf-8")

    def test_autonomous_continuity_pointer_shape_and_policy_target(self):
        state=json.loads((ROOT/check.AUTONOMOUS_STATE).read_text(encoding="utf-8"))
        out=check.audit_continuity(state)
        self.assertEqual(out["status"],"CONTINUITY_POINTER_SHAPE_PASS")
        self.assertFalse(out["latest_remote_head_verified"])

    def test_invalid_continuity_head_is_rejected(self):
        state=json.loads((ROOT/check.AUTONOMOUS_STATE).read_text(encoding="utf-8"))
        state["current_public_head"]="NOT_A_COMMIT"
        with self.assertRaisesRegex(check.StateConsistencyError,"CONTINUITY_PUBLIC_HEAD_INVALID"):
            check.audit_continuity(state)

    def test_naive_continuity_timestamp_is_rejected(self):
        state=json.loads((ROOT/check.AUTONOMOUS_STATE).read_text(encoding="utf-8"))
        state["updated_at"]="2026-12-08T01:16:01"
        with self.assertRaisesRegex(check.StateConsistencyError,"TIMEZONE_AWARE"):
            check.audit_continuity(state)

    def test_missing_continuity_policy_target_is_rejected(self):
        state=json.loads((ROOT/check.AUTONOMOUS_STATE).read_text(encoding="utf-8"))
        state["execution_policy"]["research_work_policy"]="../outside.md"
        with self.assertRaisesRegex(check.StateConsistencyError,"POLICY_TARGET_MISSING"):
            check.audit_continuity(state)

    def test_current_public_state_keeps_global_saturation_open(self):
        out=check.audit(self.state,self.readme,self.roadmap,self.policy)
        self.assertEqual(out["global_prior_art_saturation"],"NOT_ESTABLISHED")
        self.assertEqual(out["scientific_or_literature_validation"],"NOT_PERFORMED")

    def test_old_global_saturation_claim_is_rejected(self):
        data=copy.deepcopy(self.state)
        data["hard_limits"]["first_order_prior_art"]="SATURATED_WITH_REOPEN_CONDITIONS"
        with self.assertRaisesRegex(check.StateConsistencyError,"GLOBAL_PRIOR_ART"):
            check.audit(data,self.readme,self.roadmap,self.policy)

    def test_missing_topic_specific_stop_rule_is_rejected(self):
        data=copy.deepcopy(self.state)
        data["hard_limits"]["prior_art_scope"]["operational_saturation_rule"]="stop whenever convenient"
        with self.assertRaisesRegex(check.StateConsistencyError,"TOPIC_SPECIFIC_STOP_RULE"):
            check.audit(data,self.readme,self.roadmap,self.policy)

    def test_coverage_limit_requirement_is_fail_closed(self):
        data=copy.deepcopy(self.state)
        data["hard_limits"]["prior_art_scope"]["unsearched_languages_databases_and_access_limits"]="OPTIONAL"
        with self.assertRaisesRegex(check.StateConsistencyError,"SEARCH_COVERAGE_LIMITS"):
            check.audit(data,self.readme,self.roadmap,self.policy)

    def test_readme_boundary_cannot_be_removed(self):
        with self.assertRaisesRegex(check.StateConsistencyError,"README_PRIOR_ART_BOUNDARY"):
            check.audit(self.state,self.readme.replace("Literature saturation has not been established.",""),self.roadmap,self.policy)

    def test_roadmap_rule_cannot_be_removed(self):
        with self.assertRaisesRegex(check.StateConsistencyError,"ROADMAP_OPERATIONAL"):
            check.audit(self.state,self.readme,self.roadmap.replace("two successive documented search rounds","one search"),self.policy)

if __name__=="__main__":
    unittest.main(verbosity=2)
