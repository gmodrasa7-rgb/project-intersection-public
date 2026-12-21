#!/usr/bin/env python3
"""PR #412 reproduction package v2 — one-command clean reproduction.

Usage:  python3 reproduce.py [--set NAME] [--hash-only]

1. Verifies every bundled file in files/<set>/ against manifest_bundled.json
   (SHA-256 + size). Any mismatch fails before execution.
2. For each experiment set, copies only the code into a fresh temp dir,
   runs the entry script with PYTHONHASHSEED=1, and compares the SHA-256
   of the regenerated result JSON against the bundled expected hash.
   Bundled originals are never overwritten.
3. Prints one PASS/FAIL line per set and a JSON summary; exit code is
   non-zero if any set fails. A failure is a result, not an error to hide:
   the regenerated file hash and stderr tail are reported.

Threat sets import coexist_scarcity_v1 from the scarcity-420 set; that
dependency is declared explicitly below, not assumed from the environment.
No third-party packages are required (standard library only).
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# set name -> (entry script, expected result file, extra code deps as (set, file))
SETS = {
    "scarcity-420": ("run_scarcity.py", "scarcity_result.json", []),
    "join-leave-16-16": ("coexist_join_leave_16_16.py",
                         "coexist_join_leave_16_16_result.json", []),
    "leave-mechanism": ("coexist_leave_mechanism.py",
                        "coexist_leave_mechanism_result.json", []),
    "open-rescue": ("coexist_open_rescue.py",
                    "coexist_open_rescue_result.json", []),
    "open-notake": ("coexist_open_notake.py",
                    "coexist_open_notake_result.json", []),
    "voluntary-give": ("coexist_voluntary_give.py",
                       "coexist_voluntary_give_result.json", []),
    "joint-ablation": ("coexist_joint_ablation.py",
                       "coexist_joint_ablation_result.json", []),
    "threat-overwrite-audit": ("run_threat_overwrite_audit.py",
                               "coexist_threat_overwrite_audit_result.json",
                               [("scarcity-420", "coexist_scarcity_v1.py")]),
    "threat-multi": ("run_threat_multi.py",
                     "coexist_threat_multi_result.json",
                     [("scarcity-420", "coexist_scarcity_v1.py")]),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_hashes(manifest: dict) -> list:
    problems = []
    for s in manifest["sets"]:
        for f in s["files"]:
            p = ROOT / f["path"]
            if not p.exists():
                problems.append({"path": f["path"], "error": "MISSING"})
                continue
            actual = sha256(p)
            if actual != f["sha256"] or p.stat().st_size != f["bytes"]:
                problems.append({"path": f["path"], "error": "HASH_MISMATCH",
                                 "expected": f["sha256"], "actual": actual})
    return problems


def run_set(name: str, expected_hash: str) -> dict:
    entry, result_name, deps = SETS[name]
    src_dir = ROOT / "files" / name
    started = time.time()
    with tempfile.TemporaryDirectory(prefix=f"repro-{name}-") as td:
        work = Path(td)
        for py in src_dir.glob("*.py"):
            shutil.copyfile(py, work / py.name)
        for dep_set, dep_file in deps:
            shutil.copyfile(ROOT / "files" / dep_set / dep_file, work / dep_file)
        env = dict(os.environ, PYTHONHASHSEED="1")
        proc = subprocess.run([sys.executable, entry], cwd=work, env=env,
                              capture_output=True, text=True)
        out = work / result_name
        rec = {"set": name, "entry": entry, "result": result_name,
               "expected_sha256": expected_hash,
               "seconds": round(time.time() - started, 1),
               "returncode": proc.returncode}
        if proc.returncode != 0 or not out.exists():
            rec["status"] = "FAIL_EXECUTION"
            rec["stderr_tail"] = proc.stderr[-2000:]
            rec["stdout_tail"] = proc.stdout[-2000:]
            return rec
        rec["actual_sha256"] = sha256(out)
        rec["status"] = "PASS" if rec["actual_sha256"] == expected_hash else "FAIL_HASH"
        return rec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", choices=sorted(SETS), help="run only this set")
    ap.add_argument("--hash-only", action="store_true",
                    help="verify bundled hashes without executing")
    args = ap.parse_args()

    manifest = json.loads((ROOT / "manifest_bundled.json").read_text())
    problems = verify_hashes(manifest)
    total = sum(len(s["files"]) for s in manifest["sets"])
    print(f"hash check: {total - len(problems)}/{total} files match manifest")
    if problems:
        print(json.dumps(problems, ensure_ascii=False, indent=2))
        return 1
    if args.hash_only:
        return 0

    expected = {}
    for s in manifest["sets"]:
        entry, result_name, _ = SETS[s["name"]]
        for f in s["files"]:
            if Path(f["path"]).name == result_name:
                expected[s["name"]] = f["sha256"]

    names = [args.set] if args.set else list(SETS)
    results = []
    for name in names:
        rec = run_set(name, expected[name])
        results.append(rec)
        print(f"{rec['status']:14s} {name} ({rec['seconds']}s)", flush=True)
    summary = {"python": sys.version.split()[0],
               "pythonhashseed": "1",
               "hash_files_checked": total,
               "results": results,
               "all_pass": all(r["status"] == "PASS" for r in results)}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
