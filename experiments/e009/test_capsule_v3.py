import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import run_capsule_v3 as audit


def fixture():
    profiles = {}
    stress = {}
    for policy, regret, recovery, harm in [
        ("MAK_PLUS_POINTWISE", .11, .25, .004),
        ("TWO_RULE_SIMPLE", .06, .23, .001),
        ("SECURITY_BOUNDED", .10, .25, .001),
        ("MINIMAL_4VAR", .065, .22, 0.0),
        ("PROJECT_V3", .09, .239, .016),
    ]:
        stress[policy] = {"n": 9600, "mean_regret": regret,
                          "mean_recovery": recovery, "severe_harm_rate": harm}
    for profile in audit.PROFILE_NAMES:
        profiles[profile] = {
            p: {"n": 3200, "mean_regret": v["mean_regret"]}
            for p, v in stress.items()
        }
    best = .06
    improvement = (best - .09) / best
    criteria = {
        audit.CRITERIA[0]: improvement >= .05,
        audit.CRITERIA[1]: .239 <= 1.02 * .22,
        audit.CRITERIA[2]: .016 <= .001 + .02,
        audit.CRITERIA[3]: False,
    }
    return {
        "schema_version": "1.0", "status": audit.EXPECTED_STATUS, "case_count": 32,
        "policies": list(audit.POLICIES),
        "stress_primary_definition": "variant=stress, sigma in {0.08,0.15}, all preregistered weight profiles",
        "stress_primary": stress, "stress_by_weight_profile": profiles,
        "survival_criteria": {**criteria, audit.RESIDUAL: all(criteria.values())},
        "profile_failures": list(audit.PROFILE_NAMES),
        "project_v3_vs_best_simple_regret_improvement": improvement,
    }


class Gate4Tests(unittest.TestCase):
    def test_committed_e009_result_recomputes_exactly(self):
        source = Path(__file__).resolve().parent / "RESULT.json"
        data = json.loads(source.read_text(encoding="utf-8"))
        result = audit.recompute_survival(data)
        self.assertEqual(result["status"], "PASS")
        self.assertFalse(result["computed_residual"])
        self.assertEqual(result["profile_failures"], list(audit.PROFILE_NAMES))
        self.assertAlmostEqual(result["recomputed_improvement"], -0.42348132449545167, places=12)

    def test_canonical_structure_recomputes_negative_verdict(self):
        result = audit.recompute_survival(fixture())
        self.assertEqual(result["status"], "PASS")
        self.assertFalse(result["computed_residual"])
        self.assertEqual(result["criteria_count"], 4)

    def test_missing_criterion_is_rejected(self):
        data = fixture()
        del data["survival_criteria"][audit.CRITERIA[0]]
        with self.assertRaises(audit.AuditError):
            audit.recompute_survival(data)

    def test_flipped_criterion_is_rejected(self):
        data = fixture()
        data["survival_criteria"][audit.CRITERIA[0]] = True
        with self.assertRaises(audit.AuditError):
            audit.recompute_survival(data)

    def test_declared_policy_set_is_exact(self):
        data = fixture()
        data["policies"].remove("MAK_PLUS_POINTWISE")
        with self.assertRaises(audit.AuditError):
            audit.recompute_survival(data)

    def test_duplicate_or_extra_profiles_are_rejected(self):
        data = fixture()
        data["stress_by_weight_profile"]["unregistered"] = {}
        with self.assertRaises(audit.AuditError):
            audit.recompute_survival(data)

    def test_nonfinite_is_rejected(self):
        data = fixture()
        data["stress_primary"]["PROJECT_V3"]["mean_regret"] = float("nan")
        with self.assertRaises(audit.AuditError):
            audit.recompute_survival(data)

    def test_denominator_drift_is_rejected(self):
        data = fixture()
        data["stress_primary"]["PROJECT_V3"]["n"] = 3200
        with self.assertRaises(audit.AuditError):
            audit.recompute_survival(data)


class ArtifactComparisonTests(unittest.TestCase):
    def test_semantic_result_and_receipt_hash_allow_formatting_difference(self):
        value = {"policy": "PROJECT_V3", "note": "é", "regret": 0.25}
        generated = json.dumps(value, sort_keys=True, separators=(",", ":"),
                               ensure_ascii=False).encode("utf-8")
        reference = json.dumps(value, indent=2, ensure_ascii=False).encode("utf-8")
        receipt = {
            "generated_result_sha256": hashlib.sha256(generated).hexdigest(),
            "semantic_result_sha256": audit.canonical_json_hash(value),
        }
        result = audit.compare_result_payloads(generated, reference, receipt)
        self.assertFalse(result["byte_exact"])
        self.assertTrue(result["semantic_exact"])
        self.assertTrue(result["receipt_raw_hash_match"])
        self.assertTrue(result["receipt_semantic_hash_match"])

    def test_receipt_raw_hash_mutation_is_rejected(self):
        value = {"regret": 0.25}
        generated = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
        receipt = {
            "generated_result_sha256": "0" * 64,
            "semantic_result_sha256": audit.canonical_json_hash(value),
        }
        result = audit.compare_result_payloads(generated, generated, receipt)
        self.assertFalse(result["receipt_raw_hash_match"])
        self.assertTrue(result["receipt_semantic_hash_match"])


class ReceiptTests(unittest.TestCase):
    def test_valid_receipt_schema_is_accepted(self):
        receipt = {
            "schema_version": "1.0", "experiment": "E009",
            "execution_type": "PROJECT_RERUN_SYNTHETIC_NOT_INDEPENDENT",
            "executable_spec_commit": "a" * 40, "benchmark_git_blob_sha": "b" * 40,
            "benchmark_sha256": "c" * 64, "generated_result_sha256": "d" * 64,
            "semantic_result_sha256": "e" * 64, "result_status": "PROJECT_V3_RESIDUAL_SURVIVES_FALSE",
            "policy_or_threshold_changes_after_spec_merge": False,
            "independent_validation": False, "generation_promotion": False,
            "scientific_evidence_boundary": "synthetic project rerun only",
        }
        audit._strict_receipt_schema(receipt)

    def test_receipt_required_key_removal_is_rejected(self):
        receipt = {
            "schema_version": "1.0", "experiment": "E009",
            "execution_type": "PROJECT_RERUN_SYNTHETIC_NOT_INDEPENDENT",
            "executable_spec_commit": "x", "benchmark_git_blob_sha": "x",
            "benchmark_sha256": "x", "generated_result_sha256": "x",
            "semantic_result_sha256": "x", "result_status": "x",
            "policy_or_threshold_changes_after_spec_merge": False,
            "independent_validation": False, "generation_promotion": False,
            "scientific_evidence_boundary": "synthetic project rerun only",
        }
        del receipt["benchmark_sha256"]
        with self.assertRaisesRegex(audit.AuditError, "SCHEMA_MISSING_REQUIRED_KEYS"):
            audit._strict_receipt_schema(receipt)


class FinalReceiptTests(unittest.TestCase):
    def test_final_report_hash_and_gate_consistency(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            report_path = root / "report.json"
            hash_path = root / "report.sha256"
            report = {
                "report_type": "E009_STRICT_AUDIT_V3",
                "timestamp_utc": "2026-12-02T00:00:00+00:00",
                "source_commit": "a" * 40,
                "environment": {},
                "scientific_boundary": {},
                "overall_status": "PASS",
                "gates": {f"G{i}": {"status": "PASS"} for i in range(1, 7)},
            }
            audit.atomic_json(report_path, report)
            audit.atomic_text(hash_path, audit.sha256(report_path) + "\n")
            self.assertEqual(audit.verify_final_report(report_path, hash_path)["status"], "PASS")
            report["gates"]["G3"] = {"status": "FAIL"}
            audit.atomic_json(report_path, report)
            audit.atomic_text(hash_path, audit.sha256(report_path) + "\n")
            self.assertEqual(audit.verify_final_report(report_path, hash_path)["reason"],
                             "OVERALL_PASS_WITH_NONPASS_GATE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
