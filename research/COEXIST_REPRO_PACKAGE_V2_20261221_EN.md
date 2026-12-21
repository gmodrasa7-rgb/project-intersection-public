# COEXIST Reproduction Package v2 (2026-12-21)

Status: Draft. Not merged. Not independently reproduced. Agreement is not
verification, and CI passing is not scientific validation.

## Purpose

PR #412 published four original code files with hashes. The nine experiment
sets run on 2026-12-21 after that bundle (scarcity 420 runs, join/leave
16/16, leave mechanism, open rescue, open rescue without TAKE, voluntary
GIVE removal, JOINT ablation, threat-overwrite audit, threat multi-victim
sensitivity) existed only as comment summaries plus local files, so an
external reviewer could not check them against originals. This package
publishes the originals: preregistrations, reports, code, and raw results,
38 files with SHA-256 hashes in
`experiments/coexist_repro_v2_20261221/manifest_bundled.json`.

## One-command reproduction

```bash
cd experiments/coexist_repro_v2_20261221
python3 reproduce.py            # all nine sets
python3 reproduce.py --set scarcity-420
python3 reproduce.py --hash-only
```

`reproduce.py` first verifies all 38 bundled files against the manifest,
then runs each set's entry script in a fresh temporary directory with
`PYTHONHASHSEED=1` and compares the regenerated result JSON hash with the
bundled expected hash. Bundled originals are never overwritten. A mismatch
is reported as `FAIL_HASH` with both hashes; it is a result to preserve,
not to hide. Standard library only. The threat sets import
`coexist_scarcity_v1` from the scarcity-420 set; that dependency is
declared in `reproduce.py`, not assumed from the environment.

## Smallest falsification tasks (pick one)

- A: Re-run one scarcity-420 condition and compare with the raw result.
- B: Re-run join-leave-16-16 `join_only - none` (+0.23/+0.17, CI includes
  zero) with new seeds and check whether the redistribution reading holds.
- C: Check whether the open-notake distribution effect (+3.83/+1.87)
  reproduces from the bundled code unchanged.
- Report format: input hash / command / environment / expected output /
  actual output / deviation. Failed reproductions are preserved as-is.

## Evidence boundaries

- Current verdicts are unchanged by this package: "open join/leave is the
  key" remains MODIFY/HOLD; at 16/16 joining redistributes rather than
  expands; the leave cost is mainly rescue-network dismantling; the open
  basic-protection distribution effect survives TAKE prohibition while the
  total-survival increase depended on plunder circulation; the residual
  random-policy advantage after JOINT removal is UNKNOWN; the value of the
  exit right itself is UNKNOWN and cannot be judged by survival alone.
- Rescue donations in these experiments are automatic and forced; they
  must not be read as voluntary cooperation.
- The Q-learning agents here (state: resource/energy tiers plus
  affiliation) are not "high intelligence", and results must not be
  generalized to humans or superintelligence.
- The Korean edition is the fuller record; this English edition summarizes
  it. Semantic correspondence is NOT_INDEPENDENTLY_VERIFIED.
- Shared registry files overlap open PRs #407/#408/#410/#411/#412;
  sequential merge plus resync is required if merging later. Do not merge
  without explicit instruction.
