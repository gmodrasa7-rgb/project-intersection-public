# COEXIST Verification Bundle (2026-12-21)

Counterpart edition: [Korean](COEXIST_VERIFICATION_BUNDLE_20261221_KO.md)

## Status
Draft verification bundle for independent reproduction. Not independently reproduced yet. CI passing, if it occurs, is not scientific validation. Hypotheses H1-H5 remain provisional; negative and conflicting indicators are preserved.

## Failure model
Prior failure: verification inputs (code, hashes, reports) were exchanged as pasted text, which exceeded message limits and risked transcription divergence; v9c also showed set-iteration nondeterminism across hash seeds. Trigger: multi-file bundle transfer without a canonical location. Strongest counterexample: a reader may treat this bundle's presence as validation; it is not.

## Contents and hashes
Code under `experiments/coexist_verify_20261221/`:
- `coexist_pax03_voluntary_rescue.py` sha256 `44696483741679b2b3575f1198f4dbc14996d0b1d8a562671d9ca6794901484c`
- `sandbox_v9c_solved.py` sha256 `1ea6dae01cf8fd9f96c15ac6df4a4b125dabf54c2311adf94ef73d5784970562`
- `coexist_scarcity_v1.py` sha256 `42484c0f7dd66bb8f346a1cb106c3971c49d2e56e7f7a51bd34c5dcec9a733dc`
- `coexist_ablation_v3.py` sha256 `5afd4cb001ae37ac1503b36da6d745ecae88ea1fb8e77b2f3c1c0301aca19c93`

## Scarcity ablation summary (source report in Korean edition)
Regeneration scale 0.1/0.05, 7 variants x 30 seeds, 2000 steps, pact 2 + free 30. Baseline total survival 5.80/4.30 versus all-off 2.63/1.90. Largest single element: open join/leave; second: automatic rescue. Automatic retaliation mainly changed distribution. Debt effect: confidence interval includes zero, INDETERMINATE. Both-sides-surviving indicator was higher for all-off at scale 0.1 (29/30 vs 27/30), so H3/H5 direction is also observed. Full table and caveats are in the Korean edition appendix.

## P0 repository investigation summary
Main HEAD b873260609717495ee24cdb48216b44db89d4e31 at investigation time; root 81 entries; research 175 entries; 73 open pull requests (62 draft); 13 open issues. Full report is in the Korean edition appendix.

## Reproduction request
Run the bundled code with recorded hashes, same seeds, and compare per-seed results. Preserve mismatches; do not promote unverified items to PASS.
