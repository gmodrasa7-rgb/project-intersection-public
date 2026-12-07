#!/usr/bin/env python3
"""PI-FLR C11: executable, bounded replay of known regression guards.

Prior-art preflight alone returns a suggestion, never proof that a check ran.
This CI gate invokes an allowlisted set of actual checks for changed path families.
No self-certified field effectiveness or proof of future nonrecurrence.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlsplit

from pi_flr_prior_art_guard import PATH as TRANSFER_PATH, preflight, PriorArtError

ROOT=Path(__file__).resolve().parents[1]
RECEIPT="pi_flr_replay_receipt.json"
# Hardcode commands here, not in agent-editable literature metadata. Never use shell=True.
COMMANDS={
    "README_L0":["python3","tools/check_readme_l0.py"],
    "LANGUAGE":["python3","tools/check_language_separation.py","--self-test"],
    "LANGUAGE_INVENTORY":["python3","tools/audit_bilingual_navigation.py","--self-test"],
    "E009_SPEC":["python3","experiments/e009/validate.py"],
    "E009_RESULT":["python3","experiments/e009/verify_result.py"],
    "E009_CAPSULE_TESTS":["python3","-m","unittest","discover","-s","experiments/e009","-p","test_capsule_v3.py"],
    "ACTION_PINS":["python3","tools/check_workflow_action_pins.py"],
    "LANGUAGE_REGISTER":["python3","tools/audit_bilingual_navigation.py","--self-test"],
    "ROADMAP":["python3","tools/check_roadmap_bilingual_gate.py"],
    "VERSION_REGISTRY":["python3","tools/check_research_version_registry.py"],
    "SPONSORSHIP":["python3","tools/check_public_sponsorship.py"],
    "RISE_MANIFEST":["python3","tools/pi_rise_manifest_guard.py"],
    "E010_LINEAGE":["python3","tools/pi_flr_experiment_identity.py"],
    "NAV_LINKS":["python3","tools/check_public_navigation.py","--strict-all"],
    "PI_ACCESS":["python3","tools/audit_pi_access.py","--self-test"],
    "FLR_META":["python3","tools/pi_flr_audit.py"],
    "RESEARCH_STATE":["python3","tools/check_research_state_consistency.py"],
    "RESEARCH_STATE_TESTS":["python3","-m","unittest","discover","-s","tests","-p","test_research_state_consistency.py"],
    "FLR_MUTANTS":["python3","-m","unittest","discover","-s","tests","-p","test_pi_flr_replay_gate.py"],
    "FLR_ALL_TESTS":["python3","-m","unittest","discover","-s","tests","-p","test_pi_flr_*.py"],
}
# Match rule identifiers declared in the versioned data. These checks do real work.
RULE_CHECKS={
    "R01":("README_L0","LANGUAGE","RISE_MANIFEST","RESEARCH_STATE"),
    "R02":("RISE_MANIFEST",),
    "R03":("E010_LINEAGE",),
    "R04":("NAV_LINKS",),
    "R05":("FLR_META","FLR_MUTANTS"),
    "R06":("FLR_META","FLR_MUTANTS"),
    "R07":("FLR_META","FLR_ALL_TESTS"),
    "R08":("FLR_META","FLR_ALL_TESTS"),
}


# Precise, reviewed checks for existing material paths not represented in the
# historical failure taxonomy. Unlisted material changes still block promotion.
DIRECT_PATH_CHECKS = {
    "tools/audit_pi_access.py": ("PI_ACCESS", "NAV_LINKS"),
    "tools/check_readme_l0.py": ("README_L0",),
    "knowledge/language-edition-register.json": ("LANGUAGE_INVENTORY", "NAV_LINKS"),
    "operations/PI_RISE_V0_2_0_VERSION_MANIFEST.json": ("RISE_MANIFEST",),
    ".github/workflows/e009-strict-audit-v3.yml": ("E009_SPEC", "E009_RESULT", "E009_CAPSULE_TESTS", "FLR_META", "FLR_MUTANTS", "NAV_LINKS"),
    "experiments/e009/STRICT_AUDIT_V3.md": ("E009_SPEC", "NAV_LINKS"),
    "experiments/e009/run_capsule_v3.py": ("E009_SPEC", "E009_RESULT", "E009_CAPSULE_TESTS"),
    "experiments/e009/test_capsule_v3.py": ("E009_CAPSULE_TESTS", "FLR_META", "FLR_MUTANTS"),
    ".github/workflows/public-repository-audit.yml": ("README_L0", "NAV_LINKS", "ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/pi-flr-integrity.yml": ("ACTION_PINS", "RESEARCH_STATE", "RESEARCH_STATE_TESTS", "FLR_META", "FLR_MUTANTS", "FLR_ALL_TESTS"),
    ".github/workflows/contributor-continuity-audit.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/e007-public-repro.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/pi-flr-watch.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    "tools/check_workflow_action_pins.py": ("ACTION_PINS", "FLR_ALL_TESTS"),
    "tests/test_workflow_action_pins.py": ("ACTION_PINS", "FLR_ALL_TESTS"),
    "tools/pi_flr_audit.py": ("FLR_META", "FLR_MUTANTS", "FLR_ALL_TESTS"),
    "tests/test_pi_flr_audit.py": ("FLR_META", "FLR_MUTANTS", "FLR_ALL_TESTS"),
    ".github/workflows/capability-lab-regression.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/ccph-epistemic-observability.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/claim-impact-guard.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/coalition-externality-probe.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/context-routing-coverage-audit.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/context-source-readback-audit.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/e008-prereg-audit.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/e009-prereg-audit.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/e010-analytic-audit.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/five-axes-terminology-regression.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/handoff-protocol-audit.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/ishpp-blind-boundary.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/knowledge-graph-audit.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/language-separation.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/library-context-continuity-audit.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/mer-ei-soft-hard-bounds.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/pacd-mia-dra.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/pacd-mia-integrity.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/pacd-prs-gate.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/pi-48h-evidence-boundary.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/pi-access-integrity.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/pi-motive-bound.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/pi-ramp-receipt.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/pi-rise-integrity.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/picb-v1.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/public-sponsorship-integrity.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/readme-language-order.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/research-version-drift.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/rvd-cycle04-logic.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/rvd-cycle05-method-regression.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/rvd-cycle06-evidence-gate.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/rvd-cycle07-effective-refusal.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/selective-truth-gate.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    ".github/workflows/semantic-fidelity-probe.yml": ("ACTION_PINS", "FLR_ALL_TESTS"),
    "FINAL_PURPOSE_EXECUTION_STATE.json": ("RESEARCH_STATE", "RESEARCH_STATE_TESTS", "FLR_META", "FLR_MUTANTS"),
    "research/RESEARCH_ROADMAP_v0_1_EN_KO.md": ("RESEARCH_STATE", "RESEARCH_STATE_TESTS"),
    "research/PRIOR_ART_FIRST_RESEARCH_POLICY.md": ("RESEARCH_STATE", "RESEARCH_STATE_TESTS", "ROADMAP", "NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "PRIOR_ART_FIRST_RESEARCH_POLICY_EN_KO.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "AUTONOMOUS_RESEARCH_LOOP.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "PRIOR_ART_SATURATION_MAP_KO.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "knowledge/README.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "navigation/FIVE_MINUTES_EN.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "navigation/FIVE_MINUTES_KO.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "navigation/RESEARCH_PROGRAM_EN.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "navigation/RESEARCH_PROGRAM_KO.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "navigation/START_HERE_EN.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "navigation/START_HERE_KO.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "research/PI_ROADMAP_OPERATIONAL_GATES_V0_2_3_EN_KO.md": ("ROADMAP", "NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER"),
    "AUTONOMOUS_RESEARCH_STATE.json": ("ROADMAP", "RESEARCH_STATE", "RESEARCH_STATE_TESTS", "FLR_ALL_TESTS"),
    "knowledge/language-edition-register.json": ("LANGUAGE_REGISTER", "FLR_ALL_TESTS"),
    "research/RESEARCH_VERSION_REGISTRY.json": ("VERSION_REGISTRY", "FLR_ALL_TESTS"),
    "reports/PUBLIC_LINKEDIN_INTRODUCTION_2026-10-13_EN_KO.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER", "SPONSORSHIP"),
    "PUBLIC_LINKEDIN_INTRODUCTION_2026-10-13_EN_KO.md": ("NAV_LINKS", "LANGUAGE_REGISTER", "SPONSORSHIP"),
    "START_HERE_KO.md": ("NAV_LINKS", "LANGUAGE", "LANGUAGE_REGISTER", "SPONSORSHIP"),
    "tools/check_roadmap_bilingual_gate.py": ("ROADMAP", "FLR_ALL_TESTS"),
    "tools/check_public_sponsorship.py": ("SPONSORSHIP", "FLR_ALL_TESTS"),
    "tools/check_research_state_consistency.py": ("RESEARCH_STATE", "RESEARCH_STATE_TESTS", "FLR_META", "FLR_MUTANTS"),
    "tests/test_research_state_consistency.py": ("RESEARCH_STATE", "RESEARCH_STATE_TESTS", "FLR_ALL_TESTS"),
}


class ReplayError(ValueError):
    pass


def require(ok, reason):
    if not ok:
        raise ReplayError(reason)


def git_changed_paths(baseline, root=ROOT, run=subprocess.run):
    """Inventory both sides of renames and deletions with NUL-safe Git parsing."""
    require(isinstance(baseline,str) and re.fullmatch(r"[0-9a-fA-F]{40}",baseline),
            "BASELINE_COMMIT_NOT_OBSERVED")
    ref=run(["git","rev-parse","--verify",baseline+"^{commit}"],
            cwd=root,capture_output=True,text=True,check=False)
    require(ref.returncode==0,"BASELINE_COMMIT_NOT_ACCESSIBLE")
    diff=run(["git","diff","--name-status","-z","--find-renames",baseline,"HEAD"],
             cwd=root,capture_output=True,text=True,check=False)
    require(diff.returncode==0,"CHANGED_PATHS_NOT_OBSERVED")
    raw=diff.stdout
    require(isinstance(raw,str) and (not raw or raw.endswith("\0")),
            "DIFF_FORMAT_INVALID")
    fields=raw.split("\0")[:-1] if raw else []
    names=[]
    i=0
    while i<len(fields):
        status=fields[i]
        i+=1
        need_two=status.startswith(("R","C"))
        require(status in {"M","A","D","T"} or
                (need_two and status[1:].isdigit()),
                "UNSUPPORTED_GIT_STATUS:"+status)
        count=2 if need_two else 1
        require(i+count<=len(fields),"DIFF_RECORD_TRUNCATED")
        paths=fields[i:i+count]
        require(all(p and not p.startswith("/") and "\0" not in p
                    for p in paths), "DIFF_PATH_INVALID")
        names.extend(paths)
        i+=count
    return sorted(set(names))


def is_material_unmapped_path(path):
    """Conservative materiality; unknown artifacts alone are not proof of safety."""
    import posixpath
    ext=posixpath.splitext(path.lower())[1]
    return (ext in {".py",".json",".jsonl",".md",".yml",".yaml",
                    ".js",".ts",".toml",".sh",".csv",".lock",".ipynb"}
            or path.startswith((".github/","tools/","tests/","experiments/"))
            or posixpath.basename(path) in {"Dockerfile","Makefile","requirements.txt"})


def planned_replay(data, paths):
    require(isinstance(paths,list) and all(isinstance(x,str) and x for x in paths),
            "PATHS_INVALID")
    observed=preflight(data,sorted(set(paths)))["changed_paths"]
    rules={r["id"] for r in data["preflight"]}
    require(rules==set(RULE_CHECKS),"RULE_AND_EXECUTOR_DRIFT")
    checks=set()
    relevant=set()
    unmapped_material=[]
    for entry in observed:
        rr=set(entry["known_risk_rules"])
        direct = DIRECT_PATH_CHECKS.get(entry["path"], ())
        if rr:
            require(rr<=set(RULE_CHECKS),"KNOWN_RISK_WITHOUT_EXECUTABLE_CHECK")
            for r in rr:
                checks.update(RULE_CHECKS[r])
        if direct:
            checks.update(direct)
        if rr or direct:
            relevant.add(entry["path"])
        elif is_material_unmapped_path(entry["path"]):
            unmapped_material.append(entry["path"])
        require(entry["outcome"]=="CHECKS_NOT_EXECUTED_BY_PREFLIGHT",
                "PREFLIGHT_FALSELY_CERTIFIED_EXECUTION")
    require(checks<=set(COMMANDS),"UNTRUSTED_OR_MISSING_COMMAND")
    return {"changed_paths":len(observed),
            "matched_paths":sorted(relevant),
            "check_ids":sorted(checks),
            "unmatched_path_count":len(observed)-len(relevant),
            "unmapped_material_paths":sorted(unmapped_material),
            "coverage":"MATERIAL_UNMAPPED_BLOCKS_SCOPE_PASS"}


def _safe_output_tail(value, limit=2000):
    """Keep bounded diagnostic tails while masking common credential forms."""
    if not isinstance(value, str):
        return ""
    value = re.sub(r"(?i)(authorization\s*:\s*bearer\s+)[^\s]+", r"\1[REDACTED]", value)
    value = re.sub(
        r"(?i)\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
        r"sk-[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16})\b",
        "[REDACTED_TOKEN]", value)
    value = re.sub(
        r"(?i)\b(password|passwd|token|secret|api[_-]?key)\s*[:=]\s*([^\s,;]+)",
        r"\1=[REDACTED]", value)
    return value[-limit:]


def execute(plan, root=ROOT, run=subprocess.run):
    receipts=[]
    for label in plan["check_ids"]:
        require(label in COMMANDS,"UNALLOWLISTED_CHECK:"+str(label))
        cmd=COMMANDS[label]
        result=run(cmd,cwd=root,capture_output=True,text=True,check=False)
        item={"check_id":label,
              "status":"PASS" if result.returncode==0 else "FAIL",
              "exit_code":int(result.returncode)}
        if result.returncode != 0:
            stdout=_safe_output_tail(getattr(result,"stdout",""))
            stderr=_safe_output_tail(getattr(result,"stderr",""))
            if stdout:
                item["stdout_tail"]=stdout
            if stderr:
                item["stderr_tail"]=stderr
        receipts.append(item)
    fail=[x["check_id"] for x in receipts if x["status"]!="PASS"]
    status=("BLOCKED_FAILED" if fail else
            "BLOCKED_UNMAPPED_MATERIAL" if plan.get("unmapped_material_paths") else
            "NO_KNOWN_RISK_MATCHED" if not receipts else
            "SCOPED_REPLAY_PASS")
    return {"status":status,"executed":receipts,"failed_checks":fail,
            "scope":"ACTUAL_ALLOWLISTED_SUBPROCESS_RESULTS_NOT_FIELD_EFFECTIVENESS"}


def verify_contract(data, workflow):
    require("python3 tools/pi_flr_replay_gate.py --baseline-commit \"$BASE\"" in workflow,
            "CI_REPLAY_INVOCATION_MISSING")
    require("path: pi_flr_replay_receipt.json" in workflow and
            "if-no-files-found: error" in workflow,
            "REPLAY_RECEIPT_NOT_PERSISTED_FAIL_CLOSED")
    require("test_pi_flr_replay_gate.py" in workflow,
            "REPLAY_NEGATIVE_MUTATIONS_NOT_RUN")
    require("baseline_commit:" in workflow and
            "PI_MANUAL_BASELINE" in workflow and
            'git cat-file -e "$BASE^{commit}"' in workflow,
            "MANUAL_BASELINE_CONTRACT_MISSING")
    require(data.get("saturation")=="NOT_ESTABLISHED",
            "LITERATURE_SATURATION_FALSELY_CLOSED")
    return True


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--baseline-commit",default="")
    ap.add_argument("--path",action="append",default=[])
    ap.add_argument("--output",default=RECEIPT)
    args=ap.parse_args()
    receipt={"status":"BLOCKED_UNCONFIRMED","coverage":"NOT_OBSERVED",
             "error_code":"NO_EXECUTION","source_version":"PI-FLR-v0.6.0"}
    exit_bad=True
    try:
        raw=json.loads((ROOT/TRANSFER_PATH).read_text(encoding="utf-8"))
        wf=(ROOT/".github/workflows/pi-flr-integrity.yml").read_text(encoding="utf-8")
        verify_contract(raw,wf)
        # Explicit paths support local manual smoke tests. CI must pass a real baseline.
        paths=list(args.path)
        if not paths:
            paths=git_changed_paths(args.baseline_commit)
        plan=planned_replay(raw,paths)
        result=execute(plan)
        head=subprocess.run(["git","rev-parse","HEAD"],cwd=ROOT,
                            capture_output=True,text=True,check=False)
        receipt={**result,**plan,"head_commit":head.stdout.strip() if
                 head.returncode==0 else "UNKNOWN",
                 "baseline_commit":args.baseline_commit or "EXPLICIT_PATH_SMOKE",
                 "status":result["status"],
                 "future_recurrence_proof":"NOT_ESTABLISHED"}
        exit_bad=result["status"] in {"BLOCKED_FAILED","BLOCKED_UNMAPPED_MATERIAL"}
    except (OSError,ValueError,TypeError,KeyError,PriorArtError) as e:
        # Keep a receipt even for a malformed baseline or policy failure.
        receipt["error_code"]=str(e).splitlines()[0][:180]
        receipt["status"]="BLOCKED_UNCONFIRMED"
        exit_bad=True
    target=Path(args.output)
    target.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(receipt,ensure_ascii=False,sort_keys=True))
    if exit_bad:
        raise SystemExit(1)


if __name__=="__main__":
    main()
