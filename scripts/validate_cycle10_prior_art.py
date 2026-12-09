#!/usr/bin/env python3
"""Validate internal consistency of the Cycle-10 prior-art register.

This checks bookkeeping invariants only. It does not verify source accuracy,
global novelty, cross-cycle DOI collisions, literature saturation, or science.
"""
import json
import sys
from pathlib import Path


def validate(path: Path) -> list[str]:
    data = json.loads(path.read_text(encoding="utf-8"))
    errors = []
    records = data.get("records", [])
    counts = data.get("counts", {})

    ids = [r.get("id") for r in records]
    dois = [r.get("doi") for r in records]
    keys = [r.get("canonical_key") for r in records]

    for label, values in (("record id", ids), ("DOI", dois), ("canonical_key", keys)):
        if any(not value for value in values):
            errors.append(f"missing {label}")
        if len(values) != len(set(values)):
            errors.append(f"duplicate {label}")

    expected = {
        "source_papers": len(records),
        "peer_reviewed_published": sum(
            1 for r in records if r.get("doi") and r.get("year")
        ),
        "doi_count": len(set(d for d in dois if d)),
        "provisional_union_if_no_collision":
            counts.get("prior_cycle_1_to_9_keys", 0) + len(records),
    }
    for key, value in expected.items():
        if counts.get(key) != value:
            errors.append(
                f"counts.{key}: stored={counts.get(key)!r}, expected={value!r}"
            )

    # Global first-discovery must remain explicitly unverified unless a
    # repository-wide exact-key audit has actually been recorded.
    if data.get("status") == "SEARCH_ACTIVE__SATURATION_NOT_VERIFIED":
        if any(r.get("global_repo_first_discovery") != "UNVERIFIED" for r in records):
            errors.append("global first-discovery promoted without a saturation-state change")

    return errors


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        "research/PRIOR_ART_INFORMED_VETO_POWER_CYCLE10_2026-10-20.json"
    )
    failures = validate(target)
    if failures:
        print("\n".join(f"FAIL: {item}" for item in failures))
        raise SystemExit(1)
    print(f"PASS: Cycle-10 bookkeeping invariants ({target})")
