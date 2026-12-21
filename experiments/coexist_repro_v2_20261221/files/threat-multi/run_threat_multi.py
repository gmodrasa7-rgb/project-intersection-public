"""사전등록 coexist-threat-multi-prereg-2026-12-21.md 실행 스크립트."""
import json
import math
import statistics

import coexist_scarcity_v1 as orig_mod
import coexist_threat_multi as multi_mod

SEEDS = list(range(6000, 6030))
SCALES = [0.1, 0.05]
CONDITIONS = {
    "orig": {"threat_mode": "orig"},
    "multi_split": {"threat_mode": "multi_split"},
    "multi_fifo": {"threat_mode": "multi_fifo"},
    "no_retaliation": {"threat_mode": "orig", "auto_retaliation": False},
}
T29 = 2.045  # t_{0.975, df=29}

# 동일성 검사: orig 모드 == 원본 run()
for scale in SCALES:
    for seed in range(6000, 6005):
        a = orig_mod.run(seed, steps=2000, regen_scale=scale)
        b = multi_mod.run(seed, steps=2000, regen_scale=scale, threat_mode="orig")
        for k in a:
            assert a[k] == b[k], (scale, seed, k, a[k], b[k])
print("IDENTITY_OK")

results = {}
for scale in SCALES:
    for name, kw in CONDITIONS.items():
        runs = [multi_mod.run(s, steps=2000, regen_scale=scale, **kw) for s in SEEDS]
        results[f"{name}@{scale}"] = runs
        tot = [r["total_alive"] for r in runs]
        print(name, scale, "total", round(statistics.mean(tot), 2),
              "pact_cohort", round(statistics.mean(r["pact_cohort_alive"] for r in runs), 2),
              "free_cohort", round(statistics.mean(r["free_cohort_alive"] for r in runs), 2),
              "final_pact", round(statistics.mean(r["pact"]["alive"] for r in runs), 2),
              "retaliation", round(statistics.mean(r["events"]["retaliation"] for r in runs), 1),
              "take", round(statistics.mean(r["events"]["take"] for r in runs), 1),
              "debt_recovered", round(statistics.mean(r["debt_recovered"] for r in runs), 1))

def paired(a_name, b_name, scale, key="total_alive"):
    a = [r[key] for r in results[f"{a_name}@{scale}"]]
    b = [r[key] for r in results[f"{b_name}@{scale}"]]
    d = [x - y for x, y in zip(a, b)]
    m = statistics.mean(d)
    sd = statistics.stdev(d)
    half = T29 * sd / math.sqrt(len(d))
    return {"pair": f"{a_name}-{b_name}", "scale": scale, "key": key,
            "mean_diff": round(m, 3), "ci95": [round(m - half, 3), round(m + half, 3)]}

pairs = []
for scale in SCALES:
    for a, b in [("multi_split", "orig"), ("multi_fifo", "orig"),
                 ("orig", "no_retaliation"), ("multi_split", "no_retaliation"),
                 ("multi_fifo", "no_retaliation"), ("multi_fifo", "multi_split")]:
        p = paired(a, b, scale)
        pairs.append(p)
        print(p)
    for key in ["pact_cohort_alive", "free_cohort_alive"]:
        for a, b in [("multi_split", "orig"), ("multi_fifo", "orig")]:
            p = paired(a, b, scale, key)
            pairs.append(p)
            print(p)

with open("coexist_threat_multi_result.json", "w") as f:
    json.dump({"seeds": SEEDS, "scales": SCALES, "conditions": list(CONDITIONS),
               "raw": results, "paired": pairs}, f)
print("WROTE coexist_threat_multi_result.json")
