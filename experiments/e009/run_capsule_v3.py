#!/usr/bin/env python3
"""E009 strict reproduction capsule v3. Standard-library only.

This is an auxiliary auditor. It does not edit benchmark.py, RESULT.json,
EXECUTION_RECEIPT.json, the preregistration, or prior audit artifacts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTROL_PATHS = (
    ".github/workflows/e009-strict-audit-v3.yml",
    "knowledge/language-edition-register.json",
    "operations/PI_RISE_V0_2_0_VERSION_MANIFEST.json",
    "tests/test_pi_flr_replay_gate.py",
    "tools/pi_flr_replay_gate.py",
)
REQUIRED = (
    "benchmark.py",
    "verify_result.py",
    "RESULT.json",
    "EXECUTION_RECEIPT.json",
    "EXECUTABLE_PROTOCOL_v1_1.md",
    "paired_observation_audit.py",
    "run_capsule_v3.py",
    "test_capsule_v3.py",
    "STRICT_AUDIT_V3.md",
)
POLICIES = ("MAK_PLUS_POINTWISE", "TWO_RULE_SIMPLE", "SECURITY_BOUNDED", "MINIMAL_4VAR", "PROJECT_V3")
PROFILE_NAMES = ("safety_heavy", "balanced", "adaptability_heavy")
CRITERIA = (
    "criterion_regret_5pct_better_than_best_simple",
    "criterion_recovery_no_more_than_2pct_worse_than_best_C_or_M4",
    "criterion_severe_harm_no_more_than_2pp_worse_than_best_C_or_M4",
    "criterion_no_weight_profile_regret_over_10pct_worse_than_best_simple",
)
RESIDUAL = "project_v3_residual_survives"
REPORT = "EXTERNAL_REPRO_REPORT_V3.json"
REPORT_HASH = "EXTERNAL_REPRO_REPORT_V3.sha256"
EXPECTED_STATUS = "SYNTHETIC_PROJECT_RERUN_NOT_INDEPENDENT_VALIDATION"


class AuditError(Exception):
    pass


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def canonical_json_hash(value) -> str:
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    return hashlib.sha256(raw).hexdigest()


def load_json(path: Path):
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise AuditError(f"JSON_READ_FAILED:{path.name}:{type(exc).__name__}:{exc}") from exc


def atomic_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            json.dump(value, f, indent=2, ensure_ascii=False, allow_nan=False)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def atomic_text(path: Path, value: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="ascii", newline="\n") as f:
            f.write(value)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def git_head(root: Path) -> str:
    p = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True,
        timeout=15, check=False,
    )
    if p.returncode:
        raise AuditError("GIT_HEAD_UNAVAILABLE:" + p.stderr.strip()[-500:])
    return p.stdout.strip()


def init_manifest(root: Path, commit: str, out: Path) -> None:
    actual = git_head(root)
    if not commit or commit != actual:
        raise AuditError(f"COMMIT_NOT_HEAD:provided={commit!r}:actual={actual!r}")
    files = {}
    for name in REQUIRED:
        p = root / name
        if not p.is_file():
            raise AuditError(f"REQUIRED_FILE_MISSING:{name}")
        files[name] = {"sha256": sha256(p), "size_bytes": p.stat().st_size}
    repo_root = root.parents[1]
    manifest = {
        "manifest_version": "3.0",
        "experiment": "E009",
        "source_commit": actual,
        "hash_algorithm": "sha256",
        "files": files,
        "reference_artifacts": {
            name: {"sha256": sha256(root / name), "size_bytes": (root / name).stat().st_size}
            for name in ("RESULT.json", "EXECUTION_RECEIPT.json")
        },
        "control_files": {
            name: {"sha256": sha256(repo_root / name), "size_bytes": (repo_root / name).stat().st_size}
            for name in CONTROL_PATHS
        },
        "scientific_boundary": "synthetic project rerun only; not independent validation",
    }
    atomic_json(out, manifest)


def gate_1(root: Path, manifest_path: Path, expected_commit: str,
           expected_manifest_sha256: str | None) -> dict:
    if not expected_commit:
        return {"status": "INDETERMINATE", "reason": "EXPECTED_COMMIT_REQUIRED"}
    try:
        actual_head = git_head(root)
        if actual_head != expected_commit:
            return {"status": "FAIL", "reason": "GIT_HEAD_MISMATCH",
                    "expected": expected_commit, "actual": actual_head}
        if not manifest_path.is_file():
            return {"status": "FAIL", "reason": "MANIFEST_MISSING"}
        manifest_hash = sha256(manifest_path)
        if expected_manifest_sha256:
            if (len(expected_manifest_sha256) != 64 or
                    any(c not in "0123456789abcdef" for c in expected_manifest_sha256)):
                return {"status": "FAIL", "reason": "EXPECTED_MANIFEST_HASH_FORMAT_INVALID"}
            if manifest_hash != expected_manifest_sha256:
                return {"status": "FAIL", "reason": "MANIFEST_HASH_MISMATCH",
                        "expected": expected_manifest_sha256, "actual": manifest_hash}
        manifest = load_json(manifest_path)
        if manifest.get("source_commit") != expected_commit:
            return {"status": "FAIL", "reason": "MANIFEST_COMMIT_MISMATCH"}
        registered = manifest.get("files")
        if not isinstance(registered, dict) or set(registered) != set(REQUIRED):
            return {"status": "FAIL", "reason": "MANIFEST_FILE_SET_MISMATCH"}
        diff = subprocess.run(["git", "diff", "--quiet", "HEAD", "--", *REQUIRED],
                              cwd=root, timeout=15, check=False)
        if diff.returncode == 1:
            return {"status": "FAIL", "reason": "WORKTREE_SOURCE_DIFFERS_FROM_COMMIT"}
        if diff.returncode != 0:
            return {"status": "FAIL", "reason": "GIT_DIFF_CHECK_FAILED", "returncode": diff.returncode}
        for name in REQUIRED:
            p = root / name
            if not p.is_file():
                return {"status": "FAIL", "reason": "SOURCE_FILE_MISSING", "file": name}
            meta = registered[name]
            if (not isinstance(meta, dict) or meta.get("sha256") != sha256(p)
                    or meta.get("size_bytes") != p.stat().st_size):
                return {"status": "FAIL", "reason": "SOURCE_FILE_HASH_MISMATCH", "file": name}
        repo_root = root.parents[1]
        control = manifest.get("control_files")
        if not isinstance(control, dict) or set(control) != set(CONTROL_PATHS):
            return {"status": "FAIL", "reason": "CONTROL_FILE_SET_MISMATCH"}
        for name, meta in control.items():
            p = repo_root / name
            if (not p.is_file() or not isinstance(meta, dict)
                    or meta.get("sha256") != sha256(p)
                    or meta.get("size_bytes") != p.stat().st_size):
                return {"status": "FAIL", "reason": "CONTROL_FILE_HASH_MISMATCH", "file": name}
        control_diff = subprocess.run(
            ["git", "diff", "--quiet", "HEAD", "--", *CONTROL_PATHS],
            cwd=repo_root, timeout=15, check=False,
        )
        if control_diff.returncode != 0:
            return {"status": "FAIL", "reason": "CONTROL_FILE_WORKTREE_DIFF",
                    "returncode": control_diff.returncode}
        refs = manifest.get("reference_artifacts")
        if not isinstance(refs, dict) or set(refs) != {"RESULT.json", "EXECUTION_RECEIPT.json"}:
            return {"status": "FAIL", "reason": "REFERENCE_SET_MISMATCH"}
        for name, meta in refs.items():
            p = root / name
            if (not p.is_file() or not isinstance(meta, dict)
                    or meta.get("sha256") != sha256(p)
                    or meta.get("size_bytes") != p.stat().st_size):
                return {"status": "FAIL", "reason": "REFERENCE_HASH_MISMATCH", "file": name}
        return {"status": "PASS", "git_head": actual_head, "manifest_sha256": manifest_hash,
                "manifest_sha256_anchor": "EXTERNAL_SHA256" if expected_manifest_sha256 else "GIT_COMMIT_TREE",
                "verified_files": len(REQUIRED), "verified_reference_artifacts": 2,
                "verified_control_files": len(CONTROL_PATHS)}
    except (AuditError, OSError, subprocess.TimeoutExpired, AttributeError, TypeError) as exc:
        return {"status": "FAIL", "reason": f"G1_EXCEPTION:{type(exc).__name__}:{exc}"}


def gate_2(root: Path, timeout_seconds: int) -> dict:
    started = time.perf_counter()
    tmp = Path(tempfile.mkdtemp(prefix="e009_capsule_v3_"))
    sandbox = tmp / "e009"
    sandbox.mkdir()
    out = sandbox / "REEXECUTED_RESULT.json"
    try:
        for name in REQUIRED:
            shutil.copy2(root / name, sandbox / name)
        proc = subprocess.run(
            [sys.executable, "benchmark.py", "--execute", "--out", str(out)],
            cwd=sandbox, capture_output=True, text=True, timeout=timeout_seconds, check=False,
        )
        elapsed = round(time.perf_counter() - started, 6)
        if proc.returncode != 0:
            shutil.rmtree(tmp, ignore_errors=True)
            return {"status": "FAIL", "reason": "BENCHMARK_NONZERO_EXIT",
                    "returncode": proc.returncode, "elapsed_seconds": elapsed,
                    "stdout_tail": proc.stdout[-2000:], "stderr_tail": proc.stderr[-2000:]}
        if not out.is_file():
            shutil.rmtree(tmp, ignore_errors=True)
            return {"status": "FAIL", "reason": "BENCHMARK_OUTPUT_MISSING",
                    "elapsed_seconds": elapsed}
        # The committed receipt is intentionally retained: verify_result.py requires it.
        return {"status": "PASS", "sandbox_dir": str(sandbox), "sandbox_parent": str(tmp),
                "generated_result": str(out), "generated_sha256": sha256(out),
                "elapsed_seconds": elapsed, "stdout_tail": proc.stdout[-1000:],
                "stderr_tail": proc.stderr[-1000:]}
    except subprocess.TimeoutExpired:
        shutil.rmtree(tmp, ignore_errors=True)
        return {"status": "FAIL", "reason": "BENCHMARK_TIMEOUT",
                "timeout_seconds": timeout_seconds,
                "elapsed_seconds": round(time.perf_counter() - started, 6)}
    except OSError as exc:
        shutil.rmtree(tmp, ignore_errors=True)
        return {"status": "FAIL", "reason": f"EXECUTION_OS_ERROR:{exc}"}


def compare_result_payloads(generated_bytes: bytes, reference_bytes: bytes,
                            receipt: dict) -> dict:
    try:
        generated = json.loads(generated_bytes)
        reference = json.loads(reference_bytes)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise AuditError(f"RESULT_JSON_INVALID:{exc}") from exc
    actual_raw_hash = hashlib.sha256(generated_bytes).hexdigest()
    actual_semantic_hash = canonical_json_hash(generated)
    return {
        "byte_exact": generated_bytes == reference_bytes,
        "semantic_exact": generated == reference,
        "generated_sha256": actual_raw_hash,
        "receipt_raw_hash_match": actual_raw_hash == receipt.get("generated_result_sha256"),
        "generated_semantic_sha256": actual_semantic_hash,
        "receipt_semantic_hash_match": actual_semantic_hash == receipt.get("semantic_result_sha256"),
    }


def gate_3(sandbox: Path, root: Path, generated_path: Path) -> dict:
    ref = root / "RESULT.json"
    receipt_path = sandbox / "EXECUTION_RECEIPT.json"
    if not generated_path.is_file() or not ref.is_file():
        return {"status": "FAIL", "reason": "RESULT_FILE_MISSING"}
    try:
        generated_bytes = generated_path.read_bytes()
        reference_bytes = ref.read_bytes()
        receipt = load_json(receipt_path)
        _strict_receipt_schema(receipt)
        comparison = compare_result_payloads(generated_bytes, reference_bytes, receipt)
    except (AuditError, OSError, TypeError, AttributeError) as exc:
        return {"status": "FAIL", "reason": str(exc)}
    try:
        proc = subprocess.run(
            [sys.executable, "verify_result.py"], cwd=sandbox,
            capture_output=True, text=True, timeout=120, check=False,
        )
    except subprocess.TimeoutExpired:
        return {"status": "FAIL", "reason": "CANONICAL_VERIFIER_TIMEOUT"}
    except OSError as exc:
        return {"status": "FAIL", "reason": f"CANONICAL_VERIFIER_OS_ERROR:{exc}"}
    verifier_ok = proc.returncode == 0
    required_ok = (
        comparison["semantic_exact"]
        and comparison["receipt_raw_hash_match"]
        and comparison["receipt_semantic_hash_match"]
        and verifier_ok
    )
    if not required_ok:
        return {"status": "FAIL", "reason": "RESULT_OR_RECEIPT_OR_VERIFIER_MISMATCH",
                **comparison, "verifier_returncode": proc.returncode,
                "stdout_tail": proc.stdout[-1500:], "stderr_tail": proc.stderr[-1500:]}
    return {"status": "PASS", **comparison, "verifier_returncode": 0,
            "reference_sha256": sha256(ref),
            "byte_exact_is_diagnostic_only": True}

def _finite_number(obj, key, where):
    value = obj.get(key) if isinstance(obj, dict) else None
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise AuditError(f"NONFINITE_OR_MISSING_NUMBER:{where}.{key}")
    return float(value)


def _policy_metrics(container, policy, where):
    if not isinstance(container, dict) or policy not in container:
        raise AuditError(f"POLICY_MISSING:{where}.{policy}")
    return container[policy]


def recompute_survival(data: dict) -> dict:
    if not isinstance(data, dict):
        raise AuditError("RESULT_ROOT_NOT_OBJECT")
    if data.get("schema_version") != "1.0":
        raise AuditError("RESULT_SCHEMA_VERSION_MISMATCH")
    if data.get("status") != EXPECTED_STATUS:
        raise AuditError("EVIDENCE_BOUNDARY_STATUS_MISMATCH")
    if data.get("case_count") != 32:
        raise AuditError("CASE_COUNT_MISMATCH")
    declared_policies = data.get("policies")
    if not isinstance(declared_policies, list) or len(declared_policies) != len(POLICIES) or set(declared_policies) != set(POLICIES):
        raise AuditError("POLICY_SET_MISMATCH")
    if data.get("stress_primary_definition") != "variant=stress, sigma in {0.08,0.15}, all preregistered weight profiles":
        raise AuditError("PRIMARY_STRESS_DEFINITION_MISMATCH")
    stress = data.get("stress_primary")
    profiles = data.get("stress_by_weight_profile")
    if not isinstance(stress, dict) or not isinstance(profiles, dict) or set(profiles) != set(PROFILE_NAMES):
        raise AuditError("PRIMARY_AGGREGATE_OR_PROFILE_SET_MISMATCH")
    for p in POLICIES:
        row = _policy_metrics(stress, p, "stress_primary")
        if row.get("n") != 9600:
            raise AuditError(f"PRIMARY_DENOMINATOR_MISMATCH:{p}")
        _finite_number(row, "mean_regret", f"stress_primary.{p}")
        _finite_number(row, "mean_recovery", f"stress_primary.{p}")
        _finite_number(row, "severe_harm_rate", f"stress_primary.{p}")
    simpler = ("TWO_RULE_SIMPLE", "SECURITY_BOUNDED", "MINIMAL_4VAR")
    best = min(_finite_number(stress[p], "mean_regret", f"stress_primary.{p}") for p in simpler)
    v3 = stress["PROJECT_V3"]
    v3_regret = _finite_number(v3, "mean_regret", "stress_primary.PROJECT_V3")
    improvement = (best - v3_regret) / best if best > 0 else 0.0
    recovery_floor = min(_finite_number(stress[p], "mean_recovery", f"stress_primary.{p}")
                         for p in ("SECURITY_BOUNDED", "MINIMAL_4VAR"))
    severe_floor = min(_finite_number(stress[p], "severe_harm_rate", f"stress_primary.{p}")
                       for p in ("SECURITY_BOUNDED", "MINIMAL_4VAR"))
    profile_failures = []
    for profile in PROFILE_NAMES:
        ag = profiles[profile]
        for p in POLICIES:
            row = _policy_metrics(ag, p, f"stress_by_weight_profile.{profile}")
            if row.get("n") != 3200:
                raise AuditError(f"PROFILE_DENOMINATOR_MISMATCH:{profile}:{p}")
            _finite_number(row, "mean_regret", f"{profile}.{p}")
        best_profile = min(_finite_number(ag[p], "mean_regret", profile) for p in simpler)
        v3_profile = _finite_number(ag["PROJECT_V3"], "mean_regret", profile)
        if best_profile > 0 and v3_profile > 1.10 * best_profile:
            profile_failures.append(profile)
    computed = {
        "criterion_regret_5pct_better_than_best_simple": improvement >= 0.05,
        "criterion_recovery_no_more_than_2pct_worse_than_best_C_or_M4":
            _finite_number(v3, "mean_recovery", "PROJECT_V3") <= 1.02 * recovery_floor,
        "criterion_severe_harm_no_more_than_2pp_worse_than_best_C_or_M4":
            _finite_number(v3, "severe_harm_rate", "PROJECT_V3") <= severe_floor + 0.02,
        "criterion_no_weight_profile_regret_over_10pct_worse_than_best_simple":
            len(profile_failures) == 0,
    }
    recorded = data.get("survival_criteria")
    if not isinstance(recorded, dict) or set(recorded) != set(CRITERIA) | {RESIDUAL}:
        raise AuditError("SURVIVAL_CRITERIA_KEY_SET_MISMATCH")
    for key, expected in computed.items():
        if type(recorded.get(key)) is not bool or recorded[key] is not expected:
            raise AuditError(f"PREREGISTERED_CRITERION_RECOMPUTATION_MISMATCH:{key}")
    residual = all(computed.values())
    if type(recorded.get(RESIDUAL)) is not bool or recorded[RESIDUAL] is not residual:
        raise AuditError("RESIDUAL_FLAG_RECOMPUTATION_MISMATCH")
    if data.get("profile_failures") != profile_failures:
        raise AuditError("PROFILE_FAILURE_LIST_MISMATCH")
    recorded_improvement = _finite_number(data, "project_v3_vs_best_simple_regret_improvement", "root")
    if not math.isclose(recorded_improvement, improvement, rel_tol=0, abs_tol=1e-12):
        raise AuditError("BEST_SIMPLE_IMPROVEMENT_RECOMPUTATION_MISMATCH")
    return {"status": "PASS", "criteria_count": 4, "residual_separate": True,
            "computed_criteria": computed, "computed_residual": residual,
            "best_simple_mean_regret": best, "project_v3_mean_regret": v3_regret,
            "recomputed_improvement": improvement, "profile_failures": profile_failures,
            "decision_unit_note": "9600 metric rows include 3 weight evaluations per 3200 unique decisions; not 9600 independent decisions"}


def gate_4(generated_path: Path) -> dict:
    try:
        return recompute_survival(load_json(generated_path))
    except (AuditError, TypeError, AttributeError, KeyError) as exc:
        return {"status": "FAIL", "reason": str(exc)}


def _write_mutated(path: Path, value) -> None:
    atomic_json(path, value)


def _strict_receipt_schema(receipt: dict) -> None:
    required = {
        "schema_version", "experiment", "execution_type", "executable_spec_commit",
        "benchmark_git_blob_sha", "benchmark_sha256", "generated_result_sha256",
        "semantic_result_sha256", "result_status", "policy_or_threshold_changes_after_spec_merge",
        "independent_validation", "generation_promotion", "scientific_evidence_boundary",
    }
    if not isinstance(receipt, dict):
        raise AuditError("RECEIPT_NOT_OBJECT")
    missing = required - set(receipt)
    if missing:
        raise AuditError("SCHEMA_MISSING_REQUIRED_KEYS:" + ",".join(sorted(missing)))
    if receipt.get("schema_version") != "1.0" or receipt.get("experiment") != "E009":
        raise AuditError("SCHEMA_INVALID_VERSION_OR_EXPERIMENT")
    string_fields = (
        "execution_type", "executable_spec_commit", "benchmark_git_blob_sha",
        "benchmark_sha256", "generated_result_sha256", "semantic_result_sha256",
        "result_status", "scientific_evidence_boundary",
    )
    for key in string_fields:
        if not isinstance(receipt.get(key), str) or not receipt[key].strip():
            raise AuditError(f"SCHEMA_INVALID_STRING:{key}")
    for key in ("benchmark_sha256", "generated_result_sha256", "semantic_result_sha256"):
        value = receipt[key]
        if len(value) != 64 or any(c not in "0123456789abcdef" for c in value):
            raise AuditError(f"SCHEMA_INVALID_SHA256:{key}")
    for key in ("policy_or_threshold_changes_after_spec_merge", "independent_validation", "generation_promotion"):
        if type(receipt.get(key)) is not bool:
            raise AuditError(f"SCHEMA_INVALID_BOOLEAN:{key}")
    if receipt.get("execution_type") != "PROJECT_RERUN_SYNTHETIC_NOT_INDEPENDENT":
        raise AuditError("EVIDENCE_BOUNDARY_EXECUTION_TYPE_DRIFT")
    if receipt.get("result_status") != "PROJECT_V3_RESIDUAL_SURVIVES_FALSE":
        raise AuditError("EVIDENCE_BOUNDARY_RESULT_STATUS_DRIFT")
    if receipt.get("scientific_evidence_boundary") != "synthetic project rerun only":
        raise AuditError("EVIDENCE_BOUNDARY_TEXT_DRIFT")
    if receipt.get("policy_or_threshold_changes_after_spec_merge") is not False:
        raise AuditError("POST_SPEC_TUNING_REPORTED")
    if receipt.get("independent_validation") is not False:
        raise AuditError("EVIDENCE_BOUNDARY_DRIFT")
    if receipt.get("generation_promotion") is not False:
        raise AuditError("GENERATION_PROMOTION_DRIFT")


def gate_5(sandbox: Path, generated_path: Path) -> dict:
    result_path = sandbox / "RESULT.json"
    receipt_path = sandbox / "EXECUTION_RECEIPT.json"
    try:
        original_result = result_path.read_bytes()
        original_receipt = receipt_path.read_bytes()
    except OSError as exc:
        return {"status": "FAIL", "reason": f"MUTATION_BASELINE_READ_FAILED:{exc}"}

    tests = {}
    test_error = None
    restoration_error = None
    try:
        # M1: alter exactly one scalar: PROJECT_V3 primary regret.
        m1 = json.loads(original_result)
        old = m1["stress_primary"]["PROJECT_V3"]["mean_regret"]
        m1["stress_primary"]["PROJECT_V3"]["mean_regret"] = old + 1e-6
        _write_mutated(result_path, m1)
        p = subprocess.run([sys.executable, "verify_result.py"], cwd=sandbox,
                           capture_output=True, text=True, timeout=120, check=False)
        exact_m1 = "re-executed E009 result does not match committed RESULT.json" in (p.stdout + p.stderr)
        tests["M1_targeted_regret_mutation"] = {
            "status": "PASS" if p.returncode != 0 and exact_m1 else "FAIL",
            "mutated_fields": 1, "returncode": p.returncode,
            "expected_diagnostic_seen": exact_m1,
        }

        # M2: persist the receipt mutation and use the same validator called by G3.
        receipt = json.loads(original_receipt)
        del receipt["benchmark_sha256"]
        _write_mutated(receipt_path, receipt)
        try:
            _strict_receipt_schema(load_json(receipt_path))
            rejected = False
            diagnostic = "NO_REJECTION"
        except AuditError as exc:
            rejected = True
            diagnostic = str(exc)
        tests["M2_required_receipt_key_removal"] = {
            "status": "PASS" if rejected and diagnostic == "SCHEMA_MISSING_REQUIRED_KEYS:benchmark_sha256" else "FAIL",
            "dropped_key": "benchmark_sha256", "diagnostic": diagnostic,
        }

        # M3: flip one preregistered criterion and require G4 to reject it.
        try:
            mutated = json.loads(generated_path.read_text(encoding="utf-8"))
            mutated["survival_criteria"][CRITERIA[0]] = not mutated["survival_criteria"][CRITERIA[0]]
            recompute_survival(mutated)
            rejected_g4 = False
            diagnostic_g4 = "NO_REJECTION"
        except (AuditError, KeyError, TypeError, AttributeError) as exc:
            rejected_g4 = True
            diagnostic_g4 = str(exc)
        tests["M3_criterion_flip"] = {
            "status": "PASS" if rejected_g4 else "FAIL", "diagnostic": diagnostic_g4,
        }
    except (OSError, KeyError, TypeError, AttributeError, json.JSONDecodeError,
            subprocess.TimeoutExpired) as exc:
        test_error = f"{type(exc).__name__}:{exc}"
    finally:
        try:
            result_path.write_bytes(original_result)
            receipt_path.write_bytes(original_receipt)
        except OSError as exc:
            restoration_error = f"{type(exc).__name__}:{exc}"

    if restoration_error:
        return {"status": "FAIL", "reason": "MUTATION_RESTORATION_FAILED:" + restoration_error,
                "tests": tests}
    restored = (sha256(result_path) == hashlib.sha256(original_result).hexdigest()
                and sha256(receipt_path) == hashlib.sha256(original_receipt).hexdigest())
    tests["restoration"] = {"status": "PASS" if restored else "FAIL"}
    if test_error:
        return {"status": "FAIL", "reason": "MUTATION_TEST_ERROR:" + test_error,
                "tests": tests, "original_artifacts_restored": restored}
    passed = all(v["status"] == "PASS" for v in tests.values())
    return {"status": "PASS" if passed else "FAIL", "tests": tests,
            "original_result_sha256_restored": restored}

def verify_final_report(report_path: Path, hash_path: Path) -> dict:
    try:
        report = load_json(report_path)
        required = {"report_type", "timestamp_utc", "source_commit", "environment",
                    "scientific_boundary", "overall_status", "gates"}
        if not isinstance(report, dict) or not required.issubset(report):
            return {"status": "FAIL", "reason": "FINAL_REPORT_REQUIRED_KEYS_MISSING"}
        gates = report["gates"]
        expected_names = [f"G{i}" for i in range(1, 7)]
        if not isinstance(gates, dict) or set(gates) != set(expected_names):
            return {"status": "FAIL", "reason": "FINAL_GATE_SET_MISMATCH"}
        allowed = {"PASS", "FAIL", "INDETERMINATE", "NOT_RUN"}
        for name in expected_names:
            if not isinstance(gates[name], dict) or gates[name].get("status") not in allowed:
                return {"status": "FAIL", "reason": f"INVALID_GATE_STATUS:{name}"}
        if report.get("overall_status") == "PASS" and any(gates[f"G{i}"].get("status") != "PASS" for i in range(1, 7)):
            return {"status": "FAIL", "reason": "OVERALL_PASS_WITH_NONPASS_GATE"}
        if report.get("overall_status") not in {"PASS", "FAIL", "INDETERMINATE"}:
            return {"status": "FAIL", "reason": "INVALID_OVERALL_STATUS"}
        gate_statuses = [gates[f"G{i}"].get("status") for i in range(1, 7)]
        if report["overall_status"] == "FAIL" and "FAIL" not in gate_statuses:
            return {"status": "FAIL", "reason": "OVERALL_FAIL_WITHOUT_FAILED_GATE"}
        if report["overall_status"] == "INDETERMINATE" and "INDETERMINATE" not in gate_statuses:
            return {"status": "FAIL", "reason": "OVERALL_INDETERMINATE_WITHOUT_INDETERMINATE_GATE"}
        expected_hash = hash_path.read_text(encoding="ascii").strip()
        actual_hash = sha256(report_path)
        if expected_hash != actual_hash:
            return {"status": "FAIL", "reason": "FINAL_REPORT_HASH_MISMATCH",
                    "expected": expected_hash, "actual": actual_hash}
        return {"status": "PASS", "final_report_sha256": actual_hash}
    except (AuditError, OSError, UnicodeError, AttributeError, TypeError) as exc:
        return {"status": "FAIL", "reason": str(exc)}


def emit_report(root: Path, manifest: dict, gates: dict, overall: str) -> int:
    report_path, hash_path = root / REPORT, root / REPORT_HASH
    gates = {f"G{i}": gates.get(f"G{i}", {"status": "NOT_RUN"}) for i in range(1, 7)}
    gates["G6"] = {"status": "PENDING"}
    report = {
        "report_type": "E009_STRICT_AUDIT_V3",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "source_commit": manifest.get("source_commit"),
        "environment": {"python": platform.python_version(), "platform": platform.platform()},
        "scientific_boundary": {
            "synthetic_benchmark_only": True,
            "independent_external_validation": False,
            "unique_stress_decisions_per_policy": 3200,
            "metric_rows_per_policy": 9600,
            "weight_profiles_reweight_same_decisions": True,
            "execution_isolation": "temporary working directory only; same OS user and inherited environment/network/filesystem permissions; not a security sandbox",
            "report_hash_anchor": "adjacent checksum sidecar is self-consistency only; preserve digest externally for independent tamper detection",
        },
        "overall_status": overall,
        "gates": gates,
    }
    try:
        # First draft is deliberately not final. Validate the content before finalizing.
        atomic_json(report_path, report)
        draft = load_json(report_path)
        if set(draft["gates"]) != {f"G{i}" for i in range(1, 7)}:
            raise AuditError("DRAFT_GATE_SET_INVALID")
        report["gates"]["G6"] = {"status": "PASS", "method": "final-file-reopen-and-adjacent-sha256-sidecar"}
        atomic_json(report_path, report)
        digest = sha256(report_path)
        atomic_text(hash_path, digest + "\n")
        final_check = verify_final_report(report_path, hash_path)
        if final_check["status"] != "PASS":
            report["gates"]["G6"] = {"status": "FAIL", "reason": final_check.get("reason", "FINAL_REPORT_RECHECK_FAILED")}
            report["overall_status"] = "FAIL"
            atomic_json(report_path, report)
            digest = sha256(report_path)
            atomic_text(hash_path, digest + "\n")
            second_check = verify_final_report(report_path, hash_path)
            if second_check["status"] != "PASS":
                print(f"RECEIPT_FAILURE:{second_check}", file=sys.stderr)
                return 1
            return 1
        print(f"[{overall}] {REPORT} sha256={digest}")
        for name in sorted(report["gates"]):
            print(name, json.dumps(report["gates"][name], ensure_ascii=False, sort_keys=True))
        return 0 if overall == "PASS" else 1
    except (OSError, AuditError, KeyError, TypeError) as exc:
        print(f"RECEIPT_FAILURE:{exc}", file=sys.stderr)
        return 1


def run(args) -> int:
    root = Path(args.root).resolve()
    manifest_path = Path(args.manifest).resolve()
    gates = {f"G{i}": {"status": "NOT_RUN"} for i in range(1, 7)}
    manifest = {}
    g1 = gate_1(root, manifest_path, args.expected_commit, args.expected_manifest_sha256)
    gates["G1"] = g1
    if g1["status"] != "PASS":
        overall = "INDETERMINATE" if g1["status"] == "INDETERMINATE" else "FAIL"
        return emit_report(root, manifest, gates, overall)
    manifest = load_json(manifest_path)
    g2 = gate_2(root, args.timeout)
    gates["G2"] = {k: v for k, v in g2.items() if k not in ("sandbox_dir", "sandbox_parent", "generated_result")}
    if g2["status"] != "PASS":
        return emit_report(root, manifest, gates, "FAIL")
    sandbox, sandbox_parent = Path(g2["sandbox_dir"]), Path(g2["sandbox_parent"])
    try:
        generated = Path(g2["generated_result"])
        g3 = gate_3(sandbox, root, generated)
        gates["G3"] = g3
        if g3["status"] != "PASS":
            return emit_report(root, manifest, gates, "FAIL")
        g4 = gate_4(generated)
        gates["G4"] = g4
        if g4["status"] != "PASS":
            return emit_report(root, manifest, gates, g4["status"])
        g5 = gate_5(sandbox, generated)
        gates["G5"] = g5
        if g5["status"] != "PASS":
            return emit_report(root, manifest, gates, "FAIL")
        return emit_report(root, manifest, gates, "PASS")
    finally:
        shutil.rmtree(sandbox_parent, ignore_errors=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--manifest", default=str(ROOT / "MANIFEST_SHA256_V3.json"))
    parser.add_argument("--init-manifest", action="store_true")
    parser.add_argument("--commit", default="")
    parser.add_argument("--expected-commit", default="")
    parser.add_argument("--expected-manifest-sha256", default="")
    parser.add_argument("--timeout", type=int, default=900)
    args = parser.parse_args()
    try:
        if args.init_manifest:
            init_manifest(Path(args.root).resolve(), args.commit, Path(args.manifest).resolve())
            print("MANIFEST_CREATED")
            return 0
        return run(args)
    except AuditError as exc:
        print(f"AUDIT_ABORT:{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
