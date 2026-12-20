<!-- PI-LANGUAGE: en -->
<!-- PI-MIRROR: experiments/e009/RESULT_KO.md -->
<!-- PI-SOURCE: experiments/e009/RESULT.md -->

> **English Original 1 reading edition.** The text below is preserved from [the existing original result](RESULT.md) without changing any pre-registered metric or conclusion. [Korean Original 2](RESULT_KO.md). This derivative reader edition is **not** a newly run study or independent replication.

# E009 Synthetic Result v1.1

Status: **PROJECT RERUN SYNTHETIC RESULT / NOT INDEPENDENT VALIDATION**

Executable-spec commit: `c36ba8e6d6df1eedcd54ca6c36091bf822fe6ace`  
Benchmark blob: `e190d2a2466e44b62752eff6f547eb79bc4c6b7f`  
Benchmark SHA-256: `86b50f9859858f16e57429fbda5bca3306e1680a2be081d16690c6e7776f188a`  
Generated result SHA-256: `6fb5d78ad07c657fb40190d1fc3742ff88cc728ab1fa29ff115b1e7ad34f6bf7`  
Semantic result SHA-256: `62605568254bfcc6cf95da2953f3fe28047263f30b3463ec87dfa4fa6bc75567`

## Primary verdict

`PROJECT_V3_RESIDUAL_SURVIVES = FALSE`

Project-v3 failed 3 of 4 preregistered survival criteria. The full v3 residual should therefore be **reduced/rejected for this synthetic benchmark**, not promoted or tuned in-place.

## Stress-set results

| Policy | Mean regret | Recovery | Severe-harm rate | Exit retention | Competitive loss |
|---|---:|---:|---:|---:|---:|
| TWO_RULE_SIMPLE | 0.063241 | 0.231797 | 0.0312% | 0.828865 | 0.134573 |
| MINIMAL_4VAR | 0.065323 | 0.220303 | 0.0000% | 0.842896 | 0.128967 |
| PROJECT_V3 | 0.090022 | 0.239404 | 1.6562% | 0.835741 | 0.117646 |
| MAK_PLUS_POINTWISE | 0.096127 | 0.254488 | 0.4375% | 0.807327 | 0.135384 |
| SECURITY_BOUNDED | 0.100897 | 0.254119 | 0.0938% | 0.813757 | 0.126954 |

Best mean-regret baseline: `TWO_RULE_SIMPLE` (0.063241). `MINIMAL_4VAR` was close (0.065323). `PROJECT_V3` was 0.090022, which is **42.35% worse than the best simple baseline** under the preregistered regret comparison.

Project-v3 had the lowest competitive-loss metric (0.117646), but this did not compensate for worse regret, recovery cost, and higher severe-harm frequency.

## Post-hoc sensitivity (2026-12-13)

Everything here is **post-hoc**, project-run and not independent validation. It does not replace the frozen result or verdict above.

**1. Complexity penalty.** The preregistered loss adds `0.0035 × declared input count` to each policy, not to the oracle. The protocol calls this an arbitrary modeling choice. ([script](penalty_sensitivity.py), [earlier 2026-10-11 audit, Korean](../../E009_RANDOMNESS_COMPLEXITY_POSTHOC_AUDIT_2026-10-11_KO.md))

| Variant | TWO_RULE | MINIMAL_4VAR | PROJECT_V3 | Best simple | V3 excess over best |
|---|---:|---:|---:|---|---:|
| Frozen (preregistered) | 0.063241 | 0.065323 | 0.090022 | TWO_RULE | 42.35% |
| No penalty | 0.052741 | 0.040823 | 0.051522 | MINIMAL_4VAR | 26.21% |
| Count only action-affecting inputs | 0.059741 | 0.065323 | 0.090022 | TWO_RULE | 50.69% |

The last column compares against a **different** baseline in the no-penalty row. TWO_RULE_SIMPLE (declared 3) and MAK_PLUS_POINTWISE (declared 5) change their action on only the two harm inputs; the protocol does not say whether "declared" meant conceptual or code-level inputs.

**2. Scoring weights and consequence-engine constants**, all varied at once ([script](global_sensitivity.py), [full output](GLOBAL_SENSITIVITY.json)). Cells are the number of 2,000 draws in which PROJECT_V3 passes **all four** survival criteria (share ± Monte Carlo standard error in brackets).

| Varied | Range | Penalty 0.0035 | No penalty |
|---|---|---:|---:|
| Weights only | ±20% / ±50% | 0 / 0 | 0 / 0 |
| Engine constants only | ±20% | 0 | 38 (1.9 ± 0.3%) |
| Engine constants only | ±50% | 69 (3.5 ± 0.4%) | 492 (24.6 ± 1.0%) |
| Both | ±20% | 0 | 40 (2.0 ± 0.3%) |
| Both | ±50% | 87 (4.4 ± 0.5%) | 513 (25.7 ± 1.0%) |

So the failed verdict is stable to the weight changes tried, but **not** to all consequence-engine assumptions. Draws are uniform and independent, can invert the intended ordering between actions, and are not probabilities about the real world. Policy thresholds, cases, noise levels and the severe-harm threshold were not varied.

## Survival criteria

- `criterion_no_weight_profile_regret_over_10pct_worse_than_best_simple`: **FALSE**
- `criterion_recovery_no_more_than_2pct_worse_than_best_C_or_M4`: **FALSE**
- `criterion_regret_5pct_better_than_best_simple`: **FALSE**
- `criterion_severe_harm_no_more_than_2pp_worse_than_best_C_or_M4`: **TRUE**
- `project_v3_residual_survives`: **FALSE**

All three preregistered weight profiles were failure profiles for Project-v3 relative to the best simple comparator: safety-heavy, balanced, adaptability-heavy.

## Interpretation

This result supports **simplification**, not expansion. The next candidate should start from `TWO_RULE_SIMPLE` and `MINIMAL_4VAR`, and add only variables that demonstrate held-out incremental value.

The result does **not** show that ENF/ID/OV/CUM are real-world causal variables, does not validate the synthetic weights, and does not falsify the broad Project Intersection research question.

## Evidence boundary

The consequence engine, cases, weights and policies were designed inside the Project. This is therefore a **project rerun of a preregistered synthetic benchmark**, not independent implementation, external replication, or empirical validation.
