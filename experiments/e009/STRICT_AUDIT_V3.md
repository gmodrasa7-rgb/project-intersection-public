<!-- PI-LANGUAGE-EXEMPT: Technical audit protocol; executable source, tests and CI are canonical. This is reviewer-facing implementation metadata, not a bilingual research or public narrative edition. -->

# E009 Strict Audit Capsule v3

Status: **isolated implementation branch; not merged; CI validation in progress**.

## Why this exists
The prior v2 runner deleted `EXECUTION_RECEIPT.json` even though the committed
`verify_result.py` reads it, and invoked `benchmark.py --execute` without
`--out` even though the runner subsequently expected a result file. This
version preserves the receipt and explicitly writes the re-executed result.

## Gate contract
- G1: checks actual Git HEAD as the primary immutable trust anchor, exact source-file and
  control-file sets, reference artifacts, and their SHA-256/size values. An externally
  retained manifest digest is an optional additional pin, not a prerequisite.
- G2: bounded benchmark execution with explicit `--out`; keeps committed receipt.
  This is a temporary working directory, **not** an OS security sandbox: the subprocess
  retains the runner's user permissions, inherited environment, network and filesystem access.
- G3: byte equality + parsed-object equality + canonical verifier success.
- G4: recomputes all four preregistered criteria from the exact primary aggregate and
  three preregistered profile aggregates. The fifth JSON field,
  `project_v3_residual_survives`, is a derived overall flag, not a fifth criterion.
  All five declared policies are schema-checked; only the three preregistered simple
  comparators enter the best-simple calculation.
- G5: targeted regret mutation, required receipt-key deletion, criterion-flip attack,
  and byte-for-byte restoration checks.
- G6: writes the final report atomically, reopens it, checks the exact gate set/statuses,
  and verifies an adjacent SHA-256 sidecar. The adjacent sidecar proves self-consistency
  only; export/pin its digest outside the report directory for independent later
  tamper detection.

## Scientific boundary
For each policy, the stress aggregate contains 9,600 metric rows: 3,200 fixed
case/sigma/seed/policy decision instances evaluated across three weight profiles.
The policy action is selected before the profile loop, so the same action is scored
under each profile; the three profile evaluations are dependent reweightings, not
9,600 independent policy decisions. The runner records this distinction.

This is a synthetic researcher-designed benchmark. It is not empirical validation,
external replication, or evidence that the scenario weights match the real world.

## Reproducible use
From a clean checkout at the exact commit being audited:

```sh
python run_capsule_v3.py --init-manifest --commit "$(git rev-parse HEAD)"
sha256sum MANIFEST_SHA256_V3.json
python -m unittest -v test_capsule_v3.py
python run_capsule_v3.py --expected-commit "$(git rev-parse HEAD)"
# Optional additional external pin:
python run_capsule_v3.py --expected-commit "$(git rev-parse HEAD)" \
  --expected-manifest-sha256 "<externally recorded manifest SHA256>"
```

The manifest is deterministic for a given commit. The Git commit SHA supplied by the
GitHub event is the primary trust anchor: G1 checks that HEAD equals that SHA and that
every registered source/control file is unchanged from the committed tree. An externally
retained manifest digest can be supplied through repository variable
`E009_MANIFEST_SHA256` or the optional manual-dispatch input
`expected_manifest_sha256` as an additional independent pin. The workflow always runs
compilation, unit tests, and G1-G6; an optional external digest is checked if supplied.

## Current limitations
- The test suite exercises deterministic G4, receipt-schema, and final-report behavior.
  Full G1-G6 reproduction runs in a clean GitHub Actions checkout; an external manifest
  digest is optional additional assurance.
- PI-FLR's scoped replay now maps the E009 runner, test, docs, workflow, language-register, and PI-RISE-manifest paths to
  explicit E009 validation, canonical result reproduction, capsule tests, and replay controls.
- The canonical `verify_result.py` is unchanged. Its failure interface is
  human-readable text/SystemExit, not a stable machine-readable error-code API.
- No changes are made to frozen E009 benchmark source, result, receipt, or protocol.
- A PASS is a project-local reproduction/audit result, not external replication,
  empirical validation, or independent scientific review.
