"""C11 replay: real-check invocation and metamorphic counterexamples.

Tests execute a fake subprocess to check orchestration, not the real tools.
The deployed CI invokes those tools on the actual changed repository.
"""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import pi_flr_replay_gate as rg


class ReplayGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((ROOT/rg.TRANSFER_PATH).read_text(encoding="utf-8"))
        cls.workflow=(ROOT/".github/workflows/pi-flr-integrity.yml").read_text(encoding="utf-8")

    def test_readme_replays_real_language_l0_and_manifest_commands(self):
        plan=rg.planned_replay(self.data,["README.md"])
        self.assertEqual(plan["check_ids"],
                         ["LANGUAGE","README_L0","RESEARCH_STATE","RISE_MANIFEST"])
        self.assertEqual(plan["matched_paths"],["README.md"])

    def test_workflow_change_replays_flr_validation_and_mutations(self):
        plan=rg.planned_replay(self.data,[".github/workflows/pi-flr-integrity.yml"])
        self.assertEqual(plan["check_ids"],["ACTION_PINS","FLR_ALL_TESTS","FLR_META","FLR_MUTANTS","RESEARCH_STATE","RESEARCH_STATE_TESTS"])

    def test_flr_tool_changes_replay_flr_controls(self):
        plan=rg.planned_replay(self.data,["tools/pi_flr_replay_gate.py"])
        self.assertIn("FLR_META",plan["check_ids"])
        self.assertIn("FLR_MUTANTS",plan["check_ids"])

    def test_case_coverage_must_be_monotonic_under_added_paths(self):
        a=rg.planned_replay(self.data,["README.md"])
        b=rg.planned_replay(self.data,["README.md","experiments/e010/README_EN.md"])
        self.assertTrue(set(a["check_ids"])<=set(b["check_ids"]))
        self.assertIn("E010_LINEAGE",b["check_ids"])

    def test_input_permutation_and_duplication_do_not_change_checks(self):
        paths=["README.md",".github/workflows/pi-flr-integrity.yml"]
        a=rg.planned_replay(self.data,paths)
        b=rg.planned_replay(self.data,list(reversed(paths))+paths)
        self.assertEqual(a,b)

    def test_unmatched_scope_not_misreported_as_verified(self):
        plan=rg.planned_replay(self.data,["new/irrelevant.bin"])
        self.assertEqual(plan["check_ids"],[])
        result=rg.execute(plan,run=lambda *a,**k: self.fail("No check should run"))
        self.assertEqual(result["status"],"NO_KNOWN_RISK_MATCHED")
        self.assertEqual(result["executed"],[])

    def test_any_failed_replay_blocks_and_keeps_all_receipts(self):
        plan=rg.planned_replay(self.data,["README.md"])
        called=[]
        def runner(cmd,**kwargs):
            called.append(cmd)
            return SimpleNamespace(returncode=1 if "tools/check_readme_l0.py" in cmd else 0)
        outcome=rg.execute(plan,run=runner)
        self.assertEqual(outcome["status"],"BLOCKED_FAILED")
        self.assertEqual(outcome["failed_checks"],["README_L0"])
        self.assertEqual(len(called),4)
        self.assertEqual(len(outcome["executed"]),4)

    def test_only_actual_subprocess_zero_counts_pass(self):
        plan=rg.planned_replay(self.data,["README.md"])
        seen=[]
        def runner(cmd,**kwargs):
            seen.append(cmd)
            return SimpleNamespace(returncode=0)
        out=rg.execute(plan,run=runner)
        self.assertEqual(out["status"],"SCOPED_REPLAY_PASS")
        self.assertEqual(len(seen),4)
        self.assertTrue(all(not isinstance(c,str) for c in seen))

    def test_failed_receipt_contains_bounded_redacted_diagnostics(self):
        plan=rg.planned_replay(self.data,["README.md"])
        def runner(cmd,**kwargs):
            return SimpleNamespace(returncode=1,stdout=("x"*2500)+" github_pat_"+"A"*30,
                                   stderr="Authorization: Bearer "+"B"*32+" token=secretvalue")
        out=rg.execute(plan,run=runner)
        self.assertEqual(out["status"],"BLOCKED_FAILED")
        first=out["executed"][0]
        self.assertLessEqual(len(first["stdout_tail"]),2000)
        self.assertLessEqual(len(first["stderr_tail"]),2000)
        self.assertNotIn("secretvalue",first["stderr_tail"])
        self.assertNotIn("B"*32,first["stderr_tail"])
        self.assertNotIn("A"*30,first["stdout_tail"])
        self.assertIn("[REDACTED]",first["stderr_tail"])
        self.assertIn("[REDACTED_TOKEN]",first["stdout_tail"])

    def test_workflow_invokes_replay_with_observed_baseline(self):
        self.assertIn('python3 tools/pi_flr_replay_gate.py --baseline-commit "$BASE"',self.workflow)
        self.assertTrue(rg.verify_contract(self.data,self.workflow))

    def test_no_shell_interpolation_of_path_inputs(self):
        plan=rg.planned_replay(self.data,["README.md; echo PWNED"])
        self.assertEqual(plan["check_ids"],[])
        self.assertEqual(plan["matched_paths"],[])

    def test_mutating_a_rule_without_executor_fails_closed(self):
        d=copy.deepcopy(self.data)
        d["preflight"].append({
            "id":"R99","match":"README.md","cases":["FLR-0005"],
            "controls":["FLR-C02"],"checkpoints":["bad unregistered risk"]})
        with self.assertRaisesRegex(rg.ReplayError,"RULE_AND_EXECUTOR_DRIFT"):
            rg.planned_replay(d,["README.md"])

    def test_missing_git_base_never_means_no_changed_files(self):
        with self.assertRaisesRegex(rg.ReplayError,"BASELINE_COMMIT_NOT_OBSERVED"):
            rg.git_changed_paths("")
        with self.assertRaisesRegex(rg.ReplayError,"BASELINE_COMMIT_NOT_OBSERVED"):
            rg.git_changed_paths("HEAD")

    def test_missing_commit_rejected_before_diff(self):
        def reject(*args,**kwargs):
            return SimpleNamespace(returncode=1,stdout="")
        with self.assertRaisesRegex(rg.ReplayError,"BASELINE_COMMIT_NOT_ACCESSIBLE"):
            rg.git_changed_paths("a"*40,run=reject)

    def test_git_diff_failure_never_returns_empty_scope(self):
        def runner(cmd,**kwargs):
            return SimpleNamespace(returncode=0 if "rev-parse" in cmd else 1,stdout="")
        with self.assertRaisesRegex(rg.ReplayError,"CHANGED_PATHS_NOT_OBSERVED"):
            rg.git_changed_paths("a"*40,run=runner)

    def test_deleting_execution_hook_is_detectable(self):
        b=self.workflow.replace('python3 tools/pi_flr_replay_gate.py --baseline-commit "$BASE"',
                                'python3 -c "print(1)"')
        self.assertNotEqual(b,self.workflow)
        with self.assertRaisesRegex(rg.ReplayError,"CI_REPLAY_INVOCATION_MISSING"):
            rg.verify_contract(self.data,b)

    def test_missing_receipt_artifact_fails(self):
        b=self.workflow.replace("if-no-files-found: error","if-no-files-found: warn")
        self.assertNotEqual(b,self.workflow)
        with self.assertRaisesRegex(rg.ReplayError,"REPLAY_RECEIPT_NOT_PERSISTED"):
            rg.verify_contract(self.data,b)

    def test_no_field_effectiveness_claim_from_replay(self):
        out=rg.execute(rg.planned_replay(self.data,["README.md"]),
            run=lambda *a,**k:SimpleNamespace(returncode=0))
        self.assertIn("NOT_FIELD_EFFECTIVENESS",out["scope"])


    def test_receipt_records_future_recurrence_as_not_established(self):
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)/"receipt.json"
            result={"status":"SCOPED_REPLAY_PASS","executed":[],"failed_checks":[],
                    "scope":"ACTUAL_ALLOWLISTED_SUBPROCESS_RESULTS_NOT_FIELD_EFFECTIVENESS"}
            with patch.object(sys,"argv",["pi_flr_replay_gate.py","--path","README.md","--output",str(output)]):
                with patch.object(rg,"execute",return_value=result):
                    with patch.object(rg.subprocess,"run",return_value=SimpleNamespace(returncode=0,stdout="a"*40+"\\n")):
                        rg.main()
            receipt=json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(receipt["future_recurrence_proof"],"NOT_ESTABLISHED")

    def test_current_reader_guard_code_has_precise_executable_replay(self):
        for path, expected in (
            ("tools/audit_pi_access.py", "PI_ACCESS"),
            ("tools/check_readme_l0.py", "README_L0"),
            (".github/workflows/public-repository-audit.yml", "FLR_ALL_TESTS"),
        ):
            plan=rg.planned_replay(self.data,[path])
            self.assertIn(expected,plan["check_ids"])
            self.assertEqual(plan["unmapped_material_paths"],[])
        for path, expected in (
            (".github/workflows/pi-flr-integrity.yml", "RESEARCH_STATE"),
            (".github/workflows/public-repository-audit.yml", "ACTION_PINS"),
            (".github/workflows/contributor-continuity-audit.yml", "ACTION_PINS"),
            (".github/workflows/e007-public-repro.yml", "ACTION_PINS"),
            (".github/workflows/pi-flr-watch.yml", "ACTION_PINS"),
            ("tools/check_workflow_action_pins.py", "ACTION_PINS"),
            ("tests/test_workflow_action_pins.py", "ACTION_PINS"),
            ("tools/pi_flr_audit.py", "FLR_META"),
            ("tests/test_pi_flr_audit.py", "FLR_META"),
            ("FINAL_PURPOSE_EXECUTION_STATE.json", "RESEARCH_STATE"),
            ("research/RESEARCH_ROADMAP_v0_1_EN_KO.md", "RESEARCH_STATE"),
            ("research/PRIOR_ART_FIRST_RESEARCH_POLICY.md", "RESEARCH_STATE"),
            ("tools/check_research_state_consistency.py", "RESEARCH_STATE"),
            ("tests/test_research_state_consistency.py", "RESEARCH_STATE"),
        ):
            plan=rg.planned_replay(self.data,[path])
            self.assertIn(expected,plan["check_ids"])
            self.assertEqual(plan["unmapped_material_paths"],[])
        # No directory-wide exemption: an unknown Python edit remains blocked.
        gap=rg.planned_replay(self.data,["tools/unclassified_analysis.py"])
        self.assertEqual(gap["unmapped_material_paths"],["tools/unclassified_analysis.py"])


    def test_all_workflow_files_with_external_actions_replay_pin_audit(self):
        paths = (
            ".github/workflows/capability-lab-regression.yml",
            ".github/workflows/ccph-epistemic-observability.yml",
            ".github/workflows/claim-impact-guard.yml",
            ".github/workflows/coalition-externality-probe.yml",
            ".github/workflows/context-routing-coverage-audit.yml",
            ".github/workflows/context-source-readback-audit.yml",
            ".github/workflows/e008-prereg-audit.yml",
            ".github/workflows/e009-prereg-audit.yml",
            ".github/workflows/e010-analytic-audit.yml",
            ".github/workflows/five-axes-terminology-regression.yml",
            ".github/workflows/handoff-protocol-audit.yml",
            ".github/workflows/ishpp-blind-boundary.yml",
            ".github/workflows/knowledge-graph-audit.yml",
            ".github/workflows/language-separation.yml",
            ".github/workflows/library-context-continuity-audit.yml",
            ".github/workflows/mer-ei-soft-hard-bounds.yml",
            ".github/workflows/pacd-mia-dra.yml",
            ".github/workflows/pacd-mia-integrity.yml",
            ".github/workflows/pacd-prs-gate.yml",
            ".github/workflows/pi-48h-evidence-boundary.yml",
            ".github/workflows/pi-access-integrity.yml",
            ".github/workflows/pi-motive-bound.yml",
            ".github/workflows/pi-ramp-receipt.yml",
            ".github/workflows/pi-rise-integrity.yml",
            ".github/workflows/picb-v1.yml",
            ".github/workflows/public-sponsorship-integrity.yml",
            ".github/workflows/readme-language-order.yml",
            ".github/workflows/research-version-drift.yml",
            ".github/workflows/rvd-cycle04-logic.yml",
            ".github/workflows/rvd-cycle05-method-regression.yml",
            ".github/workflows/rvd-cycle06-evidence-gate.yml",
            ".github/workflows/rvd-cycle07-effective-refusal.yml",
            ".github/workflows/selective-truth-gate.yml",
            ".github/workflows/semantic-fidelity-probe.yml",
        )
        for path in paths:
            with self.subTest(path=path):
                plan = rg.planned_replay(self.data, [path])
                self.assertIn("ACTION_PINS", plan["check_ids"])
                self.assertEqual(plan["unmapped_material_paths"], [])

    def test_prior_art_policy_migration_replays_all_affected_registries(self):
        cases = (
            ("PRIOR_ART_FIRST_RESEARCH_POLICY_EN_KO.md", "LANGUAGE_REGISTER"),
            ("research/PRIOR_ART_FIRST_RESEARCH_POLICY.md", "RESEARCH_STATE"),
            ("AUTONOMOUS_RESEARCH_LOOP.md", "NAV_LINKS"),
            ("PRIOR_ART_SATURATION_MAP_KO.md", "NAV_LINKS"),
            ("knowledge/README.md", "LANGUAGE_REGISTER"),
            ("navigation/FIVE_MINUTES_EN.md", "NAV_LINKS"),
            ("navigation/FIVE_MINUTES_KO.md", "NAV_LINKS"),
            ("navigation/RESEARCH_PROGRAM_EN.md", "LANGUAGE"),
            ("navigation/RESEARCH_PROGRAM_KO.md", "LANGUAGE"),
            ("navigation/START_HERE_EN.md", "NAV_LINKS"),
            ("navigation/START_HERE_KO.md", "NAV_LINKS"),
            ("research/PI_ROADMAP_OPERATIONAL_GATES_V0_2_3_EN_KO.md", "ROADMAP"),
            ("AUTONOMOUS_RESEARCH_STATE.json", "ROADMAP"),
            ("knowledge/language-edition-register.json", "LANGUAGE_REGISTER"),
            ("research/RESEARCH_VERSION_REGISTRY.json", "VERSION_REGISTRY"),
            ("reports/PUBLIC_LINKEDIN_INTRODUCTION_2026-10-13_EN_KO.md", "LANGUAGE_REGISTER"),
            ("reports/PUBLIC_LINKEDIN_INTRODUCTION_2026-10-13_EN_KO.md", "SPONSORSHIP"),
            ("tools/check_public_sponsorship.py", "SPONSORSHIP"),
            ("PUBLIC_LINKEDIN_INTRODUCTION_2026-10-13_EN_KO.md", "NAV_LINKS"),
            ("START_HERE_KO.md", "NAV_LINKS"),
            ("tools/check_roadmap_bilingual_gate.py", "ROADMAP"),
        )
        for path, expected in cases:
            with self.subTest(path=path):
                plan=rg.planned_replay(self.data,[path])
                self.assertIn(expected,plan["check_ids"])
                self.assertEqual(plan["unmapped_material_paths"],[])

    def test_unmapped_python_change_blocks_scoped_success(self):
        plan=rg.planned_replay(self.data,["tools/unclassified_analysis.py"])
        self.assertEqual(plan["unmapped_material_paths"],["tools/unclassified_analysis.py"])
        result=rg.execute(plan,run=lambda *a,**k:self.fail("No allowed command"))
        self.assertEqual(result["status"],"BLOCKED_UNMAPPED_MATERIAL")

    def test_unmapped_json_cannot_be_cleared_by_other_green_check(self):
        plan=rg.planned_replay(self.data,["README.md","experiments/e009/NEW_RESULT.json"])
        result=rg.execute(plan,run=lambda *a,**k:SimpleNamespace(returncode=0))
        self.assertEqual(result["status"],"BLOCKED_UNMAPPED_MATERIAL")
        self.assertEqual(len(result["executed"]),4)
        self.assertEqual(plan["unmapped_material_paths"],["experiments/e009/NEW_RESULT.json"])

    def test_unmapped_markdown_cannot_disappear_into_no_risk(self):
        plan=rg.planned_replay(self.data,["funding/NEW_RESEARCH_CLAIM.md"])
        self.assertEqual(rg.execute(plan,run=lambda *a,**k:self.fail("no run"))["status"],
                         "BLOCKED_UNMAPPED_MATERIAL")

    def test_autonomous_research_state_change_replays_continuity_checks(self):
        p=rg.planned_replay(self.data,["AUTONOMOUS_RESEARCH_STATE.json"])
        self.assertIn("RESEARCH_STATE",p["check_ids"])
        self.assertIn("RESEARCH_STATE_TESTS",p["check_ids"])
        self.assertEqual(p["unmapped_material_paths"],[])

    def test_language_edition_register_change_replays_inventory_and_manifest(self):
        p=rg.planned_replay(self.data,["knowledge/language-edition-register.json"])
        self.assertIn("LANGUAGE",p["check_ids"])
        self.assertIn("LANGUAGE_REGISTER",p["check_ids"])
        self.assertIn("RISE_MANIFEST",p["check_ids"])
        self.assertEqual(p["unmapped_material_paths"],[])

    def test_flr_registry_json_change_has_full_flr_test_selection(self):
        p=rg.planned_replay(self.data,["knowledge/PI_FLR_CASES_V0_1_0.json"])
        self.assertEqual(p["check_ids"],["FLR_ALL_TESTS","FLR_META"])
        self.assertFalse(p["unmapped_material_paths"])

    def test_flr_test_file_change_is_mapped(self):
        p=rg.planned_replay(self.data,["tests/test_pi_flr_replay_gate.py"])
        self.assertEqual(p["check_ids"],["FLR_ALL_TESTS","FLR_META"])

    def test_delete_and_rename_both_ends_observed(self):
        transcript="D\0README.md\0R100\0research/old.md\0research/new.md\0"
        seen=[]
        def fake(args,**kwargs):
            seen.append(args)
            return SimpleNamespace(returncode=0,
                  stdout=transcript if "--name-status" in args else "hash")
        result=rg.git_changed_paths("a"*40,run=fake)
        self.assertEqual(result,sorted(["README.md","research/old.md","research/new.md"]))
        self.assertIn("--name-status",seen[1])
        self.assertIn("-z",seen[1])
        self.assertNotIn("--diff-filter=ACMR",seen[1])

    def test_git_rename_missing_second_path_fails_closed(self):
        def fake(args,**kwargs):
            return SimpleNamespace(returncode=0,stdout="R100\0old.py\0" if
                                   "--name-status" in args else "hash")
        with self.assertRaisesRegex(rg.ReplayError,"DIFF_RECORD_TRUNCATED"):
            rg.git_changed_paths("a"*40,run=fake)

    def test_no_git_diff_claim_without_nul_terminator(self):
        def fake(args,**kwargs):
            return SimpleNamespace(returncode=0,stdout="M\0tools/script.py" if
                                   "--name-status" in args else "hash")
        with self.assertRaisesRegex(rg.ReplayError,"DIFF_FORMAT_INVALID"):
            rg.git_changed_paths("a"*40,run=fake)

    def test_material_changes_monotone_risk_under_union(self):
        a=rg.planned_replay(self.data,["README.md"])
        b=rg.planned_replay(self.data,["README.md","new/unmapped_data.json"])
        self.assertTrue(set(a["check_ids"])<=set(b["check_ids"]))
        self.assertEqual(rg.execute(b,run=lambda *a,**k:SimpleNamespace(returncode=0))["status"],
                         "BLOCKED_UNMAPPED_MATERIAL")



if __name__=="__main__":
    unittest.main()
