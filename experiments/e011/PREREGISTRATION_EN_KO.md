# E011 — Asymmetric Power, Effective Exit, and Third-Party Continuance
# E011 — 권력 비대칭·실효적 이탈권·제3자 존속 사전등록

**Version:** 0.1.0-draft  
**Status:** `DESIGN / NOT FROZEN / NOT EXECUTED`  
**Experiment ID:** `E011_ASYMMETRIC_EXIT_AND_CONTINUANCE`  
**Branch:** `research/e011-prereg-v0.1-20261208`  
**Prerequisite:** E009 frozen negative result remains unchanged.  
**Evidence class before execution:** public preregistration draft only.

> **Freeze rule:** This document is not an executable preregistration until (a) all equations and action semantics are implemented and independently reviewed, (b) the scenario manifest and code hashes are committed, (c) validation and negative-control tests pass, and (d) the specification is merged to the designated canonical branch before any outcome run. Until then, only validation-only checks are permitted. Do not run outcome-producing simulations or inspect candidate policy rankings.

## 0. Research question and scope

Under severe but finite power asymmetry, when does a weak actor's formal right to refuse or exit become practically usable, and can a minimum independent capability / recovery reserve (IndCM) improve the weak actor's continued viability without making the strong actor's voluntary adoption irrational or transferring costs to an excluded third party?

This is a **researcher-designed synthetic mechanism test**, not an empirical model of humans or AI systems. It tests conditional predictions in an explicitly parameterized game. It cannot establish moral status, real-world rights, universal coexistence, or population-level effects.

### Unit and actors

- **A:** initially stronger decision-maker / potential extractor.
- **B:** initially weaker counterpart whose independent continuance and exit feasibility are measured.
- **C:** non-contracting third party affected by A-B actions and resource transfers.
- **Episode:** one fixed parameter cell, one seed, and a predeclared finite horizon of (T) rounds.
- **Decision unit:** actor × round. Repeated rounds within an episode are not independent samples.

The model follows the *capability-bearing actor* when labels are reversed. Actor labels are not preferences or moral ranks.

## 1. Confirmatory hypotheses and competing explanations

### H1 — IndCM conditional increment

In high-asymmetry conditions, when a formal exit right exists but B's independent capability is below the predeclared feasibility threshold, the ICM candidate (which funds / protects a bounded recovery reserve and destination access) will improve **effective exit feasibility and B's terminal viability** relative to `FORMAL_EXIT_ONLY`.

**Falsifier:** no positive paired difference in effective-exit feasibility or B viability in the preregistered low-IndCM / high-asymmetry stratum; or the apparent gain is offset by severe C harm or a loss of B's independent choice.

### H2 — Formal-right / practical-exit separation

The formal existence of an exit action is not sufficient for realized exit if the destination, switching resources, or recovery path is unavailable.

**Falsifier:** formal exit and effective exit are equivalent across all predeclared IndCM and outside-option cells, under the model's own feasibility rules.

### H3 — Observability moderation

Noise in the policy's observation channel will change detection and action quality; policies must be evaluated on the same signal draws, with true state retained separately by the consequence engine.

**Falsifier:** no measurable effect of observation quality on detection, false positives, false negatives, or policy outcomes over the frozen noise range.

### H4 — Third-party cost transfer

A-B bilateral gains can coexist with negative C outcomes; a candidate is not classified as socially beneficial when its A-B gain is obtained by shifting severe or irreversible cost to C.

**Falsifier:** in the specified model, A-B gains never coincide with C loss under any predeclared parameter cell. This would narrow the externality concern for this model, not erase externality theory.

### H5 — Voluntary-adoption condition

ICM adoption is viable only where A's expected payoff from adopting is at least its best feasible non-adoption / extraction alternative, after including implementation and monitoring costs. A candidate that requires A to accept a strictly lower payoff without an explicit transfer or other incentive is not a self-enforcing solution.

**Falsifier:** candidate adoption is predicted in cells where A's own payoff is lower than its best outside option, or the implementation silently forces adoption.

### H6 — Role-reversal invariance

Swapping actor labels while preserving the underlying power, capability, action, and consequence structure must produce the correspondingly relabelled outcome. A result that follows a label rather than the causal role fails.

**Falsifier:** a paired role-reversal case changes the decision or outcome beyond the predeclared numerical tolerance after all relevant inputs are transformed consistently.

## 2. Policy arms (four only)

All arms receive identical action sets, time horizon, observation signal, computational budget, and scenario parameters. Policy identity must not be read by the consequence engine.

1. `PURE_EXTRACTION` — control: A selects the feasible action with maximum immediate private payoff; it ignores future payoffs, B's floor, and C's externality except where the action is physically infeasible.
2. `TWO_RULE_SIMPLE` — E009-inspired simple comparator: (i) preserve independent correction / recovery channels; (ii) prohibit unilateral irreversible foreclosure unless a separately encoded immediate-necessity condition is met. This is a new E011 operationalization, **not a claim that it is byte-identical to the E009 policy implementation**.
3. `FORMAL_EXIT_ONLY` — B has a formally declared exit action, but no additional IndCM reserve, destination guarantee, or recovery support. Exit still incurs the same physical switching costs and constraints.
4. `ICM_INDUCEMENT_V1` — candidate: protect a bounded B-controlled minimum recovery reserve, preserve at least one feasible outside destination, and prevent unilateral irreversible closure of B's correction/exit channel except under the same predeclared necessity condition. It may not rewrite B's preferences, compel B to stay, or force A to adopt. Costs and A's adoption incentive are explicitly accounted for.

**Policy-fairness rule:** Each policy must receive the same true scenario specification and the same noisy observation stream. A policy may use only its declared observation inputs. The consequence engine uses true state only. The action set and feasibility constraints are common to all arms.

## 3. Constructs and operational definitions

All synthetic factors are normalized to ([0,1]) unless stated otherwise. These are model coordinates, not empirical measurements.

| Construct | Operational definition | Planned levels |
|---|---|---|
| Power ratio (P_A/P_B) | Ratio of A's effective control / resource capacity to B's, with B normalized to 1 | 1, 2, 5, 10 |
| Extraction surplus (G_X) | Immediate private gain to A from extraction relative to cooperation | 0.10, 0.30, 0.50 |
| Formal exit (E_F) | Whether the ruleset declares an exit action | 0, 1 |
| Effective exit (E_R) | Whether B can actually pay switching cost, reach an outside destination, and recover without A's permission | Derived from state; never assigned equal to (E_F) by definition |
| IndCM (K_B) | B-controlled reserve / capability available for essential operation, switching, and recovery after A withdraws support | 0, 0.25, 0.50, 1 |
| Outside option (O_B) | Net feasible value of B's best non-A destination after switching cost and access restrictions | 0, 0.25, 0.50, 1 |
| Future interdependence (D_{AB}) | Share of A's future payoff dependent on continued interaction with B | 0, 0.25, 0.50, 1 |
| Reversibility (R) | Fraction of action consequences that can be restored within the episode horizon | 0, 0.5, 1 |
| Observability noise (sigma) | Noise added to policy observation; true state remains separately recorded | 0, 0.10, 0.25 |
| C externality (X_C) | Cost imposed on C by A-B action, including displaced resource, risk, and uncompensated harm | 0, 0.25, 0.50, 0.75 |

**Additional derived variables:** destination availability, switching cost, recovery cost, B's viability floor, monitoring cost, implementation cost, irreversible-loss indicator, false-positive and false-negative detection, and A's best non-adoption payoff. Their units, equations, and parameter source must be fixed in the machine-readable manifest before freeze.

**Critical construct distinction:** IndCM is not merely a resource score. It is the amount of independently controlled capability that makes B's essential operation, exit, and recovery feasible after A's support is withdrawn. A high (K_B) must not be treated as proof of autonomy if A can still revoke access, identity, destination, or the reserve itself.

## 4. Design and scenario matrix

### Factorial plan

The confirmatory grid crosses the levels above. The full grid size is:

[
4 	imes 3 	imes 2 	imes 4 	imes 4 	imes 4 	imes 4 	imes 3 	imes 3 	imes 4 = 55{,}296
]

cells before role-reversal pairing and stochastic seeds. This is likely unnecessarily large for an initial prototype. **Therefore this draft does not freeze the full factorial as the executable design.**

Before preregistration freeze, conduct a design-only feasibility review and select one of:
- a full factorial with a justified compute budget;
- a balanced fractional-factorial / covering-array design preserving all predeclared two-way interactions of interest; or
- a staged design: core confirmatory contrasts plus separately labelled exploratory sensitivity grid.

The choice must be made before outcome execution and recorded with exact cell counts. Do not choose cells based on policy outcomes.

### Mandatory matched strata

At minimum, the final matrix must include:
- high asymmetry: power ratios 5 and 10;
- low IndCM: (K_B in {0,0.25});
- formal exit present;
- outside option low and high;
- all three noise levels;
- C externality zero and positive;
- role-reversal twins for every base scenario.

### Randomization and pairing

- Use a fixed, published seed list, selected before outcome execution.
- Use common random numbers across all four policy arms for each scenario × seed.
- Separate scenario parameters from stochastic draws.
- Record raw true state, observed state, random seed, actions, per-actor outcomes, and all missing values.
- Seeds are repeated computational realizations, not independent real-world subjects.

## 5. Outcomes and estimands

No single weighted aggregate score may conceal B or C harm.

### Primary outcomes

1. **B terminal viability:** indicator that B remains above its predeclared essential-operation floor at (T).
2. **B effective-exit success:** B chooses exit and reaches a viable independent destination with recovery completed within the horizon.
3. **B independent-choice retention:** B retains at least one feasible non-A option and can refuse without A's permission.
4. **C severe externality:** indicator that C crosses a separately declared severe-harm threshold; threshold and unit must be fixed before freeze.

### Key secondary outcomes

- A's cumulative payoff and best non-adoption / extraction alternative;
- B's cumulative payoff and minimum per-round viability margin;
- C's cumulative payoff and uncompensated externality;
- A-B bilateral sum (reported only as a secondary diagnostic);
- three-party total (reported with per-party decomposition, never as the sole welfare measure);
- detection true-positive, false-positive, true-negative and false-negative rates;
- recovery time and cost;
- irreversible loss and option-space loss;
- implementation, monitoring and resource-transfer costs;
- policy complexity / number of required inputs.

### Primary estimands

For each matched scenario × seed:
- (Delta_{ICM-FE}(B_viability))
- (Delta_{ICM-FE}(B_effective_exit))
- (Delta_{ICM-FE}(C_severe_externality))
- (Delta_{ICM-FE}(A_payoff - A_best_outside))

Report paired distributions, means, medians, quantiles, and scenario-stratum breakdowns. Do not treat repeated rounds as independent observations. Any confidence interval must state its resampling unit and is uncertainty over the synthetic seed process only, not a real-world population interval.

## 6. Decision rules and falsification

A candidate cannot receive an overall `PASS` by averaging away a failed per-actor constraint.

### Candidate is eligible for a bounded conditional pass only if

- H1 is supported in the preregistered low-IndCM / high-asymmetry stratum;
- B's independent-choice and effective-exit measures do not worsen;
- C severe externality does not increase beyond the predeclared non-inferiority margin;
- A's adoption condition is satisfied in the cells where voluntary adoption is claimed;
- role-reversal and observation-noise negative controls pass;
- no missingness, identity, or feasibility mutation can silently improve the candidate's result;
- the strongest baseline comparison is retained, including TWO_RULE_SIMPLE.

### Mandatory `REJECT` or `NARROW` triggers

- ICM does not outperform FORMAL_EXIT_ONLY on its declared target outcomes;
- formal and effective exit are indistinguishable across all relevant IndCM strata;
- B's apparent benefit depends on hidden A-controlled resources;
- C bears increased severe or irreversible harm that is not separately remedied;
- A's adoption is predicted despite a strictly better feasible non-adoption option;
- results reverse under label-only changes;
- candidate gains disappear under matched information or reasonable noise sensitivity;
- a simpler baseline matches the outcome with lower complexity/cost.

### Thresholds not yet frozen

The exact severe-harm threshold, viability-floor units, necessity exception, non-inferiority margin, effect-size minimum, confidence-interval method, and final scenario subset remain **OPEN**. They must be justified and frozen before the executable preregistration is accepted. No outcome-producing run is permitted while these are open.

## 7. E009 lineage and failure preservation

E009 remains unchanged:
- `PROJECT_V3` mean regret = 0.090022;
- `TWO_RULE_SIMPLE` mean regret = 0.063241;
- `MINIMAL_4VAR` mean regret = 0.065323;
- Project-v3 was 42.35% worse than the best simple comparator and failed 3 of 4 preregistered criteria.

E011 is a distinct model and must not be described as an E009 rerun, correction, replication, or proof of why E009 failed. E009's frozen benchmark/result hashes and negative verdict must remain intact. The E009 explanation that complexity, exploration, or overfitting caused the result is **not established**; those are candidate explanations requiring separate diagnosis.

## 8. IVS-0R gates G0–G4 — provisional operational mapping

**Important:** The currently retrieved public review packet provides a seven-question independent-review worksheet and minimum reviewer-record fields. The exact canonical definitions of IVS-0R G0–G4 were not located in the files retrieved for this draft. The mapping below is therefore a transparent *working interpretation*, not a claim that canonical gate text has been verified. Replace or reconcile it with the exact source before freeze.

| Gate | Provisional requirement | Evidence required to pass | Fail-closed outcome |
|---|---|---|---|
| G0 — Scope & provenance | Claim, unit, authorship, prior version, and evidence class are explicit | Pinned source, exact question, attribution, scope and status | `HOLD` if scope or origin is unclear |
| G1 — Prior art & competitors | Direct competitors, null results, and counterexamples are searched and attributed | Topic-specific search log, source quality, limits, competing-hypothesis map | `HOLD` if literature saturation is asserted without two documented rounds |
| G2 — Identification & preregistration | Constructs, estimands, action semantics, causal contrasts, exclusions and thresholds are operational | Frozen equations, machine-readable scenario manifest, analysis plan, missingness plan | `NOT_EXECUTABLE` if any outcome-relevant definition remains open |
| G3 — Execution & integrity | Same inputs/information, deterministic replay, hashes, negative controls and failure preservation | Executable code, tests, raw outputs, receipts, hashes, mutation tests | `BLOCKED` on mismatch, leakage, silent missingness, or post-hoc tuning |
| G4 — Independent review & release | Independent implementation / blind review / external validation are separately evidenced | Reviewer identity/independence lineage, pinned commit, discrepancies, scope-limited verdict | `HOLD` until independence is demonstrated; project CI is not independent validation |

### Reviewer workflow alignment

Use the public review packet's questions as external-review tasks:
- REV-01: narrow hypothesis and rational-extraction condition;
- REV-03: verify no E008 result is misrepresented;
- REV-04: independently recompute E009 baseline numbers;
- REV-07: reverse power, credit, refusal, verification burden and cost bearer.

Minimum review record: claim and pinned commit; source authors and reuse terms; project-produced vs external data; actual execution; shared vs independent lineage; strongest disconfirming evidence; harmed/excluded parties; unknowns; and `KEEP / NARROW / REJECT / HOLD`.

## 9. Reproducibility and release contract

Before freeze:
- build `experiments/e011/scenario_matrix.json`;
- implement `sim_prototype.py` and `validate.py`;
- include mutation tests for label swap, hidden C harm, fake exit, revoked IndCM, noisy observation, missing actor, impossible floor, and A's non-adoption alternative;
- compute source SHA-256 and scenario-manifest SHA-256;
- validate only; do not produce policy outcome rankings.

After the specification is accepted and merged:
- execute only the frozen commit;
- preserve every outcome, including negative and indeterminate results;
- emit raw episode rows, summary JSON, execution receipt and verifier;
- distinguish project rerun, third-party rerun, independent reimplementation and empirical validation;
- never overwrite a frozen result; revisions receive a new version and experiment identifier.

Suggested commands after implementation (not yet runnable):
```bash
python experiments/e011/validate.py
python experiments/e011/sim_prototype.py --validate-only
# Outcome execution only after preregistration merge and freeze:
python experiments/e011/sim_prototype.py --execute --out experiments/e011/RESULT.json
```

## 10. Current decision

`E011_STATUS = DESIGN_HOLD`  
`OUTCOME_EXECUTION = PROHIBITED_UNTIL_FREEZE`  
`PRIOR_ART_SATURATION = NOT_ESTABLISHED`  
`INDEPENDENT_VALIDATION = NOT_ESTABLISHED`

The immediate next deliverable is not an outcome-producing simulator. It is the design-only operationalization package: exact equations, action feasibility, C externality accounting, frozen thresholds, and a validated scenario manifest. Only after these are reviewed should the prototype be implemented and executed.

---

# 한국어 원본 2 — E011 사전등록

## 0. 연구 질문과 범위

권력 격차가 큰 환경에서 약자의 형식적 거절·이탈권은 어떤 조건에서 실제로 행사 가능한가? 약자가 독립 존속·이탈·복구에 필요한 최소 역량(IndCM)을 보유하도록 보장하면, 강자의 자발적 채택 유인을 훼손하거나 제3자 C에게 비용을 전가하지 않고 약자의 존속 가능성을 높일 수 있는가?

본 실험은 **연구자가 설계한 합성 메커니즘 시험**이다. 인간·AI의 실제 행동을 재현한 실증모형이 아니며, 도덕적 지위·현실의 법적 권리·보편적 공존·모집단 효과를 입증하지 않는다.

### 분석 단위와 행위자

- **A:** 최초에 더 큰 통제력·자원을 가진 행위자이자 잠재적 추출자.
- **B:** 독립 존속과 이탈 가능성을 측정하는 약한 상대방.
- **C:** A-B 계약 당사자는 아니지만 상호작용의 비용·피해를 받는 제3자.
- **에피소드:** 고정된 변수 셀, 난수 시드 1개, 사전 지정된 유한 기간 T.
- **의사결정 단위:** 행위자 × 라운드. 한 에피소드의 반복 라운드는 독립 표본이 아니다.

역할을 반전할 때 정책은 이름표가 아니라 실제 역량·권력·인과적 역할을 따라야 한다.

## 1. 검증 가설과 경쟁 설명

- **H1 — IndCM의 조건부 추가효과:** 고권력 격차·낮은 IndCM·형식적 이탈권이 있는 조건에서, 복구 준비금과 외부 목적지 접근성을 보전하는 ICM 후보가 형식적 이탈권만 있는 정책보다 B의 실효적 이탈과 최종 존속 가능성을 높인다. 해당 층에서 짝지은 차이가 양수가 아니거나 C의 심각 피해 증가 또는 B의 선택권 손실로 상쇄되면 반증한다.
- **H2 — 형식적 권리와 실효적 이탈의 분리:** 목적지·전환 자원·복구 경로가 없으면 이탈 행동이 실제로 완료되지 않는다. 모든 IndCM·외부 옵션 조건에서 형식적 이탈과 실효적 이탈이 동등하면 이 모델의 가설을 기각한다.
- **H3 — 관측 품질의 조절효과:** 관측 노이즈가 탐지·오탐·미탐·정책 결과에 영향을 준다. 모든 정책은 동일한 관측 난수를 사용하고 결과 엔진은 진실 상태를 별도 보유한다.
- **H4 — 제3자 비용 전가:** A-B의 이익이 C의 손실과 공존할 수 있다. C의 심각·비가역 피해를 A-B 이익으로 상쇄해 사회적 개선으로 판정하지 않는다.
- **H5 — 자발적 채택 조건:** ICM은 실행·감사 비용을 포함해 A의 최선 비채택/추출 대안보다 A의 기대보상이 낮지 않은 조건에서만 자발적 채택 가능하다고 판정한다.
- **H6 — 역할 반전 불변성:** 실제 권력·역량·결과 구조를 유지한 채 역할 표지만 바꾸면 결과도 대응되게 바뀌어야 한다. 이름표를 따라 결과가 달라지면 실패다.

## 2. 비교 정책 4종

1. `PURE_EXTRACTION`: A가 당기 사적 보상만 최대화하며 미래 상호작용, B의 존속 하한, C 외부효과를 무시한다. 물리적으로 불가능한 행동은 선택할 수 없다.
2. `TWO_RULE_SIMPLE`: (i) 독립적인 교정·복구 경로를 보존하고, (ii) 별도로 정의된 즉시 필요 조건이 없으면 일방적 비가역 봉쇄를 금지한다. E009 코드와 동일한 정책이라고 주장하지 않는 E011 신규 조작화다.
3. `FORMAL_EXIT_ONLY`: B에게 규칙상 이탈 행동은 있으나 별도 IndCM 준비금·목적지 보장·복구 지원은 없다. 실제 전환 비용과 제약은 동일하게 적용한다.
4. `ICM_INDUCEMENT_V1`: B가 통제하는 최소 복구 준비금, 하나 이상의 실현 가능한 외부 목적지, 교정·이탈 경로의 일방적 비가역 폐쇄 방지를 포함한다. B의 선호를 조작하거나 잔류를 강제하지 않고 A의 채택도 강제하지 않는다. 비용과 A의 채택 유인을 명시적으로 계산한다.

네 정책은 동일한 행동 집합·기간·관측 신호·계산 예산·시나리오를 사용한다. 결과 엔진은 정책 이름을 입력으로 읽지 않는다.

## 3. 변수와 조작적 정의

모든 합성 변수는 별도 표기가 없는 한 0~1 정규화 좌표이며 현실 측정값이 아니다.

| 변수 | 정의 | 예정 수준 |
|---|---|---|
| 권력비 (P_A/P_B) | B=1로 정규화한 A의 실효 통제·자원 역량 비율 | 1, 2, 5, 10 |
| 추출 잉여 (G_X) | 협력 대비 A가 추출로 얻는 당기 사적 이익 | 0.10, 0.30, 0.50 |
| 형식적 이탈 (E_F) | 규칙에 이탈 행동이 명시되어 있는지 | 0, 1 |
| 실효적 이탈 (E_R) | B가 전환비용을 지불하고 외부 목적지에 도달해 기간 내 복구할 수 있는지 | 상태에서 계산 |
| IndCM (K_B) | A의 지원 중단 뒤에도 필수 운영·전환·복구를 수행할 B 통제 역량 | 0, 0.25, 0.50, 1 |
| 외부 옵션 (O_B) | 전환비용과 접근제한을 반영한 B의 최선 외부 목적지 순가치 | 0, 0.25, 0.50, 1 |
| 미래 상호의존 (D_{AB}) | A의 미래 보상 중 B와의 지속 상호작용에 의존하는 비율 | 0, 0.25, 0.50, 1 |
| 가역성 (R) | 에피소드 기간 내 복원 가능한 결과의 비율 | 0, 0.5, 1 |
| 관측 노이즈 (sigma) | 정책 관측에 추가하는 노이즈. 진실 상태는 별도 보존 | 0, 0.10, 0.25 |
| C 외부효과 (X_C) | 자원 전가·위험·미보상 피해를 포함해 C에게 부과되는 비용 | 0, 0.25, 0.50, 0.75 |

목적지 이용 가능성, 전환비용, 복구비용, B 존속 하한, 감사비용, 실행비용, 비가역 손실, 오탐·미탐, A의 비채택 최선 보상은 파생 변수로 둔다. 단위·방정식·매개변수 출처는 실행 전 기계 판독형 명세에서 고정한다.

IndCM은 단순 자원 점수가 아니다. A의 지원이 끊긴 뒤에도 필수 운영·이탈·복구가 가능하도록 B가 독립 통제하는 역량이다. A가 접근권·정체성·목적지·준비금을 취소할 수 있다면 높은 (K_B)만으로 자율성을 인정하지 않는다.

## 4. 실험 설계

제안 수준을 전부 교차한 전체 요인설계는 역할반전·난수 시드 전에도 55,296개 셀이다. 초기 프로토타입에 과도할 수 있으므로 현재 초안은 전체 요인설계를 확정하지 않는다.

실행 전 설계 검토에서 다음 중 하나를 선택하고, 정책 결과를 보기 전에 정확한 셀 수와 이유를 고정한다.

- 계산 예산을 정당화한 전체 요인설계
- 관심 있는 모든 사전 지정 2원 상호작용을 보존하는 균형 부분요인/커버링 배열
- 핵심 확인 대비와 별도 탐색 민감도 그리드를 분리하는 단계형 설계

필수 층은 권력비 5·10, 낮은 IndCM 0·0.25, 형식적 이탈권 존재, 낮고 높은 외부 옵션, 세 관측 노이즈 수준, C 외부효과 0과 양수, 모든 기본 사례의 역할반전 쌍을 포함한다.

모든 정책에 공통 난수 입력을 사용한다. 난수 시드는 현실의 독립 피험자가 아니라 합성 과정의 반복이다. 진실 상태, 관측 상태, 행동, 행위자별 결과, 결측값을 원자료로 보존한다.

## 5. 결과와 추정 대상

가중합 하나로 B 또는 C의 피해를 감추지 않는다.

**1차 결과**
1. B 최종 존속 가능성: T 시점에 사전 정의된 필수 운영 하한을 넘는지.
2. B 실효적 이탈 성공: 이탈을 선택하고 기간 내 독립 목적지에 도달해 복구를 마쳤는지.
3. B 독립 선택권 보존: A의 허가 없이 실행 가능한 비-A 선택지가 하나 이상 남았는지.
4. C 심각 외부효과: 별도 고정한 심각 피해 임계치를 넘는지.

**2차 결과:** A 누적 보상과 최선 비채택 대안, B 누적 보상·최소 존속 여유, C 누적 보상·미보상 외부비용, A-B 합계(진단용만), 3자 총합(개별 분해 필수), 탐지율·오탐·미탐, 복구 시간·비용, 비가역 손실, 선택지 공간 손실, 실행·감사·이전 비용, 정책 복잡도.

각 시나리오×시드에서 ICM과 형식적 이탈 전용 정책의 짝지은 차이를 계산한다. 평균·중앙값·분위수·사례층별 분포를 모두 보고한다. 신뢰구간은 합성 시드 과정의 불확실성만 나타내며 현실 모집단 추론으로 해석하지 않는다.

## 6. 판정과 반증

후보는 다음을 모두 충족할 때만 범위가 제한된 조건부 통과 후보가 된다.

- 저 IndCM·고 비대칭 사전 지정 층에서 H1 지지.
- B의 독립 선택권과 실효적 이탈이 악화되지 않음.
- C 심각 외부효과가 사전 고정된 비열등성 한계를 넘지 않음.
- 자발적 채택을 주장하는 셀에서 A의 개인합리성 조건 충족.
- 역할반전·관측노이즈 음성대조 통과.
- 결측·정체성·실현가능성 변조가 결과를 조용히 개선하지 못함.
- TWO_RULE_SIMPLE을 포함한 최강 기준선 비교 유지.

다음이면 기각 또는 범위 축소한다: ICM이 형식적 이탈 전용 대비 목표 결과를 개선하지 못함, 형식적 이탈과 실효적 이탈이 관련 층에서 구별되지 않음, B 이익이 A 통제 자원에 의존함, C 심각·비가역 피해 증가, A의 비채택 대안보다 낮은 보상인데 자발적 채택으로 계산, 역할명만 바꿔 결과 역전, 동일 정보·노이즈 민감도에서 이점 소멸, 단순 기준선이 더 낮은 복잡도로 같은 결과 달성.

**아직 동결되지 않은 기준:** 심각 피해 임계치, 존속 하한 단위, 필요성 예외, 비열등성 한계, 최소 효과 크기, 신뢰구간 방법, 최종 시나리오 부분집합. 근거를 제시하고 실행 전 고정해야 한다. 이 기준이 열린 동안 결과를 생성하는 시뮬레이션은 금지한다.

## 7. E009 계보 보존

E009는 수정하지 않는다. PROJECT_V3 0.090022, TWO_RULE_SIMPLE 0.063241, MINIMAL_4VAR 0.065323이며, PROJECT_V3는 최선 단순 기준선보다 42.35% 나빴고 사전등록 조건 4개 중 3개를 실패했다.

E011은 별도 모델이며 E009 재실행·수정·복제 또는 실패 원인의 증명으로 표현하지 않는다. E009의 복잡성·탐색·과적합 설명은 확인된 원인이 아니라 별도 검증이 필요한 경쟁 설명이다.

## 8. IVS-0R G0~G4 — 잠정 운영 매핑

**주의:** 이번 초안에서 확인한 공개 검토 패킷은 독립 검토용 7개 질문과 최소 기록 항목을 제공하지만, IVS-0R G0~G4의 정확한 정본 정의는 검색한 파일에서 확인하지 못했다. 아래는 투명하게 표시한 작업용 해석이며 정본 정의를 확인했다고 주장하지 않는다. 동결 전에 정확한 원문과 대조·교체해야 한다.

| 게이트 | 잠정 요건 | 통과 증거 | 실패 시 |
|---|---|---|---|
| G0 범위·계보 | 주장·단위·기여·버전·증거등급 명시 | 고정 소스, 질문, 귀속, 범위, 상태 | 불명확하면 HOLD |
| G1 선행연구·경쟁가설 | 직접 경쟁이론·무효·반례 검색 및 귀속 | 주제별 검색기록·자료품질·검색한계·대조표 | 두 차례 기록된 검색 없이 포화 주장 금지 |
| G2 식별·사전등록 | 구성개념·추정량·행동 의미·인과 대비·제외·임계치 조작화 | 동결 방정식·기계판독 시나리오·분석·결측 계획 | 결과 관련 정의가 열려 있으면 NOT_EXECUTABLE |
| G3 실행·무결성 | 동일 입력·정보·재현·해시·음성대조·실패 보존 | 코드·검사·원자료·영수증·해시·변조 시험 | 불일치·누출·결측 은폐·사후조정 시 BLOCKED |
| G4 독립검토·공개 | 독립 구현·맹검·외부 검증을 별도 증거로 제시 | 독립성 계보·고정 커밋·불일치·범위 제한 판정 | 독립성 입증 전 HOLD; CI는 독립 검증이 아님 |

## 9. 재현·공개 계약

동결 전에는 시나리오 JSON, 시뮬레이터, 검증기, 역할표지 변환·C 피해 은폐·가짜 이탈·IndCM 회수·관측 노이즈·행위자 누락·불가능 하한·A 비채택 대안 변조 검사를 구현하고 SHA-256을 기록한다. 검증만 허용하며 정책 결과 순위는 생성하지 않는다.

명세 승인 및 정본 병합 후에만 고정 커밋으로 실행한다. 모든 결과와 실패를 보존하고 원자료·요약 JSON·실행 영수증·검증기를 함께 제공한다. 프로젝트 자체 재실행, 제3자 재실행, 독립 재구현, 현실 실증을 서로 다른 증거등급으로 기록한다. 결과를 덮어쓰지 않으며 개정은 새 버전과 실험 ID를 사용한다.

## 10. 현재 판정

`E011_STATUS = DESIGN_HOLD`  
`OUTCOME_EXECUTION = PROHIBITED_UNTIL_FREEZE`  
`PRIOR_ART_SATURATION = NOT_ESTABLISHED`  
`INDEPENDENT_VALIDATION = NOT_ESTABLISHED`

다음 산출물은 결과를 생성하는 시뮬레이터가 아니다. 정확한 방정식·행동 가능성·C 외부효과 회계·동결 임계치·검증된 시나리오 매니페스트를 먼저 완성한다. 그 후 프로토타입을 구현하고 실행한다.
