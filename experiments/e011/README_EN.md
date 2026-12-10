# E011 — Conditional Cooperation Mechanisms and Capture Counterexamples

<!-- PI-LANGUAGE: en -->
<!-- PI-MIRROR: experiments/e011/README_KO.md -->
<!-- PI-SOURCE: experiments/e011/e011.py -->

**Evidence status:** DETERMINISTIC SYNTHETIC / AUTHOR-RUN / POST-HOC / NOT PREREGISTERED / NOT EMPIRICAL / NOT INDEPENDENT REPLICATION

## Research question
Do repetition, reputation, mediation, and contracts change incentives to exploit? Can capture or cost-shifting to nonparticipants destroy the cooperative outcome?

Five measurement axes: (1) whether preservation is each actor's best response; (2) whether nonmember harm is removed; (3) whether outcomes change when enforcement independence fails; (4) whether equilibrium is kept separate from rights admissibility; and (5) whether unknown affected parties remain unknown rather than being coded as zero.

## Prior work
- Tewolde et al. (2026), *CoopEval*, ICML/PMLR 306: compares repetition, reputation, mediation, and contracting in LLM social dilemmas. It reports defection in one-shot mixed-motive games, benefits from contracts and mediation, and deterioration of repetition-based cooperation when partners change. [Paper](https://proceedings.mlr.press/v306/tewolde26a.html) · [Official code](https://github.com/Xiao215/CoopEval)
- Willis et al. (2024), *Resolving social dilemmas with minimal reward transfer*, *Autonomous Agents and Multi-Agent Systems* 38:49. An analytical method and algorithm for aligning individual incentives with collective outcomes through reward-transfer contracts. [DOI](https://doi.org/10.1007/s10458-024-09675-4)
- Project lineage: [E009 negative result](../e009/RESULT.md), [E010](../e010/README_KO.md), [coalition externality probe](../coalition_externality_probe/README.md), [independent falsification Issue #220](https://github.com/gmodrasa7-rgb/project-intersection-public/issues/220), [IVS-0R blocker register #392](https://github.com/gmodrasa7-rgb/project-intersection-public/issues/392).

No universal law or new empirical discovery is claimed. This experiment does not copy or run CoopEval's code, data, or models. It is an exact synthetic calculation that separates mechanism assumptions, third-party externalities, and mediator capture in one small payoff matrix.

## Model
Two strategic actors, A and B, choose PRESERVE or EXTRACT. C is affected but is not a coalition member.

| A/B action | A payoff | B payoff | C loss |
|---|---:|---:|---:|
| PRESERVE/PRESERVE | 3 | 3 | 0 |
| EXTRACT/PRESERVE | 5 | 0 | 4 |
| PRESERVE/EXTRACT | 0 | 5 | 4 |
| EXTRACT/EXTRACT | 1 | 1 | 7 |

All values are arbitrary, dimensionless units; they are not measured utilities or real-world harms.

Compared conditions: baseline; repetition (delta=1/2 with a specified continuation payoff); reputation penalty 2; independent mediation (detection 1, sanction 3); contract transfer 3; and captured mediation (capture rate 3/4). This is not an estimate of real-world mechanism performance.

## Run
Python 3.10+; standard library only.

\`\`\`bash
cd experiments/e011
python e011.py
python e011.py --verify
python -m unittest -v test_e011.py
python e011.py --write-result RESULT.json
\`\`\`

## Results
Twelve invariants, including exact stored-result parity, and four unit tests pass.

| Mechanism | Pure Nash equilibria | C loss | Separate gate |
|---|---|---:|---|
| Baseline | EXTRACT/EXTRACT | 7 | BLOCKED |
| Repetition, delta=1/2 | PRESERVE/PRESERVE and EXTRACT/EXTRACT | 0 or 7 | admissible or blocked |
| Reputation penalty 2 | PRESERVE/PRESERVE and two unilateral-extraction profiles | 0 or 4 | admissible or blocked |
| Independent mediation | PRESERVE/PRESERVE | 0 | ADMISSIBLE |
| Contract transfer 3 | PRESERVE/PRESERVE | 0 | ADMISSIBLE |
| Captured mediation | EXTRACT/EXTRACT | 7 | BLOCKED |

The machine-readable output is in [RESULT.json](RESULT.json). Calculations use exact rational arithmetic.

## Interpretation and falsification boundary
1. Repetition adds a preservation equilibrium but does not eliminate the extraction equilibrium.
2. Reputation can leave unilateral-extraction equilibria and third-party losses.
3. Contracts can change member incentives without directly removing externalities imposed on nonmembers.
4. Mediation produces preservation only under the independent-enforcement assumption in this model. The outcome fails under the specified capture condition.
5. ADMISSIBLE means only that this small rule set did not block the outcome. It does not prove consent, justice, or rights. Unknown affected-party scope remains UNRESOLVED.

Rival explanations and limits: arbitrary payoffs and parameters; one game only; no endogenous partner replacement, learning, exit costs, coalition formation, or resource scarcity; pure equilibria only; no LLM, human, or field data. Do not promote these results to universal cooperation superiority or actual AI preferences.

## Requirements for independent follow-up
An external implementer must rebuild the model from the protocol and payoff matrix without using RESULT.json as input. In the official CoopEval environment, cross same versus changing partners, A>B versus B>A, third-party included versus omitted, and independent versus captured mediation. Record attempted actions, refusal and successful exit, enforcement delay, recovery, each actor's payoff, and nonmember harm. Report mixed equilibria, sensitivity, failures, and deviations. Until then, independent replication remains NOT_ESTABLISHED.

## IVS-0R record
- Prior state reviewed: E009/E010, coalition externality v0.1/v0.2, Issues #220 and #392.
- External sources: PMLR/ICML 2026 CoopEval, Springer 2024 reward-transfer paper, and the official CoopEval repository; searched 2026-12-10.
- Implementation: e011.py, test_e011.py, RESULT.json.
- Local verification: --verify 11/11 PASS; unittest 4/4 PASS.
- Evidence class: author-run synthetic calculation; not independent verification or empirical evidence.
