#!/usr/bin/env python3
"""Post-hoc E009 complexity-penalty audit. Project-lineage, NOT independent validation.

The frozen benchmark, RESULT.json and the preregistered verdict are not modified.
Only the penalty rate and (separately) the declared input counts are varied in memory.
"""
import json
import random

import benchmark as b

FROZEN_RATE = 0.0035
SIMPLE = ("TWO_RULE_SIMPLE", "SECURITY_BOUNDED", "MINIMAL_4VAR")


def inputs_affecting_action(policy, samples=4000, seed=0):
    """Features whose value changes the chosen action in at least one sampled state.

    A sampled lower bound: a feature that matters only in a tiny region could be missed.
    """
    rng = random.Random(seed)
    used = set()
    for _ in range(samples):
        state = {k: rng.random() for k in b.FEATURES}
        action = b.choose(policy, state)
        for k in b.FEATURES:
            if k not in used and b.choose(policy, {**state, k: rng.random()}) != action:
                used.add(k)
    return sorted(used)


def run(rate, counts=None):
    old_rate, old_counts = b.COMPLEXITY_PENALTY_PER_INPUT, dict(b.POLICY_COMPLEXITY)
    try:
        b.COMPLEXITY_PENALTY_PER_INPUT = rate
        b.POLICY_COMPLEXITY.update(counts or {})
        result = b.execute()
    finally:
        b.COMPLEXITY_PENALTY_PER_INPUT = old_rate
        b.POLICY_COMPLEXITY.update(old_counts)
    regret = {p: v["mean_regret"] for p, v in result["stress_primary"].items()}
    best = min(SIMPLE, key=regret.get)
    return {
        "mean_regret": regret,
        "best_simple": best,
        "project_v3_relative_excess_vs_best_simple": regret["PROJECT_V3"] / regret[best] - 1,
        "survival_criteria": result["survival_criteria"],
    }


def audit():
    used = {p: inputs_affecting_action(p) for p in b.POLICIES}
    return {
        "status": "E009_POSTHOC_COMPLEXITY_PENALTY_AUDIT_ONLY",
        "independent_validation": False,
        "declared_input_counts": dict(b.POLICY_COMPLEXITY),
        "inputs_affecting_action": used,
        "frozen": run(FROZEN_RATE),
        "no_penalty": run(0.0),
        "counts_action_affecting": run(FROZEN_RATE, {p: len(v) for p, v in used.items()}),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
