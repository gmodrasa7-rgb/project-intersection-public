import json, statistics
from coexist_scarcity_v1 import run as run_orig
from coexist_threat_overwrite_audit import run as run_audit

VARIANTS = [
    ("baseline", {}),
    ("no_auto_rescue", {"auto_rescue": False}),
    ("no_auto_retaliation", {"auto_retaliation": False}),
    ("no_debt", {"debt": False}),
    ("no_join_leave", {"join_leave": False}),
    ("no_forced_rest", {"forced_rest": False}),
    ("all_off", {"auto_rescue": False, "auto_retaliation": False,
                 "debt": False, "join_leave": False, "forced_rest": False}),
]

# dynamics-identity check: audit counters must not change any original key
for label, kw in [VARIANTS[0], VARIANTS[6]]:
    for scale in (0.1, 0.05):
        for s in range(5):
            o = run_orig(s, steps=2000, regen_scale=scale, **kw)
            a = run_audit(s, steps=2000, regen_scale=scale, **kw)
            a_orig = {k: v for k, v in a.items() if k != "audit"}
            assert o == a_orig, (label, scale, s)
print("IDENTITY_OK 20 runs", flush=True)

out = []
for scale in (0.1, 0.05):
    for label, kw in VARIANTS:
        rs = [run_audit(s, steps=2000, regen_scale=scale, **kw) for s in range(30)]
        keys = rs[0]["audit"].keys()
        agg = {}
        for k in keys:
            vals = [r["audit"][k] for r in rs if r["audit"][k] is not None]
            agg[k] = {"mean": round(statistics.mean(vals), 2),
                      "sum": round(sum(vals), 2),
                      "min": min(vals), "max": max(vals)} if vals else None
        top = sum(r["audit"]["take_on_pact"] for r in rs)
        od = sum(r["audit"]["overwrite_diff"] for r in rs)
        rec = {"regen_scale": scale, "variant": label, "seeds": "0-29",
               "steps": 2000, "audit_agg": agg,
               "overwrite_diff_ratio": round(od / top, 4) if top else None,
               "raw_audit": [r["audit"] for r in rs],
               "total_alive_mean": round(statistics.mean(
                   r["pact"]["alive"] + r["free"]["alive"] for r in rs), 3)}
        out.append(rec)
        print(scale, label, "take_on_pact/run", agg["take_on_pact"]["mean"],
              "overwrite_diff/run", agg["overwrite_diff"]["mean"],
              "ratio", rec["overwrite_diff_ratio"],
              "shadow_uncomp/run", agg["shadow_uncompensated_at_pop"]["mean"],
              "retaliate/run", agg["retaliate_exec"]["mean"],
              "upgrade_buf_mean", agg["upgrade_buffer_mean"]["mean"] if agg["upgrade_buffer_mean"] else None,
              flush=True)

with open("coexist_threat_overwrite_audit_result.json", "w") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("DONE", len(out))
