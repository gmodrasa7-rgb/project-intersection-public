# E011 — Asymmetric Power, Effective Exit, and Third-Party Continuance

**Status:** `DESIGN_HOLD / NOT FROZEN / NOT EXECUTED`  
**Version:** 0.1.0-draft

E011 asks when a weak actor's formal right to refuse or exit becomes practically usable under asymmetric power, and whether independent minimum capability / recovery support improves continuance without shifting harm to a third party or destroying the stronger actor's voluntary-adoption incentive.

## Read first

1. [Preregistration EN/KO](PREREGISTRATION_EN_KO.md) — hypotheses, four policy arms, constructs, outcomes, falsifiers, freeze contract and provisional IVS-0R gates.
2. [Prior-art competing hypotheses EN/KO](PRIOR_ART_COMPETING_HYPOTHESES_EN_KO.md) — established mechanisms, competitors, counterevidence and initial search limits.
3. [E009 frozen negative result](../e009/RESULT.md) — preserved comparator evidence; E011 is not an E009 rerun.
4. [E009 post-hoc complexity / paired-noise / severe-harm audit](../../E009_RANDOMNESS_COMPLEXITY_POSTHOC_AUDIT_2026-10-11_KO.md) — existing diagnostic; it finds that paired observation noise alone does not explain the V3 gap, complexity penalty is consequential but not the whole explanation, and all 53 original severe-harm events occurred under MONITOR in three synthetic families.

## Current restrictions

- No outcome-producing simulation until all open operational definitions and thresholds are frozen, code and scenario hashes are committed, validation-only checks pass, and the executable specification is merged to the canonical branch.
- No result may average away B's viability or C's severe externality.
- A formal exit flag is not counted as effective exit.
- IndCM controlled by A is not counted as B's independent capability.
- Project CI or self-reruns are not independent validation.
- E009's negative result is not changed or explained post hoc by E011.

## Next implementation gate

Complete the exact transition/payoff equations, action feasibility, viability and severe-harm units, non-inferiority margin, scenario selection, and canonical IVS-0R G0–G4 source reconciliation. Then implement `sim_prototype.py`, `scenario_matrix.json`, `validate.py`, and mutation tests. The initial prototype must support `--validate-only` separately from any outcome execution.
