# E009 Strict Audit Capsule v3

Status: **isolated implementation branch; not merged; not independent validation**.

## Why this exists
The prior v2 runner deleted `EXECUTION_RECEIPT.json` even though the committed
`verify_result.py` reads it, and invoked `benchmark.py --execute` without
`--out` even though the runner subsequently expected a result file. This
version preserves the receipt and explicitly writes the re-executed result.

## Gate contract
- G1: checks actual Git HEAD, externally pinned manifest SHA-256, exact source file set,
  and separate RESULT/receipt hashes.
- G2: bounded benchmark execution with explicit `--out`; keeps committed receipt.
- G3: byte equality + parsed-object equality + canonical verifier success.
- G4: recomputes all four preregistered criteria from the exact primary aggregate and
  three preregistered profile aggregates. The fifth JSON field,
  `project_v3_residual_survives`, is a derived overall flag, not a fifth criterion.
- G5: targeted regret mutation, required receipt-key deletion, criterion-flip attack,
  and restoration checks.
- G6: writes the final report atomically, reopens it, checks the exact gate set/statuses,
  and verifies a detached SHA-256 sidecar.

## Scientific boundary
The primary aggregate has 9,600 metric rows per policy but only 3,200 unique policy
decisions: each decision is evaluated under three weight profiles. The runner records
this distinction and does not label rows as independent observations.

## Use
From `experiments/e009` in a clean checkout:

```sh
python run_capsule_v3.py --init-manifest --commit "$(git rev-parse HEAD)"
sha256sum MANIFEST_SHA256_V3.json
python run_capsule_v3.py --expected-commit "$(git rev-parse HEAD)" \
  --expected-manifest-sha256 "<externally recorded manifest SHA256>"
python -m unittest -v test_capsule_v3.py
```

The manifest hash must be retained outside the mutable checkout (for example in a
review record). A manifest cannot authenticate itself.

## Current limitations
- The test suite here tests deterministic G4 and receipt-schema behavior; actual
  benchmark reproduction and G1/G2/G3/G5/G6 execution must run in a clean checkout.
- The canonical `verify_result.py` is unchanged. Its current failure interface is
  human-readable text/SystemExit, not a stable machine-readable error-code API.
- No changes are made to frozen E009 source, result, receipt, or protocol.
- A PASS is a project-local reproduction/audit result, not external replication,
  empirical validation, or independent scientific review.
