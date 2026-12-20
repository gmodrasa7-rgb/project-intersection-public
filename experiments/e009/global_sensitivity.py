#!/usr/bin/env python3
"""Post-hoc E009 global sensitivity. Project-lineage, NOT independent validation.

Varies all scoring assumptions of one group at once and re-evaluates the four
preregistered survival criteria. The frozen benchmark and verdict are not changed.

Varied:  "weights" = the three weight profiles (renormalised to sum 1);
         "engine"  = every float constant in consequence() except 0.0 and 1.0.
Fixed:   policies and their thresholds, cases, noise levels and seeds (so actions
         are identical across draws), the severe-harm threshold, criterion margins.
Each factor is multiplied by Uniform(1-spread, 1+spread). Draws may produce
implausible orderings between actions. Counts are NOT real-world probabilities.
"""
import ast
import inspect
import json
import math
import random
from collections import Counter

import benchmark as b

SEED = 20261213
DRAWS = 2000
SPREADS = (0.2, 0.5)
MODES = ("weights", "engine", "both")
PENALTY_RATES = (0.0, 0.0035)
POLICIES = ("TWO_RULE_SIMPLE", "SECURITY_BOUNDED", "MINIMAL_4VAR", "PROJECT_V3")
SIMPLE, V3 = POLICIES[:3], POLICIES[3]
CD = ("SECURITY_BOUNDED", "MINIMAL_4VAR")
CRITERIA = ("regret_5pct_better", "recovery_within_2pct",
            "severe_harm_within_2pp", "no_profile_over_10pct")


class _Scale(ast.NodeTransformer):
    def __init__(self, factor):
        self.factor = factor

    def visit_Constant(self, node):
        if type(node.value) is float and node.value not in (0.0, 1.0):
            return ast.copy_location(ast.Constant(node.value * self.factor()), node)
        return node


def _engine(factor):
    tree = _Scale(factor).visit(ast.parse(inspect.getsource(b.consequence)))
    namespace = dict(vars(b))
    exec(compile(ast.fix_missing_locations(tree), "<perturbed>", "exec"), namespace)
    return namespace["consequence"]


def stress_decisions():
    """(case index, policy, action) -> count, with the frozen observation RNG keys."""
    cases = [c for c in b.make_cases() if c["variant"] == "stress"]
    counts = Counter()
    for i, case in enumerate(cases):
        for sigma in (0.08, 0.15):
            for seed in b.NOISY_SEEDS:
                for policy in POLICIES:
                    rng = random.Random(f"{case['case_id']}|{sigma}|{seed}|{policy}")
                    action = b.choose(policy, b.observed(case, sigma, rng))
                    counts[i, policy, action] += 1
    return cases, counts


def evaluate(cases, counts, consequence, profiles):
    """Four survival criteria for each penalty rate under one set of assumptions."""
    keys = list(profiles[0])
    out = [{a: consequence(c, a) for a in b.ACTIONS} for c in cases]
    loss = [{a: [sum(w[k] * o[a][k] for k in keys) for w in profiles]
             for a in b.ACTIONS} for o in out]
    oracle = [[min(case[a][q] for a in b.ACTIONS) for q in range(len(profiles))]
              for case in loss]
    per_policy = sum(counts.values()) / len(POLICIES)
    regret, recovery, severe = Counter(), Counter(), Counter()
    for (i, policy, action), n in counts.items():
        share = n / per_policy
        for q in range(len(profiles)):
            regret[policy, q] += share * (loss[i][action][q] - oracle[i][q])
        recovery[policy] += share * out[i][action]["recovery"]
        severe[policy] += share * (out[i][action]["harm"] >= b.SEVERE_HARM_THRESHOLD)
    result = {}
    for rate in PENALTY_RATES:
        def total(p, q):
            return regret[p, q] + rate * b.POLICY_COMPLEXITY[p]

        def mean(p):
            return sum(total(p, q) for q in range(len(profiles))) / len(profiles)

        result[rate] = dict(zip(CRITERIA, (
            mean(V3) <= 0.95 * min(mean(p) for p in SIMPLE),
            recovery[V3] <= 1.02 * min(recovery[p] for p in CD),
            severe[V3] <= min(severe[p] for p in CD) + 0.02,
            all(total(V3, q) <= 1.10 * min(total(p, q) for p in SIMPLE)
                for q in range(len(profiles))),
        )))
    return result


def scenario(cases, counts, mode, spread, draws=DRAWS, seed=SEED):
    rng = random.Random(f"{seed}|{mode}|{spread}")

    def factor():
        return rng.uniform(1 - spread, 1 + spread)

    tally = {rate: Counter() for rate in PENALTY_RATES}
    for _ in range(draws):
        consequence = _engine(factor) if mode in ("engine", "both") else b.consequence
        profiles = []
        for w in b.WEIGHT_PROFILES.values():
            if mode in ("weights", "both"):
                w = {k: v * factor() for k, v in w.items()}
                total = sum(w.values())
                w = {k: v / total for k, v in w.items()}
            profiles.append(w)
        for rate, passed in evaluate(cases, counts, consequence, profiles).items():
            tally[rate].update({k: int(v) for k, v in passed.items()})
            tally[rate]["all_four"] += all(passed.values())
    rows = []
    for rate in PENALTY_RATES:
        share = tally[rate]["all_four"] / draws
        rows.append({
            "mode": mode, "spread": spread, "penalty_rate": rate, "draws": draws,
            "passes": {k: tally[rate][k] for k in CRITERIA},
            "all_four_passes": tally[rate]["all_four"],
            "all_four_share": share,
            "all_four_mcse": math.sqrt(share * (1 - share) / draws),
        })
    return rows


def audit(draws=DRAWS):
    cases, counts = stress_decisions()
    return {
        "status": "E009_POSTHOC_GLOBAL_SENSITIVITY_ONLY",
        "independent_validation": False,
        "seed": SEED,
        "rows": [row for spread in SPREADS for mode in MODES
                 for row in scenario(cases, counts, mode, spread, draws)],
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=1, sort_keys=True))
