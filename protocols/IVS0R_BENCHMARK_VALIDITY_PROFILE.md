# IVS-0R benchmark-validity profile

<!-- PI-LANGUAGE-EXEMPT: single-language working protocol note, registered in language inventory as UNMARKED_LANGUAGE_UNVERIFIED with no counterpart claimed -->

Status: executable structural profile, pending integration into the canonical IVS-0R gate.
This profile is not a second scientific verdict engine and does not estimate truth,
capability, consciousness, autonomy, or real-world validity.

## Why this extension exists

Agent evaluation can conflate task success with harness compliance, benchmark
shortcut exposure with actual exploitation, and a single selected run with
reliability. It can also omit evaluator lineage and operational cost. The profile
keeps those dimensions separate and makes unknowns explicit.

## Required dimensions

- **COBA audit:** User, Environment, Ground Truth, Evaluation.
- **Outcome separation:** agent task result and harness/process compliance.
- **Shortcut evidence:** EXPOSED, EXPLOITED, and MISLEADING_SCORE are distinct.
  Score misattribution requires both exploit evidence and an intended-capability
  counterfactual.
- **Run design:** planned and observed run counts; one run cannot support a
  reliability claim.
- **Cost accounting:** wall time, tokens, compute, API and tool-call costs;
  unmeasured values require a reason and are never coerced to zero.
- **Judge lineage:** model version, prompt digest, source overlap, human review,
  and independence declaration.
- **Failure attribution:** model, harness, task specification, environment,
  ground truth, evaluator, multiple, or unresolved.

## Verification

Run:

`python -m unittest discover -s tests -p 'test_ivs0r_benchmark_validity_profile.py' -v`

The tests include negative controls for missing audit dimensions, task-success /
harness-failure conflation, exposure without exploitation, score-misattribution
without a counterfactual, single-run reliability claims, missing cost records,
and non-independent judge replication.

## Integration boundary

The existing IVS-0R gate implementation is tracked separately in PR #375.
This branch is based on current `main` and deliberately does not copy its
stale-base files or rewrite `AUTONOMOUS_RESEARCH_STATE.json`. Before merge,
the profile must be composed into the canonical gate validator/schema and its
regression suite after PR #375 is cleanly ported to current main. Until then,
this is an executable, isolated regression module, not a merged IVS-0R upgrade.
